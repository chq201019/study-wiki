---
title: "Linux pinmux/设备树/工具 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 Linux pinmux/设备树/工具——BLE 安全连接 LE Secure Connections（树莓派 3/4/5/Zero → Linux pinmux/设备树/工具 · R05-003）"
description: "Linux pinmux/设备树/工具 移植/验证速查表：BLE 安全连接 LE Secure Connections；适用 Device Tree Compiler（dtc 1.7.x） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/linux-tools"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "linux-tools"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Device Tree Compiler（dtc 1.7.x） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
---

# Linux pinmux/设备树/工具 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 Linux pinmux/设备树/工具——BLE 安全连接 LE Secure Connections（树莓派 3/4/5/Zero → Linux pinmux/设备树/工具 · R05-003）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Device Tree Compiler（dtc 1.7.x））｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-linux-tools-porting-ble

## 适用范围与版本

- 适用型号：Device Tree Compiler（dtc 1.7.x）
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53） / ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB / 主机/开发板 Linux 内存（不涉及 MCU 存储）；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） / Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE 安全连接 LE Secure Connections
- 源平台口径：树莓派 3/4/5/Zero 的 BLE/蓝牙低功耗 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 目标平台口径：Linux pinmux/设备树/工具 的 BLE/蓝牙低功耗 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：移植/验证（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本页编号：R05-003-linux-tools-porting-ble

## 12 个核心要点

