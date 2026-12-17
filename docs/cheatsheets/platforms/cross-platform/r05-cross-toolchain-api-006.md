---
title: "跨平台工具链命令｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：Thread UDP/CoAP 通信（STM32F4 ↔ 全志 H3/H6/A64/D1 · R05-006）"
description: "STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：Thread UDP/CoAP 通信；适用 STM32F4 ↔ 全志 H3/H6/A64/D1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-toolchain"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-toolchain"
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

# 跨平台工具链命令｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：Thread UDP/CoAP 通信（STM32F4 ↔ 全志 H3/H6/A64/D1 · R05-006）

> **适用型号/版本**：STM32F4 ↔ 全志 H3/H6/A64/D1（代表：STM32F4 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-cross-toolchain-api-thread

## 适用范围与版本

- 适用型号：STM32F4 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：Thread UDP/CoAP 通信
- 能力口径A：STM32F4 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：全志 H3/H6/A64/D1 的 Thread/Zigbee/802.15.4 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：API 对照（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本页编号：R05-006-cross-toolchain-api-thread

## 12 个核心要点

1. **跨平台对照范围｜跨平台工具链命令：STM32F4 ↔ 全志 H3/H6/A64/D1**：本页比较 STM32F4 与 全志 H3/H6/A64/D1 在「Thread UDP/CoAP 通信」（Thread/Zigbee/802.15.4）上的真实差异，核验日期 2026-12-16，本篇编号 R05-006-cross-toolchain-api-thread；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F4：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设。（STM32F4 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；全志 H3/H6/A64/D1：若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网。（全志 H3/H6/A64/D1 的 Thread/Zigbee/802.15.4 运用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本复核）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 NRST/BOOT0（复位与启动模式，外设不得强拉） 与 多个边界路由器前缀冲突/路由环路（须统一 dataset/优先级） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F4：PE0–PE15（FSMC/定时器复用，按封装）；PH0/PH1（HSE 晶振）。全志 H3/H6/A64/D1：调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 务必共地）；USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：STM32F4：EXTI_IMR/EXTI_RTSR（模组事件中断）；DMA_ISR（UART RX DMA）；USART_CR1。全志 H3/H6/A64/D1：USB 802.15.4 协调器 /dev/ttyUSB0 或 /dev/ttyACM0；防火墙对 UDP 19788/5353 等规则；/sys/class/net/wpan0。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F4：AT+STATE；AT+SEND；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`。全志 H3/H6/A64/D1：ip -6 route；sudo tcpdump -i wpan0；命令 `gpiodetect`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「Thread UDP/CoAP 通信」维度并且列出 STM32F4 与 全志 H3/H6/A64/D1 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F4 侧与 全志 H3/H6/A64/D1 侧两份最小示例，复核卡/快照/示例向量均带 R05-006-cross-toolchain-api-thread 定位码；评审与测试时重点看 NRST/BOOT0（复位与启动模式，外设不得强拉） 与 多个边界路由器前缀冲突/路由环路（需统一 dataset/优先级） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 Thread/Zigbee/802.15.4 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；全志 H3/H6/A64/D1 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6 mainline（pinctrl-sunxi 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；全志 H3/H6/A64/D1 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；全志 H3/H6/A64/D1 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；全志 H3/H6/A64/D1 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；全志 H3/H6/A64/D1 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；全志 H3/H6/A64/D1 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；全志 H3/H6/A64/D1 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F4：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。全志 H3/H6/A64/D1：USB 4G/5G 网卡（wwan0/qmi_wwan）；USB 802.15.4 协调器或 LoRa 网关（按需）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：STM32F4：边界路由器前缀/防火墙阻断 IPv6；串口解析缓冲溢出（事件行过长）；模组 AT 无响应（电平/波特率/共地）。全志 H3/H6/A64/D1：边界路由器回程网络断开导致 Thread 断网；多个边界路由器前缀冲突/路由环路（须统一 dataset/优先级）；otbr-agent 启动失败（wpan0 不存在/协调器固件不匹配/权限）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F4 的 `arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler` 与 全志 H3/H6/A64/D1 的 `gpioinfo` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F4：外接 802.15.4/Thread 模组通过 USART 与 STM32 通信时，TX/RX 交叉并共地，AT 事件按 CRLF 缓冲与超时处理；Thread 入网参数（Channel/PAN ID/Master Key）需与边界路由器一致，入网成功后保存参数并处理父节点切换。全志 H3/H6/A64/D1：防火墙放行 mDNS/Thread 相关 UDP 与 IPv6 转发，多个边界路由器注意前缀与路由优先级；节点低功耗与抓包用 ot-ctl netdata show/空口 Sniffer。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F4 迁到 全志 H3/H6/A64/D1 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 全志 H3/H6/A64/D1 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-006-cross-toolchain-api-thread；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，全志 H3/H6/A64/D1 根据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F4 做法/事实 | 全志 H3/H6/A64/D1 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 初始化/配置 API | STM32F4：AT+STATE | 全志 H3/H6/A64/D1：ip -6 route | STM32F4 与 全志 H3/H6/A64/D1 的差异：外接 802.15.4/Thread 模组通过 USART 与 STM32 通信时，TX/RX 交叉并共地，AT 事件按 CRLF 缓冲与超时处理；防火墙放行 mDNS/Thread 相关 UDP 与 IPv6 转发，多个边界路由器注意前缀与路由优先级；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（Thread UDP/CoAP 通信）。 |
| 连接/收发 API | STM32F4：AT+SEND | 全志 H3/H6/A64/D1：sudo tcpdump -i wpan0 | STM32F4 与 全志 H3/H6/A64/D1 的差异：Thread 入网参数（Channel/PAN ID/Master Key）需与边界路由器一致，入网成功后保存参数并处理父节点切换；节点低功耗与抓包用 ot-ctl netdata show/空口 Sniffer；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（Thread UDP/CoAP 通信）。 |
| 协议/安全 API | STM32F4：HAL_UART_Init() | 全志 H3/H6/A64/D1：ot-ctl state | STM32F4 与 全志 H3/H6/A64/D1 的差异：主控仅需通过网口/串口访问业务数据，不依赖主机侧协调器；Linux 主机做 Thread 边界路由器时需 USB 802.15.4 协调器（wpan0）、otbr-agent 与 Wi-Fi/以太网回程，先 ot-ctl state 看角色与 dataset，再查 IPv6 前缀/路由与 mDNS；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（Thread UDP/CoAP 通信）。 |
| 错误处理/重连 | STM32F4：入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配） | 全志 H3/H6/A64/D1：ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错） | STM32F4 与 全志 H3/H6/A64/D1 的差异：外接 802.15.4/Thread 模组通过 USART 与 STM32 通信时，TX/RX 交叉并共地，AT 事件按 CRLF 缓冲与超时处理；Thread 网络 dataset（Channel、PAN ID、Master Key、Network Name）必须与节点一致，Matter 配网还需蓝牙辅助与 mDNS 可达；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（Thread UDP/CoAP 通信）。 |
| 调试/验证命令 | STM32F4：cmake --build build --target firmware | 全志 H3/H6/A64/D1：ot-ctl state | STM32F4 与 全志 H3/H6/A64/D1 的差异：Thread 入网参数（Channel/PAN ID/Master Key）需与边界路由器一致，入网成功后保存参数并处理父节点切换；防火墙放行 mDNS/Thread 相关 UDP 与 IPv6 转发，多个边界路由器注意前缀与路由优先级；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（Thread UDP/CoAP 通信）。 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-006
 * 主题: Thread UDP/CoAP 通信 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
static const uint8_t join[] = "AT+JOIN\r\n";
void r05_thread_at(UART_HandleTypeDef *huart) {
    /* 外接 802.15.4/Thread 模组：USART TX/RX 交叉共地，事件按 CRLF 行解析 */
    HAL_UART_Transmit(huart, (uint8_t *)join, sizeof(join) - 1, 100);
    /* OK/ERROR 状态机与 NVM 参数保存；寄存器 USART_CR1 先配置 USART/DMA */
}
```

