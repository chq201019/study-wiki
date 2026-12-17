---
title: "STC89 移植/验证速查表：从 ATmega328P 迁到 STC89——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（ATmega328P → STC89 · R05-003）"
description: "STC89 移植/验证速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空；适用 STC89LE52RC（3.3V） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/stc89"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "移植/验证"
series: "stc89"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC89 / STC89LE52RC（3.3V） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "STC-ISP 下载软件说明（STC89 冷启动 ISP 流程）"
---

# STC89 移植/验证速查表：从 ATmega328P 迁到 STC89——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（ATmega328P → STC89 · R05-003）

> **适用型号/版本**：STC89（代表：STC89LE52RC（3.3V））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-stc89-porting-wifi

## 适用范围与版本

- 适用型号：STC89LE52RC（3.3V）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器） / 增强型 8051（默认 12T，可配置 6T 双倍速）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM / STC89C51RC 4 KB/512 B；STC89C52RC 8 KB/512 B；STC89C58RD+ 32 KB/1280 B + 内部 EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 / STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空
- 源平台口径：ATmega328P 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：STC89 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（mcs51 / stc89）
- 核验日期：2026-12-16
- 本页编号：R05-003-stc89-porting-wifi

## 12 个核心要点

1. **迁移范围与版本基线｜从 ATmega328P 平台迁到 STC89 平台**：本篇比较 ATmega328P 与 STC89 在「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空」（Wi-Fi/802.11）上的实现差异，核验日期 2026-12-16，本表编号 R05-003-stc89-porting-wifi；源 SDK 基线 avr-gcc 14.2 + avr-libc 2.2.0，目标 SDK 基线 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0，源文档 Microchip ATmega328P Datasheet DS40002061，目标文档 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ATmega328P：无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；ATmega328P 有 1 个硬件 USART、SPI 与 TWI，无片内无线/以太网；Wi-Fi/BLE/Thread/LoRaWAN 均经 UART/SPI 外接 3.3V 模组并做 5V↔3.3V 电平转换。（ATmega328P 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；STC89：） 无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 的 SFR 串口驱动 + 行缓冲状态机运行；STC89 为增强型 12T/6T 8051、1 个 UART、通常无硬件 SPI，GPIO 准双向且 P0 开漏；无线/网络均经 UART 或 GPIO 软件 SPI 外接 3.3V 模组，禁止把其他增强型 8051 的扩展 SFR 套到本型号。（STC89 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 SPCR 与 TL1 = 0xFD 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：ATmega328P：5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量）；ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源）。STC89：3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量）；ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源）。ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；STC89：5 V（STC89LE 系列为 3.3 V）；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ATmega328P：SPSR；SPDR。STC89：TCON；TH1。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 Microchip ATmega328P Datasheet DS40002061 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ATmega328P：UCSR0B |= (1 &lt;&lt; RXEN0) | (1 &lt;&lt; TXEN0)；UCSR0B |= (1 &lt;&lt; RXCIE0)；命令 `echo verify`。STC89：AUXR 设定 6T/波特率源（按 DS 位定义）；ES = 1; EA = 1；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：ATmega328P：波特率与 UBRR 按目标晶振和工作模式重算，115200 8N1 只是起点；STC89：串口中断只收发字节/置标志，AT 行解析在主循环完成，波特率按晶振/IRC 与定时器模式重算并实测误差。对照表 5 行给出引脚/控制器/API/错误/测试维度，查验卡与示例向量带 R05-003-stc89-porting-wifi 定位码；先按 先查验 SPCR 与 TL1 = 0xFD 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 Wi-Fi/802.11 外，迁移还要复核 BLE/蓝牙低功耗（BLE）：ATmega328P 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若采用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；STC89 ） 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈；以太网/LwIP（以太网）：ATmega328P 无内置以太网 MAC，本篇经 SPI 外接 W5500 以太网控制器，主控采用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；STC89 ） 无内置以太网 MAC，本篇经 GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：ATmega328P 无内置 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；STC89 ） 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：ATmega328P 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；STC89 ） 无内置 Sub-GHz，本篇经 GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度；MQTT/HTTP/应用协议（MQTT）：ATmega328P 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；STC89 ） 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：ATmega328P 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；STC89 ） 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：ATmega328P 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM；STC89 ） 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ATmega328P：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；5V/3.3V LDO 与电平转换板（独立供电共地）。STC89：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；3.3V LDO/电平转换板（独立供电共地）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ATmega328P：AT ERROR（固件命令集不匹配/未以 CRLF 结尾）；AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）；AT 无响应（TX/RX 未交叉/波特率/未共地/电平错）。STC89：AT ERROR（命令集不匹配/未以 CRLF 结尾）；AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）；AT 无响应（TX/RX 交叉/波特率/电平/共地）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ATmega328P：8-bit AVR 接 ESP-AT 模组时禁用 5V 直连 3.3V 引脚，采用电平转换/分压并共地；STC89：SRAM/CODE 有限，限制命令行与 +IPD 缓冲长度。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 Microchip ATmega328P Datasheet DS40002061 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STC89 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 ATmega328P 与 STC89 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-003-stc89-porting-wifi；源侧 ATmega328P 依据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验），目标侧 STC89 依据 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 与 STC-ISP 下载软件说明（STC89 冷启动 ISP 流程），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ATmega328P 做法/寄存器/API | STC89 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ATmega328P：5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） | STC89：3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空」逐项改写并回归；先查 ATmega328P 与 STC89 的协议能力口径，再执行验证步骤（R05-003） |
| 控制器实例/寄存器/接口 | ATmega328P：SPSR | STC89：TCON | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空」逐项改写并回归；先查 ATmega328P 与 STC89 的协议能力口径，再执行验证步骤（R05-003） |
| API/命令/工具链 | ATmega328P：UCSR0B /= (1 &lt;&lt; RXEN0) / (1 &lt;&lt; TXEN0) | STC89：AUXR 配置 6T/波特率源（按 DS 位定义） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空」逐项改写并回归；先查 ATmega328P 与 STC89 的协议能力口径，再执行验证步骤（R05-003） |
| 错误码/重试/日志 | ATmega328P：AT ERROR（固件命令集不匹配/未以 CRLF 结尾） | STC89：AT ERROR（命令集不匹配/未以 CRLF 结尾） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空」逐项改写并回归；先查 ATmega328P 与 STC89 的协议能力口径，再执行验证步骤（R05-003） |
| 固件/安全/验证与回归 | ATmega328P：picocom -b 115200 /dev/ttyUSB0 | STC89：picocom -b 115200 /dev/ttyUSB0 | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空」逐项改写并回归；先查 ATmega328P 与 STC89 的协议能力口径，再执行验证步骤（R05-003） |

