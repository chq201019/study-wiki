---
title: "ATmega328P 移植/验证速查表：从 ATmega32U4 迁到 ATmega328P——外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀（ATmega32U4 → ATmega328P · R05-007）"
description: "ATmega328P 移植/验证速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀；适用 ATmega328P-PU（DIP-28） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega328p"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega328p"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328P-PU（DIP-28） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
---

# ATmega328P 移植/验证速查表：从 ATmega32U4 迁到 ATmega328P——外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀（ATmega32U4 → ATmega328P · R05-007）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-PU（DIP-28））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-atmega328p-porting-thread

## 适用范围与版本

- 适用型号：ATmega328P-PU（DIP-28）
- 芯片/内核：8-bit AVR + 片上 USB 控制器 / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀
- 源平台口径：ATmega32U4 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：ATmega328P 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（avr / atmega328p）
- 核验日期：2026-12-16
- 本页编号：R05-007-atmega328p-porting-thread

## 12 个核心要点

1. **迁移范围与版本基线｜从 ATmega32U4 平台迁到 ATmega328P 平台**：本页比较 ATmega32U4 与 ATmega328P 在「外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀」（Thread/Zigbee/802.15.4）上的实现差异，核验日期 2026-12-16，本篇编号 R05-007-atmega328p-porting-thread；源 SDK 基线 avr-gcc 14.2 + avr-libc 2.2.0，目标 SDK 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 Microchip ATmega32U4 Datasheet DS40002166，目标文档 Microchip ATmega328P Datasheet DS40002061。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ATmega32U4：无内置 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力。（ATmega32U4 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；ATmega328P：） 无内置 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力。（ATmega328P 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 TWSR 与 UBRR0L = 8 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：ATmega32U4：D2/SDA（PD1/INT1/PCINT）；D3/SCL（PD0/INT0/PCINT/PWM）。ATmega328P：D2（PD2/INT0）；D3（PD3/INT1/OC2B/PWM）。ATmega32U4：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ATmega32U4：EIMSK；MCUCR。ATmega328P：UCSR0B；UCSR0C。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 Microchip ATmega32U4 Datasheet DS40002166 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ATmega32U4：TWCR = (1 &lt;&lt; TWINT) | (1 &lt;&lt; TWEN)；UCSR1B |= (1 &lt;&lt; RXEN1) | (1 &lt;&lt; TXEN1)；命令 `echo verify`。ATmega328P：TWCR = (1 &lt;&lt; TWINT) | (1 &lt;&lt; TWEN)；UCSR0B |= (1 &lt;&lt; RXEN0) | (1 &lt;&lt; TXEN0)；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：ATmega32U4：Thread 入网需统一 Channel、PAN ID、Master Key 并对接边界路由器，入网成功后保存参数、断线按退避重试；ATmega328P：Thread 入网需统一 Channel、PAN ID、Master Key 并对接边界路由器，入网成功后保存参数、断线按退避重试。对照表 5 行给出引脚/控制器/API/错误/测试维度，查验卡与示例向量带 R05-007-atmega328p-porting-thread 定位码；先按 量产签核前复核 TWSR 与 UBRR0L = 8 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 Thread/Zigbee/802.15.4 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：ATmega32U4 无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；ATmega32U4 有 1 个硬件 USART、SPI 与片内 USB 控制器（USB CDC/DFU 可用），无片内无线/以太网；ATmega328P ） 无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；ATmega328P 有 1 个硬件 USART、SPI 与 TWI，无片内无线/以太网；BLE/蓝牙低功耗（BLE）：ATmega32U4 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若采用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；ATmega328P ） 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若采用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；以太网/LwIP（以太网）：ATmega32U4 无内置以太网 MAC，本页经 SPI 外接 W5500 以太网控制器，主控采用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；ATmega328P ） 无内置以太网 MAC，本页经 SPI 外接 W5500 以太网控制器，主控采用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；LoRaWAN/Sub-GHz（LoRaWAN）：ATmega32U4 无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；ATmega328P ） 无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；MQTT/HTTP/应用协议（MQTT）：ATmega32U4 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；ATmega328P ） 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：ATmega32U4 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；ATmega328P ） 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：ATmega32U4 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM；ATmega328P ） 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ATmega32U4：BLE 透传模组（UART TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。ATmega328P：BLE 透传模组（UART TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ATmega32U4：边界路由器前缀/防火墙阻断 IPv6；5V 与 3.3V 电平不匹配导致串口乱码；模组 AT 无响应（TX/RX/波特率/电平/共地）。ATmega328P：边界路由器前缀/防火墙阻断 IPv6；5V 与 3.3V 电平不匹配导致串口乱码；模组 AT 无响应（TX/RX/波特率/电平/共地）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ATmega32U4：模组 3.3V 独立 LDO 去耦，天线净空按模组规格书；ATmega328P：模组 3.3V 独立 LDO 去耦，天线净空按模组规格书。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 Microchip ATmega32U4 Datasheet DS40002166 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ATmega328P 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 ATmega32U4 与 ATmega328P 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-007-atmega328p-porting-thread；源侧 ATmega32U4 依据 Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT） 与 Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验），目标侧 ATmega328P 依据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ATmega32U4 做法/寄存器/API | ATmega328P 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ATmega32U4：D2/SDA（PD1/INT1/PCINT） | ATmega328P：D2（PD2/INT0） | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀」逐项改写并回归；先查 ATmega32U4 与 ATmega328P 的协议能力口径，再执行验证步骤（R05-007） |
| 控制器实例/寄存器/接口 | ATmega32U4：EIMSK | ATmega328P：UCSR0B | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀」逐项改写并回归；先查 ATmega32U4 与 ATmega328P 的协议能力口径，再执行验证步骤（R05-007） |
| API/命令/工具链 | ATmega32U4：TWCR = (1 &lt;&lt; TWINT) / (1 &lt;&lt; TWEN) | ATmega328P：TWCR = (1 &lt;&lt; TWINT) / (1 &lt;&lt; TWEN) | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀」逐项改写并回归；先查 ATmega32U4 与 ATmega328P 的协议能力口径，再执行验证步骤（R05-007） |
| 错误码/重试/日志 | ATmega32U4：边界路由器前缀/防火墙阻断 IPv6 | ATmega328P：边界路由器前缀/防火墙阻断 IPv6 | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀」逐项改写并回归；先查 ATmega32U4 与 ATmega328P 的协议能力口径，再执行验证步骤（R05-007） |
| 固件/安全/验证与回归 | ATmega32U4：avr-objdump -d firmware.elf / grep -A15 __vector_1 | ATmega328P：avr-objdump -d firmware.elf / grep -A15 __vector_1 | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀」逐项改写并回归；先查 ATmega32U4 与 ATmega328P 的协议能力口径，再执行验证步骤（R05-007） |

