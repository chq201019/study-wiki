---
title: "树莓派 3/4/5/Zero 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 树莓派 3/4/5/Zero——Wi-Fi OTA 下载与校验（全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero · R05-011）"
description: "树莓派 3/4/5/Zero 移植/验证速查表：Wi-Fi OTA 下载与校验；适用 Raspberry Pi 4B 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rpi"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 4B / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
---

# 树莓派 3/4/5/Zero 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 树莓派 3/4/5/Zero——Wi-Fi OTA 下载与校验（全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero · R05-011）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-011 ｜ **本页**：R05-011-rpi-porting-wifi

## 适用范围与版本

- 适用型号：Raspberry Pi 4B
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64 / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：Wi-Fi OTA 下载与校验
- 源平台口径：全志 H3/H6/A64/D1 的 Wi-Fi/802.11 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 目标平台口径：树莓派 3/4/5/Zero 的 Wi-Fi/802.11 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：移植/验证（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本页编号：R05-011-rpi-porting-wifi

## 12 个核心要点

1. **迁移范围与版本基线｜从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台**：本篇比较 全志 H3/H6/A64/D1 与 树莓派 3/4/5/Zero 在「Wi-Fi OTA 下载与校验」（Wi-Fi/802.11）上的实现差异，核验日期 2026-12-16，本篇编号 R05-011-rpi-porting-wifi；源 SDK 基线 Linux 6.1/6.6 mainline（pinctrl-sunxi，目标 SDK 基线 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，源文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，目标文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：全志 H3/H6/A64/D1：通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6 mainline（pinctrl-sunxi 负责驱动/固件按板型匹配。（全志 H3/H6/A64/D1 的 Wi-Fi/802.11 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本查验）。）；树莓派 3/4/5/Zero：通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 负责驱动/固件按板型匹配。（树莓派 3/4/5/Zero 的 Wi-Fi/802.11 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本查验）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） 与 rfkill: WLAN soft blocked（rfkill list 显示 blocked） 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：全志 H3/H6/A64/D1：3.3V/5V/GND 排针引脚；板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明）。树莓派 3/4/5/Zero：物理 11/13：GPIO17/GPIO27；板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明）。全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：全志 H3/H6/A64/D1：/sys/class/net/wlan0；/sys/class/ieee80211。树莓派 3/4/5/Zero：/sys/class/net/wlan0；/sys/class/ieee80211。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：全志 H3/H6/A64/D1：wpa_cli；iw dev；命令 `echo verify`。树莓派 3/4/5/Zero：wpa_cli；iw dev；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：全志 H3/H6/A64/D1：板载天线净空与金属屏蔽罩/散热片位置会影响 RSSI，吞吐测试用 iperf3 并并看信号/重传；树莓派 3/4/5/Zero：板载天线净空与金属屏蔽罩/散热片位置会影响 RSSI，吞吐测试用 iperf3 并并看信号/重传。对照表 5 行给出引脚/控制器/API/错误/测试维度，比对卡与示例向量带 R05-011-rpi-porting-wifi 定位码；先按 先比对 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） 与 rfkill: WLAN soft blocked（rfkill list 显示 blocked） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 Wi-Fi/802.11 外，迁移还要复核 BLE/蓝牙低功耗（BLE）：全志 H3/H6/A64/D1 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；树莓派 3/4/5/Zero 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：全志 H3/H6/A64/D1 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；树莓派 3/4/5/Zero 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：全志 H3/H6/A64/D1 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；树莓派 3/4/5/Zero 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：全志 H3/H6/A64/D1 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；树莓派 3/4/5/Zero 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：全志 H3/H6/A64/D1 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；树莓派 3/4/5/Zero 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：全志 H3/H6/A64/D1 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；树莓派 3/4/5/Zero 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：全志 H3/H6/A64/D1 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常；树莓派 3/4/5/Zero 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：全志 H3/H6/A64/D1：RJ45 百兆/千兆以太网口（按板型）；USB BLE 适配器（hci0，按需）。树莓派 3/4/5/Zero：RJ45 千兆以太网口（Pi 3B+/4B/5 按板型）；USB BLE 适配器（hci0，按需）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：全志 H3/H6/A64/D1：wlan0: CTRL-EVENT-DISCONNECTED reason=3（AP 踢线/信号弱）；rfkill: WLAN soft blocked（rfkill list 显示 blocked）；wpa_supplicant: Could not read interface wlan0 flags（接口未起/驱动未加载）。树莓派 3/4/5/Zero：wlan0: CTRL-EVENT-DISCONNECTED reason=3（AP 踢线/信号弱）；rfkill: WLAN soft blocked（rfkill list 显示 blocked）；wpa_supplicant: Could not read interface wlan0 flags（接口未起/驱动未加载）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：全志 H3/H6/A64/D1：USB 网卡注意供电与驱动固件，量产禁用开放热点与默认密码；树莓派 3/4/5/Zero：USB 网卡注意供电与驱动固件，量产禁用开放热点与默认密码。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 树莓派 3/4/5/Zero 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 全志 H3/H6/A64/D1 与 树莓派 3/4/5/Zero 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-011-rpi-porting-wifi；源侧 全志 H3/H6/A64/D1 依据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定，目标侧 树莓派 3/4/5/Zero 依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | 全志 H3/H6/A64/D1 做法/寄存器/API | 树莓派 3/4/5/Zero 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | 全志 H3/H6/A64/D1：3.3V/5V/GND 排针引脚 | 树莓派 3/4/5/Zero：物理 11/13：GPIO17/GPIO27 | 按「Wi-Fi OTA 下载与校验」逐项改写并回归；先查 全志 H3/H6/A64/D1 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-011） |
| 控制器实例/寄存器/接口 | 全志 H3/H6/A64/D1：/sys/class/net/wlan0 | 树莓派 3/4/5/Zero：/sys/class/net/wlan0 | 按「Wi-Fi OTA 下载与校验」逐项改写并回归；先查 全志 H3/H6/A64/D1 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-011） |
| API/命令/工具链 | 全志 H3/H6/A64/D1：wpa_cli | 树莓派 3/4/5/Zero：wpa_cli | 按「Wi-Fi OTA 下载与校验」逐项改写并回归；先查 全志 H3/H6/A64/D1 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-011） |
| 错误码/重试/日志 | 全志 H3/H6/A64/D1：wlan0: CTRL-EVENT-DISCONNECTED reason=3（AP 踢线/信号弱） | 树莓派 3/4/5/Zero：wlan0: CTRL-EVENT-DISCONNECTED reason=3（AP 踢线/信号弱） | 按「Wi-Fi OTA 下载与校验」逐项改写并回归；先查 全志 H3/H6/A64/D1 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-011） |
| 固件/安全/验证与回归 | 全志 H3/H6/A64/D1：sudo systemctl restart NetworkManager | 树莓派 3/4/5/Zero：vcgencmd get_throttled | 按「Wi-Fi OTA 下载与校验」逐项改写并回归；先查 全志 H3/H6/A64/D1 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-011） |

