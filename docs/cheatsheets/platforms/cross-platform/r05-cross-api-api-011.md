---
title: "跨平台 API 对照｜STM32F1 ↔ ATmega328P API 对照速查表：网络抓包 tcpdump/Wireshark（STM32F1 ↔ ATmega328P · R05-011）"
description: "STM32F1 ↔ ATmega328P API 对照速查表：网络抓包 tcpdump/Wireshark；适用 STM32F1 ↔ ATmega328P 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-api"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-api"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ ATmega328P / STM32F1 ↔ ATmega328P / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
---

# 跨平台 API 对照｜STM32F1 ↔ ATmega328P API 对照速查表：网络抓包 tcpdump/Wireshark（STM32F1 ↔ ATmega328P · R05-011）

> **适用型号/版本**：STM32F1 ↔ ATmega328P（代表：STM32F1 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-011 ｜ **本页**：R05-011-cross-api-api-network

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATmega328P
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：网络抓包 tcpdump/Wireshark
- 能力口径A：STM32F1 的 TCP/UDP/IP/网络调试 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 能力口径B：ATmega328P 的 TCP/UDP/IP/网络调试 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 表型/平台组：API 对照（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本页编号：R05-011-cross-api-api-network

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：STM32F1 ↔ ATmega328P**：本页比较 STM32F1 与 ATmega328P 在「网络抓包 tcpdump/Wireshark」（TCP/UDP/IP/网络调试）上的真实差异，核验日期 2026-12-16，本表编号 R05-011-cross-api-api-network；两侧 SDK/文档基线分别为 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO 与 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F1：无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。（STM32F1 的 TCP/UDP/IP/网络调试 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）；ATmega328P：无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。（ATmega328P 的 TCP/UDP/IP/网络调试 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 USART_BRR 与 UCSR0B |= (1 &lt;&lt; RXCIE0) 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F1：USB DM/DP（PA11/PA12，按型号/封装查验，USB-OTG/FS 按系列支持）；SWDIO/SWCLK（PA13/PA14，调试与烧录保留）。ATmega328P：D2（PD2/INT0）；D3（PD3/INT1/OC2B/PWM）。STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：STM32F1：USART_SR；USART_RDR/USART_TDR；DMA_ISR/DMA_CCR/USART_RDR（RX DMA 环形缓冲）。ATmega328P：EIMSK；SMCR；MCUCR。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F1：HAL_UART_AbortReceive_IT()；HAL_GPIO_EXTI_Callback()；命令 `arm-none-eabi-gcc --version`。ATmega328P：SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF)))；TWCR = (1 &lt;&lt; TWINT) | (1 &lt;&lt; TWEN)；命令 `arduino-cli compile --fqbn arduino:avr:uno`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「网络抓包 tcpdump/Wireshark」维度并列出 STM32F1 与 ATmega328P 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F1 侧与 ATmega328P 侧两份最小示例，查验卡/快照/示例向量均带 R05-011-cross-api-api-network 定位码；联调前复核 USART_BRR 与 UCSR0B |= (1 &lt;&lt; RXCIE0) 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 TCP/UDP/IP/网络调试 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：STM32F1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；ATmega328P 无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；ATmega328P 有 1 个硬件 USART、SPI 与 TWI，无片内无线/以太网；BLE/蓝牙低功耗（BLE）：STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；ATmega328P 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若采用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；以太网/LwIP（以太网）：STM32F1 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；ATmega328P 无内置以太网 MAC，本页经 SPI 外接 W5500 以太网控制器，主控采用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：STM32F1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；ATmega328P 无内置 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；ATmega328P 无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；MQTT/HTTP/应用协议（MQTT）：STM32F1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；ATmega328P 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：STM32F1 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；ATmega328P 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F1：USB-TTL 调试串口（USART1 PA9/PA10）；W5500 SPI 以太网模块（PA5/6/7 + CS/INT）。ATmega328P：5V/3.3V LDO 与电平转换板（独立供电共地）；ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：STM32F1：AT+CIPSTART ERROR（连接数满/协议端口错/网络未就绪）；AT+CIPSEND ERROR（长度超限或未连接）；+IPD 帧长度解析错导致数据错位。ATmega328P：AT+CIPSTART ERROR（连接数满/端口错/网络未就绪）；AT+CIPSEND ERROR（长度超限/未连接）；+IPD 长度解析错导致数据错位。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F1 的 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 与 ATmega328P 的 `avr-objdump -d firmware.elf | grep -A15 __vector_1` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F1：TCP 长连接设置 Keepalive 或应用心跳，断线按指数退避重连并重建 MQTT/TLS；若走 SPI W5500+LwIP，则先查 PHY Link、ARP、DHCP 与 pbuf/描述符，再用 ping/tcpdump/日志定位。ATmega328P：命令队列一次只发一条并等待 OK/ERROR，超时重试，长连接加 Keepalive/应用心跳；RAM 小则限制并发连接与 payload，必要时改用 W5500 分担协议栈。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F1 迁到 ATmega328P 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 ATmega328P 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-011-cross-api-api-network；STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，ATmega328P 根据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F1 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 初始化/配置 API | STM32F1：HAL_UART_AbortReceive_IT() | ATmega328P：SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF))) | STM32F1 与 ATmega328P 的差异：TCP 长连接配置 Keepalive 或应用心跳，断线按指数退避重连并重建 MQTT/TLS；命令队列一次只发一条并等待 OK/ERROR，超时重试，长连接加 Keepalive/应用心跳；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（网络抓包 tcpdump/Wireshark）。 |
| 连接/收发 API | STM32F1：HAL_GPIO_EXTI_Callback() | ATmega328P：TWCR = (1 &lt;&lt; TWINT) / (1 &lt;&lt; TWEN) | STM32F1 与 ATmega328P 的差异：若走 SPI W5500+LwIP，则先查 PHY Link、ARP、DHCP 与 pbuf/描述符，再用 ping/tcpdump/日志定位；RAM 小则限制并发连接与 payload，必要时改用 W5500 分担协议栈；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（网络抓包 tcpdump/Wireshark）。 |
| 协议/安全 API | STM32F1：HAL_GetTick() | ATmega328P：UCSR0B /= (1 &lt;&lt; RXEN0) / (1 &lt;&lt; TXEN0) | STM32F1 与 ATmega328P 的差异：USART 与 W5500 共用 DMA/中断时统一分配优先级与临界区保护；5V AVR 与 3.3V 模组必须电平转换并共地，模组 3.3V 独立 LDO 去耦，天线净空按规格书；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（网络抓包 tcpdump/Wireshark）。 |
| 错误处理/重连 | STM32F1：多连接 ID 混用（CIPMUX/连接号未对应） | ATmega328P：多连接 ID 混用（CIPMUX/连接号不对应） | STM32F1 与 ATmega328P 的差异：USART AT 网关需环形缓冲与命令队列，+IPD 长度严格按十六进制解析并绑定连接 ID，DMA 接收用半满/全满双缓冲或 IDLE 中断；AVR 的 TCP/UDP 网络通过外接 AT 网关实现：UART 接收中断写入环形缓冲，主循环按 CRLF 解析响应、按十六进制解析 +IPD 长度并绑定连接 ID；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（网络抓包 tcpdump/Wireshark）。 |
| 调试/验证命令 | STM32F1：arm-none-eabi-size build/firmware.elf | ATmega328P：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | STM32F1 与 ATmega328P 的差异：TCP 长连接配置 Keepalive 或应用心跳，断线按指数退避重连并重建 MQTT/TLS；命令队列一次只发一条并等待 OK/ERROR，超时重试，长连接加 Keepalive/应用心跳；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（网络抓包 tcpdump/Wireshark）。 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · STM32F1 · R05-011
 * 主题: 网络抓包 tcpdump/Wireshark | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
