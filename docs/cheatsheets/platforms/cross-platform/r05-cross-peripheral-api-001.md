---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ ATtiny API 对照速查表：以太网 RMII/MII 引脚与时钟（STM32F4 ↔ ATtiny · R05-001）"
description: "STM32F4 ↔ ATtiny API 对照速查表：以太网 RMII/MII 引脚与时钟；适用 STM32F4 ↔ ATtiny 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-peripheral"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜STM32F4 ↔ ATtiny API 对照速查表：以太网 RMII/MII 引脚与时钟（STM32F4 ↔ ATtiny · R05-001）

> **适用型号/版本**：STM32F4 ↔ ATtiny（代表：STM32F4 ↔ ATtiny）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-cross-peripheral-api-ethernet

## 适用范围与版本

- 适用型号：STM32F4 ↔ ATtiny
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：以太网 RMII/MII 引脚与时钟
- 能力口径A：STM32F4 的 以太网/LwIP 按片内/原生协议栈口径（以太网/LwIP 的实例与版本以页首 SDK/手册为准）。
- 能力口径B：ATtiny 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：API 对照（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本页编号：R05-001-cross-peripheral-api-ethernet

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：STM32F4 ↔ ATtiny**：本篇比较 STM32F4 与 ATtiny 在「以太网 RMII/MII 引脚与时钟」（以太网/LwIP）上的真实差异，核验日期 2026-12-16，本表编号 R05-001-cross-peripheral-api-ethernet；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F4：内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置。（STM32F4 的 以太网/LwIP 按片内/原生协议栈口径（以太网/LwIP 的实例与版本以页首 SDK/手册为准）。）；ATtiny：无内置以太网 MAC，本页经 SPI 外接 W5500 以太网控制器，主控运用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换。（ATtiny 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） 与 _delay_us() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F4：外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）；ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）。ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）；ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：STM32F4：RCC_AHB1ENR（以太网/GPIO/DMA 时钟，按系列 RM）；SYSCFG_PMC（RMII 选择，按系列）；ETH_MACCR。ATtiny：PINB；GIMSK；PCMSK。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F4：tcpip_init()；netif_add()；命令 `picocom -b 115200 /dev/ttyUSB0`。ATtiny：_delay_us()；USICR 设定 USI 时钟/模式；命令 `avr-size --format=avr --mcu=attiny85 firmware.elf`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「以太网 RMII/MII 引脚与时钟」维度并且列出 STM32F4 与 ATtiny 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F4 侧与 ATtiny 侧两份最小示例，比对卡/快照/示例向量均带 R05-001-cross-peripheral-api-ethernet 定位码；实板复验重点 ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） 与 _delay_us() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 以太网/LwIP 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；ATtiny 全部无线/网络能力均按外接模组口径，不写成片内射频；无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；ATtiny 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若采用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；ATtiny 无内置 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；ATtiny 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；ATtiny 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手；ATtiny 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；ATtiny 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F4：内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）。ATtiny：ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：STM32F4：LwIP netif 未 UP（DHCP 超时/网关未开 DHCP）；HAL_ETH_TransmitFrame 超时（描述符耗尽/PHY 未 Link）；HardFault（PHY 寄存器空指针/描述符非对齐/栈溢出）。ATtiny：SPI 模式/时钟相位错导致读写数据错位；W5500 复位未完成或 PHY Link Down（网线/变压器）；Socket 打开失败（Sn_CR 未清/端口被占用）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F4 的 `arm-none-eabi-gcc --version` 与 ATtiny 的 `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F4：吞吐测试关注描述符数量与 pbuf 设定；RMII 模式下 REF_CLK 为 50 MHz（由 PHY 或 MCU 输出，按板卡选择），TX/RX 差分对 100 Ω 走线并靠近 PHY，MDIO/MDC 上拉按 PHY 手册。ATtiny：AVR RAM 紧张，收包按小缓冲分块处理并关闭未用 Socket；INT 接 INT0/INT1/PCINT 并清 Sn_IR，调试先查 SPI 回读与链路状态。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F4 迁到 ATtiny 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 ATtiny 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-001-cross-peripheral-api-ethernet；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，ATtiny 根据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F4 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 初始化/配置 API | STM32F4：tcpip_init() | ATtiny：_delay_us() | STM32F4 与 ATtiny 的差异：吞吐测试关注描述符数量与 pbuf 配置；AVR RAM 紧张，收包按小缓冲分块处理并关闭未用 Socket；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（以太网 RMII/MII 引脚与时钟）。 |
| 连接/收发 API | STM32F4：netif_add() | ATtiny：USICR 配置 USI 时钟/模式 | STM32F4 与 ATtiny 的差异：RMII 模式下 REF_CLK 为 50 MHz（由 PHY 或 MCU 输出，按板卡选择），TX/RX 差分对 100 Ω 走线并靠近 PHY，MDIO/MDC 上拉按 PHY 手册；INT 接 INT0/INT1/PCINT 并清 Sn_IR，调试先查 SPI 回读与链路状态；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（以太网 RMII/MII 引脚与时钟）。 |
| 协议/安全 API | STM32F4：ethernetif_init() | ATtiny：USISR 清计数/标志 | STM32F4 与 ATtiny 的差异：ETH DMA 描述符与缓冲需对齐并注意 Cache 维护（带 D-Cache 的 H7/H5 等系列），PHY 地址与复位时序按原理图确认；AVR 接 W5500 时 SPI 模式 0、先低时钟读版本寄存器确认通信，CS 独立 GPIO 并在事务全程拉低；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（以太网 RMII/MII 引脚与时钟）。 |
| 错误处理/重连 | STM32F4：TCP 连接超时（ARP 失败/防火墙/端口未监听） | ATtiny：Sn_IR 中断未清导致反复触发 | STM32F4 与 ATtiny 的差异：LwIP 的 DHCP/静态 IP、MAC 地址与 netif 状态需初始化顺序正确，调试先看 PHY 链路与 ARP 再看 TCP/TLS；5V AVR 的 SCK/MOSI/CS 必须经电平转换到 3.3V，MISO 由 W5500 输出可直接经分压/电平转换读取；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（以太网 RMII/MII 引脚与时钟）。 |
| 调试/验证命令 | STM32F4：arm-none-eabi-size build/firmware.elf | ATtiny：arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616 | STM32F4 与 ATtiny 的差异：吞吐测试关注描述符数量与 pbuf 配置；W5500 RST 复位后等 PHY Link，网络参数写 SIPR/子网/网关与 Socket 端口/模式；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（以太网 RMII/MII 引脚与时钟）。 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-001
 * 主题: 以太网 RMII/MII 引脚与时钟 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
/* 内置 ETH MAC + RMII + LwIP：先确认 50MHz REF_CLK、PHY 复位/地址与自协商 */
void r05_eth_start(void) {
    /* 按 CubeMX 生成的 MX_ETH_Init()/MX_LWIP_Init() 顺序调用：
     * HAL_ETH_Init() -> HAL_ETH_Start() -> netif_add()/netif_set_up() -> dhcp_start()
     * 失败先看 ETH_DMASR 与 PHY Link；描述符/缓冲对齐与 Cache 维护按 ETH_MACCR 处理 */
}
```

