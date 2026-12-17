---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：LwIP TCP 服务器/客户端（Lichee RV Dock / MangoPi MQ-Pro（D1） · R05-011）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：LwIP TCP 服务器/客户端；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/other-sbc"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "other-sbc"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Lichee RV Dock / MangoPi MQ-Pro（D1） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：LwIP TCP 服务器/客户端（Lichee RV Dock / MangoPi MQ-Pro（D1） · R05-011）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-011 ｜ **本页**：R05-011-other-sbc-error-ethernet

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：LwIP TCP 服务器/客户端
- 能力口径：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 以太网/LwIP 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：错误码（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本页编号：R05-011-other-sbc-error-ethernet

## 12 个核心要点

1. **主题定位与适用范围｜LwIP TCP 服务器/客户端**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 Lichee RV Dock / MangoPi MQ-Pro（D1））采用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO，本篇聚焦「LwIP TCP 服务器/客户端」（以太网/LwIP），核验日期 2026-12-16，本篇编号 R05-011-other-sbc-error-ethernet。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 BeagleBone Black SRM 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **以太网/LwIP 实例与能力口径**：） 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性。 本表焦点资源 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） 与 dmesg 网卡/PHY 驱动日志 用于「LwIP TCP 服务器/客户端」的最小测试；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 以太网/LwIP 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本查验）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；量产签核前复核 RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） 与 sudo tcpdump -i eth0 -nn -c 20 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜LwIP TCP 服务器/客户端**：40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO）；3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地）。3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜LwIP TCP 服务器/客户端**：/sys/class/net/eth0/statistics/；dmesg 网卡/PHY 驱动日志；/sys/class/net/eth0。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 BeagleBone Black SRM 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜LwIP TCP 服务器/客户端**：ping -I eth0 -c 3 1.1.1.1；sudo tcpdump -i eth0 -nn -c 20；代表性命令 `ip -br addr`。以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计）、sudo tcpdump -i eth0 -nn -c 20 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-011-other-sbc-error-ethernet 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉查验**：除本域 以太网/LwIP 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：） 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；Thread/Zigbee/802.15.4（Thread）：） 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：） 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：） 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：） 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB 4G/5G 网卡（wwan0/qmi_wwan）；USB 802.15.4 协调器或 LoRa 网关（按需）；板载或 USB Wi-Fi/BT 模组（按具体板卡）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜LwIP TCP 服务器/客户端**：防火墙拦截导致 ping 通但 TCP 不通（nft/iptables 规则）；网口/变压器发热或 PoE 供电不足（按板型 PoE 能力）；ethtool: Link is down（网线未插/变压器/PHY 复位/驱动绑定错）。先保留完整日志/错误码/退出码与时间戳，再对照 /sys/class/net/eth0 的回读值和 `ip link show eth0` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：千兆需 Cat5e+ 与四对线，100M 典型于线序/变压器/对端设置；systemd-networkd 设置放 /etc/systemd/network 且文件名 .network，NetworkManager 与 systemd-networkd 勿并且管理同一接口。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） 与 sudo tcpdump -i eth0 -nn -c 20。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与目标平台的 以太网/LwIP 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-011-other-sbc-error-ethernet；依据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO），并对照 BeagleBone Black SRM 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 防火墙拦截导致 ping 通但 TCP 不通（nft/iptables 规则） | 配置/引脚复用不匹配（LwIP TCP 服务器/客户端） | 查 /sys/class/net/eth0/statistics/ 与日志；`ip -br addr` | 先查接线与电平；40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） |
| 网口/变压器发热或 PoE 供电不足（按板型 PoE 能力） | 供电/电平/天线/去耦问题（LwIP TCP 服务器/客户端） | 查 dmesg 网卡/PHY 驱动日志 与日志；`ip link show eth0` | 回读状态寄存器/日志；3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） |
| ethtool: Link is down（网线未插/变压器/PHY 复位/驱动绑定错） | 时钟/波特率/定时误差（LwIP TCP 服务器/客户端） | 查 /sys/class/net/eth0 与日志；`ethtool eth0` | 重算时钟与超时；调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） |
| RTNETLINK answers: Network is unreachable（无路由/默认网关未设） | 标志未清/缓冲溢出/重试超时（LwIP TCP 服务器/客户端） | 查 /sys/class/net/eth0/carrier 与日志；`ethtool -S eth0` | 清标志后重测；USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） |
| ethtool 显示 Speed 100Mb/s 而非 1Gb/s（网线/对端/变压器/协商） | 证书/认证/路由/协议版本问题（LwIP TCP 服务器/客户端） | 查 /sys/class/net/eth0/speed 与日志；`ip route` | 对照勘误与手册；BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） |

