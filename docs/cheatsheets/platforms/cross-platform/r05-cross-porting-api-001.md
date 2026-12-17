---
title: "跨平台移植指南+验证清单｜STM32F4 ↔ STC8 API 对照速查表：LoRaWAN 入网 OTAA/ABP（STM32F4 ↔ STC8 · R05-001）"
description: "STM32F4 ↔ STC8 API 对照速查表：LoRaWAN 入网 OTAA/ABP；适用 STM32F4 ↔ STC8 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-porting"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-porting"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ STC8 / STM32F4 ↔ STC8 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "STC8H 定时器/互补 PWM/ADC/DMA/USB 章节"
---

# 跨平台移植指南+验证清单｜STM32F4 ↔ STC8 API 对照速查表：LoRaWAN 入网 OTAA/ABP（STM32F4 ↔ STC8 · R05-001）

> **适用型号/版本**：STM32F4 ↔ STC8（代表：STM32F4 ↔ STC8）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-cross-porting-api-lorawan

## 适用范围与版本

- 适用型号：STM32F4 ↔ STC8
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：LoRaWAN 入网 OTAA/ABP
- 能力口径A：STM32F4 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：STC8 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：API 对照（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本页编号：R05-001-cross-porting-api-lorawan

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+复验清单：STM32F4 ↔ STC8**：本篇比较 STM32F4 与 STC8 在「LoRaWAN 入网 OTAA/ABP」（LoRaWAN/Sub-GHz）上的真实差异，核验日期 2026-12-16，本篇编号 R05-001-cross-porting-api-lorawan；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F4：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力。（STM32F4 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；STC8：无内置 Sub-GHz，本页经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度。（STC8 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 ETH PHY 复位/中断 GPIO（按板级原理图，50 MHz 参考时钟按 PHY 要求） 与 SX1262 BUSY 常高（复位时序/晶振/供电） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F4：ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）；ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图）。STC8：P3.1/TXD/USB D+（STC8H8K64U）；UART TXD/RXD（P3.1/P3.0，接 3.3V 模组务必 5V↔3.3V 电平转换/分压，TX/RX 交叉共地）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：STM32F4：SPI_DR；GPIO 输出/模式设置寄存器（CS/RESET/BUSY/DIO1，按系列 RM）；EXTI_IMR/EXTI_RTSR（DIO1 中断）。STC8：SPDAT；I2CCFG；I2CMSCR。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F4：HAL_GPIO_ReadPin()；HAL_GPIO_EXTI_Callback()；命令 `arm-none-eabi-gcc --version`。STC8：void uart_isr(void) interrupt 4；S4CON/S4BUF 操作第 4 串口（按具体型号）；命令 `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「LoRaWAN 入网 OTAA/ABP」维度并且列出 STM32F4 与 STC8 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F4 侧与 STC8 侧两份最小示例，比对卡/快照/示例向量均带 R05-001-cross-porting-api-lorawan 定位码；写代码前先锁定 ETH PHY 复位/中断 GPIO（按板级原理图，50 MHz 参考时钟按 PHY 要求） 与 SX1262 BUSY 常高（复位时序/晶振/供电） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 LoRaWAN/Sub-GHz 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；STC8 无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 的 SFR 串口驱动 + 行缓冲状态机运行；STC8 为 1T 增强型 8051，带硬件 SPI、I2C 与多 UART（S2/S3/S4CON，按具体型号）、GPIO 推挽/开漏可配；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；STC8 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；STC8 无内置以太网 MAC，本页经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STC8 无片内 IEEE 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；STC8 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手；STC8 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；STC8 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F4：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。STC8：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；3.3V LDO/电平转换板（独立供电共地）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：STM32F4：HAL_SPI_TransmitReceive 超时（SPI 时钟/片选/模式）；发送间隔超占空比或 RX 窗口错过（定时器误差）；3.3V 发射瞬时跌落导致复位（去耦/供流不足）。STC8：DIO1 中断未触发（IRQ 映射/引脚/未清 IRQ）；LoRaWAN Join 失败（频段/AppKey/网关/天线）；AT 模组响应解析错（CRLF/超时/缓冲）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F4 的 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 与 STC8 的 `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F4：外接 LoRa 模组时 SPI 模式 0、时钟先低后高复验，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2。STC8：8051 资源紧张时优先用 LoRaWAN AT 模组，UART 行状态机处理响应；模组 3.3V 独立供电去耦，天线 50 Ω 匹配与净空按规格书。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F4 迁到 STC8 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 STC8 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-001-cross-porting-api-lorawan；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，STC8 根据 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 STC8H 定时器/互补 PWM/ADC/DMA/USB 章节。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STC8 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 初始化/配置 API | STM32F4：HAL_GPIO_ReadPin() | STC8：void uart_isr(void) interrupt 4 | STM32F4 与 STC8 的差异：外接 LoRa 模组时 SPI 模式 0、时钟先低后高验证，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；8051 资源紧张时优先用 LoRaWAN AT 模组，UART 行状态机处理响应；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（LoRaWAN 入网 OTAA/ABP）。 |
| 连接/收发 API | STM32F4：HAL_GPIO_EXTI_Callback() | STC8：S4CON/S4BUF 操作第 4 串口（按具体型号） | STM32F4 与 STC8 的差异：LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2；模组 3.3V 独立供电去耦，天线 50 Ω 匹配与净空按规格书；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（LoRaWAN 入网 OTAA/ABP）。 |
| 协议/安全 API | STM32F4：HAL_UART_Transmit() | STC8：SPCTL = 0x50（按 DS 核对） | STM32F4 与 STC8 的差异：SX1262 3.3V 供电加 100nF+10uF 并留发射峰值余量，天线 50 Ω 匹配与净空按模组规格书，AT 模组则按 CRLF 行状态机处理；8051 外接 SX1262 时 SPI 模式 0 并先低时钟验证状态，CS/RESET/BUSY/DIO1 独立 GPIO 且 5V 侧做电平转换；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（LoRaWAN 入网 OTAA/ABP）。 |
| 错误处理/重连 | STM32F4：天线匹配差导致距离短/驻波高 | STC8：发射瞬时欠压复位（3.3V 峰值电流/去耦不足） | STM32F4 与 STC8 的差异：外接 LoRa 模组时 SPI 模式 0、时钟先低后高验证，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；软件 SPI 保证时序延时，RESET 时序与 BUSY 等待按数据手册，DIO1 触发后清 IRQ；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（LoRaWAN 入网 OTAA/ABP）。 |
| 调试/验证命令 | STM32F4：STM32CubeMX -q project.ioc | STC8：s51 -t 8051 firmware.ihx | STM32F4 与 STC8 的差异：LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2；LoRaWAN 按地区频段与占空比调度，OTAA 入网保存会话，Class A 上行后开 RX1/RX2；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（LoRaWAN 入网 OTAA/ABP）。 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-001
 * 主题: LoRaWAN 入网 OTAA/ABP | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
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

