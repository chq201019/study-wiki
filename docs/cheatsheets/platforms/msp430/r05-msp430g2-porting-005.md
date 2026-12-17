---
title: "MSP430G2 LaunchPad 移植/验证速查表：从 ATmega328P 迁到 MSP430G2 LaunchPad——外接 AT 网关：Socket 非阻塞与超时（ATmega328P → MSP430G2 LaunchPad · R05-005）"
description: "MSP430G2 LaunchPad 移植/验证速查表：外接 AT 网关：Socket 非阻塞与超时；适用 MSP-EXP430G2ET（MSP430G2553） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430g2"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430g2"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP-EXP430G2ET（MSP430G2553） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
---

# MSP430G2 LaunchPad 移植/验证速查表：从 ATmega328P 迁到 MSP430G2 LaunchPad——外接 AT 网关：Socket 非阻塞与超时（ATmega328P → MSP430G2 LaunchPad · R05-005）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-msp430g2-porting-network

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器） / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：外接 AT 网关：Socket 非阻塞与超时
- 源平台口径：ATmega328P 的 TCP/UDP/IP/网络调试 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 目标平台口径：MSP430G2 LaunchPad 的 TCP/UDP/IP/网络调试 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 表型/平台组：移植/验证（msp430 / msp430g2）
- 核验日期：2026-12-16
- 本页编号：R05-005-msp430g2-porting-network

## 12 个核心要点