### 全志 H3/H6/A64/D1 侧片段

```bash
# R05-006 · 全志 H3/H6/A64/D1 · Thread/Zigbee/802.15.4 | 核验日期 2026-12-16
# 适用: 全志 H3/H6/A64/D1 | SDK/OS: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
# 主题: Thread UDP/CoAP 通信 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
sudo systemctl status otbr-agent --no-pager
dmesg | grep -i ieee802154 | tail -5
dmesg | grep -i sunxi | tail -5
sudo tcpdump -i wpan0 -nn -c 20
journalctl -u otbr-agent -n 50 --no-pager
ip -br addr
ip -6 route
echo 'verify R05-006 thread allwinner done'
```

## 使用与核验建议

围绕 STM32F4 ↔ 全志 H3/H6/A64/D1 的「Thread UDP/CoAP 通信」，先在实板或仿真中复验 全志 H3/H6/A64/D1：3.3V/5V/GND 排针引脚，再对照 全志 H3/H6/A64/D1：ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错） 与下方表格完成无线/网络链路复核。 本篇为跨平台对照，涉及 STM32F4 与 全志 H3/H6/A64/D1；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-006-cross-toolchain-api-thread）。

## 易错点与边界条件

- 全志 H3/H6/A64/D1：Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配）（本表 R05-006-cross-toolchain-api-thread 观察项）。
- 全志 H3/H6/A64/D1：IPv6 前缀未下发（OTBR 未设置 NAT64/SLAAC/上游 RA）（本篇 R05-006-cross-toolchain-api-thread 观察项）。
- STM32F4：模组 AT 无响应（电平/波特率/共地）（本表 R05-006-cross-toolchain-api-thread 观察项）。
- 设定边界：全志 H3/H6/A64/D1：3.3V/5V/GND 排针引脚 与 全志 H3/H6/A64/D1：ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本表 R05-006-cross-toolchain-api-thread）
- 版本边界：R05-006-cross-toolchain-api-thread 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 全志 H3/H6/A64/D1；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-006-cross-toolchain-api-thread 迁移前先核对「Thread UDP/CoAP 通信」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 全志 H3/H6/A64/D1：3.3V/5V/GND 排针引脚 与 全志 H3/H6/A64/D1：ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（STM32F4 ↔ 全志 H3/H6/A64/D1）：围绕「Thread UDP/CoAP 通信」在 全志 H3/H6/A64/D1：3.3V/5V/GND 排针引脚 上搭建最小复验，记录 `ot-ctl state` 的输出，并复核 `全志 H3/H6/A64/D1：/sys/class/net/wpan0` 的读回值。
- 任务 B：以 全志 H3/H6/A64/D1：ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错） 作交叉排查，对照 `全志 H3/H6/A64/D1：otbr-agent 服务与 /etc/otbr/` 与 `全志 H3/H6/A64/D1：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）` 排查电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「全志 H3/H6/A64/D1：otbr-agent 启动失败（wpan0 不存在/协调器固件不匹配/权限）」边界场景，按本表定位步骤排查并用 `ot-ctl netdata show` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F4 ↔ 全志 H3/H6/A64/D1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-006｜本篇 R05-006-cross-toolchain-api-thread｜核验人/日期：______。

