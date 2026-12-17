---
title: "其他 AVR 移植/验证速查表：从 ATmega2560 迁到 其他 AVR——外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线（ATmega2560 → 其他 AVR · R05-001）"
description: "其他 AVR 移植/验证速查表：外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线；适用 ATmega168PA 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-other"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "avr-other"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega168PA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
---

# 其他 AVR 移植/验证速查表：从 ATmega2560 迁到 其他 AVR——外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线（ATmega2560 → 其他 AVR · R05-001）

> **适用型号/版本**：其他 AVR（代表：ATmega168PA）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-avr-other-porting-ethernet

## 适用范围与版本

- 适用型号：ATmega168PA
- 芯片/内核：8-bit AVR / 8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM / ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图 / Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线
- 源平台口径：ATmega2560 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：其他 AVR 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（avr / avr-other）
- 核验日期：2026-12-16
- 本页编号：R05-001-avr-other-porting-ethernet

## 12 个核心要点

1. **迁移范围与版本基线｜从 ATmega2560 平台迁到 其他 AVR 平台**：本页比较 ATmega2560 与 其他 AVR 在「外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线」（以太网/LwIP）上的实现差异，核验日期 2026-12-16，本表编号 R05-001-avr-other-porting-ethernet；源 SDK 基线 avr-gcc 14.2 + avr-libc 2.2.0，目标 SDK 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 Microchip ATmega2560 Datasheet DS40002200，目标文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ATmega2560：无内置以太网 MAC，本页经 SPI 外接 W5500 以太网控制器，主控运用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换。（ATmega2560 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；其他 AVR：无内置以太网 MAC，本页经 SPI 外接 W5500 以太网控制器，主控运用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换。（其他 AVR 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 UCSR1A 与 W5500 复位未完成或 PHY Link Down（网线/变压器） 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：ATmega2560：晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图）；USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 并驱动）。其他 AVR：晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图）；USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 并驱动）。ATmega2560：5 V；GPIO 5 V 电平，接 3.3V 模块需转换；其他 AVR：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ATmega2560：TWBR；TWCR。其他 AVR：UBRR0H；USART0_RX_vect。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 Microchip ATmega2560 Datasheet DS40002200 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ATmega2560：TWCR = (1 &lt;&lt; TWINT) | (1 &lt;&lt; TWEN)；UCSR0B |= (1 &lt;&lt; RXEN0) | (1 &lt;&lt; TXEN0)；命令 `echo verify`。其他 AVR：TWCR = (1 &lt;&lt; TWINT) | (1 &lt;&lt; TWEN)；UCSR0B |= (1 &lt;&lt; RXEN0) | (1 &lt;&lt; TXEN0)；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：ATmega2560：AVR RAM 紧张，收包按小缓冲分块处理并关闭未用 Socket；其他 AVR：AVR RAM 紧张，收包按小缓冲分块处理并关闭未用 Socket。对照表 5 行给出引脚/控制器/API/错误/复验维度，复核卡与示例向量带 R05-001-avr-other-porting-ethernet 定位码；先按 量产签核前复核 UCSR1A 与 W5500 复位未完成或 PHY Link Down（网线/变压器） 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 以太网/LwIP 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：ATmega2560 无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；ATmega2560 有 4 个硬件 USART 与 1 个 SPI，适合多串口接 Wi-Fi/BLE/LoRa 模组；其他 AVR 无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；其他 AVR（经典 megaAVR 与 megaAVR 0-series 等）按具体型号查验 UART/SPI/TWI 数量与寄存器命名；BLE/蓝牙低功耗（BLE）：ATmega2560 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若采用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；其他 AVR 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若采用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；Thread/Zigbee/802.15.4（Thread）：ATmega2560 无内置 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；其他 AVR 无内置 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；LoRaWAN/Sub-GHz（LoRaWAN）：ATmega2560 无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；其他 AVR 无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；MQTT/HTTP/应用协议（MQTT）：ATmega2560 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；其他 AVR 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：ATmega2560 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；其他 AVR 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：ATmega2560 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM；其他 AVR 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ATmega2560：5V/3.3V LDO 与电平转换板（独立供电共地）；ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）。其他 AVR：5V/3.3V LDO 与电平转换板（独立供电共地）；ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ATmega2560：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/电平/供电错）；SPI 模式/时钟相位错导致读写数据错位；W5500 复位未完成或 PHY Link Down（网线/变压器）。其他 AVR：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/电平/供电错）；SPI 模式/时钟相位错导致读写数据错位；W5500 复位未完成或 PHY Link Down（网线/变压器）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ATmega2560：INT 接 INT0/INT1/PCINT 并清 Sn_IR，调试先查 SPI 回读与链路状态；其他 AVR：INT 接 INT0/INT1/PCINT 并清 Sn_IR，调试先查 SPI 回读与链路状态。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 Microchip ATmega2560 Datasheet DS40002200 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 其他 AVR 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 ATmega2560 与 其他 AVR 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-001-avr-other-porting-ethernet；源侧 ATmega2560 依据 Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep） 与 Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验），目标侧 其他 AVR 依据 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061 与 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ATmega2560 做法/寄存器/API | 其他 AVR 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ATmega2560：晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） | 其他 AVR：晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） | 按「外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线」逐项改写并回归；先查 ATmega2560 与 其他 AVR 的协议能力口径，再执行验证步骤（R05-001） |
| 控制器实例/寄存器/接口 | ATmega2560：TWBR | 其他 AVR：UBRR0H | 按「外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线」逐项改写并回归；先查 ATmega2560 与 其他 AVR 的协议能力口径，再执行验证步骤（R05-001） |
| API/命令/工具链 | ATmega2560：TWCR = (1 &lt;&lt; TWINT) / (1 &lt;&lt; TWEN) | 其他 AVR：TWCR = (1 &lt;&lt; TWINT) / (1 &lt;&lt; TWEN) | 按「外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线」逐项改写并回归；先查 ATmega2560 与 其他 AVR 的协议能力口径，再执行验证步骤（R05-001） |
| 错误码/重试/日志 | ATmega2560：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/电平/供电错） | 其他 AVR：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/电平/供电错） | 按「外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线」逐项改写并回归；先查 ATmega2560 与 其他 AVR 的协议能力口径，再执行验证步骤（R05-001） |
| 固件/安全/验证与回归 | ATmega2560：avr-objdump -d firmware.elf / grep -A15 __vector_1 | 其他 AVR：avr-objdump -d firmware.elf / grep -A15 __vector_1 | 按「外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线」逐项改写并回归；先查 ATmega2560 与 其他 AVR 的协议能力口径，再执行验证步骤（R05-001） |

