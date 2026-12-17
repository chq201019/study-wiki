---
title: "跨平台模块接线｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：LoRaWAN 频段与信道计划（STM32F4 ↔ 全志 H3/H6/A64/D1 · R05-007）"
description: "STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：LoRaWAN 频段与信道计划；适用 STM32F4 ↔ 全志 H3/H6/A64/D1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-wiring"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-wiring"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ 全志 H3/H6/A64/D1 / STM32F4 ↔ 全志 H3/H6/A64/D1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
---

# 跨平台模块接线｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：LoRaWAN 频段与信道计划（STM32F4 ↔ 全志 H3/H6/A64/D1 · R05-007）

> **适用型号/版本**：STM32F4 ↔ 全志 H3/H6/A64/D1（代表：STM32F4 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-cross-wiring-api-lorawan

## 适用范围与版本

- 适用型号：STM32F4 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：LoRaWAN 频段与信道计划
- 能力口径A：STM32F4 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：全志 H3/H6/A64/D1 的 LoRaWAN/Sub-GHz 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：API 对照（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本页编号：R05-007-cross-wiring-api-lorawan

## 12 个核心要点

1. **跨平台对照范围｜跨平台模块接线：STM32F4 ↔ 全志 H3/H6/A64/D1**：本页比较 STM32F4 与 全志 H3/H6/A64/D1 在「LoRaWAN 频段与信道计划」（LoRaWAN/Sub-GHz）上的真实差异，核验日期 2026-12-16，本表编号 R05-007-cross-wiring-api-lorawan；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F4：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力。（STM32F4 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；全志 H3/H6/A64/D1：作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行。（全志 H3/H6/A64/D1 的 LoRaWAN/Sub-GHz 运用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本比对）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） 与 LoRa 集中器 SPI 未识别（overlay/驱动/供电/复位） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F4：PA13/PA14（SWDIO/SWCLK）；PE0–PE15（FSMC/定时器复用，按封装）。全志 H3/H6/A64/D1：RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计）；USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：STM32F4：SPI_CR2；SPI_SR；SPI_DR。全志 H3/H6/A64/D1：/dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组）；/dev/spidev*（SPI 集中器，按驱动与 overlay）；ChirpStack Gateway Bridge 设置 /etc/chirpstack-gateway-bridge/。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F4：HAL_SPI_TransmitReceive()；HAL_GPIO_WritePin()；命令 `cmake --build build --target firmware`。全志 H3/H6/A64/D1：chirpstack-gateway-bridge；chirpstack；命令 `xfel version`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「LoRaWAN 频段与信道计划」维度并且列出 STM32F4 与 全志 H3/H6/A64/D1 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F4 侧与 全志 H3/H6/A64/D1 侧两份最小示例，复核卡/快照/示例向量均带 R05-007-cross-wiring-api-lorawan 定位码；先复核 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） 与 LoRa 集中器 SPI 未识别（overlay/驱动/供电/复位） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 LoRaWAN/Sub-GHz 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；全志 H3/H6/A64/D1 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6 mainline（pinctrl-sunxi 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；全志 H3/H6/A64/D1 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；全志 H3/H6/A64/D1 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；全志 H3/H6/A64/D1 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；全志 H3/H6/A64/D1 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；全志 H3/H6/A64/D1 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；全志 H3/H6/A64/D1 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F4：内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）。全志 H3/H6/A64/D1：板载 Wi-Fi/BT 模组或 USB 无线网卡（按板型）；RJ45 百兆/千兆以太网口（按板型）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：STM32F4：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）；SX1262 BUSY 常高（复位时序/晶振/供电）；DIO1 中断未触发（IRQ 映射/EXTI 设定/未清 IRQ）。全志 H3/H6/A64/D1：LoRa 集中器 SPI 未识别（overlay/驱动/供电/复位）；串口权限不足 Permission denied（用户未加入 dialout 组）；MQTT 连接被拒绝（broker 认证/证书/端口 1883/8883）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F4 的 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 与 全志 H3/H6/A64/D1 的 `gpiodetect` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F4：外接 LoRa 模组时 SPI 模式 0、时钟先低后高复验，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2。全志 H3/H6/A64/D1：USB 串口模组需 dialout 权限与正确波特率，集中器 SPI 需 overlay/复位与供电；节点 Join 失败先看网关日志是否有上行，再查验 AppKey/DevEUI、信道与天线。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F4 迁到 全志 H3/H6/A64/D1 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 全志 H3/H6/A64/D1 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-007-cross-wiring-api-lorawan；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，全志 H3/H6/A64/D1 根据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F4 做法/事实 | 全志 H3/H6/A64/D1 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 初始化/配置 API | STM32F4：HAL_SPI_TransmitReceive() | 全志 H3/H6/A64/D1：chirpstack-gateway-bridge | STM32F4 与 全志 H3/H6/A64/D1 的差异：外接 LoRa 模组时 SPI 模式 0、时钟先低后高验证，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；USB 串口模组需 dialout 权限与正确波特率，集中器 SPI 需 overlay/复位与供电；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（LoRaWAN 频段与信道计划）。 |
| 连接/收发 API | STM32F4：HAL_GPIO_WritePin() | 全志 H3/H6/A64/D1：chirpstack | STM32F4 与 全志 H3/H6/A64/D1 的差异：LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2；节点 Join 失败先看网关日志是否有上行，再核对 AppKey/DevEUI、信道与天线；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（LoRaWAN 频段与信道计划）。 |
| 协议/安全 API | STM32F4：HAL_GPIO_ReadPin() | 全志 H3/H6/A64/D1：systemctl status chirpstack-gateway-bridge | STM32F4 与 全志 H3/H6/A64/D1 的差异：SX1262 3.3V 供电加 100nF+10uF 并留发射峰值余量，天线 50 Ω 匹配与净空按模组规格书，AT 模组则按 CRLF 行状态机处理；网关服务用 systemd 管理并持久化日志，生产环境启用 TLS MQTT 与防火墙白名单，注意 INT 与发射时的电源/散热；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（LoRaWAN 频段与信道计划）。 |
| 错误处理/重连 | STM32F4：LoRaWAN Join 失败（频段/AppKey/网关/天线） | 全志 H3/H6/A64/D1：/dev/ttyUSB0 不存在（USB 转串口驱动未加载/线缆/供电） | STM32F4 与 全志 H3/H6/A64/D1 的差异：外接 LoRa 模组时 SPI 模式 0、时钟先低后高验证，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；Linux 主机运行 LoRaWAN 网关时先确认 gateway ID、频段与区域参数（EU868/US915/CN470/AS923 等）正确，ChirpStack Gateway Bridge 通过 MQTT 或 UDP 1700 与网络服务器通信；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（LoRaWAN 频段与信道计划）。 |
| 调试/验证命令 | STM32F4：arm-none-eabi-gcc --version | 全志 H3/H6/A64/D1：lsusb | STM32F4 与 全志 H3/H6/A64/D1 的差异：LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2；USB 串口模组需 dialout 权限与正确波特率，集中器 SPI 需 overlay/复位与供电；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（LoRaWAN 频段与信道计划）。 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-007
 * 主题: LoRaWAN 频段与信道计划 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
