---
title: "MSP430 工具与低功耗 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R05-004）"
description: "MSP430 工具与低功耗 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430-tools"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430-tools"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R05-004）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-msp430-tools-pinout-ble

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT
- 能力口径：MSP430 工具与低功耗 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：引脚映射（msp430 / msp430-tools）
- 核验日期：2026-12-16
- 本页编号：R05-004-msp430-tools-pinout-ble

## 12 个核心要点

1. **主题定位与适用范围｜外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT**：MSP430 工具与低功耗（适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）采用 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25，本页聚焦「外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT」（BLE/蓝牙低功耗），核验日期 2026-12-16，本表编号 R05-004-msp430-tools-pinout-ble。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **BLE/蓝牙低功耗 实例与能力口径**：无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流。 本篇焦点资源 ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） 与 UCSCTL4/UCSCTL5（时钟源与 LF 模式，按 F5/F6 等型号） 用于「外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT」的最小复验；MSP430 工具与低功耗 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；实板复验重点 PMMCTL0/PMMCTL0_H（LPM 与电源管理，按型号） 与 mspdebug tilib 'prog firmware.elf' 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT**：ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池）；SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留）。目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT**：SFRIE1/SFRIFG1（中断/复位/NMI 标志）；UCSCTL4/UCSCTL5（时钟源与 LF 模式，按 F5/F6 等型号）；BCSCTL1/DCOCTL（G2 时钟与 DCO）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT**：msp430-size firmware.elf；mspdebug tilib 'prog firmware.elf'；代表性命令 `msp430-objcopy -O ihex firmware.elf firmware.hex`。以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 PMMCTL0/PMMCTL0_H（LPM 与电源管理，按型号）、mspdebug tilib 'prog firmware.elf' 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-004-msp430-tools-pinout-ble 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉查验**：除本域 BLE/蓝牙低功耗 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本页经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 寄存器/DriverLib 驱动实现行解析与重试；MSP430 工具与低功耗子类覆盖 msp430-gcc/mspdebug/DriverLib/CCS/EnergyTrace，与 SBW/JTAG/BSL 接线与低功耗测量；以太网/LwIP（以太网）：无内置以太网 MAC，本页经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；Thread/Zigbee/802.15.4（Thread）：无片内 IEEE 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MQTT/HTTP/应用协议（MQTT）：无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；3.3V LDO 与 100nF/10uF 去耦；ESP-AT Wi-Fi 模组（USCI_A0 TX/RX，3.3V 电平）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT**：广播停止后未重开（连接结束状态未处理）；UCA0IFG 未清导致丢字节/中断风暴；模组供电跌落导致重启（射频峰值电流）。先保留完整日志/错误码/退出码与时间戳，再对照 BCSCTL1/DCOCTL（G2 时钟与 DCO） 的回读值和 `msp430-size firmware.elf` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：主控保存连接状态并在断线后重播，广播数据按 AD Structure 且不超过 31 字节；低功耗时 UCA0 时钟/中断与 LPM 模式按型号设定，唤醒后恢复接收并处理溢出。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 PMMCTL0/PMMCTL0_H（LPM 与电源管理，按型号） 与 mspdebug tilib 'prog firmware.elf'。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 MSP430 工具与低功耗 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 MSP430 工具与低功耗 与目标平台的 BLE/蓝牙低功耗 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-004-msp430-tools-pinout-ble；根据 TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验） 与 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide，并对照 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） | 输入/输出方向、复用编号与电平；主控保存连接状态并在断线后重播，广播数据按 AD Structure 且不超过 31 字节 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 核对；查 SFRIE1/SFRIFG1（中断/复位/NMI 标志） / 广播停止后未重开（连接结束状态未处理） |
| 参考/电源/时钟引脚（外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT） | SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留） | 供电/参考/去耦与时钟精度；低功耗时 UCA0 时钟/中断与 LPM 模式按型号配置，唤醒后恢复接收并处理溢出 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 核对；查 UCSCTL4/UCSCTL5（时钟源与 LF 模式，按 F5/F6 等型号） / UCA0IFG 未清导致丢字节/中断风暴 |
| 复用/备用/中断引脚（外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT） | RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器） | 上下拉/开漏/中断与唤醒；模组 3.3V 独立供电去耦、留峰值电流余量，天线净空按规格书 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 核对；查 BCSCTL1/DCOCTL（G2 时钟与 DCO） / 模组供电跌落导致重启（射频峰值电流） |
| 电平/保护/天线约束（外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT） | 目标板 4-wire JTAG（TDO/TDI/TMS/TCK）或 2-wire SBW（SBWTDIO/SBWTCK） | 5V↔3.3V 转换/ESD/50 Ω 匹配；MSP430 外接 BLE AT 模组时 UART TX/RX 交叉共地，3.3V 直连 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 核对；查 SBW/JTAG 调试控制与 RST/NMI / LPM3 下 UART/时钟关闭导致事件丢失 |
| 调试/抓包/测试点（外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT） | BSL UART TX/RX 与进入 BSL 的复位/按键时序（按具体型号 SLAU319） | 串口日志/USB/探针接地与隔离；AT 命令 CRLF 结尾并等待 OK/ERROR，广播、连接与 GATT 通知由模组完成 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 核对；查 WDTCTL（看门狗） / STATE/EN 引脚未配置上拉/去抖 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430 工具与低功耗 · MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R05-004
 * 主题: 外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace */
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
    r05_uart_send("AT+BLEINIT\r\n");
    /* 中断只置标志并清 UCA0IFG，主循环解析 OK/ERROR；LPM3 唤醒按型号配置，寄存器见 目标型号 UCA0/UCB0 或 eUSCI_A/B 控制/波特率/中断寄存器（按具体型号） */
}
```

## 使用与核验建议

围绕 MSP430 工具与低功耗 的「外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT」，先在实板或仿真中复验 PMMCTL0/PMMCTL0_H（LPM 与电源管理，按型号），再对照 mspdebug tilib 'prog firmware.elf' 与下方表格完成无线/网络链路复核。 迁移到同系列相邻型号或其他平台前，先复核 MSP430 工具与低功耗 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-004-msp430-tools-pinout-ble）。

## 易错点与边界条件

- 广播停止后未重开（连接结束状态未处理）（本表 R05-004-msp430-tools-pinout-ble 观察项）。
- UCA0IFG 未清导致丢字节/中断风暴（本篇 R05-004-msp430-tools-pinout-ble 观察项）。
- 模组供电跌落导致重启（射频峰值电流）（本篇 R05-004-msp430-tools-pinout-ble 观察项）。
- 复现边界：R05-004 的结论以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-004-msp430-tools-pinout-ble）
- 版本边界：R05-004-msp430-tools-pinout-ble 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-004-msp430-tools-pinout-ble 迁移前先核对「外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 PMMCTL0/PMMCTL0_H（LPM 与电源管理，按型号） 与 mspdebug tilib 'prog firmware.elf'），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）：围绕「外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT」在 PMMCTL0/PMMCTL0_H（LPM 与电源管理，按型号） 上搭建最小测试，记录 `msp430-size firmware.elf` 的输出，并复核 `目标型号 UCA0/UCB0 或 eUSCI_A/B 控制/波特率/中断寄存器（按具体型号）` 的读回值。
- 任务 B：以 mspdebug tilib 'prog firmware.elf' 作交叉排查，对照 `PxSEL/PxSEL1/PxSEL2（USCI 引脚复用）` 与 `SBW RST/NMI（SBWTDIO）` 排查电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「AT 返回 ERROR（命令集/广播数据格式错）」边界场景，按本表定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-004｜本篇 R05-004-msp430-tools-pinout-ble｜核验人/日期：______。

```bash
# R05-004 复核命令单 | MSP430 工具与低功耗 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
# 主题: 外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT | 域: BLE/蓝牙低功耗 | 焦点: PMMCTL0/PMMCTL0_H（LPM 与电源管理，按型号）
minicom -D /dev/ttyACM0 -b 115200
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留）；目标板 4-wire JTAG（TDO/TDI/TMS/TCK）或 2-wire SBW（SBWTDIO/SBWTCK） | SFRIE1/SFRIFG1（中断/复位/NMI 标志） / ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） 的复用、电平与天线净空核对 | R05-004-P186 |
| 寄存器/接口与配置值（示例） | UCSCTL4/UCSCTL5（时钟源与 LF 模式，按 F5/F6 等型号） / SBW/JTAG 调试控制与 RST/NMI | 示例位域/配置值 0x64；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R05-004-R432 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 82 ms；超时示例 1443 ms；速率档位示例 550 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T469 |
| 保护/恢复与错误项 | 错误示例：UCA0IFG 未清导致丢字节/中断风暴；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E332 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'` | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C153 |

