---
title: "Linux pinmux/设备树/工具 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具——Wi-Fi 配网（SoftAP/BLE/按键）（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具 · R05-002）"
description: "Linux pinmux/设备树/工具 移植/验证速查表：Wi-Fi 配网（SoftAP/BLE/按键）；适用 Raspberry Pi pinctrl/raspi-utils 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/linux-tools"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "linux-tools"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Raspberry Pi pinctrl/raspi-utils / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
---

# Linux pinmux/设备树/工具 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具——Wi-Fi 配网（SoftAP/BLE/按键）（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具 · R05-002）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Raspberry Pi pinctrl/raspi-utils）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-linux-tools-porting-wifi

## 适用范围与版本

- 适用型号：Raspberry Pi pinctrl/raspi-utils
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906） / ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB） / 主机/开发板 Linux 内存（不涉及 MCU 存储）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验） / Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：Wi-Fi 配网（SoftAP/BLE/按键）
- 源平台口径：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 Wi-Fi/802.11 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 目标平台口径：Linux pinmux/设备树/工具 的 Wi-Fi/802.11 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：移植/验证（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本页编号：R05-002-linux-tools-porting-wifi

## 12 个核心要点

1. **迁移范围与版本基线｜从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 Linux pinmux/设备树/工具 平台**：本页比较 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 Linux pinmux/设备树/工具 在「Wi-Fi 配网（SoftAP/BLE/按键）」（Wi-Fi/802.11）上的实现差异，核验日期 2026-12-16，本表编号 R05-002-linux-tools-porting-wifi；源 SDK 基线 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO，目标 SDK 基线 Linux 6.6 LTS，源文档 BeagleBone Black SRM，目标文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 负责驱动/固件按板型匹配。（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 Wi-Fi/802.11 运用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本比对）。）；Linux pinmux/设备树/工具：通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.6 LTS 负责驱动/固件按板型匹配。（Linux pinmux/设备树/工具 的 Wi-Fi/802.11 运用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本比对）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） 与 信道干扰/吞吐低（同频 AP 多、天线净空或带宽设定） 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO）；3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地）。Linux pinmux/设备树/工具：USB 以太网/4G 网卡接口（eth0/wwan0，按驱动与 ModemManager）；USB 802.15.4 协调器（wpan0，otbr-agent）。BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；Linux pinmux/设备树/工具：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：/sys/class/ieee80211；/etc/wpa_supplicant/wpa_supplicant.conf。Linux pinmux/设备树/工具：/sys/class/ieee80211；/etc/wpa_supplicant/wpa_supplicant.conf。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 BeagleBone Black SRM 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：rfkill unblock wifi；sudo tcpdump -i wlan0；命令 `echo verify`。Linux pinmux/设备树/工具：rfkill unblock wifi；sudo tcpdump -i wlan0；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：wpa_supplicant 设定文件用 wpa_passphrase 生成 PSK，5 GHz 需正确国家代码与驱动支持；Linux pinmux/设备树/工具：wpa_supplicant 设定文件用 wpa_passphrase 生成 PSK，5 GHz 需正确国家代码与驱动支持。对照表 5 行给出引脚/控制器/API/错误/复验维度，比对卡与示例向量带 R05-002-linux-tools-porting-wifi 定位码；先按 设定前排查 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） 与 信道干扰/吞吐低（同频 AP 多、天线净空或带宽设定） 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 Wi-Fi/802.11 外，迁移还要查验 BLE/蓝牙低功耗（BLE）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；Linux pinmux/设备树/工具 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Linux pinmux/设备树/工具 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；Linux pinmux/设备树/工具 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；Linux pinmux/设备树/工具 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；Linux pinmux/设备树/工具 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；Linux pinmux/设备树/工具 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障；Linux pinmux/设备树/工具 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：USB 4G/5G 网卡（wwan0/qmi_wwan）；USB 802.15.4 协调器或 LoRa 网关（按需）。Linux pinmux/设备树/工具：USB 802.15.4 协调器（otbr-agent）；USB/串口 LoRa 网关（ChirpStack/AT 模组）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：WPA3-SAE 握手失败（AP 模式/驱动不支持 SAE 或密码错误）；信道干扰/吞吐低（同频 AP 多、天线净空或带宽设定）；wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容）。Linux pinmux/设备树/工具：WPA3-SAE 握手失败（AP 模式/驱动不支持 SAE 或密码错误）；信道干扰/吞吐低（同频 AP 多、天线净空或带宽设定）；wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：rfkill 软/硬阻塞、接口未 up、DHCP 未分配与 DNS 设置是高发链路；Linux pinmux/设备树/工具：rfkill 软/硬阻塞、接口未 up、DHCP 未分配与 DNS 设置是高发链路。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 BeagleBone Black SRM 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 Linux pinmux/设备树/工具 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 Linux pinmux/设备树/工具 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-002-linux-tools-porting-wifi；源侧 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 根据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO），目标侧 Linux pinmux/设备树/工具 根据 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 做法/寄存器/API | Linux pinmux/设备树/工具 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | Linux pinmux/设备树/工具：USB 以太网/4G 网卡接口（eth0/wwan0，按驱动与 ModemManager） | 按「Wi-Fi 配网（SoftAP/BLE/按键）」逐项改写并回归；先查 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 Linux pinmux/设备树/工具 的协议能力口径，再执行验证步骤（R05-002） |
| 控制器实例/寄存器/接口 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：/sys/class/ieee80211 | Linux pinmux/设备树/工具：/sys/class/ieee80211 | 按「Wi-Fi 配网（SoftAP/BLE/按键）」逐项改写并回归；先查 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 Linux pinmux/设备树/工具 的协议能力口径，再执行验证步骤（R05-002） |
| API/命令/工具链 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：rfkill unblock wifi | Linux pinmux/设备树/工具：rfkill unblock wifi | 按「Wi-Fi 配网（SoftAP/BLE/按键）」逐项改写并回归；先查 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 Linux pinmux/设备树/工具 的协议能力口径，再执行验证步骤（R05-002） |
| 错误码/重试/日志 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：WPA3-SAE 握手失败（AP 模式/驱动不支持 SAE 或密码错误） | Linux pinmux/设备树/工具：WPA3-SAE 握手失败（AP 模式/驱动不支持 SAE 或密码错误） | 按「Wi-Fi 配网（SoftAP/BLE/按键）」逐项改写并回归；先查 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 Linux pinmux/设备树/工具 的协议能力口径，再执行验证步骤（R05-002） |
| 固件/安全/验证与回归 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：nmcli device status | Linux pinmux/设备树/工具：nmcli device wifi list | 按「Wi-Fi 配网（SoftAP/BLE/按键）」逐项改写并回归；先查 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 Linux pinmux/设备树/工具 的协议能力口径，再执行验证步骤（R05-002） |

