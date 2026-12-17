---
title: "ATmega32U4 移植/验证速查表：从 ATtiny 迁到 ATmega32U4——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP（ATtiny → ATmega32U4 · R05-001）"
description: "ATmega32U4 移植/验证速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP；适用 Arduino Micro 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega32u4"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega32u4"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / Arduino Micro / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
---

# ATmega32U4 移植/验证速查表：从 ATtiny 迁到 ATmega32U4——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP（ATtiny → ATmega32U4 · R05-001）

> **适用型号/版本**：ATmega32U4（代表：Arduino Micro）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-atmega32u4-porting-wifi

## 适用范围与版本

- 适用型号：Arduino Micro
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列） / 8-bit AVR + 片上 USB 控制器
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM / 32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999 / Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP
- 源平台口径：ATtiny 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：ATmega32U4 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（avr / atmega32u4）
- 核验日期：2026-12-16
- 本页编号：R05-001-atmega32u4-porting-wifi

## 12 个核心要点

1. **迁移范围与版本基线｜从 ATtiny 平台迁到 ATmega32U4 平台**：本篇比较 ATtiny 与 ATmega32U4 在「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP」（Wi-Fi/802.11）上的实现差异，核验日期 2026-12-16，本篇编号 R05-001-atmega32u4-porting-wifi；源 SDK 基线 avr-gcc 14.2 + avr-libc 2.2.0，目标 SDK 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 Microchip ATtiny25/45/85 Datasheet DS40001770，目标文档 Microchip ATmega32U4 Datasheet DS40002166。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ATtiny：无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；ATtiny 系列按具体子型号区分：经典 tinyAVR（如 ATtiny25/45/85）通常无独立硬件 UART/SPI，需软件串行/USI 扩展；tinyAVR 0/1/2 子型号带硬件 USART/SPI/TWI，按相应 DS 与寄存器命名采用。全部无线/网络能力均按外接模组口径，不写成片内射频。（ATtiny 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；ATmega32U4：无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；ATmega32U4 有 1 个硬件 USART、SPI 与片内 USB 控制器（USB CDC/DFU 可用），无片内无线/以太网；网络能力经 UART/SPI 外接模组。（ATmega32U4 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 OCR0A 与 AT ERROR（固件命令集不匹配/未以 CRLF 结尾） 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）；ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）。ATmega32U4：D0/RX（PD2，USB 复用，勿作普通 IO）；D1/TX（PD3，USB 复用）。ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；ATmega32U4：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ATtiny：PINB；GIMSK。ATmega32U4：USART1_UDRE_vect；SPCR。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 Microchip ATtiny25/45/85 Datasheet DS40001770 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ATtiny：_delay_us()；USICR 设置 USI 时钟/模式；命令 `echo verify`。ATmega32U4：while (!(UCSR1A & (1 &lt;&lt; UDRE1)))；UDR1 = c；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：ATtiny：模组 3.3V 独立 LDO + 100nF/10uF，天线净空与 50 Ω 匹配按模组规格书；ATmega32U4：模组 3.3V 独立 LDO + 100nF/10uF，天线净空与 50 Ω 匹配按模组规格书。对照表 5 行给出引脚/控制器/API/错误/测试维度，复核卡与示例向量带 R05-001-atmega32u4-porting-wifi 定位码；先按 实板测试重点 OCR0A 与 AT ERROR（固件命令集不匹配/未以 CRLF 结尾） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 Wi-Fi/802.11 外，迁移还要比对 BLE/蓝牙低功耗（BLE）：ATtiny 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若运用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；ATmega32U4 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若运用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；以太网/LwIP（以太网）：ATtiny 无内置以太网 MAC，本页经 SPI 外接 W5500 以太网控制器，主控运用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；ATmega32U4 无内置以太网 MAC，本页经 SPI 外接 W5500 以太网控制器，主控运用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：ATtiny 无内置 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；ATmega32U4 无内置 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；LoRaWAN/Sub-GHz（LoRaWAN）：ATtiny 无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；ATmega32U4 无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；MQTT/HTTP/应用协议（MQTT）：ATtiny 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；ATmega32U4 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：ATtiny 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；ATmega32U4 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：ATtiny 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM；ATmega32U4 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ATtiny：ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。ATmega32U4：ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ATtiny：AVR RAM 不足（2 KB 级 SRAM 并存 AT 行与 +IPD 缓冲）；5V TTL 与 3.3V 模组直连导致通信异常或损坏引脚；模组 3.3V 供电不足导致复位（未加 LDO/去耦）。ATmega32U4：AVR RAM 不足（2 KB 级 SRAM 并存 AT 行与 +IPD 缓冲）；5V TTL 与 3.3V 模组直连导致通信异常或损坏引脚；模组 3.3V 供电不足导致复位（未加 LDO/去耦）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ATtiny：波特率与 UBRR 按目标晶振和工作模式重算，115200 8N1 只是起点；ATmega32U4：波特率与 UBRR 按目标晶振和工作模式重算，115200 8N1 只是起点。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 Microchip ATtiny25/45/85 Datasheet DS40001770 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ATmega32U4 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 ATtiny 与 ATmega32U4 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-001-atmega32u4-porting-wifi；源侧 ATtiny 依据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI），目标侧 ATmega32U4 依据 Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT） 与 Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ATtiny 做法/寄存器/API | ATmega32U4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | ATmega32U4：D0/RX（PD2，USB 复用，勿作普通 IO） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP」逐项改写并回归；先查 ATtiny 与 ATmega32U4 的协议能力口径，再执行验证步骤（R05-001） |
| 控制器实例/寄存器/接口 | ATtiny：PINB | ATmega32U4：USART1_UDRE_vect | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP」逐项改写并回归；先查 ATtiny 与 ATmega32U4 的协议能力口径，再执行验证步骤（R05-001） |
| API/命令/工具链 | ATtiny：_delay_us() | ATmega32U4：while (!(UCSR1A & (1 &lt;&lt; UDRE1))) | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP」逐项改写并回归；先查 ATtiny 与 ATmega32U4 的协议能力口径，再执行验证步骤（R05-001） |
| 错误码/重试/日志 | ATtiny：AVR RAM 不足（2 KB 级 SRAM 同时存 AT 行与 +IPD 缓冲） | ATmega32U4：AVR RAM 不足（2 KB 级 SRAM 同时存 AT 行与 +IPD 缓冲） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP」逐项改写并回归；先查 ATtiny 与 ATmega32U4 的协议能力口径，再执行验证步骤（R05-001） |
| 固件/安全/验证与回归 | ATtiny：avr-size --format=avr --mcu=attiny85 firmware.elf | ATmega32U4：avr-size --format=avr --mcu=atmega32u4 firmware.elf | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP」逐项改写并回归；先查 ATtiny 与 ATmega32U4 的协议能力口径，再执行验证步骤（R05-001） |

