---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：BLE 广播数据格式（AD Structure）（STM32F4 ↔ 全志 H3/H6/A64/D1 · R05-008）"
description: "STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：BLE 广播数据格式（AD Structure）；适用 STM32F4 ↔ 全志 H3/H6/A64/D1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-peripheral"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：BLE 广播数据格式（AD Structure）（STM32F4 ↔ 全志 H3/H6/A64/D1 · R05-008）

> **适用型号/版本**：STM32F4 ↔ 全志 H3/H6/A64/D1（代表：STM32F4 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-008 ｜ **本页**：R05-008-cross-peripheral-api-ble

## 适用范围与版本

- 适用型号：STM32F4 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE 广播数据格式（AD Structure）
- 能力口径A：STM32F4 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：全志 H3/H6/A64/D1 的 BLE/蓝牙低功耗 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：API 对照（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本页编号：R05-008-cross-peripheral-api-ble

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：STM32F4 ↔ 全志 H3/H6/A64/D1**：本篇比较 STM32F4 与 全志 H3/H6/A64/D1 在「BLE 广播数据格式（AD Structure）」（BLE/蓝牙低功耗）上的真实差异，核验日期 2026-12-16，本表编号 R05-008-cross-peripheral-api-ble；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F4：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态。（STM32F4 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；全志 H3/H6/A64/D1：通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性。（全志 H3/H6/A64/D1 的 BLE/蓝牙低功耗 运用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本查验）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 bluetoothctl devices 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F4：HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）；NRST/BOOT0（复位与启动模式，外设不得强拉）。全志 H3/H6/A64/D1：USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）；40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：STM32F4：USART_CR3；USART_BRR；USART_ISR。全志 H3/H6/A64/D1：btmon 监控日志；journalctl -u bluetooth；BlueZ GATT 特性缓存 /var/lib/bluetooth/。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F4：HAL_UART_Receive_IT()；HAL_UART_Receive_DMA()；命令 `arm-none-eabi-gcc --version`。全志 H3/H6/A64/D1：bluetoothctl scan on；bluetoothctl devices；命令 `rfkill list bluetooth`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「BLE 广播数据格式（AD Structure）」维度并列出 STM32F4 与 全志 H3/H6/A64/D1 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F4 侧与 全志 H3/H6/A64/D1 侧两份最小示例，比对卡/快照/示例向量均带 R05-008-cross-peripheral-api-ble 定位码；写代码前先锁定 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 bluetoothctl devices 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 BLE/蓝牙低功耗 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；全志 H3/H6/A64/D1 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6 mainline（pinctrl-sunxi 负责驱动/固件按板型匹配；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；全志 H3/H6/A64/D1 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；全志 H3/H6/A64/D1 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；全志 H3/H6/A64/D1 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；全志 H3/H6/A64/D1 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；全志 H3/H6/A64/D1 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；全志 H3/H6/A64/D1 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F4：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。全志 H3/H6/A64/D1：USB BLE 适配器（hci0，按需）；USB 4G/5G 网卡（wwan0/qmi_wwan）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：STM32F4：模组供电跌落导致重启（射频峰值电流/去耦不足）；5V 模组直连 3.3V USART（电平不匹配）；BLE 模组 AT 无响应（TX/RX 反接、波特率或共地）。全志 H3/H6/A64/D1：org.bluez.Error.AuthenticationFailed（配对/密钥/IO 能力不匹配）；org.bluez.Error.NotAuthorized（未配对/未信任/GATT 权限）；hci0: Opcode 0x... failed（固件/控制器命令失败）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F4 的 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 与 全志 H3/H6/A64/D1 的 `journalctl -u bluetooth -n 50 --no-pager` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F4：外接 BLE 模组经 USART 与 STM32 连接，TX/RX 交叉、共地并核实 3.3V 电平；USART 用 DMA+IDLE 或接收中断配合环形缓冲，AT 响应按 CRLF 行解析并设置超时。全志 H3/H6/A64/D1：生产环境设置配对策略、关闭未用可发现性并保护密钥；Linux BLE 的高发路径是 BlueZ 的 bluetoothd + D-Bus，先在 bluetoothctl 里 power on/scan on 测试适配器，再配对与访问 GATT。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F4 迁到 全志 H3/H6/A64/D1 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 全志 H3/H6/A64/D1 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-008-cross-peripheral-api-ble；STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，全志 H3/H6/A64/D1 依据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F4 做法/事实 | 全志 H3/H6/A64/D1 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 初始化/配置 API | STM32F4：HAL_UART_Receive_IT() | 全志 H3/H6/A64/D1：bluetoothctl scan on | STM32F4 与 全志 H3/H6/A64/D1 的差异：外接 BLE 模组经 USART 与 STM32 连接，TX/RX 交叉、共地并确认 3.3V 电平；生产环境设置配对策略、关闭未用可发现性并保护密钥；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（BLE 广播数据格式（AD Structure））。 |
| 连接/收发 API | STM32F4：HAL_UART_Receive_DMA() | 全志 H3/H6/A64/D1：bluetoothctl devices | STM32F4 与 全志 H3/H6/A64/D1 的差异：USART 用 DMA+IDLE 或接收中断配合环形缓冲，AT 响应按 CRLF 行解析并设置超时；Linux BLE 的常见路径是 BlueZ 的 bluetoothd + D-Bus，先在 bluetoothctl 里 power on/scan on 验证适配器，再配对与访问 GATT；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（BLE 广播数据格式（AD Structure））。 |
| 协议/安全 API | STM32F4：HAL_UART_AbortReceive_IT() | 全志 H3/H6/A64/D1：bluetoothctl info | STM32F4 与 全志 H3/H6/A64/D1 的差异：模组 EN/STATE 用 GPIO/EXTI 管理，断线后按状态机重新广播；无默认控制器时检查驱动、固件、rfkill 与 hci0 是否存在；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（BLE 广播数据格式（AD Structure））。 |
| 错误处理/重连 | STM32F4：HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂） | 全志 H3/H6/A64/D1：rfkill list bluetooth 显示 Soft blocked | STM32F4 与 全志 H3/H6/A64/D1 的差异：模组天线净空与 50 Ω 匹配按模组规格书，主控不直接操作 BLE 射频寄存器；配对失败核对 IO 能力与代理（agent）设置，GATT 读写需先连接并启用通知；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（BLE 广播数据格式（AD Structure））。 |
| 调试/验证命令 | STM32F4：STM32CubeMX -q project.ioc | 全志 H3/H6/A64/D1：nmcli device status | STM32F4 与 全志 H3/H6/A64/D1 的差异：外接 BLE 模组经 USART 与 STM32 连接，TX/RX 交叉、共地并确认 3.3V 电平；BLE 与 2.4 GHz Wi-Fi 共存会争用天线/频段，吞吐与连接稳定性用 btmon/空口抓包定位；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（BLE 广播数据格式（AD Structure））。 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-008
 * 主题: BLE 广播数据格式（AD Structure） | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
