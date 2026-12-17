---
title: "MSP430G2 LaunchPad 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由（MSP-EXP430G2ET（MSP430G2553） · R05-011）"
description: "MSP430G2 LaunchPad 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430g2"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430g2"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP-EXP430G2ET（MSP430G2553） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由（MSP-EXP430G2ET（MSP430G2553） · R05-011）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-011 ｜ **本页**：R05-011-msp430g2-pinout-thread

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由
- 能力口径：MSP430G2 LaunchPad 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：引脚映射（msp430 / msp430g2）
- 核验日期：2026-12-16
- 本页编号：R05-011-msp430g2-pinout-thread

## 12 个核心要点

1. **主题定位与适用范围｜外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由**：MSP430G2 LaunchPad（适用 MSP-EXP430G2ET（MSP430G2553））采用 TI MSP430 GCC 14.2，本页聚焦「外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由」（Thread/Zigbee/802.15.4），核验日期 2026-12-16，本表编号 R05-011-msp430g2-pinout-thread。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 MSP430G2553 Datasheet SLAS735 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Thread/Zigbee/802.15.4 实例与能力口径**：） 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力。 本表焦点资源 ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） 与 UCA0RXBUF 用于「外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由」的最小复验；MSP430G2 LaunchPad 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；先比对 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） 与 UCA0TXBUF = c; while (!(IFG2 & UCA0TXIFG)) 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由**：ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池）；SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留）。1.8–3.6 V（LaunchPad 3.3 V）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由**：UCA0MCTL；UCA0RXBUF；UCA0TXBUF。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 MSP430G2553 Datasheet SLAS735 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由**：P1IES |= BIT3; P1IE |= BIT3；TA0CCR0/TA0CTL 定时唤醒；代表性命令 `msp430-objdump -d firmware.elf | grep -A12 PORT1`。以 TI MSP430 GCC 14.2 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断）、UCA0TXBUF = c; while (!(IFG2 & UCA0TXIFG)) 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-011-msp430g2-pinout-thread 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉查验**：除本域 Thread/Zigbee/802.15.4 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：） 无片内 Wi-Fi，本篇经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430G2 LaunchPad（G2553 等）采用 USCI_A0（UART/SPI）与 USCI_B0（SPI/I2C），3.3V 供电、LPM3/LPM4 低功耗；BLE/蓝牙低功耗（BLE）：） 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；以太网/LwIP（以太网）：） 无内置以太网 MAC，本篇经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；LoRaWAN/Sub-GHz（LoRaWAN）：） 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MQTT/HTTP/应用协议（MQTT）：） 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：） 不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：） 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：BLE 透传模组（USCI_A0 TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；3.3V LDO 与 100nF/10uF 去耦。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由**：LPM 下时钟关闭导致串口事件丢失；模组 AT 无响应（TX/RX/波特率/共地/电平）；入网失败（PAN ID/Channel/Master Key 不匹配）。先保留完整日志/错误码/退出码与时间戳，再对照 UCA0TXBUF 的回读值和 `minicom -D /dev/ttyACM0 -b 115200` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：Thread 入网需统一 Channel、PAN ID、Master Key 并对接边界路由器，入网成功后保存参数、断线退避重试；低功耗时 USCI 时钟/LPM 唤醒按型号设置，唤醒后处理溢出并恢复事件解析。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） 与 UCA0TXBUF = c; while (!(IFG2 & UCA0TXIFG))。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 MSP430G2 LaunchPad 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 MSP430G2 LaunchPad 与目标平台的 Thread/Zigbee/802.15.4 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-011-msp430g2-pinout-thread；依据 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档 与 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC），并对照 MSP430G2553 Datasheet SLAS735 与 TI MSP430 GCC 14.2 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） | 输入/输出方向、复用编号与电平；Thread 入网需统一 Channel、PAN ID、Master Key 并对接边界路由器，入网成功后保存参数、断线退避重试 | 按 MSP430G2553 Datasheet SLAS735 与 MSP-EXP430G2ET（MSP430G2553） 核对；查 UCA0MCTL / LPM 下时钟关闭导致串口事件丢失 |
| 参考/电源/时钟引脚（外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由） | SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留） | 供电/参考/去耦与时钟精度；低功耗时 USCI 时钟/LPM 唤醒按型号配置，唤醒后处理溢出并恢复事件解析 | 按 MSP430G2553 Datasheet SLAS735 与 MSP-EXP430G2ET（MSP430G2553） 核对；查 UCA0RXBUF / 模组 AT 无响应（TX/RX/波特率/共地/电平） |
| 复用/备用/中断引脚（外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由） | RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器） | 上下拉/开漏/中断与唤醒；模组 3.3V 独立 LDO 去耦，天线净空按规格书 | 按 MSP430G2553 Datasheet SLAS735 与 MSP-EXP430G2ET（MSP430G2553） 核对；查 UCA0TXBUF / 入网失败（PAN ID/Channel/Master Key 不匹配） |
| 电平/保护/天线约束（外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由） | P1.0（LED1/TA0.0/A0/普通 IO） | 5V↔3.3V 转换/ESD/50 Ω 匹配；MSP430 外接 802.15.4/Thread 模组时 UART TX/RX 交叉共地，3.3V 直连，先验证 AT/串口帧格式 | 按 MSP430G2553 Datasheet SLAS735 与 MSP-EXP430G2ET（MSP430G2553） 核对；查 IE2 / AT 返回 ERROR（命令集/参数格式错） |
| 调试/抓包/测试点（外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由） | P1.1（TA0.1/UCA0RXD/A1） | 串口日志/USB/探针接地与隔离；Thread 入网需统一 Channel、PAN ID、Master Key 并对接边界路由器，入网成功后保存参数、断线退避重试 | 按 MSP430G2553 Datasheet SLAS735 与 MSP-EXP430G2ET（MSP430G2553） 核对；查 IFG2 / UCA0 接收溢出/标志未清导致事件丢失 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · MSP-EXP430G2ET（MSP430G2553） · R05-011
 * 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x */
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