## 命令 / 代码片段

### BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧片段

```bash
# R05-002 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · Wi-Fi/802.11 | 核验日期 2026-12-16
# 适用: BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | SDK/OS: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
# 主题: Wi-Fi 配网（SoftAP/BLE/按键） | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
iw dev wlan0 link
sudo iw reg set CN
dmesg | grep -i tegra | tail -5
sudo wpa_supplicant -B -i wlan0 -c /etc/wpa_supplicant/wpa_supplicant.conf
sudo systemctl restart wpa_supplicant
ip -br addr show wlan0
ping -I wlan0 -c 3 1.1.1.1
echo 'verify R05-002 wifi other-sbc done'
```

### Linux pinmux/设备树/工具 侧片段

```bash
# R05-002 · Linux pinmux/设备树/工具 · Wi-Fi/802.11 | 核验日期 2026-12-16
# 适用: Raspberry Pi pinctrl/raspi-utils | SDK/OS: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: Wi-Fi 配网（SoftAP/BLE/按键） | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
iw dev wlan0 link
sudo iw reg set CN
sudo wpa_supplicant -B -i wlan0 -c /etc/wpa_supplicant/wpa_supplicant.conf
sudo systemctl restart wpa_supplicant
ip -br addr show wlan0
ping -I wlan0 -c 3 1.1.1.1
echo 'verify R05-002 wifi linux-tools done'
```

## 使用与核验建议

围绕 Linux pinmux/设备树/工具 的「Wi-Fi 配网（SoftAP/BLE/按键）」，先在实板或仿真中测试 nl80211 控制接口（iw dev），再对照 信道干扰/吞吐低（同频 AP 多、天线净空或带宽设定） 与下方表格完成无线/网络链路复核。 本篇给出从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 Linux pinmux/设备树/工具 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-002-linux-tools-porting-wifi）。

## 易错点与边界条件