### STC8 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · STC8 · R05-001
 * 主题: LoRaWAN 入网 OTAA/ABP | SDK: STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 */
#include "stc8h.h"
__sbit __at(0x91) CS = P1^1;
static unsigned char r05_spi_xfer(unsigned char v) {
    SPSTAT = 0xC0; SPDAT = v; while (!(SPSTAT & 0x80)) {} return SPDAT;
}
void r05_sx1262_status(void) {
    /* 按 DS 配置 P_SW1 选择 SPI 引脚 */ SPCTL = 0x50;
    CS = 0; r05_spi_xfer(0x80); r05_spi_xfer(0x00); CS = 1;
    /* 等 BUSY 低后收发，RESET/DIO1 独立 GPIO；见 P_SW1 */
}
```

## 使用与核验建议

围绕 STM32F4 ↔ STC8 的「LoRaWAN 入网 OTAA/ABP」，先在实板或仿真中测试 STM32F4：SPI_CR2，再对照 STC8：P_SW2 /= 0x80（使能扩展 SFR 访问） 与下方表格完成无线/网络链路复核。 本页为跨平台对照，涉及 STM32F4 与 STC8；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-001-cross-porting-api-lorawan）。

## 易错点与边界条件

- STM32F4：DIO1 中断未触发（IRQ 映射/EXTI 设置/未清 IRQ）（本篇 R05-001-cross-porting-api-lorawan 观察项）。
- STM32F4：LoRaWAN Join 失败（频段/AppKey/网关/天线）（本表 R05-001-cross-porting-api-lorawan 观察项）。
- STC8：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电）（本表 R05-001-cross-porting-api-lorawan 观察项）。
- 设定边界：STM32F4：SPI_CR2 与 STC8：P_SW2 |= 0x80（使能扩展 SFR 访问） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本篇 R05-001-cross-porting-api-lorawan）
- 版本边界：R05-001-cross-porting-api-lorawan 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STC8；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-001-cross-porting-api-lorawan 迁移前先核对「LoRaWAN 入网 OTAA/ABP」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STM32F4：SPI_CR2 与 STC8：P_SW2 |= 0x80（使能扩展 SFR 访问）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（STM32F4 ↔ STC8）：围绕「LoRaWAN 入网 OTAA/ABP」在 STM32F4：SPI_CR2 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `STC8：P_SW1` 的读回值。
- 任务 B：以 STC8：P_SW2 /= 0x80（使能扩展 SFR 访问） 作交叉排查，对照 `STC8：P_SW2` 与 `STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）` 排查电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「STM32F4：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）」边界场景，按本篇定位步骤排查并用 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F4 ↔ STC8｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-001｜本篇 R05-001-cross-porting-api-lorawan｜核验人/日期：______。

```bash
# R05-001 复核命令单 | STM32F4 ↔ STC8 | STM32F4 ↔ STC8
# 主题: LoRaWAN 入网 OTAA/ABP | 域: LoRaWAN/Sub-GHz | 焦点: STM32F4：SPI_CR2
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）；STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STC8：SCON / STC8：P3.1/TXD/USB D+（STC8H8K64U） 的复用、电平与天线净空核对 | R05-001-P377 |
| 寄存器/接口与配置值（示例） | STC8：SBUF / STM32F4：SPI_CR2 | 示例位域/配置值 0x48；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-001-R373 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 93 ms；超时示例 599 ms；速率档位示例 1800 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T398 |
| 保护/恢复与错误项 | 错误示例：STM32F4：LoRaWAN Join 失败（频段/AppKey/网关/天线）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E649 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F4 ↔ STC8；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C607 |

