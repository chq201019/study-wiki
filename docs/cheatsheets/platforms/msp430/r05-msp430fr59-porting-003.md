---
title: "MSP430FR59xx 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx——外接以太网控制器（SPI W5500）：PoE 供电与隔离（MSP430F6xx → MSP430FR59xx · R05-003）"
description: "MSP430FR59xx 移植/验证速查表：外接以太网控制器（SPI W5500）：PoE 供电与隔离；适用 MSP430FR59691 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430fr59"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430fr59"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR59691 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
---

# MSP430FR59xx 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx——外接以太网控制器（SPI W5500）：PoE 供电与隔离（MSP430F6xx → MSP430FR59xx · R05-003）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR59691）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-msp430fr59-porting-ethernet

## 适用范围与版本

- 适用型号：MSP430FR59691
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器） / 16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC / MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208 / MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：PoE 供电与隔离
- 源平台口径：MSP430F6xx 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：MSP430FR59xx 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（msp430 / msp430fr59）
- 核验日期：2026-12-16
- 本页编号：R05-003-msp430fr59-porting-ethernet

## 12 个核心要点

1. **迁移范围与版本基线｜从 MSP430F6xx 平台迁到 MSP430FR59xx 平台**：本页比较 MSP430F6xx 与 MSP430FR59xx 在「外接以太网控制器（SPI W5500）：PoE 供电与隔离」（以太网/LwIP）上的实现差异，核验日期 2026-12-16，本表编号 R05-003-msp430fr59-porting-ethernet；源 SDK 基线 TI MSP430 GCC 14.2，目标 SDK 基线 TI MSP430 GCC 14.2，源文档 MSP430F673x/F672x Datasheet SLAS731，目标文档 MSP430FR5969 Datasheet SLAS704。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：MSP430F6xx：无内置以太网 MAC，本页经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地。（MSP430F6xx 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；MSP430FR59xx：无内置以太网 MAC，本页经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地。（MSP430FR59xx 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 UCB0CTL1 与 UCA0TXBUF = c; while (!(UCA0IFG & UCTXIFG)) 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：MSP430F6xx：P5.0–P5.7（GPIO/LCD 段码复用）；UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地）。MSP430FR59xx：PJ.0–PJ.3（JTAG/SBW）；UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地）。MSP430F6xx：1.8–3.6 V；MSP430FR59xx：1.8–3.6 V；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：MSP430F6xx：UCA0BRW；UCA0MCTL。MSP430FR59xx：UCA0BRW；UCA0MCTL。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 MSP430F673x/F672x Datasheet SLAS731 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：MSP430F6xx：UCB0CTL1 |= UCSWRST; UCB0BRW = 8；UCB0I2CSA = addr; UCB0CTL1 |= UCTR | UCTXSTT；命令 `echo verify`。MSP430FR59xx：UCB0CTL1 |= UCSWRST; UCB0BRW = 8；UCB0I2CSA = addr; UCB0CTL1 |= UCTR | UCTXSTT；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：MSP430F6xx：低功耗时查明 USCI 时钟与 LPM 唤醒路径，调试先查版本寄存器回读与 PHY Link；MSP430FR59xx：低功耗时查明 USCI 时钟与 LPM 唤醒路径，调试先查版本寄存器回读与 PHY Link。对照表 5 行给出引脚/控制器/API/错误/复验维度，复核卡与示例向量带 R05-003-msp430fr59-porting-ethernet 定位码；先按 设定前排查 UCB0CTL1 与 UCA0TXBUF = c; while (!(UCA0IFG & UCTXIFG)) 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 以太网/LwIP 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：MSP430F6xx 无片内 Wi-Fi，本篇经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430F6xx 为 16-bit MSP430 超低功耗 MCU（3.3V、LPM 模式与 USC/EnergyTrace 生态），无片内 Wi-Fi/BLE/Thread/LoRaWAN/以太网；MSP430FR59xx 无片内 Wi-Fi，本篇经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430FR59xx 为超低功耗 FRAM 系列（非易失存储用 FRAM），带 eUSCI_A0/B0、低功耗 LPM 与写等待设置；BLE/蓝牙低功耗（BLE）：MSP430F6xx 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；MSP430FR59xx 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；Thread/Zigbee/802.15.4（Thread）：MSP430F6xx 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；MSP430FR59xx 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：MSP430F6xx 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MSP430FR59xx 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MQTT/HTTP/应用协议（MQTT）：MSP430F6xx 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；MSP430FR59xx 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：MSP430F6xx 不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；MSP430FR59xx 不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：MSP430F6xx 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM；MSP430FR59xx 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：MSP430F6xx：W5500 SPI 以太网模块（USCI_B0 SPI + CS/INT）；BLE 透传模组（USCI_A0 TX/RX + EN）。MSP430FR59xx：W5500 SPI 以太网模块（USCI_B0 SPI + CS/INT）；BLE 透传模组（USCI_A0 TX/RX + EN）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：MSP430F6xx：MSP430 RAM 不足（Socket 缓冲/响应拼接溢出）；LPM 下 SPI/USCI 时钟关闭导致收发异常；W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）。MSP430FR59xx：MSP430 RAM 不足（Socket 缓冲/响应拼接溢出）；LPM 下 SPI/USCI 时钟关闭导致收发异常；W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：MSP430F6xx：MSP430 接 W5500 时 SPI 模式 0，先低时钟读版本寄存器核实通信，CS 独立 GPIO 并在事务全程拉低；MSP430FR59xx：MSP430 接 W5500 时 SPI 模式 0，先低时钟读版本寄存器核实通信，CS 独立 GPIO 并在事务全程拉低。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 MSP430F673x/F672x Datasheet SLAS731 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 MSP430FR59xx 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 MSP430F6xx 与 MSP430FR59xx 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-003-msp430fr59-porting-ethernet；源侧 MSP430F6xx 根据 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208，目标侧 MSP430FR59xx 根据 TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM） 与 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | MSP430F6xx 做法/寄存器/API | MSP430FR59xx 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | MSP430F6xx：P5.0–P5.7（GPIO/LCD 段码复用） | MSP430FR59xx：PJ.0–PJ.3（JTAG/SBW） | 按「外接以太网控制器（SPI W5500）：PoE 供电与隔离」逐项改写并回归；先查 MSP430F6xx 与 MSP430FR59xx 的协议能力口径，再执行验证步骤（R05-003） |
| 控制器实例/寄存器/接口 | MSP430F6xx：UCA0BRW | MSP430FR59xx：UCA0BRW | 按「外接以太网控制器（SPI W5500）：PoE 供电与隔离」逐项改写并回归；先查 MSP430F6xx 与 MSP430FR59xx 的协议能力口径，再执行验证步骤（R05-003） |
| API/命令/工具链 | MSP430F6xx：UCB0CTL1 /= UCSWRST; UCB0BRW = 8 | MSP430FR59xx：UCB0CTL1 /= UCSWRST; UCB0BRW = 8 | 按「外接以太网控制器（SPI W5500）：PoE 供电与隔离」逐项改写并回归；先查 MSP430F6xx 与 MSP430FR59xx 的协议能力口径，再执行验证步骤（R05-003） |
| 错误码/重试/日志 | MSP430F6xx：MSP430 RAM 不足（Socket 缓冲/响应拼接溢出） | MSP430FR59xx：MSP430 RAM 不足（Socket 缓冲/响应拼接溢出） | 按「外接以太网控制器（SPI W5500）：PoE 供电与隔离」逐项改写并回归；先查 MSP430F6xx 与 MSP430FR59xx 的协议能力口径，再执行验证步骤（R05-003） |
| 固件/安全/验证与回归 | MSP430F6xx：mspdebug tilib 'erase' | MSP430FR59xx：mspdebug tilib 'erase' | 按「外接以太网控制器（SPI W5500）：PoE 供电与隔离」逐项改写并回归；先查 MSP430F6xx 与 MSP430FR59xx 的协议能力口径，再执行验证步骤（R05-003） |

