# 3. Booting

Once you have completed the installation of Slackware Linux on your computer, understanding and managing the system boot process becomes a vital skill. Unlike many modern Linux distributions that abstract or obscure system initialization behind complex automation layers, Slackware provides full, direct control over kernel selection, initial RAM disks (`initrd`), and bootloader configurations.

Whether your system boots using traditional BIOS firmware or modern **UEFI (Unified Extensible Firmware Interface)**, Slackware equips you with transparent tools to customize your startup sequence, manage kernel updates, and build robust multi-boot environments.


## 3.1 Kernel Modularity and initrd (mkinitrd)

**Historical Context: Multiple Kernels vs. Modern Modularity**

In earlier releases of Slackware Linux (especially during the 32-bit era), the installation media and system repository included a wide variety of specialized kernels. There were separate kernels for single-processor (UP) versus multi-processor (SMP) systems, specialized kernels compiled with hardcoded drivers for specific SCSI/IDE storage controllers (bare.i, speakup.i, etc.), and the traditional pair of Huge (vmlinuz-huge) and Generic (vmlinuz-generic) kernels.

- **Historical "Huge" Kernels**: Compiled with built-in support for nearly all storage controllers and filesystems. This allowed the kernel to boot directly without needing an initial RAM disk, but resulted in larger binary sizes and potential driver conflicts.
- **Modern Unified Kernel**: Today, Slackware Linux standardizes on a single, highly modular kernel architecture. Virtually all hardware drivers, network protocols, storage controllers (NVMe, AHCI/SATA, SCSI), and filesystems (ext4, xfs, btrfs) are compiled as loadable kernel modules (.ko files) located under /lib/modules/$(uname -r)/.

```bash
root@darkstar:~# ls -l /boot/vmlinuz*
lrwxrwxrwx 1 root root       13 nov 22 20:46 /boot/vmlinuz -> vmlinuz-7.3.4
-rw-r--r-- 1 root root 15610368 nov 18 10:05 /boot/vmlinuz-7.3.4
lrwxrwxrwx 1 root root       13 nov 22 20:46 /boot/vmlinuz-generic -> vmlinuz-7.3.4
```

Because modern Slackware relies on a modular kernel structure, an initial RAM disk (initrd) is essential whenever the drivers needed to access your root partition (such as the storage controller driver or the root filesystem driver) are built as modules rather than compiled directly into the monolithic kernel binary.


**Generating and Managing the Initial RAM Disk (`initrd`)**

Because the Generic kernel does not contain built-in storage or filesystem drivers, it cannot access your root filesystem directly during initial boot. To bridge this gap, the bootloader loads a small temporary filesystem image—the **Initial RAM Disk (`initrd.gz`)**—into memory alongside the kernel.

The `initrd` image contains the precise kernel modules required to initialize your storage hardware (e.g., `nvme`, `ahci`, `sd_mod`), load filesystem drivers (e.g., `ext4`, `xfs`), mount the real root partition, and hand off execution to `/sbin/init`.

```text
  +-------------------+
  |    UEFI / BIOS    |
  +---------+---------+
            |
            v
  +-------------------+
  | Bootloader (ELILO/|
  |   GRUB / LILO)    |
  +---------+---------+
            |
            +-----------------------+
            |                       |
            v                       v
  +-------------------+   +-------------------+
  | /boot/vmlinuz-    |   | /boot/initrd.gz   |
  |      generic      |   | (Storage Modules) |
  +---------+---------+   +---------+---------+
            |                       |
            +-----------+-----------+
                        |
                        v
          +---------------------------+
          | Mount Root Filesystem (/) |
          +-------------+-------------+
                        |
                        v
          +---------------------------+
          | Execute /sbin/init (sysv) |
          +---------------------------+
```

**Automatic Initrd Generation during Setup (`geninitrd`)**

In modern Slackware releases, the installation wizard automatically invokes initial RAM disk creation tools during setup. Additionally, Slackware provides the **`geninitrd`** utility to simplify initrd updates whenever kernel packages are upgraded:

```bash
root@darkstar:~# geninitrd
Generating /boot/initrd-7.3.4.img for use with the 7.3.4 kernel (using mkinitrd_command_generator.sh):
OK: /lib/modules/7.3.4/kernel/drivers/md/dm-bufio.ko added.
OK: /lib/modules/7.3.4/kernel/drivers/md/dm-snapshot.ko added.
94804 blocks
/boot/initrd-7.3.4.img created.
Created named symlink: /boot/initrd-generic.img -> initrd-7.3.4.img
Created initrd.gz symlink: /boot/initrd.gz -> initrd-7.3.4.img
No orphaned initrds found in /boot.
Removing /boot/initrd-tree directory.
Running /usr/sbin/update-grub (please wait)...
Generating grub configuration file ...
Found linux image: /boot/vmlinuz-generic
Found initrd image: /boot/intel-ucode.img /boot/amd-ucode.img /boot/initrd-generic.img
Found linux image: /boot/vmlinuz-7.3.4
Found initrd image: /boot/intel-ucode.img /boot/amd-ucode.img /boot/initrd-7.3.4.img
Warning: os-prober will be executed to detect other bootable partitions.
Its output will be used to detect bootable binaries on them and create new boot entries.
Found ELILO Boot Manager on /dev/vda1@/EFI/Slackware/elilo.efi
Adding boot menu entry for UEFI Firmware Settings ...
done
```


> **Automated Initrd Updates during Kernel Upgrades:**
> One major quality-of-life improvement in modern Slackware management is that this process runs automatically during kernel updates. When upgrading kernel packages (e.g., via slackpkg upgrade-all or upgradepkg), package post-installation scripts automatically execute geninitrd. It detects the newly installed kernel version, builds the matching /boot/initrd-<version>.img, updates the primary /boot/initrd.gz symbolic link, removes orphaned initrd files, and invokes bootloader updates (such as update-grub or ELILO file synchronization). As a result, routine system updates remain seamless without requiring manual initrd reconstruction.



## 3.2 Bootloader Management: ELILO, LILO, and GRUB

Slackware supports three main bootloaders depending on your motherboard architecture (UEFI vs. Legacy BIOS) and user preference: **ELILO**, **LILO**, and **GRUB**.

```text
                           +-------------------+
                           |  Firmware Type    |
                           +---------+---------+
                                     |
                    +----------------+----------------+
                    |                                 |
                    v                                 v
          +-------------------+             +-------------------+
          |     UEFI Mode     |             |  Legacy BIOS Mode |
          +---------+---------+             +---------+---------+
                    |                                 |
           +--------+--------+               +--------+--------+
           |                 |               |                 |
           v                 v               v                 v
     +-----------+     +-----------+   +-----------+     +-----------+
     |   ELILO   |     |   GRUB2   |   |   LILO    |     |   GRUB2   |
     | (Default) |     |  (Option) |   | (Default) |     |  (Option) |
     +-----------+     +-----------+   +-----------+     +-----------+
```

> **Note on Bootloader Selection & Safety Warning:**
> The default bootloader configured during setup (ELILO for UEFI or LILO for Legacy BIOS) is stable, highly reliable, and fully sufficient for standard system operations. While switching or customizing bootloaders offers additional options for menu visual customization and complex setups, there is generally no practical necessity to alter the default selection.

> **Warning: High-Risk Administrative Action**
> Any modification to your bootloader configuration or underlying boot files carries a high degree of risk. A single error—such as an incorrect partition identifier, invalid kernel parameter, or missing configuration update—can render your system unbootable, requiring emergency boot media to recover.


### 3.2.1 ELILO (UEFI Default)

On modern hardware running **UEFI firmware**, Slackware uses **ELILO** (*EFI Linux Loader*) as its primary bootloader. ELILO installs directly to the **EFI System Partition (ESP)** (typically mounted at `/boot/efi` with a FAT32 filesystem).

During setup, running **`eliloconfig`** automatically copies the kernel image and initrd to `/boot/efi/EFI/Slackware/` and registers an boot entry in motherboard NVRAM via `efibootmgr`.

**ELILO Configuration File (`/boot/efi/EFI/Slackware/elilo.conf`)**

```text
chooser=simple
delay=1
timeout=1
#
image=vmlinuz
        label=vmlinuz
        initrd=initrd.gz
        read-only
        append="root=/dev/nvme0n1p3 vga=normal ro"
```

> **Updating ELILO:**  
> Unlike traditional LILO, ELILO reads its configuration file directly from the EFI filesystem at boot time. However, whenever you update your kernel or rebuild `/boot/initrd.gz`, remember to copy the updated files into `/boot/efi/EFI/Slackware/`:
> ```bash
> cp /boot/vmlinuz-generic /boot/efi/EFI/Slackware/vmlinuz
> cp /boot/initrd.gz /boot/efi/EFI/Slackware/initrd.gz
> ```



### 3.2.2 LILO (Legacy BIOS / MBR Default)

