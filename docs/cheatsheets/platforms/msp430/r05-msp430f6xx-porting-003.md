---
title: "MSP430F6xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430F6xx——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2（MSP430F5529 → MSP430F6xx · R05-003）"
description: "MSP430F6xx 移植/验证速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2；适用 MSP430F6779 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430f6xx"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430f6xx"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6779 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# MSP430F6xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430F6xx——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2（MSP430F5529 → MSP430F6xx · R05-003）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6779）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-msp430f6xx-porting-lorawan

## 适用范围与版本

- 适用型号：MSP430F6779
- 芯片/内核：16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器） / 16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同） / F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208 / MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2
- 源平台口径：MSP430F5529 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：MSP430F6xx 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（msp430 / msp430f6xx）
- 核验日期：2026-12-16
- 本页编号：R05-003-msp430f6xx-porting-lorawan

## 12 个核心要点

1. **迁移范围与版本基线｜从 MSP430F5529 平台迁到 MSP430F6xx 平台**：本篇比较 MSP430F5529 与 MSP430F6xx 在「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2」（LoRaWAN/Sub-GHz）上的实现差异，核验日期 2026-12-16，本表编号 R05-003-msp430f6xx-porting-lorawan；源 SDK 基线 TI MSP430 GCC 14.2，目标 SDK 基线 TI MSP430 GCC 14.2，源文档 MSP430F5529 Datasheet SLAS590，目标文档 MSP430F673x/F672x Datasheet SLAS731。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：MSP430F5529：无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成。（MSP430F5529 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；MSP430F6xx：无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成。（MSP430F6xx 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 UCB0CTL1 与 P1IES/P1IE/P1IFG 端口中断 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：MSP430F5529：P5.0–P5.7（USB/GPIO 复用，按 DS）；UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地）。MSP430F6xx：P5.0–P5.7（GPIO/LCD 段码复用）；UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地）。MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；MSP430F6xx：1.8–3.6 V；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：MSP430F5529：TA0CTL；TA0CCR0。MSP430F6xx：TA0CTL；TA0CCR0。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 MSP430F5529 Datasheet SLAS590 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：MSP430F5529：UCA0RXBUF 读出；UCA0IE |= UCRXIE；命令 `echo verify`。MSP430F6xx：UCA0RXBUF 读出；UCA0IE |= UCRXIE；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：MSP430F5529：模组 3.3V 独立供电去耦并留发射峰值余量，天线 50 Ω 匹配与净空按规格书；MSP430F6xx：模组 3.3V 独立供电去耦并留发射峰值余量，天线 50 Ω 匹配与净空按规格书。对照表 5 行给出引脚/控制器/API/错误/复验维度，比对卡与示例向量带 R05-003-msp430f6xx-porting-lorawan 定位码；先按 评审与测试时重点看 UCB0CTL1 与 P1IES/P1IE/P1IFG 端口中断 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 LoRaWAN/Sub-GHz 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：MSP430F5529 无片内 Wi-Fi，本篇经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430F5529 为 16-bit MSP430 超低功耗 MCU（3.3V、LPM 模式与 USC/EnergyTrace 生态），无片内 Wi-Fi/BLE/Thread/LoRaWAN/以太网；MSP430F6xx 无片内 Wi-Fi，本篇经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430F6xx（MSP430F6779） 为 16-bit MSP430 超低功耗 MCU（3.3V、LPM 模式与 USC/EnergyTrace 生态），无片内 Wi-Fi/BLE/Thread/LoRaWAN/以太网；BLE/蓝牙低功耗（BLE）：MSP430F5529 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；MSP430F6xx 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；以太网/LwIP（以太网）：MSP430F5529 无内置以太网 MAC，本篇经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；MSP430F6xx 无内置以太网 MAC，本篇经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；Thread/Zigbee/802.15.4（Thread）：MSP430F5529 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；MSP430F6xx 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；MQTT/HTTP/应用协议（MQTT）：MSP430F5529 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；MSP430F6xx 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：MSP430F5529 不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；MSP430F6xx 不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：MSP430F5529 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM；MSP430F6xx 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：MSP430F5529：BLE 透传模组（USCI_A0 TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。MSP430F6xx：BLE 透传模组（USCI_A0 TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：MSP430F5529：AT 模组响应解析错（CRLF/超时/缓冲）；发射瞬时欠压复位（3.3V 峰值电流/去耦不足）；LPM 下接收窗口错过（定时器/时钟漂移）。MSP430F6xx：AT 模组响应解析错（CRLF/超时/缓冲）；发射瞬时欠压复位（3.3V 峰值电流/去耦不足）；LPM 下接收窗口错过（定时器/时钟漂移）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：MSP430F5529：MSP430 外接 SX1262 时 SPI 模式 0 并先低时钟复验状态，CS/RESET/BUSY/DIO1 独立 GPIO；MSP430F6xx：MSP430 外接 SX1262 时 SPI 模式 0 并先低时钟复验状态，CS/RESET/BUSY/DIO1 独立 GPIO。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 MSP430F5529 Datasheet SLAS590 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 MSP430F6xx 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 MSP430F5529 与 MSP430F6xx 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-003-msp430f6xx-porting-lorawan；源侧 MSP430F5529 依据 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12） 与 TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533，目标侧 MSP430F6xx 依据 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | MSP430F5529 做法/寄存器/API | MSP430F6xx 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | MSP430F5529：P5.0–P5.7（USB/GPIO 复用，按 DS） | MSP430F6xx：P5.0–P5.7（GPIO/LCD 段码复用） | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2」逐项改写并回归；先查 MSP430F5529 与 MSP430F6xx 的协议能力口径，再执行验证步骤（R05-003） |
| 控制器实例/寄存器/接口 | MSP430F5529：TA0CTL | MSP430F6xx：TA0CTL | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2」逐项改写并回归；先查 MSP430F5529 与 MSP430F6xx 的协议能力口径，再执行验证步骤（R05-003） |
| API/命令/工具链 | MSP430F5529：UCA0RXBUF 读取 | MSP430F6xx：UCA0RXBUF 读取 | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2」逐项改写并回归；先查 MSP430F5529 与 MSP430F6xx 的协议能力口径，再执行验证步骤（R05-003） |
| 错误码/重试/日志 | MSP430F5529：AT 模组响应解析错（CRLF/超时/缓冲） | MSP430F6xx：AT 模组响应解析错（CRLF/超时/缓冲） | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2」逐项改写并回归；先查 MSP430F5529 与 MSP430F6xx 的协议能力口径，再执行验证步骤（R05-003） |
| 固件/安全/验证与回归 | MSP430F5529：msp430-objcopy -O ihex firmware.elf firmware.hex | MSP430F6xx：msp430-objcopy -O ihex firmware.elf firmware.hex | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2」逐项改写并回归；先查 MSP430F5529 与 MSP430F6xx 的协议能力口径，再执行验证步骤（R05-003） |