- WPA3-SAE 握手失败（AP 模式/驱动不支持 SAE 或密码错误）（本篇 R05-002-linux-tools-porting-wifi 观察项）。
- 信道干扰/吞吐低（同频 AP 多、天线净空或带宽设置）（本篇 R05-002-linux-tools-porting-wifi 观察项）。
- wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容）（本表 R05-002-linux-tools-porting-wifi 观察项）。
- 设定边界：nl80211 控制接口（iw dev） 与 信道干扰/吞吐低（同频 AP 多、天线净空或带宽设定） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 BeagleBone Black SRM 对照复位值与保留位。（本表 R05-002-linux-tools-porting-wifi）
- 版本边界：R05-002-linux-tools-porting-wifi 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 Linux pinmux/设备树/工具 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 Linux pinmux/设备树/工具 的 Wi-Fi/802.11 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 nl80211 控制接口（iw dev） 的目标接口与 other-sbc→linux-tools 差异（R05-002-linux-tools-porting-wifi）。
- 步骤 2（控制器/寄存器/接口）：把源侧 /sys/class/ieee80211 改写为目标侧 /sys/class/ieee80211，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-002-linux-tools-porting-wifi）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 rfkill unblock wifi 改写为目标侧 rfkill unblock wifi，重写连接/收发/重试/TLS 证书与 WPA3-SAE 握手失败（AP 模式/驱动不支持 SAE 或密码错误） 的错误恢复（R05-002-linux-tools-porting-wifi）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nmcli device wifi list` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-002-linux-tools-porting-wifi）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 Linux pinmux/设备树/工具 版本、实测数据与遗留差异（R05-002-linux-tools-porting-wifi）。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（Raspberry Pi pinctrl/raspi-utils）：围绕「Wi-Fi 配网（SoftAP/BLE/按键）」在 nl80211 控制接口（iw dev） 上搭建最小测试，记录 `ethtool --version` 的输出，并复核 `/proc/net/wireless` 的读回值。
- 任务 B：以 信道干扰/吞吐低（同频 AP 多、天线净空或带宽设置） 作交叉排查，对照 `/sys/class/net/wlan0` 与 `调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1）` 排查电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「wpa_supplicant: No such device（固件缺失/驱动未绑定/设备未识别）」边界场景，按本表定位步骤排查并用 `ip -V` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Raspberry Pi pinctrl/raspi-utils｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：Wi-Fi/802.11（交叉八类）｜R05-002｜本篇 R05-002-linux-tools-porting-wifi｜核验人/日期：______。

```bash
# R05-002 复核命令单 | Linux pinmux/设备树/工具 | Raspberry Pi pinctrl/raspi-utils
# 主题: Wi-Fi 配网（SoftAP/BLE/按键） | 域: Wi-Fi/802.11 | 焦点: nl80211 控制接口（iw dev）
nft --version
iperf3 --version
resolvectl --version
nmcli device wifi list
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | USB 802.15.4 协调器（wpan0，otbr-agent）；板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗） | /sys/class/ieee80211 / USB 以太网/4G 网卡接口（eth0/wwan0，按驱动与 ModemManager） 的复用、电平与天线净空核对 | R05-002-P044 |
| 寄存器/接口与配置值（示例） | nl80211 控制接口（iw dev） / dmesg 驱动/固件日志 | 示例位域/配置值 0x59；按 BeagleBone Black SRM 读回 | R05-002-R925 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 87 ms；超时示例 1635 ms；速率档位示例 1950 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T757 |
| 保护/恢复与错误项 | 错误示例：wpa_supplicant: Could not read interface wlan0 flags（接口未起/驱动未加载）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E707 |
| 复核命令与证据 | `ip -V` | Raspberry Pi pinctrl/raspi-utils；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C565 |

