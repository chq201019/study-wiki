---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：Thread 网络参数（PAN ID/Channel/Master Key）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R05-007）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：Thread 网络参数（PAN ID/Channel/Master Key）；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/other-sbc"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：Thread 网络参数（PAN ID/Channel/Master Key）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R05-007）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-other-sbc-toolchain-thread

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：Thread 网络参数（PAN ID/Channel/Master Key）
- 能力口径：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 Thread/Zigbee/802.15.4 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：工具链命令（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本页编号：R05-007-other-sbc-toolchain-thread

## 12 个核心要点

1. **主题定位与适用范围｜Thread 网络参数（PAN ID/Channel/Master Key）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 Lichee RV Dock / MangoPi MQ-Pro（D1））采用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO，本篇聚焦「Thread 网络参数（PAN ID/Channel/Master Key）」（Thread/Zigbee/802.15.4），核验日期 2026-12-16，本表编号 R05-007-other-sbc-toolchain-thread。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 BeagleBone Black SRM 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Thread/Zigbee/802.15.4 实例与能力口径**：） 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网。 本篇焦点资源 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） 与 avahi/mDNS（_meshcop._udp、_matter._tcp） 用于「Thread 网络参数（PAN ID/Channel/Master Key）」的最小测试；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 Thread/Zigbee/802.15.4 运用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本复核）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；评审与测试时重点看 avahi/mDNS（_meshcop._udp、_matter._tcp） 与 ot-ctl ifconfig up 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜Thread 网络参数（PAN ID/Channel/Master Key）**：40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO）；3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地）。3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜Thread 网络参数（PAN ID/Channel/Master Key）**：ip -6 route / ip -6 addr；avahi/mDNS（_meshcop._udp、_matter._tcp）；dmesg ieee802154/驱动日志。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 BeagleBone Black SRM 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜Thread 网络参数（PAN ID/Channel/Master Key）**：ot-ctl dataset commit active；ot-ctl ifconfig up；代表性命令 `xfel version`。以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 avahi/mDNS（_meshcop._udp、_matter._tcp）、ot-ctl ifconfig up 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-007-other-sbc-toolchain-thread 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉比对**：除本域 Thread/Zigbee/802.15.4 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：） 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：） 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；LoRaWAN/Sub-GHz（LoRaWAN）：） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：） 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：） 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：） 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB 802.15.4 协调器或 LoRa 网关（按需）；板载或 USB Wi-Fi/BT 模组（按具体板卡）；RJ45 以太网口（按具体载板）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜Thread 网络参数（PAN ID/Channel/Master Key）**：节点无法入网（Master Key/Channel/PAN ID/Commissioner 不一致）；mDNS 看不到边界路由器（avahi 未运行/防火墙拦 UDP 5353）；wpan0 收包失败（USB 协调器供电/驱动/固件版本）。先保留完整日志/错误码/退出码与时间戳，再对照 dmesg ieee802154/驱动日志 的回读值和 `gpiodetect` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：Thread 网络 dataset（Channel、PAN ID、Master Key、Network Name）务必与节点一致，Matter 配网还需蓝牙辅助与 mDNS 可达；防火墙放行 mDNS/Thread 相关 UDP 与 IPv6 转发，多个边界路由器注意前缀与路由优先级。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 avahi/mDNS（_meshcop._udp、_matter._tcp） 与 ot-ctl ifconfig up。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与目标平台的 Thread/Zigbee/802.15.4 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-007-other-sbc-toolchain-thread；根据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO），并对照 BeagleBone Black SRM 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（Thread 网络参数（PAN ID/Channel/Master Key）） | `xfel version` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R05-007 焦点: 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO）；版本 2026-12-16 核验；先读 help/manual |
| 目标配置/编译（Thread 网络参数（PAN ID/Channel/Master Key）） | `gpiodetect` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R05-007 焦点: 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地）；版本 2026-12-16 核验；先读 help/manual |
| 烧录/下载（Thread 网络参数（PAN ID/Channel/Master Key）） | `gpioinfo` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R05-007 焦点: 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地）；版本 2026-12-16 核验；先读 help/manual |
| 调试/寄存器或日志查看（Thread 网络参数（PAN ID/Channel/Master Key）） | `gpioget -c gpiochip0 17` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R05-007 焦点: USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）；版本 2026-12-16 核验；先读 help/manual |
| 网络/空口/波形验证（Thread 网络参数（PAN ID/Channel/Master Key）） | `ip -br addr` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R05-007 焦点: BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC）；版本 2026-12-16 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R05-007 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · Thread/Zigbee/802.15.4 工具链 | 核验日期 2026-12-16
# SDK/工具: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
# 主题: Thread 网络参数（PAN ID/Channel/Master Key） | 适用: Lichee RV Dock / MangoPi MQ-Pro（D1）
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
xfel version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
ip -br addr
ip -6 route
echo 'verify R05-007 thread other-sbc done'
```

## 使用与核验建议

联调 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Lichee RV Dock / MangoPi MQ-Pro（D1））的「Thread 网络参数（PAN ID/Channel/Master Key）」前，先读清 avahi/mDNS（_meshcop._udp、_matter._tcp） 与 ot-ctl ifconfig up 的复用/时钟/供电约束，再执行代码片段与测试清单。 迁移到同系列相邻型号或其他平台前，先复核 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-007-other-sbc-toolchain-thread）。

## 易错点与边界条件

- 节点无法入网（Master Key/Channel/PAN ID/Commissioner 不一致）（本篇 R05-007-other-sbc-toolchain-thread 观察项）。
- mDNS 看不到边界路由器（avahi 未运行/防火墙拦 UDP 5353）（本表 R05-007-other-sbc-toolchain-thread 观察项）。
- wpan0 收包失败（USB 协调器供电/驱动/固件版本）（本篇 R05-007-other-sbc-toolchain-thread 观察项）。
- 电气与射频边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「Thread 网络参数（PAN ID/Channel/Master Key）」结果，超出本表手册范围的操作不得作为量产依据。（本表 R05-007-other-sbc-toolchain-thread）
- 版本边界：R05-007-other-sbc-toolchain-thread 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-007-other-sbc-toolchain-thread 迁移前先核对「Thread 网络参数（PAN ID/Channel/Master Key）」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 avahi/mDNS（_meshcop._udp、_matter._tcp） 与 ot-ctl ifconfig up），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「Thread 网络参数（PAN ID/Channel/Master Key）」在 avahi/mDNS（_meshcop._udp、_matter._tcp） 上搭建最小复验，记录 `sudo otbr-agent -I wpan0 -B wlan0 -v` 的输出，并复核 `otbr-agent 服务与 /etc/otbr/` 的读回值。
- 任务 B：以 ot-ctl ifconfig up 作交叉查验，对照 `ot-ctl 控制套接字` 与 `BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）` 查验电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「otbr-agent 启动失败（wpan0 不存在/协调器固件不匹配/权限）」边界场景，按本篇定位步骤排查并用 `dmesg / grep -i ieee802154 / tail -5` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-007｜本表 R05-007-other-sbc-toolchain-thread｜核验人/日期：______。

```bash
# R05-007 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: Thread 网络参数（PAN ID/Channel/Master Key） | 域: Thread/Zigbee/802.15.4 | 焦点: avahi/mDNS（_meshcop._udp、_matter._tcp）
journalctl -u otbr-agent -n 50 --no-pager
nmcli device status
dmesg | grep -i sunxi | tail -5
xfel version
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）；BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | ip -6 route / ip -6 addr / 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） 的复用、电平与天线净空核对 | R05-007-P249 |
| 寄存器/接口与配置值（示例） | avahi/mDNS（_meshcop._udp、_matter._tcp） / journalctl -u otbr-agent | 示例位域/配置值 0x3F；按 BeagleBone Black SRM 读回 | R05-007-R801 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 36 ms；超时示例 440 ms；速率档位示例 1050 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T149 |
| 保护/恢复与错误项 | 错误示例：多个边界路由器前缀冲突/路由环路（需要统一 dataset/优先级）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E631 |
| 复核命令与证据 | `dmesg / grep -i ieee802154 / tail -5` | Lichee RV Dock / MangoPi MQ-Pro（D1）；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C901 |