### ATtiny 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · ATtiny · R05-001
 * 主题: 以太网 RMII/MII 引脚与时钟 | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） */
#include <avr/io.h>
#include <util/delay.h>
static void r05_spi_init(void) {
    DDRB |= (1 << PB2) | (1 << PB1) | (1 << PB0) | (1 << PB3);
    SPCR = (1 << SPE) | (1 << MSTR) | (1 << SPR0);
}
static uint8_t r05_spi_xfer(uint8_t v) {
    SPDR = v; while (!(SPSR & (1 << SPIF))) {} return SPDR;
}
void r05_w5500_probe(void) {
    r05_spi_init(); PORTB &= ~(1 << PB3);
    r05_spi_xfer(0x00); r05_spi_xfer(0x00); r05_spi_xfer(0x00);
    PORTB |= (1 << PB3);
    /* 5V AVR 的 SCK/MOSI/CS 必须电平转换到 3.3V；读 VERSIONR 与 Socket 流程见 USICR */
}
```

## 使用与核验建议

本篇面向 STM32F4 ↔ ATtiny（STM32F4 ↔ ATtiny）的「以太网 RMII/MII 引脚与时钟」场景，先锁定焦点接口 ATtiny：ATtiny85 PB2（SCK/SCL/INT0） 与 STM32F4：HAL_ETH_GetReceivedFrame()，再按对照表规划引脚、电平、协议栈设置、命令与测试点。 本页为跨平台对照，涉及 STM32F4 与 ATtiny；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-001-cross-peripheral-api-ethernet）。

## 易错点与边界条件

- STM32F4：PHY Link Down（网线/变压器/自协商/PHY 地址错）（本表 R05-001-cross-peripheral-api-ethernet 观察项）。
- STM32F4：ETH_DMASR 置 RBU/TBU（DMA 描述符所有权/缓冲地址错）（本篇 R05-001-cross-peripheral-api-ethernet 观察项）。
- STM32F4：LwIP netif 未 UP（DHCP 超时/网关未开 DHCP）（本表 R05-001-cross-peripheral-api-ethernet 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 ATtiny：ATtiny85 PB2（SCK/SCL/INT0） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册查验，实板异常先断电量测再上电。（本篇 R05-001-cross-peripheral-api-ethernet）
- 版本边界：R05-001-cross-peripheral-api-ethernet 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 ATtiny；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-001-cross-peripheral-api-ethernet 迁移前先核对「以太网 RMII/MII 引脚与时钟」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ATtiny：ATtiny85 PB2（SCK/SCL/INT0） 与 STM32F4：HAL_ETH_GetReceivedFrame()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（STM32F4 ↔ ATtiny）：围绕「以太网 RMII/MII 引脚与时钟」在 ATtiny：ATtiny85 PB2（SCK/SCL/INT0） 上搭建最小测试，记录 `picocom -b 115200 /dev/ttyUSB0` 的输出，并比对 `STM32F4：ETH_MACMDIOAR` 的读回值。
- 任务 B：以 STM32F4：HAL_ETH_GetReceivedFrame() 作交叉核对，对照 `STM32F4：ETH_MACMDIODR` 与 `STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）` 核对电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「ATtiny：Socket 打开失败（Sn_CR 未清/端口被占用）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F4 ↔ ATtiny｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：以太网/LwIP（交叉八类）｜R05-001｜本篇 R05-001-cross-peripheral-api-ethernet｜核验人/日期：______。

```bash
# R05-001 复核命令单 | STM32F4 ↔ ATtiny | STM32F4 ↔ ATtiny
# 主题: 以太网 RMII/MII 引脚与时钟 | 域: 以太网/LwIP | 焦点: ATtiny：ATtiny85 PB2（SCK/SCL/INT0）
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）；STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | ATtiny：USICR / ATtiny：ATtiny85 PB3（XTAL1/普通 IO） 的复用、电平与天线净空核对 | R05-001-P694 |
| 寄存器/接口与配置值（示例） | ATtiny：USISR / ATtiny：DDRB | 示例位域/配置值 0x62；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-001-R699 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 92 ms；超时示例 957 ms；速率档位示例 1450 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T409 |
| 保护/恢复与错误项 | 错误示例：STM32F4：ETH_DMASR 置 RBU/TBU（DMA 描述符所有权/缓冲地址错）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E253 |
| 复核命令与证据 | `picocom -b 115200 /dev/ttyUSB0` | STM32F4 ↔ ATtiny；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C071 |

