# 26. Bluetooth Configuration and Management

Bluetooth is the standard wireless protocol for short-range communication, used extensively to connect peripherals such as mice, keyboards, wireless headphones, audio receivers, and smartphones. In modern Slackware (Slackware 15.0+), Bluetooth support is provided by the official Linux Bluetooth protocol stack, **BlueZ**, alongside modular system scripts, desktop integration daemons, and audio routing infrastructure.

This chapter details how Bluetooth functions in Slackware, covering kernel daemon initialization, command-line control with `bluetoothctl`, graphical desktop management tools, audio profile configuration, and troubleshooting procedures.


## 26.1 The BlueZ Architecture & System Initialization

The foundational layer for Bluetooth in Linux is **BlueZ**, which provides kernel driver interfaces, socket protocol implementations, system daemons (`c`), and user-space management utilities.

In Slackware, the primary packages supplying Bluetooth support include:
* **`bluez`**: Core libraries, the central `bluetoothd` daemon, system configuration files, and `bluetoothctl`.
* **`bluez-firmware`**: Firmware binaries required by various hardware chipsets (Intel, Broadcom, Realtek, Atheros) to initialize Bluetooth radio controllers.


## 26.2 Enabling the Bluetooth Service

By default, the Bluetooth initialization script (`/etc/rc.d/rc.bluetooth`) may not be marked as executable.

To enable Bluetooth support at system boot, make the initialization script executable as `root`:

```bash
darkstar:~# chmod +x /etc/rc.d/rc.bluetooth
```

To start or stop the Bluetooth daemon immediately without rebooting:

```bash
# Start the Bluetooth daemon:
darkstar:~# /etc/rc.d/rc.bluetooth start

# Stop the Bluetooth daemon:
darkstar:~# /etc/rc.d/rc.bluetooth stop

# Restart the Bluetooth daemon:
darkstar:~# /etc/rc.d/rc.bluetooth restart
```


### 26.2.1 Managing Wireless Radio States with `rfkill`

Before configuring Bluetooth devices, ensure that your Bluetooth radio is powered on and not disabled by a hardware switch or software lock. The **`rfkill`** utility manages wireless transmitter states across Linux.

To inspect the status of all wireless transmitters on your system:

```bash
darkstar:~# rfkill list
0: acer-wireless: Wireless LAN
        Soft blocked: no
        Hard blocked: no
1: acer-bluetooth: Bluetooth
        Soft blocked: no
        Hard blocked: no
2: phy0: Wireless LAN
        Soft blocked: no
        Hard blocked: no
10: hci0: Bluetooth
        Soft blocked: no
        Hard blocked: no
```

If the Bluetooth radio (`hci0`) displays `Soft blocked: yes`, unblock it using `rfkill`:

```bash
darkstar:~# rfkill unblock bluetooth
```


## 26.3 Command-Line Management with `bluetoothctl`

The primary tool for interacting with the BlueZ daemon from the command line is **`bluetoothctl`**. It provides an interactive shell for discovering, pairing, trusting, and connecting Bluetooth devices.


### 26.3.1 Interactive Pairing Workflow

To begin, launch `bluetoothctl` as `root` (or as a regular user belonging to the `plugdev` group):

```bash
darkstar:~# bluetoothctl
[NEW] Media /org/bluez/hci0 
        SupportedUUIDs: 0000110a-0000-1000-8000-00805f9b34fb
        SupportedUUIDs: 0000110b-0000-1000-8000-00805f9b34fb
Agent registered
[bluetooth]#
```

Inside the interactive prompt, follow these standard steps to pair and connect a Bluetooth device:

**Step 1: Power On the Controller**

Ensure the local Bluetooth controller is active:

```text
[bluetooth]# power on
Changing power on succeeded
```

**Step 2: Register the Security Agent**

Enable the default security agent to handle PIN codes and pairing confirmations:

```text
[bluetooth]# agent on
Agent is already registered
[bluetooth]# default-agent
Default agent request successful
```

**Step 3: Scan for Nearby Devices**

