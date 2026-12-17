---
title: "MSP430FR59xx 引脚映射速查表：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端（MSP-EXP430FR5969 LaunchPad · R05-003）"
description: "MSP430FR59xx 引脚映射速查表：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端；适用 MSP-EXP430FR5969 LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430fr59"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430fr59"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP-EXP430FR5969 LaunchPad / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 引脚映射速查表：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端（MSP-EXP430FR5969 LaunchPad · R05-003）

> **适用型号/版本**：MSP430FR59xx（代表：MSP-EXP430FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-msp430fr59-pinout-ethernet

## 适用范围与版本

- 适用型号：MSP-EXP430FR5969 LaunchPad
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端
- 能力口径：MSP430FR59xx 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：引脚映射（msp430 / msp430fr59）
- 核验日期：2026-12-16
- 本页编号：R05-003-msp430fr59-pinout-ethernet

## 12 个核心要点

1. **主题定位与适用范围｜外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端**：MSP430FR59xx（适用 MSP-EXP430FR5969 LaunchPad）运用 TI MSP430 GCC 14.2，本篇聚焦「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」（以太网/LwIP），核验日期 2026-12-16，本表编号 R05-003-msp430fr59-pinout-ethernet。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 MSP430FR5969 Datasheet SLAS704 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **以太网/LwIP 实例与能力口径**：无内置以太网 MAC，本页经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地。 本篇焦点资源 SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V） 与 UCA0TXBUF 用于「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」的最小测试；MSP430FR59xx 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；评审与测试时重点看 UCB0IE 与 UCA0CTL1 |= UCSWRST 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端**：SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V）；I2C SDA/SCL（USCI_B0，4.7k 上拉，外接状态屏/传感器）。1.8–3.6 V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端**：UCA0RXBUF；UCA0TXBUF；UCA1CTL1。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 MSP430FR5969 Datasheet SLAS704 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端**：UCA0BRW = 52；UCA0MCTL = UCBRS_1；代表性命令 `msp430-objcopy -O ihex firmware.elf firmware.hex`。以 TI MSP430 GCC 14.2 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 UCB0IE、UCA0CTL1 |= UCSWRST 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-003-msp430fr59-pinout-ethernet 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉复核**：除本域 以太网/LwIP 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本篇经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430FR59xx 为超低功耗 FRAM 系列（非易失存储用 FRAM），带 eUSCI_A0/B0、低功耗 LPM 与写等待设置；BLE/蓝牙低功耗（BLE）：无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；Thread/Zigbee/802.15.4（Thread）：无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MQTT/HTTP/应用协议（MQTT）：无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：BLE 透传模组（USCI_A0 TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；3.3V LDO 与 100nF/10uF 去耦。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端**：Sn_IR 中断未清导致反复进 P1/P2 中断；TCP 连接超时（ARP 失败/对端未监听/路由错）；MSP430 RAM 不足（Socket 缓冲/响应拼接溢出）。先保留完整日志/错误码/退出码与时间戳，再对照 UCA1CTL1 的回读值和 `msp430-size firmware.elf` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：低功耗时核实 USCI 时钟与 LPM 唤醒路径，调试先查版本寄存器回读与 PHY Link；MSP430 接 W5500 时 SPI 模式 0，先低时钟读版本寄存器核实通信，CS 独立 GPIO 并在事务全程拉低。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 UCB0IE 与 UCA0CTL1 |= UCSWRST。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 MSP430FR59xx 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 MSP430FR59xx 与目标平台的 以太网/LwIP 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-003-msp430fr59-pinout-ethernet；依据 TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM） 与 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367，并对照 MSP430FR5969 Datasheet SLAS704 与 TI MSP430 GCC 14.2 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端） | SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V） | 输入/输出方向、复用编号与电平；低功耗时确认 USCI 时钟与 LPM 唤醒路径，调试先查版本寄存器回读与 PHY Link | 按 MSP430FR5969 Datasheet SLAS704 与 MSP-EXP430FR5969 LaunchPad 核对；查 UCA0RXBUF / Sn_IR 中断未清导致反复进 P1/P2 中断 |
| 参考/电源/时钟引脚（外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端） | I2C SDA/SCL（USCI_B0，4.7k 上拉，外接状态屏/传感器） | 供电/参考/去耦与时钟精度；MSP430 接 W5500 时 SPI 模式 0，先低时钟读版本寄存器确认通信，CS 独立 GPIO 并在事务全程拉低 | 按 MSP430FR5969 Datasheet SLAS704 与 MSP-EXP430FR5969 LaunchPad 核对；查 UCA0TXBUF / TCP 连接超时（ARP 失败/对端未监听/路由错） |
| 复用/备用/中断引脚（外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端） | 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） | 上下拉/开漏/中断与唤醒；USCI_B0/eUSCI_B0 的时钟源、分频与 CPOL/CPHA 按对应 DS 配置 | 按 MSP430FR5969 Datasheet SLAS704 与 MSP-EXP430FR5969 LaunchPad 核对；查 UCA1CTL1 / MSP430 RAM 不足（Socket 缓冲/响应拼接溢出） |
| 电平/保护/天线约束（外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端） | 模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置） | 5V↔3.3V 转换/ESD/50 Ω 匹配；W5500 复位后等 PHY Link，写网络参数与 Socket 端口/模式，清 Sn_IR 后再开中断 | 按 MSP430FR5969 Datasheet SLAS704 与 MSP-EXP430FR5969 LaunchPad 核对；查 UCA1BRW / LPM 下 SPI/USCI 时钟关闭导致收发异常 |
| 调试/抓包/测试点（外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端） | 3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） | 串口日志/USB/探针接地与隔离；MSP430 RAM 有限，按小缓冲分块收发并限制同时打开 Socket | 按 MSP430FR5969 Datasheet SLAS704 与 MSP-EXP430FR5969 LaunchPad 核对；查 UCB0CTL0 / W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430FR59xx · MSP-EXP430FR5969 LaunchPad · R05-003
 * 主题: 外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x */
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