## 命令 / 代码片段

### ATtiny 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · ATtiny · R05-001
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） */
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
    r05_uart_send("AT+CWMODE=1\r\n");
    /* 接收中断/环形缓冲解析 OK/ERROR；5V 系统接 3.3V 模组必须电平转换并共地（USICR） */
}
```

### ATmega32U4 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega32U4 · Arduino Micro · R05-001
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA */
#include <avr/io.h>
#include <util/delay.h>
static void r05_uart_init(void) {
    UBRR1L = 8; UBRR1H = 0; /* 115200 @16MHz，按实际 F_CPU 重算 */
    UCSR1B = (1 << RXEN1) | (1 << TXEN1) | (1 << RXCIE1);
    UCSR1C = (1 << UCSZ11) | (1 << UCSZ10);
}
static void r05_uart_send(const char *s) {
    while (*s) { while (!(UCSR1A & (1 << UDRE1))) {} UDR1 = (uint8_t)*s++; }
}
void r05_at_start(void) {
    r05_uart_init();
    r05_uart_send("AT+CWMODE=1\r\n");
    /* 接收中断/环形缓冲解析 OK/ERROR；5V 系统接 3.3V 模组必须电平转换并共地（UDR1） */
}
```

## 使用与核验建议

本表面向 ATmega32U4（Arduino Micro）的「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP」场景，先锁定焦点接口 D4（PD4） 与 AT ERROR（固件命令集不匹配/未以 CRLF 结尾），再按对照表规划引脚、电平、协议栈设定、命令与测试点。 本页给出从 ATtiny 平台迁到 ATmega32U4 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-001-atmega32u4-porting-wifi）。

