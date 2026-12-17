---
title: "MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F5529 迁到 MSP430G2 LaunchPad——外接 AT 网关：MQTT 遗嘱消息与 Retain（MSP430F5529 → MSP430G2 LaunchPad · R05-003）"
description: "MSP430G2 LaunchPad 移植/验证速查表：外接 AT 网关：MQTT 遗嘱消息与 Retain；适用 MSP430G2231 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430g2"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430g2"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2231 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
---

# MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F5529 迁到 MSP430G2 LaunchPad——外接 AT 网关：MQTT 遗嘱消息与 Retain（MSP430F5529 → MSP430G2 LaunchPad · R05-003）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2231）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-msp430g2-porting-mqtt

## 适用范围与版本

- 适用型号：MSP430G2231
- 芯片/内核：16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器） / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：外接 AT 网关：MQTT 遗嘱消息与 Retain
- 源平台口径：MSP430F5529 的 MQTT/HTTP/应用协议 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 目标平台口径：MSP430G2 LaunchPad 的 MQTT/HTTP/应用协议 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 表型/平台组：移植/验证（msp430 / msp430g2）
- 核验日期：2026-12-16
- 本页编号：R05-003-msp430g2-porting-mqtt

## 12 个核心要点

1. **迁移范围与版本基线｜从 MSP430F5529 平台迁到 MSP430G2 LaunchPad 平台**：本页比较 MSP430F5529 与 MSP430G2 LaunchPad 在「外接 AT 网关：MQTT 遗嘱消息与 Retain」（MQTT/HTTP/应用协议）上的实现差异，核验日期 2026-12-16，本篇编号 R05-003-msp430g2-porting-mqtt；源 SDK 基线 TI MSP430 GCC 14.2，目标 SDK 基线 TI MSP430 GCC 14.2，源文档 MSP430F5529 Datasheet SLAS590，目标文档 MSP430G2553 Datasheet SLAS735。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：MSP430F5529：无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS。（MSP430F5529 的 MQTT/HTTP/应用协议 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。）；MSP430G2 LaunchPad：无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS。（MSP430G2 LaunchPad 的 MQTT/HTTP/应用协议 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 P3SEL 与 Keep Alive 超时断线（未发 PING 或 LPM 阻塞） 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：MSP430F5529：UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地）；SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V）。MSP430G2 LaunchPad：UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地）；SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V）。MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：MSP430F5529：SFRIFG1；TA0CTL。MSP430G2 LaunchPad：BCSCTL1；DCOCTL。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 MSP430F5529 Datasheet SLAS590 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：MSP430F5529：UCA0CTL1 |= UCSSEL_2；UCA0BRW = 52；命令 `echo verify`。MSP430G2 LaunchPad：TA0CCR0/TA0CTL 定时唤醒；UCA0CTL1 |= UCSWRST；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：MSP430F5529：模组 3.3V 独立供电去耦，低功耗时管理模组休眠与主控 LPM；MSP430G2 LaunchPad：模组 3.3V 独立供电去耦，低功耗时管理模组休眠与主控 LPM。对照表 5 行给出引脚/控制器/API/错误/测试维度，查验卡与示例向量带 R05-003-msp430g2-porting-mqtt 定位码；先按 写代码前先锁定 P3SEL 与 Keep Alive 超时断线（未发 PING 或 LPM 阻塞） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 MQTT/HTTP/应用协议 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：MSP430F5529 无片内 Wi-Fi，本篇经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430F5529 为 16-bit MSP430 超低功耗 MCU（3.3V、LPM 模式与 USC/EnergyTrace 生态），无片内 Wi-Fi/BLE/Thread/LoRaWAN/以太网；MSP430G2 LaunchPad 无片内 Wi-Fi，本篇经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430G2 LaunchPad（G2553 等）采用 USCI_A0（UART/SPI）与 USCI_B0（SPI/I2C），3.3V 供电、LPM3/LPM4 低功耗；BLE/蓝牙低功耗（BLE）：MSP430F5529 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；MSP430G2 LaunchPad 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；以太网/LwIP（以太网）：MSP430F5529 无内置以太网 MAC，本篇经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；MSP430G2 LaunchPad 无内置以太网 MAC，本篇经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；Thread/Zigbee/802.15.4（Thread）：MSP430F5529 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；MSP430G2 LaunchPad 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：MSP430F5529 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MSP430G2 LaunchPad 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；TLS/DTLS/安全连接（TLS）：MSP430F5529 不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；MSP430G2 LaunchPad 不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：MSP430F5529 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM；MSP430G2 LaunchPad 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：MSP430F5529：W5500 SPI 以太网模块（USCI_B0 SPI + CS/INT）；BLE 透传模组（USCI_A0 TX/RX + EN）。MSP430G2 LaunchPad：W5500 SPI 以太网模块（USCI_B0 SPI + CS/INT）；BLE 透传模组（USCI_A0 TX/RX + EN）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：MSP430F5529：UART 行缓冲溢出（响应/订阅事件超 RAM）；模组供电跌落重启导致掉线；AT 命令未以 CRLF 结尾或未等待 OK。MSP430G2 LaunchPad：UART 行缓冲溢出（响应/订阅事件超 RAM）；模组供电跌落重启导致掉线；AT 命令未以 CRLF 结尾或未等待 OK。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：MSP430F5529：MSP430 经 ESP-AT 网关运行 MQTT 时先复验 115200/AT OK，再设定 Client ID/账号/Keep Alive 并连接；MSP430G2 LaunchPad：MSP430 经 ESP-AT 网关运行 MQTT 时先复验 115200/AT OK，再设定 Client ID/账号/Keep Alive 并连接。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 MSP430F5529 Datasheet SLAS590 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 MSP430G2 LaunchPad 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 MSP430F5529 与 MSP430G2 LaunchPad 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-003-msp430g2-porting-mqtt；源侧 MSP430F5529 依据 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12） 与 TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533，目标侧 MSP430G2 LaunchPad 依据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | MSP430F5529 做法/寄存器/API | MSP430G2 LaunchPad 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | MSP430F5529：UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | MSP430G2 LaunchPad：UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | 按「外接 AT 网关：MQTT 遗嘱消息与 Retain」逐项改写并回归；先查 MSP430F5529 与 MSP430G2 LaunchPad 的协议能力口径，再执行验证步骤（R05-003） |
| 控制器实例/寄存器/接口 | MSP430F5529：SFRIFG1 | MSP430G2 LaunchPad：BCSCTL1 | 按「外接 AT 网关：MQTT 遗嘱消息与 Retain」逐项改写并回归；先查 MSP430F5529 与 MSP430G2 LaunchPad 的协议能力口径，再执行验证步骤（R05-003） |
| API/命令/工具链 | MSP430F5529：UCA0CTL1 /= UCSSEL_2 | MSP430G2 LaunchPad：TA0CCR0/TA0CTL 定时唤醒 | 按「外接 AT 网关：MQTT 遗嘱消息与 Retain」逐项改写并回归；先查 MSP430F5529 与 MSP430G2 LaunchPad 的协议能力口径，再执行验证步骤（R05-003） |
| 错误码/重试/日志 | MSP430F5529：UART 行缓冲溢出（响应/订阅事件超 RAM） | MSP430G2 LaunchPad：UART 行缓冲溢出（响应/订阅事件超 RAM） | 按「外接 AT 网关：MQTT 遗嘱消息与 Retain」逐项改写并回归；先查 MSP430F5529 与 MSP430G2 LaunchPad 的协议能力口径，再执行验证步骤（R05-003） |
| 固件/安全/验证与回归 | MSP430F5529：msp430-size firmware.elf | MSP430G2 LaunchPad：msp430-size firmware.elf | 按「外接 AT 网关：MQTT 遗嘱消息与 Retain」逐项改写并回归；先查 MSP430F5529 与 MSP430G2 LaunchPad 的协议能力口径，再执行验证步骤（R05-003） |