1. **迁移范围与版本基线｜从 ATmega328P 平台迁到 MSP430G2 LaunchPad 平台**：本篇比较 ATmega328P 与 MSP430G2 LaunchPad 在「外接 AT 网关：Socket 非阻塞与超时」（TCP/UDP/IP/网络调试）上的实现差异，核验日期 2026-12-16，本篇编号 R05-005-msp430g2-porting-network；源 SDK 基线 avr-gcc 14.2 + avr-libc 2.2.0，目标 SDK 基线 TI MSP430 GCC 14.2，源文档 Microchip ATmega328P Datasheet DS40002061，目标文档 MSP430G2553 Datasheet SLAS735。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ATmega328P：无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。（ATmega328P 的 TCP/UDP/IP/网络调试 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。）；MSP430G2 LaunchPad：） 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。（MSP430G2 LaunchPad 的 TCP/UDP/IP/网络调试 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 EICRA 与 多连接 ID 混用（CIPMUX/连接号不相应） 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：ATmega328P：5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量）；ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源）。MSP430G2 LaunchPad：模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 设定）；3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量）。ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ATmega328P：UCSR0B；UCSR0C。MSP430G2 LaunchPad：BCSCTL1；DCOCTL。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 Microchip ATmega328P Datasheet DS40002061 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ATmega328P：UBRR0L = 8；while (!(UCSR0A & (1 &lt;&lt; UDRE0)))；命令 `echo verify`。MSP430G2 LaunchPad：UCA0TXBUF = c; while (!(IFG2 & UCA0TXIFG))；UCA0RXBUF 读出；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：ATmega328P：5V AVR 与 3.3V 模组务必电平转换并共地，模组 3.3V 独立 LDO 去耦，天线净空按规格书；MSP430G2 LaunchPad：模组 3.3V 独立 LDO 去耦，低功耗时管理主控 LPM 与模组休眠/唤醒，天线净空按规格书。对照表 5 行给出引脚/控制器/API/错误/测试维度，复核卡与示例向量带 R05-005-msp430g2-porting-network 定位码；先按 调试时优先查明 EICRA 与 多连接 ID 混用（CIPMUX/连接号不相应） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 TCP/UDP/IP/网络调试 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：ATmega328P 无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；ATmega328P 有 1 个硬件 USART、SPI 与 TWI，无片内无线/以太网；MSP430G2 LaunchPad ） 无片内 Wi-Fi，本篇经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430G2 LaunchPad（G2553 等）运用 USCI_A0（UART/SPI）与 USCI_B0（SPI/I2C），3.3V 供电、LPM3/LPM4 低功耗；BLE/蓝牙低功耗（BLE）：ATmega328P 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若运用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；MSP430G2 LaunchPad ） 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；以太网/LwIP（以太网）：ATmega328P 无内置以太网 MAC，本篇经 SPI 外接 W5500 以太网控制器，主控运用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；MSP430G2 LaunchPad ） 无内置以太网 MAC，本篇经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；Thread/Zigbee/802.15.4（Thread）：ATmega328P 无内置 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；MSP430G2 LaunchPad ） 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：ATmega328P 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；MSP430G2 LaunchPad ） 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MQTT/HTTP/应用协议（MQTT）：ATmega328P 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；MSP430G2 LaunchPad ） 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：ATmega328P 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；MSP430G2 LaunchPad ） 不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ATmega328P：ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。MSP430G2 LaunchPad：ESP-AT Wi-Fi 模组（USCI_A0 TX/RX，3.3V 电平）；W5500 SPI 以太网模块（USCI_B0 SPI + CS/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ATmega328P：多连接 ID 混用（CIPMUX/连接号不相应）；AT 应答超时（模组忙/串口中断阻塞）；心跳超时未重连（NAT 老化）。MSP430G2 LaunchPad：多连接 ID 混用（CIPMUX/连接号不相应）；AT 应答超时（模组忙/串口中断阻塞）；心跳超时未重连（NAT 老化）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ATmega328P：AVR 的 TCP/UDP 网络通过外接 AT 网关实现：UART 接收中断写入环形缓冲，主循环按 CRLF 解析响应、按十六进制解析 +IPD 长度并绑定连接 ID；MSP430G2 LaunchPad：MSP430 的 TCP/UDP 网络通过外接 AT 网关实现：UART 中断写入环形缓冲，主循环按 CRLF 解析响应、按十六进制解析 +IPD 长度并绑定连接 ID。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 Microchip ATmega328P Datasheet DS40002061 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 MSP430G2 LaunchPad 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 ATmega328P 与 MSP430G2 LaunchPad 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-005-msp430g2-porting-network；源侧 ATmega328P 根据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验），目标侧 MSP430G2 LaunchPad 根据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ATmega328P 做法/寄存器/API | MSP430G2 LaunchPad 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ATmega328P：5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） | MSP430G2 LaunchPad：模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置） | 按「外接 AT 网关：Socket 非阻塞与超时」逐项改写并回归；先查 ATmega328P 与 MSP430G2 LaunchPad 的协议能力口径，再执行验证步骤（R05-005） |
| 控制器实例/寄存器/接口 | ATmega328P：UCSR0B | MSP430G2 LaunchPad：BCSCTL1 | 按「外接 AT 网关：Socket 非阻塞与超时」逐项改写并回归；先查 ATmega328P 与 MSP430G2 LaunchPad 的协议能力口径，再执行验证步骤（R05-005） |
| API/命令/工具链 | ATmega328P：UBRR0L = 8 | MSP430G2 LaunchPad：UCA0TXBUF = c; while (!(IFG2 & UCA0TXIFG)) | 按「外接 AT 网关：Socket 非阻塞与超时」逐项改写并回归；先查 ATmega328P 与 MSP430G2 LaunchPad 的协议能力口径，再执行验证步骤（R05-005） |
| 错误码/重试/日志 | ATmega328P：多连接 ID 混用（CIPMUX/连接号不对应） | MSP430G2 LaunchPad：多连接 ID 混用（CIPMUX/连接号不对应） | 按「外接 AT 网关：Socket 非阻塞与超时」逐项改写并回归；先查 ATmega328P 与 MSP430G2 LaunchPad 的协议能力口径，再执行验证步骤（R05-005） |
| 固件/安全/验证与回归 | ATmega328P：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | MSP430G2 LaunchPad：msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c | 按「外接 AT 网关：Socket 非阻塞与超时」逐项改写并回归；先查 ATmega328P 与 MSP430G2 LaunchPad 的协议能力口径，再执行验证步骤（R05-005） |

## 命令 / 代码片段

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · ATmega328P · R05-005
 * 主题: 外接 AT 网关：Socket 非阻塞与超时 | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO */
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

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · MSP-EXP430G2ET（MSP430G2553） · R05-005
 * 主题: 外接 AT 网关：Socket 非阻塞与超时 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x */