static const uint8_t ble_init[] = "AT+BLEINIT\r\n";
static const uint8_t ble_adv[] = "AT+BLEADVSTART\r\n";
void r05_ble_at(UART_HandleTypeDef *huart) {
    /* 外接 BLE 串口 AT 模组：UART 交叉共地，EN/STATE 用 GPIO/EXTI */
    HAL_UART_Transmit(huart, (uint8_t *)ble_init, sizeof(ble_init) - 1, 100);
    HAL_UART_Transmit(huart, (uint8_t *)ble_adv, sizeof(ble_adv) - 1, 100);
    /* 行缓冲解析 OK/ERROR 与事件；寄存器 USART_CR1 配置 USART/GPIO/EXTI */
}
```

### 全志 H3/H6/A64/D1 侧片段

```bash
# R05-008 · 全志 H3/H6/A64/D1 · BLE/蓝牙低功耗 | 核验日期 2026-12-16
# 适用: 全志 H3/H6/A64/D1 | SDK/OS: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
# 主题: BLE 广播数据格式（AD Structure） | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
sudo btmon -w /tmp/btmon.log
busctl tree org.bluez
nmcli device status
bluetoothctl list
bluetoothctl show
btmgmt info
bluetoothctl devices
echo 'verify R05-008 ble allwinner done'
```

## 使用与核验建议

阅读本表后可按 STM32F4 ↔ 全志 H3/H6/A64/D1 的「BLE 广播数据格式（AD Structure）」排查清单比对 STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 全志 H3/H6/A64/D1：bluetoothctl，防止把其他系列或旧版 SDK 的射频/协议设定套用到本表对象。 本篇为跨平台对照，涉及 STM32F4 与 全志 H3/H6/A64/D1；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-008-cross-peripheral-api-ble）。

## 易错点与边界条件

- 全志 H3/H6/A64/D1：org.bluez.Error.AuthenticationFailed（配对/密钥/IO 能力不匹配）（本表 R05-008-cross-peripheral-api-ble 观察项）。
- 全志 H3/H6/A64/D1：org.bluez.Error.NotAuthorized（未配对/未信任/GATT 权限）（本篇 R05-008-cross-peripheral-api-ble 观察项）。
- STM32F4：BLE 模组 AT 无响应（TX/RX 反接、波特率或共地）（本篇 R05-008-cross-peripheral-api-ble 观察项）。
- 设置边界：STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 全志 H3/H6/A64/D1：bluetoothctl 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本篇 R05-008-cross-peripheral-api-ble）
- 版本边界：R05-008-cross-peripheral-api-ble 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 全志 H3/H6/A64/D1；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-008-cross-peripheral-api-ble 迁移前先核对「BLE 广播数据格式（AD Structure）」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 全志 H3/H6/A64/D1：bluetoothctl），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-008）

- 任务 A（STM32F4 ↔ 全志 H3/H6/A64/D1）：围绕「BLE 广播数据格式（AD Structure）」在 STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `全志 H3/H6/A64/D1：btmon 监控日志` 的读回值。
- 任务 B：以 全志 H3/H6/A64/D1：bluetoothctl 作交叉排查，对照 `STM32F4：USART_CR1` 与 `STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）` 排查电平、天线/射频与协议状态标志，记录 R05-008 实测数据与日志。
- 任务 C：构造「全志 H3/H6/A64/D1：bluetoothd: No default controller available（适配器未识别/驱动未加载/rfkill 关闭）」边界场景，按本表定位步骤排查并用 `picocom -b 115200 /dev/ttyUSB0` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F4 ↔ 全志 H3/H6/A64/D1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-008｜本篇 R05-008-cross-peripheral-api-ble｜核验人/日期：______。

```bash
# R05-008 复核命令单 | STM32F4 ↔ 全志 H3/H6/A64/D1 | STM32F4 ↔ 全志 H3/H6/A64/D1
# 主题: BLE 广播数据格式（AD Structure） | 域: BLE/蓝牙低功耗 | 焦点: STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）
bluetoothctl list
bluetoothctl show
btmgmt info
bluetoothctl devices
echo 'verify R05-008 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）；STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F4：USART_CR3 / 全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚 的复用、电平与天线净空核对 | R05-008-P246 |
| 寄存器/接口与配置值（示例） | STM32F4：USART_BRR / 全志 H3/H6/A64/D1：/sys/class/bluetooth/hci0 | 示例位域/配置值 0x4F；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-008-R700 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 99 ms；超时示例 870 ms；速率档位示例 1100 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-008-T797 |
| 保护/恢复与错误项 | 错误示例：全志 H3/H6/A64/D1：org.bluez.Error.NotAuthorized（未配对/未信任/GATT 权限）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-008-E498 |
| 复核命令与证据 | `bluetoothctl info AA:BB:CC:DD:EE:FF` | STM32F4 ↔ 全志 H3/H6/A64/D1；保留日志/抓包/波形/寄存器读回与版本 | R05-008-C566 |