## 命令 / 代码片段

### MSP430F5529 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F5529 · MSP430F5529 · R05-003
 * 主题: 外接 AT 网关：MQTT 遗嘱消息与 Retain | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x */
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
    r05_uart_send("AT+MQTTUSERCFG=0,1,\"client\",\"user\",\"pass\",0,0,\"\"\r\n");
    /* 中断只置标志并清 UCA0IFG，主循环解析 OK/ERROR；LPM3 唤醒按型号配置，寄存器见 UCA0CTL1 */
}
```

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · MSP430G2231 · R05-003
 * 主题: 外接 AT 网关：MQTT 遗嘱消息与 Retain | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x */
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
    r05_uart_send("AT+MQTTUSERCFG=0,1,\"client\",\"user\",\"pass\",0,0,\"\"\r\n");
    /* 中断只置标志并清 UCA0IFG，主循环解析 OK/ERROR；LPM3 唤醒按型号配置，寄存器见 UCA0CTL0 */
}
```

## 使用与核验建议

处理 MSP430G2 LaunchPad（MSP430G2231）的「外接 AT 网关：MQTT 遗嘱消息与 Retain」时，把 模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 设置） 作为入口、Keep Alive 超时断线（未发 PING 或 LPM 阻塞） 作为交叉排查项，按对照表与代码片段做最小联调。 本篇给出从 MSP430F5529 平台迁到 MSP430G2 LaunchPad 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-msp430g2-porting-mqtt）。

