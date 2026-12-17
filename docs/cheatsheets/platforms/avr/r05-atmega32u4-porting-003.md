---
title: "ATmega32U4 移植/验证速查表：从 ATmega328P 迁到 ATmega32U4——外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置（ATmega328P → ATmega32U4 · R05-003）"
description: "ATmega32U4 移植/验证速查表：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置；适用 ATmega32U4-AU（TQFP-44） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega32u4"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega32u4"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / ATmega32U4-AU（TQFP-44） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
---

# ATmega32U4 移植/验证速查表：从 ATmega328P 迁到 ATmega32U4——外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置（ATmega328P → ATmega32U4 · R05-003）

> **适用型号/版本**：ATmega32U4（代表：ATmega32U4-AU（TQFP-44））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-atmega32u4-porting-ethernet

## 适用范围与版本

- 适用型号：ATmega32U4-AU（TQFP-44）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器） / 8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM / 32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 / Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置
- 源平台口径：ATmega328P 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：ATmega32U4 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（avr / atmega32u4）
- 核验日期：2026-12-16
- 本页编号：R05-003-atmega32u4-porting-ethernet

## 12 个核心要点

1. **迁移范围与版本基线｜从 ATmega328P 平台迁到 ATmega32U4 平台**：本页比较 ATmega328P 与 ATmega32U4 在「外接以太网控制器（SPI W5500）：W5500 链路状态与速率设置」（以太网/LwIP）上的实现差异，核验日期 2026-12-16，本表编号 R05-003-atmega32u4-porting-ethernet；源 SDK 基线 avr-gcc 14.2 + avr-libc 2.2.0，目标 SDK 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 Microchip ATmega328P Datasheet DS40002061，目标文档 Microchip ATmega32U4 Datasheet DS40002166。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ATmega328P：无内置以太网 MAC，本篇经 SPI 外接 W5500 以太网控制器，主控运用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换。（ATmega328P 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；ATmega32U4：） 无内置以太网 MAC，本篇经 SPI 外接 W5500 以太网控制器，主控运用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换。（ATmega32U4 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） 与 UCSR1B |= (1 &lt;&lt; RXCIE1) 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：ATmega328P：USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 并且驱动）；D0/RX（PD0，串口下载占时勿用）。ATmega32U4：USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 并且驱动）；USB D-/D+（片内 USB 控制器，按板卡与保险丝/晶振设计）。ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；ATmega32U4：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ATmega328P：TWDR；TWSR。ATmega32U4：SPSR；SPDR。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 Microchip ATmega328P Datasheet DS40002061 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ATmega328P：UDR0 = c；ISR(USART_RX_vect)；命令 `echo verify`。ATmega32U4：UDR1 = c；ISR(USART1_RX_vect)；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：ATmega328P：INT 接 INT0/INT1/PCINT 并清 Sn_IR，调试先查 SPI 回读与链路状态；ATmega32U4：INT 接 INT0/INT1/PCINT 并清 Sn_IR，调试先查 SPI 回读与链路状态。对照表 5 行给出引脚/控制器/API/错误/测试维度，复核卡与示例向量带 R05-003-atmega32u4-porting-ethernet 定位码；先按 写代码前先锁定 晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） 与 UCSR1B |= (1 &lt;&lt; RXCIE1) 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 以太网/LwIP 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：ATmega328P 无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；ATmega328P 有 1 个硬件 USART、SPI 与 TWI，无片内无线/以太网；ATmega32U4 ） 无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；ATmega32U4 有 1 个硬件 USART、SPI 与片内 USB 控制器（USB CDC/DFU 可用），无片内无线/以太网；BLE/蓝牙低功耗（BLE）：ATmega328P 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若采用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；ATmega32U4 ） 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若采用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；Thread/Zigbee/802.15.4（Thread）：ATmega328P 无内置 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；ATmega32U4 ） 无内置 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；LoRaWAN/Sub-GHz（LoRaWAN）：ATmega328P 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；ATmega32U4 ） 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；MQTT/HTTP/应用协议（MQTT）：ATmega328P 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；ATmega32U4 ） 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：ATmega328P 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；ATmega32U4 ） 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：ATmega328P 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM；ATmega32U4 ） 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ATmega328P：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；5V/3.3V LDO 与电平转换板（独立供电共地）。ATmega32U4：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；5V/3.3V LDO 与电平转换板（独立供电共地）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ATmega328P：Socket 打开失败（Sn_CR 未清/端口被占用）；Sn_IR 中断未清导致反复触发；TCP 连接超时（ARP 失败/对端未监听/路由错）。ATmega32U4：Socket 打开失败（Sn_CR 未清/端口被占用）；Sn_IR 中断未清导致反复触发；TCP 连接超时（ARP 失败/对端未监听/路由错）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ATmega328P：AVR 接 W5500 时 SPI 模式 0、先低时钟读版本寄存器核实通信，CS 独立 GPIO 并在事务全程拉低；ATmega32U4：AVR 接 W5500 时 SPI 模式 0、先低时钟读版本寄存器核实通信，CS 独立 GPIO 并在事务全程拉低。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 Microchip ATmega328P Datasheet DS40002061 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ATmega32U4 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 ATmega328P 与 ATmega32U4 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-003-atmega32u4-porting-ethernet；源侧 ATmega328P 依据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验），目标侧 ATmega32U4 依据 Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT） 与 Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ATmega328P 做法/寄存器/API | ATmega32U4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ATmega328P：USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | ATmega32U4：USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | 按「外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置」逐项改写并回归；先查 ATmega328P 与 ATmega32U4 的协议能力口径，再执行验证步骤（R05-003） |
| 控制器实例/寄存器/接口 | ATmega328P：TWDR | ATmega32U4：SPSR | 按「外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置」逐项改写并回归；先查 ATmega328P 与 ATmega32U4 的协议能力口径，再执行验证步骤（R05-003） |
| API/命令/工具链 | ATmega328P：UDR0 = c | ATmega32U4：UDR1 = c | 按「外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置」逐项改写并回归；先查 ATmega328P 与 ATmega32U4 的协议能力口径，再执行验证步骤（R05-003） |
| 错误码/重试/日志 | ATmega328P：Socket 打开失败（Sn_CR 未清/端口被占用） | ATmega32U4：Socket 打开失败（Sn_CR 未清/端口被占用） | 按「外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置」逐项改写并回归；先查 ATmega328P 与 ATmega32U4 的协议能力口径，再执行验证步骤（R05-003） |
| 固件/安全/验证与回归 | ATmega328P：avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i | ATmega32U4：avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i | 按「外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置」逐项改写并回归；先查 ATmega328P 与 ATmega32U4 的协议能力口径，再执行验证步骤（R05-003） |

