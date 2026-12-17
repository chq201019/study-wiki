---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——TCP Keepalive 与重连（树莓派 3/4/5/Zero → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R05-002）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：TCP Keepalive 与重连；适用 Orange Pi Zero 3/Orange Pi 3B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/other-sbc"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "other-sbc"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Orange Pi Zero 3/Orange Pi 3B / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——TCP Keepalive 与重连（树莓派 3/4/5/Zero → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R05-002）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-other-sbc-porting-network

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53） / ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB / 按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） / BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：TCP Keepalive 与重连
- 源平台口径：树莓派 3/4/5/Zero 的 TCP/UDP/IP/网络调试 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 目标平台口径：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 TCP/UDP/IP/网络调试 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：移植/验证（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本页编号：R05-002-other-sbc-porting-network

## 12 个核心要点

1. **迁移范围与版本基线｜从 树莓派 3/4/5/Zero 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台**：本页比较 树莓派 3/4/5/Zero 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 在「TCP Keepalive 与重连」（TCP/UDP/IP/网络调试）上的实现差异，核验日期 2026-12-16，本表编号 R05-002-other-sbc-porting-network；源 SDK 基线 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，目标 SDK 基线 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO，源文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt），目标文档 BeagleBone Black SRM。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：树莓派 3/4/5/Zero：运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。（树莓派 3/4/5/Zero 的 TCP/UDP/IP/网络调试 运用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本比对）。）；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 TCP/UDP/IP/网络调试 运用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本比对）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 物理 11/13：GPIO17/GPIO27 与 nft list ruleset 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：树莓派 3/4/5/Zero：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；物理 11/13：GPIO17/GPIO27。BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同）；NanoPi 40-pin/24-pin 排针（按板型）。树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：树莓派 3/4/5/Zero：/sys/class/net/ 与 /proc/net/dev；/proc/net/tcp、/proc/net/udp、/proc/net/route。BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：/sys/class/net/ 与 /proc/net/dev；/proc/net/tcp、/proc/net/udp、/proc/net/route。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：树莓派 3/4/5/Zero：socket()；connect()；命令 `echo verify`。BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：socket()；connect()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：树莓派 3/4/5/Zero：systemd-networkd 与 NetworkManager 以免并且管理同一接口，代理需并且处理 HTTP_PROXY/no_proxy 与 TLS 证书；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：systemd-networkd 与 NetworkManager 以免并且管理同一接口，代理需并且处理 HTTP_PROXY/no_proxy 与 TLS 证书。对照表 5 行给出引脚/控制器/API/错误/复验维度，复核卡与示例向量带 R05-002-other-sbc-porting-network 定位码；先按 实板复验重点 物理 11/13：GPIO17/GPIO27 与 nft list ruleset 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 TCP/UDP/IP/网络调试 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：树莓派 3/4/5/Zero 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 负责驱动/固件按板型匹配；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：树莓派 3/4/5/Zero 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：树莓派 3/4/5/Zero 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：树莓派 3/4/5/Zero 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：树莓派 3/4/5/Zero 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：树莓派 3/4/5/Zero 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：树莓派 3/4/5/Zero 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：树莓派 3/4/5/Zero：板载 2.4/5 GHz Wi-Fi 天线与金属屏蔽罩（按板型）；RJ45 千兆以太网口（Pi 3B+/4B/5 按板型）。BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：板载或 USB Wi-Fi/BT 模组（按具体板卡）；RJ45 以太网口（按具体载板）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：树莓派 3/4/5/Zero：iperf3: unable to connect to server（端口/防火墙/路由）；nft: syntax error（规则语法/内核模块/权限）；tc netem 不生效（qdisc 已存在/接口名错/未加 root）。BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：iperf3: unable to connect to server（端口/防火墙/路由）；nft: syntax error（规则语法/内核模块/权限）；tc netem 不生效（qdisc 已存在/接口名错/未加 root）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：树莓派 3/4/5/Zero：容器/命名空间注意 veth、路由与 NAT 规则，生产防火墙默认拒绝只放行必要端口；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：容器/命名空间注意 veth、路由与 NAT 规则，生产防火墙默认拒绝只放行必要端口。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 树莓派 3/4/5/Zero 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-002-other-sbc-porting-network；源侧 树莓派 3/4/5/Zero 依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节），目标侧 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 依据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | 树莓派 3/4/5/Zero 做法/寄存器/API | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | 树莓派 3/4/5/Zero：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） | 按「TCP Keepalive 与重连」逐项改写并回归；先查 树莓派 3/4/5/Zero 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的协议能力口径，再执行验证步骤（R05-002） |
| 控制器实例/寄存器/接口 | 树莓派 3/4/5/Zero：/sys/class/net/ 与 /proc/net/dev | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：/sys/class/net/ 与 /proc/net/dev | 按「TCP Keepalive 与重连」逐项改写并回归；先查 树莓派 3/4/5/Zero 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的协议能力口径，再执行验证步骤（R05-002） |
| API/命令/工具链 | 树莓派 3/4/5/Zero：socket() | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：socket() | 按「TCP Keepalive 与重连」逐项改写并回归；先查 树莓派 3/4/5/Zero 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的协议能力口径，再执行验证步骤（R05-002） |
| 错误码/重试/日志 | 树莓派 3/4/5/Zero：iperf3: unable to connect to server（端口/防火墙/路由） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：iperf3: unable to connect to server（端口/防火墙/路由） | 按「TCP Keepalive 与重连」逐项改写并回归；先查 树莓派 3/4/5/Zero 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的协议能力口径，再执行验证步骤（R05-002） |
| 固件/安全/验证与回归 | 树莓派 3/4/5/Zero：sudo tcpdump -i eth0 -nn -c 20 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：sudo tcpdump -i eth0 -nn -c 20 | 按「TCP Keepalive 与重连」逐项改写并回归；先查 树莓派 3/4/5/Zero 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的协议能力口径，再执行验证步骤（R05-002） |

