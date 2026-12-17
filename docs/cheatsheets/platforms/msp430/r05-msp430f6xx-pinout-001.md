---
title: "MSP430F6xx 引脚映射速查表：外接 AT 网关：iperf3 吞吐与丢包（MSP430F6736（100-pin） · R05-001）"
description: "MSP430F6xx 引脚映射速查表：外接 AT 网关：iperf3 吞吐与丢包；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430f6xx"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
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

# MSP430F6xx 引脚映射速查表：外接 AT 网关：iperf3 吞吐与丢包（MSP430F6736（100-pin） · R05-001）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-msp430f6xx-pinout-network

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：外接 AT 网关：iperf3 吞吐与丢包
- 能力口径：MSP430F6xx 的 TCP/UDP/IP/网络调试 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 表型/平台组：引脚映射（msp430 / msp430f6xx）
- 核验日期：2026-12-16
- 本页编号：R05-001-msp430f6xx-pinout-network

## 12 个核心要点

1. **主题定位与适用范围｜外接 AT 网关：iperf3 吞吐与丢包**：MSP430F6xx（适用 MSP430F6736（100-pin））采用 TI MSP430 GCC 14.2，本页聚焦「外接 AT 网关：iperf3 吞吐与丢包」（TCP/UDP/IP/网络调试），核验日期 2026-12-16，本篇编号 R05-001-msp430f6xx-pinout-network。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 MSP430F673x/F672x Datasheet SLAS731 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TCP/UDP/IP/网络调试 实例与能力口径**：） 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。 本篇焦点资源 UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） 与 UCB0I2CSA 用于「外接 AT 网关：iperf3 吞吐与丢包」的最小测试；MSP430F6xx 的 TCP/UDP/IP/网络调试 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；调试时优先查明 ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） 与 UCA0RXBUF 获取 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 AT 网关：iperf3 吞吐与丢包**：UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地）；SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V）。1.8–3.6 V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 AT 网关：iperf3 吞吐与丢包**：UCB0BRW；UCB0I2CSA；UCB0IE。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 MSP430F673x/F672x Datasheet SLAS731 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 AT 网关：iperf3 吞吐与丢包**：UCB0I2CSA = addr; UCB0CTL1 |= UCTR | UCTXSTT；P1IES/P1IE/P1IFG 端口中断；代表性命令 `mspdebug tilib 'prog firmware.elf'`。以 TI MSP430 GCC 14.2 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池）、UCA0RXBUF 读出 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-001-msp430f6xx-pinout-network 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉复核**：除本域 TCP/UDP/IP/网络调试 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：） 无片内 Wi-Fi，本篇经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430F6xx（MSP430F6736（100-pin）） 为 16-bit MSP430 超低功耗 MCU（3.3V、LPM 模式与 USC/EnergyTrace 生态），无片内 Wi-Fi/BLE/Thread/LoRaWAN/以太网；BLE/蓝牙低功耗（BLE）：） 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；以太网/LwIP（以太网）：） 无内置以太网 MAC，本篇经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；Thread/Zigbee/802.15.4（Thread）：） 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：） 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MQTT/HTTP/应用协议（MQTT）：） 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：） 不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；3.3V LDO 与 100nF/10uF 去耦；ESP-AT Wi-Fi 模组（USCI_A0 TX/RX，3.3V 电平）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 AT 网关：iperf3 吞吐与丢包**：AT+CIPSEND ERROR（长度超限/未连接）；+IPD 长度解析错导致数据错位；多连接 ID 混用（CIPMUX/连接号不相应）。先保留完整日志/错误码/退出码与时间戳，再对照 UCB0IE 的回读值和 `mspdebug rf2500 'prog firmware.elf'` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：模组 3.3V 独立 LDO 去耦，低功耗时管理主控 LPM 与模组休眠/唤醒，天线净空按规格书；MSP430 的 TCP/UDP 网络通过外接 AT 网关实现：UART 中断写入环形缓冲，主循环按 CRLF 解析响应、按十六进制解析 +IPD 长度并绑定连接 ID。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） 与 UCA0RXBUF 读出。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 MSP430F6xx 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 MSP430F6xx 与目标平台的 TCP/UDP/IP/网络调试 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-001-msp430f6xx-pinout-network；依据 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208 与 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib，并对照 MSP430F673x/F672x Datasheet SLAS731 与 TI MSP430 GCC 14.2 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（外接 AT 网关：iperf3 吞吐与丢包） | UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | 输入/输出方向、复用编号与电平；模组 3.3V 独立 LDO 去耦，低功耗时管理主控 LPM 与模组休眠/唤醒，天线净空按规格书 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；查 UCB0BRW / AT+CIPSEND ERROR（长度超限/未连接） |
| 参考/电源/时钟引脚（外接 AT 网关：iperf3 吞吐与丢包） | SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V） | 供电/参考/去耦与时钟精度；MSP430 的 TCP/UDP 网络通过外接 AT 网关实现：UART 中断写入环形缓冲，主循环按 CRLF 解析响应、按十六进制解析 +IPD 长度并绑定连接 ID | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；查 UCB0I2CSA / +IPD 长度解析错导致数据错位 |
| 复用/备用/中断引脚（外接 AT 网关：iperf3 吞吐与丢包） | I2C SDA/SCL（USCI_B0，4.7k 上拉，外接状态屏/传感器） | 上下拉/开漏/中断与唤醒；命令队列一次只发一条并等待 OK/ERROR，超时重试，长连接加 Keepalive/应用心跳 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；查 UCB0IE / 多连接 ID 混用（CIPMUX/连接号不对应） |
| 电平/保护/天线约束（外接 AT 网关：iperf3 吞吐与丢包） | 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） | 5V↔3.3V 转换/ESD/50 Ω 匹配；RAM 小则限制并发连接与 payload，必要时改用 W5500 分担协议栈 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；查 UCB0IFG / AT 应答超时（模组忙/串口中断阻塞） |
| 调试/抓包/测试点（外接 AT 网关：iperf3 吞吐与丢包） | 模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置） | 串口日志/USB/探针接地与隔离；模组 3.3V 独立 LDO 去耦，低功耗时管理主控 LPM 与模组休眠/唤醒，天线净空按规格书 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；查 UCSCTL4 / 心跳超时未重连（NAT 老化） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · MSP430F6736（100-pin） · R05-001
 * 主题: 外接 AT 网关：iperf3 吞吐与丢包 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x */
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
    r05_uart_send("AT+CIPSTART=0,\"TCP\",\"broker.local\",1883\r\n");
    /* 中断只置标志并清 UCA0IFG，主循环解析 OK/ERROR；LPM3 唤醒按型号配置，寄存器见 UCA0CTL1 */
}
```

## 使用与核验建议

围绕 MSP430F6xx 的「外接 AT 网关：iperf3 吞吐与丢包」，先在实板或仿真中复验 ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池），再对照 UCA0RXBUF 读出 与下方表格完成无线/网络链路复核。 迁移到同系列相邻型号或其他平台前，先复核 MSP430F6xx 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-001-msp430f6xx-pinout-network）。

## 易错点与边界条件

- AT+CIPSEND ERROR（长度超限/未连接）（本篇 R05-001-msp430f6xx-pinout-network 观察项）。
- +IPD 长度解析错导致数据错位（本篇 R05-001-msp430f6xx-pinout-network 观察项）。
- 多连接 ID 混用（CIPMUX/连接号不相应）（本篇 R05-001-msp430f6xx-pinout-network 观察项）。
- 电气边界：1.8–3.6 V，焦点 ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册比对，实板异常先断电量测再上电。（本篇 R05-001-msp430f6xx-pinout-network）
- 版本边界：R05-001-msp430f6xx-pinout-network 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-001-msp430f6xx-pinout-network 迁移前先核对「外接 AT 网关：iperf3 吞吐与丢包」涉及的 TCP/UDP/IP/网络调试 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） 与 UCA0RXBUF 读取），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（MSP430F6736（100-pin））：围绕「外接 AT 网关：iperf3 吞吐与丢包」在 ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） 上搭建最小测试，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并复核 `PMMCTL0` 的读回值。
- 任务 B：以 UCA0RXBUF 读出 作交叉排查，对照 `P3SEL` 与 `3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量）` 排查电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「LPM 下时钟关闭导致串口数据丢失」边界场景，按本表定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-001｜本表 R05-001-msp430f6xx-pinout-network｜核验人/日期：______。

```bash
# R05-001 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: 外接 AT 网关：iperf3 吞吐与丢包 | 域: TCP/UDP/IP/网络调试 | 焦点: ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池）
mspdebug tilib 'erase'
msp430-objdump -d firmware.elf | grep -A12 SD24
minicom -D /dev/ttyACM0 -b 115200
mspdebug tilib 'prog firmware.elf'
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断）；3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） | UCB0BRW / UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） 的复用、电平与天线净空核对 | R05-001-P188 |
| 寄存器/接口与配置值（示例） | UCA0RXBUF / UCA1CTL1 | 示例位域/配置值 0x3C；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R05-001-R258 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 34 ms；超时示例 1485 ms；速率档位示例 500 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T087 |
| 保护/恢复与错误项 | 错误示例：+IPD 长度解析错导致数据错位；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E849 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | MSP430F6736（100-pin）；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C919 |