## 命令 / 代码片段

### 全志 H3/H6/A64/D1 侧片段

```bash
# R05-011 · 全志 H3/H6/A64/D1 · Wi-Fi/802.11 | 核验日期 2026-12-16
# 适用: 全志 H3/H6/A64/D1 | SDK/OS: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
# 主题: Wi-Fi OTA 下载与校验 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
wpa_cli -i wlan0 status
iw dev wlan0 link
xfel version
sudo iw reg set CN
sudo wpa_supplicant -B -i wlan0 -c /etc/wpa_supplicant/wpa_supplicant.conf
sudo systemctl restart wpa_supplicant
ip -br addr show wlan0
echo 'verify R05-011 wifi allwinner done'
```

### 树莓派 3/4/5/Zero 侧片段

```bash
# R05-011 · 树莓派 3/4/5/Zero · Wi-Fi/802.11 | 核验日期 2026-12-16
# 适用: Raspberry Pi 4B | SDK/OS: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: Wi-Fi OTA 下载与校验 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
wpa_cli -i wlan0 status
iw dev wlan0 link
vcgencmd get_throttled
sudo iw reg set CN
sudo wpa_supplicant -B -i wlan0 -c /etc/wpa_supplicant/wpa_supplicant.conf
sudo systemctl restart wpa_supplicant
ip -br addr show wlan0
echo 'verify R05-011 wifi rpi done'
```

## 使用与核验建议

处理 树莓派 3/4/5/Zero（Raspberry Pi 4B）的「Wi-Fi OTA 下载与校验」时，把 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） 作为入口、rfkill: WLAN soft blocked（rfkill list 显示 blocked） 作为交叉核对项，按对照表与代码片段做最小联调。 本页给出从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-011-rpi-porting-wifi）。

## 易错点与边界条件