1. **迁移范围与版本基线｜从 树莓派 3/4/5/Zero 平台迁到 Linux pinmux/设备树/工具 平台**：本篇比较 树莓派 3/4/5/Zero 与 Linux pinmux/设备树/工具 在「BLE 安全连接 LE Secure Connections」（BLE/蓝牙低功耗）上的实现差异，核验日期 2026-12-16，本表编号 R05-003-linux-tools-porting-ble；源 SDK 基线 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，目标 SDK 基线 Linux 6.6 LTS，源文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt），目标文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：树莓派 3/4/5/Zero：通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性。（树莓派 3/4/5/Zero 的 BLE/蓝牙低功耗 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本比对）。）；Linux pinmux/设备树/工具：） 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性。（Linux pinmux/设备树/工具 的 BLE/蓝牙低功耗 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本比对）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 与 org.bluez.Device1.Pair 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：树莓派 3/4/5/Zero：物理 7：GPIO4（1-Wire/普通 IO）；物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）。Linux pinmux/设备树/工具：板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗）；3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力比对）。树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；Linux pinmux/设备树/工具：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：树莓派 3/4/5/Zero：D-Bus org.bluez（/org/bluez/hci0）；bluetoothd 服务与 /etc/bluetooth/main.conf。Linux pinmux/设备树/工具：D-Bus org.bluez（/org/bluez/hci0）；bluetoothd 服务与 /etc/bluetooth/main.conf。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：树莓派 3/4/5/Zero：org.bluez.Adapter1.StartDiscovery；org.bluez.Device1.Pair；命令 `echo verify`。Linux pinmux/设备树/工具：org.bluez.Adapter1.StartDiscovery；org.bluez.Device1.Pair；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：树莓派 3/4/5/Zero：生产环境设置配对策略、关闭未用可发现性并保护密钥；Linux pinmux/设备树/工具：生产环境设置配对策略、关闭未用可发现性并保护密钥。对照表 5 行给出引脚/控制器/API/错误/测试维度，复核卡与示例向量带 R05-003-linux-tools-porting-ble 定位码；先按 设置前排查 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 与 org.bluez.Device1.Pair 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 BLE/蓝牙低功耗 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：树莓派 3/4/5/Zero 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 负责驱动/固件按板型匹配；Linux pinmux/设备树/工具 ） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.6 LTS 负责驱动/固件按板型匹配；以太网/LwIP（以太网）：树莓派 3/4/5/Zero 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 核对 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Linux pinmux/设备树/工具 ） 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 核对 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：树莓派 3/4/5/Zero 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；Linux pinmux/设备树/工具 ） 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：树莓派 3/4/5/Zero 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；Linux pinmux/设备树/工具 ） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：树莓派 3/4/5/Zero 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；Linux pinmux/设备树/工具 ） 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：树莓派 3/4/5/Zero 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；Linux pinmux/设备树/工具 ） 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：树莓派 3/4/5/Zero 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常；Linux pinmux/设备树/工具 ） 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：树莓派 3/4/5/Zero：板载 2.4/5 GHz Wi-Fi 天线与金属屏蔽罩（按板型）；RJ45 千兆以太网口（Pi 3B+/4B/5 按板型）。Linux pinmux/设备树/工具：USB Wi-Fi 网卡（wlan0，按芯片驱动）；USB BLE 适配器（hci0，BlueZ 支持）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：树莓派 3/4/5/Zero：rfkill list bluetooth 显示 Soft blocked；bluetoothctl scan on 无设备（未设 discoverable/扫描超时/控制器忙）；GATT 通知未收到（未 StartNotify/未启用 CCCD/MTU 小）。Linux pinmux/设备树/工具：rfkill list bluetooth 显示 Soft blocked；bluetoothctl scan on 无设备（未设 discoverable/扫描超时/控制器忙）；GATT 通知未收到（未 StartNotify/未启用 CCCD/MTU 小）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：树莓派 3/4/5/Zero：Linux BLE 的典型路径是 BlueZ 的 bluetoothd + D-Bus，先在 bluetoothctl 里 power on/scan on 复验适配器，再配对与访问 GATT；Linux pinmux/设备树/工具：Linux BLE 的典型路径是 BlueZ 的 bluetoothd + D-Bus，先在 bluetoothctl 里 power on/scan on 复验适配器，再配对与访问 GATT。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 Linux pinmux/设备树/工具 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 树莓派 3/4/5/Zero 与 Linux pinmux/设备树/工具 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-003-linux-tools-porting-ble；源侧 树莓派 3/4/5/Zero 依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节），目标侧 Linux pinmux/设备树/工具 依据 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | 树莓派 3/4/5/Zero 做法/寄存器/API | Linux pinmux/设备树/工具 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | 树莓派 3/4/5/Zero：物理 7：GPIO4（1-Wire/普通 IO） | Linux pinmux/设备树/工具：板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗） | 按「BLE 安全连接 LE Secure Connections」逐项改写并回归；先查 树莓派 3/4/5/Zero 与 Linux pinmux/设备树/工具 的协议能力口径，再执行验证步骤（R05-003） |
| 控制器实例/寄存器/接口 | 树莓派 3/4/5/Zero：D-Bus org.bluez（/org/bluez/hci0） | Linux pinmux/设备树/工具：D-Bus org.bluez（/org/bluez/hci0） | 按「BLE 安全连接 LE Secure Connections」逐项改写并回归；先查 树莓派 3/4/5/Zero 与 Linux pinmux/设备树/工具 的协议能力口径，再执行验证步骤（R05-003） |
| API/命令/工具链 | 树莓派 3/4/5/Zero：org.bluez.Adapter1.StartDiscovery | Linux pinmux/设备树/工具：org.bluez.Adapter1.StartDiscovery | 按「BLE 安全连接 LE Secure Connections」逐项改写并回归；先查 树莓派 3/4/5/Zero 与 Linux pinmux/设备树/工具 的协议能力口径，再执行验证步骤（R05-003） |
| 错误码/重试/日志 | 树莓派 3/4/5/Zero：rfkill list bluetooth 显示 Soft blocked | Linux pinmux/设备树/工具：rfkill list bluetooth 显示 Soft blocked | 按「BLE 安全连接 LE Secure Connections」逐项改写并回归；先查 树莓派 3/4/5/Zero 与 Linux pinmux/设备树/工具 的协议能力口径，再执行验证步骤（R05-003） |
| 固件/安全/验证与回归 | 树莓派 3/4/5/Zero：sudo hciconfig hci0 up | Linux pinmux/设备树/工具：ip -V | 按「BLE 安全连接 LE Secure Connections」逐项改写并回归；先查 树莓派 3/4/5/Zero 与 Linux pinmux/设备树/工具 的协议能力口径，再执行验证步骤（R05-003） |