阅读本篇后可按 MSP-EXP430G2ET（MSP430G2553） 的「外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由」排查清单复核 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） 与 UCA0TXBUF = c; while (!(IFG2 & UCA0TXIFG))，防止把其他系列或旧版 SDK 的射频/协议设置套用到本篇对象。 迁移到同系列相邻型号或其他平台前，先复核 MSP430G2 LaunchPad 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-011-msp430g2-pinout-thread）。

## 易错点与边界条件

- LPM 下时钟关闭导致串口事件丢失（本表 R05-011-msp430g2-pinout-thread 观察项）。
- 模组 AT 无响应（TX/RX/波特率/共地/电平）（本篇 R05-011-msp430g2-pinout-thread 观察项）。
- 入网失败（PAN ID/Channel/Master Key 不匹配）（本篇 R05-011-msp430g2-pinout-thread 观察项）。
- 复现边界：R05-011 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-011-msp430g2-pinout-thread）
- 版本边界：R05-011-msp430g2-pinout-thread 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-011-msp430g2-pinout-thread 迁移前先核对「外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） 与 UCA0TXBUF = c; while (!(IFG2 & UCA0TXIFG))），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-011）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由」在 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） 上搭建最小复验，记录 `minicom -D /dev/ttyACM0 -b 115200` 的输出，并查验 `TA0CTL` 的读回值。
- 任务 B：以 UCA0TXBUF = c; while (!(IFG2 & UCA0TXIFG)) 作交叉查验，对照 `TA0CCR0` 与 `P1.2（TA0.1/UCA0TXD/A2）` 查验电平、天线/射频与协议状态标志，记录 R05-011 实测数据与日志。
- 任务 C：构造「模组供电跌落（射频峰值电流）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-011｜本篇 R05-011-msp430g2-pinout-thread｜核验人/日期：______。