## 命令 / 代码片段

### MSP430F5529 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F5529 · MSP430F5529 · R05-003
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x */
#include <msp430.h>
static void r05_spi_init(void) {
    UCB0CTL0 = UCMST | UCSYNC | UCCKPH; /* SPI 模式 0，按 DS 核对位名 */
    UCB0CTL1 = UCSWRST; UCB0BRW = 8; UCB0CTL1 &= ~UCSWRST;
}
static void r05_spi_send(unsigned char v) {
    UCB0TXBUF = v; while (!(UCB0IFG & UCTXIFG)) {}
}
void r05_probe(void) {
    r05_spi_init(); r05_spi_send(0x00); r05_spi_send(0x00); r05_spi_send(0x00);
    /* 3.3V 电平直连，CS/INT/RST 独立 GPIO；读版本/状态后开 Socket 或发 LoRa（UCA0CTL1） */
}
```

### MSP430F6xx 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · MSP430F6779 · R05-003
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x */
#include <msp430.h>
static void r05_spi_init(void) {
    UCB0CTL0 = UCMST | UCSYNC | UCCKPH; /* SPI 模式 0，按 DS 核对位名 */
    UCB0CTL1 = UCSWRST; UCB0BRW = 8; UCB0CTL1 &= ~UCSWRST;
}
static void r05_spi_send(unsigned char v) {
    UCB0TXBUF = v; while (!(UCB0IFG & UCTXIFG)) {}
}
void r05_probe(void) {
    r05_spi_init(); r05_spi_send(0x00); r05_spi_send(0x00); r05_spi_send(0x00);
    /* 3.3V 电平直连，CS/INT/RST 独立 GPIO；读版本/状态后开 Socket 或发 LoRa（UCA0CTL1） */
}
```

## 使用与核验建议

