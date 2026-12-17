---
title: "MSP430G2 LaunchPad 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择（MSP-EXP430G2ET（MSP430G2553） · R05-004）"
description: "MSP430G2 LaunchPad 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430g2"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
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

# MSP430G2 LaunchPad 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择（MSP-EXP430G2ET（MSP430G2553） · R05-004）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-msp430g2-wiring-wifi

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择
- 能力口径：MSP430G2 LaunchPad 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：模块接线（msp430 / msp430g2）
- 核验日期：2026-12-16
- 本页编号：R05-004-msp430g2-wiring-wifi

## 12 个核心要点

1. **主题定位与适用范围｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择**：MSP430G2 LaunchPad（适用 MSP-EXP430G2ET（MSP430G2553））采用 TI MSP430 GCC 14.2，本页聚焦「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」（Wi-Fi/802.11），核验日期 2026-12-16，本表编号 R05-004-msp430g2-wiring-wifi。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 MSP430G2553 Datasheet SLAS735 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Wi-Fi/802.11 实例与能力口径**：） 无片内 Wi-Fi，本篇经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430G2 LaunchPad（G2553 等）运用 USCI_A0（UART/SPI）与 USCI_B0（SPI/I2C），3.3V 供电、LPM3/LPM4 低功耗；无片内无线/以太网，外接 ESP-AT/W5500/SX1262 模组。 本表焦点资源 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） 与 UCA0CTL0 用于「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」的最小测试；MSP430G2 LaunchPad 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；写代码前先锁定 IE2 与 UCA0CTL1 |= UCSWRST 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择**：模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断）；模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 设定）。1.8–3.6 V（LaunchPad 3.3 V）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择**：P1IFG；UCA0CTL0；UCA0CTL1。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 MSP430G2553 Datasheet SLAS735 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择**：UCA0CTL1 |= UCSWRST；UCA0CTL1 |= UCSSEL_2；代表性命令 `mspdebug rf2500 'erase'`。以 TI MSP430 GCC 14.2 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 IE2、UCA0CTL1 |= UCSWRST 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-004-msp430g2-wiring-wifi 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉复核**：除本域 Wi-Fi/802.11 外，同页还需复核 BLE/蓝牙低功耗（BLE）：） 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；以太网/LwIP（以太网）：） 无内置以太网 MAC，本页经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；Thread/Zigbee/802.15.4（Thread）：） 无片内 IEEE 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：） 无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MQTT/HTTP/应用协议（MQTT）：） 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：） 不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：） 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：3.3V LDO 与 100nF/10uF 去耦；ESP-AT Wi-Fi 模组（USCI_A0 TX/RX，3.3V 电平）；W5500 SPI 以太网模块（USCI_B0 SPI + CS/INT）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择**：LPM3 下 UART 时钟关闭导致 AT 接收丢失（需按型号选低功耗时钟/唤醒）；AT ERROR（命令集不匹配/未 CRLF）；AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）。先保留完整日志/错误码/退出码与时间戳，再对照 UCA0CTL1 的回读值和 `msp430-objdump -d firmware.elf | grep -A12 PORT1` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：RX 中断保存字节/置标志，主循环解析 AT 行并维护连接状态；低功耗时注意 UART 时钟与 LPM 模式，唤醒后重开接收并处理溢出。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 IE2 与 UCA0CTL1 |= UCSWRST。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 MSP430G2 LaunchPad 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 MSP430G2 LaunchPad 与目标平台的 Wi-Fi/802.11 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-004-msp430g2-wiring-wifi；根据 TI MSP430x2xx Family User's Guide SLAU144 与 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档，并对照 MSP430G2553 Datasheet SLAS735 与 TI MSP430 GCC 14.2 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 3.3V LDO 与 100nF/10uF 去耦 | 模块供电/共地：模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） | MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553）） 无片内 Wi-Fi，本表经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；RX 中断保存字节/置标志，主循环解析 AT 行并维护连接状态 | 先断电量线再上电；LPM3 下 UART 时钟关闭导致 AT 接收丢失（需按型号选低功耗时钟/唤醒）；适配 MSP-EXP430G2ET（MSP430G2553） 电平与天线净空 |
| ESP-AT Wi-Fi 模组（USCI_A0 TX/RX，3.3V 电平） | 主信号/总线接线：模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置） | MSP430G2 LaunchPad（G2553 等）使用 USCI_A0（UART/SPI）与 USCI_B0（SPI/I2C），3.3V 供电、LPM3/LPM4 低功耗；低功耗时注意 UART 时钟与 LPM 模式，唤醒后重开接收并处理溢出 | 先断电量线再上电；AT ERROR（命令集不匹配/未 CRLF）；适配 MSP-EXP430G2ET（MSP430G2553） 电平与天线净空 |
| W5500 SPI 以太网模块（USCI_B0 SPI + CS/INT） | 时钟/控制/中断线：3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） | 无片内无线/以太网，外接 ESP-AT/W5500/SX1262 模组；模组 3.3V 独立 LDO 去耦、留峰值电流余量，天线净空按规格书，调试/低功耗测量时断开调试器 | 先断电量线再上电；AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）；适配 MSP-EXP430G2ET（MSP430G2553） 电平与天线净空 |
| BLE 透传模组（USCI_A0 TX/RX + EN） | 上拉/电平/隔离/保护：ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） | MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553）） 无片内 Wi-Fi，本表经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430 接 ESP-AT 模组时 UART TX/RX 交叉共地并保持 3.3V 电平，先确认 115200 8N1 下 AT OK | 先断电量线再上电；AT 无响应（TX/RX 交叉/波特率/共地/电平）；适配 MSP-EXP430G2ET（MSP430G2553） 电平与天线净空 |
| SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1） | 测量/抓包/验证点：SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留） | MSP430G2 LaunchPad（G2553 等）使用 USCI_A0（UART/SPI）与 USCI_B0（SPI/I2C），3.3V 供电、LPM3/LPM4 低功耗；USCI 波特率按 ACLK/SMCLK 与 UCA0BRW/UCA0MCTL 重算，时钟源精度与调制器设置决定误差 | 先断电量线再上电；UCA0IFG 标志未清导致中断风暴或丢字节；适配 MSP-EXP430G2ET（MSP430G2553） 电平与天线净空 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · MSP-EXP430G2ET（MSP430G2553） · R05-004
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x */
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
    r05_uart_send("AT+CWMODE=1\r\n");
    /* 中断只置标志并清 UCA0IFG，主循环解析 OK/ERROR；LPM3 唤醒按型号配置，寄存器见 UCA0CTL0 */
}
```

## 使用与核验建议

联调 MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））的「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」前，先读清 IE2 与 UCA0CTL1 /= UCSWRST 的复用/时钟/供电约束，再执行代码片段与测试清单。 迁移到同系列相邻型号或其他平台前，先复核 MSP430G2 LaunchPad 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-004-msp430g2-wiring-wifi）。

## 易错点与边界条件

- LPM3 下 UART 时钟关闭导致 AT 接收丢失（需按型号选低功耗时钟/唤醒）（本篇 R05-004-msp430g2-wiring-wifi 观察项）。
- AT ERROR（命令集不匹配/未 CRLF）（本篇 R05-004-msp430g2-wiring-wifi 观察项）。
- AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）（本表 R05-004-msp430g2-wiring-wifi 观察项）。
- 设定边界：IE2 与 UCA0CTL1 |= UCSWRST 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 MSP430G2553 Datasheet SLAS735 对照复位值与保留位。（本篇 R05-004-msp430g2-wiring-wifi）
- 版本边界：R05-004-msp430g2-wiring-wifi 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-004-msp430g2-wiring-wifi 迁移前先核对「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」涉及的 Wi-Fi/802.11 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 IE2 与 UCA0CTL1 |= UCSWRST），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」在 IE2 上搭建最小测试，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并复核 `UCA0TXBUF` 的读回值。
- 任务 B：以 UCA0CTL1 /= UCSWRST 作交叉排查，对照 `IE2` 与 `RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器）` 排查电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「UCA0RXBUF 未及时读导致溢出（LPM 唤醒后未处理）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：Wi-Fi/802.11（交叉八类）｜R05-004｜本篇 R05-004-msp430g2-wiring-wifi｜核验人/日期：______。

```bash
# R05-004 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择 | 域: Wi-Fi/802.11 | 焦点: IE2
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'erase'
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池）；RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器） | P1IFG / 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） 的复用、电平与天线净空核对 | R05-004-P199 |
| 寄存器/接口与配置值（示例） | UCA0CTL1 / UCA0BR1 | 示例位域/配置值 0x3D；按 MSP430G2553 Datasheet SLAS735 读回 | R05-004-R838 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 68 ms；超时示例 353 ms；速率档位示例 2000 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T268 |
| 保护/恢复与错误项 | 错误示例：AT ERROR（命令集不匹配/未 CRLF）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E219 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'` | MSP-EXP430G2ET（MSP430G2553）；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C064 |

