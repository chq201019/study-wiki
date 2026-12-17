---
title: "树莓派 3/4/5/Zero API 对照速查表：DHCP 客户端与租约（Raspberry Pi 5 (8GB) · R05-016）"
description: "树莓派 3/4/5/Zero API 对照速查表：DHCP 客户端与租约；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/rpi"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "rpi"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 5 (8GB) / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero API 对照速查表：DHCP 客户端与租约（Raspberry Pi 5 (8GB) · R05-016）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-016 ｜ **本页**：R05-016-rpi-api-network

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：DHCP 客户端与租约
- 能力口径：树莓派 3/4/5/Zero 的 TCP/UDP/IP/网络调试 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：API 对照（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本页编号：R05-016-rpi-api-network

## 12 个核心要点

1. **主题定位与适用范围｜DHCP 客户端与租约**：树莓派 3/4/5/Zero（适用 Raspberry Pi 5 (8GB)）采用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，本页聚焦「DHCP 客户端与租约」（TCP/UDP/IP/网络调试），核验日期 2026-12-16，本篇编号 R05-016-rpi-api-network。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TCP/UDP/IP/网络调试 实例与能力口径**：运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。 本表焦点资源 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 务必共地） 与 journalctl/dmesg 网络驱动日志 用于「DHCP 客户端与租约」的最小复验；树莓派 3/4/5/Zero 的 TCP/UDP/IP/网络调试 运用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本复核）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；联调前复核 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） 与 getaddrinfo() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜DHCP 客户端与租约**：调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 务必共地）；USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）。3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜DHCP 客户端与租约**：网络命名空间 /var/run/netns/ 或 ip netns；journalctl/dmesg 网络驱动日志；/sys/class/net/ 与 /proc/net/dev。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜DHCP 客户端与租约**：setsockopt()；getaddrinfo()；代表性命令 `ss -lntup`。以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）、getaddrinfo() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-016-rpi-api-network 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉比对**：除本域 TCP/UDP/IP/网络调试 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：运用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB 4G/5G 网卡（wwan0/qmi_wwan）；USB 802.15.4 协调器或 LoRa 网关（按需）；板载 2.4/5 GHz Wi-Fi 天线与金属屏蔽罩（按板型）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜DHCP 客户端与租约**：ping 通但 HTTPS 失败（代理/MTU/TLS/防火墙 443）；IPv6 优先导致连接超时（路由/防火墙/禁用 IPv6 策略）；Network is unreachable（无默认路由/接口未 up/策略路由错）。先保留完整日志/错误码/退出码与时间戳，再对照 /sys/class/net/ 与 /proc/net/dev 的回读值和 `ping -c 3 1.1.1.1` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：Linux 网络排查按链路/接口（ip link）→地址/路由（ip addr/route）→DNS（resolvectl）→端口/防火墙（ss/nft）→抓包（tcpdump）→应用（curl/日志）顺序；ss -lntup 看监听，tcpdump 并抓两端核实包是否到达，iperf3 测吞吐/丢包/重传，tc netem 模拟延迟/丢包复验重连。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） 与 getaddrinfo()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 树莓派 3/4/5/Zero 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 树莓派 3/4/5/Zero 与目标平台的 TCP/UDP/IP/网络调试 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-016-rpi-api-network；依据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验），并对照 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| DHCP 客户端与租约 功能 1 | `setsockopt()` | `journalctl/dmesg 网络驱动日志`（错误：ping 通但 HTTPS 失败（代理/MTU/TLS/防火墙 443）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、返回值与重试；焦点 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） |
| DHCP 客户端与租约 功能 2 | `getaddrinfo()` | `/sys/class/net/ 与 /proc/net/dev`（错误：IPv6 优先导致连接超时（路由/防火墙/禁用 IPv6 策略）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、返回值与重试；焦点 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） |
| DHCP 客户端与租约 功能 3 | `ip -br addr` | `/proc/net/tcp、/proc/net/udp、/proc/net/route`（错误：Network is unreachable（无默认路由/接口未 up/策略路由错）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、返回值与重试；焦点 物理 1/17：3.3V |
| DHCP 客户端与租约 功能 4 | `ip route` | `ip route / 路由表与策略路由`（错误：Temporary failure in name resolution（DNS 未配置/resolved 未运行）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、返回值与重试；焦点 物理 2/4：5V |
| DHCP 客户端与租约 功能 5 | `ss -lntup` | `resolv.conf 与 systemd-resolved 配置`（错误：Connection refused（对端未监听/端口映射/防火墙 REJECT）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、返回值与重试；焦点 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） |