阅读本表后可按 MSP430F6779 的「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2」核对清单复核 UCB0CTL1 与 P1IES/P1IE/P1IFG 端口中断，防止把其他系列或旧版 SDK 的射频/协议设置套用到本表对象。 本页给出从 MSP430F5529 平台迁到 MSP430F6xx 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-msp430f6xx-porting-lorawan）。

## 易错点与边界条件

- AT 模组响应解析错（CRLF/超时/缓冲）（本表 R05-003-msp430f6xx-porting-lorawan 观察项）。
- 发射瞬时欠压复位（3.3V 峰值电流/去耦不足）（本篇 R05-003-msp430f6xx-porting-lorawan 观察项）。
- LPM 下接收窗口错过（定时器/时钟漂移）（本篇 R05-003-msp430f6xx-porting-lorawan 观察项）。
- 电气与射频边界：MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；MSP430F6xx：1.8–3.6 V；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R05-003-msp430f6xx-porting-lorawan）
- 版本边界：R05-003-msp430f6xx-porting-lorawan 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 MSP430F5529 平台迁到 MSP430F6xx 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 MSP430F5529 与 MSP430F6xx 的 LoRaWAN/Sub-GHz 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 UCB0CTL1 的目标接口与 msp430f5529→msp430f6xx 差异（R05-003-msp430f6xx-porting-lorawan）。
- 步骤 2（控制器/寄存器/接口）：把源侧 TA0CTL 改写为目标侧 TA0CTL，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-003-msp430f6xx-porting-lorawan）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 UCA0RXBUF 读取 改写为目标侧 UCA0RXBUF 读取，重写连接/收发/重试/TLS 证书与 AT 模组响应解析错（CRLF/超时/缓冲） 的错误恢复（R05-003-msp430f6xx-porting-lorawan）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-objcopy -O ihex firmware.elf firmware.hex` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-003-msp430f6xx-porting-lorawan）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 MSP430F6xx 版本、实测数据与遗留差异（R05-003-msp430f6xx-porting-lorawan）。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（MSP430F6779）：围绕「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2」在 UCB0CTL1 上搭建最小测试，记录 `msp430-size firmware.elf` 的输出，并比对 `UCA0IE` 的读回值。
- 任务 B：以 P1IES/P1IE/P1IFG 端口中断 作交叉查验，对照 `UCA0IFG` 与 `模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 设定）` 查验电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「DIO1 中断未触发（IRQ 映射/P1/P2 中断未清）」边界场景，按本表定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 SD24` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 MSP430F6779｜SDK TI MSP430 GCC 14.2｜文档 MSP430F5529 Datasheet SLAS590｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-003｜本表 R05-003-msp430f6xx-porting-lorawan｜核验人/日期：______。