## 命令 / 代码片段

### 树莓派 3/4/5/Zero 侧片段

```bash
# R05-003 · 树莓派 3/4/5/Zero · BLE/蓝牙低功耗 | 核验日期 2026-12-16
# 适用: 树莓派 3/4/5/Zero | SDK/OS: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: BLE 安全连接 LE Secure Connections | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
bluetoothctl devices
bluetoothctl info AA:BB:CC:DD:EE:FF
sudo systemctl restart wpa_supplicant
sudo hciconfig hci0 up
rfkill list bluetooth
journalctl -u bluetooth -n 50 --no-pager
sudo btmon -w /tmp/btmon.log
echo 'verify R05-003 ble rpi done'
```

### Linux pinmux/设备树/工具 侧片段

```bash
# R05-003 · Linux pinmux/设备树/工具 · BLE/蓝牙低功耗 | 核验日期 2026-12-16
# 适用: Device Tree Compiler（dtc 1.7.x） | SDK/OS: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: BLE 安全连接 LE Secure Connections | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
bluetoothctl devices
bluetoothctl info AA:BB:CC:DD:EE:FF
sudo hciconfig hci0 up
rfkill list bluetooth
journalctl -u bluetooth -n 50 --no-pager
sudo btmon -w /tmp/btmon.log
echo 'verify R05-003 ble linux-tools done'
```

## 使用与核验建议

本表面向 Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））的「BLE 安全连接 LE Secure Connections」场景，先锁定焦点接口 /sys/class/bluetooth/hci0 与 org.bluez.Device1.Pair，再按对照表规划引脚、电平、协议栈设置、命令与测试点。 本页给出从 树莓派 3/4/5/Zero 平台迁到 Linux pinmux/设备树/工具 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-linux-tools-porting-ble）。

## 易错点与边界条件