#include <msp430.h>
static void r05_uart_init(void) {
    UCA0CTL1 |= UCSWRST; UCA0CTL1 |= UCSSEL_2; UCA0BR0 = 52; UCA0BR1 = 0; UCA0MCTL = UCBRS_1; UCA0CTL1 &= ~UCSWRST; /* 115200 @SMCLK 按实际时钟重算 */
}
static void r05_uart_send(const char *s) {
    while (*s) {
        while (!(IFG2 & UCA0TXIFG)) {}
        UCA0TXBUF = (unsigned char)*s++;
    }
}
void r05_at_start(void) {
    r05_uart_init();
    r05_uart_send("AT+CIPSTART=0,\"TCP\",\"broker.local\",1883\r\n");
    /* 中断只置标志并清 UCA0IFG，主循环解析 OK/ERROR；LPM3 唤醒按型号配置，寄存器见 UCA0CTL0 */
}
```

## 使用与核验建议

本篇面向 MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））的「外接 AT 网关：Socket 非阻塞与超时」场景，先锁定焦点接口 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 与 多连接 ID 混用（CIPMUX/连接号不相应），再按对照表规划引脚、电平、协议栈设定、命令与测试点。 本篇给出从 ATmega328P 平台迁到 MSP430G2 LaunchPad 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-005-msp430g2-porting-network）。

## 易错点与边界条件

- 多连接 ID 混用（CIPMUX/连接号不相应）（本篇 R05-005-msp430g2-porting-network 观察项）。
- AT 应答超时（模组忙/串口中断阻塞）（本表 R05-005-msp430g2-porting-network 观察项）。
- 心跳超时未重连（NAT 老化）（本篇 R05-005-msp430g2-porting-network 观察项）。
- 复现边界：R05-005 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-005-msp430g2-porting-network）
- 版本边界：R05-005-msp430g2-porting-network 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATmega328P 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ATmega328P 与 MSP430G2 LaunchPad 的 TCP/UDP/IP/网络调试 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 的目标接口与 atmega328p→msp430g2 差异（R05-005-msp430g2-porting-network）。
- 步骤 2（控制器/寄存器/接口）：把源侧 UCSR0B 改写为目标侧 BCSCTL1，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-005-msp430g2-porting-network）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 UBRR0L = 8 改写为目标侧 UCA0TXBUF = c; while (!(IFG2 & UCA0TXIFG))，重写连接/收发/重试/TLS 证书与 多连接 ID 混用（CIPMUX/连接号不对应） 的错误恢复（R05-005-msp430g2-porting-network）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-005-msp430g2-porting-network）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R05-005-msp430g2-porting-network）。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「外接 AT 网关：Socket 非阻塞与超时」在 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 上搭建最小复验，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并复核 `UCA0CTL1` 的读回值。
- 任务 B：以 多连接 ID 混用（CIPMUX/连接号不相应） 作交叉查验，对照 `UCA0BR0` 与 `P1.0（LED1/TA0.0/A0/普通 IO）` 查验电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「AT+CIPSEND ERROR（长度超限/未连接）」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'erase'` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-005｜本表 R05-005-msp430g2-porting-network｜核验人/日期：______。

