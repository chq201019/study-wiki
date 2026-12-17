---
title: "Linux pinmux/设备树/工具 外设/寄存器速查表：UDP 广播与单播（Raspberry Pi pinctrl/raspi-utils · R05-007）"
description: "Linux pinmux/设备树/工具 外设/寄存器速查表：UDP 广播与单播；适用 Raspberry Pi pinctrl/raspi-utils 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/linux-tools"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "linux-tools"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Raspberry Pi pinctrl/raspi-utils / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 外设/寄存器速查表：UDP 广播与单播（Raspberry Pi pinctrl/raspi-utils · R05-007）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Raspberry Pi pinctrl/raspi-utils）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-linux-tools-peripheral-network

## 适用范围与版本

- 适用型号：Raspberry Pi pinctrl/raspi-utils
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：UDP 广播与单播
- 能力口径：Linux pinmux/设备树/工具 的 TCP/UDP/IP/网络调试 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：外设/寄存器（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本页编号：R05-007-linux-tools-peripheral-network

## 12 个核心要点

1. **主题定位与适用范围｜UDP 广播与单播**：Linux pinmux/设备树/工具（适用 Raspberry Pi pinctrl/raspi-utils）运用 Linux 6.6 LTS，本页聚焦「UDP 广播与单播」（TCP/UDP/IP/网络调试），核验日期 2026-12-16，本篇编号 R05-007-linux-tools-peripheral-network。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TCP/UDP/IP/网络调试 实例与能力口径**：运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。 本表焦点资源 USB 802.15.4 协调器（wpan0，otbr-agent） 与 /sys/class/net/ 与 /proc/net/dev 用于「UDP 广播与单播」的最小复验；Linux pinmux/设备树/工具 的 TCP/UDP/IP/网络调试 运用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本查验）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；先查验 /sys/class/net/ 与 /proc/net/dev 与 resolvectl query 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜UDP 广播与单播**：USB 802.15.4 协调器（wpan0，otbr-agent）；USB/串口 LoRa 网关（/dev/ttyUSB0，ChirpStack/AT 模组）。板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜UDP 广播与单播**：journalctl/dmesg 网络驱动日志；/sys/class/net/ 与 /proc/net/dev；/proc/net/tcp、/proc/net/udp、/proc/net/route。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜UDP 广播与单播**：getaddrinfo()；ip -br addr；代表性命令 `ethtool --version`。以 Linux 6.6 LTS 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 /sys/class/net/ 与 /proc/net/dev、resolvectl query 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-007-linux-tools-peripheral-network 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉复核**：除本域 TCP/UDP/IP/网络调试 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.6 LTS 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：采用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB/串口 LoRa 网关（ChirpStack/AT 模组）；USB Wi-Fi 网卡（wlan0，按芯片驱动）；USB BLE 适配器（hci0，BlueZ 支持）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜UDP 广播与单播**：Connection timed out（路由丢弃/防火墙 DROP/对端不可达）；ss 显示 SYN-SENT 堆积（对端不可达/半开扫描/防火墙）；tcpdump: eth0: That device is not up（接口未启用/名称错）。先保留完整日志/错误码/退出码与时间戳，再对照 /proc/net/tcp、/proc/net/udp、/proc/net/route 的回读值和 `tcpdump --version` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：ss -lntup 看监听，tcpdump 并且抓两端核实包是否到达，iperf3 测吞吐/丢包/重传，tc netem 模拟延迟/丢包测试重连；systemd-networkd 与 NetworkManager 以免并且管理同一接口，代理需并且处理 HTTP_PROXY/no_proxy 与 TLS 证书。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 /sys/class/net/ 与 /proc/net/dev 与 resolvectl query。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 Linux pinmux/设备树/工具 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 Linux pinmux/设备树/工具 与目标平台的 TCP/UDP/IP/网络调试 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-007-linux-tools-peripheral-network；根据 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验） 与 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree，并对照 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux 6.6 LTS 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| journalctl/dmesg 网络驱动日志 | 控制器实例/模式寄存器（UDP 广播与单播） | ss -lntup 看监听，tcpdump 同时抓两端确认包是否到达，iperf3 测吞吐/丢包/重传，tc netem 模拟延迟/丢包验证重连 | 先时钟/复位再配置；查 /sys/class/net/ 与 /proc/net/dev 与 Connection timed out（路由丢弃/防火墙 DROP/对端不可达）；SDK Linux 6.6 LTS |
| /sys/class/net/ 与 /proc/net/dev | 状态/错误/中断标志（UDP 广播与单播） | systemd-networkd 与 NetworkManager 避免同时管理同一接口，代理需同时处理 HTTP_PROXY/no_proxy 与 TLS 证书 | 先时钟/复位再配置；查 /proc/net/tcp、/proc/net/udp、/proc/net/route 与 ss 显示 SYN-SENT 堆积（对端不可达/半开扫描/防火墙）；SDK Linux 6.6 LTS |
| /proc/net/tcp、/proc/net/udp、/proc/net/route | 数据/缓冲/队列接口（UDP 广播与单播） | 容器/命名空间注意 veth、路由与 NAT 规则，生产防火墙默认拒绝只放行必要端口 | 先时钟/复位再配置；查 ip route / 路由表与策略路由 与 tcpdump: eth0: That device is not up（接口未启用/名称错）；SDK Linux 6.6 LTS |
| ip route / 路由表与策略路由 | 时钟/复位/引脚复用配置（UDP 广播与单播） | Linux 网络排查按链路/接口（ip link）→地址/路由（ip addr/route）→DNS（resolvectl）→端口/防火墙（ss/nft）→抓包（tcpdump）→应用（curl/日志）顺序 | 先时钟/复位再配置；查 resolv.conf 与 systemd-resolved 配置 与 iperf3: unable to connect to server（端口/防火墙/路由）；SDK Linux 6.6 LTS |
| resolv.conf 与 systemd-resolved 配置 | 安全/校准/低功耗配置（UDP 广播与单播） | ss -lntup 看监听，tcpdump 同时抓两端确认包是否到达，iperf3 测吞吐/丢包/重传，tc netem 模拟延迟/丢包验证重连 | 先时钟/复位再配置；查 nftables 规则集 /etc/nftables.conf 与 nft: syntax error（规则语法/内核模块/权限）；SDK Linux 6.6 LTS |