## 命令 / 代码片段

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · ATmega328P · R05-003
 * 主题: 外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置 | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO */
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

### ATmega32U4 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega32U4 · ATmega32U4-AU（TQFP-44） · R05-003
 * 主题: 外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置 | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA */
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
    /* 5V AVR 的 SCK/MOSI/CS 必须电平转换到 3.3V；读 VERSIONR 与 Socket 流程见 UDR1 */
}
```

## 使用与核验建议

围绕 ATmega32U4 的「外接以太网控制器（SPI W5500）：W5500 链路状态与速率设置」，先在实板或仿真中复验 UCSR1C，再对照 UCSR1B /= (1 &lt;&lt; RXCIE1) 与下方表格完成无线/网络链路复核。 本篇给出从 ATmega328P 平台迁到 ATmega32U4 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-atmega32u4-porting-ethernet）。

## 易错点与边界条件

- Socket 打开失败（Sn_CR 未清/端口被占用）（本表 R05-003-atmega32u4-porting-ethernet 观察项）。
- Sn_IR 中断未清导致反复触发（本篇 R05-003-atmega32u4-porting-ethernet 观察项）。
- TCP 连接超时（ARP 失败/对端未监听/路由错）（本表 R05-003-atmega32u4-porting-ethernet 观察项）。
- 复现边界：R05-003 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-003-atmega32u4-porting-ethernet）
- 版本边界：R05-003-atmega32u4-porting-ethernet 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATmega328P 平台迁到 ATmega32U4 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ATmega328P 与 ATmega32U4 的 以太网/LwIP 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 UCSR1C 的目标接口与 atmega328p→atmega32u4 差异（R05-003-atmega32u4-porting-ethernet）。
- 步骤 2（控制器/寄存器/接口）：把源侧 TWDR 改写为目标侧 SPSR，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-003-atmega32u4-porting-ethernet）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 UDR0 = c 改写为目标侧 UDR1 = c，重写连接/收发/重试/TLS 证书与 Socket 打开失败（Sn_CR 未清/端口被占用） 的错误恢复（R05-003-atmega32u4-porting-ethernet）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-003-atmega32u4-porting-ethernet）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ATmega32U4 版本、实测数据与遗留差异（R05-003-atmega32u4-porting-ethernet）。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（ATmega32U4-AU（TQFP-44））：围绕「外接以太网控制器（SPI W5500）：W5500 链路状态与速率设置」在 UCSR1C 上搭建最小复验，记录 `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` 的输出，并查验 `EIMSK` 的读回值。
- 任务 B：以 UCSR1B /= (1 &lt;&lt; RXCIE1) 作交叉查验，对照 `MCUCR` 与 `D3/SCL（PD0/INT0/PCINT/PWM）` 查验电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「SPI 模式/时钟相位错导致读写数据错位」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ATmega32U4-AU（TQFP-44）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：以太网/LwIP（交叉八类）｜R05-003｜本表 R05-003-atmega32u4-porting-ethernet｜核验人/日期：______。

```bash
# R05-003 复核命令单 | ATmega32U4 | ATmega32U4-AU（TQFP-44）
# 主题: 外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置 | 域: 以太网/LwIP | 焦点: UCSR1C
avr-objdump -d firmware.elf | grep -A15 __vector_1
picocom -b 115200 /dev/ttyUSB0
avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | D0/RX（PD2，USB 复用，勿作普通 IO）；D2/SDA（PD1/INT1/PCINT） | SPSR / USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） 的复用、电平与天线净空核对 | R05-003-P329 |
| 寄存器/接口与配置值（示例） | USART1_UDRE_vect / SPSR | 示例位域/配置值 0x36；按 Microchip ATmega328P Datasheet DS40002061 读回 | R05-003-R828 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 73 ms；超时示例 1429 ms；速率档位示例 1300 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T923 |
| 保护/恢复与错误项 | 错误示例：Sn_IR 中断未清导致反复触发；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E275 |
| 复核命令与证据 | `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` | ATmega32U4-AU（TQFP-44）；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C542 |