## 命令 / 代码片段

```bash
# R05-011 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · 以太网/LwIP | 核验日期 2026-12-16
# 适用: Lichee RV Dock / MangoPi MQ-Pro（D1） | SDK/OS: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
# 主题: LwIP TCP 服务器/客户端 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ip link show eth0
ethtool eth0
xfel version
ethtool -S eth0
ip route
ping -c 3 1.1.1.1
sudo tcpdump -i eth0 -nn -c 20
echo 'verify R05-011 ethernet other-sbc done'
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「LwIP TCP 服务器/客户端」，先在实板或仿真中测试 RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计），再对照 sudo tcpdump -i eth0 -nn -c 20 与下方表格完成无线/网络链路复核。 迁移到同系列相邻型号或其他平台前，先复核 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-011-other-sbc-error-ethernet）。

## 易错点与边界条件

- 防火墙拦截导致 ping 通但 TCP 不通（nft/iptables 规则）（本表 R05-011-other-sbc-error-ethernet 观察项）。
- 网口/变压器发热或 PoE 供电不足（按板型 PoE 能力）（本表 R05-011-other-sbc-error-ethernet 观察项）。
- ethtool: Link is down（网线未插/变压器/PHY 复位/驱动绑定错）（本篇 R05-011-other-sbc-error-ethernet 观察项）。
- 电气与射频边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「LwIP TCP 服务器/客户端」结果，超出本表手册范围的操作不得作为量产根据。（本表 R05-011-other-sbc-error-ethernet）
- 版本边界：R05-011-other-sbc-error-ethernet 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-011-other-sbc-error-ethernet 迁移前先核对「LwIP TCP 服务器/客户端」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） 与 sudo tcpdump -i eth0 -nn -c 20），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-011）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「LwIP TCP 服务器/客户端」在 RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） 上搭建最小复验，记录 `sudo systemctl status systemd-networkd --no-pager` 的输出，并复核 `/etc/NetworkManager/system-connections/` 的读回值。
- 任务 B：以 sudo tcpdump -i eth0 -nn -c 20 作交叉核对，对照 `ethtool -S eth0 统计寄存器` 与 `BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）` 核对电平、天线/射频与协议状态标志，记录 R05-011 实测数据与日志。
- 任务 C：构造「dmesg 报 PHY 初始化失败或 MDIO 超时」边界场景，按本篇定位步骤排查并用 `xfel version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：以太网/LwIP（交叉八类）｜R05-011｜本篇 R05-011-other-sbc-error-ethernet｜核验人/日期：______。

