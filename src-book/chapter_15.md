# 15. Wireless Networking

Wireless networking is somewhat more complicated than traditional wired networking because radio waves are non-physical and shared across overlapping access points. Connecting to a wireless network requires identifying access points, negotiating security handshakes, and dynamically adapting to signal quality.

Slackware includes tools for low-level wireless inspection (`iwconfig`), security authentication daemons (`wpa_supplicant`), and full-featured connection managers (`NetworkManager`).


## 15.1 Inspecting Wireless Interfaces (`iwconfig`)

The traditional tool historically used to inspect wireless interface parameters in Slackware is **`iwconfig`**. When executed without arguments, `iwconfig` displays the status of all wireless network interface cards (WNICs) installed on your system.


```text

darkstar:~# iwconfig
lo        no wireless extensions.

eth0      no wireless extensions.

wlan0     IEEE 802.11  ESSID:"Sala"  
          Mode:Managed  Frequency:2.462 GHz  Access Point: C0:C9:E3:F4:7B:9C   
          Bit Rate=130 Mb/s   Tx-Power=30 dBm   
          Retry short limit:7   RTS thr:off   Fragment thr:off
          Encryption key:off
          Power Management:on
          Link Quality=63/70  Signal level=-47 dBm  
          Rx invalid nwid:0  Rx invalid crypt:0  Rx invalid frag:0
          Tx excessive retries:0  Invalid misc:1   Missed beacon:0

```

**Key Parameters Displayed by iwconfig**:

- **ESSID (Extended Service Set Identifier)**: The public name of the wireless network (e.g., "Sala").
- **Mode**: The operating mode of the card. Most clients operate in Managed mode (connecting to a central Access Point or router).
- **Frequency / Channel**: The specific radio frequency (e.g., 2.462 GHz corresponding to Channel 6) used for transmission.
- **Link Quality & Signal Level**: Indicates current radio signal strength and link stability.


Unlike wired networks, wireless networks are "fuzzy". Their borders are hard to define, and multiple networks may overlap one another. In order to avoid confusion, each wireless network has (hopefully) unique identifiers. The two most basic identifiers are the Extended Service Set Identifier (ESSID) and the channel or frequency for radio transmission. The ESSID is simply a name that identifies the wireless network in question; you may have heard it referred to as the "network name" or something similar.

Typical wireless networks operate on 11 different frequencies. In order to connect to even the most basic wireless network, you will have to setup these two pieces of information, and possibly others, before setting up things like the WNIC's IP address. Here you can see that my ESSID is set to "nest" and my laptop is transmitting at 2.432 GHz. This is all that is required to connect to an unencrypted wireless LAN. (For any of you out there expecting to come to my house and use my unencrypted wireless, you should know that you'll have to break a 2048-bit SSL key before the access point will let you communicate with my LAN.)

```text

darkstar:~# iwconfig wlan0 essid nest freq 2.432G

```

The `freq` and `channel` arguments control basically the same thing. You only need to use one. If you are unsure what frequency or channel to use, Slackware can usually figure this out for you.

```text

darkstar:~# iwconfig wlan0 essid nest channel auto

```

Now Slackware will attempt to connect to the strongest access point on the "nest" essid operating at any frequency.


## 15.2 NetworkManager

In modern Slackware releases (Slackware 15.0+), **NetworkManager** is the official, default solution for managing network connections on desktop workstations and laptops. 

While low-level tools like `iwconfig` can inspect wireless hardware status, modern Wi-Fi networks require complex security handshakes (**WPA2/WPA3 Personal and Enterprise**) and frequent switching between access points. NetworkManager handles all of these complexities automatically in the background.

NetworkManager provides three distinct ways to manage your wireless connections:


1. **Text User Interface: `nmtui` (Interactive Terminal UI)**

If you are working directly in a text-mode console (Runlevel 3) or simply prefer a terminal menu without typing long CLI syntax, Slackware includes **`nmtui`** (*NetworkManager Text User Interface*).

To launch the interactive menu, run as `root` (or regular user with appropriate permissions):

```bash
darkstar:~# nmtui
```

nmtui presents an intuitive, ncurses-based menu allowing you to:

- **Activate a connection**: Scan nearby Wi-Fi networks, select an ESSID, enter the WPA passphrase, and connect instantly.
- **Edit a connection**: Manually set static IPs, gateways, or custom DNS servers for specific Wi-Fi profiles.
- **Set system hostname**: Update your machine's hostname dynamically.


2. **Command Line Interface: nmcli**

For command-line power users, remote administration over SSH, or shell scripts, NetworkManager includes the nmcli tool.

Scanning Nearby Wi-Fi Networks:

```bash
darkstar:~# nmcli device wifi list
IN-USE  BSSID              SSID                   MODE   BAND     CHAN  RATE         SIGNAL  BARS  SECURITY  
*       C0:C9:E3:F4:7B:9C  Sala                   Infra  2.4 GHz  11    130 Mbit/s   100     ▂▄▆█  WPA2      
        C0:3D:D9:73:31:48  OFFICE                 Infra  2.4 GHz  11    130 Mbit/s   59      ▂▄▆_  WPA2      
        C0:3D:D9:73:31:4F  HO                     Infra  5 GHz    44    1170 Mbit/s  40      ▂▄__  WPA2      
```



**Connecting to a Protected Wi-Fi Network:**

```bash
darkstar:~# nmcli device wifi connect "Home-WiFi" password "YourSecretPassword"
Device 'wlan0' successfully activated with 'a1b2c3d4-e5f6-7890-abcd-1234567890ab'.
```

**Disconnecting or Deactivating Wi-Fi:**

```bash
darkstar:~# nmcli device disconnect wlan0
```


3. **Graphical System Tray Integration (KDE Plasma & XFCE)**

When booting into a graphical desktop (Runlevel 4), NetworkManager seamlessly integrates into your system tray:

- **KDE Plasma**: Managed via the native Plasma NM system tray applet. Clicking the network icon displays nearby Wi-Fi networks, signal strength meters, and one-click connection prompts.
- **XFCE**: Managed via nm-applet, providing a lightweight pop-up menu in the panel for managing wireless networks and VPN connections.

> **Persistence**:
> Connections configured through nmtui, nmcli, or graphical applets are automatically saved as persistent network profiles under /etc/NetworkManager/system-connections/. NetworkManager will automatically reconnect to known networks whenever they are within radio range.


## 15.2 NetworkManager & Modern Encryption (WPA2/WPA3)

In the early days of wireless networking, access points used basic protocols like WEP (Wired Equivalent Protection). However, due to severe security flaws in WEP, modern Wi-Fi networks exclusively use robust encryption standards such as **WPA2** and **WPA3**.

Because legacy utilities like `iwconfig` cannot negotiate complex WPA2/WPA3 handshakes directly, modern Slackware (Slackware 15.0+) relies on **NetworkManager** to handle wireless authentication, security handshakes, and access point connections seamlessly.