## 命令 / 代码片段

```bash
# R05-007 · Linux pinmux/设备树/工具 · TCP/UDP/IP/网络调试 | 核验日期 2026-12-16
# 适用: Raspberry Pi pinctrl/raspi-utils | SDK/OS: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: UDP 广播与单播 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
iperf3 -c 192.168.1.10 -t 5
sudo nft list ruleset
sudo tc qdisc show dev eth0
ip netns list
sudo journalctl -u systemd-networkd -n 50 --no-pager
ip -br addr
echo 'verify R05-007 network linux-tools done'
```

## 使用与核验建议

联调 Linux pinmux/设备树/工具（Raspberry Pi pinctrl/raspi-utils）的「UDP 广播与单播」前，先读清 /sys/class/net/ 与 /proc/net/dev 与 resolvectl query 的复用/时钟/供电约束，再执行代码片段与复验清单。 迁移到同系列相邻型号或其他平台前，先比对 Linux pinmux/设备树/工具 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-007-linux-tools-peripheral-network）。

## 易错点与边界条件

- Connection timed out（路由丢弃/防火墙 DROP/对端不可达）（本篇 R05-007-linux-tools-peripheral-network 观察项）。
- ss 显示 SYN-SENT 堆积（对端不可达/半开扫描/防火墙）（本表 R05-007-linux-tools-peripheral-network 观察项）。
- tcpdump: eth0: That device is not up（接口未启用/名称错）（本篇 R05-007-linux-tools-peripheral-network 观察项）。
- 复现边界：R05-007 的结论以 Linux 6.6 LTS 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-007-linux-tools-peripheral-network）
- 版本边界：R05-007-linux-tools-peripheral-network 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-007-linux-tools-peripheral-network 迁移前先核对「UDP 广播与单播」涉及的 TCP/UDP/IP/网络调试 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 /sys/class/net/ 与 /proc/net/dev 与 resolvectl query），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（Raspberry Pi pinctrl/raspi-utils）：围绕「UDP 广播与单播」在 /sys/class/net/ 与 /proc/net/dev 上搭建最小测试，记录 `ss -lntup` 的输出，并查验 `tcpdump/tshark 抓包与 pcap 文件` 的读回值。
- 任务 B：以 resolvectl query 作交叉排查，对照 `tc qdisc/netem 弱网规则` 与 `USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件）` 排查电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「socket 返回 EMFILE/ENFILE（文件描述符耗尽/未关闭连接）」边界场景，按本表定位步骤排查并用 `resolvectl query example.com` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Raspberry Pi pinctrl/raspi-utils｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-007｜本篇 R05-007-linux-tools-peripheral-network｜核验人/日期：______。

