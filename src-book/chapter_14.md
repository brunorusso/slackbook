# 14. Networking


## 14.1 Network Architecture & `netconfig` Overview

Computers are far more useful when they can communicate with one another. Whether you are building a enterprise server infrastructure with hundreds of nodes or simply configuring a workstation for internet access, network setup in Slackware Linux is designed to be simple, transparent, and direct.

This chapter covers the configuration of wired and wireless network interfaces, static and dynamic address assignments, domain name resolution, and network management services.


**Static vs. Dynamic Addressing**

Network configurations fall into two primary categories:

* **Static IP Addresses:** Fixed, permanent IP addresses assigned manually to a specific interface. Static addressing is essential for servers (such as web, database, or SSH servers) so that client machines can consistently locate them across the network.
* **Dynamic IP Addresses:** Temporary addresses assigned automatically by a central server using **DHCP (Dynamic Host Configuration Protocol)** or **SLAAC (Stateless Address Autoconfiguration)**. Dynamic addressing is the standard choice for laptops, desktop workstations, and virtual machines that move between networks or do not host network services.


**Modern Internet Protocol: IPv4 and IPv6**

While early networks relied strictly on **IPv4** (32-bit addresses such as `192.168.1.100`), modern Slackware networks fully support **IPv6** (128-bit addresses such as `fe80::1`). Slackware supports dual-stack configurations, allowing IPv4 and IPv6 to operate simultaneously on the same network interface.


**Managing Networks in Slackware: `rc.inet1` vs. `NetworkManager`**

Slackware offers two primary approaches for network management:

1. **Traditional BSD-Style Scripts (`/etc/rc.d/rc.inet1`):**
   The lightweight, script-driven approach configured via **`/etc/rc.d/rc.inet1.conf`**. Ideal for fixed servers, routers, and single-interface desktop systems where network settings rarely change.
2. **`NetworkManager`:**
   A modern network management daemon that automatically handles wired, Wi-Fi, VPN, and mobile broadband connections. It integrates with desktop system tray applets in KDE Plasma and XFCE, making it the ideal choice for laptops and mobile devices.


### The `netconfig` Utility

The easiest way to perform initial network setup is by running the **`netconfig`** tool as the `root` user:

```text
# netconfig
```


`netconfig` presents an interactive menu that guides you through setting your system Hostname, Domain Name, VLAN IDs, and choosing your network configuration method (`NetworkManager`, `DHCP`, `Static IP`, `SLAAC`, or `loopback`).
Upon completion, `netconfig` writes your settings directly to `/etc/rc.d/rc.inet1.conf`, `/etc/HOSTNAME`, and `/etc/resolv.conf`.


## 14.2 Manual Configuration

Ok, so you've installed Slackware and setup a desktop environment, but you can't get it to connect to the Internet or your local network—what do you do? Fortunately, Slackware includes traditional command-line utilities to inspect and configure your Network Interface Cards (NICs). 

The primary tool historically used in Slackware for this purpose is **`ifconfig`**. 

> **Note on Persistent Settings:**
> Commands executed directly in the shell using `ifconfig` (or `ip`) apply changes **immediately in memory**. These settings will be lost upon reboot. To make changes permanent across system restarts, you must update **/etc/rc.d/rc.inet1.conf**.


**Using `ifconfig`**

`ifconfig` is a powerful utility capable of bringing network interfaces up or down, assigning IP addresses, and displaying network statistics.


```bash
darkstar:~# ifconfig
eth0: flags=4099<UP,BROADCAST,MULTICAST>  mtu 1500
        ether 0c:cc:47:ea:bb:3c  txqueuelen 1000  (Ethernet)
        RX packets 0  bytes 0 (0.0 B)
        RX errors 0  dropped 0  overruns 0  frame 0
        TX packets 0  bytes 0 (0.0 B)
        TX errors 0  dropped 0 overruns 0  carrier 0  collisions 0

lo: flags=73<UP,LOOPBACK,RUNNING>  mtu 65536
        inet 127.0.0.1  netmask 255.0.0.0
        inet6 ::1  prefixlen 128  scopeid 0x10<host>
        loop  txqueuelen 1000  (Local Loopback)
        RX packets 1078  bytes 1774866 (1.6 MiB)
        RX errors 0  dropped 0  overruns 0  frame 0
        TX packets 1078  bytes 1774866 (1.6 MiB)
        TX errors 0  dropped 0 overruns 0  carrier 0  collisions 0

wlan0: flags=4163<UP,BROADCAST,RUNNING,MULTICAST>  mtu 1500
        inet 192.168.1.102  netmask 255.255.255.0  broadcast 192.168.1.255
        ether b8:1e:a4:f0:e3:79  txqueuelen 1000  (Ethernet)
        RX packets 267952  bytes 250511070 (238.9 MiB)
        RX errors 0  dropped 197  overruns 0  frame 0
        TX packets 88631  bytes 33084037 (31.5 MiB)
        TX errors 0  dropped 10 overruns 0  carrier 0  collisions 0

```

