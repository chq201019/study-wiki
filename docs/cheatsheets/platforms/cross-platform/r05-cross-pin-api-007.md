---
title: "跨平台引脚复用与电气｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：MQTT 主题设计与 QoS 选择（STM32F4 ↔ RK3568/RK3566/RK3588 · R05-007）"
description: "STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：MQTT 主题设计与 QoS 选择；适用 STM32F4 ↔ RK3568/RK3566/RK3588 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-pin"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-pin"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ RK3568/RK3566/RK3588 / STM32F4 ↔ RK3568/RK3566/RK3588 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
---

# 跨平台引脚复用与电气｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：MQTT 主题设计与 QoS 选择（STM32F4 ↔ RK3568/RK3566/RK3588 · R05-007）

> **适用型号/版本**：STM32F4 ↔ RK3568/RK3566/RK3588（代表：STM32F4 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-cross-pin-api-mqtt

## 适用范围与版本

- 适用型号：STM32F4 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：MQTT 主题设计与 QoS 选择
- 能力口径A：STM32F4 的 MQTT/HTTP/应用协议 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 能力口径B：RK3568/RK3566/RK3588 的 MQTT/HTTP/应用协议 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：API 对照（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本页编号：R05-007-cross-pin-api-mqtt

## 12 个核心要点

