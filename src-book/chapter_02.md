# 2. Installation

Slackware's installation process is minimalist, transparent, and strongly reminiscent of traditional BSD operating systems. If you are accustomed to distributions that rely on modern graphical installers, Slackware's menu-driven text installer (`setup`) may feel unfamiliar at first. However, its simplicity is its greatest strength: it provides complete visibility and control over disk partitioning, package set selection, and initial system configuration without hidden abstractions.

While Slackware has historically been distributed on CD and DVD media, modern installations are most frequently performed using bootable USB flash drives, virtual machine ISO images, or dedicated installation media. While this chapter focuses on standard bootable media installations, alternative deployment methods—such as PXE network booting—are fully supported using the tools and documentation located within the `usb-and-pxe-installers` directory on official Slackware mirrors.


## 2.1 Hardware Requirements

Slackware is renowned for being lightweight, efficient, and capable of running on a wide range of hardware—from legacy x86 systems to high-performance x86_64 servers and workstations.

**Recommended System Specifications**

* **Processor (CPU):** Any standard x86 or x86_64 processor.
* **System Memory (RAM):** 
  * **Server / Command Line:** 512 MB to 1 GB RAM minimum.
  * **Desktop / Graphical Environments (KDE, XFCE, Web Browsers):** 2 GB RAM or more is strongly recommended for a smooth desktop experience.
* **Disk Space:**
  * **Full Installation:** A complete installation of all package series requires approximately 25–27 GB of raw disk space.
  * **Recommended Allocation:** A minimum partition size of **25 GB to 50 GB** is recommended to allow adequate room for temporary build files, system logs, and user data.
  * **Minimal Installation:** If disk space is severely constrained, you can perform a custom installation containing only the core base system (Series `A`), requiring significantly less space.


**Storage and Controller Support**

Slackware's boot kernel include built-in support for nearly all modern and legacy storage controllers, including:

* **Storage Interfaces:** NVMe, SATA (AHCI), SAS, and traditional SCSI devices.
* **Advanced Storage Layouts:** Software RAID (RAID 0, 1, 5, 6, 10), Logical Volume Manager (LVM), and full-disk LUKS encryption.


**Boot Media**

While installation ISO images can be burned to optical media (DVDs), the vast majority of modern Slackware installations are performed using **bootable USB flash drives**. 

If your target machine lacks local media options, network deployments via PXE (Preboot Execution Environment) are fully supported using the documentation and scripts provided in the `usb-and-pxe-installers` directory on official Slackware mirrors.


## 2.2 Booting the Installer

Booting the Slackware installer requires starting your system from your prepared installation media—most commonly a bootable USB flash drive, a DVD, or a virtual ISO image mounted inside a hypervisor.


**Accessing the Boot Menu (BIOS / UEFI)**

To boot from your installation media:

1. Insert the bootable USB drive or optical media, or attach the ISO file to your virtual machine.
2. Restart the computer and access the system's **Boot Menu** by pressing the vendor-specific function key during post-screen power-on (typically **F12**, **F11**, **F8**, **F2**, or **Del**).
3. Select your USB drive or optical media from the boot menu.

> **Note: UEFI vs. Legacy BIOS** Modern systems support both UEFI and Legacy (CSM) boot modes. Slackware fully supports both. Ensure you select the boot mode that matches your intended disk layout (UEFI for GPT disks, or Legacy for traditional MBR disks).


**The Bootloader Prompt & Kernel Options**

Once the installation media loads, you will be presented with the Slackware bootloader screen (ISOLINUX for Legacy BIOS or GRUB for UEFI systems):

* **Standard Boot:** On nearly all machines, simply press **`Enter`** to load the default `generic.s` Linux kernel.
* **Custom Kernel Parameters:** If your hardware requires special boot options (such as disabling specific power management features or forcing screen resolutions), you can type kernel arguments at the prompt before pressing `Enter`.


![image](img/01-installation-boot-menu.png)


In the image below you see the boot process;

![image](img/02-installation-boot-start.png)


**Initial Prompts: Keyboard Selection and Logging In**

After the kernel finishes loading drivers into memory, the installer presents its first interactive prompt:

- **Keyboard Map Selection:** If you are using a non-US keyboard layout (such as Brazilian ABNT2, AZERTY, or German), press **`1`** to enter the keyboard selection menu, select your keymap, and test your keys. If you use a standard US keyboard, simply press **`Enter`**.


![image](img/03-installation-select-keyboard.png)


You can select the keyboard layout.

![image](img/04-installation-select-keyboard-layout.png)

To validate the keyboard, you can test in the space showed in the below image. Type **1** to exit or **2** to change layout.

![image](img/05-installation-select-keyboard-layout-test.png)



- **Logging In:** Next, you will reach the command prompt. Log in as **`root`** (no password is required) to begin:

![image](img/06-installation-login.png)