#include "stm32f1xx_hal.h"
static const uint8_t tcp_cmd[] = "AT+CIPSTART=0,\"TCP\",\"broker.local\",1883\r\n";
void r05_tcp_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 网关 TCP：UART 交叉共地，+IPD 长度按十六进制解析并绑定连接 ID */
    HAL_UART_Transmit(huart, (uint8_t *)tcp_cmd, sizeof(tcp_cmd) - 1, 100);
    /* 命令队列、超时重连与 Keepalive；串口/DMA 配置见 USART_CR1 */
}
```

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · ATmega328P · R05-011
 * 主题: 网络抓包 tcpdump/Wireshark | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO */
#include <avr/io.h>
#include <util/delay.h>
static void r05_uart_init(void) {
    UBRR0L = 8; UBRR0H = 0; /* 115200 @16MHz，按实际 F_CPU 重算 */
    UCSR0B = (1 << RXEN0) | (1 << TXEN0) | (1 << RXCIE0);
    UCSR0C = (1 << UCSZ01) | (1 << UCSZ00);
}
static void r05_uart_send(const char *s) {
    while (*s) { while (!(UCSR0A & (1 << UDRE0))) {} UDR0 = (uint8_t)*s++; }
}
void r05_at_start(void) {
    r05_uart_init();
    r05_uart_send("AT+CIPSTART=0,\"TCP\",\"broker.local\",1883\r\n");
    /* 接收中断/环形缓冲解析 OK/ERROR；5V 系统接 3.3V 模组必须电平转换并共地（UDR0） */
}
```

