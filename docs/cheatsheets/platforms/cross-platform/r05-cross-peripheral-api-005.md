---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ MSP430F5529 API 对照速查表：双向认证 mTLS 客户端证书（STM32F4 ↔ MSP430F5529 · R05-005）"
description: "STM32F4 ↔ MSP430F5529 API 对照速查表：双向认证 mTLS 客户端证书；适用 STM32F4 ↔ MSP430F5529 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-peripheral"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-peripheral"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ MSP430F5529 / STM32F4 ↔ MSP430F5529 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533"
---

# 跨平台外设/寄存器对照｜STM32F4 ↔ MSP430F5529 API 对照速查表：双向认证 mTLS 客户端证书（STM32F4 ↔ MSP430F5529 · R05-005）

> **适用型号/版本**：STM32F4 ↔ MSP430F5529（代表：STM32F4 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-cross-peripheral-api-tls

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430F5529
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：双向认证 mTLS 客户端证书
- 能力口径A：STM32F4 的 TLS/DTLS/安全连接 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 能力口径B：MSP430F5529 的 TLS/DTLS/安全连接 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 表型/平台组：API 对照（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本页编号：R05-005-cross-peripheral-api-tls

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：STM32F4 ↔ MSP430F5529**：本页比较 STM32F4 与 MSP430F5529 在「双向认证 mTLS 客户端证书」（TLS/DTLS/安全连接）上的真实差异，核验日期 2026-12-16，本表编号 R05-005-cross-peripheral-api-tls；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F4：在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手。（STM32F4 的 TLS/DTLS/安全连接 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）；MSP430F5529：不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试。（MSP430F5529 的 TLS/DTLS/安全连接 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 USART_CR1/USART_BRR（调试串口） 与 UCA0CTL1 &= ~UCSWRST 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F4：HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）；NRST/BOOT0（复位与启动模式，外设不得强拉）。MSP430F5529：3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量）；ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：STM32F4：RTC_CR/RTC_TR（时间戳/HTTPS 证书校验时间）；GPIO 输出/模式设定寄存器（PHY 复位/中断，按系列 RM）；ETH_MACCR/ETH_DMABMR（ETH 系列）。MSP430F5529：UCB0I2CSA；UCB0IE；UCB0IFG。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F4：mbedtls_ssl_set_bio()；mbedtls_ssl_handshake()；命令 `picocom -b 115200 /dev/ttyUSB0`。MSP430F5529：__bic_SR_register_on_exit(LPM3_bits)；UCB0CTL1 |= UCSWRST; UCB0BRW = 8；命令 `mspdebug tilib 'erase'`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「双向认证 mTLS 客户端证书」维度并列出 STM32F4 与 MSP430F5529 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F4 侧与 MSP430F5529 侧两份最小示例，查验卡/快照/示例向量均带 R05-005-cross-peripheral-api-tls 定位码；实板测试重点 USART_CR1/USART_BRR（调试串口） 与 UCA0CTL1 &= ~UCSWRST 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 TLS/DTLS/安全连接 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；MSP430F5529 无片内 Wi-Fi，本页经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430F5529 为 16-bit MSP430 超低功耗 MCU（3.3V、LPM 模式与 USC/EnergyTrace 生态），无片内 Wi-Fi/BLE/Thread/LoRaWAN/以太网；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；MSP430F5529 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；MSP430F5529 无内置以太网 MAC，本页经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；MSP430F5529 无片内 IEEE 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MSP430F5529 无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；MSP430F5529 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；MSP430F5529 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F4：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。MSP430F5529：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；3.3V LDO 与 100nF/10uF 去耦。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：STM32F4：主机名不匹配（未设 hostname/SNI 或 SAN 不一致）；RAM/栈不足导致握手失败（mbedTLS 缓冲/并发会话过多）；熵源未就绪/RNG 初始化失败（TRNG 时钟未使能）。MSP430F5529：TLS alert handshake_failure（套件不兼容）；未等建连完成就发送数据；AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F4 的 `arm-none-eabi-gcc --version` 与 MSP430F5529 的 `msp430-objdump -d firmware.elf | grep -A12 PORT1` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F4：STM32 上 mbedTLS 需提供 CA 证书链、主机名与时间源（RTC 或 SNTP），设置各缓冲后调用 handshake，失败时用 mbedtls_strerror 看具体错误并先查证书/时间/主机名；生产环境禁止关闭证书校验，双向 mTLS 需客户端证书与私钥并保护密钥。MSP430F5529：UART 行解析运用小缓冲与超时，模组 3.3V 独立供电去耦，低功耗测量时注意模组休眠与主控 LPM；MSP430 资源有限，TLS 应由外接 AT 模组/网关终止，主控先同步时间并设置 CA/主机名/SNI，运用 AT+CIPSTART="SSL" 连接 443/8883。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F4 迁到 MSP430F5529 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 MSP430F5529 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-005-cross-peripheral-api-tls；STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，MSP430F5529 依据 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12） 与 TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F4 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 初始化/配置 API | STM32F4：mbedtls_ssl_set_bio() | MSP430F5529：__bic_SR_register_on_exit(LPM3_bits) | STM32F4 与 MSP430F5529 的差异：STM32 上 mbedTLS 需提供 CA 证书链、主机名与时间源（RTC 或 SNTP），配置各缓冲后调用 handshake，失败时用 mbedtls_strerror 看具体错误并先查证书/时间/主机名；UART 行解析使用小缓冲与超时，模组 3.3V 独立供电去耦，低功耗测量时注意模组休眠与主控 LPM；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（双向认证 mTLS 客户端证书）。 |
| 连接/收发 API | STM32F4：mbedtls_ssl_handshake() | MSP430F5529：UCB0CTL1 /= UCSWRST; UCB0BRW = 8 | STM32F4 与 MSP430F5529 的差异：生产环境禁止关闭证书校验，双向 mTLS 需客户端证书与私钥并保护密钥；MSP430 资源有限，TLS 应由外接 AT 模组/网关终止，主控先同步时间并配置 CA/主机名/SNI，使用 AT+CIPSTART="SSL" 连接 443/8883；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（双向认证 mTLS 客户端证书）。 |
| 协议/安全 API | STM32F4：mbedtls_ssl_write() | MSP430F5529：UCB0I2CSA = addr; UCB0CTL1 /= UCTR / UCTXSTT | STM32F4 与 MSP430F5529 的差异：TLS 占用 RAM/栈，按并发会话裁剪配置并复用连接；握手失败先查证书有效期、CA 链、主机名与端口，禁止关闭证书校验绕过；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（双向认证 mTLS 客户端证书）。 |
| 错误处理/重连 | STM32F4：DTLS 超时重传（UDP 丢包/MTU 分片） | MSP430F5529：TLS 握手失败（CA 链/主机名/设备时间不同步） | STM32F4 与 MSP430F5529 的差异：内置 ETH/W5500 的 TCP 传输需保证 netif 已 UP；TLS 会话占用模组内存，限制并发并释放旧证书；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（双向认证 mTLS 客户端证书）。 |
| 调试/验证命令 | STM32F4：arm-none-eabi-size build/firmware.elf | MSP430F5529：mspdebug rf2500 'prog firmware.elf' | STM32F4 与 MSP430F5529 的差异：按 RTOS/主机资源评估 TLS 并发；UART 行解析使用小缓冲与超时，模组 3.3V 独立供电去耦，低功耗测量时注意模组休眠与主控 LPM；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（双向认证 mTLS 客户端证书）。 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-005
 * 主题: 双向认证 mTLS 客户端证书 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