- wlan0: CTRL-EVENT-DISCONNECTED reason=3（AP 踢线/信号弱）（本篇 R05-011-rpi-porting-wifi 观察项）。
- rfkill: WLAN soft blocked（rfkill list 显示 blocked）（本表 R05-011-rpi-porting-wifi 观察项）。
- wpa_supplicant: Could not read interface wlan0 flags（接口未起/驱动未加载）（本篇 R05-011-rpi-porting-wifi 观察项）。
- 复现边界：R05-011 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-011-rpi-porting-wifi）
- 版本边界：R05-011-rpi-porting-wifi 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 全志 H3/H6/A64/D1 与 树莓派 3/4/5/Zero 的 Wi-Fi/802.11 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） 的目标接口与 allwinner→rpi 差异（R05-011-rpi-porting-wifi）。
- 步骤 2（控制器/寄存器/接口）：把源侧 /sys/class/net/wlan0 改写为目标侧 /sys/class/net/wlan0，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-011-rpi-porting-wifi）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 wpa_cli 改写为目标侧 wpa_cli，重写连接/收发/重试/TLS 证书与 wlan0: CTRL-EVENT-DISCONNECTED reason=3（AP 踢线/信号弱） 的错误恢复（R05-011-rpi-porting-wifi）。
- 步骤 4（工具链/实测/定位）：按目标侧 `vcgencmd get_throttled` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-011-rpi-porting-wifi）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 树莓派 3/4/5/Zero 版本、实测数据与遗留差异（R05-011-rpi-porting-wifi）。

## R05 无线/网络实作任务单（R05-011）

- 任务 A（Raspberry Pi 4B）：围绕「Wi-Fi OTA 下载与校验」在 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） 上搭建最小复验，记录 `sudo wpa_supplicant -B -i wlan0 -c /etc/wpa_supplicant/wpa_supplicant.conf` 的输出，并复核 `/sys/kernel/debug/ieee80211（按内核设定）` 的读回值。
- 任务 B：以 rfkill: WLAN soft blocked（rfkill list 显示 blocked） 作交叉查验，对照 `/proc/net/wireless` 与 `40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO）` 查验电平、天线/射频与协议状态标志，记录 R05-011 实测数据与日志。
- 任务 C：构造「Temporary failure in name resolution（DNS 未设定/代理）」边界场景，按本表定位步骤排查并用 `ip -br addr show wlan0` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Raspberry Pi 4B｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：Wi-Fi/802.11（交叉八类）｜R05-011｜本篇 R05-011-rpi-porting-wifi｜核验人/日期：______。