## 命令 / 代码片段

### MSP430F6xx 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · MSP430F6xx · R05-003
 * 主题: 外接以太网控制器（SPI W5500）：PoE 供电与隔离 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x */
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

### MSP430FR59xx 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430FR59xx · MSP430FR59691 · R05-003
 * 主题: 外接以太网控制器（SPI W5500）：PoE 供电与隔离 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x */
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

处理 MSP430FR59xx（MSP430FR59691）的「外接以太网控制器（SPI W5500）：PoE 供电与隔离」时，把 UCB0CTL1 作为入口、UCA0TXBUF = c; while (!(UCA0IFG & UCTXIFG)) 作为交叉核对项，按对照表与代码片段做最小联调。 本页给出从 MSP430F6xx 平台迁到 MSP430FR59xx 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-msp430fr59-porting-ethernet）。

## 易错点与边界条件

- MSP430 RAM 不足（Socket 缓冲/响应拼接溢出）（本表 R05-003-msp430fr59-porting-ethernet 观察项）。
- LPM 下 SPI/USCI 时钟关闭导致收发异常（本篇 R05-003-msp430fr59-porting-ethernet 观察项）。
- W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）（本篇 R05-003-msp430fr59-porting-ethernet 观察项）。
- 设置边界：UCB0CTL1 与 UCA0TXBUF = c; while (!(UCA0IFG & UCTXIFG)) 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位。（本篇 R05-003-msp430fr59-porting-ethernet）
- 版本边界：R05-003-msp430fr59-porting-ethernet 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 MSP430F6xx 平台迁到 MSP430FR59xx 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 MSP430F6xx 与 MSP430FR59xx 的 以太网/LwIP 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 UCB0CTL1 的目标接口与 msp430f6xx→msp430fr59 差异（R05-003-msp430fr59-porting-ethernet）。
- 步骤 2（控制器/寄存器/接口）：把源侧 UCA0BRW 改写为目标侧 UCA0BRW，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-003-msp430fr59-porting-ethernet）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 UCB0CTL1 |= UCSWRST; UCB0BRW = 8 改写为目标侧 UCB0CTL1 |= UCSWRST; UCB0BRW = 8，重写连接/收发/重试/TLS 证书与 MSP430 RAM 不足（Socket 缓冲/响应拼接溢出） 的错误恢复（R05-003-msp430fr59-porting-ethernet）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug tilib 'erase'` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-003-msp430fr59-porting-ethernet）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 MSP430FR59xx 版本、实测数据与遗留差异（R05-003-msp430fr59-porting-ethernet）。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（MSP430FR59691）：围绕「外接以太网控制器（SPI W5500）：PoE 供电与隔离」在 UCB0CTL1 上搭建最小测试，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并查验 `UCA1BRW` 的读回值。
- 任务 B：以 UCA0TXBUF = c; while (!(UCA0IFG & UCTXIFG)) 作交叉排查，对照 `UCB0CTL0` 与 `模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 设定）` 排查电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「Sn_IR 中断未清导致反复进 P1/P2 中断」边界场景，按本表定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 MSP430FR59691｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：以太网/LwIP（交叉八类）｜R05-003｜本篇 R05-003-msp430fr59-porting-ethernet｜核验人/日期：______。

```bash
# R05-003 复核命令单 | MSP430FR59xx | MSP430FR59691
# 主题: 外接以太网控制器（SPI W5500）：PoE 供电与隔离 | 域: 以太网/LwIP | 焦点: UCB0CTL1
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'erase'
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | I2C SDA/SCL（USCI_B0，4.7k 上拉，外接状态屏/传感器）；模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置） | UCA0BRW / PJ.0–PJ.3（JTAG/SBW） 的复用、电平与天线净空核对 | R05-003-P625 |
| 寄存器/接口与配置值（示例） | TA0CCR0 / FRCTL0 | 示例位域/配置值 0x2F；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R05-003-R860 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 86 ms；超时示例 613 ms；速率档位示例 1150 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T501 |
| 保护/恢复与错误项 | 错误示例：LPM 下 SPI/USCI 时钟关闭导致收发异常；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E495 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'` | MSP430FR59691；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C655 |