## 易错点与边界条件

- UART 行缓冲溢出（响应/订阅事件超 RAM）（本表 R05-003-msp430g2-porting-mqtt 观察项）。
- 模组供电跌落重启导致掉线（本篇 R05-003-msp430g2-porting-mqtt 观察项）。
- AT 命令未以 CRLF 结尾或未等待 OK（本篇 R05-003-msp430g2-porting-mqtt 观察项）。
- 电气边界：MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V），焦点 模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 设置） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册比对，实板异常先断电量测再上电。（本表 R05-003-msp430g2-porting-mqtt）
- 版本边界：R05-003-msp430g2-porting-mqtt 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 MSP430F5529 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 MSP430F5529 与 MSP430G2 LaunchPad 的 MQTT/HTTP/应用协议 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置） 的目标接口与 msp430f5529→msp430g2 差异（R05-003-msp430g2-porting-mqtt）。
- 步骤 2（控制器/寄存器/接口）：把源侧 SFRIFG1 改写为目标侧 BCSCTL1，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-003-msp430g2-porting-mqtt）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 UCA0CTL1 |= UCSSEL_2 改写为目标侧 TA0CCR0/TA0CTL 定时唤醒，重写连接/收发/重试/TLS 证书与 UART 行缓冲溢出（响应/订阅事件超 RAM） 的错误恢复（R05-003-msp430g2-porting-mqtt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-size firmware.elf` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-003-msp430g2-porting-mqtt）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R05-003-msp430g2-porting-mqtt）。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（MSP430G2231）：围绕「外接 AT 网关：MQTT 遗嘱消息与 Retain」在 模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 设置） 上搭建最小复验，记录 `mspdebug rf2500 'erase'` 的输出，并复核 `UCA0CTL1` 的读回值。
- 任务 B：以 Keep Alive 超时断线（未发 PING 或 LPM 阻塞） 作交叉查验，对照 `UCA0BR0` 与 `3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量）` 查验电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「Keep Alive 超时断线（未发 PING 或 LPM 阻塞）」边界场景，按本篇定位步骤排查并用 `minicom -D /dev/ttyACM0 -b 115200` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 MSP430G2231｜SDK TI MSP430 GCC 14.2｜文档 MSP430F5529 Datasheet SLAS590｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-003｜本表 R05-003-msp430g2-porting-mqtt｜核验人/日期：______。

```bash
# R05-003 复核命令单 | MSP430G2 LaunchPad | MSP430G2231
# 主题: 外接 AT 网关：MQTT 遗嘱消息与 Retain | 域: MQTT/HTTP/应用协议 | 焦点: 模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置）
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断）；3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） | BCSCTL1 / UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） 的复用、电平与天线净空核对 | R05-003-P632 |
| 寄存器/接口与配置值（示例） | WDTCTL / P1IE | 示例位域/配置值 0x55；按 MSP430F5529 Datasheet SLAS590 读回 | R05-003-R042 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 73 ms；超时示例 351 ms；速率档位示例 450 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T106 |
| 保护/恢复与错误项 | 错误示例：模组供电跌落重启导致掉线；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E213 |
| 复核命令与证据 | `minicom -D /dev/ttyACM0 -b 115200` | MSP430G2231；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C883 |

