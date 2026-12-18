"""Send the recognised person's number to the micro:bit over USB serial.

If no micro:bit is plugged in (or the port cannot be opened) the sender
falls back to "mock" mode and just prints the value. This means the demo
always runs on screen for the report screenshots, even without hardware.
"""
import time

import config

try:
    import serial
    from serial.tools import list_ports
    _HAS_SERIAL = True
except Exception:
    _HAS_SERIAL = False


def _detect_microbit_port():
    if not _HAS_SERIAL:
        return None
    for p in list_ports.comports():
        desc = (p.description or "").lower()
        hwid = (p.hwid or "").lower()
        if "micro" in desc or "daplink" in desc or "mbed" in desc:
            return p.device
        # On Windows the DAPLink interface is often reported as a generic
        # "USB Serial Device", so match ARM's vendor/product id instead.
        if "vid:pid=0d28:0204" in hwid:
            return p.device
    return None


class SerialSender:
    def __init__(self, port=None):
        self._ser = None
        self._mock = True
        self._last = None

        if not _HAS_SERIAL:
            print("[serial] pyserial not installed -> mock mode")
            return

        target = port or config.SERIAL_PORT
        if target == "auto":
            target = _detect_microbit_port()
            if target is None:
                print("[serial] no micro:bit found -> mock mode")
                return

        try:
            self._ser = serial.Serial(target, config.SERIAL_BAUDRATE,
                                      timeout=config.SERIAL_TIMEOUT)
            time.sleep(2)  # let the micro:bit reset after the USB connection
            self._mock = False
            print(f"[serial] connected to {target} @ {config.SERIAL_BAUDRATE}")
        except Exception as e:
            print(f"[serial] could not open {target}: {e} -> mock mode")

    def send_number(self, number):
        if number == self._last:
            return  # avoid spamming the board with the same value
        self._last = number
        payload = f"{number}\n".encode("ascii")
        if self._mock:
            print(f"[serial:mock] -> {number}")
            return
        try:
            self._ser.write(payload)
            self._ser.flush()
        except Exception as e:
            print(f"[serial] write failed: {e}")

    @property
    def is_mock(self):
        return self._mock

    def close(self):
        if self._ser is not None:
            try:
                self._ser.close()
            except Exception:
                pass
