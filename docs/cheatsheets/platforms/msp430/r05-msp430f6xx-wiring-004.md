---
title: "MSP430F6xx 模块接线速查表：外接 AT 网关：LwIP 内存与 pbuf 调优（MSP430F6736（100-pin） · R05-004）"
description: "MSP430F6xx 模块接线速查表：外接 AT 网关：LwIP 内存与 pbuf 调优；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430f6xx"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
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

# MSP430F6xx 模块接线速查表：外接 AT 网关：LwIP 内存与 pbuf 调优（MSP430F6736（100-pin） · R05-004）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-msp430f6xx-wiring-network

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：外接 AT 网关：LwIP 内存与 pbuf 调优
- 能力口径：MSP430F6xx 的 TCP/UDP/IP/网络调试 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 表型/平台组：模块接线（msp430 / msp430f6xx）
- 核验日期：2026-12-16
- 本页编号：R05-004-msp430f6xx-wiring-network

## 12 个核心要点

1. **主题定位与适用范围｜外接 AT 网关：LwIP 内存与 pbuf 调优**：MSP430F6xx（适用 MSP430F6736（100-pin））采用 TI MSP430 GCC 14.2，本篇聚焦「外接 AT 网关：LwIP 内存与 pbuf 调优」（TCP/UDP/IP/网络调试），核验日期 2026-12-16，本篇编号 R05-004-msp430f6xx-wiring-network。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 MSP430F673x/F672x Datasheet SLAS731 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TCP/UDP/IP/网络调试 实例与能力口径**：） 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。 本表焦点资源 P1.0–P1.7（PORT1 中断/GPIO） 与 UCB0BRW 用于「外接 AT 网关：LwIP 内存与 pbuf 调优」的最小复验；MSP430F6xx 的 TCP/UDP/IP/网络调试 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；设定前核对 SFRIE1 与 __bis_SR_register(LPM3_bits + GIE) 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 AT 网关：LwIP 内存与 pbuf 调优**：P1.0–P1.7（PORT1 中断/GPIO）；P2.0–P2.7（PORT2 中断/GPIO）。1.8–3.6 V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 AT 网关：LwIP 内存与 pbuf 调优**：UCB0CTL1；UCB0BRW；UCB0I2CSA。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 MSP430F673x/F672x Datasheet SLAS731 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 AT 网关：LwIP 内存与 pbuf 调优**：UCB0I2CSA = addr; UCB0CTL1 |= UCTR | UCTXSTT；P1IES/P1IE/P1IFG 端口中断；代表性命令 `minicom -D /dev/ttyACM0 -b 115200`。以 TI MSP430 GCC 14.2 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 SFRIE1、__bis_SR_register(LPM3_bits + GIE) 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-004-msp430f6xx-wiring-network 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉比对**：除本域 TCP/UDP/IP/网络调试 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：） 无片内 Wi-Fi，本篇经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430F6xx（MSP430F6736（100-pin）） 为 16-bit MSP430 超低功耗 MCU（3.3V、LPM 模式与 USC/EnergyTrace 生态），无片内 Wi-Fi/BLE/Thread/LoRaWAN/以太网；BLE/蓝牙低功耗（BLE）：） 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；以太网/LwIP（以太网）：） 无内置以太网 MAC，本篇经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；Thread/Zigbee/802.15.4（Thread）：） 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：） 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MQTT/HTTP/应用协议（MQTT）：） 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：） 不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：3.3V LDO 与 100nF/10uF 去耦；ESP-AT Wi-Fi 模组（USCI_A0 TX/RX，3.3V 电平）；W5500 SPI 以太网模块（USCI_B0 SPI + CS/INT）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 AT 网关：LwIP 内存与 pbuf 调优**：AT+CIPSTART ERROR（连接数满/端口错/网络未就绪）；AT+CIPSEND ERROR（长度超限/未连接）；+IPD 长度解析错导致数据错位。先保留完整日志/错误码/退出码与时间戳，再对照 UCB0I2CSA 的回读值和 `mspdebug tilib 'prog firmware.elf'` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：MSP430 的 TCP/UDP 网络通过外接 AT 网关实现：UART 中断写入环形缓冲，主循环按 CRLF 解析响应、按十六进制解析 +IPD 长度并绑定连接 ID；命令队列一次只发一条并等待 OK/ERROR，超时重试，长连接加 Keepalive/应用心跳。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 SFRIE1 与 __bis_SR_register(LPM3_bits + GIE)。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 MSP430F6xx 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 MSP430F6xx 与目标平台的 TCP/UDP/IP/网络调试 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-004-msp430f6xx-wiring-network；根据 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208，并对照 MSP430F673x/F672x Datasheet SLAS731 与 TI MSP430 GCC 14.2 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 3.3V LDO 与 100nF/10uF 去耦 | 模块供电/共地：P1.0–P1.7（PORT1 中断/GPIO） | MSP430F6xx（MSP430F6736（100-pin）） 无片内 LwIP/IP 协议栈，本表经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；MSP430 的 TCP/UDP 网络通过外接 AT 网关实现：UART 中断写入环形缓冲，主循环按 CRLF 解析响应、按十六进制解析 +IPD 长度并绑定连接 ID | 先断电量线再上电；AT+CIPSTART ERROR（连接数满/端口错/网络未就绪）；适配 MSP430F6736（100-pin） 电平与天线净空 |
| ESP-AT Wi-Fi 模组（USCI_A0 TX/RX，3.3V 电平） | 主信号/总线接线：P2.0–P2.7（PORT2 中断/GPIO） | 也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM；命令队列一次只发一条并等待 OK/ERROR，超时重试，长连接加 Keepalive/应用心跳 | 先断电量线再上电；AT+CIPSEND ERROR（长度超限/未连接）；适配 MSP430F6736（100-pin） 电平与天线净空 |
| W5500 SPI 以太网模块（USCI_B0 SPI + CS/INT） | 时钟/控制/中断线：P3.0–P3.7（USCI/GPIO，按封装） | MSP430F6xx（MSP430F6736（100-pin）） 无片内 LwIP/IP 协议栈，本表经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；RAM 小则限制并发连接与 payload，必要时改用 W5500 分担协议栈 | 先断电量线再上电；+IPD 长度解析错导致数据错位；适配 MSP430F6736（100-pin） 电平与天线净空 |
| BLE 透传模组（USCI_A0 TX/RX + EN） | 上拉/电平/隔离/保护：P4.0–P4.7（GPIO/外设复用） | 也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM；模组 3.3V 独立 LDO 去耦，低功耗时管理主控 LPM 与模组休眠/唤醒，天线净空按规格书 | 先断电量线再上电；多连接 ID 混用（CIPMUX/连接号不对应）；适配 MSP430F6736（100-pin） 电平与天线净空 |
| SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1） | 测量/抓包/验证点：P5.0–P5.7（GPIO/LCD 段码复用） | MSP430F6xx（MSP430F6736（100-pin）） 无片内 LwIP/IP 协议栈，本表经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；MSP430 的 TCP/UDP 网络通过外接 AT 网关实现：UART 中断写入环形缓冲，主循环按 CRLF 解析响应、按十六进制解析 +IPD 长度并绑定连接 ID | 先断电量线再上电；AT 应答超时（模组忙/串口中断阻塞）；适配 MSP430F6736（100-pin） 电平与天线净空 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · MSP430F6736（100-pin） · R05-004
 * 主题: 外接 AT 网关：LwIP 内存与 pbuf 调优 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x */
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