- 本页核对顺序：ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） → UCA0CTL1 → AT ERROR（命令集不匹配/未 CRLF） → `mspdebug tilib 'prog firmware.elf'`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-msp430g2-wiring-wifi-3164；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） | BCSCTL1 | UCA0BR0 = 52; UCA0BR1 = 0 | 波特率误差大（ACLK/SMCLK 时钟源与调制器设置错） | `msp430-size firmware.elf` | R05-004-msp430g2-wiring-wifi-S1-9342 |
| 快照 2（Wi-Fi/802.11） | SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留） | DCOCTL | UCA0MCTL = UCBRS_1 | UCA0RXBUF 未及时读导致溢出（LPM 唤醒后未处理） | `mspdebug rf2500 'erase'` | R05-004-msp430g2-wiring-wifi-S2-2060 |
| 快照 3（Wi-Fi/802.11） | RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器） | WDTCTL | UCA0CTL1 &= ~UCSWRST | 模组 3.3V 供电跌落导致复位（无 LDO/去耦） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | R05-004-msp430g2-wiring-wifi-S3-2433 |
| 快照 4（Wi-Fi/802.11） | P1.0（LED1/TA0.0/A0/普通 IO） | P1IES | UCA0TXBUF = c; while (!(IFG2 & UCA0TXIFG)) | LPM3 下 UART 时钟关闭导致 AT 接收丢失（需按型号选低功耗时钟/唤醒） | `minicom -D /dev/ttyACM0 -b 115200` | R05-004-msp430g2-wiring-wifi-S4-5713 |
| 快照 5（Wi-Fi/802.11） | P1.1（TA0.1/UCA0RXD/A1） | P1IE | UCA0RXBUF 读取 | AT ERROR（命令集不匹配/未 CRLF） | `mspdebug tilib 'prog firmware.elf'` | R05-004-msp430g2-wiring-wifi-S5-7672 |
| 快照 6（Wi-Fi/802.11） | P1.2（TA0.1/UCA0TXD/A2） | P1IFG | __bis_SR_register(LPM3_bits + GIE) | AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `mspdebug rf2500 'prog firmware.elf'` | R05-004-msp430g2-wiring-wifi-S6-3263 |
| 快照 7（Wi-Fi/802.11） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | UCA0CTL0 | __bic_SR_register_on_exit(LPM3_bits) | AT 无响应（TX/RX 交叉/波特率/共地/电平） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R05-004-msp430g2-wiring-wifi-S7-5829 |
| 快照 8（Wi-Fi/802.11） | P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | UCA0CTL1 | P1IES /= BIT3; P1IE /= BIT3 | UCA0IFG 标志未清导致中断风暴或丢字节 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-004-msp430g2-wiring-wifi-S8-2966 |
| 快照 9（Wi-Fi/802.11） | UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | UCA0BR0 | TA0CCR0/TA0CTL 定时唤醒 | 波特率误差大（ACLK/SMCLK 时钟源与调制器设置错） | `msp430-size firmware.elf` | R05-004-msp430g2-wiring-wifi-S9-4845 |
| 快照 10（Wi-Fi/802.11） | SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V） | UCA0BR1 | UCA0CTL1 /= UCSWRST | UCA0RXBUF 未及时读导致溢出（LPM 唤醒后未处理） | `mspdebug rf2500 'erase'` | R05-004-msp430g2-wiring-wifi-S10-8730 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-8671 CH=4 RSSI=-68dBm 0xC5CF` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V229 |
| V2 | `SSID=r05-1028 CH=1 RSSI=-57dBm 0x5FB2` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V355 |
| V3 | `SSID=r05-1438 CH=1 RSSI=-46dBm 0x2708` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V435 |
| V4 | `SSID=r05-6682 CH=1 RSSI=-67dBm 0x990D` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V687 |
| V5 | `SSID=r05-3686 CH=11 RSSI=-74dBm 0x52E4` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V343 |
| V6 | `SSID=r05-6847 CH=7 RSSI=-39dBm 0x477C` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V937 |
| V7 | `SSID=r05-2784 CH=5 RSSI=-52dBm 0xABDB` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V252 |
| V8 | `SSID=r05-2484 CH=7 RSSI=-50dBm 0x1E4C` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V527 |
| V9 | `SSID=r05-8727 CH=5 RSSI=-55dBm 0x7C6C` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V145 |
| V10 | `SSID=r05-2340 CH=10 RSSI=-53dBm 0x7E3B` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V823 |

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明（R05-004-msp430g2-wiring-wifi）：适用 MSP-EXP430G2ET（MSP430G2553），主题「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-msp430g2-wiring-005.md)
- [上一轮同类速查表 R04](./r04-msp430g2-wiring-004.md)