Put your Bluetooth peripheral (e.g., wireless headphones or mouse) into discovery mode, then start scanning:

```text
[bluetooth]# scan on
SetDiscoveryFilter success
Discovery started
[CHG] Controller B8:1E:A4:F0:E3:7A Discovering: yes
[NEW] Device 24:D2:F9:A0:51:A2 24-D2-F9-A0-51-A2
[NEW] LE /org/bluez/hci0/dev_24_D2_F9_A0_51_A2
[NEW] Device 3F:41:86:C6:E0:B0 3F-41-86-C6-E0-B0
[NEW] LE /org/bluez/hci0/dev_3F_41_86_C6_E0_B0
[NEW] Device 07:5C:9E:74:1C:F2 07-5C-9E-74-1C-F2
[NEW] LE /org/bluez/hci0/dev_07_5C_9E_74_1C_F2
[NEW] Device 15:11:5A:AB:FB:E4 15-11-5A-AB-FB-E4
[NEW] LE /org/bluez/hci0/dev_15_11_5A_AB_FB_E4
[CHG] Device 07:5C:9E:74:1C:F2 RSSI: 0xffffffb6 (-74)
[CHG] Device 15:11:5A:AB:FB:E4 RSSI: 0xffffffab (-85)
[CHG] Device 15:11:5A:AB:FB:E4 RSSI: 0xffffffb6 (-74)
[CHG] Device 15:11:5A:AB:FB:E4 RSSI: 0xffffffac (-84)
[NEW] Device 70:03:E2:85:72:B4 70-03-E2-85-72-B4
[NEW] LE /org/bluez/hci0/dev_70_03_E2_85_72_B4
[NEW] Device 17:AA:D7:F7:EB:EB 17-AA-D7-F7-EB-EB
[NEW] LE /org/bluez/hci0/dev_17_AA_D7_F7_EB_EB
[NEW] Device 0A:73:1A:9A:82:28 0A-73-1A-9A-82-28
[NEW] LE /org/bluez/hci0/dev_0A_73_1A_9A_82_28
[NEW] Device 62:EA:FE:FF:67:8B 62-EA-FE-FF-67-8B
[NEW] LE /org/bluez/hci0/dev_62_EA_FE_FF_67_8B
[CHG] Device 07:5C:9E:74:1C:F2 RSSI: 0xffffffaa (-86)
```

Once your device's MAC address appears in the console, you can turn off scanning:

```text
[bluetooth]# scan off
Discovery stopped
```

**Step 4: Pair with the Device**
Initiate pairing using the target device's MAC address:

```text
[bluetooth]# pair 04:CB:88:12:34:56
Attempting to pair with 04:CB:88:12:34:56
[CHG] Device 04:CB:88:12:34:56 Connected: yes
[CHG] Device 04:CB:88:12:34:56 Paired: yes
Pairing successful
```

**Step 5: Trust the Device**

Trusting a device ensures that Slackware will automatically reconnect to it in future sessions whenever the device is powered on and within range:

```text
[bluetooth]# trust 04:CB:88:12:34:56
[CHG] Device 04:CB:88:12:34:56 Trusted: yes
Changing 04:CB:88:12:34:56 trust succeeded
```

**Step 6: Connect to the Device**

Establish the active connection link:

```text
[bluetooth]# connect 04:CB:88:12:34:56
Attempting to connect to 04:CB:88:12:34:56
Connection successful
[Wireless Headset]#
```

To exit the interactive prompt at any time, type `exit` or `quit`.



### 26.3.2 Quick CLI Commands (Non-Interactive)

You can also pass commands directly to `bluetoothctl` without entering the interactive shell, which is particularly useful for scripting:

```bash
# Display paired devices:
darkstar:~# bluetoothctl devices

# Connect to a trusted device directly:
darkstar:~# bluetoothctl connect 04:CB:88:12:34:56

# Disconnect a device:
darkstar:~# bluetoothctl disconnect 04:CB:88:12:34:56
```

## 26.4 Graphical Bluetooth Managers

For desktop sessions (Runlevel 4), Slackware includes graphical Bluetooth managers that integrate directly into system tray panels.



