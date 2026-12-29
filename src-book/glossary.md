# Technical Glossary of Slackware Linux

This glossary gathers the technical terms presented in the chapters of this book. References indicate the chapters in which each concept or tool is discussed.

**A**

- **A2DP** — Bluetooth profile for high-quality stereo audio transmission. **Chapter 26.**
- **adduser** — Slackware's interactive tool for creating user accounts. **Chapter 9.**
- **ALSA** — Advanced Linux Sound Architecture, providing access to audio devices and controllers. **Chapter 25.**
- **alpine** — Interactive, menu-driven text-mode email client. **Chapter 16.**
- **amixer** — Command-line utility for controlling ALSA volumes and mixer settings. **Chapter 25.**
- **alsamixer** — Text-based graphical mixer for adjusting ALSA volumes and controls. **Chapter 25.**
- **alsactl** — Utility for saving and restoring ALSA configuration state. **Chapter 25.**
- **ARM** — Processor architecture used by the Slackware ARM edition. **Chapter 22.**
- **special file** — A filesystem entry used to represent devices, pipes, sockets, or other special objects. **Chapters 4 and 11.**
- **configuration file** — A file under `/etc` or another directory that defines the behavior of a system component. **Chapters 2, 9, 11, and 24.**
- **at** — Utility for scheduling a one-time task at a specific time. **Chapter 6.**

**B**

- **BIOS** — Legacy firmware used to initialize hardware and load a boot manager. **Chapters 2, 3, and 20.**
- **shared library** — Executable code loaded by multiple programs at runtime, usually with a `.so` extension. **Chapter 19.**
- **BIND** — Suite of DNS tools commonly used on Unix and Linux systems. **Chapter 24.**
- **sticky bit** — Special permission that prevents users from removing files owned by others in shared directories. **Chapter 10.**
- **Blackbox** — Lightweight window manager included with Slackware. **Chapter 7.**
- **BlueZ** — Linux Bluetooth protocol stack implementation. **Chapter 26.**
- **bluetoothctl** — Interactive BlueZ interface for enabling, discovering, pairing, and connecting Bluetooth devices. **Chapter 26.**
- **btrfs** — Modern filesystem based on subvolumes, snapshots, and advanced storage features. **Chapter 11.**
- **btop** — Interactive monitor for processes, CPU, memory, and devices. **Chapter 6.**
- **bzip2** — Compression utility based on the Burrows-Wheeler algorithm. **Chapter 4.**
- **bootloader** — Program responsible for loading the kernel and starting the operating system. **Chapter 3.**

**C**

- **cat** — Command used to display or concatenate file contents. **Chapters 4 and 5.**
- **chfn** — Utility for changing personal information associated with an account. **Chapter 9.**
- **chgrp** — Command used to change the owner group of files and directories. **Chapter 10.**
- **chmod** — Command used to change read, write, and execute permissions. **Chapter 10.**
- **octal chmod** — Numeric representation of permissions using digits from 0 to 7. **Chapter 10.**
- **symbolic chmod** — Permission syntax based on letters such as `u`, `g`, `o`, and `a`. **Chapter 10.**
- **chown** — Command used to change the user owner and, in some uses, the owner group of files and directories. **Chapters 9 and 10.**
- **chsh** — Utility for changing a user's default command interpreter. **Chapter 9.**
- **compilation** — Process that transforms source code into executable binaries or libraries. **Chapters 19 and 21.**
- **container** — Isolated environment that reuses the host system's kernel to run applications. **Chapter 23.**
- **cp** — Command used to copy files or directory trees. **Chapters 4 and 5.**
- **cron** — Task scheduler based on periodic schedule tables. **Chapter 6.**
- **crond** — Service that reads cron tables and executes scheduled tasks. **Chapter 6.**
- **crontab** — Table of periodic tasks associated with a user or the system. **Chapter 6.**
- **CUPS** — Unix/Linux printing system that manages queues, filters, and printers. **Chapter 8.**
- **cURL** — Command-line utility for transfers and requests using HTTP, FTP, and other protocols. **Chapter 16.**

**D**