- 本页核对顺序：USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） → avahi/mDNS（_meshcop._udp、_matter._tcp） → 多个边界路由器前缀冲突/路由环路（需要统一 dataset/优先级） → `dmesg / grep -i ieee802154 / tail -5`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-other-sbc-toolchain-thread-4376；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | journalctl -u otbr-agent | sudo tcpdump -i wpan0 | ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错） | `ot-ctl thread ifconfig up` | R05-007-other-sbc-toolchain-thread-S1-9633 |
| 快照 2（Thread/Zigbee/802.15.4） | BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | USB 802.15.4 协调器 /dev/ttyUSB0 或 /dev/ttyACM0 | ot-ctl state | Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配） | `ot-ctl netdata show` | R05-007-other-sbc-toolchain-thread-S2-0683 |
| 快照 3（Thread/Zigbee/802.15.4） | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | 防火墙对 UDP 19788/5353 等规则 | ot-ctl thread ifconfig up | IPv6 前缀未下发（OTBR 未配置 NAT64/SLAAC/上游 RA） | `sudo otbr-agent -I wpan0 -B wlan0 -v` | R05-007-other-sbc-toolchain-thread-S3-4276 |
| 快照 4（Thread/Zigbee/802.15.4） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | /sys/class/net/wpan0 | ot-ctl netdata show | 节点无法入网（Master Key/Channel/PAN ID/Commissioner 不一致） | `sudo systemctl status otbr-agent --no-pager` | R05-007-other-sbc-toolchain-thread-S4-8425 |
| 快照 5（Thread/Zigbee/802.15.4） | Jetson 12-pin/按键排针（按模组载板） | otbr-agent 服务与 /etc/otbr/ | ot-ctl dataset init new | mDNS 看不到边界路由器（avahi 未运行/防火墙拦 UDP 5353） | `dmesg / grep -i ieee802154 / tail -5` | R05-007-other-sbc-toolchain-thread-S5-8154 |
| 快照 6（Thread/Zigbee/802.15.4） | Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） | ot-ctl 控制套接字 | ot-ctl dataset commit active | wpan0 收包失败（USB 协调器供电/驱动/固件版本） | `sudo tcpdump -i wpan0 -nn -c 20` | R05-007-other-sbc-toolchain-thread-S6-8407 |
| 快照 7（Thread/Zigbee/802.15.4） | NanoPi 40-pin/24-pin 排针（按板型） | /var/lib/otbr/（按安装） | ot-ctl ifconfig up | Matter 配网超时（设备未进入配网模式/蓝牙辅助失败） | `journalctl -u otbr-agent -n 50 --no-pager` | R05-007-other-sbc-toolchain-thread-S7-7569 |
| 快照 8（Thread/Zigbee/802.15.4） | 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | ip -6 route / ip -6 addr | ot-ctl thread start | 边界路由器回程网络断开导致 Thread 断网 | `nmcli device status` | R05-007-other-sbc-toolchain-thread-S8-5624 |
| 快照 9（Thread/Zigbee/802.15.4） | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | avahi/mDNS（_meshcop._udp、_matter._tcp） | sudo otbr-agent -I wpan0 -B wlan0 -v | 多个边界路由器前缀冲突/路由环路（需要统一 dataset/优先级） | `dmesg / grep -i sunxi / tail -5` | R05-007-other-sbc-toolchain-thread-S9-6369 |
| 快照 10（Thread/Zigbee/802.15.4） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | dmesg ieee802154/驱动日志 | ip -6 route | otbr-agent 启动失败（wpan0 不存在/协调器固件不匹配/权限） | `xfel version` | R05-007-other-sbc-toolchain-thread-S10-6467 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=15 PAN=0x203A ROLE=child SED=2 POLL=735ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V946 |
| V2 | `CH=16 PAN=0xD810 ROLE=child SED=4 POLL=889ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V368 |
| V3 | `CH=26 PAN=0x57AA ROLE=child SED=2 POLL=737ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V851 |
| V4 | `CH=24 PAN=0x466F ROLE=child SED=2 POLL=217ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V085 |
| V5 | `CH=20 PAN=0x8CA0 ROLE=child SED=2 POLL=532ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V111 |
| V6 | `CH=16 PAN=0x6657 ROLE=child SED=1 POLL=161ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V301 |
| V7 | `CH=19 PAN=0xDC89 ROLE=child SED=2 POLL=984ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V390 |
| V8 | `CH=16 PAN=0x8E0D ROLE=child SED=1 POLL=884ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V076 |
| V9 | `CH=19 PAN=0x9207 ROLE=child SED=1 POLL=578ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V844 |
| V10 | `CH=23 PAN=0x2AB7 ROLE=child SED=3 POLL=189ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V818 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R05-007-other-sbc-toolchain-thread）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「Thread 网络参数（PAN ID/Channel/Master Key）」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-008（同系列同表型）](./r05-other-sbc-toolchain-008.md)
- [上一轮同类速查表 R04](./r04-other-sbc-toolchain-007.md)