> **Note: Understanding the Slackware Installer Environment**
> Unlike distributions that boot directly into a dedicated wizard installer, Slackware boots into a minimal, RAM-based Linux live environment. This shell provides all the utilities needed to partition disks, format filesystems, and launch the `setup` program manually—or serve as an emergency rescue environment to recover a non-booting system.  
>
> If your hardware requires advanced storage layouts—such as Software RAID, Logical Volume Manager (LVM), or full-disk encryption (LUKS)—you can configure them directly from this shell before launching `setup`. Comprehensive step-by-step guides for these advanced configurations are available in `README_RAID.TXT`, `README_LVM.TXT`, and `README_CRYPT.TXT` located on the installation media.


## 2.3 Partitioning the Disk

Unlike many Linux distributions that rely on graphical partitioning wizards, Slackware uses traditional console-based partitioning tools. While this may seem low-level at first, it gives you complete precision and control over your storage layout.


**Understanding Linux Drive Naming Conventions**

Before creating partitions, you must identify how your storage drives are designated by the Linux kernel in `/dev/`:

* **SATA / SSD / USB Drives:** Identified as `/dev/sda`, `/dev/sdb`, etc. Partitions are appended directly with numbers (e.g., `/dev/sda1`, `/dev/sda2`).
* **NVMe M.2 SSDs:** Identified as `/dev/nvme0n1`, `/dev/nvme1n1`, etc. Partitions use a `p` suffix (e.g., `/dev/nvme0n1p1`, `/dev/nvme0n1p2`).
* **SD Cards / MMC Devices:** Identified as `/dev/mmcblk0`. Partitions use a `p` suffix (e.g., `/dev/mmcblk0p1`).

To list all detected storage drives and their existing partition structures, run `fdisk -l` or `lsblk`:

```bash
root@darkstar:/# lsblk
NAME      MAJ:MIN RM   SIZE RO TYPE MOUNTPOINTS
sr0        11:0    1   5.3G  1 rom
zram0     251:0    0   3.8G  0 disk [SWAP]
nvme0n1     8:0    0   250G  0 disk
root@darkstar:/# 
```


**Choosing a Partitioning Tool**

Slackware includes several console disk partitioning utilities:

| Tool | Interface | Description & Best Use Case |
| ---- | --------- | --------------------------- |
| cfdisk | Curses (Menu-driven) | Recommended. An intuitive TUI that supports both modern GPT and traditional MBR partition tables. |
| fdisk | Command-line | Traditional interactive utility. Excellent for precise partition table creation and manipulation. |
| cgdisk / gdisk | Curses / CLI | Specifically designed for GUID Partition Tables (GPT) on modern UEFI systems. |



**Recommended Partitioning Schemes**

Depending on whether your motherboard uses UEFI or Legacy BIOS, structure your partitions accordingly:

**Layout 1**: Modern UEFI System (GPT Partition Table)

1. **EFI System Partition (ESP)**: ~512 MB (Type: EFI System). Required by UEFI bootloaders to store boot files (will be formatted as FAT32).
2. **Swap Partition**: 2 GB to 8 GB (Type: Linux swap).
3. **Root Partition (/)**: Remaining disk space (Type: Linux filesystem), typically formatted as ext4.


**Layout 2**: Legacy BIOS System (MBR Partition Table)

1. **Swap Partition**: 2 GB to 8 GB (Type: Linux swap).
2. **Root Partition (/)**: Remaining disk space (Type: Linux filesystem).


> **Note: Partitioning Schemes are Guidelines, Not Rigid Rules**
> The layouts described above represent recommended baselines for standard installations, but you are not required to follow them strictly. You can adjust partition sizes or create additional partitions based on your needs. For example, creating a separate `/home` partition is a common practice to preserve personal files across system upgrades or re-installations. Similarly, servers often benefit from dedicated partitions for `/var` or `/tmp`.



**Installation Scenario Example**

Installation Scenario Example

To make the step-by-step guide easy to follow, we will assume a modern workstation setup with a **250 GB NVMe SSD** (`/dev/nvme0n1`) running in **UEFI mode**:

* **Target Drive:** `/dev/nvme0n1` (250 GB NVMe M.2 SSD)
* **Partition Table Type:** GPT (GUID Partition Table)
* **Planned Partition Structure:**
  * `/dev/nvme0n1p1` — **512 MB** (EFI System Partition - ESP)
  * `/dev/nvme0n1p2` — **4 GB** (Linux Swap Space)
  * `/dev/nvme0n1p3` — **~245.5 GB** (Root Partition `/`)


**Step-by-Step Partitioning with `cgdisk`**

To partition your target NVMe drive, launch `cgdisk` specifying the device path:

```bash
root@darkstar:/# cgdisk /dev/nvme0n1
```

> **Note on Initial Warning Screen:**
> If the disk is brand new or contains a legacy MBR partition table, cgdisk will display an informational screen explaining that it will create or convert to a GUID Partition Table (GPT). Simply press Enter (or any key) to dismiss the message and enter the main interactive menu.

![image](img/07-cgdisk_warning.png)


1. **Creating the EFI System Partition (ESP)**