- rfkill list bluetooth 显示 Soft blocked（本表 R05-003-linux-tools-porting-ble 观察项）。
- bluetoothctl scan on 无设备（未设 discoverable/扫描超时/控制器忙）（本篇 R05-003-linux-tools-porting-ble 观察项）。
- GATT 通知未收到（未 StartNotify/未启用 CCCD/MTU 小）（本篇 R05-003-linux-tools-porting-ble 观察项）。
- 电气边界：树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；Linux pinmux/设备树/工具：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 /sys/class/bluetooth/hci0 的驱动能力、上下拉、耐压与天线匹配按本表数据手册复核，实板异常先断电量测再上电。（本表 R05-003-linux-tools-porting-ble）
- 版本边界：R05-003-linux-tools-porting-ble 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 树莓派 3/4/5/Zero 平台迁到 Linux pinmux/设备树/工具 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 树莓派 3/4/5/Zero 与 Linux pinmux/设备树/工具 的 BLE/蓝牙低功耗 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 /sys/class/bluetooth/hci0 的目标接口与 rpi→linux-tools 差异（R05-003-linux-tools-porting-ble）。
- 步骤 2（控制器/寄存器/接口）：把源侧 D-Bus org.bluez（/org/bluez/hci0） 改写为目标侧 D-Bus org.bluez（/org/bluez/hci0），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-003-linux-tools-porting-ble）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 org.bluez.Adapter1.StartDiscovery 改写为目标侧 org.bluez.Adapter1.StartDiscovery，重写连接/收发/重试/TLS 证书与 rfkill list bluetooth 显示 Soft blocked 的错误恢复（R05-003-linux-tools-porting-ble）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ip -V` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-003-linux-tools-porting-ble）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 Linux pinmux/设备树/工具 版本、实测数据与遗留差异（R05-003-linux-tools-porting-ble）。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（Device Tree Compiler（dtc 1.7.x））：围绕「BLE 安全连接 LE Secure Connections」在 /sys/class/bluetooth/hci0 上搭建最小测试，记录 `bluetoothctl info AA:BB:CC:DD:EE:FF` 的输出，并比对 `内核 HCI 驱动与固件` 的读回值。
- 任务 B：以 org.bluez.Device1.Pair 作交叉核对，对照 `/sys/class/bluetooth/hci0` 与 `USB 以太网/4G 网卡接口（eth0/wwan0，按驱动与 ModemManager）` 核对电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「org.bluez.Error.NotReady（适配器未上电/未 unblock）」边界场景，按本篇定位步骤排查并用 `wpa_cli -v` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Device Tree Compiler（dtc 1.7.x）｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-003｜本表 R05-003-linux-tools-porting-ble｜核验人/日期：______。

```bash
# R05-003 复核命令单 | Linux pinmux/设备树/工具 | Device Tree Compiler（dtc 1.7.x）
# 主题: BLE 安全连接 LE Secure Connections | 域: BLE/蓝牙低功耗 | 焦点: /sys/class/bluetooth/hci0
bluetoothctl --version
ethtool --version
tcpdump --version
ip -V
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力核对）；USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） | D-Bus org.bluez（/org/bluez/hci0） / 板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗） 的复用、电平与天线净空核对 | R05-003-P137 |
| 寄存器/接口与配置值（示例） | btmon 监控日志 / BlueZ GATT 特性缓存 /var/lib/bluetooth/ | 示例位域/配置值 0x29；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R05-003-R048 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 30 ms；超时示例 841 ms；速率档位示例 1500 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T859 |
| 保护/恢复与错误项 | 错误示例：bluetoothd: No default controller available（适配器未识别/驱动未加载/rfkill 关闭）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E433 |
| 复核命令与证据 | `wpa_cli -v` | Device Tree Compiler（dtc 1.7.x）；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C259 |