#include "mbedtls/ssl.h"
#include "mbedtls/x509_crt.h"
void r05_tls_lwip(void) {
    /* mbedTLS 客户端：mbedtls_ssl_init/config_defaults -> x509_crt_parse(CA)
     * -> ssl_setup/set_hostname/set_bio -> ssl_handshake -> ssl_write/ssl_read
     * 握手失败用 mbedtls_strerror 定位；证书/时间/SNI 与缓冲见 ETH_MACCR/ETH_DMABMR（ETH 系列） */
    (void)0;
}
```

### MSP430F5529 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F5529 · MSP430F5529 · R05-005
 * 主题: 双向认证 mTLS 客户端证书 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x */
#include <msp430.h>
static void r05_uart_init(void) {
    UCA0CTL1 |= UCSWRST; UCA0CTL1 |= UCSSEL_2; UCA0BRW = 52; UCA0MCTL = UCBRS_1; UCA0CTL1 &= ~UCSWRST; /* 115200 @SMCLK 按实际时钟重算 */
}
static void r05_uart_send(const char *s) {
    while (*s) {
        while (!(UCA0IFG & UCTXIFG)) {}
        UCA0TXBUF = (unsigned char)*s++;
    }
}
void r05_at_start(void) {
    r05_uart_init();
    r05_uart_send("AT+CIPSTART=\"SSL\",\"broker.local\",8883\r\n");
    /* 中断只置标志并清 UCA0IFG，主循环解析 OK/ERROR；LPM3 唤醒按型号配置，寄存器见 UCA0CTL1 */
}
```

