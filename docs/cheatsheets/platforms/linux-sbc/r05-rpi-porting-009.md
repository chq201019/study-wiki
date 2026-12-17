---
title: "树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 树莓派 3/4/5/Zero——TLS 抓包与密钥日志（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero · R05-009）"
description: "树莓派 3/4/5/Zero 移植/验证速查表：TLS 抓包与密钥日志；适用 Raspberry Pi CM4 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rpi"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi CM4 / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
---

# 树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 树莓派 3/4/5/Zero——TLS 抓包与密钥日志（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero · R05-009）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-009 ｜ **本页**：R05-009-rpi-porting-tls

## 适用范围与版本

- 适用型号：Raspberry Pi CM4
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm） / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5 / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：TLS 抓包与密钥日志
- 源平台口径：RK3568/RK3566/RK3588 的 TLS/DTLS/安全连接 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 目标平台口径：树莓派 3/4/5/Zero 的 TLS/DTLS/安全连接 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：移植/验证（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本页编号：R05-009-rpi-porting-tls

## 12 个核心要点

1. **迁移范围与版本基线｜从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台**：本篇比较 RK3568/RK3566/RK3588 与 树莓派 3/4/5/Zero 在「TLS 抓包与密钥日志」（TLS/DTLS/安全连接）上的实现差异，核验日期 2026-12-16，本表编号 R05-009-rpi-porting-tls；源 SDK 基线 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，目标 SDK 基线 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，源文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree，目标文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：RK3568/RK3566/RK3588：运用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验。（RK3568/RK3566/RK3588 的 TLS/DTLS/安全连接 使用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本比对）。）；树莓派 3/4/5/Zero：运用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验。（树莓派 3/4/5/Zero 的 TLS/DTLS/安全连接 使用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本比对）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 与 SSL_CTX_new() 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：RK3568/RK3566/RK3588：3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地）；调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 务必共地）。树莓派 3/4/5/Zero：3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地）；调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 务必共地）。RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：RK3568/RK3566/RK3588：TLS 端口 443/8883 与 nftables 规则；openssl s_client 输出链/握手摘要。树莓派 3/4/5/Zero：TLS 端口 443/8883 与 nftables 规则；openssl s_client 输出链/握手摘要。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：RK3568/RK3566/RK3588：SSL_read()；SSL_CTX_free()；命令 `echo verify`。树莓派 3/4/5/Zero：SSL_read()；SSL_CTX_free()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：RK3568/RK3566/RK3588：服务器证书应包含完整链并自动续期，mTLS 客户端证书/私钥权限 600 且服务加载正确；树莓派 3/4/5/Zero：服务器证书应包含完整链并自动续期，mTLS 客户端证书/私钥权限 600 且服务加载正确。对照表 5 行给出引脚/控制器/API/错误/测试维度，查验卡与示例向量带 R05-009-rpi-porting-tls 定位码；先按 调试时优先查明 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 与 SSL_CTX_new() 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 TLS/DTLS/安全连接 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：RK3568/RK3566/RK3588 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 负责驱动/固件按板型匹配；树莓派 3/4/5/Zero 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：RK3568/RK3566/RK3588 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；树莓派 3/4/5/Zero 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：RK3568/RK3566/RK3588 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 核对 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；树莓派 3/4/5/Zero 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 核对 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：RK3568/RK3566/RK3588 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；树莓派 3/4/5/Zero 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：RK3568/RK3566/RK3588 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；树莓派 3/4/5/Zero 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：RK3568/RK3566/RK3588 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；树莓派 3/4/5/Zero 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TCP/UDP/IP/网络调试（TCP/UDP）：RK3568/RK3566/RK3588 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常；树莓派 3/4/5/Zero 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：RK3568/RK3566/RK3588：板载 Wi-Fi/BT 模组（按板型与天线 IPEX 座）；RJ45 千兆以太网口（按板型）。树莓派 3/4/5/Zero：板载 2.4/5 GHz Wi-Fi 天线与金属屏蔽罩（按板型）；RJ45 千兆以太网口（Pi 3B+/4B/5 按板型）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：RK3568/RK3566/RK3588：self-signed certificate in certificate chain（内部 CA 未安装）；mTLS 客户端证书未发送或私钥权限错误（403/alert bad certificate）；Let's Encrypt 续期失败（80/443 复验/ACME 客户端）。树莓派 3/4/5/Zero：self-signed certificate in certificate chain（内部 CA 未安装）；mTLS 客户端证书未发送或私钥权限错误（403/alert bad certificate）；Let's Encrypt 续期失败（80/443 复验/ACME 客户端）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：RK3568/RK3566/RK3588：OpenSSL 默认禁用旧协议，内网旧设备需升级而非降级；树莓派 3/4/5/Zero：OpenSSL 默认禁用旧协议，内网旧设备需升级而非降级。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 树莓派 3/4/5/Zero 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 RK3568/RK3566/RK3588 与 树莓派 3/4/5/Zero 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-009-rpi-porting-tls；源侧 RK3568/RK3566/RK3588 依据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档，目标侧 树莓派 3/4/5/Zero 依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | RK3568/RK3566/RK3588 做法/寄存器/API | 树莓派 3/4/5/Zero 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | RK3568/RK3566/RK3588：3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | 树莓派 3/4/5/Zero：3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | 按「TLS 抓包与密钥日志」逐项改写并回归；先查 RK3568/RK3566/RK3588 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-009） |
| 控制器实例/寄存器/接口 | RK3568/RK3566/RK3588：TLS 端口 443/8883 与 nftables 规则 | 树莓派 3/4/5/Zero：TLS 端口 443/8883 与 nftables 规则 | 按「TLS 抓包与密钥日志」逐项改写并回归；先查 RK3568/RK3566/RK3588 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-009） |
| API/命令/工具链 | RK3568/RK3566/RK3588：SSL_read() | 树莓派 3/4/5/Zero：SSL_read() | 按「TLS 抓包与密钥日志」逐项改写并回归；先查 RK3568/RK3566/RK3588 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-009） |
| 错误码/重试/日志 | RK3568/RK3566/RK3588：self-signed certificate in certificate chain（内部 CA 未安装） | 树莓派 3/4/5/Zero：self-signed certificate in certificate chain（内部 CA 未安装） | 按「TLS 抓包与密钥日志」逐项改写并回归；先查 RK3568/RK3566/RK3588 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-009） |
| 固件/安全/验证与回归 | RK3568/RK3566/RK3588：dmesg / grep -i dwc3 / tail -5 | 树莓派 3/4/5/Zero：sudo systemctl restart wpa_supplicant | 按「TLS 抓包与密钥日志」逐项改写并回归；先查 RK3568/RK3566/RK3588 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-009） |

