# 25. Sound System

Configuring and managing sound on a Linux system has evolved significantly over the years. Modern Linux distributions handle audio through a layered architecture: low-level kernel drivers interface directly with the physical sound hardware, while user-space sound servers manage stream mixing, per-application volume levels, and dynamic device switching.

Slackware Linux provides a clean, robust audio infrastructure. It includes the foundational **ALSA (Advanced Linux Sound Architecture)** drivers and utilities, the widely used **PulseAudio** sound server, and the modern **PipeWire** multimedia processing graph framework. Whether operating in a headless terminal session or running a full desktop environment like KDE Plasma or XFCE, Slackware gives you complete control over your sound subsystem.


## 25.1 Audio Architecture: ALSA, PulseAudio, and PipeWire

To effectively manage sound in Slackware, it is helpful to understand how the audio subsystem layers interact with one another. Audio processing flows from application software down through user-space sound servers to the kernel drivers and physical sound hardware.

**Subsystem Layer Overview**

| Layer | Component / Package | Primary Responsibility |
| :--- | :--- | :--- |
| **Applications** | Media Players, Web Browsers, Games | Generate audio streams and send playback requests. |
| **Sound Server** | `pipewire` / `pulseaudio` | Mixes multiple streams, manages per-application volume, routes streams across devices. |
| **ALSA Library** | `alsa-lib` (`libasound.so`) | User-space API providing a standardized interface for sound hardware. |
| **Kernel Subsystem**| Linux Kernel ALSA Drivers (`/dev/snd/*`) | Interfaces directly with physical sound card chipsets and hardware registers. |
| **Hardware** | PCI/USB/HDMI Audio Devices | Physical DACs, speakers, and microphone hardware. |


### 25.1.1 Advanced Linux Sound Architecture (ALSA)

At the foundation of Linux audio is **ALSA**. ALSA is integrated directly into the Linux kernel and provides hardware drivers for sound cards, audio interfaces, and onboard chipsets. 

Key components of ALSA include:

* **Kernel Drivers**: Provide raw device communications with sound hardware.
* **Device Nodes (`/dev/snd/*`)**: Standard UNIX character device interfaces created by kernel udev rules (e.g., `/dev/snd/pcmC0D0p` for PCM playback on Card 0, Device 0).
* **User-Space Library (`alsa-lib`)**: Provides a unified API (`libasound.so`) so applications can transmit audio data without interacting with raw kernel ioctls directly.
* **Utilities (`alsa-utils`)**: Command-line tools such as `alsamixer`, `amixer`, `alsactl`, and `aplay`.


### 25.1.2 PulseAudio

While ALSA manages hardware drivers efficiently, classic ALSA applications traditionally locked hardware devices exclusively to a single application stream. **PulseAudio** acts as a user-space sound server sitting on top of ALSA.

PulseAudio introduces several key capabilities:
* **Multi-Application Mixing**: Blends audio from multiple applications simultaneously into a single ALSA output.
* **Per-Application Volume Control**: Allows adjusting the volume level of a web browser independently from a media player or video game.
* **Dynamic Device Switching**: Seamlessly reroutes playing audio from laptop speakers to USB headsets or HDMI monitors upon connection.
* **Network Transparency**: Enables streaming audio playback across local network connections to remote PulseAudio servers.


### 25.1.3 PipeWire & WirePlumber

Slackware 15.0+ includes **PipeWire**, a next-generation multimedia processing framework, along with **WirePlumber** as its session and policy manager.

PipeWire aims to unify Linux audio processing by offering:
* **Ultra-Low Latency**: Designed for professional audio engineering, matching the performance of JACK.
* **PulseAudio & JACK Emulation**: Drop-in compatibility wrappers (`pipewire-pulse` and `pipewire-jack`) that allow existing applications to run transparently on top of PipeWire without modification.
* **Unified Audio and Video Graph**: Manages both audio streams and video streams (such as Wayland screen sharing and camera captures) under a single secure graph model.


## 25.2 User Permissions and the `audio` Group

Access to sound hardware in Linux is governed by standard file permissions on character device nodes in `/dev/snd/`. 

```bash
darkstar:~# ls -l /dev/snd/
total 0
drwxr-xr-x  2 root root       80 dez  5 05:19 by-path
crw-rw----+ 1 root audio 116,  4 dez  5 08:19 controlC0
crw-rw----+ 1 root audio 116,  8 dez  5 08:19 controlC1
crw-rw----+ 1 root audio 116,  3 dez  5 08:19 hwC0D0
crw-rw----+ 1 root audio 116,  7 dez  5 08:19 hwC1D0
crw-rw----+ 1 root audio 116,  2 dez  5 08:19 pcmC0D3p
crw-rw----+ 1 root audio 116,  6 dez  5 08:19 pcmC1D0c
crw-rw----+ 1 root audio 116,  5 dez  6 21:07 pcmC1D0p
crw-rw----+ 1 root audio 116,  1 dez  5 05:19 seq
crw-rw----+ 1 root audio 116, 33 dez  5 08:19 timer
```

All sound device nodes belong to the **`audio`** system group. If a user account does not have read/write access to these devices, sound applications will fail to initialize audio hardware or produce output.