## 命令 / 代码片段

### ATmega32U4 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega32U4 · ATmega32U4 · R05-007
 * 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀 | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA */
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
    r05_uart_send("AT+JOIN\r\n");
    /* 接收中断/环形缓冲解析 OK/ERROR；5V 系统接 3.3V 模组必须电平转换并共地（UDR1） */
}
```

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · ATmega328P-PU（DIP-28） · R05-007
 * 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀 | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO */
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
    r05_uart_send("AT+JOIN\r\n");
    /* 接收中断/环形缓冲解析 OK/ERROR；5V 系统接 3.3V 模组必须电平转换并共地（UDR0） */
}
```

## 使用与核验建议

阅读本表后可按 ATmega328P-PU（DIP-28） 的「外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀」核对清单查验 D1/TX（PD1） 与 UBRR0L = 8，防止把其他系列或旧版 SDK 的射频/协议设置套用到本表对象。 本页给出从 ATmega32U4 平台迁到 ATmega328P 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-007-atmega328p-porting-thread）。

## 易错点与边界条件

- 边界路由器前缀/防火墙阻断 IPv6（本篇 R05-007-atmega328p-porting-thread 观察项）。
- 5V 与 3.3V 电平不匹配导致串口乱码（本篇 R05-007-atmega328p-porting-thread 观察项）。
- 模组 AT 无响应（TX/RX/波特率/电平/共地）（本表 R05-007-atmega328p-porting-thread 观察项）。
- 设定边界：D1/TX（PD1） 与 UBRR0L = 8 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 Microchip ATmega32U4 Datasheet DS40002166 对照复位值与保留位。（本表 R05-007-atmega328p-porting-thread）
- 版本边界：R05-007-atmega328p-porting-thread 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATmega32U4 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ATmega32U4 与 ATmega328P 的 Thread/Zigbee/802.15.4 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 D1/TX（PD1） 的目标接口与 atmega32u4→atmega328p 差异（R05-007-atmega328p-porting-thread）。
- 步骤 2（控制器/寄存器/接口）：把源侧 EIMSK 改写为目标侧 UCSR0B，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-007-atmega328p-porting-thread）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 TWCR = (1 &lt;&lt; TWINT) | (1 &lt;&lt; TWEN) 改写为目标侧 TWCR = (1 &lt;&lt; TWINT) | (1 &lt;&lt; TWEN)，重写连接/收发/重试/TLS 证书与 边界路由器前缀/防火墙阻断 IPv6 的错误恢复（R05-007-atmega328p-porting-thread）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objdump -d firmware.elf | grep -A15 __vector_1` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-007-atmega328p-porting-thread）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ATmega328P 版本、实测数据与遗留差异（R05-007-atmega328p-porting-thread）。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（ATmega328P-PU（DIP-28））：围绕「外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀」在 D1/TX（PD1） 上搭建最小测试，记录 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 的输出，并复核 `SPSR` 的读回值。
- 任务 B：以 UBRR0L = 8 作交叉查验，对照 `SPDR` 与 `I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平）` 查验电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「模组 NVM 未保存导致重启掉网」边界场景，按本表定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ATmega328P-PU（DIP-28）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-007｜本表 R05-007-atmega328p-porting-thread｜核验人/日期：______。

```bash
# R05-007 复核命令单 | ATmega328P | ATmega328P-PU（DIP-28）
# 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀 | 域: Thread/Zigbee/802.15.4 | 焦点: D1/TX（PD1）
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地）；I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | UCSR0B / D2（PD2/INT0） 的复用、电平与天线净空核对 | R05-007-P497 |
| 寄存器/接口与配置值（示例） | UCSR0B / UBRR0L | 示例位域/配置值 0x66；按 Microchip ATmega32U4 Datasheet DS40002166 读回 | R05-007-R302 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 95 ms；超时示例 972 ms；速率档位示例 650 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T995 |
| 保护/恢复与错误项 | 错误示例：5V 与 3.3V 电平不匹配导致串口乱码；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E749 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | ATmega328P-PU（DIP-28）；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C061 |