- Use the Up/Down arrow keys to highlight the Free Space.
- Select [ New ] at the bottom menu and press Enter.
- First sector: Press Enter to accept the default starting sector.
- Size: Type 512M and press Enter.
- Hex code: Type EF00 (EFI System) and press Enter.
- Partition name: Type EFI System and press Enter.

2. **Creating the Swap Partition**
- Highlight the remaining Free Space, select [ New ], and press Enter.
- First sector: Press Enter to accept the default.
- Size: Type 4G and press Enter.
- Hex code: Type 8200 (Linux swap) and press Enter.
- Partition name: Type Swap and press Enter.

3. **Creating the Root Partition (/)**
- Highlight the remaining Free Space, select [ New ], and press Enter.
- First sector: Press Enter to accept the default.
- Size: Press Enter to allocate all remaining disk space (~245.5 GB).
- Hex code: Type 8300 (Linux filesystem) and press Enter.
- Partition name: Type Root and press Enter.

4. **Writing Changes to Disk**
- Select [ Write ] from the bottom menu and press Enter.
- Type yes when prompted to confirm writing the new partition table to disk.
- Select [ Quit ] to exit cgdisk and return to the root shell prompt.


![image](img/08-cgdisk_partitions.png)

```bash
root@darkstar:/# lsblk
NAME        MAJ:MIN RM   SIZE RO TYPE MOUNTPOINTS
sr0          11:0    1   5.3G  1 rom
zram0       251:0    0   3.8G  0 disk [SWAP]
nvme0n1     259:0    0   250G  0 disk
|-nvme0n1p1 259:1    0   512M  0 part
|-nvme0n1p2 259:2    0     4G  0 part
|-nvme0n1p3 259:3    0 245.5G  0 part
root@darkstar:/#
```

At this point, we are done partitioning our disks and are ready to begin the `setup` program. However, if you have created any extended partitions, you may wish to reboot once to ensure that they are properly read by the kernel.


## 2.4 The setup Program

Once your storage partitions are created, launching the Slackware installer is as simple as running a single command:


```bash
root@darkstar:/# setup
```


![image](img/09-setup-main-screen.png)



### 2.4.1 Help

If you have never installed Slackware before, reading the **HELP** option provides a quick overview of how to navigate the interactive installer. 

While navigating the menu is fairly intuitive, if you have never used a curses-based program before, keep these standard control keys in mind:

* **Up / Down Arrows:** Navigate through menu entries.
* **Tab / Left & Right Arrows:** Switch focus between action buttons at the bottom (e.g., `<OK>`, `<Cancel>`).
* **Spacebar:** Toggle items on or off in selection lists.
* **Enter:** Confirm your selection and execute the highlighted option.


![image](img/10-setup-help-menu.png)


### 2.4.2 Keymap

Before proceeding with partition configuration and package installation, Slackware gives you the opportunity to select an alternative keyboard layout. If you are using a standard US QWERTY keyboard, you can safely skip this step (or select **`qwerty/us.map`**). However, if you are using an international keyboard layout (such as **`br-abnt2.map`** for Brazilian Portuguese, or European layouts like **`fr.map`**, **`de.map`**, or **`uk.map`**), you should select the correct map now. 

Selecting the appropriate keymap ensures that special characters, accent marks, and symbols match your physical keyboard layout during the rest of the installation and inside the installed system.

![image](img/04-installation-select-keyboard-layout.png)

> **Tip: Testing Your Keymap**
> After choosing a layout from the list, the installer allows you to type test characters into an interactive prompt. Take a moment to test symbols like `/`, `-`, `~`, and accent keys before accepting the selection.



### 2.4.3 Addswap

If you created a swap partition during disk partitioning, the **ADDSWAP** step allows you to enable it before starting memory-intensive installation processes. 

Swap space acts as virtual memory—a dedicated hard drive or SSD partition where inactive regions of system memory are copied when physical RAM becomes full. This allows the system to swap inactive data between RAM and storage, preventing out-of-memory errors.

When you select **ADDSWAP**, the installer will automatically detect all swap partitions available on your storage devices (e.g., `/dev/nvme0n1p2` or `/dev/sda2`). It will ask if you want to format the swap space and scan for bad blocks, activate the partition immediately for the installation session, and write an entry to `/etc/fstab` so your installed Slackware system automatically mounts swap on boot.

![image](img/11-installation-swap-detected.png)


> **Tip: Bad Block Checking**  
> Unless you are installing on very old physical media, performing a quick format without a full surface scan is usually sufficient and significantly faster—especially on modern SSDs and virtual disks.

![image](img/12-installation-swap-bad-blocks.png)


After Swap configured the message will be displeyed

![image](img/13-installation-swap-ok.png)


### 2.4.4 Target

Our next step is selecting our root partition (`/`) and defining any additional partitions Slackware should utilize. 

![image](img/13-installation-select-boot-disk.png)