- **daemon** — A process running in the background to provide a system service. **Chapters 6, 24, and 26.**
- **DHCP** — Protocol that dynamically supplies IP addresses and network parameters to clients. **Chapters 14 and 24.**
- **dhcpcd** — DHCP client used by Slackware to configure network interfaces automatically. **Chapter 14.**
- **dependency** — Program or library required for another piece of software to install or run. **Chapters 17 and 21.**
- **dig** — Advanced DNS query and diagnostic utility. **Chapter 16.**
- **root directory** — Top-level directory represented by `/`, from which the entire Linux hierarchy derives. **Chapters 4 and 11.**
- **DNS** — Distributed system for translating domain names into IP addresses. **Chapters 14, 16, and 24.**
- **Docker** — Platform for building, distributing, and running containers. **Chapter 23.**
- **Dockerfile** — File containing instructions used by Docker to build an image. **Chapter 23.**
- **doas** — Minimal alternative to `sudo` for delegating administrative privileges. **Chapter 24.**
- **du** — Command that reports disk-space usage by files and directories. **Chapter 4.**

**E**

- **ELILO** — EFI boot manager used by Slackware on UEFI systems. **Chapters 2 and 3.**
- **Emacs** — Extensible text editor built around a Lisp interpreter. **Chapter 13.**
- **EFI System Partition** — Partition containing boot managers on UEFI systems. **Chapters 2 and 3.**
- **env** — Command used to display or modify process environments. **Chapter 5.**
- **explodepkg** — Utility that manually extracts the contents of a Slackware package. **Chapter 17.**
- **ext2** — Unix/Linux filesystem without journaling. **Chapter 11.**
- **ext3** — Filesystem derived from ext2 that adds journaling. **Chapter 11.**
- **ext4** — Modern journaling filesystem used as a standard in many Linux installations. **Chapter 11.**

**F**

- **FHS** — Standard Linux directory hierarchy, including `/bin`, `/etc`, `/var`, and `/usr`. **Chapter 11.**
- **f2fs** — Filesystem optimized for flash storage devices. **Chapter 11.**
- **foreground job** — Process running in the foreground and directly connected to the current terminal. **Chapter 5.**
- **fstab** — `/etc/fstab` file that describes filesystems and permanent mount options. **Chapter 11.**
- **FTP** — Protocol for transferring files between systems over a network. **Chapters 16 and 24.**
- **firmware** — Software used to control hardware devices. **Chapters 19 and 26.**
- **firewall** — Filtering system that controls traffic allowed between networks or interfaces. **Chapters 14 and 24.**
- **fluxbox** — Lightweight, highly configurable window manager. **Chapter 7.**
- **fork** — Operation in which a process creates an independent copy of itself. **Chapter 19.**
- **FVWM2** — Highly configurable window manager derived from Fvwm. **Chapter 7.**

**G**

- **gateway** — Router used to forward traffic destined for external networks. **Chapters 14 and 24.**
- **GPM** — Daemon that enables mouse use in Linux consoles without a graphical interface. **Chapters 2 and 16.**
- **GRUB2** — Boot manager used on UEFI or BIOS systems. **Chapters 2, 3, and 20.**
- **groupadd** — Command used to create a new system group. **Chapter 9.**
- **groupdel** — Command used to remove an existing group. **Chapter 9.**
- **group** — Set of users associated with shared permissions for files or resources. **Chapters 9 and 10.**
- **primary group** — Default group assigned to a user account. **Chapter 9.**
- **supplementary group** — Additional membership that grants a user access to specific resources. **Chapters 9 and 25.**
- **gzip** — Compression utility based on the DEFLATE algorithm. **Chapter 4.**

**H**

- **hard link** — A second name that directly references the same file inode. **Chapter 4.**
- **hostname** — Text name used to identify a machine on a network. **Chapter 14.**
- **host** — Simplified utility for querying DNS records. **Chapter 16.**
- **HFP** — Bluetooth profile used for hands-free calling and telephony. **Chapter 26.**
- **HSP** — Bluetooth profile used by headsets and devices with basic voice communication. **Chapter 26.**
- **htop** — Interactive process monitor with a color interface and improved navigation. **Chapter 6.**
- **HTTP** — Protocol used to transfer pages and resources on the World Wide Web. **Chapters 16 and 24.**
- **hardware clock** — Clock maintained by the machine hardware independently of the operating system. **Chapter 2.**

**I**

- **image** — Immutable model used by Docker to create containers. **Chapter 23.**
- **init** — Initial system process responsible for initialization and runlevels. **Chapters 3 and 24.**
- **initrd** — Temporary filesystem used during boot before the main system filesystem is mounted. **Chapter 3.**
- **inode** — Structure that stores metadata for a Unix/Linux filesystem object. **Chapters 4 and 10.**
- **insmod** — Command used to load a kernel module directly. **Chapter 19.**
- **installpkg** — Slackware utility for installing `.tgz` or `.txz` packages. **Chapter 17.**
- **network interface** — Logical or physical point through which the system exchanges network packets. **Chapters 14 and 15.**
- **iwconfig** — Legacy command for viewing and configuring wireless interface parameters. **Chapter 15.**
- **ISO** — File representing a disk or installation image. **Chapters 20 and 22.**

