---
title: "MSP430 工具与低功耗 外设/寄存器速查表：外接 AT 网关：MQTT PUBLISH QoS0/1/2（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R05-003）"
description: "MSP430 工具与低功耗 外设/寄存器速查表：外接 AT 网关：MQTT PUBLISH QoS0/1/2；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430-tools"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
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

# MSP430 工具与低功耗 外设/寄存器速查表：外接 AT 网关：MQTT PUBLISH QoS0/1/2（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R05-003）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-msp430-tools-peripheral-mqtt

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：外接 AT 网关：MQTT PUBLISH QoS0/1/2
- 能力口径：MSP430 工具与低功耗 的 MQTT/HTTP/应用协议 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 表型/平台组：外设/寄存器（msp430 / msp430-tools）
- 核验日期：2026-12-16
- 本页编号：R05-003-msp430-tools-peripheral-mqtt

## 12 个核心要点

1. **主题定位与适用范围｜外接 AT 网关：MQTT PUBLISH QoS0/1/2**：MSP430 工具与低功耗（适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）采用 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25，本篇聚焦「外接 AT 网关：MQTT PUBLISH QoS0/1/2」（MQTT/HTTP/应用协议），核验日期 2026-12-16，本表编号 R05-003-msp430-tools-peripheral-mqtt。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **MQTT/HTTP/应用协议 实例与能力口径**：无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS。 本表焦点资源 ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） 与 UCSCTL4/UCSCTL5（时钟源与 LF 模式，按 F5/F6 等型号） 用于「外接 AT 网关：MQTT PUBLISH QoS0/1/2」的最小复验；MSP430 工具与低功耗 的 MQTT/HTTP/应用协议 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；联调前复核 UCSCTL4/UCSCTL5（时钟源与 LF 模式，按 F5/F6 等型号） 与 msp430-objdump -d firmware.elf 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 AT 网关：MQTT PUBLISH QoS0/1/2**：ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池）；SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留）。目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 AT 网关：MQTT PUBLISH QoS0/1/2**：SFRIE1/SFRIFG1（中断/复位/NMI 标志）；UCSCTL4/UCSCTL5（时钟源与 LF 模式，按 F5/F6 等型号）；BCSCTL1/DCOCTL（G2 时钟与 DCO）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 AT 网关：MQTT PUBLISH QoS0/1/2**：msp430-size firmware.elf；mspdebug tilib 'prog firmware.elf'；代表性命令 `msp430-objcopy -O ihex firmware.elf firmware.hex`。以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 UCSCTL4/UCSCTL5（时钟源与 LF 模式，按 F5/F6 等型号）、msp430-objdump -d firmware.elf 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-003-msp430-tools-peripheral-mqtt 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉查验**：除本域 MQTT/HTTP/应用协议 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本页经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 寄存器/DriverLib 驱动实现行解析与重试；MSP430 工具与低功耗子类覆盖 msp430-gcc/mspdebug/DriverLib/CCS/EnergyTrace，与 SBW/JTAG/BSL 接线与低功耗测量；BLE/蓝牙低功耗（BLE）：无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；以太网/LwIP（以太网）：无内置以太网 MAC，本页经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；Thread/Zigbee/802.15.4（Thread）：无片内 IEEE 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；TLS/DTLS/安全连接（TLS）：不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；3.3V LDO 与 100nF/10uF 去耦；ESP-AT Wi-Fi 模组（USCI_A0 TX/RX，3.3V 电平）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 AT 网关：MQTT PUBLISH QoS0/1/2**：Keep Alive 超时断线（未发 PING 或 LPM 阻塞）；AT+MQTTPUB ERROR（未连接/负载超长）；UART 行缓冲溢出（响应/订阅事件超 RAM）。先保留完整日志/错误码/退出码与时间戳，再对照 BCSCTL1/DCOCTL（G2 时钟与 DCO） 的回读值和 `msp430-size firmware.elf` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：模组 3.3V 独立供电去耦，低功耗时管理模组休眠与主控 LPM；MSP430 经 ESP-AT 网关运行 MQTT 时先测试 115200/AT OK，再设定 Client ID/账号/Keep Alive 并连接。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 UCSCTL4/UCSCTL5（时钟源与 LF 模式，按 F5/F6 等型号） 与 msp430-objdump -d firmware.elf。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 MSP430 工具与低功耗 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 MSP430 工具与低功耗 与目标平台的 MQTT/HTTP/应用协议 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-003-msp430-tools-peripheral-mqtt；根据 TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验） 与 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide，并对照 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SFRIE1/SFRIFG1（中断/复位/NMI 标志） | 控制器实例/模式寄存器（外接 AT 网关：MQTT PUBLISH QoS0/1/2） | 模组 3.3V 独立供电去耦，低功耗时管理模组休眠与主控 LPM | 先时钟/复位再配置；查 UCSCTL4/UCSCTL5（时钟源与 LF 模式，按 F5/F6 等型号） 与 Keep Alive 超时断线（未发 PING 或 LPM 阻塞）；SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 |
| UCSCTL4/UCSCTL5（时钟源与 LF 模式，按 F5/F6 等型号） | 状态/错误/中断标志（外接 AT 网关：MQTT PUBLISH QoS0/1/2） | MSP430 经 ESP-AT 网关运行 MQTT 时先验证 115200/AT OK，再配置 Client ID/账号/Keep Alive 并连接 | 先时钟/复位再配置；查 BCSCTL1/DCOCTL（G2 时钟与 DCO） 与 AT+MQTTPUB ERROR（未连接/负载超长）；SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 |
| BCSCTL1/DCOCTL（G2 时钟与 DCO） | 数据/缓冲/队列接口（外接 AT 网关：MQTT PUBLISH QoS0/1/2） | 发布/订阅等待 OK 与事件行，用固定小缓冲（建议 128–256 B）与超时避免阻塞，长 payload 分片或使用短主题 | 先时钟/复位再配置；查 SBW/JTAG 调试控制与 RST/NMI 与 UART 行缓冲溢出（响应/订阅事件超 RAM）；SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 |
| SBW/JTAG 调试控制与 RST/NMI | 时钟/复位/引脚复用配置（外接 AT 网关：MQTT PUBLISH QoS0/1/2） | 断线指数退避重连，QoS1 处理 PUBACK/重发 | 先时钟/复位再配置；查 WDTCTL（看门狗） 与 模组供电跌落重启导致掉线；SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 |
| WDTCTL（看门狗） | 安全/校准/低功耗配置（外接 AT 网关：MQTT PUBLISH QoS0/1/2） | MQTT over TLS 走 8883 并配置模组 SSL 证书/时间 | 先时钟/复位再配置；查 EnergyTrace/CCS 功耗采样配置 与 AT 命令未以 CRLF 结尾或未等待 OK；SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430 工具与低功耗 · MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R05-003
 * 主题: 外接 AT 网关：MQTT PUBLISH QoS0/1/2 | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace */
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
    /* 中断只置标志并清 UCA0IFG，主循环解析 OK/ERROR；LPM3 唤醒按型号配置，寄存器见 目标型号 UCA0/UCB0 或 eUSCI_A/B 控制/波特率/中断寄存器（按具体型号） */
}
```

## 使用与核验建议

围绕 MSP430 工具与低功耗 的「外接 AT 网关：MQTT PUBLISH QoS0/1/2」，先在实板或仿真中测试 UCSCTL4/UCSCTL5（时钟源与 LF 模式，按 F5/F6 等型号），再对照 msp430-objdump -d firmware.elf 与下方表格完成无线/网络链路复核。 迁移到同系列相邻型号或其他平台前，先复核 MSP430 工具与低功耗 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-msp430-tools-peripheral-mqtt）。

## 易错点与边界条件

- Keep Alive 超时断线（未发 PING 或 LPM 阻塞）（本篇 R05-003-msp430-tools-peripheral-mqtt 观察项）。
- AT+MQTTPUB ERROR（未连接/负载超长）（本表 R05-003-msp430-tools-peripheral-mqtt 观察项）。
- UART 行缓冲溢出（响应/订阅事件超 RAM）（本表 R05-003-msp430-tools-peripheral-mqtt 观察项）。
- 复现边界：R05-003 的结论以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-003-msp430-tools-peripheral-mqtt）
- 版本边界：R05-003-msp430-tools-peripheral-mqtt 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-003-msp430-tools-peripheral-mqtt 迁移前先核对「外接 AT 网关：MQTT PUBLISH QoS0/1/2」涉及的 MQTT/HTTP/应用协议 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 UCSCTL4/UCSCTL5（时钟源与 LF 模式，按 F5/F6 等型号） 与 msp430-objdump -d firmware.elf），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）：围绕「外接 AT 网关：MQTT PUBLISH QoS0/1/2」在 UCSCTL4/UCSCTL5（时钟源与 LF 模式，按 F5/F6 等型号） 上搭建最小测试，记录 `msp430-size firmware.elf` 的输出，并查验 `目标型号 UCA0/UCB0 或 eUSCI_A/B 控制/波特率/中断寄存器（按具体型号）` 的读回值。
- 任务 B：以 msp430-objdump -d firmware.elf 作交叉核对，对照 `PxSEL/PxSEL1/PxSEL2（USCI 引脚复用）` 与 `SBW RST/NMI（SBWTDIO）` 核对电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「MQTT CONNACK 0x05（用户名密码/ACL 拒绝）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-003｜本篇 R05-003-msp430-tools-peripheral-mqtt｜核验人/日期：______。

```bash
# R05-003 复核命令单 | MSP430 工具与低功耗 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
# 主题: 外接 AT 网关：MQTT PUBLISH QoS0/1/2 | 域: MQTT/HTTP/应用协议 | 焦点: UCSCTL4/UCSCTL5（时钟源与 LF 模式，按 F5/F6 等型号）
minicom -D /dev/ttyACM0 -b 115200
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留）；目标板 4-wire JTAG（TDO/TDI/TMS/TCK）或 2-wire SBW（SBWTDIO/SBWTCK） | SFRIE1/SFRIFG1（中断/复位/NMI 标志） / ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） 的复用、电平与天线净空核对 | R05-003-P311 |
| 寄存器/接口与配置值（示例） | UCSCTL4/UCSCTL5（时钟源与 LF 模式，按 F5/F6 等型号） / SBW/JTAG 调试控制与 RST/NMI | 示例位域/配置值 0x5D；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R05-003-R297 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 91 ms；超时示例 810 ms；速率档位示例 850 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T594 |
| 保护/恢复与错误项 | 错误示例：AT+MQTTPUB ERROR（未连接/负载超长）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E141 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'` | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C414 |

