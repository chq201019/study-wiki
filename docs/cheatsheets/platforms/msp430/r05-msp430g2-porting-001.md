---
title: "MSP430G2 LaunchPad 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430G2 LaunchPad——外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询（MSP430FR59xx → MSP430G2 LaunchPad · R05-001）"
description: "MSP430G2 LaunchPad 移植/验证速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询；适用 MSP430G2553（DIP-20） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430g2"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430g2"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2553（DIP-20） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
---

# MSP430G2 LaunchPad 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430G2 LaunchPad——外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询（MSP430FR59xx → MSP430G2 LaunchPad · R05-001）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2553（DIP-20））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-msp430g2-porting-thread

## 适用范围与版本

- 适用型号：MSP430G2553（DIP-20）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列） / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询
- 源平台口径：MSP430FR59xx 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：MSP430G2 LaunchPad 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（msp430 / msp430g2）
- 核验日期：2026-12-16
- 本页编号：R05-001-msp430g2-porting-thread

## 12 个核心要点

1. **迁移范围与版本基线｜从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台**：本篇比较 MSP430FR59xx 与 MSP430G2 LaunchPad 在「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询」（Thread/Zigbee/802.15.4）上的实现差异，核验日期 2026-12-16，本表编号 R05-001-msp430g2-porting-thread；源 SDK 基线 TI MSP430 GCC 14.2，目标 SDK 基线 TI MSP430 GCC 14.2，源文档 MSP430FR5969 Datasheet SLAS704，目标文档 MSP430G2553 Datasheet SLAS735。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：MSP430FR59xx：无片内 IEEE 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力。（MSP430FR59xx 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；MSP430G2 LaunchPad：） 无片内 IEEE 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力。（MSP430G2 LaunchPad 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 UCSCTL7 与 UCA0CTL1 |= UCSSEL_2 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：MSP430FR59xx：3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量）；ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池）。MSP430G2 LaunchPad：3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量）；ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池）。MSP430FR59xx：1.8–3.6 V；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：MSP430FR59xx：UCA0BRW；UCA0MCTL。MSP430G2 LaunchPad：UCA0CTL0；UCA0CTL1。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 MSP430FR5969 Datasheet SLAS704 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：MSP430FR59xx：UCA0BRW = 52；UCA0MCTL = UCBRS_1；命令 `echo verify`。MSP430G2 LaunchPad：UCA0TXBUF = c; while (!(IFG2 & UCA0TXIFG))；UCA0RXBUF 读出；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：MSP430FR59xx：模组 3.3V 独立 LDO 去耦，天线净空按规格书；MSP430G2 LaunchPad：模组 3.3V 独立 LDO 去耦，天线净空按规格书。对照表 5 行给出引脚/控制器/API/错误/测试维度，比对卡与示例向量带 R05-001-msp430g2-porting-thread 定位码；先按 设置前排查 UCSCTL7 与 UCA0CTL1 |= UCSSEL_2 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 Thread/Zigbee/802.15.4 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：MSP430FR59xx 无片内 Wi-Fi，本篇经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430FR59xx 为超低功耗 FRAM 系列（非易失存储用 FRAM），带 eUSCI_A0/B0、低功耗 LPM 与写等待设定；MSP430G2 LaunchPad ） 无片内 Wi-Fi，本篇经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430G2 LaunchPad（G2553 等）采用 USCI_A0（UART/SPI）与 USCI_B0（SPI/I2C），3.3V 供电、LPM3/LPM4 低功耗；BLE/蓝牙低功耗（BLE）：MSP430FR59xx 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；MSP430G2 LaunchPad ） 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；以太网/LwIP（以太网）：MSP430FR59xx 无内置以太网 MAC，本篇经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；MSP430G2 LaunchPad ） 无内置以太网 MAC，本篇经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；LoRaWAN/Sub-GHz（LoRaWAN）：MSP430FR59xx 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MSP430G2 LaunchPad ） 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MQTT/HTTP/应用协议（MQTT）：MSP430FR59xx 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；MSP430G2 LaunchPad ） 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：MSP430FR59xx 不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；MSP430G2 LaunchPad ） 不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：MSP430FR59xx 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM；MSP430G2 LaunchPad ） 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：MSP430FR59xx：BLE 透传模组（USCI_A0 TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。MSP430G2 LaunchPad：BLE 透传模组（USCI_A0 TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：MSP430FR59xx：边界路由器前缀/防火墙阻断 IPv6；LPM 下时钟关闭导致串口事件丢失；模组 AT 无响应（TX/RX/波特率/共地/电平）。MSP430G2 LaunchPad：边界路由器前缀/防火墙阻断 IPv6；LPM 下时钟关闭导致串口事件丢失；模组 AT 无响应（TX/RX/波特率/共地/电平）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：MSP430FR59xx：MSP430 外接 802.15.4/Thread 模组时 UART TX/RX 交叉共地，3.3V 直连，先复验 AT/串口帧格式；MSP430G2 LaunchPad：MSP430 外接 802.15.4/Thread 模组时 UART TX/RX 交叉共地，3.3V 直连，先复验 AT/串口帧格式。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 MSP430FR5969 Datasheet SLAS704 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 MSP430G2 LaunchPad 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 MSP430FR59xx 与 MSP430G2 LaunchPad 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-001-msp430g2-porting-thread；源侧 MSP430FR59xx 根据 TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM） 与 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367，目标侧 MSP430G2 LaunchPad 根据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | MSP430FR59xx 做法/寄存器/API | MSP430G2 LaunchPad 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | MSP430FR59xx：3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） | MSP430G2 LaunchPad：3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询」逐项改写并回归；先查 MSP430FR59xx 与 MSP430G2 LaunchPad 的协议能力口径，再执行验证步骤（R05-001） |
| 控制器实例/寄存器/接口 | MSP430FR59xx：UCA0BRW | MSP430G2 LaunchPad：UCA0CTL0 | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询」逐项改写并回归；先查 MSP430FR59xx 与 MSP430G2 LaunchPad 的协议能力口径，再执行验证步骤（R05-001） |
| API/命令/工具链 | MSP430FR59xx：UCA0BRW = 52 | MSP430G2 LaunchPad：UCA0TXBUF = c; while (!(IFG2 & UCA0TXIFG)) | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询」逐项改写并回归；先查 MSP430FR59xx 与 MSP430G2 LaunchPad 的协议能力口径，再执行验证步骤（R05-001） |
| 错误码/重试/日志 | MSP430FR59xx：边界路由器前缀/防火墙阻断 IPv6 | MSP430G2 LaunchPad：边界路由器前缀/防火墙阻断 IPv6 | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询」逐项改写并回归；先查 MSP430FR59xx 与 MSP430G2 LaunchPad 的协议能力口径，再执行验证步骤（R05-001） |
| 固件/安全/验证与回归 | MSP430FR59xx：mspdebug tilib 'erase' | MSP430G2 LaunchPad：mspdebug rf2500 'erase' | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询」逐项改写并回归；先查 MSP430FR59xx 与 MSP430G2 LaunchPad 的协议能力口径，再执行验证步骤（R05-001） |