When you select **TARGET**, the installer lists all available Linux partitions detected on your storage devices. You will first choose which partition will act as the root filesystem (for example, `/dev/nvme0n1p3` or `/dev/sda3`).


![image](img/14-installation-format-boot-disk.png)


Once selected, you will be prompted to choose whether to format the partition and which filesystem to use:

* **Format Options:** If installing to a new partition, you must format it (a quick format is recommended). If you are reinstalling or upgrading and have a partition containing data you wish to preserve—such as a dedicated `/home` partition—select the option to keep the existing filesystem.
* **Filesystem Type:** Slackware supports several filesystems, including **`ext4`**, `xfs`, `btrfs`, and `ext3`. **`ext4`** is the recommended default for most workstation and server setups due to its stability, performance, and journal recovery capabilities.


![image](img/15-installation-format-finish.png)


> **Note on UEFI / EFI System Partitions:**
> If you are installing in UEFI mode, after setting up your root partition, the installer will detect your EFI System Partition (e.g., `/dev/nvme0n1p1` formatted as FAT32) and prompt you to mount it at `/boot/efi`.

![image](img/16-installation-filesystem-boot-disk.png)


![image](img/17-installation-filesystem-boot-finish.png)



### 2.4.5 2.4.5 Source

In the **SOURCE** selection step, you specify where the installer can find the official Slackware package repository. 

Slackware provides remarkable flexibility for package retrieval, supporting local physical media, auxiliary storage partitions, and a full suite of network installation protocols.

![image](img/18-installation-select-source-slackware.png)

When you select **SOURCE**, the installer presents the following options:

1. **Install from a Slackware CD or DVD**
   The traditional installation method. The installer automatically scans all optical drives connected to the system to locate the Slackware installation disc and its package series subdirectories.

2. **Install from a Slackware USB stick**
   Ideal for modern workstations, laptops, and virtual machines without optical drives. The installer scans connected USB flash drives for the prepared Slackware package tree.

3. **Install from a hard drive partition**
   Allows you to install Slackware from packages pre-downloaded onto an existing local disk partition (e.g., FAT32, NTFS, or ext4). The installer will prompt you to select the target partition and type the directory path where the package tree resides.

4. **Install from NFS (Network File System)**
   Enables package installation across a local area network from an NFS server. If selected, Slackware will prompt you to configure your TCP/IP network settings (DHCP or static IP), followed by the NFS server's IP address and the exported directory path.

5. **Install from FTP/HTTP server**
   Downloads and installs packages directly over the network from a local or remote FTP or HTTP/HTTPS mirror. The installer requires network configuration and the URL or IP address of the package repository.

6. **Install from Samba share**
   Allows retrieving packages over a local network from a Windows or Samba shared folder. The installer will configure network access and ask for the Samba server IP, share name, and optional domain/user credentials.

7. **Install from a pre-mounted directory**
   If you manually mounted a filesystem containing the Slackware packages from the shell prompt before launching `setup` (for example, mounting a secondary drive at `/mnt` with `mount`), this option lets you specify the exact directory path where the package tree is accessible.

> **Note on Network Performance:** Installing directly from an internet mirror over FTP/HTTP can be significantly slower than using local media or a local network share, as hundreds of individual package files must be retrieved across your internet connection.


> **Note Network Installation:**
> If you select any of the network options (NFS, FTP/HTTP, or Samba), the `setup` utility will temporarily suspend media selection to walk you through configuring your network card and IP parameters first.


In my case the better option is number ***1  Install from a Slackware CD or DVD***. Use the better option to you.


### 2.4.6 Select

One unique feature of Slackware is its organization of software packages into logical **package series** (historically referred to as "disksets"). In the early days of Linux, packages were grouped into sets designed to fit onto physical 1.44 MB floppy disks, allowing users over slow dial-up modems to download and install only the specific components they required.

While floppy disks are long obsolete, Slackware maintains this modular package series architecture. In the **SELECT** menu, the installer allows you to choose which series categories to install. This makes it easy to customize your system footprint—such as omitting graphical desktop environments (X11, KDE, XFCE) when building a lightweight headless server, or skipping software development tools if they are not needed.


![image](img/19-installation-select-series.png)


> **Important:** The **`A`** (Base Linux System) series is **always required** for every installation, as it contains the essential system binaries, shell, and initialization tools needed to boot Slackware.


**Summary of Common Package Series:**