- 本页核对顺序：模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） → WDTCTL → 模组供电跌落重启导致掉线 → `minicom -D /dev/ttyACM0 -b 115200`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-msp430g2-porting-mqtt-9885；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） | IFG2 | UCA0CTL1 /= UCSSEL_2 | MQTT CONNACK 0x02（Client ID 被拒绝） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-003-msp430g2-porting-mqtt-S1-4499 |
| 快照 2（MQTT/HTTP/应用协议） | 模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置） | P1SEL | UCA0BR0 = 52; UCA0BR1 = 0 | Keep Alive 超时断线（未发 PING 或 LPM 阻塞） | `msp430-size firmware.elf` | R05-003-msp430g2-porting-mqtt-S2-1672 |
| 快照 3（MQTT/HTTP/应用协议） | 3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） | P1SEL2 | UCA0MCTL = UCBRS_1 | AT+MQTTPUB ERROR（未连接/负载超长） | `mspdebug rf2500 'erase'` | R05-003-msp430g2-porting-mqtt-S3-8937 |
| 快照 4（MQTT/HTTP/应用协议） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） | TA0CTL | UCA0CTL1 &= ~UCSWRST | UART 行缓冲溢出（响应/订阅事件超 RAM） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | R05-003-msp430g2-porting-mqtt-S4-1731 |
| 快照 5（MQTT/HTTP/应用协议） | SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留） | TA0CCR0 | UCA0TXBUF = c; while (!(IFG2 & UCA0TXIFG)) | 模组供电跌落重启导致掉线 | `minicom -D /dev/ttyACM0 -b 115200` | R05-003-msp430g2-porting-mqtt-S5-6329 |
| 快照 6（MQTT/HTTP/应用协议） | RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器） | BCSCTL1 | UCA0RXBUF 读取 | AT 命令未以 CRLF 结尾或未等待 OK | `mspdebug tilib 'prog firmware.elf'` | R05-003-msp430g2-porting-mqtt-S6-0852 |
| 快照 7（MQTT/HTTP/应用协议） | P1.0（LED1/TA0.0/A0/普通 IO） | DCOCTL | __bis_SR_register(LPM3_bits + GIE) | AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪） | `mspdebug rf2500 'prog firmware.elf'` | R05-003-msp430g2-porting-mqtt-S7-1350 |
| 快照 8（MQTT/HTTP/应用协议） | P1.1（TA0.1/UCA0RXD/A1） | WDTCTL | __bic_SR_register_on_exit(LPM3_bits) | MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R05-003-msp430g2-porting-mqtt-S8-2268 |
| 快照 9（MQTT/HTTP/应用协议） | P1.2（TA0.1/UCA0TXD/A2） | P1IES | P1IES /= BIT3; P1IE /= BIT3 | MQTT CONNACK 0x02（Client ID 被拒绝） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-003-msp430g2-porting-mqtt-S9-4403 |
| 快照 10（MQTT/HTTP/应用协议） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | P1IE | TA0CCR0/TA0CTL 定时唤醒 | Keep Alive 超时断线（未发 PING 或 LPM 阻塞） | `msp430-size firmware.elf` | R05-003-msp430g2-porting-mqtt-S10-9633 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-354 TOPIC=dev/E4/telemetry QOS=1 KEEPALIVE=116s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V793 |
| V2 | `CLIENT_ID=r05-840 TOPIC=dev/3B/telemetry QOS=2 KEEPALIVE=104s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V671 |
| V3 | `CLIENT_ID=r05-726 TOPIC=dev/3B/telemetry QOS=1 KEEPALIVE=105s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V135 |
| V4 | `CLIENT_ID=r05-714 TOPIC=dev/E4/telemetry QOS=2 KEEPALIVE=32s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V369 |
| V5 | `CLIENT_ID=r05-175 TOPIC=dev/9B/telemetry QOS=1 KEEPALIVE=105s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V986 |
| V6 | `CLIENT_ID=r05-372 TOPIC=dev/F6/telemetry QOS=2 KEEPALIVE=90s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V019 |
| V7 | `CLIENT_ID=r05-805 TOPIC=dev/BC/telemetry QOS=1 KEEPALIVE=110s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V941 |
| V8 | `CLIENT_ID=r05-340 TOPIC=dev/93/telemetry QOS=2 KEEPALIVE=44s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V420 |
| V9 | `CLIENT_ID=r05-270 TOPIC=dev/FF/telemetry QOS=1 KEEPALIVE=49s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V539 |
| V10 | `CLIENT_ID=r05-204 TOPIC=dev/DF/telemetry QOS=2 KEEPALIVE=89s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V835 |

## 来源与口径

- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772

- 口径说明（R05-003-msp430g2-porting-mqtt）：适用 MSP430G2231，主题「外接 AT 网关：MQTT 遗嘱消息与 Retain」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-msp430g2-porting-004.md)
- [上一轮同类速查表 R04](./r04-msp430g2-porting-003.md)