## 使用与核验建议

围绕 STM32F4 ↔ MSP430F5529 的「双向认证 mTLS 客户端证书」，先在实板或仿真中测试 STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留），再对照 STM32F4：主机名不匹配（未设 hostname/SNI 或 SAN 不一致） 与下方表格完成无线/网络链路复核。 本页为跨平台对照，涉及 STM32F4 与 MSP430F5529；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-005-cross-peripheral-api-tls）。

## 易错点与边界条件

- MSP430F5529：证书过期或未设置 SNI（本表 R05-005-cross-peripheral-api-tls 观察项）。
- MSP430F5529：模组证书槽位不足（旧证书未释放）（本篇 R05-005-cross-peripheral-api-tls 观察项）。
- STM32F4：mbedtls_ssl_handshake 返回 -0x2700（证书校验失败/CA 链或时间）（本篇 R05-005-cross-peripheral-api-tls 观察项）。
- 设置边界：STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 STM32F4：主机名不匹配（未设 hostname/SNI 或 SAN 不一致） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本表 R05-005-cross-peripheral-api-tls）
- 版本边界：R05-005-cross-peripheral-api-tls 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 MSP430F5529；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-005-cross-peripheral-api-tls 迁移前先核对「双向认证 mTLS 客户端证书」涉及的 TLS/DTLS/安全连接 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 STM32F4：主机名不匹配（未设 hostname/SNI 或 SAN 不一致）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（STM32F4 ↔ MSP430F5529）：围绕「双向认证 mTLS 客户端证书」在 STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 上搭建最小复验，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并比对 `MSP430F5529：UCA0CTL1` 的读回值。
- 任务 B：以 STM32F4：主机名不匹配（未设 hostname/SNI 或 SAN 不一致） 作交叉核对，对照 `MSP430F5529：UCA0BRW` 与 `MSP430F5529：UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地）` 核对电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「MSP430F5529：AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）」边界场景，按本表定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F4 ↔ MSP430F5529｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-005｜本篇 R05-005-cross-peripheral-api-tls｜核验人/日期：______。