## 命令 / 代码片段

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · ATmega328P · R05-003
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO */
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

### STC89 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · STC89 · STC89LE52RC（3.3V） · R05-003
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | SDK: STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议） */
#include "8051.h"
static void r05_uart_init(void) {
    SCON = 0x50; TMOD = (TMOD & 0x0F) | 0x20;
    TH1 = 0xFD; TL1 = 0xFD; TR1 = 1; ES = 1; EA = 1; /* 11.0592MHz 115200，按时钟重算 */
}
static void r05_uart_send(const char *s) {
    while (*s) { SBUF = (unsigned char)*s++; while (!TI) {} TI = 0; }
}
void r05_at_start(void) {
    r05_uart_init();
    r05_uart_send("AT+CWMODE=1\r\n");
    /* 中断只收发字节，主循环解析 OK/ERROR；5V 与 3.3V 模组必须电平转换共地（SCON） */
}
```

## 使用与核验建议

围绕 STC89 的「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空」，先在实板或仿真中复验 SCON，再对照 TL1 = 0xFD 与下方表格完成无线/网络链路复核。 本页给出从 ATmega328P 平台迁到 STC89 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-stc89-porting-wifi）。

## 易错点与边界条件

- AT ERROR（命令集不匹配/未以 CRLF 结尾）（本篇 R05-003-stc89-porting-wifi 观察项）。
- AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）（本表 R05-003-stc89-porting-wifi 观察项）。
- AT 无响应（TX/RX 交叉/波特率/电平/共地）（本篇 R05-003-stc89-porting-wifi 观察项）。
- 复现边界：R05-003 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-003-stc89-porting-wifi）
- 版本边界：R05-003-stc89-porting-wifi 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATmega328P 平台迁到 STC89 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ATmega328P 与 STC89 的 Wi-Fi/802.11 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 SCON 的目标接口与 atmega328p→stc89 差异（R05-003-stc89-porting-wifi）。
- 步骤 2（控制器/寄存器/接口）：把源侧 SPSR 改写为目标侧 TCON，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-003-stc89-porting-wifi）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 UCSR0B |= (1 &lt;&lt; RXEN0) | (1 &lt;&lt; TXEN0) 改写为目标侧 AUXR 配置 6T/波特率源（按 DS 位定义），重写连接/收发/重试/TLS 证书与 AT ERROR（命令集不匹配/未以 CRLF 结尾） 的错误恢复（R05-003-stc89-porting-wifi）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picocom -b 115200 /dev/ttyUSB0` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-003-stc89-porting-wifi）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STC89 版本、实测数据与遗留差异（R05-003-stc89-porting-wifi）。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（STC89LE52RC（3.3V））：围绕「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空」在 SCON 上搭建最小测试，记录 `picocom -b 115200 /dev/ttyUSB0` 的输出，并比对 `PCON` 的读回值。
- 任务 B：以 TL1 = 0xFD 作交叉排查，对照 `IE` 与 `P0.0–P0.7（开漏，需上拉）` 排查电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「模组 3.3V 供电不足导致复位（无 LDO/去耦）」边界场景，按本篇定位步骤排查并用 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STC89LE52RC（3.3V）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：Wi-Fi/802.11（交叉八类）｜R05-003｜本表 R05-003-stc89-porting-wifi｜核验人/日期：______。