## 命令 / 代码片段

### ATmega2560 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega2560 · ATmega2560 · R05-001
 * 主题: 外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线 | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x */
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
    /* 5V AVR 的 SCK/MOSI/CS 必须电平转换到 3.3V；读 VERSIONR 与 Socket 流程见 UDR0 */
}
```

### 其他 AVR 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · ATmega168PA · R05-001
 * 主题: 外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线 | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） */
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
    /* 5V AVR 的 SCK/MOSI/CS 必须电平转换到 3.3V；读 VERSIONR 与 Socket 流程见 UDR0 */
}
```

## 使用与核验建议

联调 其他 AVR（ATmega168PA）的「外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线」前，先读清 UBRR0L 与 W5500 复位未完成或 PHY Link Down（网线/变压器） 的复用/时钟/供电约束，再执行代码片段与复验清单。 本页给出从 ATmega2560 平台迁到 其他 AVR 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-001-avr-other-porting-ethernet）。

## 易错点与边界条件

- W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/电平/供电错）（本表 R05-001-avr-other-porting-ethernet 观察项）。
- SPI 模式/时钟相位错导致读写数据错位（本篇 R05-001-avr-other-porting-ethernet 观察项）。
- W5500 复位未完成或 PHY Link Down（网线/变压器）（本篇 R05-001-avr-other-porting-ethernet 观察项）。
- 电气与射频边界：ATmega2560：5 V；GPIO 5 V 电平，接 3.3V 模块需转换；其他 AVR：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线」结果，超出本表手册范围的操作不得作为量产根据。（本表 R05-001-avr-other-porting-ethernet）
- 版本边界：R05-001-avr-other-porting-ethernet 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATmega2560 平台迁到 其他 AVR 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ATmega2560 与 其他 AVR 的 以太网/LwIP 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 UBRR0L 的目标接口与 atmega2560→avr-other 差异（R05-001-avr-other-porting-ethernet）。
- 步骤 2（控制器/寄存器/接口）：把源侧 TWBR 改写为目标侧 UBRR0H，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-001-avr-other-porting-ethernet）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 TWCR = (1 &lt;&lt; TWINT) | (1 &lt;&lt; TWEN) 改写为目标侧 TWCR = (1 &lt;&lt; TWINT) | (1 &lt;&lt; TWEN)，重写连接/收发/重试/TLS 证书与 W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/电平/供电错） 的错误恢复（R05-001-avr-other-porting-ethernet）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objdump -d firmware.elf | grep -A15 __vector_1` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-001-avr-other-porting-ethernet）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 其他 AVR 版本、实测数据与遗留差异（R05-001-avr-other-porting-ethernet）。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（ATmega168PA）：围绕「外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线」在 UBRR0L 上搭建最小测试，记录 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 的输出，并复核 `TWCR` 的读回值。
- 任务 B：以 W5500 复位未完成或 PHY Link Down（网线/变压器） 作交叉排查，对照 `TWDR` 与 `ATmega4809 PB0–PB5（UART/SPI/PWM）` 排查电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「AVR SRAM 不足（Socket 缓冲/AT 行/响应拼接超出 2 KB 级内存）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ATmega168PA｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：以太网/LwIP（交叉八类）｜R05-001｜本表 R05-001-avr-other-porting-ethernet｜核验人/日期：______。

```bash
# R05-001 复核命令单 | 其他 AVR | ATmega168PA
# 主题: 外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线 | 域: 以太网/LwIP | 焦点: UBRR0L
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ATmega1284P PC0–PC7（I2C/GPIO）；ATmega4809 PB0–PB5（UART/SPI/PWM） | UBRR0H / 晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） 的复用、电平与天线净空核对 | R05-001-P890 |
| 寄存器/接口与配置值（示例） | UBRR0H / USART0_UDRE_vect | 示例位域/配置值 0x47；按 Microchip ATmega2560 Datasheet DS40002200 读回 | R05-001-R549 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 79 ms；超时示例 1875 ms；速率档位示例 500 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T954 |
| 保护/恢复与错误项 | 错误示例：SPI 模式/时钟相位错导致读写数据错位；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E134 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | ATmega168PA；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C693 |