**Display all interfaces (including inactive ones):**

```bash
darkstar:~# ifconfig -a
```

**Assign an IP address and netmask manually:**

```bash
darkstar:~# ifconfig eth0 192.168.1.50 netmask 255.255.255.0 up
```

### 14.2.1 Modern CLI Management: `nmcli` (NetworkManager)

If your system relies on **NetworkManager** (the default choice for laptops and desktop environments in Slackware), managing network interfaces and connections from the command line is handled via **`nmcli`**.

Unlike `ifconfig` or `route`, which modify kernel runtime tables directly in memory, `nmcli` interacts directly with the NetworkManager daemon. Consequently, configurations created or modified via `nmcli` are automatically saved to persistent profile files in `/etc/NetworkManager/system-connections/` and survive system reboots.


**Core Concepts: Devices vs. Connections**

`nmcli` organizes network management into two primary objects:

* **`device` (or `dev`):** Represents the physical or virtual network interface hardware attached to your machine (e.g., `eth0`, `wlan0`).
* **`connection` (or `con`):** Represents a configured network profile (SSID parameters, IP addresses, gateways, DNS servers) assigned to an interface.


1. **Inspecting Devices and Active Connections**

To view the current status of all recognized network hardware:

```bash
darkstar:~# nmcli device status
DEVICE         TYPE      STATE                     CONNECTION 
wlan0          wifi      connected                 HO         
lo             loopback  connected (externally)    lo         
p2p-dev-wlan0  wifi-p2p  disconnected              --         
eth0           ethernet  not available             --   
```

To display details for a specific interface (including assigned IPv4/IPv6 addresses, gateway, and DNS servers):

```bash
darkstar:~# nmcli device show wlan0
GENERAL.DEVICE:                         wlan0
GENERAL.TYPE:                           wifi
GENERAL.HWADDR:                         B8:1E:A4:F0:E3:79
GENERAL.MTU:                            1500
GENERAL.STATE:                          100 (connected)
GENERAL.CONNECTION:                     HO
GENERAL.CON-PATH:                       /org/freedesktop/NetworkManager/ActiveConnection/5
IP4.ADDRESS[1]:                         192.168.1.102/24
IP4.GATEWAY:                            192.168.1.1
IP4.ROUTE[1]:                           dst = 192.168.1.0/24, nh = 0.0.0.0, mt = 600
IP4.ROUTE[2]:                           dst = 0.0.0.0/0, nh = 192.168.1.1, mt = 600
IP4.DNS[1]:                             8.8.8.8
IP4.DNS[2]:                             192.168.1.1
IP4.WINS[1]:                            192.168.1.1
IP6.GATEWAY:                            --
```

To list all saved connection profiles on your system:

```bash
darkstar:~# nmcli connection show
NAME                UUID                                  TYPE      DEVICE 
HO                  479979c4-c398-4ed2-81b1-dd85027d8ce8  wifi      wlan0  
lo                  3b542d6d-ff30-4dfd-904e-5ffb54c94013  loopback  lo     
OFFICE              b9026b0f-6e0b-430f-82df-470227f1c3be  wifi      --     
OFFICE              ff514d10-d32c-4249-a0bf-c318f24d87e7  wifi      --     
Office              911aa73d-b3c7-43be-8ab3-1c3ad222780f  wifi      --     
Wired connection 1  d2442ad4-cd66-3511-8b0e-1f916f0caca1  ethernet  -- 
```


2. **Managing Wireless Networks (Wi-Fi)**

- **nmcli makes managing wireless networks from the command line fast and straightforward:**

Scan for available Wi-Fi access points:

```bash
darkstar:~# nmcli device wifi list
IN-USE  BSSID              SSID                              MODE   BAND     CHAN  RATE         SIGNAL  BARS  SECURITY  
        C0:C9:E3:F4:7B:9C  Sala                              Infra  2.4 GHz  11    130 Mbit/s   100     ▂▄▆█  WPA2      
        C0:3D:D9:73:31:48  OFFICE                            Infra  2.4 GHz  11    130 Mbit/s   62      ▂▄▆_  WPA2      
        42:3F:8C:D3:96:86  TP-Link_Guest_9686                Infra  2.4 GHz  5     1170 Mbit/s  60      ▂▄▆_  WPA1 WPA2 
*       C0:3D:D9:73:31:4F  HO                                Infra  5 GHz    44    1170 Mbit/s  47      ▂▄__  WPA2      
```



- **Connect to a Wi-Fi network:**

```bash
darkstar:~# nmcli device wifi connect "Sala" password "MySecretPassword"
Device 'wlan0' successfully activated with '397cf794-9fa7-4b88-81bc-2d7a2ab8d6e9'.
```

3. **Creating and Modifying Connections (Static IP)**

You can also use nmcli to set up static network profiles without editing configuration files manually.

- Create a new static Ethernet connection profile:

```bash
darkstar:~# nmcli connection add type ethernet con-name "Static-Office" ifname eth0 ip4 192.168.1.50/24 gw4 192.168.1.1
```

- Configure DNS servers for the profile:

```bash
darkstar:~# nmcli connection modify "Static-Office" ipv4.dns "8.8.8.8 1.1.1.1"
```

- Activate or deactivate a connection profile:

```bash
darkstar:~# nmcli connection up "Static-Office"
darkstar:~# nmcli connection down "Static-Office"
```



## 14.3 Routing and Default Gateway (`route`)

Once an IP address and subnet mask are assigned to a network interface, your computer can communicate with other hosts on the local subnet. However, to access external networks or the Internet, your system must know where to send outbound traffic destined for remote networks. This is managed by the kernel's **routing table** using the **`route`** utility.


**Inspecting the Routing Table**

Running **`route`** displays the kernel's active routing table. 

> **Pro-Tip: Use `route -n` to Avoid DNS Delays**
> By default, `route` attempts to resolve IP addresses into domain names. If your DNS servers are not yet configured, `route` may pause or hang while waiting for DNS timeouts. Adding the **`-n`** flag forces `route` to display numerical IP addresses immediately.


```bash
darkstar:~# route -n
Kernel IP routing table
Destination     Gateway         Genmask         Flags Metric Ref    Use Iface
0.0.0.0         192.168.1.1     0.0.0.0         UG    600    0        0 wlan0
127.0.0.0       0.0.0.0         255.0.0.0       U     0      0        0 lo
192.168.1.0     0.0.0.0         255.255.255.0   U     600    0        0 wlan0
```


**Understanding Routing Table Columns:**

- **Destination**: The target network or host address (0.0.0.0 represents any destination outside local subnets).
- **Gateway**: The router IP address used to reach the destination (0.0.0.0 or * indicates a directly connected local interface).
- **Genmask**: The subnet mask for the destination route.
- **Flags**: Route status indicators:
   - **U**: Route is Up and active.
   - **G**: Route uses a Gateway.
- **Iface**: The network interface used to transmit traffic for this route.


**Setting a Default Gateway**

A default gateway serves as the designated exit point for all network traffic intended for external networks or the Internet.

To manually assign a default gateway (e.g., router IP 192.168.1.1 via eth0):

```bash
darkstar:~# route add default gw 192.168.1.1 wlan0
```

Verifying the updated routing table:

```bash
darkstar:~# route -n
Kernel IP routing table
Destination     Gateway         Genmask         Flags Metric Ref    Use Iface
0.0.0.0         192.168.1.1     0.0.0.0         UG    600    0        0 wlan0
127.0.0.0       0.0.0.0         255.0.0.0       U     0      0        0 lo
192.168.1.0     0.0.0.0         255.255.255.0   U     600    0        0 wlan0
```

Notice the new `0.0.0.0` entry with the `UG flags`, indicating an active default gateway route.

To remove a default gateway route:

```bash
darkstar:~# route del default
```


**Persistent Gateway Configuration**

Like ifconfig, routes added manually using route exist only in kernel memory and will be cleared upon system reboot.

To permanently configure your default gateway in Slackware's standard BSD-style network configuration, set the GATEWAY variable in `/etc/rc.d/rc.inet1.conf`:

```text
# Default gateway setting in /etc/rc.d/rc.inet1.conf:
GATEWAY="192.168.1.1"
```


**Modern Alternative: ip route**

If you prefer using the modern iproute2 toolset:

View routes: 

```bash
darkstar:~# ip route show
```

Add default gateway: 
```bash 
darkstar:~# ip route add default via 192.168.1.1 dev eth0
```

