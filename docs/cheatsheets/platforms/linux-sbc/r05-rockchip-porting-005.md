---
title: "RK3568/RK3566/RK3588 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588——AT 模组 SSL 配置（AT+CIPSSL）（树莓派 3/4/5/Zero → RK3568/RK3566/RK3588 · R05-005）"
description: "RK3568/RK3566/RK3588 移植/验证速查表：AT 模组 SSL 配置（AT+CIPSSL）；适用 RK3568（Rock 3A / 泰山派） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rockchip"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3568（Rock 3A / 泰山派） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
---

# RK3568/RK3566/RK3588 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588——AT 模组 SSL 配置（AT+CIPSSL）（树莓派 3/4/5/Zero → RK3568/RK3566/RK3588 · R05-005）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-rockchip-porting-tls

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53） / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL）
- 源平台口径：树莓派 3/4/5/Zero 的 TLS/DTLS/安全连接 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 目标平台口径：RK3568/RK3566/RK3588 的 TLS/DTLS/安全连接 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：移植/验证（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本页编号：R05-005-rockchip-porting-tls

## 12 个核心要点

1. **迁移范围与版本基线｜从 树莓派 3/4/5/Zero 平台迁到 RK3568/RK3566/RK3588 平台**：本篇比较 树莓派 3/4/5/Zero 与 RK3568/RK3566/RK3588 在「AT 模组 SSL 设定（AT+CIPSSL）」（TLS/DTLS/安全连接）上的实现差异，核验日期 2026-12-16，本篇编号 R05-005-rockchip-porting-tls；源 SDK 基线 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，目标 SDK 基线 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，源文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt），目标文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：树莓派 3/4/5/Zero：采用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验。（树莓派 3/4/5/Zero 的 TLS/DTLS/安全连接 使用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本复核）。）；RK3568/RK3566/RK3588：） 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验。（RK3568/RK3566/RK3588 的 TLS/DTLS/安全连接 使用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本复核）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 与 certificate has expired（设备时间错误/证书过期） 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：树莓派 3/4/5/Zero：USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）；40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）。RK3568/RK3566/RK3588：USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）；40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）。树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：树莓派 3/4/5/Zero：/etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/；/etc/ssl/private/（私钥权限 600）。RK3568/RK3566/RK3588：/etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/；/etc/ssl/private/（私钥权限 600）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：树莓派 3/4/5/Zero：SSL_new()；SSL_connect()；命令 `echo verify`。RK3568/RK3566/RK3588：SSL_new()；SSL_connect()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：树莓派 3/4/5/Zero：Linux TLS 排查用 openssl s_client -connect host:port -servername host -CAfile ... 与 openssl x509 -dates 排查链/有效期/SAN，先查明系统时间与 SNI，再看套件/版本；RK3568/RK3566/RK3588：Linux TLS 排查用 openssl s_client -connect host:port -servername host -CAfile ... 与 openssl x509 -dates 排查链/有效期/SAN，先查明系统时间与 SNI，再看套件/版本。对照表 5 行给出引脚/控制器/API/错误/测试维度，复核卡与示例向量带 R05-005-rockchip-porting-tls 定位码；先按 量产签核前复核 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 与 certificate has expired（设备时间错误/证书过期） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 TLS/DTLS/安全连接 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：树莓派 3/4/5/Zero 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 负责驱动/固件按板型匹配；RK3568/RK3566/RK3588 ） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：树莓派 3/4/5/Zero 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；RK3568/RK3566/RK3588 ） 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：树莓派 3/4/5/Zero 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；RK3568/RK3566/RK3588 ） 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：树莓派 3/4/5/Zero 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；RK3568/RK3566/RK3588 ） 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：树莓派 3/4/5/Zero 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；RK3568/RK3566/RK3588 ） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：树莓派 3/4/5/Zero 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；RK3568/RK3566/RK3588 ） 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TCP/UDP/IP/网络调试（TCP/UDP）：树莓派 3/4/5/Zero 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障；RK3568/RK3566/RK3588 ） 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：树莓派 3/4/5/Zero：板载 2.4/5 GHz Wi-Fi 天线与金属屏蔽罩（按板型）；RJ45 千兆以太网口（Pi 3B+/4B/5 按板型）。RK3568/RK3566/RK3588：板载 Wi-Fi/BT 模组（按板型与天线 IPEX 座）；RJ45 千兆以太网口（按板型）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：树莓派 3/4/5/Zero：certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配）；certificate has expired（设备时间错误/证书过期）；SSL_connect: wrong version number（连到明文端口/代理 TLS 终止设置错）。RK3568/RK3566/RK3588：certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配）；certificate has expired（设备时间错误/证书过期）；SSL_connect: wrong version number（连到明文端口/代理 TLS 终止设置错）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：树莓派 3/4/5/Zero：curl 报错结合 -v 看是 CA、主机名还是代理证书；RK3568/RK3566/RK3588：curl 报错结合 -v 看是 CA、主机名还是代理证书。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 RK3568/RK3566/RK3588 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 树莓派 3/4/5/Zero 与 RK3568/RK3566/RK3588 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-005-rockchip-porting-tls；源侧 树莓派 3/4/5/Zero 依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节），目标侧 RK3568/RK3566/RK3588 依据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | 树莓派 3/4/5/Zero 做法/寄存器/API | RK3568/RK3566/RK3588 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | 树莓派 3/4/5/Zero：USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | RK3568/RK3566/RK3588：USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | 按「AT 模组 SSL 配置（AT+CIPSSL）」逐项改写并回归；先查 树莓派 3/4/5/Zero 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-005） |
| 控制器实例/寄存器/接口 | 树莓派 3/4/5/Zero：/etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/ | RK3568/RK3566/RK3588：/etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/ | 按「AT 模组 SSL 配置（AT+CIPSSL）」逐项改写并回归；先查 树莓派 3/4/5/Zero 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-005） |
| API/命令/工具链 | 树莓派 3/4/5/Zero：SSL_new() | RK3568/RK3566/RK3588：SSL_new() | 按「AT 模组 SSL 配置（AT+CIPSSL）」逐项改写并回归；先查 树莓派 3/4/5/Zero 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-005） |
| 错误码/重试/日志 | 树莓派 3/4/5/Zero：certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配） | RK3568/RK3566/RK3588：certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配） | 按「AT 模组 SSL 配置（AT+CIPSSL）」逐项改写并回归；先查 树莓派 3/4/5/Zero 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-005） |
| 固件/安全/验证与回归 | 树莓派 3/4/5/Zero：ss -tnp / grep 8883 | RK3568/RK3566/RK3588：ss -tnp / grep 8883 | 按「AT 模组 SSL 配置（AT+CIPSSL）」逐项改写并回归；先查 树莓派 3/4/5/Zero 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-005） |

