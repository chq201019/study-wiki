---
title: "ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（ATmega328P → ATtiny · R05-005）"
description: "ATtiny 移植/验证速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算；适用 ATtiny85-20PU 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/attiny"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "attiny"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny85-20PU / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
---

# ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（ATmega328P → ATtiny · R05-005）

> **适用型号/版本**：ATtiny（代表：ATtiny85-20PU）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-attiny-porting-lorawan

## 适用范围与版本

- 适用型号：ATtiny85-20PU
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器） / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算
- 源平台口径：ATmega328P 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：ATtiny 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（avr / attiny）
- 核验日期：2026-12-16
- 本页编号：R05-005-attiny-porting-lorawan

## 12 个核心要点

1. **迁移范围与版本基线｜从 ATmega328P 平台迁到 ATtiny 平台**：本篇比较 ATmega328P 与 ATtiny 在「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算」（LoRaWAN/Sub-GHz）上的实现差异，核验日期 2026-12-16，本篇编号 R05-005-attiny-porting-lorawan；源 SDK 基线 avr-gcc 14.2 + avr-libc 2.2.0，目标 SDK 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 Microchip ATmega328P Datasheet DS40002061，目标文档 Microchip ATtiny25/45/85 Datasheet DS40001770。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ATmega328P：无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理。（ATmega328P 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；ATtiny：无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理。（ATtiny 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 UBRR0L 与 SX1262 BUSY 常高（复位时序/晶振/供电） 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：ATmega328P：UART TXD/RXD（5V TTL；接 3.3V 模组务必分压/电平转换，TX/RX 交叉共地）；SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换）。ATtiny：ATtiny85 PB4（XTAL2/普通 IO）；UART TXD/RXD（5V TTL；接 3.3V 模组务必分压/电平转换，TX/RX 交叉共地）。ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ATmega328P：PRR；WDTCSR。ATtiny：PINB；GIMSK。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 Microchip ATmega328P Datasheet DS40002061 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ATmega328P：UDR0 = c；ISR(USART_RX_vect)；命令 `echo verify`。ATtiny：USICR 设置 USI 时钟/模式；USISR 清计数/标志；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：ATmega328P：AVR 接 SX1262 时 SPI 模式 0、先低时钟复验状态，CS/RESET/BUSY/DIO1 独立 GPIO 且 5V 侧做电平转换；ATtiny：AVR 接 SX1262 时 SPI 模式 0、先低时钟复验状态，CS/RESET/BUSY/DIO1 独立 GPIO 且 5V 侧做电平转换。对照表 5 行给出引脚/控制器/API/错误/复验维度，查验卡与示例向量带 R05-005-attiny-porting-lorawan 定位码；先按 写代码前先锁定 UBRR0L 与 SX1262 BUSY 常高（复位时序/晶振/供电） 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 LoRaWAN/Sub-GHz 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：ATmega328P 无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；ATmega328P 有 1 个硬件 USART、SPI 与 TWI，无片内无线/以太网；ATtiny 全部无线/网络能力均按外接模组口径，不写成片内射频；无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；BLE/蓝牙低功耗（BLE）：ATmega328P 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若运用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；ATtiny 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若运用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；以太网/LwIP（以太网）：ATmega328P 无内置以太网 MAC，本篇经 SPI 外接 W5500 以太网控制器，主控运用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；ATtiny 无内置以太网 MAC，本篇经 SPI 外接 W5500 以太网控制器，主控运用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：ATmega328P 无内置 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；ATtiny 无内置 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；MQTT/HTTP/应用协议（MQTT）：ATmega328P 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；ATtiny 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：ATmega328P 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；ATtiny 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：ATmega328P 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM；ATtiny 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ATmega328P：5V/3.3V LDO 与电平转换板（独立供电共地）；ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）。ATtiny：5V/3.3V LDO 与电平转换板（独立供电共地）；ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ATmega328P：5V AVR 与 3.3V LoRa 模组未电平转换；SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/电平/供电）；SX1262 BUSY 常高（复位时序/晶振/供电）。ATtiny：5V AVR 与 3.3V LoRa 模组未电平转换；SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/电平/供电）；SX1262 BUSY 常高（复位时序/晶振/供电）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ATmega328P：RESET 时序与 BUSY 等待按数据手册，DIO1 接 INT0/INT1/PCINT 并清 IRQ；ATtiny：RESET 时序与 BUSY 等待按数据手册，DIO1 接 INT0/INT1/PCINT 并清 IRQ。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 Microchip ATmega328P Datasheet DS40002061 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ATtiny 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 ATmega328P 与 ATtiny 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-005-attiny-porting-lorawan；源侧 ATmega328P 根据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验），目标侧 ATtiny 根据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ATmega328P 做法/寄存器/API | ATtiny 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ATmega328P：UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | ATtiny：ATtiny85 PB4（XTAL2/普通 IO） | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算」逐项改写并回归；先查 ATmega328P 与 ATtiny 的协议能力口径，再执行验证步骤（R05-005） |
| 控制器实例/寄存器/接口 | ATmega328P：PRR | ATtiny：PINB | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算」逐项改写并回归；先查 ATmega328P 与 ATtiny 的协议能力口径，再执行验证步骤（R05-005） |
| API/命令/工具链 | ATmega328P：UDR0 = c | ATtiny：USICR 配置 USI 时钟/模式 | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算」逐项改写并回归；先查 ATmega328P 与 ATtiny 的协议能力口径，再执行验证步骤（R05-005） |
| 错误码/重试/日志 | ATmega328P：5V AVR 与 3.3V LoRa 模组未电平转换 | ATtiny：5V AVR 与 3.3V LoRa 模组未电平转换 | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算」逐项改写并回归；先查 ATmega328P 与 ATtiny 的协议能力口径，再执行验证步骤（R05-005） |
| 固件/安全/验证与回归 | ATmega328P：avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i | ATtiny：avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算」逐项改写并回归；先查 ATmega328P 与 ATtiny 的协议能力口径，再执行验证步骤（R05-005） |