* **`A` (Base System):** Core utilities, basic filesystem layout, and essential tools required for a booting system (**Mandatory**).
* **`AP` (Applications):** Non-graphical text-mode applications, system utilities, and console tools.
* **`D` (Development):** Compilers (GCC), development libraries, build scripts, headers, and programming environments.
* **`E` (GNU Emacs):** The GNU Emacs text editor and support packages.
* **`F` (FAQ / Documentation):** System documentation, HOWTO documents, and FAQs.
* **`K` (Kernel Sources):** Source code for the Linux kernel.
* **`KDE` (KDE Plasma Desktop):** The full-featured KDE Plasma desktop environment and application suite.
* **`L` (Libraries):** Shared system libraries required by console and graphical applications.
* **`N` (Networking):** Networking utilities, daemons, and servers (DHCP, SSH, BIND, Apache, Mail, etc.).
* **`T` (TeX / TeX Live):** The TeX/LaTeX typesetting system.
* **`TCL` (Tcl/Tk):** Tcl/Tk scripting language tools and GUI toolkits.
* **`X` (X Window System):** The X11 display server, drivers, fonts, and base windowing infrastructure.
* **`XAP` (X Applications):** Graphical applications for X11 (web browsers, media players, image viewers).
* **`XFCE` (XFCE Desktop):** The lightweight XFCE desktop environment.
* **`Y` (Games):** Classic BSD console games and utilities.

> **Note:** In my case I will install all series



### 2.4.7 Install

The **INSTALL** step is where the package installation process actually takes place. At this stage, Slackware prompts you to select a **prompt mode**, which determines how interactively the installer selects and unpacks software packages.

![image](img/20-installation-select-full.png)


Slackware provides several prompt modes to accommodate different deployment needs:

* **`full` (Full Installation — Recommended):**
  Automatically installs every package included in your selected package series without prompting for individual confirmation. This is the **strongly recommended** choice for almost all users. It guarantees that all shared system libraries and dependencies are satisfied, resulting in a stable and complete system.

* **`terse`:**
  Functions identically to `full`, but displays a compact, single-line status per package during installation rather than scrolling full package descriptions.

* **`menu`:** 
  Presents an interactive menu for each package series, allowing you to select or deselect individual packages prior to installation. Useful for experienced users looking to prune non-essential software.

* **`expert`:** 
  Provides granular, manual control over every package in every series. This mode is intended for advanced users building lightweight, specialized server appliances.

* **`newbie`:**
  Automatically installs mandatory base packages, then pauses and prompts you individually for every optional package while displaying its full description. While informative for newcomers wanting to explore Slackware's software suite, this method makes the installation long and tedious.

* **`custom` / `tagpath`:**
  Installs packages using custom, pre-configured **tagfiles**. Tagfiles allow system administrators to automate identical custom package selections across multiple deployments without manual menu interaction.


> **Caution on Custom/Minimal Installations:**
> Slackware does not feature automatic runtime dependency resolution. If you use `menu` or `expert` to unselect packages without a complete understanding of system dependencies, you risk omitting critical shared libraries and ending up with an unusable system.


![image](img/21-Installation-install-packages.png)


### 2.4.8 Configure

Once all selected packages are installed, you enter the final phase of the installation process: **CONFIGURE**. At this stage, Slackware prompts you through several post-installation setup tasks to prepare your newly installed system for its first boot.

Depending on the package series you installed, the installer may present various configuration options, but the core setup sequence handles all critical system services, network parameters, and bootloader settings.

### 2.4.8.1 USB Boot Stick Creation

The first prompt in the configuration phase typically offers to create a bootable rescue disk. 

In earlier releases, Slackware created a 1.44 MB floppy disk for emergency recovery. Because modern Linux kernels and initial RAM disks are far too large to fit on floppy media, Slackware now offers to write a bootable Linux kernel image to a USB flash memory drive instead.

![image](img/22-installation-make-usb-boot-disk.png)

If you do not intend to install a bootloader to your main drive, or if you want a reliable fallback mechanism in case of system recovery, creating a USB boot stick is highly recommended. 

> **Warning: Data Loss on USB Drive**
> Writing a boot stick will completely format and erase the contents of the target USB memory stick. Make sure to backup any important files on the drive before confirming this step.


In our example scenario, we will select **`<Skip>`** to proceed directly with bootloader installation. However, keeping a bootable USB drive or installation media available is strongly recommended for system recovery and emergency troubleshooting.


### 2.4.8.2 Bootloader Configuration (ELILO for UEFI / NVMe)

When installing Slackware on modern hardware in UEFI mode (such as our 250 GB NVMe SSD setup), the installer automatically detects the UEFI firmware and presents a dedicated prompt regarding bootloader selection.

![image](img/23-installation-lilo.png)

The installer displays the following warning:

> **UEFI FIRMWARE DETECTED**
> Since LILO (the traditional LInux LOader) does not work with machines running UEFI firmware (except in Legacy BIOS mode), you probably do not need to install it. Instead, you'll need ELILO, which is a version of LILO designed to work with EFI/UEFI systems.

Slackware offers two choices at this prompt:

* **`skip` (Recommended & Selected):** Skips traditional LILO installation and proceeds directly to the **`eliloconfig`** setup tool designed for UEFI systems.
* **`install`:** Installs traditional LILO anyway (only intended for legacy BIOS/CSM mode).


Selecting **`<skip>`** automatically launches **`eliloconfig`**, Slackware's automated installer for the EFI Linux Loader. Then select **install**.

![image](img/24-installation-elilo.png)


After installation elilo and configure, the **setup** show the message **Install Boot Menu Entry**. Select **install**