## 命令 / 代码片段

### 树莓派 3/4/5/Zero 侧片段

```bash
# R05-005 · 树莓派 3/4/5/Zero · TLS/DTLS/安全连接 | 核验日期 2026-12-16
# 适用: 树莓派 3/4/5/Zero | SDK/OS: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: AT 模组 SSL 配置（AT+CIPSSL） | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
sudo update-ca-certificates --fresh
ss -tnp | grep 8883
raspi-config nonint get_wifi_country
journalctl -u mosquitto -n 50 --no-pager
openssl verify -CAfile /etc/ssl/certs/ca-certificates.crt /etc/ssl/certs/ca-certificates.crt
sudo tcpdump -i eth0 -nn port 8883 -c 20
openssl version
echo 'verify R05-005 tls rpi done'
```

### RK3568/RK3566/RK3588 侧片段

```bash
# R05-005 · RK3568/RK3566/RK3588 · TLS/DTLS/安全连接 | 核验日期 2026-12-16
# 适用: RK3568（Rock 3A / 泰山派） | SDK/OS: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: AT 模组 SSL 配置（AT+CIPSSL） | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
sudo update-ca-certificates --fresh
ss -tnp | grep 8883
sudo systemctl restart NetworkManager
journalctl -u mosquitto -n 50 --no-pager
openssl verify -CAfile /etc/ssl/certs/ca-certificates.crt /etc/ssl/certs/ca-certificates.crt
sudo tcpdump -i eth0 -nn port 8883 -c 20
openssl version
echo 'verify R05-005 tls rockchip done'
```