## 命令 / 代码片段

### 树莓派 3/4/5/Zero 侧片段

```bash
# R05-002 · 树莓派 3/4/5/Zero · TCP/UDP/IP/网络调试 | 核验日期 2026-12-16
# 适用: 树莓派 3/4/5/Zero | SDK/OS: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: TCP Keepalive 与重连 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ss -lntup
ping -c 3 1.1.1.1
dmesg | grep -i brcmfmac | tail -5
resolvectl query example.com
curl -sS -o /dev/null -w '%{http_code}\n' https://example.com
sudo tcpdump -i eth0 -nn -c 20
iperf3 -c 192.168.1.10 -t 5
echo 'verify R05-002 network rpi done'
```

### BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧片段

```bash
# R05-002 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · TCP/UDP/IP/网络调试 | 核验日期 2026-12-16
# 适用: Orange Pi Zero 3/Orange Pi 3B | SDK/OS: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
# 主题: TCP Keepalive 与重连 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ss -lntup
ping -c 3 1.1.1.1
armbian-config --help 2>/dev/null | head -5
resolvectl query example.com
curl -sS -o /dev/null -w '%{http_code}\n' https://example.com
sudo tcpdump -i eth0 -nn -c 20
iperf3 -c 192.168.1.10 -t 5
echo 'verify R05-002 network other-sbc done'
```

## 使用与核验建议

本篇面向 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Orange Pi Zero 3/Orange Pi 3B）的「TCP Keepalive 与重连」场景，先锁定焦点接口 NanoPi 40-pin/24-pin 排针（按板型） 与 nft list ruleset，再按对照表规划引脚、电平、协议栈设定、命令与复验点。 本篇给出从 树莓派 3/4/5/Zero 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-002-other-sbc-porting-network）。

## 易错点与边界条件