1. **跨平台对照范围｜跨平台引脚复用与电气：STM32F4 ↔ RK3568/RK3566/RK3588**：本篇比较 STM32F4 与 RK3568/RK3566/RK3588 在「MQTT 主题设计与 QoS 选择」（MQTT/HTTP/应用协议）上的真实差异，核验日期 2026-12-16，本表编号 R05-007-cross-pin-api-mqtt；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F4：在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载。（STM32F4 的 MQTT/HTTP/应用协议 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）；RK3568/RK3566/RK3588：在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883。（RK3568/RK3566/RK3588 的 MQTT/HTTP/应用协议 使用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本复核）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 mosquitto 服务启动失败（设置文件语法/权限/端口占用） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F4：LwIP netif/MQTT 会话缓冲（内存池设定）；eth0/板载 PHY 或 W5500 Socket 状态。RK3568/RK3566/RK3588：板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明）；RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：STM32F4：ETH_DMASR（收发状态与错误）；LwIP pbuf/memp/ TCP_SND_BUF 设置（menuconfig）；RCC_AHB1ENR（ETH/DMA 时钟）。RK3568/RK3566/RK3588：/etc/ssl/certs/ca-certificates.crt（CA 信任库）；systemd 服务 mosquitto 与 journald 日志；MQTT 端口 1883/8883 与 TLS 证书/私钥路径。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F4：MX_LWIP_Init()；tcpip_init()；命令 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`。RK3568/RK3566/RK3588：Client.subscribe()；Client.loop_forever()；命令 `mosquitto_sub -h broker.local -p 8883 --cafile /etc/ssl/certs/ca-certificates.crt -t 'dev/#' -C 1`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「MQTT 主题设计与 QoS 选择」维度并列出 STM32F4 与 RK3568/RK3566/RK3588 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F4 侧与 RK3568/RK3566/RK3588 侧两份最小示例，比对卡/快照/示例向量均带 R05-007-cross-pin-api-mqtt 定位码；设定前查验 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 mosquitto 服务启动失败（设定文件语法/权限/端口占用） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 MQTT/HTTP/应用协议 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；RK3568/RK3566/RK3588 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；RK3568/RK3566/RK3588 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；RK3568/RK3566/RK3588 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 核对 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；RK3568/RK3566/RK3588 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；RK3568/RK3566/RK3588 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；RK3568/RK3566/RK3588 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；RK3568/RK3566/RK3588 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F4：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。RK3568/RK3566/RK3588：RJ45 千兆以太网口（按板型）；USB BLE 适配器（hci0，按需）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：STM32F4：MQTT 连接超时（路由/防火墙/broker 端口）；MQTT CONNACK 0x05（认证/ACL 拒绝）；MQTT CONNACK 0x02（Client ID 非法）。RK3568/RK3566/RK3588：QoS1 消息重复（PUBACK 丢失/客户端重发）；mosquitto 服务启动失败（设定文件语法/权限/端口占用）；大 payload 被 broker 限制（message_size_limit/内存）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F4 的 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 与 RK3568/RK3566/RK3588 的 `sudo tcpdump -i eth0 -nn port 1883 -c 20` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F4：MQTT 客户端需处理 CONNACK、PUBACK、重连退避与 Keep Alive，主题层级用 +/# 通配符时校验权限；LwIP 内存池与 TCP_SND_BUF 决定吞吐和大包能力，TLS 会显著增加 RAM/栈占用。RK3568/RK3566/RK3588：排查先 ssh/本地连 broker 端口、看 CONNACK 返回码与 ACL/用户名密码，再查主题通配符与 QoS；MQTT over TLS 用 8883 与 CA 校验，Client ID 不能重复，遗嘱/Retain 用于离线状态与最后值。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F4 迁到 RK3568/RK3566/RK3588 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 RK3568/RK3566/RK3588 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-007-cross-pin-api-mqtt；STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，RK3568/RK3566/RK3588 依据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F4 做法/事实 | RK3568/RK3566/RK3588 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 初始化/配置 API | STM32F4：MX_LWIP_Init() | RK3568/RK3566/RK3588：Client.subscribe() | STM32F4 与 RK3568/RK3566/RK3588 的差异：MQTT 客户端需处理 CONNACK、PUBACK、重连退避与 Keep Alive，主题层级用 +/# 通配符时校验权限；排查先 ssh/本地连 broker 端口、看 CONNACK 返回码与 ACL/用户名密码，再查主题通配符与 QoS；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（MQTT 主题设计与 QoS 选择）。 |
| 连接/收发 API | STM32F4：tcpip_init() | RK3568/RK3566/RK3588：Client.loop_forever() | STM32F4 与 RK3568/RK3566/RK3588 的差异：LwIP 内存池与 TCP_SND_BUF 决定吞吐和大包能力，TLS 会显著增加 RAM/栈占用；MQTT over TLS 用 8883 与 CA 校验，Client ID 不能重复，遗嘱/Retain 用于离线状态与最后值；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（MQTT 主题设计与 QoS 选择）。 |
| 协议/安全 API | STM32F4：netif_add() | RK3568/RK3566/RK3588：mosquitto_pub | STM32F4 与 RK3568/RK3566/RK3588 的差异：按并发会话裁剪配置并复用连接；systemd 管理服务并轮转日志，防火墙只放行必要端口，生产禁用匿名访问；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（MQTT 主题设计与 QoS 选择）。 |
| 错误处理/重连 | STM32F4：lwIP ERR_MEM（pbuf/TCP 发送缓冲不足） | RK3568/RK3566/RK3588：mTLS 客户端证书未配置或私钥权限错误 | STM32F4 与 RK3568/RK3566/RK3588 的差异：内置 ETH 的 STM32 先完成 PHY 复位、REF_CLK 50 MHz、MDIO 读写与自协商，再初始化 LwIP netif 与 DHCP/静态 IP；Linux 上 MQTT 客户端与服务端都可本地运行：发布/订阅用 mosquitto_pub/sub 或 paho-mqtt，broker 用 mosquitto；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（MQTT 主题设计与 QoS 选择）。 |
| 调试/验证命令 | STM32F4：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | RK3568/RK3566/RK3588：curl -sS -o /dev/null -w '%&#123;http_code&#125;\n' https://broker.local/ | STM32F4 与 RK3568/RK3566/RK3588 的差异：MQTT 客户端需处理 CONNACK、PUBACK、重连退避与 Keep Alive，主题层级用 +/# 通配符时校验权限；排查先 ssh/本地连 broker 端口、看 CONNACK 返回码与 ACL/用户名密码，再查主题通配符与 QoS；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（MQTT 主题设计与 QoS 选择）。 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-007
 * 主题: MQTT 主题设计与 QoS 选择 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
/* LwIP + MQTT 客户端：先 DHCP/静态 IP 与 netif_set_up，再 mqtt_client_connect */
void r05_mqtt_lwip(void) {
    /* 按 CubeMX/LwIP 工程调用 MX_LWIP_Init()，确认 netif 已 UP 且 ARP/路由可达；
     * mqtt_client_new()/mqtt_client_connect()/mqtt_publish()/mqtt_subscribe()/mqtt_input()
     * CONNACK 与 Keep Alive/重连退避逐项处理；缓冲/描述符见 ETH_MACCR/ETH_DMABMR（ETH 系列） */
}
```

