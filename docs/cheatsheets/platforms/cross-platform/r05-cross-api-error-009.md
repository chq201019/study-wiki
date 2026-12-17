---
title: "跨平台 API 对照｜STM32F4 ↔ ATtiny 错误码速查表：Zigbee 协调器与路由（STM32F4 ↔ ATtiny · R05-009）"
description: "STM32F4 ↔ ATtiny 错误码速查表：Zigbee 协调器与路由；适用 STM32F4 ↔ ATtiny 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-api"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-api"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ ATtiny / STM32F4 ↔ ATtiny / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
---

# 跨平台 API 对照｜STM32F4 ↔ ATtiny 错误码速查表：Zigbee 协调器与路由（STM32F4 ↔ ATtiny · R05-009）

> **适用型号/版本**：STM32F4 ↔ ATtiny（代表：STM32F4 ↔ ATtiny）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-009 ｜ **本页**：R05-009-cross-api-error-thread

## 适用范围与版本

- 适用型号：STM32F4 ↔ ATtiny
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：Zigbee 协调器与路由
- 能力口径A：STM32F4 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：ATtiny 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：错误码（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本页编号：R05-009-cross-api-error-thread

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：STM32F4 ↔ ATtiny**：本页比较 STM32F4 与 ATtiny 在「Zigbee 协调器与路由」（Thread/Zigbee/802.15.4）上的真实差异，核验日期 2026-12-16，本表编号 R05-009-cross-api-error-thread；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F4：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设。（STM32F4 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；ATtiny：无内置 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力。（ATtiny 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） 与 DDRB |= (1 &lt;&lt; PB2) 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F4：HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）；NRST/BOOT0（复位与启动模式，外设不得强拉）。ATtiny：ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图）；晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：STM32F4：SPI_CR1/SPI_SR/SPI_DR（SPI 模组可选）；GPIO 输出/模式设置寄存器（EN/RST/INT，按系列 RM）；EXTI_IMR/EXTI_RTSR（模组事件中断）。ATtiny：MCUCR；TCCR0A；TCCR0B。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F4：HAL_GetTick()；AT+JOIN；命令 `STM32CubeMX -q project.ioc`。ATtiny：PCMSK |= (1 &lt;&lt; PCINT0)；DDRB |= (1 &lt;&lt; PB2)；命令 `avr-objdump -d firmware.elf | grep -A12 __vector_1`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「Zigbee 协调器与路由」维度并且列出 STM32F4 与 ATtiny 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F4 侧与 ATtiny 侧两份最小示例，复核卡/快照/示例向量均带 R05-009-cross-api-error-thread 定位码；量产签核前复核 ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） 与 DDRB |= (1 &lt;&lt; PB2) 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 Thread/Zigbee/802.15.4 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；ATtiny 全部无线/网络能力均按外接模组口径，不写成片内射频；无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；ATtiny 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若运用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；ATtiny 无内置以太网 MAC，本篇经 SPI 外接 W5500 以太网控制器，主控运用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；ATtiny 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；ATtiny 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；ATtiny 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；ATtiny 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F4：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。ATtiny：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；BLE 透传模组（UART TX/RX + EN）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：STM32F4：边界路由器前缀/防火墙阻断 IPv6；串口解析缓冲溢出（事件行过长）；模组 AT 无响应（电平/波特率/共地）。ATtiny：边界路由器前缀/防火墙阻断 IPv6；5V 与 3.3V 电平不匹配导致串口乱码；模组 AT 无响应（TX/RX/波特率/电平/共地）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F4 的 `cmake --build build --target firmware` 与 ATtiny 的 `picocom -b 115200 /dev/ttyUSB0` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F4：外接 802.15.4/Thread 模组通过 USART 与 STM32 通信时，TX/RX 交叉并共地，AT 事件按 CRLF 缓冲与超时处理；Thread 入网参数（Channel/PAN ID/Master Key）需与边界路由器一致，入网成功后保存参数并处理父节点切换。ATtiny：事件行解析注意 AVR 小 RAM 并防止在中断中长时间处理；AVR 外接 802.15.4/Thread 模组时，UART 交叉共地并做 5V↔3.3V 电平转换，先测试 AT/串口帧格式。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F4 迁到 ATtiny 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 ATtiny 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-009-cross-api-error-thread；STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，ATtiny 依据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F4 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 连接/认证失败 | STM32F4：边界路由器前缀/防火墙阻断 IPv6 | ATtiny：边界路由器前缀/防火墙阻断 IPv6 | STM32F4 与 ATtiny 的差异：外接 802.15.4/Thread 模组通过 USART 与 STM32 通信时，TX/RX 交叉并共地，AT 事件按 CRLF 缓冲与超时处理；事件行解析注意 AVR 小 RAM 并避免在中断中长时间处理；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（Zigbee 协调器与路由）。 |
| 超时/重试/Keep Alive | STM32F4：串口解析缓冲溢出（事件行过长） | ATtiny：5V 与 3.3V 电平不匹配导致串口乱码 | STM32F4 与 ATtiny 的差异：Thread 入网参数（Channel/PAN ID/Master Key）需与边界路由器一致，入网成功后保存参数并处理父节点切换；AVR 外接 802.15.4/Thread 模组时，UART 交叉共地并做 5V↔3.3V 电平转换，先验证 AT/串口帧格式；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（Zigbee 协调器与路由）。 |
| 配置/寄存器/引脚错误 | STM32F4：EXTI_IMR/EXTI_RTSR（模组事件中断） | ATtiny：TCCR0B | STM32F4 与 ATtiny 的差异：主控仅需通过网口/串口访问业务数据，不依赖主机侧协调器；Thread 入网需统一 Channel、PAN ID、Master Key 并对接边界路由器，入网成功后保存参数、断线按退避重试；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（Zigbee 协调器与路由）。 |
| 电气/电平/供电 | STM32F4：外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | ATtiny：ATtiny 低引脚数封装（8-pin 等）复用受限：UART/SPI/I2C 需软件模拟或 USI 扩展，按具体型号 DS 核对 | STM32F4 与 ATtiny 的差异：外接 802.15.4/Thread 模组通过 USART 与 STM32 通信时，TX/RX 交叉并共地，AT 事件按 CRLF 缓冲与超时处理；模组 3.3V 独立 LDO 去耦，天线净空按模组规格书；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（Zigbee 协调器与路由）。 |
| 日志/抓包/定位 | STM32F4：picocom -b 115200 /dev/ttyUSB0 | ATtiny：avr-size --format=avr --mcu=attiny85 firmware.elf | STM32F4 与 ATtiny 的差异：Thread 入网参数（Channel/PAN ID/Master Key）需与边界路由器一致，入网成功后保存参数并处理父节点切换；事件行解析注意 AVR 小 RAM 并避免在中断中长时间处理；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（Zigbee 协调器与路由）。 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-009
 * 主题: Zigbee 协调器与路由 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