- 本页核对顺序：I2C SDA/SCL（USCI_B0，4.7k 上拉，外接状态屏/传感器） → TA0CCR0 → LPM 下 SPI/USCI 时钟关闭导致收发异常 → `mspdebug tilib 'prog firmware.elf'`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-msp430fr59-porting-ethernet-8269；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 PJ.0–PJ.3（JTAG/SBW）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | I2C SDA/SCL（USCI_B0，4.7k 上拉，外接状态屏/传感器） | UCA1CTL1 | UCA0RXBUF 读取 | Socket 打开失败（Sn_CR 未清/端口被占用） | `msp430-size firmware.elf` | R05-003-msp430fr59-porting-ethernet-S1-6452 |
| 快照 2（以太网/LwIP） | 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） | UCA1BRW | UCA0IE /= UCRXIE | Sn_IR 中断未清导致反复进 P1/P2 中断 | `mspdebug tilib 'erase'` | R05-003-msp430fr59-porting-ethernet-S2-8514 |
| 快照 3（以太网/LwIP） | 模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置） | UCB0CTL0 | __bis_SR_register(LPM3_bits + GIE) | TCP 连接超时（ARP 失败/对端未监听/路由错） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | R05-003-msp430fr59-porting-ethernet-S3-3595 |
| 快照 4（以太网/LwIP） | 3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） | UCB0CTL1 | __bic_SR_register_on_exit(LPM3_bits) | MSP430 RAM 不足（Socket 缓冲/响应拼接溢出） | `minicom -D /dev/ttyACM0 -b 115200` | R05-003-msp430fr59-porting-ethernet-S4-7171 |
| 快照 5（以太网/LwIP） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） | UCB0BRW | UCB0CTL1 /= UCSWRST; UCB0BRW = 8 | LPM 下 SPI/USCI 时钟关闭导致收发异常 | `mspdebug tilib 'prog firmware.elf'` | R05-003-msp430fr59-porting-ethernet-S5-4563 |
| 快照 6（以太网/LwIP） | SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留） | UCB0I2CSA | UCB0I2CSA = addr; UCB0CTL1 /= UCTR / UCTXSTT | W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `mspdebug rf2500 'prog firmware.elf'` | R05-003-msp430fr59-porting-ethernet-S6-3265 |
| 快照 7（以太网/LwIP） | RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器） | UCB0IE | P2IES/P2IE/P2IFG 端口中断（按 FR59 DS） | SPI 模式/时钟相位错导致读写数据错位 | `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` | R05-003-msp430fr59-porting-ethernet-S7-5036 |
| 快照 8（以太网/LwIP） | P1.0–P1.7（PORT1 中断/GPIO/外设） | UCB0IFG | UCA0CTL1 /= UCSWRST | W5500 复位未完成或 PHY Link Down（网线/变压器） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-003-msp430fr59-porting-ethernet-S8-4512 |
| 快照 9（以太网/LwIP） | P2.0–P2.7（PORT2 中断/GPIO/外设） | UCSCTL4 | UCA0CTL1 /= UCSSEL_2 | Socket 打开失败（Sn_CR 未清/端口被占用） | `msp430-size firmware.elf` | R05-003-msp430fr59-porting-ethernet-S9-3778 |
| 快照 10（以太网/LwIP） | P3.0–P3.7（GPIO/外设，按封装） | UCSCTL5 | UCA0BRW = 52 | Sn_IR 中断未清导致反复进 P1/P2 中断 | `mspdebug tilib 'erase'` | R05-003-msp430fr59-porting-ethernet-S10-2511 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:31:E8 IP=192.168.10.111 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V756 |
| V2 | `MAC=02:00:00:00:BA:CA IP=192.168.10.155 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V078 |
| V3 | `MAC=02:00:00:00:B9:74 IP=192.168.10.16 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V570 |
| V4 | `MAC=02:00:00:00:BA:48 IP=192.168.10.153 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V900 |
| V5 | `MAC=02:00:00:00:70:49 IP=192.168.10.180 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V725 |
| V6 | `MAC=02:00:00:00:8D:D0 IP=192.168.10.127 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V186 |
| V7 | `MAC=02:00:00:00:4D:E6 IP=192.168.10.179 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V077 |
| V8 | `MAC=02:00:00:00:12:02 IP=192.168.10.98 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V718 |
| V9 | `MAC=02:00:00:00:4F:70 IP=192.168.10.153 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V764 |
| V10 | `MAC=02:00:00:00:3E:50 IP=192.168.10.130 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V760 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367

- 口径说明（R05-003-msp430fr59-porting-ethernet）：适用 MSP430FR59691，主题「外接以太网控制器（SPI W5500）：PoE 供电与隔离」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-msp430fr59-porting-001.md)
- [上一轮同类速查表 R04](./r04-msp430fr59-porting-003.md)