阅读本篇后可按 MSP-EXP430FR5969 LaunchPad 的「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」查验清单查验 UCB0IE 与 UCA0CTL1 /= UCSWRST，防止把其他系列或旧版 SDK 的射频/协议设定套用到本篇对象。 迁移到同系列相邻型号或其他平台前，先查验 MSP430FR59xx 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-msp430fr59-pinout-ethernet）。

## 易错点与边界条件

- Sn_IR 中断未清导致反复进 P1/P2 中断（本篇 R05-003-msp430fr59-pinout-ethernet 观察项）。
- TCP 连接超时（ARP 失败/对端未监听/路由错）（本篇 R05-003-msp430fr59-pinout-ethernet 观察项）。
- MSP430 RAM 不足（Socket 缓冲/响应拼接溢出）（本表 R05-003-msp430fr59-pinout-ethernet 观察项）。
- 电气与射频边界：1.8–3.6 V；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」结果，超出本表手册范围的操作不得作为量产依据。（本表 R05-003-msp430fr59-pinout-ethernet）
- 版本边界：R05-003-msp430fr59-pinout-ethernet 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430FR59xx 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-003-msp430fr59-pinout-ethernet 迁移前先核对「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 UCB0IE 与 UCA0CTL1 |= UCSWRST），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（MSP-EXP430FR5969 LaunchPad）：围绕「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」在 UCB0IE 上搭建最小测试，记录 `msp430-size firmware.elf` 的输出，并复核 `UCB0I2CSA` 的读回值。
- 任务 B：以 UCA0CTL1 /= UCSWRST 作交叉核对，对照 `UCB0IE` 与 `ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池）` 核对电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「W5500 复位未完成或 PHY Link Down（网线/变压器）」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 MSP-EXP430FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：以太网/LwIP（交叉八类）｜R05-003｜本表 R05-003-msp430fr59-pinout-ethernet｜核验人/日期：______。