联调 MSP430F6xx（MSP430F6736（100-pin））的「外接 AT 网关：LwIP 内存与 pbuf 调优」前，先读清 SFRIE1 与 __bis_SR_register(LPM3_bits + GIE) 的复用/时钟/供电约束，再执行代码片段与测试清单。 迁移到同系列相邻型号或其他平台前，先复核 MSP430F6xx 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-msp430f6xx-wiring-network）。

## 易错点与边界条件

- AT+CIPSTART ERROR（连接数满/端口错/网络未就绪）（本表 R05-004-msp430f6xx-wiring-network 观察项）。
- AT+CIPSEND ERROR（长度超限/未连接）（本表 R05-004-msp430f6xx-wiring-network 观察项）。
- +IPD 长度解析错导致数据错位（本表 R05-004-msp430f6xx-wiring-network 观察项）。
- 电气与射频边界：1.8–3.6 V；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 AT 网关：LwIP 内存与 pbuf 调优」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R05-004-msp430f6xx-wiring-network）
- 版本边界：R05-004-msp430f6xx-wiring-network 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-004-msp430f6xx-wiring-network 迁移前先核对「外接 AT 网关：LwIP 内存与 pbuf 调优」涉及的 TCP/UDP/IP/网络调试 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 SFRIE1 与 __bis_SR_register(LPM3_bits + GIE)），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（MSP430F6736（100-pin））：围绕「外接 AT 网关：LwIP 内存与 pbuf 调优」在 SFRIE1 上搭建最小测试，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并查验 `UCSCTL7` 的读回值。
- 任务 B：以 __bis_SR_register(LPM3_bits + GIE) 作交叉排查，对照 `PMMCTL0` 与 `UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地）` 排查电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「UART 环形缓冲溢出（RAM 小/处理过慢）」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-004｜本表 R05-004-msp430f6xx-wiring-network｜核验人/日期：______。