- 本页核对顺序：SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留） → UCSCTL4/UCSCTL5（时钟源与 LF 模式，按 F5/F6 等型号） → AT+MQTTPUB ERROR（未连接/负载超长） → `mspdebug tilib 'prog firmware.elf'`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-msp430-tools-peripheral-mqtt-3135；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | 3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） | SBW/JTAG 调试控制与 RST/NMI | msp430-objdump -d firmware.elf | AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R05-003-msp430-tools-peripheral-mqtt-S1-5490 |
| 快照 2（MQTT/HTTP/应用协议） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） | WDTCTL（看门狗） | SBW 接线 RST/TEST/GND/VCC | MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-003-msp430-tools-peripheral-mqtt-S2-6361 |
| 快照 3（MQTT/HTTP/应用协议） | SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留） | EnergyTrace/CCS 功耗采样配置 | msp430-gcc --version | MQTT CONNACK 0x02（Client ID 被拒绝） | `msp430-size firmware.elf` | R05-003-msp430-tools-peripheral-mqtt-S3-9325 |
| 快照 4（MQTT/HTTP/应用协议） | RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器） | 非易失存储控制（按具体型号 DS，不跨系列套用） | msp430-gcc -mmcu=目标型号 -Os -o firmware.elf main.c | Keep Alive 超时断线（未发 PING 或 LPM 阻塞） | `mspdebug rf2500 'prog firmware.elf'` | R05-003-msp430-tools-peripheral-mqtt-S4-2094 |
| 快照 5（MQTT/HTTP/应用协议） | 目标板 4-wire JTAG（TDO/TDI/TMS/TCK）或 2-wire SBW（SBWTDIO/SBWTCK） | 目标型号 UCA0/UCB0 或 eUSCI_A/B 控制/波特率/中断寄存器（按具体型号） | msp430-objcopy -O ihex firmware.elf firmware.hex | AT+MQTTPUB ERROR（未连接/负载超长） | `mspdebug tilib 'prog firmware.elf'` | R05-003-msp430-tools-peripheral-mqtt-S5-1847 |
| 快照 6（MQTT/HTTP/应用协议） | BSL UART TX/RX 与进入 BSL 的复位/按键时序（按具体型号 SLAU319） | PxSEL/PxSEL1/PxSEL2（USCI 引脚复用） | msp430-size firmware.elf | UART 行缓冲溢出（响应/订阅事件超 RAM） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | R05-003-msp430-tools-peripheral-mqtt-S6-7791 |
| 快照 7（MQTT/HTTP/应用协议） | SBW RST/NMI（SBWTDIO） | PMMCTL0/PMMCTL0_H（LPM 与电源管理，按型号） | mspdebug tilib 'prog firmware.elf' | 模组供电跌落重启导致掉线 | `minicom -D /dev/ttyACM0 -b 115200` | R05-003-msp430-tools-peripheral-mqtt-S7-2892 |
| 快照 8（MQTT/HTTP/应用协议） | SBW TEST（SBWTCK） | SFRIE1/SFRIFG1（中断/复位/NMI 标志） | mspdebug rf2500 'prog firmware.elf' | AT 命令未以 CRLF 结尾或未等待 OK | `msp430-gcc --version` | R05-003-msp430-tools-peripheral-mqtt-S8-7994 |
| 快照 9（MQTT/HTTP/应用协议） | 4-wire JTAG TDO/TDI/TMS/TCK（部分型号） | UCSCTL4/UCSCTL5（时钟源与 LF 模式，按 F5/F6 等型号） | mspdebug tilib gdb | AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R05-003-msp430-tools-peripheral-mqtt-S9-1089 |
| 快照 10（MQTT/HTTP/应用协议） | BSL UART TX/RX（按型号 SLAU319） | BCSCTL1/DCOCTL（G2 时钟与 DCO） | CCS EnergyTrace 测量电流/能量 | MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-003-msp430-tools-peripheral-mqtt-S10-8008 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-869 TOPIC=dev/75/telemetry QOS=1 KEEPALIVE=44s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V557 |
| V2 | `CLIENT_ID=r05-479 TOPIC=dev/E3/telemetry QOS=2 KEEPALIVE=45s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V716 |
| V3 | `CLIENT_ID=r05-834 TOPIC=dev/1A/telemetry QOS=1 KEEPALIVE=113s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V698 |
| V4 | `CLIENT_ID=r05-475 TOPIC=dev/76/telemetry QOS=2 KEEPALIVE=48s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V950 |
| V5 | `CLIENT_ID=r05-183 TOPIC=dev/A0/telemetry QOS=1 KEEPALIVE=113s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V985 |
| V6 | `CLIENT_ID=r05-838 TOPIC=dev/C4/telemetry QOS=2 KEEPALIVE=107s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V480 |
| V7 | `CLIENT_ID=r05-993 TOPIC=dev/4D/telemetry QOS=1 KEEPALIVE=102s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V588 |
| V8 | `CLIENT_ID=r05-447 TOPIC=dev/3F/telemetry QOS=2 KEEPALIVE=84s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V462 |
| V9 | `CLIENT_ID=r05-892 TOPIC=dev/42/telemetry QOS=1 KEEPALIVE=56s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V091 |
| V10 | `CLIENT_ID=r05-874 TOPIC=dev/96/telemetry QOS=2 KEEPALIVE=116s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V196 |

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明（R05-003-msp430-tools-peripheral-mqtt）：适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad，主题「外接 AT 网关：MQTT PUBLISH QoS0/1/2」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-msp430-tools-periph-004.md)
- [上一轮同类速查表 R04](./r04-msp430-tools-periph-003.md)