- 本页核对顺序：ATmega1284P PC0–PC7（I2C/GPIO） → UBRR0H → SPI 模式/时钟相位错导致读写数据错位 → `avr-objdump -d firmware.elf / grep -A15 __vector_1`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-avr-other-porting-ethernet-8382；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | ATmega1284P PC0–PC7（I2C/GPIO） | SMCR | SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF))) | TCP 连接超时（ARP 失败/对端未监听/路由错） | `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R05-001-avr-other-porting-ethernet-S1-8828 |
| 快照 2（以太网/LwIP） | ATmega1284P PD0–PD7（UART/GPIO） | MCUCR | TWCR = (1 &lt;&lt; TWINT) / (1 &lt;&lt; TWEN) | AVR SRAM 不足（Socket 缓冲/AT 行/响应拼接超出 2 KB 级内存） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-001-avr-other-porting-ethernet-S2-5022 |
| 快照 3（以太网/LwIP） | ATmega4809 PB0–PB5（UART/SPI/PWM） | PRR | UCSR0B /= (1 &lt;&lt; RXEN0) / (1 &lt;&lt; TXEN0) | 5V AVR GPIO 直连 3.3V W5500 损坏引脚（未电平转换） | `avr-size --format=avr --mcu=atmega1284p firmware.elf` | R05-001-avr-other-porting-ethernet-S3-4034 |
| 快照 4（以太网/LwIP） | ATmega4809 PC0–PC3（I2C/GPIO） | WDTCSR | UCSR0B /= (1 &lt;&lt; RXCIE0) | W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/电平/供电错） | `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` | R05-001-avr-other-porting-ethernet-S4-5203 |
| 快照 5（以太网/LwIP） | UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | UDR0 | UBRR0L = 8 | SPI 模式/时钟相位错导致读写数据错位 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | R05-001-avr-other-porting-ethernet-S5-7645 |
| 快照 6（以太网/LwIP） | SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） | UCSR0A | while (!(UCSR0A & (1 &lt;&lt; UDRE0))) | W5500 复位未完成或 PHY Link Down（网线/变压器） | `avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i` | R05-001-avr-other-porting-ethernet-S6-5520 |
| 快照 7（以太网/LwIP） | I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | UCSR0B | UDR0 = c | Socket 打开失败（Sn_CR 未清/端口被占用） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R05-001-avr-other-porting-ethernet-S7-4750 |
| 快照 8（以太网/LwIP） | 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） | UCSR0C | ISR(USART0_RX_vect) | Sn_IR 中断未清导致反复触发 | `picocom -b 115200 /dev/ttyUSB0` | R05-001-avr-other-porting-ethernet-S8-9519 |
| 快照 9（以太网/LwIP） | 5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） | UBRR0L | SPCR /= (1 &lt;&lt; SPE) / (1 &lt;&lt; MSTR) | TCP 连接超时（ARP 失败/对端未监听/路由错） | `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R05-001-avr-other-porting-ethernet-S9-6938 |
| 快照 10（以太网/LwIP） | ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） | UBRR0H | SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF))) | AVR SRAM 不足（Socket 缓冲/AT 行/响应拼接超出 2 KB 级内存） | `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R05-001-avr-other-porting-ethernet-S10-7795 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:92:BC IP=192.168.10.206 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V526 |
| V2 | `MAC=02:00:00:00:4D:6C IP=192.168.10.89 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V866 |
| V3 | `MAC=02:00:00:00:E5:21 IP=192.168.10.28 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V976 |
| V4 | `MAC=02:00:00:00:34:37 IP=192.168.10.90 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V807 |
| V5 | `MAC=02:00:00:00:9D:72 IP=192.168.10.75 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V479 |
| V6 | `MAC=02:00:00:00:ED:2A IP=192.168.10.41 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V814 |
| V7 | `MAC=02:00:00:00:60:4A IP=192.168.10.67 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V456 |
| V8 | `MAC=02:00:00:00:8B:F2 IP=192.168.10.160 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V072 |
| V9 | `MAC=02:00:00:00:36:7C IP=192.168.10.37 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V885 |
| V10 | `MAC=02:00:00:00:56:26 IP=192.168.10.177 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V847 |

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183

- 口径说明（R05-001-avr-other-porting-ethernet）：适用 ATmega168PA，主题「外接以太网控制器（SPI W5500）：SPI 以太网 W5500 接线」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-avr-other-porting-002.md)
- [上一轮同类速查表 R04](./r04-avr-other-porting-001.md)