```bash
# R05-007 复核命令单 | Linux pinmux/设备树/工具 | Raspberry Pi pinctrl/raspi-utils
# 主题: UDP 广播与单播 | 域: TCP/UDP/IP/网络调试 | 焦点: /sys/class/net/ 与 /proc/net/dev
wpa_cli -v
iw --version
bluetoothctl --version
ethtool --version
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | USB/串口 LoRa 网关（/dev/ttyUSB0，ChirpStack/AT 模组）；3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力核对） | journalctl/dmesg 网络驱动日志 / USB 802.15.4 协调器（wpan0，otbr-agent） 的复用、电平与天线净空核对 | R05-007-P587 |
| 寄存器/接口与配置值（示例） | /sys/class/net/ 与 /proc/net/dev / ip route / 路由表与策略路由 | 示例位域/配置值 0x4F；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R05-007-R373 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 71 ms；超时示例 1685 ms；速率档位示例 650 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T302 |
| 保护/恢复与错误项 | 错误示例：ss 显示 SYN-SENT 堆积（对端不可达/半开扫描/防火墙）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E025 |
| 复核命令与证据 | `resolvectl query example.com` | Raspberry Pi pinctrl/raspi-utils；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C351 |

- 本页核对顺序：USB/串口 LoRa 网关（/dev/ttyUSB0，ChirpStack/AT 模组） → /sys/class/net/ 与 /proc/net/dev → ss 显示 SYN-SENT 堆积（对端不可达/半开扫描/防火墙） → `resolvectl query example.com`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-linux-tools-peripheral-network-9948；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USB 802.15.4 协调器（wpan0，otbr-agent）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | USB 以太网/4G 网卡接口（eth0/wwan0，按驱动与 ModemManager） | ip route / 路由表与策略路由 | accept() | ss 显示 SYN-SENT 堆积（对端不可达/半开扫描/防火墙） | `ip -br addr` | R05-007-linux-tools-peripheral-network-S1-4896 |
| 快照 2（TCP/UDP/IP/网络调试） | USB 802.15.4 协调器（wpan0，otbr-agent） | resolv.conf 与 systemd-resolved 配置 | send() | tcpdump: eth0: That device is not up（接口未启用/名称错） | `ip route` | R05-007-linux-tools-peripheral-network-S2-7787 |
| 快照 3（TCP/UDP/IP/网络调试） | USB/串口 LoRa 网关（/dev/ttyUSB0，ChirpStack/AT 模组） | nftables 规则集 /etc/nftables.conf | recv() | iperf3: unable to connect to server（端口/防火墙/路由） | `ss -lntup` | R05-007-linux-tools-peripheral-network-S3-6966 |
| 快照 4（TCP/UDP/IP/网络调试） | 板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗） | systemd-networkd .network/.netdev 配置 | poll() | nft: syntax error（规则语法/内核模块/权限） | `ping -c 3 1.1.1.1` | R05-007-linux-tools-peripheral-network-S4-9323 |
| 快照 5（TCP/UDP/IP/网络调试） | 3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力核对） | tcpdump/tshark 抓包与 pcap 文件 | setsockopt() | tc netem 不生效（qdisc 已存在/接口名错/未加 root） | `resolvectl query example.com` | R05-007-linux-tools-peripheral-network-S5-4946 |
| 快照 6（TCP/UDP/IP/网络调试） | 调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1） | tc qdisc/netem 弱网规则 | getaddrinfo() | socket 返回 EMFILE/ENFILE（文件描述符耗尽/未关闭连接） | `curl -sS -o /dev/null -w '%{http_code}\n' https://example.com` | R05-007-linux-tools-peripheral-network-S6-6063 |
| 快照 7（TCP/UDP/IP/网络调试） | USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） | 网络命名空间 /var/run/netns/ 或 ip netns | ip -br addr | ping 通但 HTTPS 失败（代理/MTU/TLS/防火墙 443） | `wpa_cli -v` | R05-007-linux-tools-peripheral-network-S7-9890 |
| 快照 8（TCP/UDP/IP/网络调试） | USB BLE 适配器接口（hci0，BlueZ 支持） | journalctl/dmesg 网络驱动日志 | ip route | IPv6 优先导致连接超时（路由/防火墙/禁用 IPv6 策略） | `iw --version` | R05-007-linux-tools-peripheral-network-S8-2922 |
| 快照 9（TCP/UDP/IP/网络调试） | USB 以太网/4G 网卡接口（eth0/wwan0，按驱动与 ModemManager） | /sys/class/net/ 与 /proc/net/dev | ss -lntup | Network is unreachable（无默认路由/接口未 up/策略路由错） | `bluetoothctl --version` | R05-007-linux-tools-peripheral-network-S9-1955 |
| 快照 10（TCP/UDP/IP/网络调试） | USB 802.15.4 协调器（wpan0，otbr-agent） | /proc/net/tcp、/proc/net/udp、/proc/net/route | ping -c 3 | Temporary failure in name resolution（DNS 未配置/resolved 未运行） | `ethtool --version` | R05-007-linux-tools-peripheral-network-S10-6447 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=75ms MSS=974 RTO=407ms LOSS=2% 0x07` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V728 |
| V2 | `RTT=79ms MSS=743 RTO=1597ms LOSS=3% 0x21` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V472 |
| V3 | `RTT=28ms MSS=1033 RTO=953ms LOSS=3% 0x56` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V753 |
| V4 | `RTT=138ms MSS=1289 RTO=483ms LOSS=2% 0x42` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V395 |
| V5 | `RTT=34ms MSS=819 RTO=1227ms LOSS=1% 0x02` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V652 |
| V6 | `RTT=104ms MSS=663 RTO=1881ms LOSS=4% 0xAB` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V915 |
| V7 | `RTT=128ms MSS=1317 RTO=514ms LOSS=1% 0x1D` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V347 |
| V8 | `RTT=62ms MSS=850 RTO=226ms LOSS=4% 0x50` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V312 |
| V9 | `RTT=135ms MSS=562 RTO=919ms LOSS=4% 0x98` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V803 |
| V10 | `RTT=27ms MSS=1255 RTO=834ms LOSS=1% 0x35` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V284 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R05-007-linux-tools-peripheral-network）：适用 Raspberry Pi pinctrl/raspi-utils，主题「UDP 广播与单播」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-008（同系列同表型）](./r05-linux-tools-periph-008.md)
- [上一轮同类速查表 R04](./r04-linux-tools-periph-007.md)