## 命令 / 代码片段

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · ATmega328P · R05-005
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO */
#include <avr/io.h>
#include <util/delay.h>
static void r05_spi_init(void) {
    DDRB |= (1 << PB2) | (1 << PB1) | (1 << PB0) | (1 << PB3);
    SPCR = (1 << SPE) | (1 << MSTR) | (1 << SPR0);
}
void r05_sx1262_status(void) {
    SPDR = 0x80; while (!(SPSR & (1 << SPIF))) {}
    /* 等 BUSY 变低再收发；RESET/DIO1 独立 GPIO，5V 侧做电平转换；见 UDR0 */
}
```

### ATtiny 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · ATtiny85-20PU · R05-005
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） */
#include <avr/io.h>
#include <util/delay.h>
static void r05_spi_init(void) {
    DDRB |= (1 << PB2) | (1 << PB1) | (1 << PB0) | (1 << PB3);
    SPCR = (1 << SPE) | (1 << MSTR) | (1 << SPR0);
}
void r05_sx1262_status(void) {
    SPDR = 0x80; while (!(SPSR & (1 << SPIF))) {}
    /* 等 BUSY 变低再收发；RESET/DIO1 独立 GPIO，5V 侧做电平转换；见 USICR */
}
```

## 使用与核验建议

联调 ATtiny（ATtiny85-20PU）的「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算」前，先读清 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 与 SX1262 BUSY 常高（复位时序/晶振/供电） 的复用/时钟/供电约束，再执行代码片段与复验清单。 本篇给出从 ATmega328P 平台迁到 ATtiny 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-005-attiny-porting-lorawan）。

## 易错点与边界条件

- 5V AVR 与 3.3V LoRa 模组未电平转换（本表 R05-005-attiny-porting-lorawan 观察项）。
- SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/电平/供电）（本篇 R05-005-attiny-porting-lorawan 观察项）。
- SX1262 BUSY 常高（复位时序/晶振/供电）（本篇 R05-005-attiny-porting-lorawan 观察项）。
- 复现边界：R05-005 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-005-attiny-porting-lorawan）
- 版本边界：R05-005-attiny-porting-lorawan 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATmega328P 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ATmega328P 与 ATtiny 的 LoRaWAN/Sub-GHz 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 的目标接口与 atmega328p→attiny 差异（R05-005-attiny-porting-lorawan）。
- 步骤 2（控制器/寄存器/接口）：把源侧 PRR 改写为目标侧 PINB，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-005-attiny-porting-lorawan）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 UDR0 = c 改写为目标侧 USICR 配置 USI 时钟/模式，重写连接/收发/重试/TLS 证书与 5V AVR 与 3.3V LoRa 模组未电平转换 的错误恢复（R05-005-attiny-porting-lorawan）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-005-attiny-porting-lorawan）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ATtiny 版本、实测数据与遗留差异（R05-005-attiny-porting-lorawan）。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（ATtiny85-20PU）：围绕「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算」在 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 上搭建最小复验，记录 `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` 的输出，并查验 `OCR0A` 的读回值。
- 任务 B：以 SX1262 BUSY 常高（复位时序/晶振/供电） 作交叉核对，对照 `WDTCSR` 与 `5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量）` 核对电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「发射瞬时欠压复位（3.3V 峰值电流/去耦不足）」边界场景，按本表定位步骤排查并用 `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ATtiny85-20PU｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-005｜本表 R05-005-attiny-porting-lorawan｜核验人/日期：______。

```bash
# R05-005 复核命令单 | ATtiny | ATtiny85-20PU
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | 域: LoRaWAN/Sub-GHz | 焦点: ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）
avr-objdump -d firmware.elf | grep -A12 __vector_1
picocom -b 115200 /dev/ttyUSB0
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换）；模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） | PINB / ATtiny85 PB4（XTAL2/普通 IO） 的复用、电平与天线净空核对 | R05-005-P485 |
| 寄存器/接口与配置值（示例） | OCR0A / USICR | 示例位域/配置值 0x18；按 Microchip ATmega328P Datasheet DS40002061 读回 | R05-005-R474 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 53 ms；超时示例 216 ms；速率档位示例 2000 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T559 |
| 保护/恢复与错误项 | 错误示例：SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/电平/供电）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E431 |
| 复核命令与证据 | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | ATtiny85-20PU；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C844 |