![image](img/25-installation-boot-menu.png)

This step finished with the message.

![image](img/26-installation-elilo-installed.png)



### 2.4.8.3 Console Mouse Configuration (GPM)

Next, Slackware prompts you to configure the console mouse server, **GPM** (*General Purpose Mouse*). 

This step configures mouse support for text-mode virtual consoles outside of graphical desktop environments. Enabling GPM allows you to easily select, copy, and paste text directly within the terminal prompt using your mouse buttons.

In most cases, the installer will automatically detect your connected mouse (whether USB, PS/2, or virtualized) and pre-select the appropriate driver protocol (such as **`imps2`** for standard wheel mice). If the highlighted selection is correct, simply press **`Enter`** to accept it; otherwise, you can manually choose the protocol matching your specific hardware.

![image](img/27-installation-configure-mouse.png)

After selecting the protocol, the installer will ask if you want to automatically start the GPM program at boot time. Selecting **`<Yes>`** is recommended for convenient command-line operation.


![image](img/28-installation-configure-mouse-confirm.png)




### 2.4.8.4 Network Configuration (`netconfig`)

The next stage in the configuration phase is setting up your network parameters using Slackware's **`netconfig`** utility. 

If you do not wish to configure your network at this stage (for example, on an offline machine), you can safely select **`<No>`** to skip it and run `netconfig` from the shell prompt later. Otherwise, selecting **`<Yes>`** launches the step-by-step setup wizard.

![image](img/29-installation-enabler-network.png)



1. **Hostname**

The first prompt asks you to enter a **Hostname** for your computer. A hostname is a single-word identifier that names your system on the local network (for example, `darkstar`, `workstation`, or `slackware`).

![image](img/30-installation-enabler-network-hostname.png)

Type your chosen hostname and select **`<OK>`** (or press **`Enter`** to proceed).


2. **Domainname**

Next, the installer prompts you for your network's **Domain Name** (such as `example.org`, `example.net`, or `localdomain`).

The combination of the hostname and domain name forms your system's Fully Qualified Domain Name (FQDN), such as `darkstar.example.net`. This identity is used across local networks, internal DNS resolution, and system logs (`/etc/hosts`).

![image](img/31-installation-enabler-network-domain.png)


> **Fun Fact: Why "darkstar"?**
> If you choose to skip network configuration, Slackware automatically assigns your machine the default hostname **`darkstar`**—a classic homage by Patrick Volkerding to the 1968 Grateful Dead song *Dark Star*.

3. **Network Address & IP Configuration**

After setting your hostname and domain name, `netconfig` moves on to network adapter and IP address assignment.

1. VLAN Tagging Configuration

The first prompt asks whether your network interface requires **VLAN (Virtual Local Area Network)** tagging.


![image](img/32-installation-vlan-yes-no.png)

* **`<No>` (Default):** Select this for standard home, office, or virtual machine networks where network traffic is untagged. 
* **`<Yes>`:** Select this if your network switch requires an explicit **VLAN ID** (802.1Q tagging) on the network interface. If selected, the next screen will prompt you to enter your assigned 12-bit VLAN ID number.

> **Note:** In my installation VLAN it's not necessary


2. Selecting the IP Address Method

Next, you must choose how your system acquires its IP address on the network. Slackware provides three options:

1. **`static IP` Use a static IPv4 or IPv6 address to configure ethernet:**
   Manually assigns a fixed, permanent IP address to your network interface. This is essential when installing Slackware as a dedicated network server (such as a web server, database host, or SSH gateway) that must maintain a predictable address. Selecting this will prompt you to enter:
   * **IP Address** (e.g., `192.168.1.50` or IPv6 address)
   * **Subnet Netmask** (e.g., `255.255.255.0`)
   * **Default Gateway IP** (e.g., `192.168.1.1`)
   * **Primary Nameserver / DNS IP** (e.g., `1.1.1.1` or `8.8.8.8`)

2. **`DHCP` Use a DHCP (IPv4 or IPv6) server to configure ethernet:**
   Uses Slackware's traditional initialization scripts (`/etc/rc.d/rc.inet1`) to request a dynamic IP address from a local router or DHCP server upon system boot. Recommended for fixed Ethernet connections on home or office networks where `NetworkManager` overhead is not needed.

   > **Note on DHCP Hostname:**
   > Some network providers or enterprise DHCP servers require clients to submit a specific **DHCP Hostname** before issuing an IP lease. If prompted on the subsequent screen, enter your hostname (or leave it blank if not required).

3. **`NetworkManager` Autoconfigure network using NetworkManager (selecionado):**
   Delegates network management to the `NetworkManager` daemon. This is the simplest and most flexible option for modern workstations, laptops, and virtual machines—especially those using Wi-Fi or switching between multiple wired and wireless networks. It integrates seamlessly with desktop tray applets in KDE Plasma and XFCE for easy network configuration.