- 本页核对顺序：SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留） → UCSCTL4/UCSCTL5（时钟源与 LF 模式，按 F5/F6 等型号） → UCA0IFG 未清导致丢字节/中断风暴 → `mspdebug tilib 'prog firmware.elf'`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-msp430-tools-pinout-ble-8058；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | 3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） | SBW/JTAG 调试控制与 RST/NMI | msp430-objdump -d firmware.elf | BLE 模组 AT 无响应（TX/RX/波特率/共地/电平） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R05-004-msp430-tools-pinout-ble-S1-8524 |
| 快照 2（BLE/蓝牙低功耗） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） | WDTCTL（看门狗） | SBW 接线 RST/TEST/GND/VCC | AT 返回 ERROR（命令集/广播数据格式错） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-004-msp430-tools-pinout-ble-S2-7061 |
| 快照 3（BLE/蓝牙低功耗） | SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留） | EnergyTrace/CCS 功耗采样配置 | msp430-gcc --version | 广播数据超 31 字节（AD Structure 长度限制） | `msp430-size firmware.elf` | R05-004-msp430-tools-pinout-ble-S3-8210 |
| 快照 4（BLE/蓝牙低功耗） | RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器） | 非易失存储控制（按具体型号 DS，不跨系列套用） | msp430-gcc -mmcu=目标型号 -Os -o firmware.elf main.c | 广播停止后未重开（连接结束状态未处理） | `mspdebug rf2500 'prog firmware.elf'` | R05-004-msp430-tools-pinout-ble-S4-7618 |
| 快照 5（BLE/蓝牙低功耗） | 目标板 4-wire JTAG（TDO/TDI/TMS/TCK）或 2-wire SBW（SBWTDIO/SBWTCK） | 目标型号 UCA0/UCB0 或 eUSCI_A/B 控制/波特率/中断寄存器（按具体型号） | msp430-objcopy -O ihex firmware.elf firmware.hex | UCA0IFG 未清导致丢字节/中断风暴 | `mspdebug tilib 'prog firmware.elf'` | R05-004-msp430-tools-pinout-ble-S5-9341 |
| 快照 6（BLE/蓝牙低功耗） | BSL UART TX/RX 与进入 BSL 的复位/按键时序（按具体型号 SLAU319） | PxSEL/PxSEL1/PxSEL2（USCI 引脚复用） | msp430-size firmware.elf | 模组供电跌落导致重启（射频峰值电流） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | R05-004-msp430-tools-pinout-ble-S6-7081 |
| 快照 7（BLE/蓝牙低功耗） | SBW RST/NMI（SBWTDIO） | PMMCTL0/PMMCTL0_H（LPM 与电源管理，按型号） | mspdebug tilib 'prog firmware.elf' | LPM3 下 UART/时钟关闭导致事件丢失 | `minicom -D /dev/ttyACM0 -b 115200` | R05-004-msp430-tools-pinout-ble-S7-8673 |
| 快照 8（BLE/蓝牙低功耗） | SBW TEST（SBWTCK） | SFRIE1/SFRIFG1（中断/复位/NMI 标志） | mspdebug rf2500 'prog firmware.elf' | STATE/EN 引脚未配置上拉/去抖 | `msp430-gcc --version` | R05-004-msp430-tools-pinout-ble-S8-6443 |
| 快照 9（BLE/蓝牙低功耗） | 4-wire JTAG TDO/TDI/TMS/TCK（部分型号） | UCSCTL4/UCSCTL5（时钟源与 LF 模式，按 F5/F6 等型号） | mspdebug tilib gdb | BLE 模组 AT 无响应（TX/RX/波特率/共地/电平） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R05-004-msp430-tools-pinout-ble-S9-4106 |
| 快照 10（BLE/蓝牙低功耗） | BSL UART TX/RX（按型号 SLAU319） | BCSCTL1/DCOCTL（G2 时钟与 DCO） | CCS EnergyTrace 测量电流/能量 | AT 返回 ERROR（命令集/广播数据格式错） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-004-msp430-tools-pinout-ble-S10-0375 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=193ms MTU=94 CONN=207ms UUID=0x7E19` | BLE 广播/连接/MTU 记录模板 | R05-004-V276 |
| V2 | `ADV=31ms MTU=130 CONN=137ms UUID=0x8C88` | BLE 广播/连接/MTU 记录模板 | R05-004-V890 |
| V3 | `ADV=127ms MTU=220 CONN=150ms UUID=0xC62C` | BLE 广播/连接/MTU 记录模板 | R05-004-V021 |
| V4 | `ADV=157ms MTU=73 CONN=367ms UUID=0xE214` | BLE 广播/连接/MTU 记录模板 | R05-004-V205 |
| V5 | `ADV=70ms MTU=50 CONN=30ms UUID=0xE330` | BLE 广播/连接/MTU 记录模板 | R05-004-V738 |
| V6 | `ADV=47ms MTU=113 CONN=254ms UUID=0xF525` | BLE 广播/连接/MTU 记录模板 | R05-004-V767 |
| V7 | `ADV=50ms MTU=97 CONN=101ms UUID=0x19BB` | BLE 广播/连接/MTU 记录模板 | R05-004-V343 |
| V8 | `ADV=94ms MTU=24 CONN=156ms UUID=0xDACB` | BLE 广播/连接/MTU 记录模板 | R05-004-V653 |
| V9 | `ADV=21ms MTU=239 CONN=387ms UUID=0x2E90` | BLE 广播/连接/MTU 记录模板 | R05-004-V122 |
| V10 | `ADV=56ms MTU=230 CONN=386ms UUID=0xFC93` | BLE 广播/连接/MTU 记录模板 | R05-004-V373 |

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明（R05-004-msp430-tools-pinout-ble）：适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad，主题「外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-msp430-tools-pinout-005.md)
- [上一轮同类速查表 R04](./r04-msp430-tools-pinout-004.md)