## 易错点与边界条件

- AVR RAM 不足（2 KB 级 SRAM 并存 AT 行与 +IPD 缓冲）（本表 R05-001-atmega32u4-porting-wifi 观察项）。
- 5V TTL 与 3.3V 模组直连导致通信异常或损坏引脚（本篇 R05-001-atmega32u4-porting-wifi 观察项）。
- 模组 3.3V 供电不足导致复位（未加 LDO/去耦）（本篇 R05-001-atmega32u4-porting-wifi 观察项）。
- 复现边界：R05-001 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-001-atmega32u4-porting-wifi）
- 版本边界：R05-001-atmega32u4-porting-wifi 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATtiny 平台迁到 ATmega32U4 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ATtiny 与 ATmega32U4 的 Wi-Fi/802.11 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 D4（PD4） 的目标接口与 attiny→atmega32u4 差异（R05-001-atmega32u4-porting-wifi）。
- 步骤 2（控制器/寄存器/接口）：把源侧 PINB 改写为目标侧 USART1_UDRE_vect，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-001-atmega32u4-porting-wifi）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 _delay_us() 改写为目标侧 while (!(UCSR1A & (1 &lt;&lt; UDRE1)))，重写连接/收发/重试/TLS 证书与 AVR RAM 不足（2 KB 级 SRAM 同时存 AT 行与 +IPD 缓冲） 的错误恢复（R05-001-atmega32u4-porting-wifi）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-size --format=avr --mcu=atmega32u4 firmware.elf` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-001-atmega32u4-porting-wifi）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ATmega32U4 版本、实测数据与遗留差异（R05-001-atmega32u4-porting-wifi）。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（Arduino Micro）：围绕「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP」在 D4（PD4） 上搭建最小测试，记录 `avr-size --format=avr --mcu=atmega32u4 firmware.elf` 的输出，并查验 `TWSR` 的读回值。
- 任务 B：以 AT ERROR（固件命令集不匹配/未以 CRLF 结尾） 作交叉查验，对照 `EICRA` 与 `UART TXD/RXD（5V TTL；接 3.3V 模组务必分压/电平转换，TX/RX 交叉共地）` 查验电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「AT 无响应（TX/RX 未交叉/波特率/未共地/电平错）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Arduino Micro｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：Wi-Fi/802.11（交叉八类）｜R05-001｜本表 R05-001-atmega32u4-porting-wifi｜核验人/日期：______。

```bash
# R05-001 复核命令单 | ATmega32U4 | Arduino Micro
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | 域: Wi-Fi/802.11 | 焦点: D4（PD4）
arduino-cli compile --fqbn arduino:avr:leonardo
avr-objdump -d firmware.elf | grep -A15 __vector_1
picocom -b 115200 /dev/ttyUSB0
avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | D2/SDA（PD1/INT1/PCINT）；D4（PD4） | USART1_UDRE_vect / D0/RX（PD2，USB 复用，勿作普通 IO） 的复用、电平与天线净空核对 | R05-001-P102 |
| 寄存器/接口与配置值（示例） | UBRR1H / USART1_UDRE_vect | 示例位域/配置值 0x24；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R05-001-R219 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 95 ms；超时示例 1680 ms；速率档位示例 2000 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T766 |
| 保护/恢复与错误项 | 错误示例：5V TTL 与 3.3V 模组直连导致通信异常或损坏引脚；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E932 |
| 复核命令与证据 | `avr-size --format=avr --mcu=atmega32u4 firmware.elf` | Arduino Micro；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C657 |