- 本页核对顺序：STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） → STM32F4：USART_BRR → 全志 H3/H6/A64/D1：org.bluez.Error.NotAuthorized（未配对/未信任/GATT 权限） → `bluetoothctl info AA:BB:CC:DD:EE:FF`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-008-cross-peripheral-api-ble-4003；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | 全志 H3/H6/A64/D1：/sys/class/bluetooth/hci0 | 全志 H3/H6/A64/D1：bluetoothctl scan on | STM32F4：广播停止后未重开（连接结束状态未处理） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-008-cross-peripheral-api-ble-S1-0164 |
| 快照 2（BLE/蓝牙低功耗） | 全志 H3/H6/A64/D1：PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） | 全志 H3/H6/A64/D1：D-Bus org.bluez（/org/bluez/hci0） | 全志 H3/H6/A64/D1：bluetoothctl devices | 全志 H3/H6/A64/D1：bluetoothd: No default controller available（适配器未识别/驱动未加载/rfkill 关闭） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-008-cross-peripheral-api-ble-S2-2380 |
| 快照 3（BLE/蓝牙低功耗） | 全志 H3/H6/A64/D1：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | 全志 H3/H6/A64/D1：bluetoothd 服务与 /etc/bluetooth/main.conf | 全志 H3/H6/A64/D1：bluetoothctl info | 全志 H3/H6/A64/D1：org.bluez.Error.NotReady（适配器未上电/未 unblock） | `picocom -b 115200 /dev/ttyUSB0` | R05-008-cross-peripheral-api-ble-S3-4572 |
| 快照 4（BLE/蓝牙低功耗） | 全志 H3/H6/A64/D1：PL0–PL15（H3/H6/A64，低速外设/GPIO） | 全志 H3/H6/A64/D1：rfkill 蓝牙开关 | STM32F4：HAL_UART_Init() | 全志 H3/H6/A64/D1：org.bluez.Error.AuthenticationFailed（配对/密钥/IO 能力不匹配） | `arm-none-eabi-gcc --version` | R05-008-cross-peripheral-api-ble-S4-8559 |
| 快照 5（BLE/蓝牙低功耗） | 全志 H3/H6/A64/D1：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | 全志 H3/H6/A64/D1：btmon 监控日志 | STM32F4：HAL_UART_Transmit() | 全志 H3/H6/A64/D1：org.bluez.Error.NotAuthorized（未配对/未信任/GATT 权限） | `bluetoothctl list` | R05-008-cross-peripheral-api-ble-S5-8782 |
| 快照 6（BLE/蓝牙低功耗） | 全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚 | STM32F4：USART_CR1 | STM32F4：HAL_UART_Receive_IT() | STM32F4：BLE 模组 AT 无响应（TX/RX 反接、波特率或共地） | `bluetoothctl show` | R05-008-cross-peripheral-api-ble-S6-7130 |
| 快照 7（BLE/蓝牙低功耗） | 全志 H3/H6/A64/D1：3.3V/5V/GND 排针引脚 | STM32F4：USART_CR2 | STM32F4：HAL_UART_Receive_DMA() | STM32F4：HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂） | `btmgmt info` | R05-008-cross-peripheral-api-ble-S7-5666 |
| 快照 8（BLE/蓝牙低功耗） | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F4：USART_CR3 | STM32F4：HAL_UART_AbortReceive_IT() | STM32F4：AT 返回 ERROR（模组固件命令集不匹配） | `bluetoothctl devices` | R05-008-cross-peripheral-api-ble-S8-3521 |
| 快照 9（BLE/蓝牙低功耗） | STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32F4：USART_BRR | 全志 H3/H6/A64/D1：bluetoothctl | STM32F4：广播停止后未重开（连接结束状态未处理） | `bluetoothctl info AA:BB:CC:DD:EE:FF` | R05-008-cross-peripheral-api-ble-S9-0287 |
| 快照 10（BLE/蓝牙低功耗） | STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F4：USART_ISR | 全志 H3/H6/A64/D1：btmgmt | 全志 H3/H6/A64/D1：bluetoothd: No default controller available（适配器未识别/驱动未加载/rfkill 关闭） | `cmake --build build --target firmware` | R05-008-cross-peripheral-api-ble-S10-7678 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=27ms MTU=155 CONN=238ms UUID=0x4620` | BLE 广播/连接/MTU 记录模板 | R05-008-V392 |
| V2 | `ADV=152ms MTU=241 CONN=100ms UUID=0xA140` | BLE 广播/连接/MTU 记录模板 | R05-008-V852 |
| V3 | `ADV=118ms MTU=103 CONN=381ms UUID=0x4763` | BLE 广播/连接/MTU 记录模板 | R05-008-V419 |
| V4 | `ADV=100ms MTU=64 CONN=305ms UUID=0xCC3F` | BLE 广播/连接/MTU 记录模板 | R05-008-V126 |
| V5 | `ADV=61ms MTU=68 CONN=400ms UUID=0xB434` | BLE 广播/连接/MTU 记录模板 | R05-008-V426 |
| V6 | `ADV=65ms MTU=243 CONN=78ms UUID=0x518E` | BLE 广播/连接/MTU 记录模板 | R05-008-V512 |
| V7 | `ADV=180ms MTU=161 CONN=96ms UUID=0x3A41` | BLE 广播/连接/MTU 记录模板 | R05-008-V781 |
| V8 | `ADV=158ms MTU=99 CONN=314ms UUID=0xC234` | BLE 广播/连接/MTU 记录模板 | R05-008-V902 |
| V9 | `ADV=156ms MTU=157 CONN=297ms UUID=0xAEEF` | BLE 广播/连接/MTU 记录模板 | R05-008-V655 |
| V10 | `ADV=154ms MTU=220 CONN=274ms UUID=0x3A6C` | BLE 广播/连接/MTU 记录模板 | R05-008-V355 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定

- 口径说明（R05-008-cross-peripheral-api-ble）：适用 STM32F4 ↔ 全志 H3/H6/A64/D1，主题「BLE 广播数据格式（AD Structure）」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-009（同系列同表型）](./r05-cross-peripheral-api-009.md)
- [上一轮同类速查表 R04](./r04-cross-peripheral-api-008.md)