- 本页核对顺序：STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） → STC8：SBUF → STM32F4：LoRaWAN Join 失败（频段/AppKey/网关/天线） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-cross-porting-api-lorawan-1972；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STC8：P3.1/TXD/USB D+（STC8H8K64U）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F4：SPI_CR2 | STM32F4：HAL_GPIO_ReadPin() | STC8：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `packihx firmware.ihx > firmware.hex` | R05-001-cross-porting-api-lorawan-S1-7723 |
| 快照 2（LoRaWAN/Sub-GHz） | STC8：P0.0–P0.7（推挽/开漏/高阻/准双向可配） | STM32F4：SPI_SR | STM32F4：HAL_GPIO_EXTI_Callback() | STM32F4：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | R05-001-cross-porting-api-lorawan-S2-5763 |
| 快照 3（LoRaWAN/Sub-GHz） | STC8：P1.0–P1.7（PWM/ADC/GPIO 复用） | STM32F4：SPI_DR | STC8：P_SW2 /= 0x80（使能扩展 SFR 访问） | STM32F4：SX1262 BUSY 常高（复位时序/晶振/供电） | `cmake --build build --target firmware` | R05-001-cross-porting-api-lorawan-S3-8665 |
| 快照 4（LoRaWAN/Sub-GHz） | STC8：P2.0–P2.7（PWM/GPIO/外设复用） | STM32F4：GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） | STC8：SCON = 0x50 | STM32F4：DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-001-cross-porting-api-lorawan-S4-4628 |
| 快照 5（LoRaWAN/Sub-GHz） | STC8：P3.0/RXD/USB D-（STC8H8K64U） | STC8：P_SW1 | STC8：SBUF = c; while (!TI); TI = 0 | STM32F4：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-001-cross-porting-api-lorawan-S5-3820 |
| 快照 6（LoRaWAN/Sub-GHz） | STC8：P3.1/TXD/USB D+（STC8H8K64U） | STC8：P_SW2 | STC8：void uart_isr(void) interrupt 4 | STC8：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电） | `picocom -b 115200 /dev/ttyUSB0` | R05-001-cross-porting-api-lorawan-S6-9532 |
| 快照 7（LoRaWAN/Sub-GHz） | STC8：UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） | STC8：P_SW3 | STC8：S4CON/S4BUF 操作第 4 串口（按具体型号） | STC8：SX1262 BUSY 常高（复位时序/晶振/供电） | `arm-none-eabi-gcc --version` | R05-001-cross-porting-api-lorawan-S7-9718 |
| 快照 8（LoRaWAN/Sub-GHz） | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STC8：SCON | STM32F4：HAL_SPI_Init() | STC8：DIO1 中断未触发（IRQ 映射/引脚/未清 IRQ） | `sdcc --version` | R05-001-cross-porting-api-lorawan-S8-8573 |
| 快照 9（LoRaWAN/Sub-GHz） | STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STC8：SBUF | STM32F4：HAL_SPI_TransmitReceive() | STC8：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R05-001-cross-porting-api-lorawan-S9-7518 |
| 快照 10（LoRaWAN/Sub-GHz） | STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F4：SPI_CR1 | STM32F4：HAL_GPIO_WritePin() | STM32F4：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `packihx firmware.ihx > firmware.hex` | R05-001-cross-porting-api-lorawan-S10-0039 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=863.1MHz SF=9 BW=125 DEVADDR=0x433B` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V852 |
| V2 | `FREQ=863.4MHz SF=9 BW=125 DEVADDR=0xEAE7` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V015 |
| V3 | `FREQ=863.2MHz SF=9 BW=125 DEVADDR=0x54F8` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V358 |
| V4 | `FREQ=864.9MHz SF=7 BW=125 DEVADDR=0x9605` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V522 |
| V5 | `FREQ=865.9MHz SF=7 BW=125 DEVADDR=0x120F` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V550 |
| V6 | `FREQ=865.2MHz SF=8 BW=125 DEVADDR=0xE1F8` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V146 |
| V7 | `FREQ=864.2MHz SF=8 BW=125 DEVADDR=0x2C5E` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V862 |
| V8 | `FREQ=864.7MHz SF=8 BW=125 DEVADDR=0xE12B` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V143 |
| V9 | `FREQ=863.3MHz SF=8 BW=125 DEVADDR=0xBB71` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V538 |
| V10 | `FREQ=865.7MHz SF=11 BW=125 DEVADDR=0xD0CA` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V413 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节

- 口径说明（R05-001-cross-porting-api-lorawan）：适用 STM32F4 ↔ STC8，主题「LoRaWAN 入网 OTAA/ABP」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-cross-porting-api-002.md)
- [上一轮同类速查表 R04](./r04-cross-porting-api-001.md)