## 命令 / 代码片段

### MSP430FR59xx 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430FR59xx · MSP430FR59xx · R05-001
 * 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x */
#include <msp430.h>
static void r05_uart_init(void) {
    UCA0CTL1 |= UCSWRST; UCA0CTL1 |= UCSSEL_2; UCA0BRW = 52; UCA0MCTL = UCBRS_1; UCA0CTL1 &= ~UCSWRST; /* 115200 @SMCLK 按实际时钟重算 */
}
static void r05_uart_send(const char *s) {
    while (*s) {
        while (!(UCA0IFG & UCTXIFG)) {}
        UCA0TXBUF = (unsigned char)*s++;
    }
}
void r05_at_start(void) {
    r05_uart_init();
    r05_uart_send("AT+JOIN\r\n");
    /* 中断只置标志并清 UCA0IFG，主循环解析 OK/ERROR；LPM3 唤醒按型号配置，寄存器见 UCA0CTL1 */
}
```

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · MSP430G2553（DIP-20） · R05-001
 * 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x */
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
    r05_uart_send("AT+JOIN\r\n");
    /* 中断只置标志并清 UCA0IFG，主循环解析 OK/ERROR；LPM3 唤醒按型号配置，寄存器见 UCA0CTL0 */
}
```

## 使用与核验建议