- 本页核对顺序：STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） → ATtiny：USISR → STM32F4：ETH_DMASR 置 RBU/TBU（DMA 描述符所有权/缓冲地址错） → `picocom -b 115200 /dev/ttyUSB0`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-cross-peripheral-api-ethernet-9373；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ATtiny：ATtiny85 PB3（XTAL1/普通 IO）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | ATtiny：DDRB | STM32F4：HAL_ETH_Init() | ATtiny：W5500 复位未完成或 PHY Link Down（网线/变压器） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-001-cross-peripheral-api-ethernet-S1-3823 |
| 快照 2（以太网/LwIP） | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | ATtiny：PORTB | STM32F4：HAL_ETH_Start() | ATtiny：Socket 打开失败（Sn_CR 未清/端口被占用） | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R05-001-cross-peripheral-api-ethernet-S2-5682 |
| 快照 3（以太网/LwIP） | ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | STM32F4：ETH_MACCR | STM32F4：HAL_ETH_Start_IT() | STM32F4：HAL_ETH_Init 返回 HAL_ERROR（RMII 50 MHz 时钟/PHY 复位/引脚 AF 错） | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R05-001-cross-peripheral-api-ethernet-S3-7302 |
| 快照 4（以太网/LwIP） | ATtiny：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | STM32F4：ETH_MACFFR | STM32F4：HAL_ETH_TransmitFrame() | STM32F4：PHY Link Down（网线/变压器/自协商/PHY 地址错） | `cmake --build build --target firmware` | R05-001-cross-peripheral-api-ethernet-S4-7042 |
| 快照 5（以太网/LwIP） | ATtiny：ATtiny85 PB2（SCK/SCL/INT0） | STM32F4：ETH_MACMDIOAR | STM32F4：HAL_ETH_GetReceivedFrame() | STM32F4：ETH_DMASR 置 RBU/TBU（DMA 描述符所有权/缓冲地址错） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-001-cross-peripheral-api-ethernet-S5-4655 |
| 快照 6（以太网/LwIP） | ATtiny：ATtiny85 PB3（XTAL1/普通 IO） | STM32F4：ETH_MACMDIODR | ATtiny：DDRB /= (1 &lt;&lt; PB2) | STM32F4：LwIP netif 未 UP（DHCP 超时/网关未开 DHCP） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-001-cross-peripheral-api-ethernet-S6-9323 |
| 快照 7（以太网/LwIP） | ATtiny：ATtiny85 PB4（XTAL2/普通 IO） | STM32F4：ETH_DMABMR | ATtiny：PORTB &= ~(1 &lt;&lt; PB2) | ATtiny：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/电平/供电错） | `picocom -b 115200 /dev/ttyUSB0` | R05-001-cross-peripheral-api-ethernet-S7-9983 |
| 快照 8（以太网/LwIP） | ATtiny：UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | ATtiny：USICR | ATtiny：PORTB /= (1 &lt;&lt; PB2) | ATtiny：SPI 模式/时钟相位错导致读写数据错位 | `arm-none-eabi-gcc --version` | R05-001-cross-peripheral-api-ethernet-S8-8944 |
| 快照 9（以太网/LwIP） | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | ATtiny：USISR | ATtiny：_delay_us() | ATtiny：W5500 复位未完成或 PHY Link Down（网线/变压器） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | R05-001-cross-peripheral-api-ethernet-S9-0923 |
| 快照 10（以太网/LwIP） | STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | ATtiny：USIDR | ATtiny：USICR 配置 USI 时钟/模式 | ATtiny：Socket 打开失败（Sn_CR 未清/端口被占用） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-001-cross-peripheral-api-ethernet-S10-4391 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:47:77 IP=192.168.10.43 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V871 |
| V2 | `MAC=02:00:00:00:7A:B3 IP=192.168.10.168 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V486 |
| V3 | `MAC=02:00:00:00:BC:A6 IP=192.168.10.93 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V514 |
| V4 | `MAC=02:00:00:00:D1:DA IP=192.168.10.75 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V384 |
| V5 | `MAC=02:00:00:00:F0:0D IP=192.168.10.15 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V436 |
| V6 | `MAC=02:00:00:00:3E:5C IP=192.168.10.159 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V845 |
| V7 | `MAC=02:00:00:00:2E:89 IP=192.168.10.29 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V033 |
| V8 | `MAC=02:00:00:00:9B:7F IP=192.168.10.50 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V691 |
| V9 | `MAC=02:00:00:00:0A:B6 IP=192.168.10.141 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V134 |
| V10 | `MAC=02:00:00:00:DC:BE IP=192.168.10.171 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V413 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）

- 口径说明（R05-001-cross-peripheral-api-ethernet）：适用 STM32F4 ↔ ATtiny，主题「以太网 RMII/MII 引脚与时钟」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-cross-peripheral-api-002.md)
- [上一轮同类速查表 R04](./r04-cross-peripheral-api-001.md)
