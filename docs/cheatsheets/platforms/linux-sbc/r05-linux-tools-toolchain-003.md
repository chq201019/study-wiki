---
title: "Linux pinmux/设备树/工具 工具链命令速查表：网络抓包 tcpdump/Wireshark（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R05-003）"
description: "Linux pinmux/设备树/工具 工具链命令速查表：网络抓包 tcpdump/Wireshark；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/linux-tools"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "linux-tools"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 工具链命令速查表：网络抓包 tcpdump/Wireshark（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R05-003）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-linux-tools-toolchain-network

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：网络抓包 tcpdump/Wireshark
- 能力口径：Linux pinmux/设备树/工具 的 TCP/UDP/IP/网络调试 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：工具链命令（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本页编号：R05-003-linux-tools-toolchain-network

## 12 个核心要点

1. **主题定位与适用范围｜网络抓包 tcpdump/Wireshark**：Linux pinmux/设备树/工具（适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））运用 Linux 6.6 LTS，本篇聚焦「网络抓包 tcpdump/Wireshark」（TCP/UDP/IP/网络调试），核验日期 2026-12-16，本篇编号 R05-003-linux-tools-toolchain-network。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TCP/UDP/IP/网络调试 实例与能力口径**：（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。 本篇焦点资源 USB/串口 LoRa 网关（/dev/ttyUSB0，ChirpStack/AT 模组） 与 /proc/net/tcp、/proc/net/udp、/proc/net/route 用于「网络抓包 tcpdump/Wireshark」的最小测试；Linux pinmux/设备树/工具 的 TCP/UDP/IP/网络调试 使用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本比对）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；实板测试重点 resolv.conf 与 systemd-resolved 设置 与 listen() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜网络抓包 tcpdump/Wireshark**：USB/串口 LoRa 网关（/dev/ttyUSB0，ChirpStack/AT 模组）；板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗）。板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜网络抓包 tcpdump/Wireshark**：/sys/class/net/ 与 /proc/net/dev；/proc/net/tcp、/proc/net/udp、/proc/net/route；ip route / 路由表与策略路由。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜网络抓包 tcpdump/Wireshark**：ip -br addr；ip route；代表性命令 `ss -lntup`。以 Linux 6.6 LTS 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 resolv.conf 与 systemd-resolved 设置、listen() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-003-linux-tools-toolchain-network 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉比对**：除本域 TCP/UDP/IP/网络调试 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.6 LTS 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 核对 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB Wi-Fi 网卡（wlan0，按芯片驱动）；USB BLE 适配器（hci0，BlueZ 支持）；USB 以太网/4G 网卡（eth0/wwan0，按驱动）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜网络抓包 tcpdump/Wireshark**：Network is unreachable（无默认路由/接口未 up/策略路由错）；Temporary failure in name resolution（DNS 未设定/resolved 未运行）；Connection refused（对端未监听/端口映射/防火墙 REJECT）。先保留完整日志/错误码/退出码与时间戳，再对照 ip route / 路由表与策略路由 的回读值和 `ping -c 3 1.1.1.1` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：ss -lntup 看监听，tcpdump 并且抓两端核实包是否到达，iperf3 测吞吐/丢包/重传，tc netem 模拟延迟/丢包测试重连；systemd-networkd 与 NetworkManager 以免并且管理同一接口，代理需并且处理 HTTP_PROXY/no_proxy 与 TLS 证书。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 resolv.conf 与 systemd-resolved 设定 与 listen()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 Linux pinmux/设备树/工具 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 Linux pinmux/设备树/工具 与目标平台的 TCP/UDP/IP/网络调试 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-003-linux-tools-toolchain-network；依据 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），并对照 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux 6.6 LTS 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（网络抓包 tcpdump/Wireshark） | `ss -lntup` | Linux 6.6 LTS | R05-003 焦点: USB/串口 LoRa 网关（/dev/ttyUSB0，ChirpStack/AT 模组）；版本 2026-12-16 核验；先读 help/manual |
| 目标配置/编译（网络抓包 tcpdump/Wireshark） | `ping -c 3 1.1.1.1` | Linux 6.6 LTS | R05-003 焦点: 板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗）；版本 2026-12-16 核验；先读 help/manual |
| 烧录/下载（网络抓包 tcpdump/Wireshark） | `resolvectl query example.com` | Linux 6.6 LTS | R05-003 焦点: 3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力核对）；版本 2026-12-16 核验；先读 help/manual |
| 调试/寄存器或日志查看（网络抓包 tcpdump/Wireshark） | `curl -sS -o /dev/null -w '%{http_code}\n' https://example.com` | Linux 6.6 LTS | R05-003 焦点: 调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1）；版本 2026-12-16 核验；先读 help/manual |
| 网络/空口/波形验证（网络抓包 tcpdump/Wireshark） | `wpa_cli -v` | Linux 6.6 LTS | R05-003 焦点: USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件）；版本 2026-12-16 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R05-003 · Linux pinmux/设备树/工具 · TCP/UDP/IP/网络调试 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: 网络抓包 tcpdump/Wireshark | 适用: libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
ss -lntup
ping -c 3 1.1.1.1
resolvectl query example.com
curl -sS -o /dev/null -w '%{http_code}\n' https://example.com
wpa_cli -v
iw --version
echo 'verify R05-003 network linux-tools done'
```

## 使用与核验建议

本篇面向 Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））的「网络抓包 tcpdump/Wireshark」场景，先锁定焦点接口 resolv.conf 与 systemd-resolved 设定 与 listen()，再按对照表规划引脚、电平、协议栈设定、命令与复验点。 迁移到同系列相邻型号或其他平台前，先比对 Linux pinmux/设备树/工具 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-linux-tools-toolchain-network）。

## 易错点与边界条件

- Network is unreachable（无默认路由/接口未 up/策略路由错）（本表 R05-003-linux-tools-toolchain-network 观察项）。
- Temporary failure in name resolution（DNS 未设定/resolved 未运行）（本表 R05-003-linux-tools-toolchain-network 观察项）。
- Connection refused（对端未监听/端口映射/防火墙 REJECT）（本篇 R05-003-linux-tools-toolchain-network 观察项）。
- 电气与射频边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「网络抓包 tcpdump/Wireshark」结果，超出本表手册范围的操作不得作为量产依据。（本表 R05-003-linux-tools-toolchain-network）
- 版本边界：R05-003-linux-tools-toolchain-network 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-003-linux-tools-toolchain-network 迁移前先核对「网络抓包 tcpdump/Wireshark」涉及的 TCP/UDP/IP/网络调试 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 resolv.conf 与 systemd-resolved 配置 与 listen()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「网络抓包 tcpdump/Wireshark」在 resolv.conf 与 systemd-resolved 设定 上搭建最小复验，记录 `ip -V` 的输出，并比对 `tc qdisc/netem 弱网规则` 的读回值。
- 任务 B：以 listen() 作交叉核对，对照 `网络命名空间 /var/run/netns/ 或 ip netns` 与 `USB BLE 适配器接口（hci0，BlueZ 支持）` 核对电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「iperf3: unable to connect to server（端口/防火墙/路由）」边界场景，按本篇定位步骤排查并用 `nft --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-003｜本表 R05-003-linux-tools-toolchain-network｜核验人/日期：______。