**J**

- **JFS** — IBM-developed journaling filesystem supported by Linux. **Chapter 11.**
- **job** — Process or group of processes associated with an interactive shell session. **Chapters 5 and 6.**
- **job control** — Shell features for starting, suspending, and resuming background processes. **Chapter 5.**
- **journaling** — Technique that records pending changes to allow rapid recovery after failures. **Chapter 11.**

**K**

- **KDE Plasma** — Comprehensive graphical desktop environment based on the Qt framework. **Chapter 7.**
- **kernel** — Operating-system core responsible for memory, processes, hardware, and filesystems. **Chapters 3 and 19.**
- **kernel module** — Loadable kernel code that adds or removes hardware and feature support. **Chapter 19.**
- **keymap** — Mapping between physical keys and characters or functions. **Chapter 2.**
- **kill** — Command used to send signals to specific processes. **Chapter 6.**
- **killall** — Command used to send signals to every process associated with a process name. **Chapter 6.**

**L**

- **LAMP** — Linux, Apache, MariaDB, and PHP stack used for web services. **Chapters 23 and 24.**
- **less** — Interactive pager used to read files without loading the whole content at once. **Chapter 4.**
- **lftp** — Advanced transfer client supporting mirroring, multiple protocols, and resumable transfers. **Chapter 16.**
- **LILO** — Legacy boot manager used on BIOS and MBR systems. **Chapters 2 and 3.**
- **links** — Text-mode web browser. **Chapter 16.**
- **Linux** — Operating system based on a free kernel and tools similar to Unix systems. **All chapters.**
- **ln** — Command used to create hard or symbolic links. **Chapter 4.**
- **Live Edition** — Slackware system that runs directly from media or modules without a conventional installation. **Chapter 20.**
- **ls** — Command used to list file names and metadata in directories. **Chapter 4.**
- **lspci** — Utility that lists devices found on the PCI bus. **Chapters 19 and 26.**
- **lsusb** — Utility that lists USB devices connected to the system. **Chapter 26.**

**M**

- **makepkg** — Slackware utility used to create packages from an installed file tree. **Chapters 17 and 21.**
- **mailx** — Simple, scriptable utility for sending and reading email in text mode. **Chapter 16.**
- **man** — Manual-page system used to consult Unix/Linux documentation. **Chapter 4.**
- **MariaDB** — Relational database management system compatible with MySQL. **Chapters 23 and 24.**
- **MBR** — Partition table structure used by legacy BIOS systems. **Chapters 2 and 3.**
- **module** — Independent kernel-loadable unit or overlay block used by the Live edition. **Chapters 19 and 20.**
- **mount** — Command used to attach a filesystem to a point in the hierarchy. **Chapter 11.**
- **mutt** — Configurable text-mode email client focused on productivity. **Chapter 16.**
- **mkinitrd** — Program that generates an `initrd` image appropriate for the hardware and required modules. **Chapter 3.**
- **modprobe** — Utility that loads kernel modules while resolving their dependencies automatically. **Chapter 19.**
- **more** — Simple pager used to view text files through the terminal. **Chapter 4.**
- **mv** — Command used to move or rename files and directories. **Chapter 4.**
- **MTA** — Mail-transfer agent responsible for sending and relaying email. **Chapter 24.**

**N**

- **netconfig** — Slackware assistant for configuring the hostname, gateway, and DNS resolution. **Chapters 2 and 14.**
- **NetworkManager** — Service that manages wired and wireless networks automatically or interactively. **Chapters 14 and 15.**
- **nmcli** — NetworkManager command-line interface for querying and changing connections. **Chapter 14.**
- **NFS** — Network filesystem that allows remote Unix/Linux directories to be mounted. **Chapters 11 and 24.**
- **nmap** — Tool for discovering hosts, ports, and services on a network. **Chapter 16.**
- **nice** — Command used to adjust the scheduling priority of a process. **Chapter 6.**
- **ncftp** — Interactive FTP client with history, resume, and navigation features. **Chapter 16.**

**O**

