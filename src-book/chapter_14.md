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

```text
# /etc/resolv.conf - Domain Name System configuration
nameserver 1.1.1.1
nameserver 8.8.8.8
search example.com
```


## 14.4 DNS

You should immediately notice the addition of a default route. This specifies what router should be used to reach any addresses that aren't specified elsewhere in our routing table. Now, when we try to connect to say, 64.57.102.34, the information will be sent to 192.168.1.254 which is responsible for delivering the data for us. Unfortunately, we're still not quite through. We need some way of converting domain names like slackware.com into IP addresses that the computer can use. For that, we need to make use of a DNS server.

Fortunately, setting up your computer to use an external (or even an internal) DNS server is very easy. You'll need to use your favorite text editor and open the `/etc/resolv.conf` file. Don't ask me what happened to the <kbd>e</kbd> . On my computer, `resolv.conf` looks like this.

```text

#/etc/resolv.conf
search lizella.net
nameserver 192.168.1.254
```

Many users won't need the `search` line. This is used to map hostnames to domain names. Basically, if I attempt to connect to "barnowl", the computer knows to look for "barnowl.lizella.net" thanks to this search line. We're mainly interested in the `nameserver` line. This tells Slackware what domain name servers (DNS) to connect to. Generally speaking, these should always be specified by IP address. If you know what DNS servers you should use, you can just add them one at a time to individual nameserver lines. In fact, I don't know of any practical limit to the number of nameservers that can be specified in `resolv.conf` , so add as many as you like. Once this is done, you should be able to communicate with other hosts via their fully qualified domain name.

But Alan! That's a lot of hard work! I don't want to do this time and again for dozens or even hundreds of machines. You're absolutely right, and that's why smarter people than you and me created DHCP. DHCP stands for Dynamic Host Control Protocol and is a method for automatically configuring computers with unique IP addresses, netmasks, gateways, and DNS servers. Most of the time, you'll want to use DHCP. The majority of wireless routers, DSL or cable modems, even firewalls all have DHCP servers to can make your life much easier. Slackware includes two main tools for connecting to an exising DHCP server and can even act as a DHCP server for other computers. For now though, we're just going to look at DHCP clients.

First on our list is `dhcpcd` (8), part of the ISC DHCP utilities. Assuming your computer is physically connected to your network, and that you have an operating DHCP server on that network, you can configure your NIC in one shot.

```text

darkstar:~/ dhcpcd eth0

```

If everything went according to plan, your NIC should be properly configured, and you should be able to communicate with other computers on your network, and with the Internet at large. If for some reason, `dhcpcd` fails, you may want to try `dhclient` (8). `dhclient` is an alternative to `dhcpcd` and works in basically the same way.

```text

darkstar:~/ dhclient eth0
Listening on LPF/eth0/00:1c:b3:ba:ad:4c
Sending on   LPF/eth0/00:1c:b3:ba:ad:4c
Sending on   Socket/fallback
DHCPREQUEST on eth0 to 255.255.255.255 port 67
DHCPACK from 192.168.1.254
bound to 192.168.1.198 -- renewal in 8547 seconds.

```

Why does Slackware include two DHCP clients? Sometimes a particular DHCP server may be broken and not respond well to either `dhcpcd` or `dhclient` . In those cases, you can fall back to the other DHCP client in hopes of getting a valid response from the server. Traditionally, Slackware uses `dhcpcd` , and this works in the vast majority of cases, but it may become necessary at some point for you to use `dhclient` instead. Both are excellent DHCP clients, so use whichever you prefer.

## 14.3 Automatic Configuration with rc.inet1.conf

Manually configuring interfaces is an important skill to have, but it can become tedious. No one wants to manually setup their Internet connection every time the system boots. More importantly, you may not always have physical access to the machine when it boots. Slackware makes it easy to automatically configure ethernet (and wireless) cards at system startup with `/etc/rc.d/rc.inet1.conf` . For now, we're going to focus on traditional wired ethernet networking; the next chapter will discuss various wireless options.

`rc.inet1.conf` is an incredibly powerful configuration file, capable of configuring most of your network cards automatically when Slackware is started. The file is filled with useful comments, but there is also a man page that more thoroughly discusses its use. To begin, we're going to look at some of the options used on one of my personal machines.

```text

#Config information for eth0:
IPADDR[0]="192.168.1.250"
NETMASK[=]"255.255.255.0"
USE_DHCP[0]=""
DHCP_HOSTNAME[0]=""
#Some lines ommitted.
GATEWAY="192.168.1.254"

```

This represents most of the information necessary to configure a static IP address on a single ethernet controller. `netconfig` will usually fill in these values for a single ethernet device for you. If you have multiple network cards in your machine and need all of them activated automatically at boot time, then you'll need to edit or add additional entries into this file in the same manner as above. First, let me go over some of the basics.

As you may have already guessed, IPADDR[n] is the Internet Protocol Address for the n network interface card. Typically, n corrosponds to `eth0` , `eth1` , and so on, but this isn't always the case. You can specify these values to pertain to a different network controller with the IFNAME[n] variable, but we will reserve that for , as it more commonly pertains to wireless network controllers.

Likewise, NETMASK[n] is the subnet mask to use for the network controller. If these lines are left empty, then static IP addresses will not be automatically assigned to this network controller. The USE_DHCP[n] variable tells Slackware (naturally) to use DHCP to configure the interface. DHCP_HOSTNAME[n] is rarely used, but some DHCP servers may require it. In that case, it must be set to a valid hostname. Finally, we come to the GATEWAY variable. It is actually set lower in the file than it appears in my example, and it controls the default gateway to use. You may be wondering why there is no GATEWAY[n] variable. The answer to that lies in how Internet Protocol works. I won't go into an in-depth discussion on that subject, but suffice it to say that there is only ever one default route that a computer can use no matter how many interfaces are attached to it.

If you need to use static IP addressing, you will have to obtain a unique static IP address and the subnet mask for the interface, as well as the default gateway address, and enter those here. There is no place to enter DNS information in `rc.inet1.conf` , so DNS servers will have to be manually placed into `resolv.conf` as discussed in . Of course, if you use `netconfig` , this will be handled for you by that program. Now let's take a look at another interface on my computer.

```text

#Config information for eth1:
IPADDR[1]=""
NETMASK[1]=""
USE_DHCP[1]="yes"
DHCP_HOSTNAME[1]=""

```

Here I am telling Slackware to configure eth1 using DHCP. I do not need to set the IPADDR[1] or NETMASK[1] variables when using DHCP (in fact, if they are set, they will be ignored). Slackware will happily contact a DHCP server as soon as the machine begins to boot.