### 25.2.1 Granting User Audio Access

When creating new user accounts with Slackware's standard `adduser` command, the user is automatically prompted to join standard supplementary groups, including `audio`.

To manually grant sound permissions to an existing user account, execute as `root`:

```bash
darkstar:~# usermod -aG audio username
```

> **Note:** Permissions take effect upon the user's next login session. You can verify active group memberships at any time by running `groups`.


## 25.3 Command-Line Audio Management & Initialization

Slackware provides comprehensive command-line utilities to inspect channels, adjust master volume levels, and save audio configurations permanently across system reboots.

### 25.3.1 `alsamixer` (Interactive Console Mixer)

The primary tool for managing low-level ALSA sound levels is **`alsamixer`**, an interactive ncurses console application.

Launch `alsamixer` from any terminal prompt:

```bash
darkstar:~# alsamixer
```

#### Key `alsamixer` Navigation and Controls:
* **Left / Right Arrow Keys**: Select an audio channel (e.g., Master, Headphone, Speaker, PCM).
* **Up / Down Arrow Keys**: Increase or decrease volume levels for the selected channel.
* **`M` Key**: Toggle Mute/Unmute for the selected channel (`OO` indicates unmuted; `MM` indicates muted).
* **`F6` Key**: Select a different physical sound card if your system has multiple audio devices.
* **`F3` / `F4` / `F5` Keys**: Switch view modes between Playback, Capture, and All channels.
* **`Esc` Key**: Exit `alsamixer`.


![image](img/alsa-mixer.png)



### 25.3.2 `amixer` (Non-Interactive Command-Line Controls)

For shell scripts or fast terminal shortcuts without launching a graphical UI, use **`amixer`**:

* **Set Master volume to 80%:**
  ```bash
  darkstar:~# amixer set Master 80%
  ```
* **Mute or Unmute the Master channel:**
  ```bash
  darkstar:~# amixer set Master mute
  darkstar:~# amixer set Master unmute
  ```
* **Increase Master volume by 5%:**
  ```bash
  darkstar:~# amixer set Master 5%+
  ```


### 25.3.3 Persistent ALSA State: `alsactl` and `/etc/rc.d/rc.alsa`

Modifications made in `alsamixer` or `amixer` take effect immediately in kernel memory. However, to ensure that volume levels and channel states persist across reboots, Slackware uses **`alsactl`** and the startup script **`/etc/rc.d/rc.alsa`**.

* **Save active mixer states to disk:**
  ```bash
  darkstar:~# alsactl store
  ```
  This saves channel states to `/var/lib/alsa/asound.state`.

* **Restore mixer states from disk:**
  ```bash
  darkstar:~# alsactl restore
  ```

During system boot and shutdown, `/etc/rc.d/rc.alsa` automatically runs `alsactl restore` and `alsactl store` respectively, provided the script is set to executable (`chmod +x /etc/rc.d/rc.alsa`).


### 25.3.4 Command-Line Sound Server Control: `pamixer` and `wpctl`

When running PulseAudio or PipeWire, command-line volume controls can also be executed via sound server tools:

* **Using `pamixer` (PulseAudio CLI Mixer):**
  ```bash
  darkstar:~# pamixer --get-volume
  darkstar:~# pamixer --set-volume 75
  darkstar:~# pamixer --toggle-mute
  ```
* **Using `wpctl` (WirePlumber Control):**
  ```bash
  darkstar:~# wpctl status
  darkstar:~# wpctl set-volume @DEFAULT_AUDIO_SINK@ 75%
  ```

  
## 25.4 Desktop Volume Control & Graphical Tools

Slackware's desktop environments provide rich graphical front-ends to manage sound output, audio inputs, and per-application volume sliders seamlessly.

### `pavucontrol` (PulseAudio Volume Control)

The definitive GTK graphical mixer for PulseAudio and PipeWire is **`pavucontrol`**.

Launch `pavucontrol` from your application menu or shell prompt:

```bash
darkstar:~$ pavucontrol
```

`pavucontrol` divides audio management into five intuitive tabs:
1. **Playback**: Shows active applications producing sound. You can drag volume sliders for individual applications independently.
2. **Recording**: Displays applications capturing audio from microphones or line inputs.
3. **Output Devices**: Manages physical speakers, headphones, and HDMI audio outputs, allowing you to set master output levels and select default devices.
4. **Input Devices**: Controls microphone gain levels and input sources.
5. **Configuration**: Configures hardware sound card profiles (e.g., Stereo Duplex, 5.1 Surround, or Digital Passthrough via S/PDIF).


### 25.4.1 Desktop Environment Integration

Both flagship desktop environments included in Slackware feature native system tray integrations:

* **KDE Plasma (`plasma-pa`)**: Integrated into the Plasma system tray notification area. Clicking the speaker icon reveals volume sliders for active playback streams, output device selectors, and quick-mute toggles.
* **XFCE (`xfce4-pulseaudio-plugin`)**: A lightweight panel plugin providing an interactive sound menu, multimedia keyboard key bindings (Volume Up, Volume Down, Mute), and one-click launching of `pavucontrol`.