Delete default gateway: 

```bash
darkstar:~# ip route del default
```


## 14.4 Domain Name Resolution (DNS) & `/etc/hosts`

With an IP address assigned and a default gateway configured in your routing table, your computer can reach remote IP addresses across the Internet (such as `64.57.102.36`). However, humans remember domain names like `slackware.com` rather than numerical IP addresses. 

To translate human-readable domain names into network IP addresses, Linux relies on **DNS (Domain Name System)** servers.


**Configuring `/etc/resolv.conf`**

The primary file governing system-wide DNS name resolution in Linux is **`/etc/resolv.conf`**. 

To manually specify DNS servers, open `/etc/resolv.conf` in a text editor as the `root` user and add one or more **`nameserver`** entries containing the IP addresses of your preferred DNS servers:

```bash
darkstar:~# cat /etc/resolv.conf
# Generated by NetworkManager
search example.com
nameserver 8.8.8.8
nameserver 1.1.1.1
```

**Key Directives in resolv.conf:**

- **nameserver**: Specifies the IP address of a DNS server to query. You can list up to three nameserver lines; the system queries them in order from top to bottom.
   - **Common public DNS servers** include Cloudflare (1.1.1.1, 1.0.0.1) and Google (8.8.8.8, 8.8.4.4).
- **search**: Defines default domain search suffixes. If you attempt to connect to a single hostname like server1, the system automatically appends .example.com (server1.example.com) when performing DNS lookups.


## 14.5 Automated Network Configuration (DHCP)

Manually configuring IP addresses, subnet masks, gateways, and DNS servers is an important skill, but repeating this process for dozens of devices or mobile laptops is impractical. This is why **DHCP (Dynamic Host Configuration Protocol)** was created. 

DHCP automates network setup by allowing a client system to request and receive a unique IP address, subnet mask, default gateway, and DNS servers from a central DHCP server (such as a wireless router or dedicated network appliance).

Slackware Linux includes two primary command-line DHCP client utilities: **`dhcpcd`** and **`dhclient`**.


1. **The Standard Slackware DHCP Client: `dhcpcd`**

**`dhcpcd`** (DHCP Client Daemon) is the primary and traditional DHCP client used by Slackware's boot scripts [2, 4]. Assuming your Ethernet cable is plugged in or your Wi-Fi interface is associated with an access point, you can request a dynamic IP address on demand as `root`:

```bash
darkstar:~# dhcpcd eth0
```


If the request succeeds, dhcpcd configures the interface, sets the kernel routing table gateway, and updates `/etc/resolv.conf` with the DNS servers provided by your network.


**Common dhcpcd Management Flags:**


- Request or refresh an IP address:

```bash
darkstar:~# dhcpcd eth0
```


- Renew an existing DHCP lease:

```bash
darkstar:~# dhcpcd -n eth0
```


- Release the assigned IP address and bring down the interface daemon:

```bash
darkstar:~# dhcpcd -k eth0
```


- Display active lease information:

```bash
darkstar:~# dhcpcd -U eth0
```

2. **Alternative DHCP Client: dhclient**

Slackware also includes dhclient (from the ISC DHCP suite) as an alternative DHCP client:

```
darkstar:~# dhclient eth0
Listening on LPF/eth0/00:1c:b3:ba:ad:4c
Sending on   LPF/eth0/00:1c:b3:ba:ad:4c
Sending on   Socket/fallback
DHCPREQUEST on eth0 to 255.255.255.255 port 67
DHCPACK from 192.168.1.254
bound to 192.168.1.198 -- renewal in 8547 seconds.
```

**Why Slackware Includes Two DHCP Clients**

Slackware includes both dhcpcd and dhclient to ensure maximum network compatibility. Occasionally, certain router firewalls or non-standard DHCP servers may fail to respond properly to one client implementation. If dhcpcd fails to obtain an IP lease on a particular network, dhclient serves as a reliable fallback.



3. **Persistent DHCP Configuration (/etc/rc.d/rc.inet1.conf)**

To ensure your system automatically requests a DHCP lease upon every system boot, configure the USE_DHCP array variable inside /etc/rc.d/rc.inet1.conf:

```text
# Configuration for eth0 using DHCP:
IPADDR=""
NETMASK=""
USE_DHCP="yes"
DHCP_HOSTNAME=""
```

When USE_DHCP="yes" is set, Slackware's startup initialization script (/etc/rc.d/rc.inet1) automatically launches dhcpcd for that interface during system boot.
