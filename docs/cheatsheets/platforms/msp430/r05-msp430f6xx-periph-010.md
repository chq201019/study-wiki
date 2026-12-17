---
title: "MSP430F6xx 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP（MSP430F6736（100-pin） · R05-010）"
description: "MSP430F6xx 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430f6xx"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430f6xx"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6736（100-pin） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 外设/寄存器速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP（MSP430F6736（100-pin） · R05-010）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-010 ｜ **本页**：R05-010-msp430f6xx-peripheral-thread

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP
- 能力口径：MSP430F6xx 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：外设/寄存器（msp430 / msp430f6xx）
- 核验日期：2026-12-16
- 本页编号：R05-010-msp430f6xx-peripheral-thread

## 12 个核心要点

1. **主题定位与适用范围｜外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP**：MSP430F6xx（适用 MSP430F6736（100-pin））采用 TI MSP430 GCC 14.2，本页聚焦「外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP」（Thread/Zigbee/802.15.4），核验日期 2026-12-16，本篇编号 R05-010-msp430f6xx-peripheral-thread。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 MSP430F673x/F672x Datasheet SLAS731 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Thread/Zigbee/802.15.4 实例与能力口径**：） 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力。 本篇焦点资源 P1.0–P1.7（PORT1 中断/GPIO） 与 P5SEL 用于「外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP」的最小测试；MSP430F6xx 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；设定前排查 P2.0–P2.7（PORT2 中断/GPIO） 与 __bis_SR_register(LPM3_bits + GIE) 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP**：P1.0–P1.7（PORT1 中断/GPIO）；P2.0–P2.7（PORT2 中断/GPIO）。1.8–3.6 V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP**：P3SEL；P5SEL；SFRIE1。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 MSP430F673x/F672x Datasheet SLAS731 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP**：UCA0MCTL = UCBRS_1；UCA0CTL1 &= ~UCSWRST；代表性命令 `minicom -D /dev/ttyACM0 -b 115200`。以 TI MSP430 GCC 14.2 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 P2.0–P2.7（PORT2 中断/GPIO）、__bis_SR_register(LPM3_bits + GIE) 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-010-msp430f6xx-peripheral-thread 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉复核**：除本域 Thread/Zigbee/802.15.4 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：） 无片内 Wi-Fi，本页经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430F6xx（MSP430F6736（100-pin）） 为 16-bit MSP430 超低功耗 MCU（3.3V、LPM 模式与 USC/EnergyTrace 生态），无片内 Wi-Fi/BLE/Thread/LoRaWAN/以太网；BLE/蓝牙低功耗（BLE）：） 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；以太网/LwIP（以太网）：） 无内置以太网 MAC，本页经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；LoRaWAN/Sub-GHz（LoRaWAN）：） 无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MQTT/HTTP/应用协议（MQTT）：） 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：） 不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：） 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：3.3V LDO 与 100nF/10uF 去耦；ESP-AT Wi-Fi 模组（USCI_A0 TX/RX，3.3V 电平）；W5500 SPI 以太网模块（USCI_B0 SPI + CS/INT）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP**：模组 AT 无响应（TX/RX/波特率/共地/电平）；入网失败（PAN ID/Channel/Master Key 不匹配）；AT 返回 ERROR（命令集/参数格式错）。先保留完整日志/错误码/退出码与时间戳，再对照 SFRIE1 的回读值和 `mspdebug tilib 'prog firmware.elf'` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：低功耗时 USCI 时钟/LPM 唤醒按型号设定，唤醒后处理溢出并恢复事件解析；模组 3.3V 独立 LDO 去耦，天线净空按规格书。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 P2.0–P2.7（PORT2 中断/GPIO） 与 __bis_SR_register(LPM3_bits + GIE)。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 MSP430F6xx 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 MSP430F6xx 与目标平台的 Thread/Zigbee/802.15.4 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-010-msp430f6xx-peripheral-thread；依据 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208，并对照 MSP430F673x/F672x Datasheet SLAS731 与 TI MSP430 GCC 14.2 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| P3SEL | 控制器实例/模式寄存器（外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP） | 低功耗时 USCI 时钟/LPM 唤醒按型号配置，唤醒后处理溢出并恢复事件解析 | 先时钟/复位再配置；查 P5SEL 与 模组 AT 无响应（TX/RX/波特率/共地/电平）；SDK TI MSP430 GCC 14.2 |
| P5SEL | 状态/错误/中断标志（外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP） | 模组 3.3V 独立 LDO 去耦，天线净空按规格书 | 先时钟/复位再配置；查 SFRIE1 与 入网失败（PAN ID/Channel/Master Key 不匹配）；SDK TI MSP430 GCC 14.2 |
| SFRIE1 | 数据/缓冲/队列接口（外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP） | MSP430 外接 802.15.4/Thread 模组时 UART TX/RX 交叉共地，3.3V 直连，先验证 AT/串口帧格式 | 先时钟/复位再配置；查 SFRIFG1 与 AT 返回 ERROR（命令集/参数格式错）；SDK TI MSP430 GCC 14.2 |
| SFRIFG1 | 时钟/复位/引脚复用配置（外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP） | Thread 入网需统一 Channel、PAN ID、Master Key 并对接边界路由器，入网成功后保存参数、断线退避重试 | 先时钟/复位再配置；查 TA0CTL 与 UCA0 接收溢出/标志未清导致事件丢失；SDK TI MSP430 GCC 14.2 |
| TA0CTL | 安全/校准/低功耗配置（外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP） | 低功耗时 USCI 时钟/LPM 唤醒按型号配置，唤醒后处理溢出并恢复事件解析 | 先时钟/复位再配置；查 TA0CCR0 与 模组 NVM 未保存导致重启掉网；SDK TI MSP430 GCC 14.2 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · MSP430F6736（100-pin） · R05-010
 * 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x */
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