### RK3568/RK3566/RK3588 侧片段

```bash
# R05-007 · RK3568/RK3566/RK3588 · MQTT/HTTP/应用协议 | 核验日期 2026-12-16
# 适用: RK3568/RK3566/RK3588 | SDK/OS: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: MQTT 主题设计与 QoS 选择 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
journalctl -u mosquitto -n 50 --no-pager
ip route
dmesg | grep -i dwc3 | tail -5
ping -c 3 broker.local
mosquitto_sub -h broker.local -p 1883 -t 'dev/#' -v -C 1
mosquitto_pub -h broker.local -p 1883 -t dev/test -m hello -q 1
mosquitto_sub -h broker.local -p 8883 --cafile /etc/ssl/certs/ca-certificates.crt -t 'dev/#' -C 1
echo 'verify R05-007 mqtt rockchip done'
```

## 使用与核验建议

处理 STM32F4 ↔ RK3568/RK3566/RK3588（STM32F4 ↔ RK3568/RK3566/RK3588）的「MQTT 主题设计与 QoS 选择」时，把 RK3568/RK3566/RK3588：/etc/mosquitto/mosquitto.conf（broker 或客户端设定，按角色） 作为入口、STM32F4：MQTT 连接超时（路由/防火墙/broker 端口） 作为交叉查验项，按对照表与代码片段做最小联调。 本页为跨平台对照，涉及 STM32F4 与 RK3568/RK3566/RK3588；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-007-cross-pin-api-mqtt）。

## 易错点与边界条件

- STM32F4：MQTT CONNACK 0x05（认证/ACL 拒绝）（本表 R05-007-cross-pin-api-mqtt 观察项）。
- STM32F4：MQTT CONNACK 0x02（Client ID 非法）（本篇 R05-007-cross-pin-api-mqtt 观察项）。
- RK3568/RK3566/RK3588：mosquitto_pub: Connection refused（broker 未启动/端口/防火墙）（本表 R05-007-cross-pin-api-mqtt 观察项）。
- 设置边界：RK3568/RK3566/RK3588：/etc/mosquitto/mosquitto.conf（broker 或客户端设置，按角色） 与 STM32F4：MQTT 连接超时（路由/防火墙/broker 端口） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本篇 R05-007-cross-pin-api-mqtt）
- 版本边界：R05-007-cross-pin-api-mqtt 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 RK3568/RK3566/RK3588；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-007-cross-pin-api-mqtt 迁移前先核对「MQTT 主题设计与 QoS 选择」涉及的 MQTT/HTTP/应用协议 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 RK3568/RK3566/RK3588：/etc/mosquitto/mosquitto.conf（broker 或客户端配置，按角色） 与 STM32F4：MQTT 连接超时（路由/防火墙/broker 端口）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（STM32F4 ↔ RK3568/RK3566/RK3588）：围绕「MQTT 主题设计与 QoS 选择」在 RK3568/RK3566/RK3588：/etc/mosquitto/mosquitto.conf（broker 或客户端设定，按角色） 上搭建最小测试，记录 `mosquitto_sub -h broker.local -p 1883 -t 'dev/#' -v -C 1` 的输出，并复核 `STM32F4：LwIP pbuf/memp/ TCP_SND_BUF 设定（menuconfig）` 的读回值。
- 任务 B：以 STM32F4：MQTT 连接超时（路由/防火墙/broker 端口） 作交叉核对，对照 `STM32F4：RCC_AHB1ENR（ETH/DMA 时钟）` 与 `STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）` 核对电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「STM32F4：DHCP 超时未获 IP（netif 未 start/网线或 PHY Link Down）」边界场景，按本表定位步骤排查并用 `mosquitto_sub -h broker.local -p 8883 --cafile /etc/ssl/certs/ca-certificates.crt -t 'dev/#' -C 1` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F4 ↔ RK3568/RK3566/RK3588｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-007｜本表 R05-007-cross-pin-api-mqtt｜核验人/日期：______。