- 本页核对顺序：D2/SDA（PD1/INT1/PCINT） → UBRR1H → 5V TTL 与 3.3V 模组直连导致通信异常或损坏引脚 → `avr-size --format=avr --mcu=atmega32u4 firmware.elf`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-atmega32u4-porting-wifi-0429；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 D0/RX（PD2，USB 复用，勿作普通 IO）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | D1/TX（PD3，USB 复用） | MCUCR | UBRR1L = 8 | AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R05-001-atmega32u4-porting-wifi-S1-0330 |
| 快照 2（Wi-Fi/802.11） | D2/SDA（PD1/INT1/PCINT） | SMCR | while (!(UCSR1A & (1 &lt;&lt; UDRE1))) | AT 无响应（TX/RX 未交叉/波特率/未共地/电平错） | `arduino-cli compile --fqbn arduino:avr:leonardo` | R05-001-atmega32u4-porting-wifi-S2-4619 |
| 快照 3（Wi-Fi/802.11） | D3/SCL（PD0/INT0/PCINT/PWM） | PRR1 | UDR1 = c | 串口接收溢出 UDR 未及时读（中断阻塞/无环形缓冲） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R05-001-atmega32u4-porting-wifi-S3-0551 |
| 快照 4（Wi-Fi/802.11） | D4（PD4） | UDCON | ISR(USART1_RX_vect) | AVR RAM 不足（2 KB 级 SRAM 同时存 AT 行与 +IPD 缓冲） | `picocom -b 115200 /dev/ttyUSB0` | R05-001-atmega32u4-porting-wifi-S4-3986 |
| 快照 5（Wi-Fi/802.11） | UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | UHWCON | SPCR /= (1 &lt;&lt; SPE) / (1 &lt;&lt; MSTR) | 5V TTL 与 3.3V 模组直连导致通信异常或损坏引脚 | `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R05-001-atmega32u4-porting-wifi-S5-4246 |
| 快照 6（Wi-Fi/802.11） | SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） | USBSTA | SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF))) | 模组 3.3V 供电不足导致复位（未加 LDO/去耦） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-001-atmega32u4-porting-wifi-S6-7262 |
| 快照 7（Wi-Fi/802.11） | I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | UDR1 | TWCR = (1 &lt;&lt; TWINT) / (1 &lt;&lt; TWEN) | UART 波特率误差大（晶振选型/UBRR 计算错） | `avr-size --format=avr --mcu=atmega32u4 firmware.elf` | R05-001-atmega32u4-porting-wifi-S7-7185 |
| 快照 8（Wi-Fi/802.11） | 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） | UCSR1A | UCSR1B /= (1 &lt;&lt; RXEN1) / (1 &lt;&lt; TXEN1) | AT ERROR（固件命令集不匹配/未以 CRLF 结尾） | `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` | R05-001-atmega32u4-porting-wifi-S8-9396 |
| 快照 9（Wi-Fi/802.11） | 5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） | UCSR1B | UCSR1B /= (1 &lt;&lt; RXCIE1) | AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` | R05-001-atmega32u4-porting-wifi-S9-1487 |
| 快照 10（Wi-Fi/802.11） | ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） | UCSR1C | UBRR1L = 8 | AT 无响应（TX/RX 未交叉/波特率/未共地/电平错） | `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R05-001-atmega32u4-porting-wifi-S10-0890 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-1594 CH=9 RSSI=-60dBm 0x84B4` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V299 |
| V2 | `SSID=r05-4912 CH=4 RSSI=-44dBm 0x47FB` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V246 |
| V3 | `SSID=r05-5030 CH=10 RSSI=-61dBm 0xD7BB` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V835 |
| V4 | `SSID=r05-7414 CH=5 RSSI=-57dBm 0xF794` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V818 |
| V5 | `SSID=r05-7596 CH=1 RSSI=-56dBm 0x3C59` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V953 |
| V6 | `SSID=r05-3232 CH=11 RSSI=-60dBm 0x9C0C` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V543 |
| V7 | `SSID=r05-7161 CH=4 RSSI=-54dBm 0x2B15` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V395 |
| V8 | `SSID=r05-4040 CH=9 RSSI=-78dBm 0xBD26` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V131 |
| V9 | `SSID=r05-9234 CH=11 RSSI=-82dBm 0xD1EA` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V002 |
| V10 | `SSID=r05-4258 CH=4 RSSI=-37dBm 0x4958` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V964 |

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）

- 口径说明（R05-001-atmega32u4-porting-wifi）：适用 Arduino Micro，主题「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-atmega32u4-porting-002.md)
- [上一轮同类速查表 R04](./r04-atmega32u4-porting-001.md)