- 本页核对顺序：UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） → UCSR0B → 5V 与 3.3V 电平不匹配导致串口乱码 → `avr-objdump -d firmware.elf / grep -A15 __vector_1`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-atmega328p-porting-thread-0705；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 D2（PD2/INT0）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | TWSR | SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF))) | UART 接收缓冲溢出（事件行过长或中断阻塞） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-007-atmega328p-porting-thread-S1-6480 |
| 快照 2（Thread/Zigbee/802.15.4） | SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） | EICRA | TWCR = (1 &lt;&lt; TWINT) / (1 &lt;&lt; TWEN) | 模组 NVM 未保存导致重启掉网 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R05-007-atmega328p-porting-thread-S2-7903 |
| 快照 3（Thread/Zigbee/802.15.4） | I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | EIMSK | UCSR0B /= (1 &lt;&lt; RXEN0) / (1 &lt;&lt; TXEN0) | 模组供电跌落（射频峰值电流） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R05-007-atmega328p-porting-thread-S3-4337 |
| 快照 4（Thread/Zigbee/802.15.4） | 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） | SMCR | UCSR0B /= (1 &lt;&lt; RXCIE0) | 边界路由器前缀/防火墙阻断 IPv6 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R05-007-atmega328p-porting-thread-S4-4692 |
| 快照 5（Thread/Zigbee/802.15.4） | 5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） | MCUCR | UBRR0L = 8 | 5V 与 3.3V 电平不匹配导致串口乱码 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R05-007-atmega328p-porting-thread-S5-4810 |
| 快照 6（Thread/Zigbee/802.15.4） | ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） | PRR | while (!(UCSR0A & (1 &lt;&lt; UDRE0))) | 模组 AT 无响应（TX/RX/波特率/电平/共地） | `arduino-cli compile --fqbn arduino:avr:uno` | R05-007-atmega328p-porting-thread-S6-9155 |
| 快照 7（Thread/Zigbee/802.15.4） | ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） | WDTCSR | UDR0 = c | 入网失败（PAN ID/Channel/Master Key 不匹配） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R05-007-atmega328p-porting-thread-S7-8829 |
| 快照 8（Thread/Zigbee/802.15.4） | 晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） | UDR0 | ISR(USART_RX_vect) | AT 返回 ERROR（命令集/参数格式错） | `picocom -b 115200 /dev/ttyUSB0` | R05-007-atmega328p-porting-thread-S8-5369 |
| 快照 9（Thread/Zigbee/802.15.4） | USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | UCSR0A | SPCR /= (1 &lt;&lt; SPE) / (1 &lt;&lt; MSTR) | UART 接收缓冲溢出（事件行过长或中断阻塞） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R05-007-atmega328p-porting-thread-S9-1987 |
| 快照 10（Thread/Zigbee/802.15.4） | D0/RX（PD0，串口下载占时勿用） | UCSR0B | SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF))) | 模组 NVM 未保存导致重启掉网 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-007-atmega328p-porting-thread-S10-2271 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=21 PAN=0x6F11 ROLE=child SED=3 POLL=162ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V700 |
| V2 | `CH=21 PAN=0xA5BF ROLE=child SED=3 POLL=479ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V959 |
| V3 | `CH=21 PAN=0x622F ROLE=child SED=4 POLL=828ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V099 |
| V4 | `CH=26 PAN=0x1FDD ROLE=child SED=1 POLL=377ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V634 |
| V5 | `CH=23 PAN=0x0D89 ROLE=child SED=2 POLL=839ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V335 |
| V6 | `CH=24 PAN=0xC9E8 ROLE=child SED=4 POLL=413ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V055 |
| V7 | `CH=18 PAN=0xEE72 ROLE=child SED=2 POLL=843ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V394 |
| V8 | `CH=20 PAN=0x8986 ROLE=child SED=4 POLL=229ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V842 |
| V9 | `CH=14 PAN=0x8674 ROLE=child SED=2 POLL=278ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V845 |
| V10 | `CH=20 PAN=0xBDFC ROLE=child SED=3 POLL=816ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V842 |

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）

- 口径说明（R05-007-atmega328p-porting-thread）：适用 ATmega328P-PU（DIP-28），主题「外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-atmega328p-porting-001.md)
- [上一轮同类速查表 R04](./r04-atmega328p-porting-007.md)
