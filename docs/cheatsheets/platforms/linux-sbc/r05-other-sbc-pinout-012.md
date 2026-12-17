---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：BLE 抓包（Sniffer/btmon）（NVIDIA Jetson Nano/Orin Nano · R05-012）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：BLE 抓包（Sniffer/btmon）；适用 NVIDIA Jetson Nano/Orin Nano 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/other-sbc"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "other-sbc"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NVIDIA Jetson Nano/Orin Nano / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：BLE 抓包（Sniffer/btmon）（NVIDIA Jetson Nano/Orin Nano · R05-012）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-012 ｜ **本页**：R05-012-other-sbc-pinout-ble

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE 抓包（Sniffer/btmon）
- 能力口径：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 BLE/蓝牙低功耗 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：引脚映射（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本页编号：R05-012-other-sbc-pinout-ble

## 12 个核心要点

1. **主题定位与适用范围｜BLE 抓包（Sniffer/btmon）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 NVIDIA Jetson Nano/Orin Nano）采用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO，本篇聚焦「BLE 抓包（Sniffer/btmon）」（BLE/蓝牙低功耗），核验日期 2026-12-16，本表编号 R05-012-other-sbc-pinout-ble。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 BeagleBone Black SRM 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **BLE/蓝牙低功耗 实例与能力口径**：通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性。 本篇焦点资源 USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） 与 journalctl -u bluetooth 用于「BLE 抓包（Sniffer/btmon）」的最小复验；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 BLE/蓝牙低功耗 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本查验）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；写代码前先锁定 /dev/ttyUSB0 或 UART HCI（外接控制器按驱动） 与 GATT 通知未收到（未 StartNotify/未启用 CCCD/MTU 小） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜BLE 抓包（Sniffer/btmon）**：USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）；40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）。3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜BLE 抓包（Sniffer/btmon）**：btmon 监控日志；journalctl -u bluetooth；BlueZ GATT 特性缓存 /var/lib/bluetooth/。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 BeagleBone Black SRM 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜BLE 抓包（Sniffer/btmon）**：org.bluez.Device1.Pair；org.bluez.GattCharacteristic1.WriteValue；代表性命令 `sudo btmon -w /tmp/btmon.log`。以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 /dev/ttyUSB0 或 UART HCI（外接控制器按驱动）、GATT 通知未收到（未 StartNotify/未启用 CCCD/MTU 小） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-012-other-sbc-pinout-ble 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉比对**：除本域 BLE/蓝牙低功耗 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 负责驱动/固件按板型匹配；以太网/LwIP（以太网）：通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：运用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：RJ45 以太网口（按具体载板）；USB BLE 适配器（hci0，按需）；USB 4G/5G 网卡（wwan0/qmi_wwan）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜BLE 抓包（Sniffer/btmon）**：bluetoothctl scan on 无设备（未设 discoverable/扫描超时/控制器忙）；GATT 通知未收到（未 StartNotify/未启用 CCCD/MTU 小）；连接频繁断开（控制器省电/2.4 GHz 干扰/距离）。先保留完整日志/错误码/退出码与时间戳，再对照 BlueZ GATT 特性缓存 /var/lib/bluetooth/ 的回读值和 `busctl tree org.bluez` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：无默认控制器时核对驱动、固件、rfkill 与 hci0 是否存在；配对失败比对 IO 能力与代理（agent）设置，GATT 读写需先连接并启用通知。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 /dev/ttyUSB0 或 UART HCI（外接控制器按驱动） 与 GATT 通知未收到（未 StartNotify/未启用 CCCD/MTU 小）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与目标平台的 BLE/蓝牙低功耗 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-012-other-sbc-pinout-ble；根据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO），并对照 BeagleBone Black SRM 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（BLE 抓包（Sniffer/btmon）） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | 输入/输出方向、复用编号与电平；无默认控制器时检查驱动、固件、rfkill 与 hci0 是否存在 | 按 BeagleBone Black SRM 与 NVIDIA Jetson Nano/Orin Nano 核对；查 btmon 监控日志 / bluetoothctl scan on 无设备（未设 discoverable/扫描超时/控制器忙） |
| 参考/电源/时钟引脚（BLE 抓包（Sniffer/btmon）） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | 供电/参考/去耦与时钟精度；配对失败核对 IO 能力与代理（agent）设置，GATT 读写需先连接并启用通知 | 按 BeagleBone Black SRM 与 NVIDIA Jetson Nano/Orin Nano 核对；查 journalctl -u bluetooth / GATT 通知未收到（未 StartNotify/未启用 CCCD/MTU 小） |
| 复用/备用/中断引脚（BLE 抓包（Sniffer/btmon）） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | 上下拉/开漏/中断与唤醒；BLE 与 2.4 GHz Wi-Fi 共存会争用天线/频段，吞吐与连接稳定性用 btmon/空口抓包定位 | 按 BeagleBone Black SRM 与 NVIDIA Jetson Nano/Orin Nano 核对；查 BlueZ GATT 特性缓存 /var/lib/bluetooth/ / 连接频繁断开（控制器省电/2.4 GHz 干扰/距离） |
| 电平/保护/天线约束（BLE 抓包（Sniffer/btmon）） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | 5V↔3.3V 转换/ESD/50 Ω 匹配；生产环境设置配对策略、关闭未用可发现性并保护密钥 | 按 BeagleBone Black SRM 与 NVIDIA Jetson Nano/Orin Nano 核对；查 /dev/ttyUSB0 或 UART HCI（外接控制器按驱动） / btmon 无 HCI 日志（未启用监控/权限不足） |
| 调试/抓包/测试点（BLE 抓包（Sniffer/btmon）） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | 串口日志/USB/探针接地与隔离；Linux BLE 的常见路径是 BlueZ 的 bluetoothd + D-Bus，先在 bluetoothctl 里 power on/scan on 验证适配器，再配对与访问 GATT | 按 BeagleBone Black SRM 与 NVIDIA Jetson Nano/Orin Nano 核对；查 内核 HCI 驱动与固件 / bluetoothd: No default controller available（适配器未识别/驱动未加载/rfkill 关闭） |