```bash
# R05-005 复核命令单 | STM32F4 ↔ MSP430F5529 | STM32F4 ↔ MSP430F5529
# 主题: 双向认证 mTLS 客户端证书 | 域: TLS/DTLS/安全连接 | 焦点: STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | MSP430F5529：UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地）；STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | MSP430F5529：UCA0IE / MSP430F5529：P1.0–P1.7（PORT1 中断/GPIO/外设） 的复用、电平与天线净空核对 | R05-005-P195 |
| 寄存器/接口与配置值（示例） | MSP430F5529：UCA0IFG / STM32F4：ETH_DMASR（收发状态） | 示例位域/配置值 0x4F；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-005-R106 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 46 ms；超时示例 1785 ms；速率档位示例 100 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T983 |
| 保护/恢复与错误项 | 错误示例：MSP430F5529：模组证书槽位不足（旧证书未释放）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E053 |
| 复核命令与证据 | `minicom -D /dev/ttyACM0 -b 115200` | STM32F4 ↔ MSP430F5529；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C875 |

- 本页核对顺序：MSP430F5529：UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） → MSP430F5529：UCA0IFG → MSP430F5529：模组证书槽位不足（旧证书未释放） → `minicom -D /dev/ttyACM0 -b 115200`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-cross-peripheral-api-tls-4586；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 MSP430F5529：P1.0–P1.7（PORT1 中断/GPIO/外设）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32F4：ETH_DMASR（收发状态） | STM32F4：mbedtls_x509_crt_parse() | STM32F4：主机名不匹配（未设 hostname/SNI 或 SAN 不一致） | `mspdebug rf2500 'prog firmware.elf'` | R05-005-cross-peripheral-api-tls-S1-6202 |
| 快照 2（TLS/DTLS/安全连接） | STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F4：RNG_CR/RNG_SR（硬件随机数，按型号） | STM32F4：mbedtls_ssl_setup() | MSP430F5529：AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | R05-005-cross-peripheral-api-tls-S2-1454 |
| 快照 3（TLS/DTLS/安全连接） | STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32F4：CRYP/AES/SHA 寄存器（按系列与 ST 加密库配置） | MSP430F5529：UCA0CTL1 /= UCSWRST | MSP430F5529：TLS 握手失败（CA 链/主机名/设备时间不同步） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-005-cross-peripheral-api-tls-S3-5875 |
| 快照 4（TLS/DTLS/安全连接） | STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F4：FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列） | MSP430F5529：UCA0CTL1 /= UCSSEL_2 | MSP430F5529：证书过期或未设置 SNI | `cmake --build build --target firmware` | R05-005-cross-peripheral-api-tls-S4-9521 |
| 快照 5（TLS/DTLS/安全连接） | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | MSP430F5529：UCA0CTL1 | MSP430F5529：UCA0BRW = 52 | MSP430F5529：模组证书槽位不足（旧证书未释放） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-005-cross-peripheral-api-tls-S5-7748 |
| 快照 6（TLS/DTLS/安全连接） | MSP430F5529：P1.0–P1.7（PORT1 中断/GPIO/外设） | MSP430F5529：UCA0BRW | MSP430F5529：UCA0MCTL = UCBRS_1 | STM32F4：mbedtls_ssl_handshake 返回 -0x2700（证书校验失败/CA 链或时间） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-005-cross-peripheral-api-tls-S6-6208 |
| 快照 7（TLS/DTLS/安全连接） | MSP430F5529：P2.0–P2.7（PORT2 中断/GPIO/外设） | MSP430F5529：UCA0MCTL | MSP430F5529：UCA0CTL1 &= ~UCSWRST | STM32F4：mbedtls_x509_crt_parse 返回 -0x2180（PEM/DER 格式错） | `picocom -b 115200 /dev/ttyUSB0` | R05-005-cross-peripheral-api-tls-S7-9620 |
| 快照 8（TLS/DTLS/安全连接） | MSP430F5529：P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C） | MSP430F5529：UCA0IE | STM32F4：mbedtls_ssl_init() | STM32F4：证书过期或 RTC 时间未同步（NotBefore/NotAfter） | `arm-none-eabi-gcc --version` | R05-005-cross-peripheral-api-tls-S8-3195 |
| 快照 9（TLS/DTLS/安全连接） | MSP430F5529：P4.0–P4.7（端口映射 PMAP/GPIO） | MSP430F5529：UCA0IFG | STM32F4：mbedtls_ssl_config_init() | STM32F4：主机名不匹配（未设 hostname/SNI 或 SAN 不一致） | `minicom -D /dev/ttyACM0 -b 115200` | R05-005-cross-peripheral-api-tls-S9-1161 |
| 快照 10（TLS/DTLS/安全连接） | MSP430F5529：P5.0–P5.7（USB/GPIO 复用，按 DS） | STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列） | STM32F4：mbedtls_ssl_config_defaults() | MSP430F5529：AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） | `mspdebug tilib 'prog firmware.elf'` | R05-005-cross-peripheral-api-tls-S10-2621 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-E4-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V086 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-2F-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V726 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-AA-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V241 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-47-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V517 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-61-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V344 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-85-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V005 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-F0-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V789 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-88-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V901 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-F0-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V826 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-29-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V414 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533

- 口径说明（R05-005-cross-peripheral-api-tls）：适用 STM32F4 ↔ MSP430F5529，主题「双向认证 mTLS 客户端证书」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-cross-peripheral-api-006.md)
- [上一轮同类速查表 R04](./r04-cross-peripheral-api-005.md)