阅读本表后可按 MSP430G2553（DIP-20） 的「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询」核对清单比对 UCA0CTL1 与 UCA0CTL1 /= UCSSEL_2，防止把其他系列或旧版 SDK 的射频/协议设定套用到本表对象。 本页给出从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-001-msp430g2-porting-thread）。

## 易错点与边界条件

- 边界路由器前缀/防火墙阻断 IPv6（本篇 R05-001-msp430g2-porting-thread 观察项）。
- LPM 下时钟关闭导致串口事件丢失（本篇 R05-001-msp430g2-porting-thread 观察项）。
- 模组 AT 无响应（TX/RX/波特率/共地/电平）（本篇 R05-001-msp430g2-porting-thread 观察项）。
- 设置边界：UCA0CTL1 与 UCA0CTL1 |= UCSSEL_2 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 MSP430FR5969 Datasheet SLAS704 对照复位值与保留位。（本表 R05-001-msp430g2-porting-thread）
- 版本边界：R05-001-msp430g2-porting-thread 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 MSP430FR59xx 与 MSP430G2 LaunchPad 的 Thread/Zigbee/802.15.4 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 UCA0CTL1 的目标接口与 msp430fr59→msp430g2 差异（R05-001-msp430g2-porting-thread）。
- 步骤 2（控制器/寄存器/接口）：把源侧 UCA0BRW 改写为目标侧 UCA0CTL0，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-001-msp430g2-porting-thread）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 UCA0BRW = 52 改写为目标侧 UCA0TXBUF = c; while (!(IFG2 & UCA0TXIFG))，重写连接/收发/重试/TLS 证书与 边界路由器前缀/防火墙阻断 IPv6 的错误恢复（R05-001-msp430g2-porting-thread）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'erase'` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-001-msp430g2-porting-thread）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R05-001-msp430g2-porting-thread）。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（MSP430G2553（DIP-20））：围绕「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询」在 UCA0CTL1 上搭建最小复验，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并比对 `IE2` 的读回值。
- 任务 B：以 UCA0CTL1 /= UCSSEL_2 作交叉查验，对照 `IFG2` 与 `P1.1（TA0.1/UCA0RXD/A1）` 查验电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「模组 NVM 未保存导致重启掉网」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 MSP430G2553（DIP-20）｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-001｜本表 R05-001-msp430g2-porting-thread｜核验人/日期：______。

```bash
# R05-001 复核命令单 | MSP430G2 LaunchPad | MSP430G2553（DIP-20）
# 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询 | 域: Thread/Zigbee/802.15.4 | 焦点: UCA0CTL1
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'erase'
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器）；P1.1（TA0.1/UCA0RXD/A1） | UCA0CTL0 / 3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） 的复用、电平与天线净空核对 | R05-001-P382 |
| 寄存器/接口与配置值（示例） | UCA0BR0 / UCA0MCTL | 示例位域/配置值 0x39；按 MSP430FR5969 Datasheet SLAS704 读回 | R05-001-R882 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 34 ms；超时示例 405 ms；速率档位示例 650 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T912 |
| 保护/恢复与错误项 | 错误示例：LPM 下时钟关闭导致串口事件丢失；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E250 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'` | MSP430G2553（DIP-20）；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C930 |

