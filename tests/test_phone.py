"""Wireless adb selection and reconnection, with no phone required."""
import sys
from pathlib import Path
from unittest import TestCase, main
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from claude_tele_connect import config, phone


class PhoneSelectionTest(TestCase):
    def setUp(self):
        self.online = {}
        self.services = {}
        self.commands = []
        for target, values in (
            (config, dict(ADB_DEVICE="", PHONE_SERIAL="", PHONE_ADDRESS="")),
            (phone, dict(_selected="", _selected_serial="", _host=self.adb)),
        ):
            mock = patch.multiple(target, **values)
            mock.start()
            self.addCleanup(mock.stop)
        sleep = patch.object(phone.time, "sleep")
        sleep.start()
        self.addCleanup(sleep.stop)

    def adb(self, *args, timeout=15):
        self.commands.append(args)
        if args == ("devices",):
            return "List of devices attached\n" + "".join(f"{device}\tdevice\n" for device in self.online)
        if args == ("mdns", "services"):
            return "".join(f"adb-{serial}-suffix\t_adb-tls-connect._tcp\t{address}\n"
                           for address, serial in self.services.items())
        if args[0] == "connect":
            address = args[1]
            if address in self.services:
                self.online[address] = self.services[address]
            return ""
        if args[0] == "-s" and args[2:] == ("shell", "getprop", "ro.serialno"):
            return self.online[args[1]]
        self.fail(f"Unexpected adb command: {args}")

    def test_remembered_phone_reconnects_while_another_phone_is_online(self):
        config.PHONE_SERIAL = "first"
        config.PHONE_ADDRESS = "192.168.0.2:30000"
        self.online.update({"other-usb": "other", config.PHONE_ADDRESS: "other"})
        new_address = "192.168.0.8:40000"
        self.services[new_address] = "first"
        self.assertEqual(phone.ensure_device(wait=2), new_address)
        self.assertIn(("connect", new_address), self.commands)
        self.assertEqual(phone._target(), ["-s", new_address])

    def test_retry_keeps_original_physical_phone(self):
        self.online["usb"] = "first"
        phone.ensure_device(wait=0)
        del self.online["usb"]
        self.online["other-usb"] = "other"
        with self.assertRaisesRegex(phone.PhoneError, "Pair again only"):
            phone.ensure_device(wait=0)

    def test_ambiguous_phones_require_selection_but_duplicate_transports_do_not(self):
        self.online.update({"usb": "first", "192.168.0.8:40000": "first"})
        self.assertEqual(phone.ensure_device(wait=0), "usb")
        phone._selected = phone._selected_serial = ""
        self.online["other-usb"] = "other"
        with self.assertRaisesRegex(phone.PhoneError, "phone select"):
            phone.ensure_device(wait=0)

    def test_pairing_and_manual_connection_target_the_requested_endpoint(self):
        self.online["other-usb"] = "other"
        address = "192.168.0.8:40000"
        self.services[address] = "first"
        self.assertEqual(phone.ensure_device(wait=2, paired_host="192.168.0.8"), address)
        self.assertEqual(phone.ensure_device(wait=0, device=address), address)
        with patch("claude_tele_connect.onboard.save") as save:
            self.assertEqual(phone.select_device(address), address)
            save.assert_called_once_with({
                "CLAUDE_TELE_CONNECT_PHONE_SERIAL": "first",
                "CLAUDE_TELE_CONNECT_PHONE_ADDRESS": address,
                "CLAUDE_TELE_CONNECT_ADB_DEVICE": "",
            })


if __name__ == "__main__":
    main()