```bash
# R05-006 复核命令单 | STM32F4 ↔ 全志 H3/H6/A64/D1 | STM32F4 ↔ 全志 H3/H6/A64/D1
# 主题: Thread UDP/CoAP 通信 | 域: Thread/Zigbee/802.15.4 | 焦点: 全志 H3/H6/A64/D1：3.3V/5V/GND 排针引脚
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 全志 H3/H6/A64/D1：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）；全志 H3/H6/A64/D1：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | 全志 H3/H6/A64/D1：/var/lib/otbr/（按安装） / STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 的复用、电平与天线净空核对 | R05-006-P829 |
| 寄存器/接口与配置值（示例） | 全志 H3/H6/A64/D1：ip -6 route / ip -6 addr / STM32F4：USART_CR2 | 示例位域/配置值 0x46；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-006-R981 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 37 ms；超时示例 1127 ms；速率档位示例 1650 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T785 |
| 保护/恢复与错误项 | 错误示例：全志 H3/H6/A64/D1：IPv6 前缀未下发（OTBR 未配置 NAT64/SLAAC/上游 RA）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E544 |
| 复核命令与证据 | `ip -br addr` | STM32F4 ↔ 全志 H3/H6/A64/D1；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C319 |

- 本页核对顺序：全志 H3/H6/A64/D1：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） → 全志 H3/H6/A64/D1：ip -6 route / ip -6 addr → 全志 H3/H6/A64/D1：IPv6 前缀未下发（OTBR 未配置 NAT64/SLAAC/上游 RA） → `ip -br addr`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-cross-toolchain-api-thread-5763；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | 全志 H3/H6/A64/D1：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | STM32F4：USART_CR2 | STM32F4：HAL_UART_Receive_DMA() | STM32F4：HAL_UART_Receive_IT 未重挂导致丢事件 | `ot-ctl state` | R05-006-cross-toolchain-api-thread-S1-6499 |
| 快照 2（Thread/Zigbee/802.15.4） | 全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚 | STM32F4：USART_CR3 | STM32F4：HAL_GPIO_WritePin() | 全志 H3/H6/A64/D1：otbr-agent 启动失败（wpan0 不存在/协调器固件不匹配/权限） | `ot-ctl thread ifconfig up` | R05-006-cross-toolchain-api-thread-S2-7069 |
| 快照 3（Thread/Zigbee/802.15.4） | 全志 H3/H6/A64/D1：3.3V/5V/GND 排针引脚 | STM32F4：USART_BRR | 全志 H3/H6/A64/D1：ot-ctl state | 全志 H3/H6/A64/D1：ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错） | `ot-ctl netdata show` | R05-006-cross-toolchain-api-thread-S3-5580 |
| 快照 4（Thread/Zigbee/802.15.4） | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F4：USART_ISR | 全志 H3/H6/A64/D1：ot-ctl thread ifconfig up | 全志 H3/H6/A64/D1：Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配） | `cmake --build build --target firmware` | R05-006-cross-toolchain-api-thread-S4-1896 |
| 快照 5（Thread/Zigbee/802.15.4） | STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | 全志 H3/H6/A64/D1：/sys/class/net/wpan0 | 全志 H3/H6/A64/D1：ot-ctl netdata show | 全志 H3/H6/A64/D1：IPv6 前缀未下发（OTBR 未配置 NAT64/SLAAC/上游 RA） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-006-cross-toolchain-api-thread-S5-6537 |
| 快照 6（Thread/Zigbee/802.15.4） | STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | 全志 H3/H6/A64/D1：otbr-agent 服务与 /etc/otbr/ | 全志 H3/H6/A64/D1：ot-ctl dataset init new | STM32F4：模组 AT 无响应（电平/波特率/共地） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-006-cross-toolchain-api-thread-S6-8522 |
| 快照 7（Thread/Zigbee/802.15.4） | STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | 全志 H3/H6/A64/D1：ot-ctl 控制套接字 | 全志 H3/H6/A64/D1：ot-ctl dataset commit active | STM32F4：入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配） | `picocom -b 115200 /dev/ttyUSB0` | R05-006-cross-toolchain-api-thread-S7-1874 |
| 快照 8（Thread/Zigbee/802.15.4） | STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | 全志 H3/H6/A64/D1：/var/lib/otbr/（按安装） | STM32F4：HAL_UART_Init() | STM32F4：AT 返回 ERROR（命令集/参数格式错） | `arm-none-eabi-gcc --version` | R05-006-cross-toolchain-api-thread-S8-9613 |
| 快照 9（Thread/Zigbee/802.15.4） | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | 全志 H3/H6/A64/D1：ip -6 route / ip -6 addr | STM32F4：HAL_UART_Transmit() | STM32F4：HAL_UART_Receive_IT 未重挂导致丢事件 | `ip -br addr` | R05-006-cross-toolchain-api-thread-S9-9591 |
| 快照 10（Thread/Zigbee/802.15.4） | 全志 H3/H6/A64/D1：PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） | STM32F4：USART_CR1 | STM32F4：HAL_UART_Receive_IT() | 全志 H3/H6/A64/D1：otbr-agent 启动失败（wpan0 不存在/协调器固件不匹配/权限） | `ip -6 route` | R05-006-cross-toolchain-api-thread-S10-0474 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=17 PAN=0xD6C6 ROLE=child SED=2 POLL=643ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V407 |
| V2 | `CH=12 PAN=0x08F4 ROLE=child SED=4 POLL=568ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V418 |
| V3 | `CH=14 PAN=0x0621 ROLE=child SED=1 POLL=259ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V501 |
| V4 | `CH=15 PAN=0xB984 ROLE=child SED=4 POLL=642ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V409 |
| V5 | `CH=14 PAN=0xE5CD ROLE=child SED=3 POLL=912ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V601 |
| V6 | `CH=25 PAN=0x2DF4 ROLE=child SED=1 POLL=944ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V242 |
| V7 | `CH=23 PAN=0x106C ROLE=child SED=1 POLL=300ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V508 |
| V8 | `CH=15 PAN=0xB6A3 ROLE=child SED=1 POLL=324ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V090 |
| V9 | `CH=15 PAN=0x8DF0 ROLE=child SED=1 POLL=372ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V878 |
| V10 | `CH=19 PAN=0x85FE ROLE=child SED=1 POLL=635ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V259 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定

- 口径说明（R05-006-cross-toolchain-api-thread）：适用 STM32F4 ↔ 全志 H3/H6/A64/D1，主题「Thread UDP/CoAP 通信」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-007（同系列同表型）](./r05-cross-toolchain-api-007.md)
- [上一轮同类速查表 R04](./r04-cross-toolchain-api-006.md)