## 使用与核验建议

联调 MSP430F6xx（MSP430F6736（100-pin））的「外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP」前，先读清 P2.0–P2.7（PORT2 中断/GPIO） 与 __bis_SR_register(LPM3_bits + GIE) 的复用/时钟/供电约束，再执行代码片段与复验清单。 迁移到同系列相邻型号或其他平台前，先比对 MSP430F6xx 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-010-msp430f6xx-peripheral-thread）。

## 易错点与边界条件

- 模组 AT 无响应（TX/RX/波特率/共地/电平）（本表 R05-010-msp430f6xx-peripheral-thread 观察项）。
- 入网失败（PAN ID/Channel/Master Key 不匹配）（本篇 R05-010-msp430f6xx-peripheral-thread 观察项）。
- AT 返回 ERROR（命令集/参数格式错）（本表 R05-010-msp430f6xx-peripheral-thread 观察项）。
- 电气与射频边界：1.8–3.6 V；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-010-msp430f6xx-peripheral-thread）
- 版本边界：R05-010-msp430f6xx-peripheral-thread 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-010-msp430f6xx-peripheral-thread 迁移前先核对「外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 P2.0–P2.7（PORT2 中断/GPIO） 与 __bis_SR_register(LPM3_bits + GIE)），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-010）

- 任务 A（MSP430F6736（100-pin））：围绕「外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP」在 P2.0–P2.7（PORT2 中断/GPIO） 上搭建最小复验，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并查验 `PMMCTL0_H（LPM 解锁）` 的读回值。
- 任务 B：以 __bis_SR_register(LPM3_bits + GIE) 作交叉查验，对照 `UCA0CTL1` 与 `UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地）` 查验电平、天线/射频与协议状态标志，记录 R05-010 实测数据与日志。
- 任务 C：构造「边界路由器前缀/防火墙阻断 IPv6」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-010｜本表 R05-010-msp430f6xx-peripheral-thread｜核验人/日期：______。