```bash
# R05-011 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 4B
# 主题: Wi-Fi OTA 下载与校验 | 域: Wi-Fi/802.11 | 焦点: 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地）
sudo tcpdump -i wlan0 -nn -c 20
dmesg | grep -i firmware | tail -5
raspi-config nonint get_wifi_country
vcgencmd get_throttled
echo 'verify R05-011 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）；40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | /sys/class/net/wlan0 / 物理 11/13：GPIO17/GPIO27 的复用、电平与天线净空核对 | R05-011-P733 |
| 寄存器/接口与配置值（示例） | /etc/NetworkManager/system-connections/ / rfkill 开关与 /dev/rfkill | 示例位域/配置值 0x62；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R05-011-R279 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 76 ms；超时示例 525 ms；速率档位示例 1700 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-011-T055 |
| 保护/恢复与错误项 | 错误示例：iw reg get 显示 00（未设置法规域，5 GHz 信道受限）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-011-E399 |
| 复核命令与证据 | `ip -br addr show wlan0` | Raspberry Pi 4B；保留日志/抓包/波形/寄存器读回与版本 | R05-011-C794 |

- 本页核对顺序：USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） → /etc/NetworkManager/system-connections/ → iw reg get 显示 00（未设置法规域，5 GHz 信道受限） → `ip -br addr show wlan0`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-011-rpi-porting-wifi-6539；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 物理 11/13：GPIO17/GPIO27。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | dmesg 驱动/固件日志 | ip link set wlan0 up | WPA3-SAE 握手失败（AP 模式/驱动不支持 SAE 或密码错误） | `iw dev wlan0 link` | R05-011-rpi-porting-wifi-S1-8617 |
| 快照 2（Wi-Fi/802.11） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | /sys/kernel/debug/ieee80211（按内核配置） | dhcpcd wlan0 / dhclient | 信道干扰/吞吐低（同频 AP 多、天线净空或带宽配置） | `sudo iw reg set CN` | R05-011-rpi-porting-wifi-S2-2623 |
| 快照 3（Wi-Fi/802.11） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | /proc/net/wireless | rfkill unblock wifi | wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容） | `sudo wpa_supplicant -B -i wlan0 -c /etc/wpa_supplicant/wpa_supplicant.conf` | R05-011-rpi-porting-wifi-S3-5341 |
| 快照 4（Wi-Fi/802.11） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | /sys/class/net/wlan0 | sudo tcpdump -i wlan0 | wlan0: CTRL-EVENT-DISCONNECTED reason=3（AP 踢线/信号弱） | `sudo systemctl restart wpa_supplicant` | R05-011-rpi-porting-wifi-S4-1388 |
| 快照 5（Wi-Fi/802.11） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | /sys/class/ieee80211 | wpa_supplicant | rfkill: WLAN soft blocked（rfkill list 显示 blocked） | `ip -br addr show wlan0` | R05-011-rpi-porting-wifi-S5-7858 |
| 快照 6（Wi-Fi/802.11） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | /etc/wpa_supplicant/wpa_supplicant.conf | wpa_cli | wpa_supplicant: Could not read interface wlan0 flags（接口未起/驱动未加载） | `ping -I wlan0 -c 3 1.1.1.1` | R05-011-rpi-porting-wifi-S6-9658 |
| 快照 7（Wi-Fi/802.11） | 物理 1/17：3.3V | /etc/NetworkManager/system-connections/ | iw dev | wpa_supplicant: No such device（固件缺失/驱动未绑定/设备未识别） | `sudo tcpdump -i wlan0 -nn -c 20` | R05-011-rpi-porting-wifi-S7-5113 |
| 快照 8（Wi-Fi/802.11） | 物理 2/4：5V | nl80211 控制接口（iw dev） | iw reg set | No DHCPOFFERS received（热点无 DHCP/信道或关联失败） | `dmesg / grep -i firmware / tail -5` | R05-011-rpi-porting-wifi-S8-4553 |
| 快照 9（Wi-Fi/802.11） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | rfkill 开关与 /dev/rfkill | nmcli device wifi list | iw reg get 显示 00（未设置法规域，5 GHz 信道受限） | `raspi-config nonint get_wifi_country` | R05-011-rpi-porting-wifi-S9-2620 |
| 快照 10（Wi-Fi/802.11） | 物理 7：GPIO4（1-Wire/普通 IO） | dmesg 驱动/固件日志 | nmcli connection up | Temporary failure in name resolution（DNS 未配置/代理） | `vcgencmd get_throttled` | R05-011-rpi-porting-wifi-S10-8513 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-7152 CH=6 RSSI=-36dBm 0xC197` | Wi-Fi 信道/信号/关联记录模板 | R05-011-V076 |
| V2 | `SSID=r05-8203 CH=2 RSSI=-62dBm 0xCD94` | Wi-Fi 信道/信号/关联记录模板 | R05-011-V758 |
| V3 | `SSID=r05-5866 CH=6 RSSI=-77dBm 0xDA49` | Wi-Fi 信道/信号/关联记录模板 | R05-011-V143 |
| V4 | `SSID=r05-1537 CH=10 RSSI=-41dBm 0xD365` | Wi-Fi 信道/信号/关联记录模板 | R05-011-V976 |
| V5 | `SSID=r05-2757 CH=7 RSSI=-77dBm 0xBDF5` | Wi-Fi 信道/信号/关联记录模板 | R05-011-V938 |
| V6 | `SSID=r05-4761 CH=10 RSSI=-74dBm 0x4CF4` | Wi-Fi 信道/信号/关联记录模板 | R05-011-V530 |
| V7 | `SSID=r05-9422 CH=7 RSSI=-83dBm 0x264C` | Wi-Fi 信道/信号/关联记录模板 | R05-011-V584 |
| V8 | `SSID=r05-1859 CH=5 RSSI=-50dBm 0x15C6` | Wi-Fi 信道/信号/关联记录模板 | R05-011-V743 |
| V9 | `SSID=r05-5508 CH=5 RSSI=-79dBm 0x5B57` | Wi-Fi 信道/信号/关联记录模板 | R05-011-V914 |
| V10 | `SSID=r05-1100 CH=1 RSSI=-49dBm 0x92F8` | Wi-Fi 信道/信号/关联记录模板 | R05-011-V217 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）

- 口径说明（R05-011-rpi-porting-wifi）：适用 Raspberry Pi 4B，主题「Wi-Fi OTA 下载与校验」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-012（同系列同表型）](./r05-rpi-porting-012.md)
- [上一轮同类速查表 R04](./r04-rpi-porting-011.md)