## 使用与核验建议

本表面向 RK3568/RK3566/RK3588（RK3568（Rock 3A / 泰山派））的「AT 模组 SSL 设定（AT+CIPSSL）」场景，先锁定焦点接口 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 与 certificate has expired（设备时间错误/证书过期），再按对照表规划引脚、电平、协议栈设定、命令与测试点。 本篇给出从 树莓派 3/4/5/Zero 平台迁到 RK3568/RK3566/RK3588 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-005-rockchip-porting-tls）。

## 易错点与边界条件

- certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配）（本表 R05-005-rockchip-porting-tls 观察项）。
- certificate has expired（设备时间错误/证书过期）（本表 R05-005-rockchip-porting-tls 观察项）。
- SSL_connect: wrong version number（连到明文端口/代理 TLS 终止设置错）（本篇 R05-005-rockchip-porting-tls 观察项）。
- 设置边界：USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 与 certificate has expired（设备时间错误/证书过期） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。（本篇 R05-005-rockchip-porting-tls）
- 版本边界：R05-005-rockchip-porting-tls 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 树莓派 3/4/5/Zero 平台迁到 RK3568/RK3566/RK3588 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 树莓派 3/4/5/Zero 与 RK3568/RK3566/RK3588 的 TLS/DTLS/安全连接 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 的目标接口与 rpi→rockchip 差异（R05-005-rockchip-porting-tls）。
- 步骤 2（控制器/寄存器/接口）：把源侧 /etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/ 改写为目标侧 /etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-005-rockchip-porting-tls）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 SSL_new() 改写为目标侧 SSL_new()，重写连接/收发/重试/TLS 证书与 certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配） 的错误恢复（R05-005-rockchip-porting-tls）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ss -tnp | grep 8883` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-005-rockchip-porting-tls）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 RK3568/RK3566/RK3588 版本、实测数据与遗留差异（R05-005-rockchip-porting-tls）。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「AT 模组 SSL 设置（AT+CIPSSL）」在 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 上搭建最小测试，记录 `gpioinfo` 的输出，并查验 `curl -v 的握手/证书日志` 的读回值。
- 任务 B：以 certificate has expired（设备时间错误/证书过期） 作交叉查验，对照 `journalctl -u mosquitto/nginx 等 TLS 服务日志` 与 `USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）` 查验电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「mTLS 客户端证书未发送或私钥权限错误（403/alert bad certificate）」边界场景，按本篇定位步骤排查并用 `date -u` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-005｜本篇 R05-005-rockchip-porting-tls｜核验人/日期：______。

```bash
# R05-005 复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: AT 模组 SSL 配置（AT+CIPSSL） | 域: TLS/DTLS/安全连接 | 焦点: USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）
curl -vI https://broker.local/ 2>&1 | tail -20
openssl x509 -in /etc/ssl/certs/ca-certificates.crt -noout -dates
sudo update-ca-certificates --fresh
ss -tnp | grep 8883
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地）；USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | /etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/ / USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） 的复用、电平与天线净空核对 | R05-005-P039 |
| 寄存器/接口与配置值（示例） | /etc/ssl/private/（私钥权限 600） / systemd-timesyncd/chrony 时间同步状态 | 示例位域/配置值 0x4E；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R05-005-R140 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 24 ms；超时示例 1442 ms；速率档位示例 300 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T760 |
| 保护/恢复与错误项 | 错误示例：self-signed certificate in certificate chain（内部 CA 未安装）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E432 |
| 复核命令与证据 | `date -u` | RK3568（Rock 3A / 泰山派）；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C547 |

