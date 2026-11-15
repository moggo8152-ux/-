# Cardputer-Adv MicroPython 예제
# 부팅 시 와이파이에 붙고, GitHub(raw)에서 manifest.json 을 받아 버전을 확인합니다.
# 화면 출력은 보드에 M5 모듈이 있으면 쓰고, 없으면 REPL 출력으로 대체합니다.

import time
import json

try:
    import network
except ImportError:
    network = None

try:
    import urequests as requests
except ImportError:
    import requests

try:
    import M5  # M5Stack MicroPython 보드에서만 존재
except ImportError:
    M5 = None


def load_json(path, default=None):
    try:
        with open(path) as f:
            return json.load(f)
    except Exception:
        return default


def wifi_connect(ssid, password, timeout=20):
    if network is None:
        return False
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    if wlan.isconnected():
        return True
    wlan.connect(ssid, password)
    start = time.time()
    while not wlan.isconnected() and time.time() - start < timeout:
        time.sleep(1)
    return wlan.isconnected()


def http_get_json(url, timeout=15):
    try:
        r = requests.get(url, timeout=timeout)
        data = r.json()
        r.close()
        return data
    except Exception as e:
        print("fetch failed:", url, e)
        return None


def show(lines):
    text = "\n".join(str(x) for x in lines)
    print(text)
    if M5 is not None:
        try:
            M5.Lcd.fillScreen(0x000000)
            M5.Lcd.setTextColor(0xFFFFFF)
            M5.Lcd.setCursor(6, 6)
            M5.Lcd.print(text)
        except Exception as e:
            print("display error:", e)


def main():
    cfg = load_json("/flash/config.json") or load_json("config.json") or {}
    ssid = cfg.get("wifi", {}).get("ssid", "")
    pw = cfg.get("wifi", {}).get("password", "")
    upd = cfg.get("update", {})
    manifest_url = upd.get("manifest_url")

    show(["cardputer", "wifi connecting..."])
    ok = wifi_connect(ssid, pw)
    lines = ["cardputer", "wifi: " + ("OK" if ok else "FAIL")]
    if ok and manifest_url:
        m = http_get_json(manifest_url)
        if m:
            lines.append("remote ver: " + str(m.get("version")))
        else:
            lines.append("manifest: FAIL")
    show(lines)
    print("hello from cardputer")


if __name__ == "__main__":
    main()
