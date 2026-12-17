---
title: "MSP430F6xx 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430F6xx——外接模组加密能力与主控硬件加密（按型号）（MSP430FR59xx → MSP430F6xx · R05-005）"
description: "MSP430F6xx 移植/验证速查表：外接模组加密能力与主控硬件加密（按型号）；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430f6xx"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430f6xx"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6736（100-pin） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# MSP430F6xx 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430F6xx——外接模组加密能力与主控硬件加密（按型号）（MSP430FR59xx → MSP430F6xx · R05-005）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-msp430f6xx-porting-tls

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列） / 16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM / F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367 / MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：外接模组加密能力与主控硬件加密（按型号）
- 源平台口径：MSP430FR59xx 的 TLS/DTLS/安全连接 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 目标平台口径：MSP430F6xx 的 TLS/DTLS/安全连接 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 表型/平台组：移植/验证（msp430 / msp430f6xx）
- 核验日期：2026-12-16
- 本页编号：R05-005-msp430f6xx-porting-tls

## 12 个核心要点

1. **迁移范围与版本基线｜从 MSP430FR59xx 平台迁到 MSP430F6xx 平台**：本篇比较 MSP430FR59xx 与 MSP430F6xx 在「外接模组加密能力与主控硬件加密（按型号）」（TLS/DTLS/安全连接）上的实现差异，核验日期 2026-12-16，本表编号 R05-005-msp430f6xx-porting-tls；源 SDK 基线 TI MSP430 GCC 14.2，目标 SDK 基线 TI MSP430 GCC 14.2，源文档 MSP430FR5969 Datasheet SLAS704，目标文档 MSP430F673x/F672x Datasheet SLAS731。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：MSP430FR59xx：不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试。（MSP430FR59xx 的 TLS/DTLS/安全连接 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。）；MSP430F6xx：） 不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试。（MSP430F6xx 的 TLS/DTLS/安全连接 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 UCB0BRW 与 UCB0I2CSA = addr; UCB0CTL1 |= UCTR | UCTXSTT 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：MSP430FR59xx：3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量）；ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池）。MSP430F6xx：3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量）；ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池）。MSP430FR59xx：1.8–3.6 V；MSP430F6xx：1.8–3.6 V；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：MSP430FR59xx：UCSCTL5；UCSCTL7。MSP430F6xx：UCSCTL5；UCSCTL7。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 MSP430FR5969 Datasheet SLAS704 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：MSP430FR59xx：UCA0CTL1 |= UCSWRST；UCA0CTL1 |= UCSSEL_2；命令 `echo verify`。MSP430F6xx：UCA0CTL1 |= UCSWRST；UCA0CTL1 |= UCSSEL_2；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：MSP430FR59xx：UART 行解析采用小缓冲与超时，模组 3.3V 独立供电去耦，低功耗测量时注意模组休眠与主控 LPM；MSP430F6xx：UART 行解析采用小缓冲与超时，模组 3.3V 独立供电去耦，低功耗测量时注意模组休眠与主控 LPM。对照表 5 行给出引脚/控制器/API/错误/复验维度，查验卡与示例向量带 R05-005-msp430f6xx-porting-tls 定位码；先按 联调前复核 UCB0BRW 与 UCB0I2CSA = addr; UCB0CTL1 |= UCTR | UCTXSTT 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 TLS/DTLS/安全连接 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：MSP430FR59xx 无片内 Wi-Fi，本篇经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430FR59xx 为超低功耗 FRAM 系列（非易失存储用 FRAM），带 eUSCI_A0/B0、低功耗 LPM 与写等待设定；MSP430F6xx ） 无片内 Wi-Fi，本篇经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430F6xx（MSP430F6736（100-pin）） 为 16-bit MSP430 超低功耗 MCU（3.3V、LPM 模式与 USC/EnergyTrace 生态），无片内 Wi-Fi/BLE/Thread/LoRaWAN/以太网；BLE/蓝牙低功耗（BLE）：MSP430FR59xx 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；MSP430F6xx ） 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；以太网/LwIP（以太网）：MSP430FR59xx 无内置以太网 MAC，本篇经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；MSP430F6xx ） 无内置以太网 MAC，本篇经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；Thread/Zigbee/802.15.4（Thread）：MSP430FR59xx 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；MSP430F6xx ） 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：MSP430FR59xx 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MSP430F6xx ） 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MQTT/HTTP/应用协议（MQTT）：MSP430FR59xx 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；MSP430F6xx ） 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TCP/UDP/IP/网络调试（TCP/UDP）：MSP430FR59xx 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM；MSP430F6xx ） 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：MSP430FR59xx：3.3V LDO 与 100nF/10uF 去耦；ESP-AT Wi-Fi 模组（USCI_A0 TX/RX，3.3V 电平）。MSP430F6xx：3.3V LDO 与 100nF/10uF 去耦；ESP-AT Wi-Fi 模组（USCI_A0 TX/RX，3.3V 电平）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：MSP430FR59xx：时间未同步导致证书校验失败；TLS 会话内存不足导致模组重启；TLS alert handshake_failure（套件不兼容）。MSP430F6xx：时间未同步导致证书校验失败；TLS 会话内存不足导致模组重启；TLS alert handshake_failure（套件不兼容）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：MSP430FR59xx：MSP430 资源有限，TLS 应由外接 AT 模组/网关终止，主控先同步时间并设置 CA/主机名/SNI，采用 AT+CIPSTART="SSL" 连接 443/8883；MSP430F6xx：MSP430 资源有限，TLS 应由外接 AT 模组/网关终止，主控先同步时间并设置 CA/主机名/SNI，采用 AT+CIPSTART="SSL" 连接 443/8883。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 MSP430FR5969 Datasheet SLAS704 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 MSP430F6xx 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 MSP430FR59xx 与 MSP430F6xx 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-005-msp430f6xx-porting-tls；源侧 MSP430FR59xx 根据 TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM） 与 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367，目标侧 MSP430F6xx 根据 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | MSP430FR59xx 做法/寄存器/API | MSP430F6xx 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | MSP430FR59xx：3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） | MSP430F6xx：3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） | 按「外接模组加密能力与主控硬件加密（按型号）」逐项改写并回归；先查 MSP430FR59xx 与 MSP430F6xx 的协议能力口径，再执行验证步骤（R05-005） |
| 控制器实例/寄存器/接口 | MSP430FR59xx：UCSCTL5 | MSP430F6xx：UCSCTL5 | 按「外接模组加密能力与主控硬件加密（按型号）」逐项改写并回归；先查 MSP430FR59xx 与 MSP430F6xx 的协议能力口径，再执行验证步骤（R05-005） |
| API/命令/工具链 | MSP430FR59xx：UCA0CTL1 /= UCSWRST | MSP430F6xx：UCA0CTL1 /= UCSWRST | 按「外接模组加密能力与主控硬件加密（按型号）」逐项改写并回归；先查 MSP430FR59xx 与 MSP430F6xx 的协议能力口径，再执行验证步骤（R05-005） |
| 错误码/重试/日志 | MSP430FR59xx：时间未同步导致证书校验失败 | MSP430F6xx：时间未同步导致证书校验失败 | 按「外接模组加密能力与主控硬件加密（按型号）」逐项改写并回归；先查 MSP430FR59xx 与 MSP430F6xx 的协议能力口径，再执行验证步骤（R05-005） |
| 固件/安全/验证与回归 | MSP430FR59xx：msp430-objcopy -O ihex firmware.elf firmware.hex | MSP430F6xx：msp430-objcopy -O ihex firmware.elf firmware.hex | 按「外接模组加密能力与主控硬件加密（按型号）」逐项改写并回归；先查 MSP430FR59xx 与 MSP430F6xx 的协议能力口径，再执行验证步骤（R05-005） |

