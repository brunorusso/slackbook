# 7. The X Window System

## 7.1 What Is (And Isn't) X


Eons ago, computer terminals came with a screen, a keyboard, and not much else. Mice had not come into common use and everything was driven by text menus. Then came the Graphical User Interface (GUI), and the computing world was changed forever. Today, users are accustomed to moving a cursor across a screen, clicking on icons, and launching applications with rich animations. However, UNIX systems predated graphical desktops by years, so GUIs were added to the operating system as a modular layer. 

For many years, Linux and its UNIX predecessors were primarily operated purely from command-line terminals. Today, it is far more common for users to prefer their desktop computers equipped with a modern, responsive GUI—and historically, all of these Linux GUIs run on top of **`X`**.

So what is X? Is it the desktop with the wallpaper and icons? Is it the application menu? Is it the window manager? Does it mark the spot? The answer to all of these is a resounding "no". While there are many components to a graphical environment, X is the most fundamental protocol and display server. 

X is the system application that receives input events from your mouse, keyboard, touchscreen, and peripheral devices. It is the application that communicates directly with your graphics hardware (via kernel mode setting) to render pixels on your display. In short, X provides the graphical layer between your hardware and your software: all graphical applications simply talk to `X`, and `X` talks to your hardware.


**Nomenclature & The Modern Display Landscape**

X is known by several names across documentation and system utilities: **X11**, **Xorg**, **X Window System**, **X11R6**, and **X Version 11**. Whatever name you encounter, understand that they all refer to the standard X11 display server architecture.

> **Modern Context: X11 and Wayland**  
> While X11 (via the **X.Org Server**) remains a mature and fully supported foundation in Slackware Linux, modern Linux desktop environments (such as KDE Plasma) also offer support for **Wayland**. 
> **Wayland** is a modern display server protocol designed to simplify window composition and direct rendering. However, X11 remains the default fallback and primary display server for legacy compatibility across Slackware installations.



## 7.2 Configuring the X Server

Once upon a time, configuring X was a difficult and tedious process that often required manual calculation of monitor horizontal and vertical sync rates. Today, X is substantially more user-friendly. Thanks to **Kernel Mode Setting (KMS)** and modern hardware auto-detection, most users will not need to create or edit an X configuration file at all—Slackware automatically detects your GPU, monitors, keyboard, and pointing devices upon startup.

However, if your system requires custom tweaks (such as setting custom monitor layouts, enabling touchpad options, or configuring graphics drivers), X.Org provides a modular configuration system.


**Configuration Hierarchy: `/usr/share` vs `/etc`**

Modern X.Org split its configuration into drop-in snippet files rather than using a single, monolithic `/etc/X11/xorg.conf` file:

* **`/usr/share/X11/xorg.conf.d/`**: Contains vendor and distribution default configuration files shipped by Slackware packages (such as `40-libinput.conf`). These files should not be edited directly, as system updates may overwrite them.
* **`/etc/X11/xorg.conf.d/`**: The dedicated directory for administrator customizations and overrides. Any file with a `.conf` extension placed here will take precedence over system defaults.
* **`/etc/X11/xorg.conf`**: The legacy monolithic configuration file. While still supported if present, its use is discouraged in favor of modular snippets in `/etc/X11/xorg.conf.d/`.


**Modern Input Device Configuration (`libinput`)**

Slackware standardizes on **`libinput`** as the unified driver for touchpads, mice, keyboards, and touchscreens, replacing older legacy drivers like `synaptics` and `evdev`.

For example, to enable tap-to-click and two-finger natural scrolling on a laptop touchpad, you can create a custom snippet at `/etc/X11/xorg.conf.d/30-touchpad.conf`:

```text
Section "InputClass"
    Identifier "Touchpad Overrides"
    MatchIsTouchpad "on"
    Driver "libinput"
    Option "Tapping" "on"
    Option "NaturalScrolling" "true"
    Option "ScrollMethod" "twofinger"
EndSection
```

By keeping settings separated into distinct `.conf` files within `/etc/X11/xorg.conf.d/`, managing and troubleshooting your X display configuration becomes clean and modular.

## 7.3 Choosing a Window Manager & Desktop Environment

Slackware Linux includes a diverse selection of window managers and full-featured desktop environments. 

* **Window Managers (WMs):** Applications responsible for drawing window frames, handling window placement, resizing, and managing virtual desktops (such as **Fluxbox**, **Blackbox**, **WindowMaker**,  **FVWM2**,  **TWM**, and **MWM**). Window managers are lightweight, highly responsive, and ideal for resource-constrained systems or minimalists who prioritize speed.
* **Desktop Environments (DEs):** Comprehensive graphical suites that include a window manager alongside integrated taskbars, desktop icons, file managers, control panels, and applets. Slackware officially ships with two primary desktop environments:
  * **KDE Plasma:** A modern, feature-rich desktop environment offering extensive customization and advanced visual capabilities.
  * **XFCE:** A fast, lightweight desktop environment that balances low memory usage with a traditional, intuitive desktop layout.

  
Which environment you choose is entirely up to your personal preference and hardware capabilities.

Selecting Your Desktop Session with `xwmconfig`

The standard tool for selecting your default graphical environment in Slackware is **`xwmconfig`**.

![image](img/xwmconfig.png)

When executed from a user shell prompt, `xwmconfig` opens an interactive menu listing all window managers and desktop environments currently installed on your system:

```text
darkstar:~# xwmconfig
```


**How `xwmconfig` Works Under the Hood**

When you select an environment in `xwmconfig`, the utility updates or creates a symbolic link named `~/.xinitrc` in your home directory, pointing to the corresponding startup script located in `/etc/X11/xinit/`:

- /etc/X11/xinit/xinitrc.blackbox
- /etc/X11/xinit/xinitrc.fvwm2
- /etc/X11/xinit/xinitrc.mwm
- /etc/X11/xinit/xinitrc.wmaker
- /etc/X11/xinit/xinitrc.fluxbox
- /etc/X11/xinit/xinitrc.kde 
- /etc/X11/xinit/xinitrc.twm
- /etc/X11/xinit/xinitrc.xfce

When you launch X from a text console using the `startx` command, X executes your `~/.xinitrc` file to load your chosen desktop environment.


## 7.4 Setting Up a Graphical Login (Runlevel 4)

By default, when you boot your Slackware Linux system, you are presented with a text-mode console login prompt on a virtual terminal (`tty1`). This text-first approach is lightweight, reliable, and more than adequate for servers or users who prefer launching graphical sessions manually using `startx`.

However, if your computer is primarily used as a desktop or workstation, you may prefer Slackware to boot directly into a graphical login screen. Fortunately, configuring Slackware for a graphical login is straightforward.


**Understanding SysV Init Runlevels**

Slackware uses the traditional **System V (SysV) init** system. The init daemon controls system startup and operating states known as **runlevels**:

* **Runlevel 0:** Halt (shuts down the system).
* **Runlevel 1:** Single-user mode (administrative maintenance).
* **Runlevel 2:** unused (but configured the same as runlevel 3).
* **Runlevel 3 (Slackware Default):** Multi-user console mode with networking.
* **Runlevel 4:** Multi-user mode with a graphical Display Manager (**X11/Wayland** with **SDDM/KDM/GDM/XDM** - session managers).
* **Runlevel 5:** unused (but configured the same as runlevel 3).
* **Runlevel 6:** Reboot.


**Configuring `/etc/inittab`**

To set Slackware to boot directly into a graphical desktop, edit the primary init configuration file, **`/etc/inittab`**, as the `root` user using your preferred text editor (such as `vim` or `nano`).

Near the top of `/etc/inittab`, locate the default runlevel entry:

```text
# Default runlevel. (Do not set to 0 or 6)
id:3:initdefault:
```

To switch to a graphical login, change the runlevel number from 3 to 4:

```text
# Default runlevel. (Do not set to 0 or 6)
id:4:initdefault:
```

Save the file and exit the editor. Upon your next reboot, Slackware will automatically execute `/etc/rc.d/rc.4` and present a graphical login manager.


## 7.5 Desktop Environments Overview

Slackware Linux officially ships with two primary desktop environments, allowing users to choose between a feature-rich, modern desktop or a lightweight, highly efficient interface.


### 7.5.1 KDE Plasma

**KDE Plasma** is the flaghip, full-featured desktop environment included with Slackware. It provides a polished, modern interface reminiscent of traditional desktop layouts, combined with extensive customization options, desktop widgets, and integrated core applications (such as Dolphin for file management and Konsole for terminal access).

![image](img/kde.png)

> **Best Suited For:** Workstations and laptops with modern hardware where full visual polish, advanced window management, and rich customization are preferred.


### 7.5.2 XFCE

**XFCE** is a lightweight, fast, and highly reliable desktop environment. It follows a classic desktop structure with a traditional panel, application menu, and desktop icons, while consuming significantly less system memory and CPU resources than heavier environments.

![image](img/xfce-desktop.png)

> **Best Suited For:** Older systems, resource-constrained environments, or users who prefer a clean, fast, and no-nonsense graphical interface.


### 7.5.3 Fluxbox

**Fluxbox** is an ultra-fast, minimalist window manager based on Blackbox. It provides tabbed window management, pop-up root menus, configurable keybindings, and lightweight dockapps while consuming minimal RAM.

![image](img/fluxbox.png)

> **Best Suited For:** Power users and minimalists seeking lightning-fast window navigation, keyboard shortcuts, and tabbed grouping.



### 7.5.4 Window Maker

**Window Maker** is an emulation of the classic NeXTSTEP graphical user interface. It features a iconic dock on the right side of the screen, floating appicons, dockapps (system monitors), and a right-click root menu.

![image](img/window-maker.png)

> **Best Suited For:** Enthusiasts of retro UNIX/NeXTSTEP aesthetics who want a lightweight, dock-centric workspace.



### 7.5.5 Blackbox

**Blackbox** is a fast, lightweight window manager designed for simplicity and compliance with X standards [1]. It contains no taskbars or heavy icons by default, relying almost entirely on a right-click desktop menu.

> Falta
![image](img/blackbox.png)

> **Best Suited For:** Low-spec hardware or systems where maximum memory efficiency and clean workspace minimalism are critical.



### 7.5.6 FVWM2

**FVWM2** (F Virtual Window Manager) is a highly flexible, classic virtual window manager known for its legendary customizability, minimal memory footprint, and multi-desktop pager.

![image](img/fvwm.png)

> **Best Suited For:** Users who enjoy writing custom configuration files to tailor every pixel and keybinding of their window manager.



### 7.5.7 Motif Window Manager (MWM)

**MWM** is the standard window manager based on the historic Motif Toolkit. It represents the classic UNIX workstation aesthetic of the 1980s and 1990s with heavy bevel lines and distinct title bar buttons.

> Falta

![image](img/mwm.png)

> **Best Suited For:** Nostalgic UNIX system administration and legacy application compatibility testing.


### 7.5.8 Tab Window Manager (TWM)

**TWM** is the original, basic fallback window manager included directly with X.Org [1, 3]. It provides simple window borders, manual window placement, and a basic title bar.

> Falta

![image](img/twm.png)

> **Best Suited For:** Emergency graphical fallback when no other window manager or desktop environment is available.