```bash
# R05-007 复核命令单 | STM32F4 ↔ RK3568/RK3566/RK3588 | STM32F4 ↔ RK3568/RK3566/RK3588
# 主题: MQTT 主题设计与 QoS 选择 | 域: MQTT/HTTP/应用协议 | 焦点: RK3568/RK3566/RK3588：/etc/mosquitto/mosquitto.conf（broker 或客户端配置，按角色）
ss -tnp | grep 1883
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）；STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | RK3568/RK3566/RK3588：/etc/ssl/certs/ca-certificates.crt（CA 信任库） / RK3568/RK3566/RK3588：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 的复用、电平与天线净空核对 | R05-007-P326 |
| 寄存器/接口与配置值（示例） | RK3568/RK3566/RK3588：systemd 服务 mosquitto 与 journald 日志 / RK3568/RK3566/RK3588：systemd-tmpfiles/持久化会话（按 broker 配置） | 示例位域/配置值 0x29；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-007-R784 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 99 ms；超时示例 213 ms；速率档位示例 1250 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T355 |
| 保护/恢复与错误项 | 错误示例：STM32F4：MQTT CONNACK 0x02（Client ID 非法）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E594 |
| 复核命令与证据 | `picocom -b 115200 /dev/ttyUSB0` | STM32F4 ↔ RK3568/RK3566/RK3588；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C058 |

- 本页核对顺序：STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） → RK3568/RK3566/RK3588：systemd 服务 mosquitto 与 journald 日志 → STM32F4：MQTT CONNACK 0x02（Client ID 非法） → `picocom -b 115200 /dev/ttyUSB0`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-cross-pin-api-mqtt-6123；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 RK3568/RK3566/RK3588：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | RK3568/RK3566/RK3588：systemd-tmpfiles/持久化会话（按 broker 配置） | STM32F4：tcpip_init() | RK3568/RK3566/RK3588：TLS 证书校验失败（CA/时间/主机名/SNI） | `mosquitto_sub -h broker.local -p 1883 -t 'dev/#' -v -C 1` | R05-007-cross-pin-api-mqtt-S1-1155 |
| 快照 2（MQTT/HTTP/应用协议） | RK3568/RK3566/RK3588：GPIO0_A0–GPIO0_D7（bank0） | STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列） | STM32F4：netif_add() | STM32F4：DHCP 超时未获 IP（netif 未 start/网线或 PHY Link Down） | `mosquitto_pub -h broker.local -p 1883 -t dev/test -m hello -q 1` | R05-007-cross-pin-api-mqtt-S2-7153 |
| 快照 3（MQTT/HTTP/应用协议） | RK3568/RK3566/RK3588：GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | STM32F4：ETH_DMATDLAR/ETH_DMARDLAR（TX/RX 描述符） | STM32F4：ethernetif_init() | STM32F4：MQTT 连接超时（路由/防火墙/broker 端口） | `mosquitto_sub -h broker.local -p 8883 --cafile /etc/ssl/certs/ca-certificates.crt -t 'dev/#' -C 1` | R05-007-cross-pin-api-mqtt-S3-9628 |
| 快照 4（MQTT/HTTP/应用协议） | RK3568/RK3566/RK3588：GPIO2_A0–GPIO2_D7（bank2） | STM32F4：ETH_DMASR（收发状态与错误） | STM32F4：netif_set_up() | STM32F4：MQTT CONNACK 0x05（认证/ACL 拒绝） | `sudo tcpdump -i eth0 -nn port 1883 -c 20` | R05-007-cross-pin-api-mqtt-S4-9450 |
| 快照 5（MQTT/HTTP/应用协议） | RK3568/RK3566/RK3588：GPIO3_A0–GPIO3_D7（bank3） | STM32F4：LwIP pbuf/memp/ TCP_SND_BUF 配置（menuconfig） | RK3568/RK3566/RK3588：mosquitto_pub | STM32F4：MQTT CONNACK 0x02（Client ID 非法） | `ss -tnp / grep 1883` | R05-007-cross-pin-api-mqtt-S5-0052 |
| 快照 6（MQTT/HTTP/应用协议） | RK3568/RK3566/RK3588：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | STM32F4：RCC_AHB1ENR（ETH/DMA 时钟） | RK3568/RK3566/RK3588：mosquitto_sub | RK3568/RK3566/RK3588：mosquitto_pub: Connection refused（broker 未启动/端口/防火墙） | `cmake --build build --target firmware` | R05-007-cross-pin-api-mqtt-S6-4729 |
| 快照 7（MQTT/HTTP/应用协议） | RK3568/RK3566/RK3588：板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） | RK3568/RK3566/RK3588：/etc/mosquitto/mosquitto.conf（broker 或客户端配置，按角色） | RK3568/RK3566/RK3588：mosquitto_new() | RK3568/RK3566/RK3588：MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-007-cross-pin-api-mqtt-S7-6615 |
| 快照 8（MQTT/HTTP/应用协议） | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | RK3568/RK3566/RK3588：/etc/ssl/certs/ca-certificates.crt（CA 信任库） | RK3568/RK3566/RK3588：mosquitto_connect() | RK3568/RK3566/RK3588：MQTT CONNACK 0x02（Client ID 被拒绝） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-007-cross-pin-api-mqtt-S8-2684 |
| 快照 9（MQTT/HTTP/应用协议） | STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | RK3568/RK3566/RK3588：systemd 服务 mosquitto 与 journald 日志 | RK3568/RK3566/RK3588：mosquitto_publish() | RK3568/RK3566/RK3588：TLS 证书校验失败（CA/时间/主机名/SNI） | `picocom -b 115200 /dev/ttyUSB0` | R05-007-cross-pin-api-mqtt-S9-4112 |
| 快照 10（MQTT/HTTP/应用协议） | STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | RK3568/RK3566/RK3588：MQTT 端口 1883/8883 与 TLS 证书/私钥路径 | STM32F4：MX_LWIP_Init() | STM32F4：DHCP 超时未获 IP（netif 未 start/网线或 PHY Link Down） | `arm-none-eabi-gcc --version` | R05-007-cross-pin-api-mqtt-S10-3554 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-785 TOPIC=dev/C9/telemetry QOS=1 KEEPALIVE=88s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-007-V067 |
| V2 | `CLIENT_ID=r05-733 TOPIC=dev/C3/telemetry QOS=2 KEEPALIVE=103s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-007-V309 |
| V3 | `CLIENT_ID=r05-608 TOPIC=dev/BE/telemetry QOS=1 KEEPALIVE=56s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-007-V836 |
| V4 | `CLIENT_ID=r05-983 TOPIC=dev/E4/telemetry QOS=2 KEEPALIVE=76s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-007-V556 |
| V5 | `CLIENT_ID=r05-936 TOPIC=dev/80/telemetry QOS=1 KEEPALIVE=117s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-007-V233 |
| V6 | `CLIENT_ID=r05-686 TOPIC=dev/AD/telemetry QOS=2 KEEPALIVE=37s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-007-V583 |
| V7 | `CLIENT_ID=r05-187 TOPIC=dev/D7/telemetry QOS=1 KEEPALIVE=108s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-007-V343 |
| V8 | `CLIENT_ID=r05-827 TOPIC=dev/44/telemetry QOS=2 KEEPALIVE=74s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-007-V675 |
| V9 | `CLIENT_ID=r05-178 TOPIC=dev/48/telemetry QOS=1 KEEPALIVE=97s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-007-V432 |
| V10 | `CLIENT_ID=r05-594 TOPIC=dev/A7/telemetry QOS=2 KEEPALIVE=60s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-007-V802 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档

- 口径说明（R05-007-cross-pin-api-mqtt）：适用 STM32F4 ↔ RK3568/RK3566/RK3588，主题「MQTT 主题设计与 QoS 选择」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-008（同系列同表型）](./r05-cross-pin-api-008.md)
- [上一轮同类速查表 R04](./r04-cross-pin-api-007.md)