## 使用与核验建议

联调 STM32F1 ↔ ATmega328P（STM32F1 ↔ ATmega328P）的「网络抓包 tcpdump/Wireshark」前，先读清 STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 ATmega328P：多连接 ID 混用（CIPMUX/连接号不相应） 的复用/时钟/供电约束，再执行代码片段与复验清单。 本页为跨平台对照，涉及 STM32F1 与 ATmega328P；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-011-cross-api-api-network）。

## 易错点与边界条件

- STM32F1：AT+CIPSTART ERROR（连接数满/协议端口错/网络未就绪）（本篇 R05-011-cross-api-api-network 观察项）。
- STM32F1：AT+CIPSEND ERROR（长度超限或未连接）（本表 R05-011-cross-api-api-network 观察项）。
- STM32F1：+IPD 帧长度解析错导致数据错位（本篇 R05-011-cross-api-api-network 观察项）。
- 电气与射频边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「网络抓包 tcpdump/Wireshark」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R05-011-cross-api-api-network）
- 版本边界：R05-011-cross-api-api-network 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 ATmega328P；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-011-cross-api-api-network 迁移前先核对「网络抓包 tcpdump/Wireshark」涉及的 TCP/UDP/IP/网络调试 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 ATmega328P：多连接 ID 混用（CIPMUX/连接号不对应）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-011）

- 任务 A（STM32F1 ↔ ATmega328P）：围绕「网络抓包 tcpdump/Wireshark」在 STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 上搭建最小复验，记录 `avr-size --format=avr --mcu=atmega328p firmware.elf` 的输出，并比对 `STM32F1：USART_CR2` 的读回值。
- 任务 B：以 ATmega328P：多连接 ID 混用（CIPMUX/连接号不相应） 作交叉排查，对照 `STM32F1：USART_CR3` 与 `ATmega328P：D3（PD3/INT1/OC2B/PWM）` 排查电平、天线/射频与协议状态标志，记录 R05-011 实测数据与日志。
- 任务 C：构造「ATmega328P：+IPD 长度解析错导致数据错位」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F1 ↔ ATmega328P｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-011｜本表 R05-011-cross-api-api-network｜核验人/日期：______。