- 本页核对顺序：USB 802.15.4 协调器（wpan0，otbr-agent） → nl80211 控制接口（iw dev） → wpa_supplicant: Could not read interface wlan0 flags（接口未起/驱动未加载） → `ip -V`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-linux-tools-porting-wifi-5696；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USB 以太网/4G 网卡接口（eth0/wwan0，按驱动与 ModemManager）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | USB BLE 适配器接口（hci0，BlueZ 支持） | /sys/kernel/debug/ieee80211（按内核配置） | iw reg set | No DHCPOFFERS received（热点无 DHCP/信道或关联失败） | `iw --version` | R05-002-linux-tools-porting-wifi-S1-7661 |
| 快照 2（Wi-Fi/802.11） | USB 以太网/4G 网卡接口（eth0/wwan0，按驱动与 ModemManager） | /proc/net/wireless | nmcli device wifi list | iw reg get 显示 00（未设置法规域，5 GHz 信道受限） | `bluetoothctl --version` | R05-002-linux-tools-porting-wifi-S2-0388 |
| 快照 3（Wi-Fi/802.11） | USB 802.15.4 协调器（wpan0，otbr-agent） | /sys/class/net/wlan0 | nmcli connection up | Temporary failure in name resolution（DNS 未配置/代理） | `ethtool --version` | R05-002-linux-tools-porting-wifi-S3-0256 |
| 快照 4（Wi-Fi/802.11） | USB/串口 LoRa 网关（/dev/ttyUSB0，ChirpStack/AT 模组） | /sys/class/ieee80211 | ip link set wlan0 up | WPA3-SAE 握手失败（AP 模式/驱动不支持 SAE 或密码错误） | `tcpdump --version` | R05-002-linux-tools-porting-wifi-S4-0682 |
| 快照 5（Wi-Fi/802.11） | 板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗） | /etc/wpa_supplicant/wpa_supplicant.conf | dhcpcd wlan0 / dhclient | 信道干扰/吞吐低（同频 AP 多、天线净空或带宽配置） | `ip -V` | R05-002-linux-tools-porting-wifi-S5-5183 |
| 快照 6（Wi-Fi/802.11） | 3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力核对） | /etc/NetworkManager/system-connections/ | rfkill unblock wifi | wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容） | `openssl version` | R05-002-linux-tools-porting-wifi-S6-8440 |
| 快照 7（Wi-Fi/802.11） | 调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1） | nl80211 控制接口（iw dev） | sudo tcpdump -i wlan0 | wlan0: CTRL-EVENT-DISCONNECTED reason=3（AP 踢线/信号弱） | `nft --version` | R05-002-linux-tools-porting-wifi-S7-9374 |
| 快照 8（Wi-Fi/802.11） | USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） | rfkill 开关与 /dev/rfkill | wpa_supplicant | rfkill: WLAN soft blocked（rfkill list 显示 blocked） | `iperf3 --version` | R05-002-linux-tools-porting-wifi-S8-7764 |
| 快照 9（Wi-Fi/802.11） | USB BLE 适配器接口（hci0，BlueZ 支持） | dmesg 驱动/固件日志 | wpa_cli | wpa_supplicant: Could not read interface wlan0 flags（接口未起/驱动未加载） | `resolvectl --version` | R05-002-linux-tools-porting-wifi-S9-9696 |
| 快照 10（Wi-Fi/802.11） | USB 以太网/4G 网卡接口（eth0/wwan0，按驱动与 ModemManager） | /sys/kernel/debug/ieee80211（按内核配置） | iw dev | wpa_supplicant: No such device（固件缺失/驱动未绑定/设备未识别） | `nmcli device wifi list` | R05-002-linux-tools-porting-wifi-S10-0528 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-4483 CH=5 RSSI=-66dBm 0xFD65` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V630 |
| V2 | `SSID=r05-1375 CH=10 RSSI=-71dBm 0x786A` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V486 |
| V3 | `SSID=r05-5716 CH=4 RSSI=-71dBm 0x1B7E` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V814 |
| V4 | `SSID=r05-9051 CH=4 RSSI=-44dBm 0xC903` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V734 |
| V5 | `SSID=r05-8351 CH=10 RSSI=-79dBm 0x0594` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V820 |
| V6 | `SSID=r05-9864 CH=1 RSSI=-35dBm 0x571A` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V404 |
| V7 | `SSID=r05-3224 CH=1 RSSI=-54dBm 0x54EA` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V419 |
| V8 | `SSID=r05-9920 CH=9 RSSI=-84dBm 0x5BD9` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V887 |
| V9 | `SSID=r05-7734 CH=6 RSSI=-83dBm 0xA419` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V602 |
| V10 | `SSID=r05-7824 CH=5 RSSI=-38dBm 0x1988` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V908 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）

- 口径说明（R05-002-linux-tools-porting-wifi）：适用 Raspberry Pi pinctrl/raspi-utils，主题「Wi-Fi 配网（SoftAP/BLE/按键）」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-linux-tools-porting-003.md)
- [上一轮同类速查表 R04](./r04-linux-tools-porting-002.md)