- **OBEX** — Bluetooth protocol used to exchange objects such as files and contacts. **Chapter 26.**
- **OverlayFS** — Filesystem that combines a read-only lower layer with a writable upper layer. **Chapter 20.**
- **OpenVPN** — VPN solution based on encrypted tunnels and server/client configurations. **Chapter 24.**
- **ownership** — Association of a file with a user owner and an owner group. **Chapter 10.**

**P**

- **package** — Distribution archive containing programs, metadata, configuration, and installation instructions. **Chapters 17 and 21.**
- **passwd** — Command used to change or lock local account passwords. **Chapter 9.**
- **pamixer** — Command-line utility for controlling PulseAudio volume. **Chapter 25.**
- **pavucontrol** — Graphical application for configuring PulseAudio volume and routing. **Chapter 25.**
- **PID** — Unique numeric identifier assigned to a running process. **Chapters 5 and 6.**
- **ping** — ICMP-based utility for testing reachability and latency between hosts. **Chapter 16.**
- **PipeWire** — Modern audio and video server used in graphical environments. **Chapters 25 and 26.**
- **pipe** — Channel that connects the output of one process to the input of another through the shell. **Chapter 5.**
- **pkgtool** — Slackware interactive interface for installing, removing, and managing packages. **Chapters 17 and 21.**
- **POP3** — Protocol used by clients to retrieve messages from a mail server. **Chapters 16 and 24.**
- **Postfix** — Mail-transfer agent used as the Slackware SMTP server. **Chapter 24.**
- **PPID** — Process identifier of a process's parent. **Chapter 6.**
- **process** — Running instance of a program with its own state, memory, and resources. **Chapters 5 and 6.**
- **ps** — Utility used to list active processes and their attributes. **Chapter 6.**
- **PulseAudio** — Intermediate audio server used for per-user mixing and stream routing. **Chapter 25.**
- **PWD** — Environment variable representing the shell's current directory. **Chapter 5.**

**R**

- **rc.d** — Directory containing initialization and service configuration scripts in Slackware. **Chapters 2 and 24.**
- **rc.inet1.conf** — Slackware file used to configure interfaces, addresses, and gateways. **Chapter 14.**
- **removepkg** — Slackware utility used to uninstall packages. **Chapter 17.**
- **rfkill** — Tool used to query and change wireless and Bluetooth radio blocking states. **Chapter 26.**
- **root** — Privileged administrative account in Unix/Linux systems. **Chapters 2, 9, and 10.**
- **root filesystem** — Filesystem containing `/` and the essential components of the system. **Chapters 2 and 11.**
- **route** — Command used to query or configure routing tables. **Chapter 14.**
- **rpm2tgz** — Converter for transforming RPM packages into the Slackware package format. **Chapter 17.**
- **rsync** — Utility for synchronizing files locally or over a network. **Chapter 16.**
- **runlevel** — System execution state that determines which services and interfaces start. **Chapters 2, 3, 7, and 24.**
- **rmmod** — Command used to remove a loaded kernel module. **Chapter 19.**
- **RPM** — Package format used by several Red Hat-derived distributions. **Chapter 17.**

**S**

- **Samba** — SMB/CIFS implementation used to share files and printers with Windows systems. **Chapters 11 and 24.**
- **sbopkg** — Community-maintained interactive SlackBuild package manager. **Chapter 21.**
- **secure boot** — UEFI feature that allows only digitally signed binaries to execute. **Chapters 2 and 20.**
- **shell** — Program that interprets commands and provides scripting, redirection, and job features. **Chapter 5.**
- **SGID** — Special bit that executes a program with its owner group or controls group inheritance in directories. **Chapter 10.**
- **SlackBuild** — Script used to obtain, compile, and package software for Slackware. **Chapter 21.**
- **SlackBuilds.org** — Community repository of scripts and metadata for building Slackware packages. **Chapter 21.**
- **slack-desc** — File providing the name and description displayed for a Slackware package. **Chapters 17 and 21.**
- **slackpkg** — Official remote package manager used to synchronize and update Slackware. **Chapters 17 and 18.**
- **SMB** — Sharing protocol used for files and printers in Windows and Samba networks. **Chapters 11 and 24.**
- **signal** — Notification sent by the system to a process to request an action or termination. **Chapter 6.**
- **SquashFS** — Compressed, read-only filesystem used by the Live edition. **Chapter 20.**
- **sudo** — Tool for executing commands as another user, normally as root. **Chapter 24.**
- **SUID** — Special bit that makes a program execute with the privileges of its owner user. **Chapter 10.**
- **swap** — Disk space used by the kernel as secondary memory or a hibernation area. **Chapters 2 and 11.**
- **symbolic link** — Shortcut or reference to another path name in the filesystem. **Chapter 4.**
- **syslinux** — Boot manager used to start Live images and other systems on BIOS. **Chapter 20.**

