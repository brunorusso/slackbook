# Foreward

## Intended Audience




## Why A New Slackware Book?

Slackware Linux is the oldest surviving commercial Linux distribution, yet it continues to evolve alongside modern hardware and software ecosystems. While Slackware preserves its traditional UNIX roots, simplicity, and upstream integrity, the landscape around it never stands still. Booting has moved from legacy MBR setups to UEFI and GRUB2; wireless networking, audio, and peripherals now rely on tools such as NetworkManager, PulseAudio, PipeWire, and BlueZ; and the community ecosystem has expanded to include SlackBuilds.org, Slackware Live Edition, ARM ports, and container workflows with Docker.

Even when a distribution resists change for change's sake, documentation inevitably becomes stale when subsystems and practices shift. This 2027 revised edition brings *Slackware Linux Essentials* up to date, bridging Slackware's timeless core principles with the tools and workflows required on modern systems.


## Conventions Used in this Book

To make commands, configuration files, and keyboard interactions easy to distinguish from explanatory text, this book follows a consistent set of typographic conventions:

* **Shell Prompts (`$` vs. `#`):** Terminal examples use `darkstar`, Slackware's default hostname. Commands intended to be run as a regular, unprivileged user are preceded by a dollar sign prompt (`darkstar:~$`), while commands that require administrative (`root`) privileges are preceded by a hash mark (`darkstar:~#` or `root@darkstar:~#`).
* **Manual Page References:** Throughout the text, commands, system calls, and configuration files are often followed by a number in parentheses—such as `man (1)` or `nfsd (8)`. This number indicates the manual page section where the documentation resides (for example, `1` for user commands, `5` for file formats and protocols, and `8` for system administration). You can view a specific section by running `man <section> <topic>`.
* **Commands, Paths, and Code Blocks:** Inline commands, flags, filenames, and directory paths (such as `ls -l`, `/etc/fstab`, or `/etc/rc.d/`) are formatted in monospace text. Multi-line terminal sessions, command outputs, and configuration file excerpts appear in dedicated code blocks.
* **Keyboard Shortcuts:** Keystrokes and key combinations are highlighted as key labels (for example, <kbd>Enter</kbd>, <kbd>Esc</kbd>, <kbd>TAB</kbd>, or <kbd>Ctrl</kbd>+<kbd>Z</kbd>). In chapters covering GNU Emacs, standard Emacs notation is also used: `C-` denotes the <kbd>Ctrl</kbd> key (e.g., `C-x C-s`) and `M-` denotes the <kbd>Meta</kbd> key (mapped to <kbd>Alt</kbd> on modern keyboards, e.g., `M-x`).
* **Notes, Tips, and Warnings:** Important caveats, system impacts, and helpful shortcuts are highlighted with bold labels such as **Note:**, **Tip:**, **Important:**, or **CAUTION:**.


## Acknowledgements

In particular, I want to thank my family—my wife, my children, and my parents. — Bruno Russo

This 2027 revised edition of *Slackware Linux Essentials* would not exist without the foundational work of the original authors—**Alan Hicks**, **Chris Lumens**, **David Cantrell**, and **Logan Johnson**. Their clarity, technical rigor, and dedication created the definitive guide that introduced generations of users to Slackware and UNIX-like administration.

Special thanks go to **Patrick Volkerding**, the founder and maintainer of Slackware Linux, whose commitment to simplicity, stability, and upstream integrity has kept the distribution true to its roots since its beginnings in 1992 and first release in 1993.

We also extend our thanks to the broader Slackware community and to the maintainers of essential projects within the ecosystem covered in these pages—including the **SlackBuilds.org** team; **Eric Hameleers (AlienBOB)**, for the *Slackware Live Edition* (`liveslak`) and for his many years of dedicated work within the community; and the contributors to **Slackware ARM**—as well as the countless upstream developers of the Linux kernel, GNU tools, X.Org, KDE Plasma, XFCE, and the various free software projects that make Slackware possible.

Finally, thank you to every reader, system administrator, and contributor who provided feedback, tested procedures, and helped keep this documentation accurate for modern Slackware systems.

- *Bruno Tadeu Russo (brunorusso), Revision Editor*
- *Eric Hameleers (AlienBob), Revision Editor*
- *Ioannis Anagnostakis (rizitis), Revision Editor*