static const uint8_t join[] = "AT+JOIN\r\n";
void r05_thread_at(UART_HandleTypeDef *huart) {
    /* 外接 802.15.4/Thread 模组：USART TX/RX 交叉共地，事件按 CRLF 行解析 */
    HAL_UART_Transmit(huart, (uint8_t *)join, sizeof(join) - 1, 100);
    /* OK/ERROR 状态机与 NVM 参数保存；寄存器 USART_CR1 先配置 USART/DMA */
}
```

### ATtiny 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · ATtiny · R05-009
 * 主题: Zigbee 协调器与路由 | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） */
#include <avr/io.h>
#include <util/delay.h>
static void r05_uart_init(void) {
    /* 经典 ATtiny 无独立硬件 UART：本例用 PB2 软件串行（9600 8N1，3.3V 电平转换后接模组）；
     * tinyAVR 0/1/2 子型号带硬件 USART0 时请改用对应寄存器，按具体型号 DS 核对。 */
    DDRB |= (1 << PB2);
    PORTB |= (1 << PB2);
}
static void r05_uart_send(const char *s) {
    while (*s) {
        uint8_t c = (uint8_t)*s++;
        PORTB &= ~(1 << PB2); _delay_us(104);
        for (uint8_t i = 0; i < 8; i++) { PORTB = (c & 1) ? (PORTB | (1 << PB2)) : (PORTB & ~(1 << PB2)); _delay_us(104); c >>= 1; }
        PORTB |= (1 << PB2); _delay_us(104);
    }
}
void r05_at_start(void) {
    r05_uart_init();
    r05_uart_send("AT+JOIN\r\n");
    /* 接收中断/环形缓冲解析 OK/ERROR；5V 系统接 3.3V 模组必须电平转换并共地（USICR） */
}
```