```bash
# R05-005 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: 外接 AT 网关：Socket 非阻塞与超时 | 域: TCP/UDP/IP/网络调试 | 焦点: P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）
minicom -D /dev/ttyACM0 -b 115200
mspdebug tilib 'prog firmware.elf'
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留）；P1.0（LED1/TA0.0/A0/普通 IO） | BCSCTL1 / 模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置） 的复用、电平与天线净空核对 | R05-005-P026 |
| 寄存器/接口与配置值（示例） | WDTCTL / P1IE | 示例位域/配置值 0x50；按 Microchip ATmega328P Datasheet DS40002061 读回 | R05-005-R167 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 97 ms；超时示例 1309 ms；速率档位示例 950 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T160 |
| 保护/恢复与错误项 | 错误示例：AT 应答超时（模组忙/串口中断阻塞）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E310 |
| 复核命令与证据 | `mspdebug rf2500 'erase'` | MSP-EXP430G2ET（MSP430G2553）；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C089 |

- 本页核对顺序：SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留） → WDTCTL → AT 应答超时（模组忙/串口中断阻塞） → `mspdebug rf2500 'erase'`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-msp430g2-porting-network-8243；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留） | IFG2 | __bis_SR_register(LPM3_bits + GIE) | AT+CIPSTART ERROR（连接数满/端口错/网络未就绪） | `mspdebug rf2500 'prog firmware.elf'` | R05-005-msp430g2-porting-network-S1-2770 |
| 快照 2（TCP/UDP/IP/网络调试） | RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器） | P1SEL | __bic_SR_register_on_exit(LPM3_bits) | AT+CIPSEND ERROR（长度超限/未连接） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R05-005-msp430g2-porting-network-S2-0153 |
| 快照 3（TCP/UDP/IP/网络调试） | P1.0（LED1/TA0.0/A0/普通 IO） | P1SEL2 | P1IES /= BIT3; P1IE /= BIT3 | +IPD 长度解析错导致数据错位 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-005-msp430g2-porting-network-S3-8274 |
| 快照 4（TCP/UDP/IP/网络调试） | P1.1（TA0.1/UCA0RXD/A1） | TA0CTL | TA0CCR0/TA0CTL 定时唤醒 | 多连接 ID 混用（CIPMUX/连接号不对应） | `msp430-size firmware.elf` | R05-005-msp430g2-porting-network-S4-4787 |
| 快照 5（TCP/UDP/IP/网络调试） | P1.2（TA0.1/UCA0TXD/A2） | TA0CCR0 | UCA0CTL1 /= UCSWRST | AT 应答超时（模组忙/串口中断阻塞） | `mspdebug rf2500 'erase'` | R05-005-msp430g2-porting-network-S5-8148 |
| 快照 6（TCP/UDP/IP/网络调试） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | BCSCTL1 | UCA0CTL1 /= UCSSEL_2 | 心跳超时未重连（NAT 老化） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | R05-005-msp430g2-porting-network-S6-5513 |
| 快照 7（TCP/UDP/IP/网络调试） | P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | DCOCTL | UCA0BR0 = 52; UCA0BR1 = 0 | UART 环形缓冲溢出（RAM 小/处理过慢） | `minicom -D /dev/ttyACM0 -b 115200` | R05-005-msp430g2-porting-network-S7-2404 |
| 快照 8（TCP/UDP/IP/网络调试） | UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | WDTCTL | UCA0MCTL = UCBRS_1 | LPM 下时钟关闭导致串口数据丢失 | `mspdebug tilib 'prog firmware.elf'` | R05-005-msp430g2-porting-network-S8-5388 |
| 快照 9（TCP/UDP/IP/网络调试） | SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V） | P1IES | UCA0CTL1 &= ~UCSWRST | AT+CIPSTART ERROR（连接数满/端口错/网络未就绪） | `mspdebug rf2500 'prog firmware.elf'` | R05-005-msp430g2-porting-network-S9-7388 |
| 快照 10（TCP/UDP/IP/网络调试） | I2C SDA/SCL（USCI_B0，4.7k 上拉，外接状态屏/传感器） | P1IE | UCA0TXBUF = c; while (!(IFG2 & UCA0TXIFG)) | AT+CIPSEND ERROR（长度超限/未连接） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R05-005-msp430g2-porting-network-S10-9719 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=39ms MSS=558 RTO=1799ms LOSS=1% 0x53` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V493 |
| V2 | `RTT=23ms MSS=1235 RTO=1361ms LOSS=2% 0xA7` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V375 |
| V3 | `RTT=160ms MSS=797 RTO=1747ms LOSS=1% 0x67` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V920 |
| V4 | `RTT=82ms MSS=1183 RTO=1401ms LOSS=3% 0xFA` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V313 |
| V5 | `RTT=108ms MSS=837 RTO=658ms LOSS=3% 0x88` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V152 |
| V6 | `RTT=122ms MSS=994 RTO=1003ms LOSS=4% 0x54` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V802 |
| V7 | `RTT=99ms MSS=1339 RTO=519ms LOSS=2% 0x59` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V503 |
| V8 | `RTT=84ms MSS=855 RTO=1592ms LOSS=1% 0x28` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V370 |
| V9 | `RTT=140ms MSS=1028 RTO=891ms LOSS=3% 0x01` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V808 |
| V10 | `RTT=133ms MSS=1227 RTO=1493ms LOSS=2% 0x91` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V680 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772

- 口径说明（R05-005-msp430g2-porting-network）：适用 MSP-EXP430G2ET（MSP430G2553），主题「外接 AT 网关：Socket 非阻塞与超时」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-msp430g2-porting-001.md)
- [上一轮同类速查表 R04](./r04-msp430g2-porting-005.md)