### 26.4.1 Blueman (`blueman-manager` / `blueman-applet`)

**Blueman** is a GTK-based Bluetooth manager that serves as the default manager for XFCE, Window Maker, Fluxbox, and lightweight desktop environments.

* **System Tray Applet (`blueman-applet`):** Runs automatically in desktop sessions, displaying a Bluetooth icon in the system panel.
* **Manager Window (`blueman-manager`):** Provides a visual interface to search for devices, initiate pairing, assign device aliases, and manage connections.

```bash
darkstar:~# blueman-manager
```

Features provided by Blueman include:
* One-click pairing and audio profile switching.
* File transfers via OBEX protocol.
* Network tethering (PAN / DUN profiles).


### 26.4.2 KDE BlueDevil (`bluedevil`)

For users running the **KDE Plasma** desktop environment, Bluetooth management is integrated seamlessly via **BlueDevil** and the `bluedevil-wizard`.

* **System Tray Integration:** Clicking the Bluetooth widget in the KDE Plasma panel displays connected devices, battery levels, and audio output controls.
* **Graphical Wizard:** A step-by-step pairing wizard automatically handles PIN matching for keyboards and audio headsets.



## 26.5 Bluetooth Audio Integration and File Transfer

### 26.5.1 Bluetooth Audio Profiles (A2DP vs. HFP/HSP)

Bluetooth audio devices operate using specific profiles:
1. **A2DP (Advanced Audio Distribution Profile):** High-quality, one-way stereo audio streaming. Used for listening to music and media playback.
2. **HFP/HSP (Hands-Free Profile / Headset Profile):** Two-way mono audio designed for voice calls, providing simultaneous microphone input and lower-fidelity audio output.

In Slackware 15.0+, audio routing for Bluetooth devices is handled automatically by **PipeWire** or **PulseAudio**.

Once a Bluetooth headset is paired and connected via `bluetoothctl` or a graphical applet, it automatically registers as an available audio sink and source. You can switch between A2DP (stereo music) and HFP (headset microphone) modes using **`pavucontrol`** (PulseAudio Volume Control) or the desktop audio panel applet under the **Configuration** tab.



### 26.5.2. File Transfer via OBEX

BlueZ supports file transfers over Bluetooth using the **OBEX (Object Exchange)** protocol.

* **Receiving Files:** When a paired smartphone sends a file to your Slackware system, `blueman-applet` or KDE's BlueDevil will display a desktop notification prompting you to accept or decline the incoming transfer.
* **Sending Files:** Files can be sent to paired devices using `blueman-sendto` or via the right-click menu in KDE Dolphin / XFCE Thunar file managers.



## 26.6 Troubleshooting and Firmware

If you encounter issues initializing or connecting to Bluetooth devices in Slackware, consult the following troubleshooting steps:

### 26.6.1 Bluetooth Adapter Not Detected

If `bluetoothctl` reports `No default controller available`, verify that your hardware adapter is recognized on the USB or PCIe bus:

```bash
# Check USB Bluetooth dongles:
darkstar:~# lsusb | grep -i bluetooth

# Check PCIe wireless/Bluetooth combo cards:
darkstar:~# lspci | grep -i network
```

### 26.6.2 Missing Controller Firmware

Many integrated Wi-Fi/Bluetooth combo cards (especially Intel and Broadcom chips) require proprietary firmware loaded by the kernel at boot. Ensure the `bluez-firmware` and `kernel-firmware` packages are installed:

```bash
darkstar:~# ls /var/log/packages/bluez-firmware*
darkstar:~# ls /var/log/packages/kernel-firmware*
```

Check `dmesg` for missing firmware errors:

```bash
darkstar:~# dmesg | grep -i bluetooth
```

### 26.6.3 Restarting the Daemon

If device discovery or authentication stops responding, restart the Bluetooth service and reset the controller:

```bash
darkstar:~# /etc/rc.d/rc.bluetooth restart
darkstar:~# bluetoothctl power off
darkstar:~# bluetoothctl power on
```