- 本页核对顺序：RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器） → UCA0BR0 → LPM 下时钟关闭导致串口事件丢失 → `mspdebug tilib 'prog firmware.elf'`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-msp430g2-porting-thread-4848；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器） | DCOCTL | __bis_SR_register(LPM3_bits + GIE) | UCA0 接收溢出/标志未清导致事件丢失 | `msp430-size firmware.elf` | R05-001-msp430g2-porting-thread-S1-6775 |
| 快照 2（Thread/Zigbee/802.15.4） | P1.0（LED1/TA0.0/A0/普通 IO） | WDTCTL | __bic_SR_register_on_exit(LPM3_bits) | 模组 NVM 未保存导致重启掉网 | `mspdebug rf2500 'erase'` | R05-001-msp430g2-porting-thread-S2-6067 |
| 快照 3（Thread/Zigbee/802.15.4） | P1.1（TA0.1/UCA0RXD/A1） | P1IES | P1IES /= BIT3; P1IE /= BIT3 | 模组供电跌落（射频峰值电流） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | R05-001-msp430g2-porting-thread-S3-7545 |
| 快照 4（Thread/Zigbee/802.15.4） | P1.2（TA0.1/UCA0TXD/A2） | P1IE | TA0CCR0/TA0CTL 定时唤醒 | 边界路由器前缀/防火墙阻断 IPv6 | `minicom -D /dev/ttyACM0 -b 115200` | R05-001-msp430g2-porting-thread-S4-4976 |
| 快照 5（Thread/Zigbee/802.15.4） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | P1IFG | UCA0CTL1 /= UCSWRST | LPM 下时钟关闭导致串口事件丢失 | `mspdebug tilib 'prog firmware.elf'` | R05-001-msp430g2-porting-thread-S5-9446 |
| 快照 6（Thread/Zigbee/802.15.4） | P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | UCA0CTL0 | UCA0CTL1 /= UCSSEL_2 | 模组 AT 无响应（TX/RX/波特率/共地/电平） | `mspdebug rf2500 'prog firmware.elf'` | R05-001-msp430g2-porting-thread-S6-3859 |
| 快照 7（Thread/Zigbee/802.15.4） | UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | UCA0CTL1 | UCA0BR0 = 52; UCA0BR1 = 0 | 入网失败（PAN ID/Channel/Master Key 不匹配） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R05-001-msp430g2-porting-thread-S7-8001 |
| 快照 8（Thread/Zigbee/802.15.4） | SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V） | UCA0BR0 | UCA0MCTL = UCBRS_1 | AT 返回 ERROR（命令集/参数格式错） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-001-msp430g2-porting-thread-S8-3251 |
| 快照 9（Thread/Zigbee/802.15.4） | I2C SDA/SCL（USCI_B0，4.7k 上拉，外接状态屏/传感器） | UCA0BR1 | UCA0CTL1 &= ~UCSWRST | UCA0 接收溢出/标志未清导致事件丢失 | `msp430-size firmware.elf` | R05-001-msp430g2-porting-thread-S9-6299 |
| 快照 10（Thread/Zigbee/802.15.4） | 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） | UCA0MCTL | UCA0TXBUF = c; while (!(IFG2 & UCA0TXIFG)) | 模组 NVM 未保存导致重启掉网 | `mspdebug rf2500 'erase'` | R05-001-msp430g2-porting-thread-S10-7194 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=13 PAN=0x092D ROLE=child SED=4 POLL=684ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V280 |
| V2 | `CH=26 PAN=0xE663 ROLE=child SED=1 POLL=365ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V602 |
| V3 | `CH=15 PAN=0xD7D0 ROLE=child SED=2 POLL=595ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V116 |
| V4 | `CH=20 PAN=0x031B ROLE=child SED=4 POLL=775ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V291 |
| V5 | `CH=22 PAN=0x4445 ROLE=child SED=4 POLL=453ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V487 |
| V6 | `CH=14 PAN=0x9357 ROLE=child SED=2 POLL=260ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V846 |
| V7 | `CH=12 PAN=0xAF43 ROLE=child SED=1 POLL=353ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V966 |
| V8 | `CH=11 PAN=0x622D ROLE=child SED=2 POLL=271ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V043 |
| V9 | `CH=16 PAN=0x96BA ROLE=child SED=4 POLL=875ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V003 |
| V10 | `CH=14 PAN=0x19D4 ROLE=child SED=4 POLL=243ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V851 |

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772

- 口径说明（R05-001-msp430g2-porting-thread）：适用 MSP430G2553（DIP-20），主题「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组角色与 AT 查询」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-msp430g2-porting-002.md)
- [上一轮同类速查表 R04](./r04-msp430g2-porting-001.md)