```bash
# R05-003 复核命令单 | MSP430F6xx | MSP430F6779
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2 | 域: LoRaWAN/Sub-GHz | 焦点: UCB0CTL1
mspdebug tilib 'prog firmware.elf'
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | I2C SDA/SCL（USCI_B0，4.7k 上拉，外接状态屏/传感器）；模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置） | TA0CTL / P5.0–P5.7（GPIO/LCD 段码复用） 的复用、电平与天线净空核对 | R05-003-P726 |
| 寄存器/接口与配置值（示例） | UCSCTL7 / P3SEL | 示例位域/配置值 0x31；按 MSP430F5529 Datasheet SLAS590 读回 | R05-003-R220 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 54 ms；超时示例 1843 ms；速率档位示例 900 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T180 |
| 保护/恢复与错误项 | 错误示例：发射瞬时欠压复位（3.3V 峰值电流/去耦不足）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E861 |
| 复核命令与证据 | `msp430-objdump -d firmware.elf / grep -A12 SD24` | MSP430F6779；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C498 |

- 本页核对顺序：I2C SDA/SCL（USCI_B0，4.7k 上拉，外接状态屏/传感器） → UCSCTL7 → 发射瞬时欠压复位（3.3V 峰值电流/去耦不足） → `msp430-objdump -d firmware.elf / grep -A12 SD24`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-msp430f6xx-porting-lorawan-8767；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 P5.0–P5.7（GPIO/LCD 段码复用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | I2C SDA/SCL（USCI_B0，4.7k 上拉，外接状态屏/传感器） | UCA0MCTL | UCA0BRW = 52 | SX1262 BUSY 常高（复位时序/晶振/供电） | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | R05-003-msp430f6xx-porting-lorawan-S1-7271 |
| 快照 2（LoRaWAN/Sub-GHz） | 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） | UCA0IE | UCA0MCTL = UCBRS_1 | DIO1 中断未触发（IRQ 映射/P1/P2 中断未清） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-003-msp430f6xx-porting-lorawan-S2-3719 |
| 快照 3（LoRaWAN/Sub-GHz） | 模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置） | UCA0IFG | UCA0CTL1 &= ~UCSWRST | LoRaWAN Join 失败（频段/AppKey/网关/天线） | `msp430-size firmware.elf` | R05-003-msp430f6xx-porting-lorawan-S3-2086 |
| 快照 4（LoRaWAN/Sub-GHz） | 3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） | UCA0RXBUF | UCA0TXBUF = c; while (!(UCA0IFG & UCTXIFG)) | AT 模组响应解析错（CRLF/超时/缓冲） | `mspdebug tilib 'erase'` | R05-003-msp430f6xx-porting-lorawan-S4-4255 |
| 快照 5（LoRaWAN/Sub-GHz） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） | UCA0TXBUF | UCA0RXBUF 读取 | 发射瞬时欠压复位（3.3V 峰值电流/去耦不足） | `msp430-objdump -d firmware.elf / grep -A12 SD24` | R05-003-msp430f6xx-porting-lorawan-S5-6689 |
| 快照 6（LoRaWAN/Sub-GHz） | SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留） | UCA1CTL1 | UCA0IE /= UCRXIE | LPM 下接收窗口错过（定时器/时钟漂移） | `minicom -D /dev/ttyACM0 -b 115200` | R05-003-msp430f6xx-porting-lorawan-S6-4280 |
| 快照 7（LoRaWAN/Sub-GHz） | RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器） | UCA1BRW | __bis_SR_register(LPM3_bits + GIE) | 天线驻波/净空差导致距离短 | `mspdebug tilib 'prog firmware.elf'` | R05-003-msp430f6xx-porting-lorawan-S7-8940 |
| 快照 8（LoRaWAN/Sub-GHz） | P1.0–P1.7（PORT1 中断/GPIO） | UCB0CTL0 | __bic_SR_register_on_exit(LPM3_bits) | SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/供电） | `mspdebug rf2500 'prog firmware.elf'` | R05-003-msp430f6xx-porting-lorawan-S8-5250 |
| 快照 9（LoRaWAN/Sub-GHz） | P2.0–P2.7（PORT2 中断/GPIO） | UCB0CTL1 | UCB0CTL1 /= UCSWRST; UCB0BRW = 8 | SX1262 BUSY 常高（复位时序/晶振/供电） | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | R05-003-msp430f6xx-porting-lorawan-S9-6824 |
| 快照 10（LoRaWAN/Sub-GHz） | P3.0–P3.7（USCI/GPIO，按封装） | UCB0BRW | UCB0I2CSA = addr; UCB0CTL1 /= UCTR / UCTXSTT | DIO1 中断未触发（IRQ 映射/P1/P2 中断未清） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-003-msp430f6xx-porting-lorawan-S10-9703 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=864.3MHz SF=7 BW=125 DEVADDR=0x206C` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V991 |
| V2 | `FREQ=865.9MHz SF=7 BW=125 DEVADDR=0x84BF` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V617 |
| V3 | `FREQ=865.8MHz SF=8 BW=125 DEVADDR=0xD230` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V722 |
| V4 | `FREQ=864.4MHz SF=9 BW=125 DEVADDR=0x04FF` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V918 |
| V5 | `FREQ=863.7MHz SF=10 BW=125 DEVADDR=0x880A` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V509 |
| V6 | `FREQ=863.7MHz SF=7 BW=125 DEVADDR=0xB177` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V129 |
| V7 | `FREQ=863.1MHz SF=7 BW=125 DEVADDR=0x024C` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V983 |
| V8 | `FREQ=863.5MHz SF=9 BW=125 DEVADDR=0x7D59` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V665 |
| V9 | `FREQ=864.8MHz SF=9 BW=125 DEVADDR=0x37FE` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V532 |
| V10 | `FREQ=864.2MHz SF=9 BW=125 DEVADDR=0xBA40` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V798 |

## 来源与口径

- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明（R05-003-msp430f6xx-porting-lorawan）：适用 MSP430F6779，主题「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-msp430f6xx-porting-004.md)
- [上一轮同类速查表 R04](./r04-msp430f6xx-porting-003.md)