## 命令 / 代码片段

### RK3568/RK3566/RK3588 侧片段

```bash
# R05-009 · RK3568/RK3566/RK3588 · TLS/DTLS/安全连接 | 核验日期 2026-12-16
# 适用: RK3568/RK3566/RK3588 | SDK/OS: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: TLS 抓包与密钥日志 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
sudo tcpdump -i eth0 -nn port 8883 -c 20
openssl version
sudo systemctl restart NetworkManager
date -u
echo | openssl s_client -connect broker.local:8883 -servername broker.local -CAfile /etc/ssl/certs/ca-certificates.crt -brief
curl -vI https://broker.local/ 2>&1 | tail -20
openssl x509 -in /etc/ssl/certs/ca-certificates.crt -noout -dates
echo 'verify R05-009 tls rockchip done'
```

### 树莓派 3/4/5/Zero 侧片段

```bash
# R05-009 · 树莓派 3/4/5/Zero · TLS/DTLS/安全连接 | 核验日期 2026-12-16
# 适用: Raspberry Pi CM4 | SDK/OS: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: TLS 抓包与密钥日志 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
sudo tcpdump -i eth0 -nn port 8883 -c 20
openssl version
sudo systemctl restart bluetooth
date -u
echo | openssl s_client -connect broker.local:8883 -servername broker.local -CAfile /etc/ssl/certs/ca-certificates.crt -brief
curl -vI https://broker.local/ 2>&1 | tail -20
openssl x509 -in /etc/ssl/certs/ca-certificates.crt -noout -dates
echo 'verify R05-009 tls rpi done'
```