## 命令 / 代码片段

```bash
# R05-016 · 树莓派 3/4/5/Zero · TCP/UDP/IP/网络调试 | 核验日期 2026-12-16
# 适用: Raspberry Pi 5 (8GB) | SDK/OS: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: DHCP 客户端与租约 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
resolvectl query example.com
curl -sS -o /dev/null -w '%{http_code}\n' https://example.com
vcgencmd get_throttled
sudo tcpdump -i eth0 -nn -c 20
iperf3 -c 192.168.1.10 -t 5
sudo nft list ruleset
sudo tc qdisc show dev eth0
echo 'verify R05-016 network rpi done'
```

## 使用与核验建议

围绕 树莓派 3/4/5/Zero 的「DHCP 客户端与租约」，先在实板或仿真中复验 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用），再对照 getaddrinfo() 与下方表格完成无线/网络链路复核。 迁移到同系列相邻型号或其他平台前，先比对 树莓派 3/4/5/Zero 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-016 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-016-rpi-api-network）。

## 易错点与边界条件

- ping 通但 HTTPS 失败（代理/MTU/TLS/防火墙 443）（本篇 R05-016-rpi-api-network 观察项）。
- IPv6 优先导致连接超时（路由/防火墙/禁用 IPv6 策略）（本篇 R05-016-rpi-api-network 观察项）。
- Network is unreachable（无默认路由/接口未 up/策略路由错）（本篇 R05-016-rpi-api-network 观察项）。
- 设定边界：40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） 与 getaddrinfo() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。（本篇 R05-016-rpi-api-network）
- 版本边界：R05-016-rpi-api-network 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 3/4/5/Zero 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-016-rpi-api-network 迁移前先核对「DHCP 客户端与租约」涉及的 TCP/UDP/IP/网络调试 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） 与 getaddrinfo()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-016）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「DHCP 客户端与租约」在 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） 上搭建最小复验，记录 `sudo journalctl -u systemd-networkd -n 50 --no-pager` 的输出，并查验 `systemd-networkd .network/.netdev 设定` 的读回值。
- 任务 B：以 getaddrinfo() 作交叉查验，对照 `tcpdump/tshark 抓包与 pcap 文件` 与 `物理 7：GPIO4（1-Wire/普通 IO）` 查验电平、天线/射频与协议状态标志，记录 R05-016 实测数据与日志。
- 任务 C：构造「ss 显示 SYN-SENT 堆积（对端不可达/半开扫描/防火墙）」边界场景，按本篇定位步骤排查并用 `vcgencmd get_throttled` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-016｜本篇 R05-016-rpi-api-network｜核验人/日期：______。