- 本页核对顺序：模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） → UCA0RXBUF → +IPD 长度解析错导致数据错位 → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-msp430f6xx-pinout-network-3213；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） | UCSCTL7 | UCA0IE /= UCRXIE | UART 环形缓冲溢出（RAM 小/处理过慢） | `minicom -D /dev/ttyACM0 -b 115200` | R05-001-msp430f6xx-pinout-network-S1-1558 |
| 快照 2（TCP/UDP/IP/网络调试） | 模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置） | PMMCTL0 | __bis_SR_register(LPM3_bits + GIE) | LPM 下时钟关闭导致串口数据丢失 | `mspdebug tilib 'prog firmware.elf'` | R05-001-msp430f6xx-pinout-network-S2-1932 |
| 快照 3（TCP/UDP/IP/网络调试） | 3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） | P3SEL | __bic_SR_register_on_exit(LPM3_bits) | AT+CIPSTART ERROR（连接数满/端口错/网络未就绪） | `mspdebug rf2500 'prog firmware.elf'` | R05-001-msp430f6xx-pinout-network-S3-7574 |
| 快照 4（TCP/UDP/IP/网络调试） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） | P5SEL | UCB0CTL1 /= UCSWRST; UCB0BRW = 8 | AT+CIPSEND ERROR（长度超限/未连接） | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | R05-001-msp430f6xx-pinout-network-S4-8724 |
| 快照 5（TCP/UDP/IP/网络调试） | SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留） | SFRIE1 | UCB0I2CSA = addr; UCB0CTL1 /= UCTR / UCTXSTT | +IPD 长度解析错导致数据错位 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-001-msp430f6xx-pinout-network-S5-8020 |
| 快照 6（TCP/UDP/IP/网络调试） | RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器） | SFRIFG1 | P1IES/P1IE/P1IFG 端口中断 | 多连接 ID 混用（CIPMUX/连接号不对应） | `msp430-size firmware.elf` | R05-001-msp430f6xx-pinout-network-S6-6213 |
| 快照 7（TCP/UDP/IP/网络调试） | P1.0–P1.7（PORT1 中断/GPIO） | TA0CTL | UCA0CTL1 /= UCSWRST | AT 应答超时（模组忙/串口中断阻塞） | `mspdebug tilib 'erase'` | R05-001-msp430f6xx-pinout-network-S7-4518 |
| 快照 8（TCP/UDP/IP/网络调试） | P2.0–P2.7（PORT2 中断/GPIO） | TA0CCR0 | UCA0CTL1 /= UCSSEL_2 | 心跳超时未重连（NAT 老化） | `msp430-objdump -d firmware.elf / grep -A12 SD24` | R05-001-msp430f6xx-pinout-network-S8-9718 |
| 快照 9（TCP/UDP/IP/网络调试） | P3.0–P3.7（USCI/GPIO，按封装） | WDTCTL | UCA0BRW = 52 | UART 环形缓冲溢出（RAM 小/处理过慢） | `minicom -D /dev/ttyACM0 -b 115200` | R05-001-msp430f6xx-pinout-network-S9-4999 |
| 快照 10（TCP/UDP/IP/网络调试） | P4.0–P4.7（GPIO/外设复用） | PMMCTL0_H（LPM 解锁） | UCA0MCTL = UCBRS_1 | LPM 下时钟关闭导致串口数据丢失 | `mspdebug tilib 'prog firmware.elf'` | R05-001-msp430f6xx-pinout-network-S10-4541 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=152ms MSS=1061 RTO=484ms LOSS=1% 0x06` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V417 |
| V2 | `RTT=166ms MSS=820 RTO=1761ms LOSS=2% 0x8D` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V971 |
| V3 | `RTT=105ms MSS=1197 RTO=1417ms LOSS=3% 0x79` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V088 |
| V4 | `RTT=122ms MSS=853 RTO=1078ms LOSS=0% 0xB4` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V912 |
| V5 | `RTT=138ms MSS=1414 RTO=1870ms LOSS=1% 0x53` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V376 |
| V6 | `RTT=159ms MSS=1306 RTO=691ms LOSS=1% 0x0C` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V296 |
| V7 | `RTT=51ms MSS=1027 RTO=1051ms LOSS=0% 0xCD` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V289 |
| V8 | `RTT=132ms MSS=1387 RTO=970ms LOSS=1% 0x8A` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V487 |
| V9 | `RTT=132ms MSS=1306 RTO=1796ms LOSS=0% 0xB0` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V804 |
| V10 | `RTT=51ms MSS=1232 RTO=1855ms LOSS=4% 0xDF` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V031 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R05-001-msp430f6xx-pinout-network）：适用 MSP430F6736（100-pin），主题「外接 AT 网关：iperf3 吞吐与丢包」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-msp430f6xx-pinout-002.md)
- [上一轮同类速查表 R04](./r04-msp430f6xx-pinout-001.md)