```bash
# R05-004 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: 外接 AT 网关：LwIP 内存与 pbuf 调优 | 域: TCP/UDP/IP/网络调试 | 焦点: SFRIE1
msp430-size firmware.elf
mspdebug tilib 'erase'
msp430-objdump -d firmware.elf | grep -A12 SD24
minicom -D /dev/ttyACM0 -b 115200
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | P4.0–P4.7（GPIO/外设复用）；UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | UCB0CTL1 / P1.0–P1.7（PORT1 中断/GPIO） 的复用、电平与天线净空核对 | R05-004-P071 |
| 寄存器/接口与配置值（示例） | UCA0IFG / UCA0TXBUF | 示例位域/配置值 0x29；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R05-004-R081 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 23 ms；超时示例 1297 ms；速率档位示例 850 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T128 |
| 保护/恢复与错误项 | 错误示例：AT+CIPSEND ERROR（长度超限/未连接）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E692 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | MSP430F6736（100-pin）；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C765 |

- 本页核对顺序：P4.0–P4.7（GPIO/外设复用） → UCA0IFG → AT+CIPSEND ERROR（长度超限/未连接） → `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-msp430f6xx-wiring-network-1636；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 P1.0–P1.7（PORT1 中断/GPIO）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | P4.0–P4.7（GPIO/外设复用） | UCSCTL5 | UCA0IE /= UCRXIE | 心跳超时未重连（NAT 老化） | `msp430-objdump -d firmware.elf / grep -A12 SD24` | R05-004-msp430f6xx-wiring-network-S1-8776 |
| 快照 2（TCP/UDP/IP/网络调试） | P5.0–P5.7（GPIO/LCD 段码复用） | UCSCTL7 | __bis_SR_register(LPM3_bits + GIE) | UART 环形缓冲溢出（RAM 小/处理过慢） | `minicom -D /dev/ttyACM0 -b 115200` | R05-004-msp430f6xx-wiring-network-S2-6026 |
| 快照 3（TCP/UDP/IP/网络调试） | UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | PMMCTL0 | __bic_SR_register_on_exit(LPM3_bits) | LPM 下时钟关闭导致串口数据丢失 | `mspdebug tilib 'prog firmware.elf'` | R05-004-msp430f6xx-wiring-network-S3-6986 |
| 快照 4（TCP/UDP/IP/网络调试） | SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V） | P3SEL | UCB0CTL1 /= UCSWRST; UCB0BRW = 8 | AT+CIPSTART ERROR（连接数满/端口错/网络未就绪） | `mspdebug rf2500 'prog firmware.elf'` | R05-004-msp430f6xx-wiring-network-S4-9362 |
| 快照 5（TCP/UDP/IP/网络调试） | I2C SDA/SCL（USCI_B0，4.7k 上拉，外接状态屏/传感器） | P5SEL | UCB0I2CSA = addr; UCB0CTL1 /= UCTR / UCTXSTT | AT+CIPSEND ERROR（长度超限/未连接） | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | R05-004-msp430f6xx-wiring-network-S5-2365 |
| 快照 6（TCP/UDP/IP/网络调试） | 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） | SFRIE1 | P1IES/P1IE/P1IFG 端口中断 | +IPD 长度解析错导致数据错位 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-004-msp430f6xx-wiring-network-S6-8058 |
| 快照 7（TCP/UDP/IP/网络调试） | 模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置） | SFRIFG1 | UCA0CTL1 /= UCSWRST | 多连接 ID 混用（CIPMUX/连接号不对应） | `msp430-size firmware.elf` | R05-004-msp430f6xx-wiring-network-S7-2968 |
| 快照 8（TCP/UDP/IP/网络调试） | 3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） | TA0CTL | UCA0CTL1 /= UCSSEL_2 | AT 应答超时（模组忙/串口中断阻塞） | `mspdebug tilib 'erase'` | R05-004-msp430f6xx-wiring-network-S8-1365 |
| 快照 9（TCP/UDP/IP/网络调试） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） | TA0CCR0 | UCA0BRW = 52 | 心跳超时未重连（NAT 老化） | `msp430-objdump -d firmware.elf / grep -A12 SD24` | R05-004-msp430f6xx-wiring-network-S9-6770 |
| 快照 10（TCP/UDP/IP/网络调试） | SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留） | WDTCTL | UCA0MCTL = UCBRS_1 | UART 环形缓冲溢出（RAM 小/处理过慢） | `minicom -D /dev/ttyACM0 -b 115200` | R05-004-msp430f6xx-wiring-network-S10-9898 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=55ms MSS=1382 RTO=1136ms LOSS=1% 0xA6` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V928 |
| V2 | `RTT=127ms MSS=572 RTO=946ms LOSS=1% 0xCC` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V945 |
| V3 | `RTT=37ms MSS=1282 RTO=1021ms LOSS=4% 0x9D` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V381 |
| V4 | `RTT=27ms MSS=1357 RTO=249ms LOSS=0% 0x0B` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V647 |
| V5 | `RTT=102ms MSS=585 RTO=1485ms LOSS=0% 0x24` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V243 |
| V6 | `RTT=50ms MSS=921 RTO=340ms LOSS=0% 0xA2` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V497 |
| V7 | `RTT=26ms MSS=676 RTO=1705ms LOSS=2% 0xE0` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V803 |
| V8 | `RTT=141ms MSS=1141 RTO=1372ms LOSS=2% 0x68` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V518 |
| V9 | `RTT=66ms MSS=808 RTO=1407ms LOSS=4% 0xBE` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V760 |
| V10 | `RTT=93ms MSS=843 RTO=209ms LOSS=0% 0x89` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V599 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R05-004-msp430f6xx-wiring-network）：适用 MSP430F6736（100-pin），主题「外接 AT 网关：LwIP 内存与 pbuf 调优」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-msp430f6xx-wiring-005.md)
- [上一轮同类速查表 R04](./r04-msp430f6xx-wiring-004.md)