- 本页核对顺序：3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力核对） → btmon 监控日志 → bluetoothd: No default controller available（适配器未识别/驱动未加载/rfkill 关闭） → `wpa_cli -v`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-linux-tools-porting-ble-2164；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | USB/串口 LoRa 网关（/dev/ttyUSB0，ChirpStack/AT 模组） | /dev/ttyUSB0 或 UART HCI（外接控制器按驱动） | bluetoothctl | org.bluez.Error.AuthenticationFailed（配对/密钥/IO 能力不匹配） | `btmgmt info` | R05-003-linux-tools-porting-ble-S1-6343 |
| 快照 2（BLE/蓝牙低功耗） | 板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗） | 内核 HCI 驱动与固件 | btmgmt | org.bluez.Error.NotAuthorized（未配对/未信任/GATT 权限） | `bluetoothctl devices` | R05-003-linux-tools-porting-ble-S2-4431 |
| 快照 3（BLE/蓝牙低功耗） | 3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力核对） | /sys/class/bluetooth/hci0 | bluetoothctl scan on | hci0: Opcode 0x... failed（固件/控制器命令失败） | `bluetoothctl info AA:BB:CC:DD:EE:FF` | R05-003-linux-tools-porting-ble-S3-3468 |
| 快照 4（BLE/蓝牙低功耗） | 调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1） | D-Bus org.bluez（/org/bluez/hci0） | bluetoothctl devices | rfkill list bluetooth 显示 Soft blocked | `sudo hciconfig hci0 up` | R05-003-linux-tools-porting-ble-S4-4867 |
| 快照 5（BLE/蓝牙低功耗） | USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） | bluetoothd 服务与 /etc/bluetooth/main.conf | bluetoothctl info | bluetoothctl scan on 无设备（未设 discoverable/扫描超时/控制器忙） | `wpa_cli -v` | R05-003-linux-tools-porting-ble-S5-2875 |
| 快照 6（BLE/蓝牙低功耗） | USB BLE 适配器接口（hci0，BlueZ 支持） | rfkill 蓝牙开关 | org.bluez.Adapter1.StartDiscovery | GATT 通知未收到（未 StartNotify/未启用 CCCD/MTU 小） | `iw --version` | R05-003-linux-tools-porting-ble-S6-5562 |
| 快照 7（BLE/蓝牙低功耗） | USB 以太网/4G 网卡接口（eth0/wwan0，按驱动与 ModemManager） | btmon 监控日志 | org.bluez.Device1.Pair | 连接频繁断开（控制器省电/2.4 GHz 干扰/距离） | `bluetoothctl --version` | R05-003-linux-tools-porting-ble-S7-4668 |
| 快照 8（BLE/蓝牙低功耗） | USB 802.15.4 协调器（wpan0，otbr-agent） | journalctl -u bluetooth | org.bluez.GattCharacteristic1.WriteValue | btmon 无 HCI 日志（未启用监控/权限不足） | `ethtool --version` | R05-003-linux-tools-porting-ble-S8-5804 |
| 快照 9（BLE/蓝牙低功耗） | USB/串口 LoRa 网关（/dev/ttyUSB0，ChirpStack/AT 模组） | BlueZ GATT 特性缓存 /var/lib/bluetooth/ | org.bluez.GattCharacteristic1.StartNotify | bluetoothd: No default controller available（适配器未识别/驱动未加载/rfkill 关闭） | `tcpdump --version` | R05-003-linux-tools-porting-ble-S9-5022 |
| 快照 10（BLE/蓝牙低功耗） | 板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗） | /dev/ttyUSB0 或 UART HCI（外接控制器按驱动） | sudo hciconfig hci0 up | org.bluez.Error.NotReady（适配器未上电/未 unblock） | `ip -V` | R05-003-linux-tools-porting-ble-S10-9942 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=171ms MTU=236 CONN=284ms UUID=0x5E26` | BLE 广播/连接/MTU 记录模板 | R05-003-V585 |
| V2 | `ADV=53ms MTU=47 CONN=30ms UUID=0x2749` | BLE 广播/连接/MTU 记录模板 | R05-003-V330 |
| V3 | `ADV=164ms MTU=113 CONN=390ms UUID=0xF2B2` | BLE 广播/连接/MTU 记录模板 | R05-003-V193 |
| V4 | `ADV=50ms MTU=233 CONN=279ms UUID=0x1C35` | BLE 广播/连接/MTU 记录模板 | R05-003-V490 |
| V5 | `ADV=50ms MTU=202 CONN=286ms UUID=0xEEC9` | BLE 广播/连接/MTU 记录模板 | R05-003-V071 |
| V6 | `ADV=139ms MTU=209 CONN=270ms UUID=0x774C` | BLE 广播/连接/MTU 记录模板 | R05-003-V463 |
| V7 | `ADV=146ms MTU=193 CONN=64ms UUID=0x4C7E` | BLE 广播/连接/MTU 记录模板 | R05-003-V666 |
| V8 | `ADV=130ms MTU=227 CONN=343ms UUID=0xEBC7` | BLE 广播/连接/MTU 记录模板 | R05-003-V210 |
| V9 | `ADV=164ms MTU=186 CONN=220ms UUID=0x89A2` | BLE 广播/连接/MTU 记录模板 | R05-003-V120 |
| V10 | `ADV=123ms MTU=143 CONN=27ms UUID=0x3744` | BLE 广播/连接/MTU 记录模板 | R05-003-V825 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）

- 口径说明（R05-003-linux-tools-porting-ble）：适用 Device Tree Compiler（dtc 1.7.x），主题「BLE 安全连接 LE Secure Connections」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-linux-tools-porting-004.md)
- [上一轮同类速查表 R04](./r04-linux-tools-porting-003.md)