- iperf3: unable to connect to server（端口/防火墙/路由）（本篇 R05-002-other-sbc-porting-network 观察项）。
- nft: syntax error（规则语法/内核模块/权限）（本篇 R05-002-other-sbc-porting-network 观察项）。
- tc netem 不生效（qdisc 已存在/接口名错/未加 root）（本表 R05-002-other-sbc-porting-network 观察项）。
- 设定边界：NanoPi 40-pin/24-pin 排针（按板型） 与 nft list ruleset 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。（本篇 R05-002-other-sbc-porting-network）
- 版本边界：R05-002-other-sbc-porting-network 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 树莓派 3/4/5/Zero 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 树莓派 3/4/5/Zero 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 TCP/UDP/IP/网络调试 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 NanoPi 40-pin/24-pin 排针（按板型） 的目标接口与 rpi→other-sbc 差异（R05-002-other-sbc-porting-network）。
- 步骤 2（控制器/寄存器/接口）：把源侧 /sys/class/net/ 与 /proc/net/dev 改写为目标侧 /sys/class/net/ 与 /proc/net/dev，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-002-other-sbc-porting-network）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 socket() 改写为目标侧 socket()，重写连接/收发/重试/TLS 证书与 iperf3: unable to connect to server（端口/防火墙/路由） 的错误恢复（R05-002-other-sbc-porting-network）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sudo tcpdump -i eth0 -nn -c 20` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-002-other-sbc-porting-network）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 版本、实测数据与遗留差异（R05-002-other-sbc-porting-network）。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「TCP Keepalive 与重连」在 NanoPi 40-pin/24-pin 排针（按板型） 上搭建最小复验，记录 `gpiodetect` 的输出，并查验 `tc qdisc/netem 弱网规则` 的读回值。
- 任务 B：以 nft list ruleset 作交叉核对，对照 `网络命名空间 /var/run/netns/ 或 ip netns` 与 `40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）` 核对电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「Network is unreachable（无默认路由/接口未 up/策略路由错）」边界场景，按本表定位步骤排查并用 `ip route` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-002｜本篇 R05-002-other-sbc-porting-network｜核验人/日期：______。

```bash
# R05-002 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Orange Pi Zero 3/Orange Pi 3B
# 主题: TCP Keepalive 与重连 | 域: TCP/UDP/IP/网络调试 | 焦点: NanoPi 40-pin/24-pin 排针（按板型）
ping -c 3 1.1.1.1
resolvectl query example.com
curl -sS -o /dev/null -w '%{http_code}\n' https://example.com
sudo tcpdump -i eth0 -nn -c 20
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计）；40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | /sys/class/net/ 与 /proc/net/dev / Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） 的复用、电平与天线净空核对 | R05-002-P626 |
| 寄存器/接口与配置值（示例） | /proc/net/tcp、/proc/net/udp、/proc/net/route / resolv.conf 与 systemd-resolved 配置 | 示例位域/配置值 0x43；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R05-002-R148 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 84 ms；超时示例 1727 ms；速率档位示例 1650 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T852 |
| 保护/恢复与错误项 | 错误示例：nft: syntax error（规则语法/内核模块/权限）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E709 |
| 复核命令与证据 | `ip route` | Orange Pi Zero 3/Orange Pi 3B；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C716 |