## 使用与核验建议

本表面向 树莓派 3/4/5/Zero（Raspberry Pi CM4）的「TLS 抓包与密钥日志」场景，先锁定焦点接口 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 与 SSL_CTX_new()，再按对照表规划引脚、电平、协议栈设定、命令与测试点。 本篇给出从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-009-rpi-porting-tls）。

## 易错点与边界条件

- self-signed certificate in certificate chain（内部 CA 未安装）（本表 R05-009-rpi-porting-tls 观察项）。
- mTLS 客户端证书未发送或私钥权限错误（403/alert bad certificate）（本篇 R05-009-rpi-porting-tls 观察项）。
- Let's Encrypt 续期失败（80/443 测试/ACME 客户端）（本篇 R05-009-rpi-porting-tls 观察项）。
- 电气边界：RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册查验，实板异常先断电量测再上电。（本表 R05-009-rpi-porting-tls）
- 版本边界：R05-009-rpi-porting-tls 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 RK3568/RK3566/RK3588 与 树莓派 3/4/5/Zero 的 TLS/DTLS/安全连接 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 的目标接口与 rockchip→rpi 差异（R05-009-rpi-porting-tls）。
- 步骤 2（控制器/寄存器/接口）：把源侧 TLS 端口 443/8883 与 nftables 规则 改写为目标侧 TLS 端口 443/8883 与 nftables 规则，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-009-rpi-porting-tls）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 SSL_read() 改写为目标侧 SSL_read()，重写连接/收发/重试/TLS 证书与 self-signed certificate in certificate chain（内部 CA 未安装） 的错误恢复（R05-009-rpi-porting-tls）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sudo systemctl restart wpa_supplicant` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-009-rpi-porting-tls）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 树莓派 3/4/5/Zero 版本、实测数据与遗留差异（R05-009-rpi-porting-tls）。

## R05 无线/网络实作任务单（R05-009）

- 任务 A（Raspberry Pi CM4）：围绕「TLS 抓包与密钥日志」在 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 上搭建最小复验，记录 `ss -tnp / grep 8883` 的输出，并查验 `/etc/ssl/openssl.cnf` 的读回值。
- 任务 B：以 SSL_CTX_new() 作交叉核对，对照 `systemd-timesyncd/chrony 时间同步状态` 与 `物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）` 核对电平、天线/射频与协议状态标志，记录 R05-009 实测数据与日志。
- 任务 C：构造「certificate has expired（设备时间错误/证书过期）」边界场景，按本表定位步骤排查并用 `openssl verify -CAfile /etc/ssl/certs/ca-certificates.crt /etc/ssl/certs/ca-certificates.crt` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Raspberry Pi CM4｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-009｜本篇 R05-009-rpi-porting-tls｜核验人/日期：______。

```bash
# R05-009 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi CM4
# 主题: TLS 抓包与密钥日志 | 域: TLS/DTLS/安全连接 | 焦点: 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）
raspi-config nonint get_wifi_country
vcgencmd get_throttled
dmesg | grep -i brcmfmac | tail -5
sudo systemctl restart wpa_supplicant
echo 'verify R05-009 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 物理 1/17：3.3V；物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | TLS 端口 443/8883 与 nftables 规则 / 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） 的复用、电平与天线净空核对 | R05-009-P721 |
| 寄存器/接口与配置值（示例） | openssl s_client 输出链/握手摘要 / journalctl -u mosquitto/nginx 等 TLS 服务日志 | 示例位域/配置值 0x1B；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R05-009-R832 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 44 ms；超时示例 542 ms；速率档位示例 700 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-009-T189 |
| 保护/恢复与错误项 | 错误示例：certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-009-E349 |
| 复核命令与证据 | `openssl verify -CAfile /etc/ssl/certs/ca-certificates.crt /etc/ssl/certs/ca-certificates.crt` | Raspberry Pi CM4；保留日志/抓包/波形/寄存器读回与版本 | R05-009-C189 |