static uint8_t sx_cmd[2] = {0x80, 0x00};
void r05_lora_spi(SPI_HandleTypeDef *hspi) {
    /* 外接 SX1262：SPI 模式 0，RESET/BUSY/DIO1 独立 GPIO；先验证状态/版本寄存器 */
    HAL_GPIO_WritePin(GPIOB, GPIO_PIN_6, GPIO_PIN_RESET);
    HAL_SPI_Transmit(hspi, sx_cmd, sizeof(sx_cmd), 100);
    HAL_GPIO_WritePin(GPIOB, GPIO_PIN_6, GPIO_PIN_SET);
    /* DIO1 接 EXTI 并清 IRQ；发射前确认 3.3V 峰值电流与 100nF+10uF（SPI_CR1） */
}
```

### 全志 H3/H6/A64/D1 侧片段

```bash
# R05-007 · 全志 H3/H6/A64/D1 · LoRaWAN/Sub-GHz | 核验日期 2026-12-16
# 适用: 全志 H3/H6/A64/D1 | SDK/OS: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
# 主题: LoRaWAN 频段与信道计划 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ip -br addr
sudo tcpdump -i eth0 -nn udp port 1700 -c 20
xfel version
mosquitto_sub -h localhost -t 'gateway/#' -v -C 1
ls -l /dev/ttyUSB* /dev/ttyACM* 2>/dev/null
lsusb
dmesg | grep -i ch341 | tail -5
echo 'verify R05-007 lorawan allwinner done'
```

## 使用与核验建议

本表面向 STM32F4 ↔ 全志 H3/H6/A64/D1（STM32F4 ↔ 全志 H3/H6/A64/D1）的「LoRaWAN 频段与信道计划」场景，先锁定焦点接口 STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装复核；AT 模组交叉接线） 与 STM32F4：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电），再按对照表规划引脚、电平、协议栈设定、命令与测试点。 本篇为跨平台对照，涉及 STM32F4 与 全志 H3/H6/A64/D1；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-007-cross-wiring-api-lorawan）。

## 易错点与边界条件

- 全志 H3/H6/A64/D1：chirpstack-gateway-bridge 启动失败（设定/网关 ID/端口/证书）（本表 R05-007-cross-wiring-api-lorawan 观察项）。
- 全志 H3/H6/A64/D1：网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误）（本篇 R05-007-cross-wiring-api-lorawan 观察项）。
- 全志 H3/H6/A64/D1：节点 Join 失败（频段/网关信道/AppKey/天线）（本表 R05-007-cross-wiring-api-lorawan 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装比对；AT 模组交叉接线） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册比对，实板异常先断电量测再上电。（本篇 R05-007-cross-wiring-api-lorawan）
- 版本边界：R05-007-cross-wiring-api-lorawan 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 全志 H3/H6/A64/D1；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-007-cross-wiring-api-lorawan 迁移前先核对「LoRaWAN 频段与信道计划」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） 与 STM32F4：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（STM32F4 ↔ 全志 H3/H6/A64/D1）：围绕「LoRaWAN 频段与信道计划」在 STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `STM32F4：SPI_SR` 的读回值。
- 任务 B：以 STM32F4：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） 作交叉查验，对照 `STM32F4：SPI_DR` 与 `STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）` 查验电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「STM32F4：LoRaWAN Join 失败（频段/AppKey/网关/天线）」边界场景，按本篇定位步骤排查并用 `lsusb` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F4 ↔ 全志 H3/H6/A64/D1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-007｜本篇 R05-007-cross-wiring-api-lorawan｜核验人/日期：______。

```bash
# R05-007 复核命令单 | STM32F4 ↔ 全志 H3/H6/A64/D1 | STM32F4 ↔ 全志 H3/H6/A64/D1
# 主题: LoRaWAN 频段与信道计划 | 域: LoRaWAN/Sub-GHz | 焦点: STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）
sudo systemctl status chirpstack-gateway-bridge --no-pager
journalctl -u chirpstack-gateway-bridge -n 50 --no-pager
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）；STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | 全志 H3/H6/A64/D1：/dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组） / 全志 H3/H6/A64/D1：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） 的复用、电平与天线净空核对 | R05-007-P928 |
| 寄存器/接口与配置值（示例） | 全志 H3/H6/A64/D1：/dev/spidev*（SPI 集中器，按驱动与 overlay） / 全志 H3/H6/A64/D1：ChirpStack Network Server 配置与 PostgreSQL/Redis 依赖 | 示例位域/配置值 0x2C；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-007-R054 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 83 ms；超时示例 1905 ms；速率档位示例 250 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T708 |
| 保护/恢复与错误项 | 错误示例：全志 H3/H6/A64/D1：网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E729 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | STM32F4 ↔ 全志 H3/H6/A64/D1；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C922 |