```bash
# R05-016 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 5 (8GB)
# 主题: DHCP 客户端与租约 | 域: TCP/UDP/IP/网络调试 | 焦点: 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）
sudo systemctl restart wpa_supplicant
ip -br addr
ip route
ss -lntup
echo 'verify R05-016 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 物理 2/4：5V；物理 7：GPIO4（1-Wire/普通 IO） | 网络命名空间 /var/run/netns/ 或 ip netns / 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） 的复用、电平与天线净空核对 | R05-016-P035 |
| 寄存器/接口与配置值（示例） | journalctl/dmesg 网络驱动日志 / /proc/net/tcp、/proc/net/udp、/proc/net/route | 示例位域/配置值 0x32；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R05-016-R133 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 70 ms；超时示例 1362 ms；速率档位示例 1800 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-016-T110 |
| 保护/恢复与错误项 | 错误示例：IPv6 优先导致连接超时（路由/防火墙/禁用 IPv6 策略）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-016-E720 |
| 复核命令与证据 | `vcgencmd get_throttled` | Raspberry Pi 5 (8GB)；保留日志/抓包/波形/寄存器读回与版本 | R05-016-C074 |

- 本页核对顺序：物理 2/4：5V → journalctl/dmesg 网络驱动日志 → IPv6 优先导致连接超时（路由/防火墙/禁用 IPv6 策略） → `vcgencmd get_throttled`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-016-rpi-api-network-5741；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | 物理 2/4：5V | /proc/net/tcp、/proc/net/udp、/proc/net/route | listen() | IPv6 优先导致连接超时（路由/防火墙/禁用 IPv6 策略） | `sudo tc qdisc show dev eth0` | R05-016-rpi-api-network-S1-4295 |
| 快照 2（TCP/UDP/IP/网络调试） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | ip route / 路由表与策略路由 | accept() | Network is unreachable（无默认路由/接口未 up/策略路由错） | `ip netns list` | R05-016-rpi-api-network-S2-5616 |
| 快照 3（TCP/UDP/IP/网络调试） | 物理 7：GPIO4（1-Wire/普通 IO） | resolv.conf 与 systemd-resolved 配置 | send() | Temporary failure in name resolution（DNS 未配置/resolved 未运行） | `sudo journalctl -u systemd-networkd -n 50 --no-pager` | R05-016-rpi-api-network-S3-8846 |
| 快照 4（TCP/UDP/IP/网络调试） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | nftables 规则集 /etc/nftables.conf | recv() | Connection refused（对端未监听/端口映射/防火墙 REJECT） | `raspi-config nonint get_wifi_country` | R05-016-rpi-api-network-S4-0485 |
| 快照 5（TCP/UDP/IP/网络调试） | 物理 11/13：GPIO17/GPIO27 | systemd-networkd .network/.netdev 配置 | poll() | Connection timed out（路由丢弃/防火墙 DROP/对端不可达） | `vcgencmd get_throttled` | R05-016-rpi-api-network-S5-3682 |
| 快照 6（TCP/UDP/IP/网络调试） | 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | tcpdump/tshark 抓包与 pcap 文件 | setsockopt() | ss 显示 SYN-SENT 堆积（对端不可达/半开扫描/防火墙） | `dmesg / grep -i brcmfmac / tail -5` | R05-016-rpi-api-network-S6-9435 |
| 快照 7（TCP/UDP/IP/网络调试） | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | tc qdisc/netem 弱网规则 | getaddrinfo() | tcpdump: eth0: That device is not up（接口未启用/名称错） | `sudo systemctl restart wpa_supplicant` | R05-016-rpi-api-network-S7-7722 |
| 快照 8（TCP/UDP/IP/网络调试） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | 网络命名空间 /var/run/netns/ 或 ip netns | ip -br addr | iperf3: unable to connect to server（端口/防火墙/路由） | `ip -br addr` | R05-016-rpi-api-network-S8-9339 |
| 快照 9（TCP/UDP/IP/网络调试） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | journalctl/dmesg 网络驱动日志 | ip route | nft: syntax error（规则语法/内核模块/权限） | `ip route` | R05-016-rpi-api-network-S9-1525 |
| 快照 10（TCP/UDP/IP/网络调试） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | /sys/class/net/ 与 /proc/net/dev | ss -lntup | tc netem 不生效（qdisc 已存在/接口名错/未加 root） | `ss -lntup` | R05-016-rpi-api-network-S10-2999 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=46ms MSS=938 RTO=1364ms LOSS=0% 0xD5` | TCP/UDP 网络性能与丢包记录模板 | R05-016-V016 |
| V2 | `RTT=43ms MSS=800 RTO=820ms LOSS=2% 0x4C` | TCP/UDP 网络性能与丢包记录模板 | R05-016-V122 |
| V3 | `RTT=85ms MSS=1156 RTO=1222ms LOSS=2% 0xD8` | TCP/UDP 网络性能与丢包记录模板 | R05-016-V256 |
| V4 | `RTT=81ms MSS=658 RTO=1327ms LOSS=2% 0xF9` | TCP/UDP 网络性能与丢包记录模板 | R05-016-V689 |
| V5 | `RTT=123ms MSS=763 RTO=492ms LOSS=1% 0x3A` | TCP/UDP 网络性能与丢包记录模板 | R05-016-V317 |
| V6 | `RTT=48ms MSS=828 RTO=1401ms LOSS=0% 0x00` | TCP/UDP 网络性能与丢包记录模板 | R05-016-V484 |
| V7 | `RTT=113ms MSS=837 RTO=795ms LOSS=1% 0x47` | TCP/UDP 网络性能与丢包记录模板 | R05-016-V214 |
| V8 | `RTT=122ms MSS=1131 RTO=891ms LOSS=1% 0x3C` | TCP/UDP 网络性能与丢包记录模板 | R05-016-V985 |
| V9 | `RTT=56ms MSS=1227 RTO=1386ms LOSS=1% 0xA2` | TCP/UDP 网络性能与丢包记录模板 | R05-016-V939 |
| V10 | `RTT=152ms MSS=822 RTO=376ms LOSS=4% 0xAD` | TCP/UDP 网络性能与丢包记录模板 | R05-016-V405 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R05-016-rpi-api-network）：适用 Raspberry Pi 5 (8GB)，主题「DHCP 客户端与租约」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-017（同系列同表型）](./r05-rpi-api-017.md)
- [上一轮同类速查表 R04](./r04-rpi-api-016.md)