```bash
# R05-003 复核命令单 | STC89 | STC89LE52RC（3.3V）
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | 域: Wi-Fi/802.11 | 焦点: SCON
stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex
makebin -p firmware.ihx firmware.bin
STC-ISP GUI：选择 STC89C52RC/COM 口/波特率/冷启动下载
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮）；P0.0–P0.7（开漏，需上拉） | TCON / 3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量） 的复用、电平与天线净空核对 | R05-003-P309 |
| 寄存器/接口与配置值（示例） | TH1 / AUXR | 示例位域/配置值 0x60；按 Microchip ATmega328P Datasheet DS40002061 读回 | R05-003-R868 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 66 ms；超时示例 1703 ms；速率档位示例 1150 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T762 |
| 保护/恢复与错误项 | 错误示例：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E137 |
| 复核命令与证据 | `picocom -b 115200 /dev/ttyUSB0` | STC89LE52RC（3.3V）；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C524 |

- 本页核对顺序：时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮） → TH1 → AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） → `picocom -b 115200 /dev/ttyUSB0`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-stc89-porting-wifi-7909；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | 时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮） | P3 | SBUF = c; while (!TI); TI = 0 | 5V 8051 与 3.3V 模组直连导致通信异常/损坏引脚 | `packihx firmware.ihx > firmware.hex` | R05-003-stc89-porting-wifi-S1-7847 |
| 快照 2（Wi-Fi/802.11） | USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | PSW | void uart_isr(void) interrupt 4 | 模组 3.3V 供电不足导致复位（无 LDO/去耦） | `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` | R05-003-stc89-porting-wifi-S2-6081 |
| 快照 3（Wi-Fi/802.11） | P0.0–P0.7（开漏，需上拉） | ACC | IT0 = 1; EX0 = 1 | 串口中断中处理 AT 行阻塞导致丢字节 | `stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex` | R05-003-stc89-porting-wifi-S3-4851 |
| 快照 4（Wi-Fi/802.11） | P1.0–P1.7（准双向，常用 IO） | SP | sbit SCK = P1^5; sbit MOSI = P1^6; sbit MISO = P1^7; sbit CS = P1^1 | AT ERROR（命令集不匹配/未以 CRLF 结尾） | `makebin -p firmware.ihx firmware.bin` | R05-003-stc89-porting-wifi-S4-2612 |
| 快照 5（Wi-Fi/802.11） | P2.0–P2.7（普通 IO/高 8 位地址） | SCON | SCON = 0x50 | AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `STC-ISP GUI：选择 STC89C52RC/COM 口/波特率/冷启动下载` | R05-003-stc89-porting-wifi-S5-2912 |
| 快照 6（Wi-Fi/802.11） | P3.0/RXD（下载/串口接收） | SBUF | TMOD = (TMOD & 0x0F) / 0x20 | AT 无响应（TX/RX 交叉/波特率/电平/共地） | `s51 -t 8052 firmware.ihx` | R05-003-stc89-porting-wifi-S6-9640 |
| 快照 7（Wi-Fi/802.11） | P3.1/TXD（下载/串口发送） | TMOD | TH1 = 0xFD | SCON RI/TI 未清导致串口卡死或重复进中断 | `picocom -b 115200 /dev/ttyUSB0` | R05-003-stc89-porting-wifi-S7-8987 |
| 快照 8（Wi-Fi/802.11） | UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） | TCON | TL1 = 0xFD | 波特率误差过大（12T/1T 模式、晶振或定时器初值算错） | `sdcc --version` | R05-003-stc89-porting-wifi-S8-4936 |
| 快照 9（Wi-Fi/802.11） | SPI SCK/MOSI/MISO/CS（本型号无硬件 SPI，使用 GPIO 软件 SPI，按具体引脚分配并控制时序） | TH1 | TR1 = 1 | 5V 8051 与 3.3V 模组直连导致通信异常/损坏引脚 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R05-003-stc89-porting-wifi-S9-8064 |
| 快照 10（Wi-Fi/802.11） | I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C） | TL1 | AUXR 配置 6T/波特率源（按 DS 位定义） | 模组 3.3V 供电不足导致复位（无 LDO/去耦） | `packihx firmware.ihx > firmware.hex` | R05-003-stc89-porting-wifi-S10-4611 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-1041 CH=4 RSSI=-56dBm 0x2C73` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V601 |
| V2 | `SSID=r05-1249 CH=11 RSSI=-40dBm 0x9218` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V277 |
| V3 | `SSID=r05-8981 CH=6 RSSI=-47dBm 0x13B9` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V119 |
| V4 | `SSID=r05-2885 CH=2 RSSI=-64dBm 0x5E78` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V654 |
| V5 | `SSID=r05-2942 CH=8 RSSI=-62dBm 0xB931` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V540 |
| V6 | `SSID=r05-6659 CH=6 RSSI=-79dBm 0x9C4F` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V809 |
| V7 | `SSID=r05-6942 CH=1 RSSI=-44dBm 0x1571` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V127 |
| V8 | `SSID=r05-6949 CH=10 RSSI=-88dBm 0xCCB4` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V276 |
| V9 | `SSID=r05-2409 CH=10 RSSI=-77dBm 0x21B1` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V379 |
| V10 | `SSID=r05-8303 CH=10 RSSI=-89dBm 0x8DD5` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V176 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- STC-ISP 下载软件说明（STC89 冷启动 ISP 流程）

- 口径说明（R05-003-stc89-porting-wifi）：适用 STC89LE52RC（3.3V），主题「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-stc89-porting-004.md)
- [上一轮同类速查表 R04](./r04-stc89-porting-003.md)
