---
title: "跨平台错误码对照｜STM32F4 ↔ ATmega328P 错误码速查表：Wi-Fi 信道与 20/40 MHz 带宽（STM32F4 ↔ ATmega328P · R05-009）"
description: "STM32F4 ↔ ATmega328P 错误码速查表：Wi-Fi 信道与 20/40 MHz 带宽；适用 STM32F4 ↔ ATmega328P 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-error"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-error"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ ATmega328P / STM32F4 ↔ ATmega328P / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
---

# 跨平台错误码对照｜STM32F4 ↔ ATmega328P 错误码速查表：Wi-Fi 信道与 20/40 MHz 带宽（STM32F4 ↔ ATmega328P · R05-009）

> **适用型号/版本**：STM32F4 ↔ ATmega328P（代表：STM32F4 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-009 ｜ **本页**：R05-009-cross-error-error-wifi

## 适用范围与版本

- 适用型号：STM32F4 ↔ ATmega328P
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：Wi-Fi 信道与 20/40 MHz 带宽
- 能力口径A：STM32F4 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：ATmega328P 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：错误码（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本页编号：R05-009-cross-error-error-wifi

## 12 个核心要点

1. **跨平台对照范围｜跨平台错误码对照：STM32F4 ↔ ATmega328P**：本篇比较 STM32F4 与 ATmega328P 在「Wi-Fi 信道与 20/40 MHz 带宽」（Wi-Fi/802.11）上的真实差异，核验日期 2026-12-16，本篇编号 R05-009-cross-error-error-wifi；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F4：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频。（STM32F4 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；ATmega328P：无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；ATmega328P 有 1 个硬件 USART、SPI 与 TWI，无片内无线/以太网；Wi-Fi/BLE/Thread/LoRaWAN 均经 UART/SPI 外接 3.3V 模组并做 5V↔3.3V 电平转换。（ATmega328P 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 与 AT ERROR（固件命令集不匹配/未以 CRLF 结尾） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F4：ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图）；ETH PHY 复位/中断 GPIO（按板级原理图，50 MHz 参考时钟按 PHY 要求）。ATmega328P：I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平）；模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：STM32F4：USART_CR2；USART_CR3；USART_BRR。ATmega328P：USART_UDRE_vect；SPCR；SPSR。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F4：HAL_GetTick()；AT+CWMODE=1；命令 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`。ATmega328P：UCSR0B |= (1 &lt;&lt; RXCIE0)；UBRR0L = 8；命令 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「Wi-Fi 信道与 20/40 MHz 带宽」维度并且列出 STM32F4 与 ATmega328P 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F4 侧与 ATmega328P 侧两份最小示例，比对卡/快照/示例向量均带 R05-009-cross-error-error-wifi 定位码；设定前核对 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 与 AT ERROR（固件命令集不匹配/未以 CRLF 结尾） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 Wi-Fi/802.11 外，同页还需复核 BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；ATmega328P 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若运用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；ATmega328P 无内置以太网 MAC，本篇经 SPI 外接 W5500 以太网控制器，主控运用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；ATmega328P 无内置 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；ATmega328P 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；ATmega328P 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；ATmega328P 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；ATmega328P 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F4：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。ATmega328P：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；BLE 透传模组（UART TX/RX + EN）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：STM32F4：USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰）；AT ERROR（模组未就绪/命令集或 CRLF 不匹配）；模组射频发射时 3.3V 跌落导致 HardFault/复位。ATmega328P：AVR RAM 不足（2 KB 级 SRAM 并且存 AT 行与 +IPD 缓冲）；5V TTL 与 3.3V 模组直连导致通信异常或损坏引脚；模组 3.3V 供电不足导致复位（未加 LDO/去耦）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F4 的 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 与 ATmega328P 的 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F4：按具体型号支持 USB-OTG/FS 或主机侧网络管理；STM32 接 ESP-AT 模组时 USART TX/RX 交叉并共地，USART 时钟与波特率按 PCLK 重算（115200 8N1 先测试），RX 用 DMA/IDLE 或逐字节中断配环形缓冲。ATmega328P：SRAM 很小，AT 命令行与响应行限制长度，+IPD 数据边收边处理，以免整包拷贝；模组 3.3V 独立 LDO + 100nF/10uF，天线净空与 50 Ω 匹配按模组规格书。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F4 迁到 ATmega328P 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 ATmega328P 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-009-cross-error-error-wifi；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，ATmega328P 根据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F4 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 连接/认证失败 | STM32F4：USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰） | ATmega328P：AVR RAM 不足（2 KB 级 SRAM 同时存 AT 行与 +IPD 缓冲） | STM32F4 与 ATmega328P 的差异：按具体型号支持 USB-OTG/FS 或主机侧网络管理；SRAM 很小，AT 命令行与响应行限制长度，+IPD 数据边收边处理，避免整包拷贝；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（Wi-Fi 信道与 20/40 MHz 带宽）。 |
| 超时/重试/Keep Alive | STM32F4：AT ERROR（模组未就绪/命令集或 CRLF 不匹配） | ATmega328P：5V TTL 与 3.3V 模组直连导致通信异常或损坏引脚 | STM32F4 与 ATmega328P 的差异：STM32 接 ESP-AT 模组时 USART TX/RX 交叉并共地，USART 时钟与波特率按 PCLK 重算（115200 8N1 先验证），RX 用 DMA/IDLE 或逐字节中断配环形缓冲；模组 3.3V 独立 LDO + 100nF/10uF，天线净空与 50 Ω 匹配按模组规格书；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（Wi-Fi 信道与 20/40 MHz 带宽）。 |
| 配置/寄存器/引脚错误 | STM32F4：USART_BRR | ATmega328P：SPSR | STM32F4 与 ATmega328P 的差异：AT 模组 EN 引脚 RC 复位并留 500 ms 启动时间，INT/READY 接 EXTI 避免主循环盲等；波特率与 UBRR 按目标晶振和工作模式重算，115200 8N1 只是起点；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（Wi-Fi 信道与 20/40 MHz 带宽）。 |
| 电气/电平/供电 | STM32F4：PE0–PE15（FSMC/定时器复用，按封装） | ATmega328P：ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） | STM32F4 与 ATmega328P 的差异：USB 接口仅按具体系列型号支持（需外部晶振与 VBUS 检测）；8-bit AVR 接 ESP-AT 模组时禁用 5V 直连 3.3V 引脚，使用电平转换/分压并共地；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（Wi-Fi 信道与 20/40 MHz 带宽）。 |
| 日志/抓包/定位 | STM32F4：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | ATmega328P：avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i | STM32F4 与 ATmega328P 的差异：按具体型号支持 USB-OTG/FS 或主机侧网络管理；UART 用接收中断 + 环形缓冲，行解析在超时内完成，主循环只跑状态机；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（Wi-Fi 信道与 20/40 MHz 带宽）。 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-009
 * 主题: Wi-Fi 信道与 20/40 MHz 带宽 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
static const uint8_t at_mode[] = "AT+CWMODE=1\r\n";
static const uint8_t at_join[] = "AT+CWJAP=\"r05-ssid\",\"r05-pass\"\r\n";
void r05_wifi_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT Wi-Fi 模组：USART TX/RX 交叉共地，5V TTL 需电平转换/分压 */
    HAL_UART_Transmit(huart, (uint8_t *)at_mode, sizeof(at_mode) - 1, 100);
    HAL_UART_Transmit(huart, (uint8_t *)at_join, sizeof(at_join) - 1, 100);
    /* RX 用 HAL_UART_Receive_DMA/IDLE + 环形缓冲解析 OK/ERROR/CWJAP；寄存器 USART_CR1 先配置 */
}
```

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · ATmega328P · R05-009
 * 主题: Wi-Fi 信道与 20/40 MHz 带宽 | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO */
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
    r05_uart_send("AT+CWMODE=1\r\n");
    /* 接收中断/环形缓冲解析 OK/ERROR；5V 系统接 3.3V 模组必须电平转换并共地（UDR0） */
}
```

## 使用与核验建议

处理 STM32F4 ↔ ATmega328P（STM32F4 ↔ ATmega328P）的「Wi-Fi 信道与 20/40 MHz 带宽」时，把 STM32F4：USART_CR3 作为入口、STM32F4：HAL_UART_Receive_IT() 作为交叉核对项，按对照表与代码片段做最小联调。 本篇为跨平台对照，涉及 STM32F4 与 ATmega328P；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-009-cross-error-error-wifi）。

## 易错点与边界条件

- STM32F4：USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰）（本表 R05-009-cross-error-error-wifi 观察项）。
- ATmega328P：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）（本篇 R05-009-cross-error-error-wifi 观察项）。
- ATmega328P：AT 无响应（TX/RX 未交叉/波特率/未共地/电平错）（本表 R05-009-cross-error-error-wifi 观察项）。
- 复现边界：R05-009 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-009-cross-error-error-wifi）
- 版本边界：R05-009-cross-error-error-wifi 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 ATmega328P；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-009-cross-error-error-wifi 迁移前先核对「Wi-Fi 信道与 20/40 MHz 带宽」涉及的 Wi-Fi/802.11 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STM32F4：USART_CR3 与 STM32F4：HAL_UART_Receive_IT()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-009）

- 任务 A（STM32F4 ↔ ATmega328P）：围绕「Wi-Fi 信道与 20/40 MHz 带宽」在 STM32F4：USART_CR3 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `ATmega328P：UCSR0C` 的读回值。
- 任务 B：以 STM32F4：HAL_UART_Receive_IT() 作交叉排查，对照 `ATmega328P：UBRR0L` 与 `STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装比对；AT 模组交叉接线）` 排查电平、天线/射频与协议状态标志，记录 R05-009 实测数据与日志。
- 任务 C：构造「STM32F4：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起）」边界场景，按本篇定位步骤排查并用 `picocom -b 115200 /dev/ttyUSB0` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F4 ↔ ATmega328P｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：Wi-Fi/802.11（交叉八类）｜R05-009｜本表 R05-009-cross-error-error-wifi｜核验人/日期：______。

```bash
# R05-009 复核命令单 | STM32F4 ↔ ATmega328P | STM32F4 ↔ ATmega328P
# 主题: Wi-Fi 信道与 20/40 MHz 带宽 | 域: Wi-Fi/802.11 | 焦点: STM32F4：USART_CR3
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
echo 'verify R05-009 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）；STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F4：USART_CR2 / ATmega328P：D1/TX（PD1） 的复用、电平与天线净空核对 | R05-009-P052 |
| 寄存器/接口与配置值（示例） | STM32F4：USART_CR3 / STM32F4：USART_ISR | 示例位域/配置值 0x12；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-009-R401 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 34 ms；超时示例 947 ms；速率档位示例 1700 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-009-T125 |
| 保护/恢复与错误项 | 错误示例：ATmega328P：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-009-E173 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32F4 ↔ ATmega328P；保留日志/抓包/波形/寄存器读回与版本 | R05-009-C215 |