## 使用与核验建议

处理 STM32F4 ↔ ATtiny（STM32F4 ↔ ATtiny）的「Zigbee 协调器与路由」时，把 STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 作为入口、ATtiny：USICR 设定 USI 时钟/模式 作为交叉核对项，按对照表与代码片段做最小联调。 本篇为跨平台对照，涉及 STM32F4 与 ATtiny；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-009-cross-api-error-thread）。

## 易错点与边界条件

- ATtiny：AT 返回 ERROR（命令集/参数格式错）（本表 R05-009-cross-api-error-thread 观察项）。
- ATtiny：UART 接收缓冲溢出（事件行过长或中断阻塞）（本篇 R05-009-cross-api-error-thread 观察项）。
- STM32F4：模组 AT 无响应（电平/波特率/共地）（本表 R05-009-cross-api-error-thread 观察项）。
- 设定边界：STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 ATtiny：USICR 设定 USI 时钟/模式 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本表 R05-009-cross-api-error-thread）
- 版本边界：R05-009-cross-api-error-thread 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 ATtiny；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-009-cross-api-error-thread 迁移前先核对「Zigbee 协调器与路由」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 ATtiny：USICR 配置 USI 时钟/模式），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-009）

- 任务 A（STM32F4 ↔ ATtiny）：围绕「Zigbee 协调器与路由」在 STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 上搭建最小测试，记录 `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` 的输出，并比对 `STM32F4：USART_BRR` 的读回值。
- 任务 B：以 ATtiny：USICR 设置 USI 时钟/模式 作交叉排查，对照 `STM32F4：USART_ISR` 与 `ATtiny：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）` 排查电平、天线/射频与协议状态标志，记录 R05-009 实测数据与日志。
- 任务 C：构造「ATtiny：模组 AT 无响应（TX/RX/波特率/电平/共地）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F4 ↔ ATtiny｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-009｜本篇 R05-009-cross-api-error-thread｜核验人/日期：______。