4. **`SLAAC` Use SLAAC to configure ethernet (IPv6 only):**
   Automatically configures IPv6 network addresses using Router Advertisement (RA) messages broadcast by IPv6 routers on the local network. Use this option in modern IPv6 environments that do not rely on a stateful DHCPv6 server.

5. **`loopback` Set up a loopback connection (modem or no net):**
   Configures only the local internal loopback adapter (`127.0.0.1` / `::1`). Select this option if your computer lacks a network card, uses a dial-up modem to be configured later, or is intended to operate completely offline.

![image](img/33-installation-enabler-network-option.png)


My choice is **DHCP**.


If you select **`DHCP`**, the installer prompts you to specify which IP protocol version to configure:

![image](img/34-installation-dhcp-v4-v6.png)

* **`DHCPv4`:** Configures standard IPv4 networking only. This is the safest choice for legacy networks or routers without IPv6 support.
* **`DHCPv6`:** Configures IPv6 networking only, intended for pure IPv6 network environments.
* **`Both` (Selected in our scenario):** Attempts to request address leases for **both IPv4 and IPv6** simultaneously. This is the recommended setting for modern dual-stack networks where your Internet Service Provider (ISP) or local router provides dual-stack connectivity.


In specific situations is necessary inform the hostname. In my case I will skip this section

![image](img/35-installation-dhcp-v4-v6-hostname.png)


The last message in network configuration is abou loopback. The information is **default** and I recommend do not change this information, just select `<Yes>` option.

![image](img/36-installation-setup-loopback.png)


So, you complete network configuration!

![image](img/37-installation-network-finish.png)



### 2.4.8.5 Startup Services Configuration

Once your network configuration is complete, Slackware prompts you to select which system services (daemons) should be automatically launched at boot time.

Helpful descriptions for each service are displayed alongside the service names and at the bottom of the dialog screen. 

![image](img/38-installation-enabler-load.png)


Common services presented during this step include:

* **`rc.bind` (DNS Server):** Runs a local BIND domain name server.
* **`rc.cups` (Common UNIX Printing System):** Manages local and network printers.
* **`rc.httpd` (Apache Web Server):** Runs the Apache HTTP server.
* **`rc.ntpd` (Network Time Protocol Daemon):** Keeps system time synchronized with network time servers.
* **`rc.samba` (Samba File/Print Sharing):** Shares files and printers with Windows network clients.
* **`rc.sshd` (OpenSSH Server):** Enables secure remote command-line access to your system (**Recommended** if you plan to access the computer over the network).


If you are unsure which services to enable, you can safely leave the default selections intact.

> **How Slackware Manages Services:**
> Slackware uses a BSD-style init system located in `/etc/rc.d/`. Enabling a service in this menu sets the executable bit on its corresponding init script (e.g., `chmod +x /etc/rc.d/rc.sshd`). If disabled, the execute bit is removed (`chmod -x`). You can easily reconfigure startup services at any time after installation by running **`pkgtool`** as root or by manually modifying file permissions in `/etc/rc.d/`.



### 2.4.8.6 Console / Screen Font Configuration (FONTCONFIG)

Slackware gives you the opportunity to customize the text-mode size screen font used across your virtual consoles (`tty1` through `tty6`).

This step invokes the **`FONTCONFIG`** utility, allowing you to select alternative screen fonts (stored in `/usr/share/kbd/consolefonts/`) for displaying international character sets or improving text readability on modern high-resolution displays.

![image](img/39-installation-enabler-console-font.png)


* **`<No>` (Default / Skip):** Retains the standard hardware VGA console font. This is the simplest choice for standard US/Latin text displays.
* **`<Yes>` (Select Font):** Displays a menu of available console fonts (such as `lat1-16.psfu`, `ter-116n`, or specific ISO/Unicode character sets). Choosing a font immediately applies it to your current setup session so you can test its appearance.

> **How Slackware Saves Console Fonts:**
> When a custom font is selected, the installer creates or updates the **`/etc/rc.d/rc.font`** startup script and sets it as executable (`chmod +x`). During boot, `/etc/rc.d/rc.M` automatically executes `rc.font` to apply your chosen font to all virtual text terminals.




### 2.4.8.7 Hardware Clock & Timezone Configuration

Every operating system needs to maintain accurate system time. In this step, Slackware guides you through configuring your Hardware Clock (RTC) and selecting your geographic Timezone.


1. **Hardware Clock (UTC vs. Local Time)**

First, the installer asks whether your computer's hardware clock is set to **UTC** (Coordinated Universal Time) or **Local Time**:


* **`<No>` (Hardware Clock set to Local Time):**
  Select this option if your motherboard's RTC is set to **Local Time**. This is typical for systems that dual-boot with Microsoft Windows, as Windows traditionally sets the hardware clock to local wall-clock time.

* **`<Yes>` (Hardware Clock set to UTC):**
  Select this option if your motherboard's real-time clock (RTC) is configured in **UTC**. Linux applies your timezone offset dynamically, which is the standard and recommended setup for pure Linux installations, servers, and virtual machines to handle Daylight Saving Time transitions seamlessly.