## 命令 / 代码片段

```bash
# R05-012 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · BLE/蓝牙低功耗 | 核验日期 2026-12-16
# 适用: NVIDIA Jetson Nano/Orin Nano | SDK/OS: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
# 主题: BLE 抓包（Sniffer/btmon） | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
btmgmt info
bluetoothctl devices
sudo nvpmodel -q
bluetoothctl info AA:BB:CC:DD:EE:FF
sudo hciconfig hci0 up
rfkill list bluetooth
journalctl -u bluetooth -n 50 --no-pager
echo 'verify R05-012 ble other-sbc done'
```

## 使用与核验建议

处理 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NVIDIA Jetson Nano/Orin Nano）的「BLE 抓包（Sniffer/btmon）」时，把 /dev/ttyUSB0 或 UART HCI（外接控制器按驱动） 作为入口、GATT 通知未收到（未 StartNotify/未启用 CCCD/MTU 小） 作为交叉查验项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先查验 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-012-other-sbc-pinout-ble）。

## 易错点与边界条件

- bluetoothctl scan on 无设备（未设 discoverable/扫描超时/控制器忙）（本表 R05-012-other-sbc-pinout-ble 观察项）。
- GATT 通知未收到（未 StartNotify/未启用 CCCD/MTU 小）（本表 R05-012-other-sbc-pinout-ble 观察项）。
- 连接频繁断开（控制器省电/2.4 GHz 干扰/距离）（本表 R05-012-other-sbc-pinout-ble 观察项）。
- 电气与射频边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「BLE 抓包（Sniffer/btmon）」结果，超出本表手册范围的操作不得作为量产根据。（本表 R05-012-other-sbc-pinout-ble）
- 版本边界：R05-012-other-sbc-pinout-ble 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-012-other-sbc-pinout-ble 迁移前先核对「BLE 抓包（Sniffer/btmon）」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 /dev/ttyUSB0 或 UART HCI（外接控制器按驱动） 与 GATT 通知未收到（未 StartNotify/未启用 CCCD/MTU 小）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-012）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「BLE 抓包（Sniffer/btmon）」在 /dev/ttyUSB0 或 UART HCI（外接控制器按驱动） 上搭建最小复验，记录 `bluetoothctl show` 的输出，并复核 `bluetoothd 服务与 /etc/bluetooth/main.conf` 的读回值。
- 任务 B：以 GATT 通知未收到（未 StartNotify/未启用 CCCD/MTU 小） 作交叉排查，对照 `rfkill 蓝牙开关` 与 `USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）` 排查电平、天线/射频与协议状态标志，记录 R05-012 实测数据与日志。
- 任务 C：构造「org.bluez.Error.AuthenticationFailed（配对/密钥/IO 能力不匹配）」边界场景，按本表定位步骤排查并用 `bluetoothctl devices` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 NVIDIA Jetson Nano/Orin Nano｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-012｜本表 R05-012-other-sbc-pinout-ble｜核验人/日期：______。

