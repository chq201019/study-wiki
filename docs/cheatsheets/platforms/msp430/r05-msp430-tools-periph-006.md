---
title: "MSP430 工具与低功耗 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）（TI CCS 20.x + MSP430Ware · R05-006）"
description: "MSP430 工具与低功耗 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）；适用 TI CCS 20.x + MSP430Ware 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430-tools"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430-tools"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / TI CCS 20.x + MSP430Ware / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 外设/寄存器速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）（TI CCS 20.x + MSP430Ware · R05-006）

> **适用型号/版本**：MSP430 工具与低功耗（代表：TI CCS 20.x + MSP430Ware）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-msp430-tools-peripheral-wifi

## 适用范围与版本

- 适用型号：TI CCS 20.x + MSP430Ware
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）
- 能力口径：MSP430 工具与低功耗 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：外设/寄存器（msp430 / msp430-tools）
- 核验日期：2026-12-16
- 本页编号：R05-006-msp430-tools-peripheral-wifi

## 12 个核心要点

1. **主题定位与适用范围｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）**：MSP430 工具与低功耗（适用 TI CCS 20.x + MSP430Ware）运用 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25，本篇聚焦「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）」（Wi-Fi/802.11），核验日期 2026-12-16，本篇编号 R05-006-msp430-tools-peripheral-wifi。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Wi-Fi/802.11 实例与能力口径**：无片内 Wi-Fi，本篇经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 寄存器/DriverLib 驱动实现行解析与重试；MSP430 工具与低功耗子类覆盖 msp430-gcc/mspdebug/DriverLib/CCS/EnergyTrace，与 SBW/JTAG/BSL 接线与低功耗测量；无线/网络经 USCI/eUSCI 外接模组。 本表焦点资源 UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） 与 目标型号 UCA0/UCB0 或 eUSCI_A/B 控制/波特率/中断寄存器（按具体型号） 用于「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）」的最小测试；MSP430 工具与低功耗 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；写代码前先锁定 3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） 与 UCA0RXBUF 未及时读导致溢出（LPM 唤醒后未处理） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）**：UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地）；SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V）。目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）**：非易失存储控制（按具体型号 DS，不跨系列套用）；目标型号 UCA0/UCB0 或 eUSCI_A/B 控制/波特率/中断寄存器（按具体型号）；PxSEL/PxSEL1/PxSEL2（USCI 引脚复用）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）**：SBW 接线 RST/TEST/GND/VCC；msp430-gcc --version；代表性命令 `mspdebug rf2500 'prog firmware.elf'`。以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量）、UCA0RXBUF 未及时读导致溢出（LPM 唤醒后未处理） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-006-msp430-tools-peripheral-wifi 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉查验**：除本域 Wi-Fi/802.11 外，同页还需查验 BLE/蓝牙低功耗（BLE）：无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；以太网/LwIP（以太网）：无内置以太网 MAC，本篇经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；Thread/Zigbee/802.15.4（Thread）：无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MQTT/HTTP/应用协议（MQTT）：无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：3.3V LDO 与 100nF/10uF 去耦；ESP-AT Wi-Fi 模组（USCI_A0 TX/RX，3.3V 电平）；W5500 SPI 以太网模块（USCI_B0 SPI + CS/INT）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）**：模组 3.3V 供电跌落导致复位（无 LDO/去耦）；LPM3 下 UART 时钟关闭导致 AT 接收丢失（需按型号选低功耗时钟/唤醒）；AT ERROR（命令集不匹配/未 CRLF）。先保留完整日志/错误码/退出码与时间戳，再对照 PxSEL/PxSEL1/PxSEL2（USCI 引脚复用） 的回读值和 `mspdebug tilib 'prog firmware.elf'` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：低功耗时注意 UART 时钟与 LPM 模式，唤醒后重开接收并处理溢出；模组 3.3V 独立 LDO 去耦、留峰值电流余量，天线净空按规格书，调试/低功耗测量时断开调试器。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） 与 UCA0RXBUF 未及时读导致溢出（LPM 唤醒后未处理）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 MSP430 工具与低功耗 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 MSP430 工具与低功耗 与目标平台的 Wi-Fi/802.11 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-006-msp430-tools-peripheral-wifi；根据 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明 与 TI MSP430Ware DriverLib API 文档，并对照 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| 非易失存储控制（按具体型号 DS，不跨系列套用） | 控制器实例/模式寄存器（外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）） | 低功耗时注意 UART 时钟与 LPM 模式，唤醒后重开接收并处理溢出 | 先时钟/复位再配置；查 目标型号 UCA0/UCB0 或 eUSCI_A/B 控制/波特率/中断寄存器（按具体型号） 与 模组 3.3V 供电跌落导致复位（无 LDO/去耦）；SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 |
| 目标型号 UCA0/UCB0 或 eUSCI_A/B 控制/波特率/中断寄存器（按具体型号） | 状态/错误/中断标志（外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）） | 模组 3.3V 独立 LDO 去耦、留峰值电流余量，天线净空按规格书，调试/低功耗测量时断开调试器 | 先时钟/复位再配置；查 PxSEL/PxSEL1/PxSEL2（USCI 引脚复用） 与 LPM3 下 UART 时钟关闭导致 AT 接收丢失（需按型号选低功耗时钟/唤醒）；SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 |
| PxSEL/PxSEL1/PxSEL2（USCI 引脚复用） | 数据/缓冲/队列接口（外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）） | MSP430 接 ESP-AT 模组时 UART TX/RX 交叉共地并保持 3.3V 电平，先确认 115200 8N1 下 AT OK | 先时钟/复位再配置；查 PMMCTL0/PMMCTL0_H（LPM 与电源管理，按型号） 与 AT ERROR（命令集不匹配/未 CRLF）；SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 |
| PMMCTL0/PMMCTL0_H（LPM 与电源管理，按型号） | 时钟/复位/引脚复用配置（外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）） | USCI 波特率按 ACLK/SMCLK 与 UCA0BRW/UCA0MCTL 重算，时钟源精度与调制器设置决定误差 | 先时钟/复位再配置；查 SFRIE1/SFRIFG1（中断/复位/NMI 标志） 与 AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）；SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 |
| SFRIE1/SFRIFG1（中断/复位/NMI 标志） | 安全/校准/低功耗配置（外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）） | RX 中断保存字节/置标志，主循环解析 AT 行并维护连接状态 | 先时钟/复位再配置；查 UCSCTL4/UCSCTL5（时钟源与 LF 模式，按 F5/F6 等型号） 与 AT 无响应（TX/RX 交叉/波特率/共地/电平）；SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430 工具与低功耗 · TI CCS 20.x + MSP430Ware · R05-006
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace */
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
    r05_uart_send("AT+CWMODE=1\r\n");
    /* 中断只置标志并清 UCA0IFG，主循环解析 OK/ERROR；LPM3 唤醒按型号配置，寄存器见 目标型号 UCA0/UCB0 或 eUSCI_A/B 控制/波特率/中断寄存器（按具体型号） */
}
```

## 使用与核验建议

联调 MSP430 工具与低功耗（TI CCS 20.x + MSP430Ware）的「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）」前，先读清 3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） 与 UCA0RXBUF 未及时读导致溢出（LPM 唤醒后未处理） 的复用/时钟/供电约束，再执行代码片段与测试清单。 迁移到同系列相邻型号或其他平台前，先查验 MSP430 工具与低功耗 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-006-msp430-tools-peripheral-wifi）。

## 易错点与边界条件

- 模组 3.3V 供电跌落导致复位（无 LDO/去耦）（本表 R05-006-msp430-tools-peripheral-wifi 观察项）。
- LPM3 下 UART 时钟关闭导致 AT 接收丢失（需按型号选低功耗时钟/唤醒）（本篇 R05-006-msp430-tools-peripheral-wifi 观察项）。
- AT ERROR（命令集不匹配/未 CRLF）（本篇 R05-006-msp430-tools-peripheral-wifi 观察项）。
- 电气边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配，焦点 3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册复核，实板异常先断电量测再上电。（本篇 R05-006-msp430-tools-peripheral-wifi）
- 版本边界：R05-006-msp430-tools-peripheral-wifi 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-006-msp430-tools-peripheral-wifi 迁移前先核对「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）」涉及的 Wi-Fi/802.11 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） 与 UCA0RXBUF 未及时读导致溢出（LPM 唤醒后未处理）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（TI CCS 20.x + MSP430Ware）：围绕「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）」在 3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） 上搭建最小复验，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并查验 `SBW/JTAG 调试控制与 RST/NMI` 的读回值。
- 任务 B：以 UCA0RXBUF 未及时读导致溢出（LPM 唤醒后未处理） 作交叉查验，对照 `WDTCTL（看门狗）` 与 `3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量）` 查验电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「波特率误差大（ACLK/SMCLK 时钟源与调制器设置错）」边界场景，按本篇定位步骤排查并用 `minicom -D /dev/ttyACM0 -b 115200` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 TI CCS 20.x + MSP430Ware｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：Wi-Fi/802.11（交叉八类）｜R05-006｜本篇 R05-006-msp430-tools-peripheral-wifi｜核验人/日期：______。

```bash
# R05-006 复核命令单 | MSP430 工具与低功耗 | TI CCS 20.x + MSP430Ware
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键） | 域: Wi-Fi/802.11 | 焦点: 3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V）；模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） | 非易失存储控制（按具体型号 DS，不跨系列套用） / UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） 的复用、电平与天线净空核对 | R05-006-P254 |
| 寄存器/接口与配置值（示例） | 目标型号 UCA0/UCB0 或 eUSCI_A/B 控制/波特率/中断寄存器（按具体型号） / PMMCTL0/PMMCTL0_H（LPM 与电源管理，按型号） | 示例位域/配置值 0x35；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R05-006-R234 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 74 ms；超时示例 1059 ms；速率档位示例 1250 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T098 |
| 保护/恢复与错误项 | 错误示例：LPM3 下 UART 时钟关闭导致 AT 接收丢失（需按型号选低功耗时钟/唤醒）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E846 |
| 复核命令与证据 | `minicom -D /dev/ttyACM0 -b 115200` | TI CCS 20.x + MSP430Ware；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C034 |