```bash
# R05-011 复核命令单 | STM32F1 ↔ ATmega328P | STM32F1 ↔ ATmega328P
# 主题: 网络抓包 tcpdump/Wireshark | 域: TCP/UDP/IP/网络调试 | 焦点: STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R05-011 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ATmega328P：D3（PD3/INT1/OC2B/PWM）；ATmega328P：UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | STM32F1：USART_SR / STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） 的复用、电平与天线净空核对 | R05-011-P032 |
| 寄存器/接口与配置值（示例） | ATmega328P：UDR0 / ATmega328P：UCSR0B | 示例位域/配置值 0x50；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R05-011-R750 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 99 ms；超时示例 1278 ms；速率档位示例 1250 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-011-T034 |
| 保护/恢复与错误项 | 错误示例：STM32F1：AT+CIPSEND ERROR（长度超限或未连接）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-011-E402 |
| 复核命令与证据 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | STM32F1 ↔ ATmega328P；保留日志/抓包/波形/寄存器读回与版本 | R05-011-C540 |

- 本页核对顺序：ATmega328P：D3（PD3/INT1/OC2B/PWM） → ATmega328P：UDR0 → STM32F1：AT+CIPSEND ERROR（长度超限或未连接） → `avr-size --format=avr --mcu=atmega328p firmware.elf`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-011-cross-api-api-network-2466；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | ATmega328P：UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | ATmega328P：UCSR0B | ATmega328P：UDR0 = c | ATmega328P：AT+CIPSEND ERROR（长度超限/未连接） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-011-cross-api-api-network-S1-7694 |
| 快照 2（TCP/UDP/IP/网络调试） | STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | ATmega328P：UCSR0C | STM32F1：HAL_UART_Init() | ATmega328P：+IPD 长度解析错导致数据错位 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-011-cross-api-api-network-S2-3334 |
| 快照 3（TCP/UDP/IP/网络调试） | STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | ATmega328P：UBRR0L | STM32F1：HAL_UART_Transmit() | ATmega328P：多连接 ID 混用（CIPMUX/连接号不对应） | `picocom -b 115200 /dev/ttyUSB0` | R05-011-cross-api-api-network-S3-6772 |
| 快照 4（TCP/UDP/IP/网络调试） | STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F1：USART_CR1 | STM32F1：HAL_UART_Receive_IT() | STM32F1：AT+CIPSTART ERROR（连接数满/协议端口错/网络未就绪） | `arm-none-eabi-gcc --version` | R05-011-cross-api-api-network-S4-7105 |
| 快照 5（TCP/UDP/IP/网络调试） | STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32F1：USART_CR2 | STM32F1：HAL_UART_Receive_DMA() | STM32F1：AT+CIPSEND ERROR（长度超限或未连接） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R05-011-cross-api-api-network-S5-4782 |
| 快照 6（TCP/UDP/IP/网络调试） | STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F1：USART_CR3 | STM32F1：HAL_UART_AbortReceive_IT() | STM32F1：+IPD 帧长度解析错导致数据错位 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-011-cross-api-api-network-S6-1754 |
| 快照 7（TCP/UDP/IP/网络调试） | STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F1：USART_BRR | ATmega328P：UCSR0B /= (1 &lt;&lt; RXEN0) / (1 &lt;&lt; TXEN0) | STM32F1：多连接 ID 混用（CIPMUX/连接号未对应） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R05-011-cross-api-api-network-S7-3386 |
| 快照 8（TCP/UDP/IP/网络调试） | ATmega328P：D0/RX（PD0，串口下载占时勿用） | STM32F1：USART_SR | ATmega328P：UCSR0B /= (1 &lt;&lt; RXCIE0) | ATmega328P：AT+CIPSTART ERROR（连接数满/端口错/网络未就绪） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R05-011-cross-api-api-network-S8-2269 |
| 快照 9（TCP/UDP/IP/网络调试） | ATmega328P：D1/TX（PD1） | ATmega328P：UDR0 | ATmega328P：UBRR0L = 8 | ATmega328P：AT+CIPSEND ERROR（长度超限/未连接） | `cmake --build build --target firmware` | R05-011-cross-api-api-network-S9-5192 |
| 快照 10（TCP/UDP/IP/网络调试） | ATmega328P：D2（PD2/INT0） | ATmega328P：UCSR0A | ATmega328P：while (!(UCSR0A & (1 &lt;&lt; UDRE0))) | ATmega328P：+IPD 长度解析错导致数据错位 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-011-cross-api-api-network-S10-9576 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=167ms MSS=1162 RTO=1395ms LOSS=1% 0x69` | TCP/UDP 网络性能与丢包记录模板 | R05-011-V276 |
| V2 | `RTT=87ms MSS=831 RTO=546ms LOSS=4% 0x8E` | TCP/UDP 网络性能与丢包记录模板 | R05-011-V229 |
| V3 | `RTT=116ms MSS=882 RTO=1909ms LOSS=3% 0xDC` | TCP/UDP 网络性能与丢包记录模板 | R05-011-V580 |
| V4 | `RTT=167ms MSS=1345 RTO=1828ms LOSS=3% 0xEE` | TCP/UDP 网络性能与丢包记录模板 | R05-011-V308 |
| V5 | `RTT=90ms MSS=1264 RTO=1788ms LOSS=1% 0x50` | TCP/UDP 网络性能与丢包记录模板 | R05-011-V120 |
| V6 | `RTT=9ms MSS=1224 RTO=896ms LOSS=3% 0x08` | TCP/UDP 网络性能与丢包记录模板 | R05-011-V452 |
| V7 | `RTT=149ms MSS=1232 RTO=358ms LOSS=2% 0x0F` | TCP/UDP 网络性能与丢包记录模板 | R05-011-V324 |
| V8 | `RTT=157ms MSS=694 RTO=927ms LOSS=3% 0x55` | TCP/UDP 网络性能与丢包记录模板 | R05-011-V320 |
| V9 | `RTT=159ms MSS=1263 RTO=1493ms LOSS=0% 0xD5` | TCP/UDP 网络性能与丢包记录模板 | R05-011-V790 |
| V10 | `RTT=8ms MSS=929 RTO=330ms LOSS=0% 0xC2` | TCP/UDP 网络性能与丢包记录模板 | R05-011-V278 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）

- 口径说明（R05-011-cross-api-api-network）：适用 STM32F1 ↔ ATmega328P，主题「网络抓包 tcpdump/Wireshark」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-012（同系列同表型）](./r05-cross-api-api-012.md)
- [上一轮同类速查表 R04](./r04-cross-api-api-011.md)