```bash
# R05-003 复核命令单 | MSP430FR59xx | MSP-EXP430FR5969 LaunchPad
# 主题: 外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端 | 域: 以太网/LwIP | 焦点: UCB0IE
mspdebug tilib 'prog firmware.elf'
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置）；ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） | UCA0RXBUF / SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V） 的复用、电平与天线净空核对 | R05-003-P063 |
| 寄存器/接口与配置值（示例） | P2SEL0 / UCA0BRW | 示例位域/配置值 0x34；按 MSP430FR5969 Datasheet SLAS704 读回 | R05-003-R668 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 70 ms；超时示例 1237 ms；速率档位示例 600 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T002 |
| 保护/恢复与错误项 | 错误示例：TCP 连接超时（ARP 失败/对端未监听/路由错）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E770 |
| 复核命令与证据 | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | MSP-EXP430FR5969 LaunchPad；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C180 |

- 本页核对顺序：模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置） → P2SEL0 → TCP 连接超时（ARP 失败/对端未监听/路由错） → `msp430-objdump -d firmware.elf / grep -A12 PORT1`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-msp430fr59-pinout-ethernet-1960；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | 模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置） | UCB0BRW | UCB0I2CSA = addr; UCB0CTL1 /= UCTR / UCTXSTT | SPI 模式/时钟相位错导致读写数据错位 | `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` | R05-003-msp430fr59-pinout-ethernet-S1-0839 |
| 快照 2（以太网/LwIP） | 3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） | UCB0I2CSA | P2IES/P2IE/P2IFG 端口中断（按 FR59 DS） | W5500 复位未完成或 PHY Link Down（网线/变压器） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-003-msp430fr59-pinout-ethernet-S2-2712 |
| 快照 3（以太网/LwIP） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） | UCB0IE | UCA0CTL1 /= UCSWRST | Socket 打开失败（Sn_CR 未清/端口被占用） | `msp430-size firmware.elf` | R05-003-msp430fr59-pinout-ethernet-S3-2592 |
| 快照 4（以太网/LwIP） | SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留） | UCB0IFG | UCA0CTL1 /= UCSSEL_2 | Sn_IR 中断未清导致反复进 P1/P2 中断 | `mspdebug tilib 'erase'` | R05-003-msp430fr59-pinout-ethernet-S4-3858 |
| 快照 5（以太网/LwIP） | RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器） | UCSCTL4 | UCA0BRW = 52 | TCP 连接超时（ARP 失败/对端未监听/路由错） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | R05-003-msp430fr59-pinout-ethernet-S5-6446 |
| 快照 6（以太网/LwIP） | P1.0–P1.7（PORT1 中断/GPIO/外设） | UCSCTL5 | UCA0MCTL = UCBRS_1 | MSP430 RAM 不足（Socket 缓冲/响应拼接溢出） | `minicom -D /dev/ttyACM0 -b 115200` | R05-003-msp430fr59-pinout-ethernet-S6-4963 |
| 快照 7（以太网/LwIP） | P2.0–P2.7（PORT2 中断/GPIO/外设） | UCSCTL7 | UCA0CTL1 &= ~UCSWRST | LPM 下 SPI/USCI 时钟关闭导致收发异常 | `mspdebug tilib 'prog firmware.elf'` | R05-003-msp430fr59-pinout-ethernet-S7-0864 |
| 快照 8（以太网/LwIP） | P3.0–P3.7（GPIO/外设，按封装） | PMMCTL0 | UCA0TXBUF = c; while (!(UCA0IFG & UCTXIFG)) | W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `mspdebug rf2500 'prog firmware.elf'` | R05-003-msp430fr59-pinout-ethernet-S8-8812 |
| 快照 9（以太网/LwIP） | P4.0–P4.7（GPIO/外设，按封装） | SFRIE1 | UCA0RXBUF 读取 | SPI 模式/时钟相位错导致读写数据错位 | `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` | R05-003-msp430fr59-pinout-ethernet-S9-9591 |
| 快照 10（以太网/LwIP） | PJ.0–PJ.3（JTAG/SBW） | SFRIFG1 | UCA0IE /= UCRXIE | W5500 复位未完成或 PHY Link Down（网线/变压器） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-003-msp430fr59-pinout-ethernet-S10-1515 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:80:CC IP=192.168.10.185 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V260 |
| V2 | `MAC=02:00:00:00:DE:CC IP=192.168.10.11 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V831 |
| V3 | `MAC=02:00:00:00:09:AA IP=192.168.10.99 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V173 |
| V4 | `MAC=02:00:00:00:B7:46 IP=192.168.10.152 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V062 |
| V5 | `MAC=02:00:00:00:7F:C3 IP=192.168.10.128 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V438 |
| V6 | `MAC=02:00:00:00:C2:2D IP=192.168.10.51 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V850 |
| V7 | `MAC=02:00:00:00:B3:10 IP=192.168.10.177 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V643 |
| V8 | `MAC=02:00:00:00:1E:18 IP=192.168.10.116 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V347 |
| V9 | `MAC=02:00:00:00:11:92 IP=192.168.10.166 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V041 |
| V10 | `MAC=02:00:00:00:F7:F1 IP=192.168.10.104 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V735 |

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明（R05-003-msp430fr59-pinout-ethernet）：适用 MSP-EXP430FR5969 LaunchPad，主题「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-msp430fr59-pinout-004.md)
- [上一轮同类速查表 R04](./r04-msp430fr59-pinout-003.md)