**T**

- **tar** — Format and utility used to collect multiple files into one archive. **Chapter 4.**
- **tcpdump** — Packet analyzer used to capture and inspect network traffic. **Chapter 16.**
- **telnet** — Client used to test TCP connections, but inadequate for secure modern networks. **Chapter 16.**
- **terminal** — Text interface used to execute commands in a console or graphical application. **Chapter 5.**
- **top** — Classic process and system-resource monitor. **Chapter 6.**
- **traceroute** — Utility that identifies network hops traversed by packets toward a destination. **Chapter 16.**
- **time zone** — Region used by the system to convert UTC time into local time. **Chapter 2.**
- **TWM** — Minimalist window manager included in the X graphical environment. **Chapter 7.**
- **txz** — Slackware package format using XZ compression. **Chapters 17 and 21.**
- **tgz** — Historical Slackware package format compressed with gzip. **Chapters 17 and 21.**

**U**

- **UEFI** — Modern firmware replacing legacy BIOS and providing support for GPT and EFI tables. **Chapters 2, 3, and 20.**
- **UID** — Unique numeric identifier assigned to a user account. **Chapters 9 and 10.**
- **umount** — Command used to detach a mounted filesystem. **Chapter 11.**
- **upgradepkg** — Slackware utility used to replace older package versions with new ones. **Chapter 17.**
- **useradd** — Non-interactive command used to create user accounts. **Chapter 9.**
- **userdel** — Command used to remove a user account. **Chapter 9.**
- **usermod** — Command used to change attributes of an existing account. **Chapter 9.**
- **UTC** — Coordinated Universal Time used internally by the system before applying the local time zone. **Chapter 2.**
- **URL** — Text address used to locate resources through protocols such as HTTP and FTP. **Chapters 16 and 23.**

**V**

- **vi** — Classic modal editor available as a standard Slackware tool. **Chapters 2 and 12.**
- **vigr** — Safe utility for editing `/etc/group` with locking and validation. **Chapter 9.**
- **vipw** — Safe utility for editing `/etc/passwd` with locking and validation. **Chapter 9.**
- **VPN** — Private virtual network created through an encrypted tunnel over a public network. **Chapter 24.**
- **vsftpd** — Lightweight, secure FTP server used on Unix/Linux systems. **Chapter 24.**

**W**

- **wget** — Non-interactive utility for downloading files over HTTP, HTTPS, and FTP. **Chapter 16.**
- **WPA2** — Wi-Fi security standard used by domestic and enterprise networks. **Chapter 15.**
- **WPA3** — Latest generation of Wi-Fi security standards, providing stronger connection protection. **Chapter 15.**
- **wpa_supplicant** — Service that authenticates a station on protected wireless networks. **Chapter 15.**
- **WirePlumber** — Session manager used by PipeWire to control policies and devices. **Chapter 25.**
- **wireless interface** — Network interface that uses radio to connect to wireless access points. **Chapter 15.**
- **window manager** — Program responsible for window borders, positions, and graphical behavior. **Chapter 7.**
- **Window Maker** — Window manager with a style compatible with NeXT environments. **Chapter 7.**
- **wpctl** — Command-line utility for controlling PipeWire volumes and nodes. **Chapter 25.**
- **wildcard** — Shell character used to represent filename patterns, such as `*` and `?`. **Chapter 5.**

**X**

- **X Window System** — Network-oriented graphics system used for interfaces in Unix/Linux environments. **Chapter 7.**
- **X server** — Component that controls the graphics device and delivers input and output to X applications. **Chapter 7.**
- **X11** — Protocol used by the X Window System for communication between graphical clients and servers. **Chapter 7.**
- **xfs** — High-performance journaling filesystem suitable for large volumes and files. **Chapter 11.**
- **XZ** — Modern compression format based on the LZMA algorithm. **Chapters 4 and 17.**
- **XFCE** — Lightweight, fast, and relatively complete desktop environment. **Chapter 7.**
- **xorg.conf** — Historical file used to configure the X.Org graphics server manually. **Chapter 7.**
- **xrandr** — Tool used to configure monitors, resolutions, and output devices under X. **Chapter 7.**
- **xwmconfig** — Slackware program used to select a graphical environment or window manager. **Chapter 7.**