```bash
# R05-009 复核命令单 | STM32F4 ↔ ATtiny | STM32F4 ↔ ATtiny
# 主题: Zigbee 协调器与路由 | 域: Thread/Zigbee/802.15.4 | 焦点: STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R05-009 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ATtiny：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）；ATtiny：ATtiny85 PB3（XTAL1/普通 IO） | ATtiny：USISR / STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 的复用、电平与天线净空核对 | R05-009-P789 |
| 寄存器/接口与配置值（示例） | ATtiny：USIDR / ATtiny：PORTB | 示例位域/配置值 0x18；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-009-R325 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 70 ms；超时示例 1591 ms；速率档位示例 1750 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-009-T859 |
| 保护/恢复与错误项 | 错误示例：ATtiny：UART 接收缓冲溢出（事件行过长或中断阻塞）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-009-E656 |
| 复核命令与证据 | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | STM32F4 ↔ ATtiny；保留日志/抓包/波形/寄存器读回与版本 | R05-009-C308 |

- 本页核对顺序：ATtiny：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） → ATtiny：USIDR → ATtiny：UART 接收缓冲溢出（事件行过长或中断阻塞） → `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-009-cross-api-error-thread-7285；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | ATtiny：ATtiny85 PB3（XTAL1/普通 IO） | ATtiny：PORTB | STM32F4：HAL_UART_Transmit() | STM32F4：HAL_UART_Receive_IT 未重挂导致丢事件 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-009-cross-api-error-thread-S1-6187 |
| 快照 2（Thread/Zigbee/802.15.4） | ATtiny：ATtiny85 PB4（XTAL2/普通 IO） | STM32F4：USART_CR1 | STM32F4：HAL_UART_Receive_IT() | ATtiny：模组 AT 无响应（TX/RX/波特率/电平/共地） | `picocom -b 115200 /dev/ttyUSB0` | R05-009-cross-api-error-thread-S2-8982 |
| 快照 3（Thread/Zigbee/802.15.4） | ATtiny：UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | STM32F4：USART_CR2 | STM32F4：HAL_UART_Receive_DMA() | ATtiny：入网失败（PAN ID/Channel/Master Key 不匹配） | `arm-none-eabi-gcc --version` | R05-009-cross-api-error-thread-S3-1717 |
| 快照 4（Thread/Zigbee/802.15.4） | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F4：USART_CR3 | STM32F4：HAL_GPIO_WritePin() | ATtiny：AT 返回 ERROR（命令集/参数格式错） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | R05-009-cross-api-error-thread-S4-0261 |
| 快照 5（Thread/Zigbee/802.15.4） | STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32F4：USART_BRR | ATtiny：DDRB /= (1 &lt;&lt; PB2) | ATtiny：UART 接收缓冲溢出（事件行过长或中断阻塞） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-009-cross-api-error-thread-S5-2292 |
| 快照 6（Thread/Zigbee/802.15.4） | STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F4：USART_ISR | ATtiny：PORTB &= ~(1 &lt;&lt; PB2) | STM32F4：模组 AT 无响应（电平/波特率/共地） | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R05-009-cross-api-error-thread-S6-9709 |
| 快照 7（Thread/Zigbee/802.15.4） | STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | ATtiny：USICR | ATtiny：PORTB /= (1 &lt;&lt; PB2) | STM32F4：入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配） | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R05-009-cross-api-error-thread-S7-2408 |
| 快照 8（Thread/Zigbee/802.15.4） | STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | ATtiny：USISR | ATtiny：_delay_us() | STM32F4：AT 返回 ERROR（命令集/参数格式错） | `cmake --build build --target firmware` | R05-009-cross-api-error-thread-S8-8387 |
| 快照 9（Thread/Zigbee/802.15.4） | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | ATtiny：USIDR | ATtiny：USICR 配置 USI 时钟/模式 | STM32F4：HAL_UART_Receive_IT 未重挂导致丢事件 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-009-cross-api-error-thread-S9-6096 |
| 快照 10（Thread/Zigbee/802.15.4） | ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | ATtiny：DDRB | STM32F4：HAL_UART_Init() | ATtiny：模组 AT 无响应（TX/RX/波特率/电平/共地） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-009-cross-api-error-thread-S10-3522 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=21 PAN=0x0F13 ROLE=child SED=3 POLL=643ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V824 |
| V2 | `CH=21 PAN=0x095F ROLE=child SED=4 POLL=699ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V550 |
| V3 | `CH=22 PAN=0xD63C ROLE=child SED=4 POLL=532ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V257 |
| V4 | `CH=22 PAN=0x0B5A ROLE=child SED=1 POLL=452ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V088 |
| V5 | `CH=15 PAN=0x54CC ROLE=child SED=1 POLL=967ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V179 |
| V6 | `CH=19 PAN=0xE7CB ROLE=child SED=4 POLL=898ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V952 |
| V7 | `CH=18 PAN=0x5E41 ROLE=child SED=3 POLL=339ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V597 |
| V8 | `CH=25 PAN=0x773A ROLE=child SED=4 POLL=465ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V688 |
| V9 | `CH=18 PAN=0xEE40 ROLE=child SED=2 POLL=978ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V348 |
| V10 | `CH=24 PAN=0xC08D ROLE=child SED=3 POLL=380ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V880 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）

- 口径说明（R05-009-cross-api-error-thread）：适用 STM32F4 ↔ ATtiny，主题「Zigbee 协调器与路由」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-010（同系列同表型）](./r05-cross-api-error-010.md)
- [上一轮同类速查表 R04](./r04-cross-api-error-009.md)