```bash
# R05-011 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: LwIP TCP 服务器/客户端 | 域: 以太网/LwIP | 焦点: RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计）
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
ip -br addr
echo 'verify R05-011 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）；BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | /sys/class/net/eth0/statistics/ / 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） 的复用、电平与天线净空核对 | R05-011-P465 |
| 寄存器/接口与配置值（示例） | dmesg 网卡/PHY 驱动日志 / /sys/class/net/eth0/carrier | 示例位域/配置值 0x27；按 BeagleBone Black SRM 读回 | R05-011-R812 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 44 ms；超时示例 1406 ms；速率档位示例 850 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-011-T257 |
| 保护/恢复与错误项 | 错误示例：DHCP 超时未获地址（无 DHCP 服务/网桥/接口未 up）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-011-E586 |
| 复核命令与证据 | `xfel version` | Lichee RV Dock / MangoPi MQ-Pro（D1）；保留日志/抓包/波形/寄存器读回与版本 | R05-011-C333 |

- 本页核对顺序：USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） → dmesg 网卡/PHY 驱动日志 → DHCP 超时未获地址（无 DHCP 服务/网桥/接口未 up） → `xfel version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-011-other-sbc-error-ethernet-7236；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | /sys/class/net/eth0/carrier | ethtool eth0 | RX/TX 丢包增加（电缆质量/地回流/电源噪声） | `iperf3 -c 192.168.1.10 -t 5` | R05-011-other-sbc-error-ethernet-S1-9014 |
| 快照 2（以太网/LwIP） | BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | /sys/class/net/eth0/speed | ethtool -s eth0 speed 1000 duplex full autoneg on | MAC 地址冲突或随机化导致 DHCP 异常（NetworkManager 配置） | `nmcli device status` | R05-011-other-sbc-error-ethernet-S2-8211 |
| 快照 3（以太网/LwIP） | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | /sys/class/net/eth0/duplex | nmcli connection up eth0 | systemd-networkd: Could not bring up interface（配置文件名/权限/匹配错） | `sudo systemctl status systemd-networkd --no-pager` | R05-011-other-sbc-error-ethernet-S3-4401 |
| 快照 4（以太网/LwIP） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | /etc/systemd/network/*.network | systemctl restart systemd-networkd | 防火墙拦截导致 ping 通但 TCP 不通（nft/iptables 规则） | `dmesg / grep -i sunxi / tail -5` | R05-011-other-sbc-error-ethernet-S4-0086 |
| 快照 5（以太网/LwIP） | Jetson 12-pin/按键排针（按模组载板） | /etc/NetworkManager/system-connections/ | udhcpc -i eth0 / dhclient eth0 | 网口/变压器发热或 PoE 供电不足（按板型 PoE 能力） | `xfel version` | R05-011-other-sbc-error-ethernet-S5-2284 |
| 快照 6（以太网/LwIP） | Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） | ethtool -S eth0 统计寄存器 | ping -I eth0 -c 3 1.1.1.1 | ethtool: Link is down（网线未插/变压器/PHY 复位/驱动绑定错） | `gpiodetect` | R05-011-other-sbc-error-ethernet-S6-3289 |
| 快照 7（以太网/LwIP） | NanoPi 40-pin/24-pin 排针（按板型） | /proc/net/dev | sudo tcpdump -i eth0 -nn -c 20 | RTNETLINK answers: Network is unreachable（无路由/默认网关未设） | `gpioinfo` | R05-011-other-sbc-error-ethernet-S7-4259 |
| 快照 8（以太网/LwIP） | 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | /sys/class/net/eth0/statistics/ | ip link set eth0 up | ethtool 显示 Speed 100Mb/s 而非 1Gb/s（网线/对端/变压器/协商） | `gpioget -c gpiochip0 17` | R05-011-other-sbc-error-ethernet-S8-4300 |
| 快照 9（以太网/LwIP） | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | dmesg 网卡/PHY 驱动日志 | ip addr add 192.168.1.20/24 dev eth0 | DHCP 超时未获地址（无 DHCP 服务/网桥/接口未 up） | `gpioset -c gpiochip0 17=1` | R05-011-other-sbc-error-ethernet-S9-0835 |
| 快照 10（以太网/LwIP） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | /sys/class/net/eth0 | ip route add default via 192.168.1.1 | dmesg 报 PHY 初始化失败或 MDIO 超时 | `ip -br addr` | R05-011-other-sbc-error-ethernet-S10-2052 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:99:99 IP=192.168.10.23 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V461 |
| V2 | `MAC=02:00:00:00:B9:8F IP=192.168.10.118 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V131 |
| V3 | `MAC=02:00:00:00:D9:DE IP=192.168.10.65 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V821 |
| V4 | `MAC=02:00:00:00:CE:04 IP=192.168.10.176 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V787 |
| V5 | `MAC=02:00:00:00:BC:B2 IP=192.168.10.117 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V472 |
| V6 | `MAC=02:00:00:00:37:76 IP=192.168.10.201 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V499 |
| V7 | `MAC=02:00:00:00:E7:90 IP=192.168.10.112 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V336 |
| V8 | `MAC=02:00:00:00:19:BB IP=192.168.10.54 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V818 |
| V9 | `MAC=02:00:00:00:0F:47 IP=192.168.10.45 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V174 |
| V10 | `MAC=02:00:00:00:42:4E IP=192.168.10.22 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V453 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R05-011-other-sbc-error-ethernet）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「LwIP TCP 服务器/客户端」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-012（同系列同表型）](./r05-other-sbc-error-012.md)
- [上一轮同类速查表 R04](./r04-other-sbc-error-011.md)