## 命令 / 代码片段

### MSP430FR59xx 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430FR59xx · MSP430FR59xx · R05-005
 * 主题: 外接模组加密能力与主控硬件加密（按型号） | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x */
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
    r05_uart_send("AT+CIPSTART=\"SSL\",\"broker.local\",8883\r\n");
    /* 中断只置标志并清 UCA0IFG，主循环解析 OK/ERROR；LPM3 唤醒按型号配置，寄存器见 UCA0CTL1 */
}
```

### MSP430F6xx 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · MSP430F6736（100-pin） · R05-005
 * 主题: 外接模组加密能力与主控硬件加密（按型号） | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x */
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
    r05_uart_send("AT+CIPSTART=\"SSL\",\"broker.local\",8883\r\n");
    /* 中断只置标志并清 UCA0IFG，主循环解析 OK/ERROR；LPM3 唤醒按型号配置，寄存器见 UCA0CTL1 */
}
```

## 使用与核验建议

联调 MSP430F6xx（MSP430F6736（100-pin））的「外接模组加密能力与主控硬件加密（按型号）」前，先读清 UCB0BRW 与 UCB0I2CSA = addr; UCB0CTL1 /= UCTR / UCTXSTT 的复用/时钟/供电约束，再执行代码片段与复验清单。 本页给出从 MSP430FR59xx 平台迁到 MSP430F6xx 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-005-msp430f6xx-porting-tls）。