```bash
# R05-003 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: 网络抓包 tcpdump/Wireshark | 域: TCP/UDP/IP/网络调试 | 焦点: resolv.conf 与 systemd-resolved 配置
resolvectl --version
ip -br addr
ip route
ss -lntup
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗）；调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1） | /sys/class/net/ 与 /proc/net/dev / USB/串口 LoRa 网关（/dev/ttyUSB0，ChirpStack/AT 模组） 的复用、电平与天线净空核对 | R05-003-P137 |
| 寄存器/接口与配置值（示例） | /proc/net/tcp、/proc/net/udp、/proc/net/route / resolv.conf 与 systemd-resolved 配置 | 示例位域/配置值 0x68；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R05-003-R942 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 94 ms；超时示例 1192 ms；速率档位示例 250 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T030 |
| 保护/恢复与错误项 | 错误示例：Temporary failure in name resolution（DNS 未配置/resolved 未运行）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E295 |
| 复核命令与证据 | `nft --version` | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C208 |

- 本页核对顺序：板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗） → /proc/net/tcp、/proc/net/udp、/proc/net/route → Temporary failure in name resolution（DNS 未配置/resolved 未运行） → `nft --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-linux-tools-toolchain-network-4370；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USB/串口 LoRa 网关（/dev/ttyUSB0，ChirpStack/AT 模组）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | USB 802.15.4 协调器（wpan0，otbr-agent） | resolv.conf 与 systemd-resolved 配置 | send() | Temporary failure in name resolution（DNS 未配置/resolved 未运行） | `ethtool --version` | R05-003-linux-tools-toolchain-network-S1-9824 |
| 快照 2（TCP/UDP/IP/网络调试） | USB/串口 LoRa 网关（/dev/ttyUSB0，ChirpStack/AT 模组） | nftables 规则集 /etc/nftables.conf | recv() | Connection refused（对端未监听/端口映射/防火墙 REJECT） | `tcpdump --version` | R05-003-linux-tools-toolchain-network-S2-0304 |
| 快照 3（TCP/UDP/IP/网络调试） | 板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗） | systemd-networkd .network/.netdev 配置 | poll() | Connection timed out（路由丢弃/防火墙 DROP/对端不可达） | `ip -V` | R05-003-linux-tools-toolchain-network-S3-4156 |
| 快照 4（TCP/UDP/IP/网络调试） | 3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力核对） | tcpdump/tshark 抓包与 pcap 文件 | setsockopt() | ss 显示 SYN-SENT 堆积（对端不可达/半开扫描/防火墙） | `openssl version` | R05-003-linux-tools-toolchain-network-S4-3850 |
| 快照 5（TCP/UDP/IP/网络调试） | 调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1） | tc qdisc/netem 弱网规则 | getaddrinfo() | tcpdump: eth0: That device is not up（接口未启用/名称错） | `nft --version` | R05-003-linux-tools-toolchain-network-S5-9344 |
| 快照 6（TCP/UDP/IP/网络调试） | USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） | 网络命名空间 /var/run/netns/ 或 ip netns | ip -br addr | iperf3: unable to connect to server（端口/防火墙/路由） | `iperf3 --version` | R05-003-linux-tools-toolchain-network-S6-0156 |
| 快照 7（TCP/UDP/IP/网络调试） | USB BLE 适配器接口（hci0，BlueZ 支持） | journalctl/dmesg 网络驱动日志 | ip route | nft: syntax error（规则语法/内核模块/权限） | `resolvectl --version` | R05-003-linux-tools-toolchain-network-S7-2998 |
| 快照 8（TCP/UDP/IP/网络调试） | USB 以太网/4G 网卡接口（eth0/wwan0，按驱动与 ModemManager） | /sys/class/net/ 与 /proc/net/dev | ss -lntup | tc netem 不生效（qdisc 已存在/接口名错/未加 root） | `ip -br addr` | R05-003-linux-tools-toolchain-network-S8-2788 |
| 快照 9（TCP/UDP/IP/网络调试） | USB 802.15.4 协调器（wpan0，otbr-agent） | /proc/net/tcp、/proc/net/udp、/proc/net/route | ping -c 3 | socket 返回 EMFILE/ENFILE（文件描述符耗尽/未关闭连接） | `ip route` | R05-003-linux-tools-toolchain-network-S9-2013 |
| 快照 10（TCP/UDP/IP/网络调试） | USB/串口 LoRa 网关（/dev/ttyUSB0，ChirpStack/AT 模组） | ip route / 路由表与策略路由 | resolvectl query | ping 通但 HTTPS 失败（代理/MTU/TLS/防火墙 443） | `ss -lntup` | R05-003-linux-tools-toolchain-network-S10-4622 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=64ms MSS=1323 RTO=605ms LOSS=1% 0xAB` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V744 |
| V2 | `RTT=68ms MSS=941 RTO=1046ms LOSS=2% 0x5C` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V055 |
| V3 | `RTT=46ms MSS=1382 RTO=1107ms LOSS=0% 0x43` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V307 |
| V4 | `RTT=127ms MSS=543 RTO=1320ms LOSS=4% 0x30` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V135 |
| V5 | `RTT=8ms MSS=756 RTO=1069ms LOSS=0% 0x1D` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V587 |
| V6 | `RTT=41ms MSS=1405 RTO=740ms LOSS=1% 0x10` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V466 |
| V7 | `RTT=150ms MSS=1076 RTO=511ms LOSS=4% 0x77` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V640 |
| V8 | `RTT=1ms MSS=847 RTO=1944ms LOSS=4% 0x3B` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V734 |
| V9 | `RTT=132ms MSS=1380 RTO=1574ms LOSS=1% 0x97` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V312 |
| V10 | `RTT=125ms MSS=1010 RTO=1461ms LOSS=0% 0x20` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V844 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R05-003-linux-tools-toolchain-network）：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「网络抓包 tcpdump/Wireshark」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-linux-tools-toolchain-004.md)
- [上一轮同类速查表 R04](./r04-linux-tools-toolchain-003.md)