- 本页核对顺序：D0/RX（PD2，USB 复用，勿作普通 IO） → USART1_UDRE_vect → Sn_IR 中断未清导致反复触发 → `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-atmega32u4-porting-ethernet-4370；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | USB D-/D+（片内 USB 控制器，按板卡与保险丝/晶振设计） | PRR1 | while (!(UCSR1A & (1 &lt;&lt; UDRE1))) | W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/电平/供电错） | `arduino-cli compile --fqbn arduino:avr:leonardo` | R05-003-atmega32u4-porting-ethernet-S1-3149 |
| 快照 2（以太网/LwIP） | D0/RX（PD2，USB 复用，勿作普通 IO） | UDCON | UDR1 = c | SPI 模式/时钟相位错导致读写数据错位 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R05-003-atmega32u4-porting-ethernet-S2-6049 |
| 快照 3（以太网/LwIP） | D1/TX（PD3，USB 复用） | UHWCON | ISR(USART1_RX_vect) | W5500 复位未完成或 PHY Link Down（网线/变压器） | `picocom -b 115200 /dev/ttyUSB0` | R05-003-atmega32u4-porting-ethernet-S3-0918 |
| 快照 4（以太网/LwIP） | D2/SDA（PD1/INT1/PCINT） | USBSTA | SPCR /= (1 &lt;&lt; SPE) / (1 &lt;&lt; MSTR) | Socket 打开失败（Sn_CR 未清/端口被占用） | `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R05-003-atmega32u4-porting-ethernet-S4-2445 |
| 快照 5（以太网/LwIP） | D3/SCL（PD0/INT0/PCINT/PWM） | UDR1 | SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF))) | Sn_IR 中断未清导致反复触发 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-003-atmega32u4-porting-ethernet-S5-5951 |
| 快照 6（以太网/LwIP） | D4（PD4） | UCSR1A | TWCR = (1 &lt;&lt; TWINT) / (1 &lt;&lt; TWEN) | TCP 连接超时（ARP 失败/对端未监听/路由错） | `avr-size --format=avr --mcu=atmega32u4 firmware.elf` | R05-003-atmega32u4-porting-ethernet-S6-2152 |
| 快照 7（以太网/LwIP） | UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | UCSR1B | UCSR1B /= (1 &lt;&lt; RXEN1) / (1 &lt;&lt; TXEN1) | AVR SRAM 不足（Socket 缓冲/AT 行/响应拼接超出 2 KB 级内存） | `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` | R05-003-atmega32u4-porting-ethernet-S7-0806 |
| 快照 8（以太网/LwIP） | SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） | UCSR1C | UCSR1B /= (1 &lt;&lt; RXCIE1) | 5V AVR GPIO 直连 3.3V W5500 损坏引脚（未电平转换） | `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` | R05-003-atmega32u4-porting-ethernet-S8-9220 |
| 快照 9（以太网/LwIP） | I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | UBRR1L | UBRR1L = 8 | W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/电平/供电错） | `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R05-003-atmega32u4-porting-ethernet-S9-2053 |
| 快照 10（以太网/LwIP） | 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） | UBRR1H | while (!(UCSR1A & (1 &lt;&lt; UDRE1))) | SPI 模式/时钟相位错导致读写数据错位 | `arduino-cli compile --fqbn arduino:avr:leonardo` | R05-003-atmega32u4-porting-ethernet-S10-9327 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:48:76 IP=192.168.10.79 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V732 |
| V2 | `MAC=02:00:00:00:3D:AA IP=192.168.10.161 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V099 |
| V3 | `MAC=02:00:00:00:59:2D IP=192.168.10.69 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V087 |
| V4 | `MAC=02:00:00:00:07:81 IP=192.168.10.75 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V486 |
| V5 | `MAC=02:00:00:00:43:72 IP=192.168.10.134 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V791 |
| V6 | `MAC=02:00:00:00:71:E8 IP=192.168.10.124 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V153 |
| V7 | `MAC=02:00:00:00:71:E3 IP=192.168.10.74 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V314 |
| V8 | `MAC=02:00:00:00:E3:9C IP=192.168.10.73 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V535 |
| V9 | `MAC=02:00:00:00:59:94 IP=192.168.10.34 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V685 |
| V10 | `MAC=02:00:00:00:CF:BA IP=192.168.10.163 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V539 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）

- 口径说明（R05-003-atmega32u4-porting-ethernet）：适用 ATmega32U4-AU（TQFP-44），主题「外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-atmega32u4-porting-004.md)
- [上一轮同类速查表 R04](./r04-atmega32u4-porting-003.md)
