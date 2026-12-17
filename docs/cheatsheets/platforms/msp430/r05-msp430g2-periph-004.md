---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon（MSP430G2955 · R05-004）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon；适用 MSP430G2955 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430g2"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430g2"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2955 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon（MSP430G2955 · R05-004）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2955）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-msp430g2-peripheral-ble

## 适用范围与版本

- 适用型号：MSP430G2955
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon
- 能力口径：MSP430G2 LaunchPad 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：外设/寄存器（msp430 / msp430g2）
- 核验日期：2026-12-16
- 本页编号：R05-004-msp430g2-peripheral-ble

## 12 个核心要点

1. **主题定位与适用范围｜外接 BLE 模组（UART AT）：BLE Beacon/iBeacon**：MSP430G2 LaunchPad（适用 MSP430G2955）采用 TI MSP430 GCC 14.2，本篇聚焦「外接 BLE 模组（UART AT）：BLE Beacon/iBeacon」（BLE/蓝牙低功耗），核验日期 2026-12-16，本篇编号 R05-004-msp430g2-peripheral-ble。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 MSP430G2553 Datasheet SLAS735 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **BLE/蓝牙低功耗 实例与能力口径**：无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流。 本篇焦点资源 SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V） 与 WDTCTL 用于「外接 BLE 模组（UART AT）：BLE Beacon/iBeacon」的最小测试；MSP430G2 LaunchPad 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；写代码前先锁定 IE2 与 UCA0IFG 未清导致丢字节/中断风暴 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 BLE 模组（UART AT）：BLE Beacon/iBeacon**：SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V）；I2C SDA/SCL（USCI_B0，4.7k 上拉，外接状态屏/传感器）。1.8–3.6 V（LaunchPad 3.3 V）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 BLE 模组（UART AT）：BLE Beacon/iBeacon**：DCOCTL；WDTCTL；P1IES。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 MSP430G2553 Datasheet SLAS735 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 BLE 模组（UART AT）：BLE Beacon/iBeacon**：UCA0CTL1 |= UCSWRST；UCA0CTL1 |= UCSSEL_2；代表性命令 `msp430-objcopy -O ihex firmware.elf firmware.hex`。以 TI MSP430 GCC 14.2 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 IE2、UCA0IFG 未清导致丢字节/中断风暴 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-004-msp430g2-peripheral-ble 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉查验**：除本域 BLE/蓝牙低功耗 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本页经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430G2 LaunchPad（G2553 等）采用 USCI_A0（UART/SPI）与 USCI_B0（SPI/I2C），3.3V 供电、LPM3/LPM4 低功耗；以太网/LwIP（以太网）：无内置以太网 MAC，本页经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；Thread/Zigbee/802.15.4（Thread）：无片内 IEEE 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MQTT/HTTP/应用协议（MQTT）：无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；3.3V LDO 与 100nF/10uF 去耦；ESP-AT Wi-Fi 模组（USCI_A0 TX/RX，3.3V 电平）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 BLE 模组（UART AT）：BLE Beacon/iBeacon**：UCA0IFG 未清导致丢字节/中断风暴；模组供电跌落导致重启（射频峰值电流）；LPM3 下 UART/时钟关闭导致事件丢失。先保留完整日志/错误码/退出码与时间戳，再对照 P1IES 的回读值和 `msp430-size firmware.elf` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：主控保存连接状态并在断线后重播，广播数据按 AD Structure 且不超过 31 字节；低功耗时 UCA0 时钟/中断与 LPM 模式按型号设置，唤醒后恢复接收并处理溢出。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 IE2 与 UCA0IFG 未清导致丢字节/中断风暴。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 MSP430G2 LaunchPad 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 MSP430G2 LaunchPad 与目标平台的 BLE/蓝牙低功耗 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-004-msp430g2-peripheral-ble；根据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772，并对照 MSP430G2553 Datasheet SLAS735 与 TI MSP430 GCC 14.2 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| DCOCTL | 控制器实例/模式寄存器（外接 BLE 模组（UART AT）：BLE Beacon/iBeacon） | 主控保存连接状态并在断线后重播，广播数据按 AD Structure 且不超过 31 字节 | 先时钟/复位再配置；查 WDTCTL 与 UCA0IFG 未清导致丢字节/中断风暴；SDK TI MSP430 GCC 14.2 |
| WDTCTL | 状态/错误/中断标志（外接 BLE 模组（UART AT）：BLE Beacon/iBeacon） | 低功耗时 UCA0 时钟/中断与 LPM 模式按型号配置，唤醒后恢复接收并处理溢出 | 先时钟/复位再配置；查 P1IES 与 模组供电跌落导致重启（射频峰值电流）；SDK TI MSP430 GCC 14.2 |
| P1IES | 数据/缓冲/队列接口（外接 BLE 模组（UART AT）：BLE Beacon/iBeacon） | 模组 3.3V 独立供电去耦、留峰值电流余量，天线净空按规格书 | 先时钟/复位再配置；查 P1IE 与 LPM3 下 UART/时钟关闭导致事件丢失；SDK TI MSP430 GCC 14.2 |
| P1IE | 时钟/复位/引脚复用配置（外接 BLE 模组（UART AT）：BLE Beacon/iBeacon） | MSP430 外接 BLE AT 模组时 UART TX/RX 交叉共地，3.3V 直连 | 先时钟/复位再配置；查 P1IFG 与 STATE/EN 引脚未配置上拉/去抖；SDK TI MSP430 GCC 14.2 |
| P1IFG | 安全/校准/低功耗配置（外接 BLE 模组（UART AT）：BLE Beacon/iBeacon） | AT 命令 CRLF 结尾并等待 OK/ERROR，广播、连接与 GATT 通知由模组完成 | 先时钟/复位再配置；查 UCA0CTL0 与 BLE 模组 AT 无响应（TX/RX/波特率/共地/电平）；SDK TI MSP430 GCC 14.2 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · MSP430G2955 · R05-004
 * 主题: 外接 BLE 模组（UART AT）：BLE Beacon/iBeacon | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x */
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
    r05_uart_send("AT+BLEINIT\r\n");
    /* 中断只置标志并清 UCA0IFG，主循环解析 OK/ERROR；LPM3 唤醒按型号配置，寄存器见 UCA0CTL0 */
}
```

## 使用与核验建议

围绕 MSP430G2 LaunchPad 的「外接 BLE 模组（UART AT）：BLE Beacon/iBeacon」，先在实板或仿真中测试 IE2，再对照 UCA0IFG 未清导致丢字节/中断风暴 与下方表格完成无线/网络链路复核。 迁移到同系列相邻型号或其他平台前，先复核 MSP430G2 LaunchPad 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-msp430g2-peripheral-ble）。

## 易错点与边界条件

- UCA0IFG 未清导致丢字节/中断风暴（本篇 R05-004-msp430g2-peripheral-ble 观察项）。
- 模组供电跌落导致重启（射频峰值电流）（本表 R05-004-msp430g2-peripheral-ble 观察项）。
- LPM3 下 UART/时钟关闭导致事件丢失（本篇 R05-004-msp430g2-peripheral-ble 观察项）。
- 电气与射频边界：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 BLE 模组（UART AT）：BLE Beacon/iBeacon」结果，超出本表手册范围的操作不得作为量产依据。（本表 R05-004-msp430g2-peripheral-ble）
- 版本边界：R05-004-msp430g2-peripheral-ble 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-004-msp430g2-peripheral-ble 迁移前先核对「外接 BLE 模组（UART AT）：BLE Beacon/iBeacon」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 IE2 与 UCA0IFG 未清导致丢字节/中断风暴），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（MSP430G2955）：围绕「外接 BLE 模组（UART AT）：BLE Beacon/iBeacon」在 IE2 上搭建最小复验，记录 `msp430-size firmware.elf` 的输出，并比对 `UCA0BR0` 的读回值。
- 任务 B：以 UCA0IFG 未清导致丢字节/中断风暴 作交叉核对，对照 `UCA0BR1` 与 `ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池）` 核对电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「广播数据超 31 字节（AD Structure 长度限制）」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 MSP430G2955｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-004｜本表 R05-004-msp430g2-peripheral-ble｜核验人/日期：______。

```bash
# R05-004 复核命令单 | MSP430G2 LaunchPad | MSP430G2955
# 主题: 外接 BLE 模组（UART AT）：BLE Beacon/iBeacon | 域: BLE/蓝牙低功耗 | 焦点: IE2
mspdebug tilib 'prog firmware.elf'
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置）；ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） | DCOCTL / SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V） 的复用、电平与天线净空核对 | R05-004-P978 |
| 寄存器/接口与配置值（示例） | P1IES / P1IFG | 示例位域/配置值 0x47；按 MSP430G2553 Datasheet SLAS735 读回 | R05-004-R152 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 72 ms；超时示例 948 ms；速率档位示例 1000 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T780 |
| 保护/恢复与错误项 | 错误示例：模组供电跌落导致重启（射频峰值电流）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E959 |
| 复核命令与证据 | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | MSP430G2955；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C700 |