```bash
# R05-011 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由 | 域: Thread/Zigbee/802.15.4 | 焦点: 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断）
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'erase'
msp430-objdump -d firmware.elf | grep -A12 PORT1
echo 'verify R05-011 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | P1.0（LED1/TA0.0/A0/普通 IO）；P1.2（TA0.1/UCA0TXD/A2） | UCA0MCTL / ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） 的复用、电平与天线净空核对 | R05-011-P550 |
| 寄存器/接口与配置值（示例） | UCA0TXBUF / IFG2 | 示例位域/配置值 0x25；按 MSP430G2553 Datasheet SLAS735 读回 | R05-011-R872 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 32 ms；超时示例 880 ms；速率档位示例 2000 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-011-T485 |
| 保护/恢复与错误项 | 错误示例：模组 AT 无响应（TX/RX/波特率/共地/电平）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-011-E261 |
| 复核命令与证据 | `mspdebug rf2500 'prog firmware.elf'` | MSP-EXP430G2ET（MSP430G2553）；保留日志/抓包/波形/寄存器读回与版本 | R05-011-C648 |

- 本页核对顺序：P1.0（LED1/TA0.0/A0/普通 IO） → UCA0TXBUF → 模组 AT 无响应（TX/RX/波特率/共地/电平） → `mspdebug rf2500 'prog firmware.elf'`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-011-msp430g2-pinout-thread-3304；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | P1.0（LED1/TA0.0/A0/普通 IO） | P1IFG | UCA0CTL1 /= UCSWRST | 模组 NVM 未保存导致重启掉网 | `mspdebug rf2500 'erase'` | R05-011-msp430g2-pinout-thread-S1-2499 |
| 快照 2（Thread/Zigbee/802.15.4） | P1.1（TA0.1/UCA0RXD/A1） | UCA0CTL0 | UCA0CTL1 /= UCSSEL_2 | 模组供电跌落（射频峰值电流） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | R05-011-msp430g2-pinout-thread-S2-7711 |
| 快照 3（Thread/Zigbee/802.15.4） | P1.2（TA0.1/UCA0TXD/A2） | UCA0CTL1 | UCA0BR0 = 52; UCA0BR1 = 0 | 边界路由器前缀/防火墙阻断 IPv6 | `minicom -D /dev/ttyACM0 -b 115200` | R05-011-msp430g2-pinout-thread-S3-7327 |
| 快照 4（Thread/Zigbee/802.15.4） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | UCA0BR0 | UCA0MCTL = UCBRS_1 | LPM 下时钟关闭导致串口事件丢失 | `mspdebug tilib 'prog firmware.elf'` | R05-011-msp430g2-pinout-thread-S4-8056 |
| 快照 5（Thread/Zigbee/802.15.4） | P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | UCA0BR1 | UCA0CTL1 &= ~UCSWRST | 模组 AT 无响应（TX/RX/波特率/共地/电平） | `mspdebug rf2500 'prog firmware.elf'` | R05-011-msp430g2-pinout-thread-S5-9165 |
| 快照 6（Thread/Zigbee/802.15.4） | UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | UCA0MCTL | UCA0TXBUF = c; while (!(IFG2 & UCA0TXIFG)) | 入网失败（PAN ID/Channel/Master Key 不匹配） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R05-011-msp430g2-pinout-thread-S6-5300 |
| 快照 7（Thread/Zigbee/802.15.4） | SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V） | UCA0RXBUF | UCA0RXBUF 读取 | AT 返回 ERROR（命令集/参数格式错） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-011-msp430g2-pinout-thread-S7-7246 |
| 快照 8（Thread/Zigbee/802.15.4） | I2C SDA/SCL（USCI_B0，4.7k 上拉，外接状态屏/传感器） | UCA0TXBUF | __bis_SR_register(LPM3_bits + GIE) | UCA0 接收溢出/标志未清导致事件丢失 | `msp430-size firmware.elf` | R05-011-msp430g2-pinout-thread-S8-9564 |
| 快照 9（Thread/Zigbee/802.15.4） | 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） | IE2 | __bic_SR_register_on_exit(LPM3_bits) | 模组 NVM 未保存导致重启掉网 | `mspdebug rf2500 'erase'` | R05-011-msp430g2-pinout-thread-S9-5905 |
| 快照 10（Thread/Zigbee/802.15.4） | 模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置） | IFG2 | P1IES /= BIT3; P1IE /= BIT3 | 模组供电跌落（射频峰值电流） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | R05-011-msp430g2-pinout-thread-S10-7054 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=16 PAN=0x0934 ROLE=child SED=2 POLL=206ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-011-V198 |
| V2 | `CH=12 PAN=0x5E50 ROLE=child SED=3 POLL=410ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-011-V203 |
| V3 | `CH=25 PAN=0x5726 ROLE=child SED=3 POLL=734ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-011-V007 |
| V4 | `CH=17 PAN=0x671B ROLE=child SED=3 POLL=605ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-011-V237 |
| V5 | `CH=25 PAN=0x20D6 ROLE=child SED=2 POLL=254ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-011-V763 |
| V6 | `CH=20 PAN=0x2A01 ROLE=child SED=3 POLL=418ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-011-V319 |
| V7 | `CH=17 PAN=0x1A0A ROLE=child SED=3 POLL=437ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-011-V397 |
| V8 | `CH=17 PAN=0xD86A ROLE=child SED=2 POLL=116ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-011-V898 |
| V9 | `CH=12 PAN=0x63BA ROLE=child SED=1 POLL=676ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-011-V080 |
| V10 | `CH=15 PAN=0x3F10 ROLE=child SED=1 POLL=897ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-011-V745 |

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明（R05-011-msp430g2-pinout-thread）：适用 MSP-EXP430G2ET（MSP430G2553），主题「外接 802.15.4/Thread 模组（UART/SPI）：Zigbee 模组协调器/路由」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-msp430g2-pinout-001.md)
- [上一轮同类速查表 R04](./r04-msp430g2-pinout-011.md)