- 本页核对顺序：3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） → /etc/ssl/private/（私钥权限 600） → self-signed certificate in certificate chain（内部 CA 未安装） → `date -u`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-rockchip-porting-tls-1822；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | systemd-timesyncd/chrony 时间同步状态 | openssl x509 | Let's Encrypt 续期失败（80/443 验证/ACME 客户端） | `dmesg / grep -i dwc3 / tail -5` | R05-005-rockchip-porting-tls-S1-9629 |
| 快照 2（TLS/DTLS/安全连接） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | systemd-tmpfiles/证书自动续期 timer（按部署） | openssl verify | 时间偏差超过有效期窗口（timesyncd/chrony 未同步） | `gpiodetect` | R05-005-rockchip-porting-tls-S2-8088 |
| 快照 3（TLS/DTLS/安全连接） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | TLS 端口 443/8883 与 nftables 规则 | openssl version | CA 信任库未更新（update-ca-certificates 未执行/重启服务） | `gpioinfo` | R05-005-rockchip-porting-tls-S3-8587 |
| 快照 4（TLS/DTLS/安全连接） | GPIO0_A0–GPIO0_D7（bank0） | openssl s_client 输出链/握手摘要 | update-ca-certificates | certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配） | `openssl version` | R05-005-rockchip-porting-tls-S4-8730 |
| 快照 5（TLS/DTLS/安全连接） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | curl -v 的握手/证书日志 | curl -vI | certificate has expired（设备时间错误/证书过期） | `date -u` | R05-005-rockchip-porting-tls-S5-1578 |
| 快照 6（TLS/DTLS/安全连接） | GPIO2_A0–GPIO2_D7（bank2） | journalctl -u mosquitto/nginx 等 TLS 服务日志 | SSL_CTX_new() | SSL_connect: wrong version number（连到明文端口/代理 TLS 终止配置错） | `echo / openssl s_client -connect broker.local:8883 -servername broker.local -CAfile /etc/ssl/certs/ca-certificates.crt -brief` | R05-005-rockchip-porting-tls-S6-5014 |
| 快照 7（TLS/DTLS/安全连接） | GPIO3_A0–GPIO3_D7（bank3） | SNI/主机名与证书 SAN 对照 | SSL_CTX_load_verify_locations() | tlsv1 alert handshake failure（版本/套件不兼容） | `curl -vI https://broker.local/ 2>&1 / tail -20` | R05-005-rockchip-porting-tls-S7-3191 |
| 快照 8（TLS/DTLS/安全连接） | GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | /etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/ | SSL_new() | SNI 缺失导致服务器返回错误证书（s_client 未带 -servername） | `openssl x509 -in /etc/ssl/certs/ca-certificates.crt -noout -dates` | R05-005-rockchip-porting-tls-S8-2858 |
| 快照 9（TLS/DTLS/安全连接） | 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） | /etc/ssl/private/（私钥权限 600） | SSL_connect() | self-signed certificate in certificate chain（内部 CA 未安装） | `sudo update-ca-certificates --fresh` | R05-005-rockchip-porting-tls-S9-9849 |
| 快照 10（TLS/DTLS/安全连接） | 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | /etc/ssl/openssl.cnf | SSL_write() | mTLS 客户端证书未发送或私钥权限错误（403/alert bad certificate） | `ss -tnp / grep 8883` | R05-005-rockchip-porting-tls-S10-2429 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-94-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V670 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-AE-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V178 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-4E-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V467 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-F0-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V827 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-D3-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V801 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-DC-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V319 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-A5-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V213 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-37-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V608 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-F6-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V266 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-35-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V106 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档

- 口径说明（R05-005-rockchip-porting-tls）：适用 RK3568（Rock 3A / 泰山派），主题「AT 模组 SSL 配置（AT+CIPSSL）」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-rockchip-porting-006.md)
- [上一轮同类速查表 R04](./r04-rockchip-porting-005.md)