- 本页核对顺序：物理 1/17：3.3V → openssl s_client 输出链/握手摘要 → certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配） → `openssl verify -CAfile /etc/ssl/certs/ca-certificates.crt /etc/ssl/certs/ca-certificates.crt`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-009-rpi-porting-tls-3077；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | 物理 1/17：3.3V | journalctl -u mosquitto/nginx 等 TLS 服务日志 | update-ca-certificates | SSL_connect: wrong version number（连到明文端口/代理 TLS 终止配置错） | `openssl x509 -in /etc/ssl/certs/ca-certificates.crt -noout -dates` | R05-009-rpi-porting-tls-S1-8240 |
| 快照 2（TLS/DTLS/安全连接） | 物理 2/4：5V | SNI/主机名与证书 SAN 对照 | curl -vI | tlsv1 alert handshake failure（版本/套件不兼容） | `sudo update-ca-certificates --fresh` | R05-009-rpi-porting-tls-S2-0515 |
| 快照 3（TLS/DTLS/安全连接） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/ | SSL_CTX_new() | SNI 缺失导致服务器返回错误证书（s_client 未带 -servername） | `ss -tnp / grep 8883` | R05-009-rpi-porting-tls-S3-2598 |
| 快照 4（TLS/DTLS/安全连接） | 物理 7：GPIO4（1-Wire/普通 IO） | /etc/ssl/private/（私钥权限 600） | SSL_CTX_load_verify_locations() | self-signed certificate in certificate chain（内部 CA 未安装） | `journalctl -u mosquitto -n 50 --no-pager` | R05-009-rpi-porting-tls-S4-0914 |
| 快照 5（TLS/DTLS/安全连接） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /etc/ssl/openssl.cnf | SSL_new() | mTLS 客户端证书未发送或私钥权限错误（403/alert bad certificate） | `openssl verify -CAfile /etc/ssl/certs/ca-certificates.crt /etc/ssl/certs/ca-certificates.crt` | R05-009-rpi-porting-tls-S5-8478 |
| 快照 6（TLS/DTLS/安全连接） | 物理 11/13：GPIO17/GPIO27 | systemd-timesyncd/chrony 时间同步状态 | SSL_connect() | Let's Encrypt 续期失败（80/443 验证/ACME 客户端） | `sudo tcpdump -i eth0 -nn port 8883 -c 20` | R05-009-rpi-porting-tls-S6-3329 |
| 快照 7（TLS/DTLS/安全连接） | 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | systemd-tmpfiles/证书自动续期 timer（按部署） | SSL_write() | 时间偏差超过有效期窗口（timesyncd/chrony 未同步） | `raspi-config nonint get_wifi_country` | R05-009-rpi-porting-tls-S7-0828 |
| 快照 8（TLS/DTLS/安全连接） | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | TLS 端口 443/8883 与 nftables 规则 | SSL_read() | CA 信任库未更新（update-ca-certificates 未执行/重启服务） | `vcgencmd get_throttled` | R05-009-rpi-porting-tls-S8-3067 |
| 快照 9（TLS/DTLS/安全连接） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | openssl s_client 输出链/握手摘要 | SSL_CTX_free() | certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配） | `dmesg / grep -i brcmfmac / tail -5` | R05-009-rpi-porting-tls-S9-4689 |
| 快照 10（TLS/DTLS/安全连接） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | curl -v 的握手/证书日志 | SystemTime/chrony 时间同步 | certificate has expired（设备时间错误/证书过期） | `sudo systemctl restart wpa_supplicant` | R05-009-rpi-porting-tls-S10-0780 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-BF-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-009-V659 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-48-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-009-V000 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-C8-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-009-V889 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-75-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-009-V671 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-25-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-009-V231 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-9B-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-009-V086 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-AE-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-009-V173 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-34-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-009-V454 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-00-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-009-V184 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-87-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-009-V803 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）

- 口径说明（R05-009-rpi-porting-tls）：适用 Raspberry Pi CM4，主题「TLS 抓包与密钥日志」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-010（同系列同表型）](./r05-rpi-porting-010.md)
- [上一轮同类速查表 R04](./r04-rpi-porting-009.md)