- 本页核对顺序：RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） → /proc/net/tcp、/proc/net/udp、/proc/net/route → nft: syntax error（规则语法/内核模块/权限） → `ip route`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-other-sbc-porting-network-2990；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | resolv.conf 与 systemd-resolved 配置 | curl -sS -o /dev/null -w '%&#123;http_code&#125;' | nft: syntax error（规则语法/内核模块/权限） | `dmesg / grep -i wifi / tail -5` | R05-002-other-sbc-porting-network-S1-9512 |
| 快照 2（TCP/UDP/IP/网络调试） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | nftables 规则集 /etc/nftables.conf | tcpdump -i eth0 -nn | tc netem 不生效（qdisc 已存在/接口名错/未加 root） | `armbian-config --help 2>/dev/null / head -5` | R05-002-other-sbc-porting-network-S2-5173 |
| 快照 3（TCP/UDP/IP/网络调试） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | systemd-networkd .network/.netdev 配置 | nft list ruleset | socket 返回 EMFILE/ENFILE（文件描述符耗尽/未关闭连接） | `gpiodetect` | R05-002-other-sbc-porting-network-S3-9738 |
| 快照 4（TCP/UDP/IP/网络调试） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | tcpdump/tshark 抓包与 pcap 文件 | iperf3 -c | ping 通但 HTTPS 失败（代理/MTU/TLS/防火墙 443） | `ip -br addr` | R05-002-other-sbc-porting-network-S4-7454 |
| 快照 5（TCP/UDP/IP/网络调试） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | tc qdisc/netem 弱网规则 | tc qdisc add dev eth0 root netem delay 50ms | IPv6 优先导致连接超时（路由/防火墙/禁用 IPv6 策略） | `ip route` | R05-002-other-sbc-porting-network-S5-3380 |
| 快照 6（TCP/UDP/IP/网络调试） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | 网络命名空间 /var/run/netns/ 或 ip netns | socket() | Network is unreachable（无默认路由/接口未 up/策略路由错） | `ss -lntup` | R05-002-other-sbc-porting-network-S6-0875 |
| 快照 7（TCP/UDP/IP/网络调试） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | journalctl/dmesg 网络驱动日志 | connect() | Temporary failure in name resolution（DNS 未配置/resolved 未运行） | `ping -c 3 1.1.1.1` | R05-002-other-sbc-porting-network-S7-6423 |
| 快照 8（TCP/UDP/IP/网络调试） | BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | /sys/class/net/ 与 /proc/net/dev | bind() | Connection refused（对端未监听/端口映射/防火墙 REJECT） | `resolvectl query example.com` | R05-002-other-sbc-porting-network-S8-2749 |
| 快照 9（TCP/UDP/IP/网络调试） | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | /proc/net/tcp、/proc/net/udp、/proc/net/route | listen() | Connection timed out（路由丢弃/防火墙 DROP/对端不可达） | `curl -sS -o /dev/null -w '%{http_code}\n' https://example.com` | R05-002-other-sbc-porting-network-S9-7808 |
| 快照 10（TCP/UDP/IP/网络调试） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | ip route / 路由表与策略路由 | accept() | ss 显示 SYN-SENT 堆积（对端不可达/半开扫描/防火墙） | `sudo tcpdump -i eth0 -nn -c 20` | R05-002-other-sbc-porting-network-S10-9640 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=152ms MSS=1102 RTO=1968ms LOSS=4% 0xD5` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V404 |
| V2 | `RTT=27ms MSS=1404 RTO=779ms LOSS=0% 0x80` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V761 |
| V3 | `RTT=149ms MSS=1115 RTO=1155ms LOSS=2% 0xC0` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V287 |
| V4 | `RTT=40ms MSS=591 RTO=907ms LOSS=2% 0x9A` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V885 |
| V5 | `RTT=56ms MSS=1243 RTO=817ms LOSS=2% 0x49` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V659 |
| V6 | `RTT=168ms MSS=1153 RTO=1647ms LOSS=3% 0xCB` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V319 |
| V7 | `RTT=78ms MSS=1083 RTO=443ms LOSS=2% 0x87` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V819 |
| V8 | `RTT=8ms MSS=779 RTO=1627ms LOSS=1% 0x7B` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V107 |
| V9 | `RTT=64ms MSS=1063 RTO=316ms LOSS=4% 0xBC` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V365 |
| V10 | `RTT=168ms MSS=652 RTO=1249ms LOSS=1% 0x06` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V858 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）

- 口径说明（R05-002-other-sbc-porting-network）：适用 Orange Pi Zero 3/Orange Pi 3B，主题「TCP Keepalive 与重连」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-other-sbc-porting-003.md)
- [上一轮同类速查表 R04](./r04-other-sbc-porting-002.md)