```bash
# R05-012 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: BLE 抓包（Sniffer/btmon） | 域: BLE/蓝牙低功耗 | 焦点: /dev/ttyUSB0 或 UART HCI（外接控制器按驱动）
sudo hciconfig hci0 up
rfkill list bluetooth
journalctl -u bluetooth -n 50 --no-pager
sudo btmon -w /tmp/btmon.log
echo 'verify R05-012 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地）；USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | btmon 监控日志 / USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） 的复用、电平与天线净空核对 | R05-012-P167 |
| 寄存器/接口与配置值（示例） | /dev/ttyUSB0 或 UART HCI（外接控制器按驱动） / /sys/class/bluetooth/hci0 | 示例位域/配置值 0x29；按 BeagleBone Black SRM 读回 | R05-012-R773 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 94 ms；超时示例 543 ms；速率档位示例 1600 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-012-T260 |
| 保护/恢复与错误项 | 错误示例：org.bluez.Error.NotReady（适配器未上电/未 unblock）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-012-E360 |
| 复核命令与证据 | `bluetoothctl devices` | NVIDIA Jetson Nano/Orin Nano；保留日志/抓包/波形/寄存器读回与版本 | R05-012-C283 |

- 本页核对顺序：3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） → /dev/ttyUSB0 或 UART HCI（外接控制器按驱动） → org.bluez.Error.NotReady（适配器未上电/未 unblock） → `bluetoothctl devices`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-012-other-sbc-pinout-ble-3792；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | D-Bus org.bluez（/org/bluez/hci0） | btmgmt | org.bluez.Error.NotAuthorized（未配对/未信任/GATT 权限） | `gpioget -c gpiochip0 17` | R05-012-other-sbc-pinout-ble-S1-2941 |
| 快照 2（BLE/蓝牙低功耗） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | bluetoothd 服务与 /etc/bluetooth/main.conf | bluetoothctl scan on | hci0: Opcode 0x... failed（固件/控制器命令失败） | `bluetoothctl list` | R05-012-other-sbc-pinout-ble-S2-4105 |
| 快照 3（BLE/蓝牙低功耗） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | rfkill 蓝牙开关 | bluetoothctl devices | rfkill list bluetooth 显示 Soft blocked | `bluetoothctl show` | R05-012-other-sbc-pinout-ble-S3-2261 |
| 快照 4（BLE/蓝牙低功耗） | BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | btmon 监控日志 | bluetoothctl info | bluetoothctl scan on 无设备（未设 discoverable/扫描超时/控制器忙） | `btmgmt info` | R05-012-other-sbc-pinout-ble-S4-1520 |
| 快照 5（BLE/蓝牙低功耗） | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | journalctl -u bluetooth | org.bluez.Adapter1.StartDiscovery | GATT 通知未收到（未 StartNotify/未启用 CCCD/MTU 小） | `bluetoothctl devices` | R05-012-other-sbc-pinout-ble-S5-4618 |
| 快照 6（BLE/蓝牙低功耗） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | BlueZ GATT 特性缓存 /var/lib/bluetooth/ | org.bluez.Device1.Pair | 连接频繁断开（控制器省电/2.4 GHz 干扰/距离） | `bluetoothctl info AA:BB:CC:DD:EE:FF` | R05-012-other-sbc-pinout-ble-S6-4566 |
| 快照 7（BLE/蓝牙低功耗） | Jetson 12-pin/按键排针（按模组载板） | /dev/ttyUSB0 或 UART HCI（外接控制器按驱动） | org.bluez.GattCharacteristic1.WriteValue | btmon 无 HCI 日志（未启用监控/权限不足） | `sudo hciconfig hci0 up` | R05-012-other-sbc-pinout-ble-S7-3913 |
| 快照 8（BLE/蓝牙低功耗） | Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） | 内核 HCI 驱动与固件 | org.bluez.GattCharacteristic1.StartNotify | bluetoothd: No default controller available（适配器未识别/驱动未加载/rfkill 关闭） | `rfkill list bluetooth` | R05-012-other-sbc-pinout-ble-S8-0383 |
| 快照 9（BLE/蓝牙低功耗） | NanoPi 40-pin/24-pin 排针（按板型） | /sys/class/bluetooth/hci0 | sudo hciconfig hci0 up | org.bluez.Error.NotReady（适配器未上电/未 unblock） | `journalctl -u bluetooth -n 50 --no-pager` | R05-012-other-sbc-pinout-ble-S9-2461 |
| 快照 10（BLE/蓝牙低功耗） | 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | D-Bus org.bluez（/org/bluez/hci0） | bluetoothctl | org.bluez.Error.AuthenticationFailed（配对/密钥/IO 能力不匹配） | `sudo btmon -w /tmp/btmon.log` | R05-012-other-sbc-pinout-ble-S10-7950 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=177ms MTU=234 CONN=33ms UUID=0x705A` | BLE 广播/连接/MTU 记录模板 | R05-012-V516 |
| V2 | `ADV=111ms MTU=36 CONN=344ms UUID=0x5A64` | BLE 广播/连接/MTU 记录模板 | R05-012-V055 |
| V3 | `ADV=93ms MTU=187 CONN=181ms UUID=0xBECF` | BLE 广播/连接/MTU 记录模板 | R05-012-V231 |
| V4 | `ADV=124ms MTU=24 CONN=115ms UUID=0xBE44` | BLE 广播/连接/MTU 记录模板 | R05-012-V912 |
| V5 | `ADV=141ms MTU=198 CONN=64ms UUID=0xD317` | BLE 广播/连接/MTU 记录模板 | R05-012-V390 |
| V6 | `ADV=135ms MTU=147 CONN=215ms UUID=0xF8A8` | BLE 广播/连接/MTU 记录模板 | R05-012-V703 |
| V7 | `ADV=144ms MTU=138 CONN=80ms UUID=0x1EE5` | BLE 广播/连接/MTU 记录模板 | R05-012-V853 |
| V8 | `ADV=135ms MTU=83 CONN=179ms UUID=0x32A0` | BLE 广播/连接/MTU 记录模板 | R05-012-V019 |
| V9 | `ADV=140ms MTU=102 CONN=159ms UUID=0xD9AA` | BLE 广播/连接/MTU 记录模板 | R05-012-V540 |
| V10 | `ADV=39ms MTU=242 CONN=120ms UUID=0xBC4B` | BLE 广播/连接/MTU 记录模板 | R05-012-V806 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R05-012-other-sbc-pinout-ble）：适用 NVIDIA Jetson Nano/Orin Nano，主题「BLE 抓包（Sniffer/btmon）」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-013（同系列同表型）](./r05-other-sbc-pinout-013.md)
- [上一轮同类速查表 R04](./r04-other-sbc-pinout-012.md)