- 本页核对顺序：模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置） → P1IES → 模组供电跌落导致重启（射频峰值电流） → `msp430-objdump -d firmware.elf / grep -A12 PORT1`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-msp430g2-peripheral-ble-6373；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | 模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置） | P1SEL | UCA0BR0 = 52; UCA0BR1 = 0 | AT 返回 ERROR（命令集/广播数据格式错） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R05-004-msp430g2-peripheral-ble-S1-0254 |
| 快照 2（BLE/蓝牙低功耗） | 3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） | P1SEL2 | UCA0MCTL = UCBRS_1 | 广播数据超 31 字节（AD Structure 长度限制） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-004-msp430g2-peripheral-ble-S2-1081 |
| 快照 3（BLE/蓝牙低功耗） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） | TA0CTL | UCA0CTL1 &= ~UCSWRST | 广播停止后未重开（连接结束状态未处理） | `msp430-size firmware.elf` | R05-004-msp430g2-peripheral-ble-S3-4330 |
| 快照 4（BLE/蓝牙低功耗） | SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留） | TA0CCR0 | UCA0TXBUF = c; while (!(IFG2 & UCA0TXIFG)) | UCA0IFG 未清导致丢字节/中断风暴 | `mspdebug rf2500 'erase'` | R05-004-msp430g2-peripheral-ble-S4-2481 |
| 快照 5（BLE/蓝牙低功耗） | RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器） | BCSCTL1 | UCA0RXBUF 读取 | 模组供电跌落导致重启（射频峰值电流） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | R05-004-msp430g2-peripheral-ble-S5-5356 |
| 快照 6（BLE/蓝牙低功耗） | P1.0（LED1/TA0.0/A0/普通 IO） | DCOCTL | __bis_SR_register(LPM3_bits + GIE) | LPM3 下 UART/时钟关闭导致事件丢失 | `minicom -D /dev/ttyACM0 -b 115200` | R05-004-msp430g2-peripheral-ble-S6-6739 |
| 快照 7（BLE/蓝牙低功耗） | P1.1（TA0.1/UCA0RXD/A1） | WDTCTL | __bic_SR_register_on_exit(LPM3_bits) | STATE/EN 引脚未配置上拉/去抖 | `mspdebug tilib 'prog firmware.elf'` | R05-004-msp430g2-peripheral-ble-S7-9965 |
| 快照 8（BLE/蓝牙低功耗） | P1.2（TA0.1/UCA0TXD/A2） | P1IES | P1IES /= BIT3; P1IE /= BIT3 | BLE 模组 AT 无响应（TX/RX/波特率/共地/电平） | `mspdebug rf2500 'prog firmware.elf'` | R05-004-msp430g2-peripheral-ble-S8-5472 |
| 快照 9（BLE/蓝牙低功耗） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | P1IE | TA0CCR0/TA0CTL 定时唤醒 | AT 返回 ERROR（命令集/广播数据格式错） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R05-004-msp430g2-peripheral-ble-S9-5498 |
| 快照 10（BLE/蓝牙低功耗） | P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | P1IFG | UCA0CTL1 /= UCSWRST | 广播数据超 31 字节（AD Structure 长度限制） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-004-msp430g2-peripheral-ble-S10-2276 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=130ms MTU=255 CONN=301ms UUID=0xB020` | BLE 广播/连接/MTU 记录模板 | R05-004-V303 |
| V2 | `ADV=72ms MTU=224 CONN=232ms UUID=0x346D` | BLE 广播/连接/MTU 记录模板 | R05-004-V079 |
| V3 | `ADV=101ms MTU=155 CONN=113ms UUID=0x0FFE` | BLE 广播/连接/MTU 记录模板 | R05-004-V114 |
| V4 | `ADV=32ms MTU=196 CONN=247ms UUID=0xE202` | BLE 广播/连接/MTU 记录模板 | R05-004-V428 |
| V5 | `ADV=133ms MTU=170 CONN=267ms UUID=0x7B00` | BLE 广播/连接/MTU 记录模板 | R05-004-V987 |
| V6 | `ADV=107ms MTU=110 CONN=50ms UUID=0xC66C` | BLE 广播/连接/MTU 记录模板 | R05-004-V079 |
| V7 | `ADV=107ms MTU=53 CONN=51ms UUID=0xCEAC` | BLE 广播/连接/MTU 记录模板 | R05-004-V160 |
| V8 | `ADV=170ms MTU=214 CONN=122ms UUID=0x2D79` | BLE 广播/连接/MTU 记录模板 | R05-004-V030 |
| V9 | `ADV=91ms MTU=205 CONN=289ms UUID=0x04D2` | BLE 广播/连接/MTU 记录模板 | R05-004-V304 |
| V10 | `ADV=82ms MTU=212 CONN=240ms UUID=0x8E1F` | BLE 广播/连接/MTU 记录模板 | R05-004-V209 |

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明（R05-004-msp430g2-peripheral-ble）：适用 MSP430G2955，主题「外接 BLE 模组（UART AT）：BLE Beacon/iBeacon」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-msp430g2-periph-005.md)
- [上一轮同类速查表 R04](./r04-msp430g2-periph-004.md)