For legacy systems running traditional **BIOS firmware** or CSM boot mode, Slackware uses **LILO** (*LInux LOader*). LILO installs directly to the Master Boot Record (MBR) or boot sector of your hard drive.

LILO can be configured interactively using **`liloconfig`** (offering *simple* and *expert* modes) or manually by editing `/etc/lilo.conf`.

**Sample `/etc/lilo.conf` Configuration**

```text
# Global Section
boot = /dev/sda
root = /dev/sda1
map = /boot/map

prompt
timeout = 100
vga = normal

# Linux Generic Kernel Entry
image = /boot/vmlinuz-generic
  root = /dev/sda1
  initrd = /boot/initrd.gz
  label = Slackware
  read-only

# Windows Dual-Boot Entry (Legacy MBR)
other = /dev/sda3
  label = Windows
  table = /dev/sda
```

> **CRITICAL LILO RULE:**
> LILO relies on absolute physical disk block maps to locate the kernel during boot. **You MUST run the `lilo` map installer command as root every single time you edit `/etc/lilo.conf`, update a kernel, or rebuild an initrd**:
> ```text
> root@darkstar:~# lilo
> Added Slackware *
> Added Windows
> ```
> Failing to re-run `lilo` after changing kernel files will result in an unbootable system (`LI` or `LIL-` error prompt).


### 3.2.3 GRUB2 (GRUB for UEFI & Multi-Boot Systems)

**GRUB2** (*GRand Unified Bootloader*) is available in Slackware's extra package repository (`/extra/grub/`). GRUB is particularly useful for complex multi-boot systems because it can dynamically scan drive partitions and auto-generate boot menus.

**Installing GRUB on UEFI Systems:**
```bash
# grub-install --target=x86_64-efi --efi-directory=/boot/efi --bootloader-id=Slackware
# grub-mkconfig -o /boot/grub/grub.cfg
```

**Installing GRUB on MBR Systems:**
```bash
# grub-install /dev/sda
# grub-mkconfig -o /boot/grub/grub.cfg
```


## 3.3 Dual-Booting and Multi-OS Environments

Slackware coexists comfortably alongside other operating systems, including Microsoft Windows, BSD distributions, and secondary Linux installations.

### 3.3.1 Dual-Booting under UEFI

Dual-booting on modern UEFI systems is cleaner and safer than under traditional BIOS because operating systems do not overwrite each other's MBR boot sectors. 

1. Each OS installs its independent EFI bootloader binaries into separate subdirectories on the shared EFI partition:
   * Slackware: `/boot/efi/EFI/Slackware/`
   * Windows: `/boot/efi/EFI/Microsoft/`
   * Ubuntu/Fedora: `/boot/efi/EFI/ubuntu/` or `/boot/efi/EFI/fedora/`
2. You can select which OS to boot directly using your motherboard's native EFI boot selection menu (accessed by pressing <kbd>F8</kbd>, <kbd>F11</kbd>, <kbd>F12</kbd>, or <kbd>Option/Alt</kbd> during POST).
3. Alternatively, GRUB can automatically detect Windows EFI installations using `os-prober` and display them in a unified boot menu.

### 3.3.2 Dual-Booting on Legacy MBR Partitions

On legacy BIOS systems sharing a single physical drive:

1. **Partition Setup:** Divide your disk into dedicated root partitions for each operating system and a shared `swap` partition.
2. **Preventing MBR Overwrites:** When installing a secondary Linux distribution, prevent its installer from overwriting LILO on the MBR, or use GRUB to manage boot entries for both distributions.
3. **Sharing `/home` Warning:** Avoid sharing a single `/home` partition between different Linux distributions. Differing desktop environment versions (e.g., KDE Plasma or XFCE configs) across distributions can corrupt user configuration files.

### 3.3.3 Emergency Recovery & Re-installing Bootloaders

If a Windows major update overwrites your MBR or resets your UEFI NVRAM boot entries:

1. Insert your Slackware installation USB or DVD and boot the installer.
2. At the `boot:` prompt, press **`<ENTER>`** to boot the installation kernel (`generic.s`).
3. Log in as `root` (no password).
4. Mount your root partition and EFI partition:
   ```bash
   # mount /dev/nvme0n1p2 /mnt
   # mount /dev/nvme0n1p1 /mnt/boot/efi
   ```
5. Chroot into your installed system to repair the bootloader:
   ```bash
   # chroot /mnt /bin/bash
   # eliloconfig    # (For UEFI systems)
   # lilo           # (For Legacy BIOS systems)
   ```
6. Exit the chroot, unmount partitions, and reboot into your restored Slackware system!