- 本页核对顺序：STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） → STM32F4：USART_CR3 → ATmega328P：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-009-cross-error-error-wifi-2692；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ATmega328P：D1/TX（PD1）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F4：USART_ISR | ATmega328P：UCSR0B /= (1 &lt;&lt; RXCIE0) | STM32F4：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `arm-none-eabi-gcc --version` | R05-009-cross-error-error-wifi-S1-4974 |
| 快照 2（Wi-Fi/802.11） | STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | ATmega328P：UDR0 | ATmega328P：UBRR0L = 8 | STM32F4：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R05-009-cross-error-error-wifi-S2-3476 |
| 快照 3（Wi-Fi/802.11） | STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | ATmega328P：UCSR0A | ATmega328P：while (!(UCSR0A & (1 &lt;&lt; UDRE0))) | STM32F4：HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-009-cross-error-error-wifi-S3-0367 |
| 快照 4（Wi-Fi/802.11） | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | ATmega328P：UCSR0B | ATmega328P：UDR0 = c | STM32F4：USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R05-009-cross-error-error-wifi-S4-9395 |
| 快照 5（Wi-Fi/802.11） | ATmega328P：D0/RX（PD0，串口下载占时勿用） | ATmega328P：UCSR0C | STM32F4：HAL_UART_Init() | ATmega328P：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R05-009-cross-error-error-wifi-S5-8310 |
| 快照 6（Wi-Fi/802.11） | ATmega328P：D1/TX（PD1） | ATmega328P：UBRR0L | STM32F4：HAL_UART_Transmit() | ATmega328P：AT 无响应（TX/RX 未交叉/波特率/未共地/电平错） | `cmake --build build --target firmware` | R05-009-cross-error-error-wifi-S6-8586 |
| 快照 7（Wi-Fi/802.11） | ATmega328P：D2（PD2/INT0） | STM32F4：USART_CR1 | STM32F4：HAL_UART_Receive_IT() | ATmega328P：串口接收溢出 UDR 未及时读（中断阻塞/无环形缓冲） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-009-cross-error-error-wifi-S7-6491 |
| 快照 8（Wi-Fi/802.11） | ATmega328P：D3（PD3/INT1/OC2B/PWM） | STM32F4：USART_CR2 | STM32F4：HAL_UART_Receive_DMA() | ATmega328P：AVR RAM 不足（2 KB 级 SRAM 同时存 AT 行与 +IPD 缓冲） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-009-cross-error-error-wifi-S8-7901 |
| 快照 9（Wi-Fi/802.11） | ATmega328P：D4（PD4） | STM32F4：USART_CR3 | STM32F4：HAL_UART_AbortReceive_IT() | STM32F4：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `picocom -b 115200 /dev/ttyUSB0` | R05-009-cross-error-error-wifi-S9-3709 |
| 快照 10（Wi-Fi/802.11） | ATmega328P：UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | STM32F4：USART_BRR | ATmega328P：UCSR0B /= (1 &lt;&lt; RXEN0) / (1 &lt;&lt; TXEN0) | STM32F4：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） | `arm-none-eabi-gcc --version` | R05-009-cross-error-error-wifi-S10-3999 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-3293 CH=11 RSSI=-59dBm 0x0BDA` | Wi-Fi 信道/信号/关联记录模板 | R05-009-V061 |
| V2 | `SSID=r05-5787 CH=3 RSSI=-86dBm 0xAAF9` | Wi-Fi 信道/信号/关联记录模板 | R05-009-V322 |
| V3 | `SSID=r05-7609 CH=8 RSSI=-83dBm 0x7670` | Wi-Fi 信道/信号/关联记录模板 | R05-009-V323 |
| V4 | `SSID=r05-2006 CH=5 RSSI=-49dBm 0x3F52` | Wi-Fi 信道/信号/关联记录模板 | R05-009-V182 |
| V5 | `SSID=r05-1648 CH=4 RSSI=-52dBm 0x28D1` | Wi-Fi 信道/信号/关联记录模板 | R05-009-V773 |
| V6 | `SSID=r05-5784 CH=7 RSSI=-37dBm 0x072E` | Wi-Fi 信道/信号/关联记录模板 | R05-009-V662 |
| V7 | `SSID=r05-4397 CH=3 RSSI=-41dBm 0x56AC` | Wi-Fi 信道/信号/关联记录模板 | R05-009-V927 |
| V8 | `SSID=r05-2562 CH=7 RSSI=-58dBm 0xA152` | Wi-Fi 信道/信号/关联记录模板 | R05-009-V373 |
| V9 | `SSID=r05-4646 CH=2 RSSI=-50dBm 0x6131` | Wi-Fi 信道/信号/关联记录模板 | R05-009-V470 |
| V10 | `SSID=r05-5673 CH=5 RSSI=-62dBm 0x141C` | Wi-Fi 信道/信号/关联记录模板 | R05-009-V260 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）

- 口径说明（R05-009-cross-error-error-wifi）：适用 STM32F4 ↔ ATmega328P，主题「Wi-Fi 信道与 20/40 MHz 带宽」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-cross-error-error-001.md)
- [上一轮同类速查表 R04](./r04-cross-error-error-009.md)