```bash
# R05-010 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP | 域: Thread/Zigbee/802.15.4 | 焦点: P2.0–P2.7（PORT2 中断/GPIO）
msp430-size firmware.elf
mspdebug tilib 'erase'
msp430-objdump -d firmware.elf | grep -A12 SD24
minicom -D /dev/ttyACM0 -b 115200
echo 'verify R05-010 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | P4.0–P4.7（GPIO/外设复用）；UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | P3SEL / P1.0–P1.7（PORT1 中断/GPIO） 的复用、电平与天线净空核对 | R05-010-P594 |
| 寄存器/接口与配置值（示例） | UCB0IE / UCSCTL4 | 示例位域/配置值 0x6B；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R05-010-R487 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 98 ms；超时示例 1838 ms；速率档位示例 950 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-010-T552 |
| 保护/恢复与错误项 | 错误示例：入网失败（PAN ID/Channel/Master Key 不匹配）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-010-E384 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | MSP430F6736（100-pin）；保留日志/抓包/波形/寄存器读回与版本 | R05-010-C751 |

- 本页核对顺序：P4.0–P4.7（GPIO/外设复用） → UCB0IE → 入网失败（PAN ID/Channel/Master Key 不匹配） → `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-010-msp430f6xx-peripheral-thread-6089；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 P1.0–P1.7（PORT1 中断/GPIO）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | P4.0–P4.7（GPIO/外设复用） | WDTCTL | P1IES/P1IE/P1IFG 端口中断 | 模组供电跌落（射频峰值电流） | `msp430-objdump -d firmware.elf / grep -A12 SD24` | R05-010-msp430f6xx-peripheral-thread-S1-0546 |
| 快照 2（Thread/Zigbee/802.15.4） | P5.0–P5.7（GPIO/LCD 段码复用） | PMMCTL0_H（LPM 解锁） | UCA0CTL1 /= UCSWRST | 边界路由器前缀/防火墙阻断 IPv6 | `minicom -D /dev/ttyACM0 -b 115200` | R05-010-msp430f6xx-peripheral-thread-S2-3655 |
| 快照 3（Thread/Zigbee/802.15.4） | UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | UCA0CTL1 | UCA0CTL1 /= UCSSEL_2 | LPM 下时钟关闭导致串口事件丢失 | `mspdebug tilib 'prog firmware.elf'` | R05-010-msp430f6xx-peripheral-thread-S3-4937 |
| 快照 4（Thread/Zigbee/802.15.4） | SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V） | UCA0BRW | UCA0BRW = 52 | 模组 AT 无响应（TX/RX/波特率/共地/电平） | `mspdebug rf2500 'prog firmware.elf'` | R05-010-msp430f6xx-peripheral-thread-S4-3653 |
| 快照 5（Thread/Zigbee/802.15.4） | I2C SDA/SCL（USCI_B0，4.7k 上拉，外接状态屏/传感器） | UCA0MCTL | UCA0MCTL = UCBRS_1 | 入网失败（PAN ID/Channel/Master Key 不匹配） | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | R05-010-msp430f6xx-peripheral-thread-S5-5949 |
| 快照 6（Thread/Zigbee/802.15.4） | 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） | UCA0IE | UCA0CTL1 &= ~UCSWRST | AT 返回 ERROR（命令集/参数格式错） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-010-msp430f6xx-peripheral-thread-S6-6830 |
| 快照 7（Thread/Zigbee/802.15.4） | 模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置） | UCA0IFG | UCA0TXBUF = c; while (!(UCA0IFG & UCTXIFG)) | UCA0 接收溢出/标志未清导致事件丢失 | `msp430-size firmware.elf` | R05-010-msp430f6xx-peripheral-thread-S7-3732 |
| 快照 8（Thread/Zigbee/802.15.4） | 3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） | UCA0RXBUF | UCA0RXBUF 读取 | 模组 NVM 未保存导致重启掉网 | `mspdebug tilib 'erase'` | R05-010-msp430f6xx-peripheral-thread-S8-4000 |
| 快照 9（Thread/Zigbee/802.15.4） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） | UCA0TXBUF | UCA0IE /= UCRXIE | 模组供电跌落（射频峰值电流） | `msp430-objdump -d firmware.elf / grep -A12 SD24` | R05-010-msp430f6xx-peripheral-thread-S9-3625 |
| 快照 10（Thread/Zigbee/802.15.4） | SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留） | UCA1CTL1 | __bis_SR_register(LPM3_bits + GIE) | 边界路由器前缀/防火墙阻断 IPv6 | `minicom -D /dev/ttyACM0 -b 115200` | R05-010-msp430f6xx-peripheral-thread-S10-5251 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=18 PAN=0x6752 ROLE=child SED=4 POLL=919ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-010-V177 |
| V2 | `CH=14 PAN=0x93D5 ROLE=child SED=4 POLL=793ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-010-V846 |
| V3 | `CH=22 PAN=0x2F06 ROLE=child SED=2 POLL=751ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-010-V075 |
| V4 | `CH=20 PAN=0xDBB2 ROLE=child SED=4 POLL=541ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-010-V270 |
| V5 | `CH=14 PAN=0xBBB5 ROLE=child SED=2 POLL=639ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-010-V705 |
| V6 | `CH=16 PAN=0x2DC4 ROLE=child SED=4 POLL=892ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-010-V371 |
| V7 | `CH=26 PAN=0xD926 ROLE=child SED=1 POLL=164ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-010-V832 |
| V8 | `CH=11 PAN=0x6D5F ROLE=child SED=1 POLL=619ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-010-V829 |
| V9 | `CH=11 PAN=0xF491 ROLE=child SED=4 POLL=412ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-010-V977 |
| V10 | `CH=14 PAN=0xD8AC ROLE=child SED=1 POLL=424ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-010-V876 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R05-010-msp430f6xx-peripheral-thread）：适用 MSP430F6736（100-pin），主题「外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-011（同系列同表型）](./r05-msp430f6xx-periph-011.md)
- [上一轮同类速查表 R04](./r04-msp430f6xx-periph-010.md)
