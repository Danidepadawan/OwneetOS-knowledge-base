---
type: technical-analysis
description: "Turning the console on from fully off (S5) with the controller: a certified smart plug with an ESP32 listens to the controller's Bluetooth LE signal and powers the PC, whose firmware starts it when power comes back. Requirements, checks, risks and a draft script."
tags: [technical-analysis, power, controller, hardware]
---
# Power on with a smart plug

A workaround agreed by the owner on 2026-12-22 to turn the console on **from fully off (S5)**, not from sleep, with
the controller's Guide button, as a console does. Researched by the owner in a separate chat (2026-12-22); summarised
here. **[[wave-2]] item 25** (owner, 2026-12-22; Jira `SCRUM-19`); **OwneetOS provides as much as it can, so that the feature is plug and
play**, never against a product's terms of use or the law ([[legal]]). Waking from sleep with
Guide is another item ([[wave-2]] 22, [[step-6.10-waking-the-console-with-the-controller]]).

## How it works

1. In the PC's firmware: **"Restore on AC Power Loss" = "Power On"** (also named "AC Back" or "Power On After Power
   Fail"): the PC starts as soon as power comes back.
2. The PC is plugged into a **certified commercial smart plug with a programmable ESP32** and power metering.
3. A script on the plug **listens passively to Bluetooth LE advertising** (it never connects to the controller, which
   stays paired with the PC). When it sees the controller's address, it switches the plug on and the PC starts.
4. The same script **cuts power only when the PC is already off**: power below a threshold for N seconds after the
   user turned the console off. Without the cut, "Restore on AC Power Loss" does not fire the next time.
5. After the cut, a **cooldown** ignores the controller: still on and looking for the PC, it would start it again at
   once.

**Safety:** no home-made relays on mains voltage; the power side is always a certified commercial plug.

## The plug

- **ESP32 with Bluetooth LE.** ESP8266 plugs have no Bluetooth; many cheap Tuya plugs now use Beken (BK72xx) chips
  with little or no BLE support: avoided.
- **Code running on the plug:**
  - **Option A (preferred):** Shelly Gen2/Gen3 plugs (Plus Plug S, Plus Plug IT, Plug S Gen3): their own firmware
    runs **Scripts** (mJS) with a BLE scanner, no reflashing. To check on the exact model: Scripts and the BLE
    scanner supported, Italian socket.
  - **Option B:** an ESP32 plug flashed with ESPHome (`esp32_ble_tracker`, `on_ble_advertise` filtered by address)
    and its power sensor (HLW8012, BL0937 or CSE7766). To check: really ESP32, flashable without opening it.
- **Power metering (W)**: needed to know that the PC is off.
- **Rating:** about 10 A or more.

## Checks before relying on it

1. **The controller advertises over BLE with a stable address.** Recent Xbox Series controllers use BLE and should
   work (a similar ESP32 project: `github.com/dexikdex/ESP32-BC250-LOP_PSU-PowerON-Xbox`); DualSense and other
   classic-Bluetooth controllers almost certainly do not. Test: a scan-only script on the plug, or a BLE scanner app
   on a phone; press Guide and check the same address shows up every time (a random private address cannot be
   filtered).
2. **The firmware has the AC power option**, set to Power On. Test: PC off, unplug, plug back: it starts by itself.
3. **Off and on draw clearly different power** (off usually 1-5 W, more with lights or always-powered USB; on and
   idle, tens of watts): the threshold sits between them.
4. **Standby is lost:** with the PC off, no USB charging and no Wake-on-LAN.
5. **Power is never cut while the PC runs:** only after the power stays low for the set time; tested with a game
   running and with the console idle.

## Risks for the project

- A wrong threshold would cut power to a running console: the user's disks are at stake ([[user-data]]). An idea to
  weigh: the console tells the plug when it shuts down, instead of the plug guessing from the power.
- Third-party products (Shelly, Xbox) are named only to say what works ([[legal]]: no logos, no endorsement).
- Setting the plug up needs a phone or a computer, not the console's controller ([[product-invariants]] concerns the
  console; this is an optional accessory): to be weighed with the owner.

## Draft script (Shelly, mJS: ES5 only, no arrow functions or classes)

From the owner's chat, **not checked against Shelly's API documentation yet** (`BLE.Scanner.Subscribe` / `Start`,
`Shelly.getComponentStatus`, the field `apower`):

```js
let CFG = {
  mac: "aa:bb:cc:dd:ee:ff", // the controller's address, lower case
  offBelowW: 10,            // below this power the PC counts as off
  offAfterS: 60,            // seconds below the threshold before power is cut
  cooldownS: 120            // after the cut, the controller is ignored
};

let lowSince = 0;
let offAt = 0;

BLE.Scanner.Subscribe(function (ev, res) {
  if (ev !== BLE.Scanner.SCAN_RESULT || res.addr !== CFG.mac) return;
  if (Shelly.getUptimeMs() - offAt < CFG.cooldownS * 1000) return;
  let st = Shelly.getComponentStatus("switch:0");
  if (!st.output) {
    print("Controller seen: turning the PC on");
    Shelly.call("Switch.Set", { id: 0, on: true });
  }
});

BLE.Scanner.Start({ duration_ms: BLE.Scanner.INFINITE_SCAN, active: false });

Timer.set(5000, true, function () {
  let st = Shelly.getComponentStatus("switch:0");
  if (!st.output || st.apower >= CFG.offBelowW) { lowSince = 0; return; }
  if (lowSince === 0) lowSince = Shelly.getUptimeMs();
  if (Shelly.getUptimeMs() - lowSince > CFG.offAfterS * 1000) {
    Shelly.call("Switch.Set", { id: 0, on: false });
    offAt = Shelly.getUptimeMs();
    lowSince = 0;
  }
});
```

Still to do: check the API names against Shelly's documentation, a scan-only script that prints addresses and signal
strength (RSSI) to find the controller, optionally a minimum RSSI (ignore controllers in other rooms), optionally the
ESPHome version (option B).