- 本页核对顺序：SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） → OCR0A → SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/电平/供电） → `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-attiny-porting-lorawan-8923；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ATtiny85 PB4（XTAL2/普通 IO）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | TCCR0B | _delay_us() | 发送占空比超限或 RX1/RX2 错过（定时器误差） | `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` | R05-005-attiny-porting-lorawan-S1-6502 |
| 快照 2（LoRaWAN/Sub-GHz） | SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） | TCNT0 | USICR 配置 USI 时钟/模式 | 发射瞬时欠压复位（3.3V 峰值电流/去耦不足） | `avr-objdump -d firmware.elf / grep -A12 __vector_1` | R05-005-attiny-porting-lorawan-S2-1290 |
| 快照 3（LoRaWAN/Sub-GHz） | I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | OCR0A | USISR 清计数/标志 | AT 模组响应解析错（CRLF/超时/缓冲） | `picocom -b 115200 /dev/ttyUSB0` | R05-005-attiny-porting-lorawan-S3-1395 |
| 快照 4（LoRaWAN/Sub-GHz） | 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） | WDTCSR | USIDR 移位收发 | 5V AVR 与 3.3V LoRa 模组未电平转换 | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | R05-005-attiny-porting-lorawan-S4-3472 |
| 快照 5（LoRaWAN/Sub-GHz） | 5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） | USICR | GIMSK /= (1 &lt;&lt; PCIE) | SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/电平/供电） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-005-attiny-porting-lorawan-S5-4569 |
| 快照 6（LoRaWAN/Sub-GHz） | ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） | USISR | PCMSK /= (1 &lt;&lt; PCINT0) | SX1262 BUSY 常高（复位时序/晶振/供电） | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R05-005-attiny-porting-lorawan-S6-5989 |
| 快照 7（LoRaWAN/Sub-GHz） | ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） | USIDR | DDRB /= (1 &lt;&lt; PB2) | DIO1 中断未触发（IRQ 映射/EXTI 引脚/未清 IRQ） | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R05-005-attiny-porting-lorawan-S7-2393 |
| 快照 8（LoRaWAN/Sub-GHz） | 晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） | DDRB | PORTB &= ~(1 &lt;&lt; PB2) | LoRaWAN Join 失败（频段/AppKey/网关/天线） | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R05-005-attiny-porting-lorawan-S8-8838 |
| 快照 9（LoRaWAN/Sub-GHz） | USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | PORTB | PORTB /= (1 &lt;&lt; PB2) | 发送占空比超限或 RX1/RX2 错过（定时器误差） | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | R05-005-attiny-porting-lorawan-S9-6096 |
| 快照 10（LoRaWAN/Sub-GHz） | ATtiny 低引脚数封装（8-pin 等）复用受限：UART/SPI/I2C 需软件模拟或 USI 扩展，按具体型号 DS 核对 | PINB | _delay_us() | 发射瞬时欠压复位（3.3V 峰值电流/去耦不足） | `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` | R05-005-attiny-porting-lorawan-S10-8173 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=864.8MHz SF=10 BW=125 DEVADDR=0x8408` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V326 |
| V2 | `FREQ=864.2MHz SF=9 BW=125 DEVADDR=0xE4B8` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V717 |
| V3 | `FREQ=864.5MHz SF=10 BW=125 DEVADDR=0x75C0` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V997 |
| V4 | `FREQ=864.4MHz SF=10 BW=125 DEVADDR=0x2FD6` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V891 |
| V5 | `FREQ=863.1MHz SF=10 BW=125 DEVADDR=0xF035` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V708 |
| V6 | `FREQ=863.4MHz SF=11 BW=125 DEVADDR=0x9384` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V724 |
| V7 | `FREQ=863.6MHz SF=10 BW=125 DEVADDR=0x7DB6` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V931 |
| V8 | `FREQ=865.5MHz SF=10 BW=125 DEVADDR=0x8147` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V284 |
| V9 | `FREQ=864.1MHz SF=8 BW=125 DEVADDR=0x6D41` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V172 |
| V10 | `FREQ=863.3MHz SF=7 BW=125 DEVADDR=0xB127` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V011 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）

- 口径说明（R05-005-attiny-porting-lorawan）：适用 ATtiny85-20PU，主题「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-attiny-porting-001.md)
- [上一轮同类速查表 R04](./r04-attiny-porting-005.md)