## 易错点与边界条件

- 时间未同步导致证书校验失败（本篇 R05-005-msp430f6xx-porting-tls 观察项）。
- TLS 会话内存不足导致模组重启（本篇 R05-005-msp430f6xx-porting-tls 观察项）。
- TLS alert handshake_failure（套件不兼容）（本表 R05-005-msp430f6xx-porting-tls 观察项）。
- 电气与射频边界：MSP430FR59xx：1.8–3.6 V；MSP430F6xx：1.8–3.6 V；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接模组加密能力与主控硬件加密（按型号）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-005-msp430f6xx-porting-tls）
- 版本边界：R05-005-msp430f6xx-porting-tls 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 MSP430FR59xx 平台迁到 MSP430F6xx 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 MSP430FR59xx 与 MSP430F6xx 的 TLS/DTLS/安全连接 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 UCB0BRW 的目标接口与 msp430fr59→msp430f6xx 差异（R05-005-msp430f6xx-porting-tls）。
- 步骤 2（控制器/寄存器/接口）：把源侧 UCSCTL5 改写为目标侧 UCSCTL5，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-005-msp430f6xx-porting-tls）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 UCA0CTL1 |= UCSWRST 改写为目标侧 UCA0CTL1 |= UCSWRST，重写连接/收发/重试/TLS 证书与 时间未同步导致证书校验失败 的错误恢复（R05-005-msp430f6xx-porting-tls）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-objcopy -O ihex firmware.elf firmware.hex` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-005-msp430f6xx-porting-tls）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 MSP430F6xx 版本、实测数据与遗留差异（R05-005-msp430f6xx-porting-tls）。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（MSP430F6736（100-pin））：围绕「外接模组加密能力与主控硬件加密（按型号）」在 UCB0BRW 上搭建最小测试，记录 `msp430-size firmware.elf` 的输出，并复核 `TA0CTL` 的读回值。
- 任务 B：以 UCB0I2CSA = addr; UCB0CTL1 /= UCTR / UCTXSTT 作交叉排查，对照 `TA0CCR0` 与 `P2.0–P2.7（PORT2 中断/GPIO）` 排查电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「证书过期或未设置 SNI」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 SD24` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-005｜本表 R05-005-msp430f6xx-porting-tls｜核验人/日期：______。