![image](img/40-installation-hardware-clock.png)

  
2. Timezone Selection

Next, Slackware displays an extensive list of global regions and timezones derived from the standard `zoneinfo` database (located in `/usr/share/zoneinfo/`).


![image](img/41-installation-timezone.png)



Scroll through the list using the arrow keys to locate and select your specific region (for example, `America/Sao_Paulo`, `America/New_York`, or `Europe/London`), then press **`Enter`** to confirm your selection.


### 2.4.8.8 Default Editor Configuration (ex / vi)

Slackware allows you to select which `vi` clone will serve as the system's default text editor.

This step creates symbolic links in `/usr/bin/` for `/usr/bin/vi` and `/usr/bin/ex`, pointing to your chosen editor executable.


![image](img/42-installation-default-editor.png)

Slackware provides three options:

* **`elvis` - Slackware's traditional ex/vi, no UTF8 support:**
  Slackware's traditional default `vi` clone from earlier releases. While fast and lightweight, **`elvis` does not support UTF-8** character encoding.

* **`nvi` - Classic BSD ex/vi, supports UTF8:**
  The classic BSD `vi` implementation, providing a lightweight editing environment with UTF-8 support.

* **`vim` - Vi IMproved - top rated ex/vi clone, supports UTF8:**
  The de facto standard `vi` clone. It includes full UTF-8 character support, syntax highlighting, multi-level undo, and advanced text manipulation features.


> **System Impact:**
> Selecting **`vim`** ensures that standard command-line utilities and user shell commands calling `vi` or `ex` automatically invoke `vim` with modern UTF-8 support.



### 2.4.8.9 Default Desktop Environment Configuration (`xwmconfig`)


If you installed the **X** (X Window System) package series, the installer prompts you to select the default desktop environment or window manager for your system.

This step runs the **`xwmconfig`** tool, which configures the system-wide default X startup file (`/etc/X11/xinit/xinitrc`).


![image](img/43-installation-x11.png)


Slackware includes a variety of desktop environments and lightweight window managers (such as **KDE Plasma**, **XFCE**, **Fluxbox**, **Blackbox**, **WindowMaker (wmaker)**, **FVWM2**, **TWM** and **MWM**). 


> **Important Notes on Desktop Selection:**
> * **Installed Series Dependency:** `xwmconfig` only displays options for environments that were actually installed during package selection. For example, if you chose to skip the `KDE` or `XFCE` package series, those options will not appear in the menu.
> * **Per-User Customization:** The selection made during installation applies as the system-wide default. However, individual users can override this setting at any time after logging in by running **`xwmconfig`** directly from their own user shell prompt.


### 2.4.8.10 Root Password Configuration

The final configuration step is setting a password for the **root** user. 

The `root` user is the administrative superuser on Slackware and all UNIX-like operating systems. Because `root` possesses unrestricted system privileges—with the ability to modify any file, manage processes, and reconfigure system settings—establishing a strong, secure root password is vital for system security.


![image](img/44-installation-root-passord.png)

1. Select **`<Yes>`** when prompted to set the root password.
2. The installer will temporarily exit the graphical dialog and drop to a standard text console prompt.

![image](img/45-installation-root-passord-definition.png)

3. Type your desired password and press **`Enter`**. For security reasons, the characters will **not** be displayed on the screen as you type.
4. Re-type the password when prompted to verify it.



### 2.4.8.11 Reboot & Post-Installation First Steps

Once configuration is complete, the installer displays the **SETUP COMPLETE** prompt instructing you to reboot your system.

![image](img/46-installation-reboot.png)


1. Select **`<OK>`** and exit the setup main menu.
2. The main screen of setup is displayed
3. Select the last option **EXIT**. You see a message to remove the installation disk, press `enter`.


![image](img/47-installation-reboot-shell.png)

Select the option `Reboot`. Ths system will be reboot.



## 2.5. First Login and Creating a Normal User Account

When your computer finishes booting and presents the local console login prompt, the very first task you should perform is creating a regular, unprivileged user account.

By default, the only user account present on a fresh Slackware installation is **`root`**. Operating your computer daily as `root` is dangerous, as the superuser account has unrestricted access to alter or delete system files without confirmation.

To set up a standard user account:

1. Log in at the terminal prompt as **`root`** using the password created at the end of the installation process.
2. Run the interactive **`adduser`** command:

![image](img/48-adduser_part1.png)

Let's pause briefly here. 
When you get to the prompt to configure addional UNIX groups and your user must be able to use local peripherals such as printers, scanners, DVD drives etc, press the _UP arrow_ at this point. This will pre-fill the input buffer with the appropriate groups before you press _ENTER_.

If the user is going to access this computer only remotely, additional UNIX groups are usually not needed.

Continuing the user creation:

![image](img/49-adduser_part2.png)

> Security Tip:
> For detailed instructions on managing user permissions, password policies, and group memberships, see Chapter 9 ("Users and Groups").