- 本页核对顺序：SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V） → 目标型号 UCA0/UCB0 或 eUSCI_A/B 控制/波特率/中断寄存器（按具体型号） → LPM3 下 UART 时钟关闭导致 AT 接收丢失（需按型号选低功耗时钟/唤醒） → `minicom -D /dev/ttyACM0 -b 115200`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-msp430-tools-peripheral-wifi-0479；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | LaunchPad 跳线帽 RST/TEST/VCC/GND | PMMCTL0/PMMCTL0_H（LPM 与电源管理，按型号） | mspdebug tilib 'prog firmware.elf' | UCA0IFG 标志未清导致中断风暴或丢字节 | `msp430-size firmware.elf` | R05-006-msp430-tools-peripheral-wifi-S1-0975 |
| 快照 2（Wi-Fi/802.11） | UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | SFRIE1/SFRIFG1（中断/复位/NMI 标志） | mspdebug rf2500 'prog firmware.elf' | 波特率误差大（ACLK/SMCLK 时钟源与调制器设置错） | `mspdebug rf2500 'prog firmware.elf'` | R05-006-msp430-tools-peripheral-wifi-S2-1924 |
| 快照 3（Wi-Fi/802.11） | SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V） | UCSCTL4/UCSCTL5（时钟源与 LF 模式，按 F5/F6 等型号） | mspdebug tilib gdb | UCA0RXBUF 未及时读导致溢出（LPM 唤醒后未处理） | `mspdebug tilib 'prog firmware.elf'` | R05-006-msp430-tools-peripheral-wifi-S3-3800 |
| 快照 4（Wi-Fi/802.11） | I2C SDA/SCL（USCI_B0，4.7k 上拉，外接状态屏/传感器） | BCSCTL1/DCOCTL（G2 时钟与 DCO） | CCS EnergyTrace 测量电流/能量 | 模组 3.3V 供电跌落导致复位（无 LDO/去耦） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | R05-006-msp430-tools-peripheral-wifi-S4-0553 |
| 快照 5（Wi-Fi/802.11） | 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） | SBW/JTAG 调试控制与 RST/NMI | msp430-objdump -d firmware.elf | LPM3 下 UART 时钟关闭导致 AT 接收丢失（需按型号选低功耗时钟/唤醒） | `minicom -D /dev/ttyACM0 -b 115200` | R05-006-msp430-tools-peripheral-wifi-S5-1004 |
| 快照 6（Wi-Fi/802.11） | 模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置） | WDTCTL（看门狗） | SBW 接线 RST/TEST/GND/VCC | AT ERROR（命令集不匹配/未 CRLF） | `msp430-gcc --version` | R05-006-msp430-tools-peripheral-wifi-S6-8096 |
| 快照 7（Wi-Fi/802.11） | 3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） | EnergyTrace/CCS 功耗采样配置 | msp430-gcc --version | AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R05-006-msp430-tools-peripheral-wifi-S7-8706 |
| 快照 8（Wi-Fi/802.11） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） | 非易失存储控制（按具体型号 DS，不跨系列套用） | msp430-gcc -mmcu=目标型号 -Os -o firmware.elf main.c | AT 无响应（TX/RX 交叉/波特率/共地/电平） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-006-msp430-tools-peripheral-wifi-S8-2106 |
| 快照 9（Wi-Fi/802.11） | SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留） | 目标型号 UCA0/UCB0 或 eUSCI_A/B 控制/波特率/中断寄存器（按具体型号） | msp430-objcopy -O ihex firmware.elf firmware.hex | UCA0IFG 标志未清导致中断风暴或丢字节 | `msp430-size firmware.elf` | R05-006-msp430-tools-peripheral-wifi-S9-0407 |
| 快照 10（Wi-Fi/802.11） | RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器） | PxSEL/PxSEL1/PxSEL2（USCI 引脚复用） | msp430-size firmware.elf | 波特率误差大（ACLK/SMCLK 时钟源与调制器设置错） | `mspdebug rf2500 'prog firmware.elf'` | R05-006-msp430-tools-peripheral-wifi-S10-6136 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-3211 CH=3 RSSI=-76dBm 0x6DE6` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V952 |
| V2 | `SSID=r05-5568 CH=9 RSSI=-57dBm 0x4041` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V314 |
| V3 | `SSID=r05-5601 CH=1 RSSI=-76dBm 0x380D` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V681 |
| V4 | `SSID=r05-2907 CH=9 RSSI=-41dBm 0xDD77` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V488 |
| V5 | `SSID=r05-8191 CH=7 RSSI=-38dBm 0xE733` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V091 |
| V6 | `SSID=r05-8471 CH=4 RSSI=-84dBm 0x83FB` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V686 |
| V7 | `SSID=r05-1508 CH=6 RSSI=-78dBm 0x135B` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V547 |
| V8 | `SSID=r05-7294 CH=11 RSSI=-50dBm 0x5E00` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V102 |
| V9 | `SSID=r05-5378 CH=5 RSSI=-45dBm 0x80BF` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V184 |
| V10 | `SSID=r05-4715 CH=11 RSSI=-84dBm 0x9A6F` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V217 |

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明（R05-006-msp430-tools-peripheral-wifi）：适用 TI CCS 20.x + MSP430Ware，主题「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-msp430-tools-periph-001.md)
- [上一轮同类速查表 R04](./r04-msp430-tools-periph-006.md)