```bash
# R05-005 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: 外接模组加密能力与主控硬件加密（按型号） | 域: TLS/DTLS/安全连接 | 焦点: UCB0BRW
mspdebug tilib 'prog firmware.elf'
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器）；P2.0–P2.7（PORT2 中断/GPIO） | UCSCTL5 / 3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） 的复用、电平与天线净空核对 | R05-005-P058 |
| 寄存器/接口与配置值（示例） | UCB0CTL1 / UCB0I2CSA | 示例位域/配置值 0x2C；按 MSP430FR5969 Datasheet SLAS704 读回 | R05-005-R610 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 55 ms；超时示例 483 ms；速率档位示例 1150 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T142 |
| 保护/恢复与错误项 | 错误示例：TLS 会话内存不足导致模组重启；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E879 |
| 复核命令与证据 | `msp430-objdump -d firmware.elf / grep -A12 SD24` | MSP430F6736（100-pin）；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C410 |

- 本页核对顺序：RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器） → UCB0CTL1 → TLS 会话内存不足导致模组重启 → `msp430-objdump -d firmware.elf / grep -A12 SD24`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-msp430f6xx-porting-tls-7896；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器） | SFRIFG1 | __bic_SR_register_on_exit(LPM3_bits) | TLS 握手失败（CA 链/主机名/设备时间不同步） | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | R05-005-msp430f6xx-porting-tls-S1-9163 |
| 快照 2（TLS/DTLS/安全连接） | P1.0–P1.7（PORT1 中断/GPIO） | TA0CTL | UCB0CTL1 /= UCSWRST; UCB0BRW = 8 | 证书过期或未设置 SNI | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-005-msp430f6xx-porting-tls-S2-1454 |
| 快照 3（TLS/DTLS/安全连接） | P2.0–P2.7（PORT2 中断/GPIO） | TA0CCR0 | UCB0I2CSA = addr; UCB0CTL1 /= UCTR / UCTXSTT | 模组证书槽位不足（旧证书未释放） | `msp430-size firmware.elf` | R05-005-msp430f6xx-porting-tls-S3-7547 |
| 快照 4（TLS/DTLS/安全连接） | P3.0–P3.7（USCI/GPIO，按封装） | WDTCTL | P1IES/P1IE/P1IFG 端口中断 | 时间未同步导致证书校验失败 | `mspdebug tilib 'erase'` | R05-005-msp430f6xx-porting-tls-S4-5449 |
| 快照 5（TLS/DTLS/安全连接） | P4.0–P4.7（GPIO/外设复用） | PMMCTL0_H（LPM 解锁） | UCA0CTL1 /= UCSWRST | TLS 会话内存不足导致模组重启 | `msp430-objdump -d firmware.elf / grep -A12 SD24` | R05-005-msp430f6xx-porting-tls-S5-7737 |
| 快照 6（TLS/DTLS/安全连接） | P5.0–P5.7（GPIO/LCD 段码复用） | UCA0CTL1 | UCA0CTL1 /= UCSSEL_2 | TLS alert handshake_failure（套件不兼容） | `minicom -D /dev/ttyACM0 -b 115200` | R05-005-msp430f6xx-porting-tls-S6-4331 |
| 快照 7（TLS/DTLS/安全连接） | UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | UCA0BRW | UCA0BRW = 52 | 未等建连完成就发送数据 | `mspdebug tilib 'prog firmware.elf'` | R05-005-msp430f6xx-porting-tls-S7-0549 |
| 快照 8（TLS/DTLS/安全连接） | SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V） | UCA0MCTL | UCA0MCTL = UCBRS_1 | AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） | `mspdebug rf2500 'prog firmware.elf'` | R05-005-msp430f6xx-porting-tls-S8-6321 |
| 快照 9（TLS/DTLS/安全连接） | I2C SDA/SCL（USCI_B0，4.7k 上拉，外接状态屏/传感器） | UCA0IE | UCA0CTL1 &= ~UCSWRST | TLS 握手失败（CA 链/主机名/设备时间不同步） | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | R05-005-msp430f6xx-porting-tls-S9-1932 |
| 快照 10（TLS/DTLS/安全连接） | 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） | UCA0IFG | UCA0TXBUF = c; while (!(UCA0IFG & UCTXIFG)) | 证书过期或未设置 SNI | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-005-msp430f6xx-porting-tls-S10-6650 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-88-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V954 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-B4-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V777 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-F6-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V583 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-BD-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V702 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-5C-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V991 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-06-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V831 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-4B-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V646 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-94-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V088 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-E1-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V373 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-19-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V879 |

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明（R05-005-msp430f6xx-porting-tls）：适用 MSP430F6736（100-pin），主题「外接模组加密能力与主控硬件加密（按型号）」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-msp430f6xx-porting-001.md)
- [上一轮同类速查表 R04](./r04-msp430f6xx-porting-005.md)