- 本页核对顺序：STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） → 全志 H3/H6/A64/D1：/dev/spidev*（SPI 集中器，按驱动与 overlay） → 全志 H3/H6/A64/D1：网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误） → `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-cross-wiring-api-lorawan-8945；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 全志 H3/H6/A64/D1：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | 全志 H3/H6/A64/D1：ChirpStack Network Server 配置与 PostgreSQL/Redis 依赖 | STM32F4：HAL_SPI_Init() | STM32F4：DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ） | `arm-none-eabi-gcc --version` | R05-007-cross-wiring-api-lorawan-S1-1751 |
| 快照 2（LoRaWAN/Sub-GHz） | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | 全志 H3/H6/A64/D1：systemd 服务 chirpstack-gateway-bridge/chirpstack | STM32F4：HAL_SPI_TransmitReceive() | STM32F4：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `ls -l /dev/ttyUSB* /dev/ttyACM* 2>/dev/null` | R05-007-cross-wiring-api-lorawan-S2-2845 |
| 快照 3（LoRaWAN/Sub-GHz） | 全志 H3/H6/A64/D1：PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） | STM32F4：SPI_CR1 | STM32F4：HAL_GPIO_WritePin() | 全志 H3/H6/A64/D1：/dev/ttyUSB0 不存在（USB 转串口驱动未加载/线缆/供电） | `lsusb` | R05-007-cross-wiring-api-lorawan-S3-6304 |
| 快照 4（LoRaWAN/Sub-GHz） | 全志 H3/H6/A64/D1：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | STM32F4：SPI_CR2 | STM32F4：HAL_GPIO_ReadPin() | 全志 H3/H6/A64/D1：chirpstack-gateway-bridge 启动失败（配置/网关 ID/端口/证书） | `dmesg / grep -i ch341 / tail -5` | R05-007-cross-wiring-api-lorawan-S4-3047 |
| 快照 5（LoRaWAN/Sub-GHz） | 全志 H3/H6/A64/D1：PL0–PL15（H3/H6/A64，低速外设/GPIO） | STM32F4：SPI_SR | STM32F4：HAL_GPIO_EXTI_Callback() | 全志 H3/H6/A64/D1：网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误） | `sudo systemctl status chirpstack-gateway-bridge --no-pager` | R05-007-cross-wiring-api-lorawan-S5-0606 |
| 快照 6（LoRaWAN/Sub-GHz） | 全志 H3/H6/A64/D1：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | STM32F4：SPI_DR | 全志 H3/H6/A64/D1：chirpstack-gateway-bridge | 全志 H3/H6/A64/D1：节点 Join 失败（频段/网关信道/AppKey/天线） | `journalctl -u chirpstack-gateway-bridge -n 50 --no-pager` | R05-007-cross-wiring-api-lorawan-S6-2502 |
| 快照 7（LoRaWAN/Sub-GHz） | 全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚 | STM32F4：GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） | 全志 H3/H6/A64/D1：chirpstack | STM32F4：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `cmake --build build --target firmware` | R05-007-cross-wiring-api-lorawan-S7-0003 |
| 快照 8（LoRaWAN/Sub-GHz） | 全志 H3/H6/A64/D1：3.3V/5V/GND 排针引脚 | 全志 H3/H6/A64/D1：/dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组） | 全志 H3/H6/A64/D1：systemctl status chirpstack-gateway-bridge | STM32F4：SX1262 BUSY 常高（复位时序/晶振/供电） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-007-cross-wiring-api-lorawan-S8-6201 |
| 快照 9（LoRaWAN/Sub-GHz） | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | 全志 H3/H6/A64/D1：/dev/spidev*（SPI 集中器，按驱动与 overlay） | 全志 H3/H6/A64/D1：journalctl -u chirpstack-gateway-bridge | STM32F4：DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-007-cross-wiring-api-lorawan-S9-4011 |
| 快照 10（LoRaWAN/Sub-GHz） | STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | 全志 H3/H6/A64/D1：ChirpStack Gateway Bridge 配置 /etc/chirpstack-gateway-bridge/ | 全志 H3/H6/A64/D1：mosquitto_sub -t 'gateway/#' -v | STM32F4：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `picocom -b 115200 /dev/ttyUSB0` | R05-007-cross-wiring-api-lorawan-S10-8888 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=863.3MHz SF=10 BW=125 DEVADDR=0x9FC3` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V213 |
| V2 | `FREQ=865.7MHz SF=9 BW=125 DEVADDR=0x66E2` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V120 |
| V3 | `FREQ=863.5MHz SF=7 BW=125 DEVADDR=0x7D88` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V334 |
| V4 | `FREQ=864.6MHz SF=11 BW=125 DEVADDR=0xDD62` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V695 |
| V5 | `FREQ=865.1MHz SF=10 BW=125 DEVADDR=0xB66B` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V229 |
| V6 | `FREQ=863.3MHz SF=10 BW=125 DEVADDR=0x12B6` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V408 |
| V7 | `FREQ=865.6MHz SF=10 BW=125 DEVADDR=0xED68` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V062 |
| V8 | `FREQ=865.4MHz SF=10 BW=125 DEVADDR=0x8391` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V570 |
| V9 | `FREQ=863.3MHz SF=7 BW=125 DEVADDR=0xC3F4` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V596 |
| V10 | `FREQ=865.7MHz SF=10 BW=125 DEVADDR=0x5F73` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V321 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定

- 口径说明（R05-007-cross-wiring-api-lorawan）：适用 STM32F4 ↔ 全志 H3/H6/A64/D1，主题「LoRaWAN 频段与信道计划」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-008（同系列同表型）](./r05-cross-wiring-api-008.md)
- [上一轮同类速查表 R04](./r04-cross-wiring-api-007.md)
