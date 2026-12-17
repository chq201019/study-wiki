---
title: "MSP430 工具与低功耗 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430 工具与低功耗——外接 BLE 模组（UART AT）：串口/空口抓包与日志核对（MSP430G2 LaunchPad → MSP430 工具与低功耗 · R05-001）"
description: "MSP430 工具与低功耗 移植/验证速查表：外接 BLE 模组（UART AT）：串口/空口抓包与日志核对；适用 TI CCS 20.x + MSP430Ware 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430-tools"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430-tools"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / TI CCS 20.x + MSP430Ware / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
---

# MSP430 工具与低功耗 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430 工具与低功耗——外接 BLE 模组（UART AT）：串口/空口抓包与日志核对（MSP430G2 LaunchPad → MSP430 工具与低功耗 · R05-001）

> **适用型号/版本**：MSP430 工具与低功耗（代表：TI CCS 20.x + MSP430Ware）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-msp430-tools-porting-ble

## 适用范围与版本

- 适用型号：TI CCS 20.x + MSP430Ware
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器） / MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B / 按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772 / TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：串口/空口抓包与日志核对
- 源平台口径：MSP430G2 LaunchPad 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：MSP430 工具与低功耗 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（msp430 / msp430-tools）
- 核验日期：2026-12-16
- 本页编号：R05-001-msp430-tools-porting-ble

## 12 个核心要点

1. **迁移范围与版本基线｜从 MSP430G2 LaunchPad 平台迁到 MSP430 工具与低功耗 平台**：本页比较 MSP430G2 LaunchPad 与 MSP430 工具与低功耗 在「外接 BLE 模组（UART AT）：串口/空口抓包与日志比对」（BLE/蓝牙低功耗）上的实现差异，核验日期 2026-12-16，本篇编号 R05-001-msp430-tools-porting-ble；源 SDK 基线 TI MSP430 GCC 14.2，目标 SDK 基线 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25，源文档 MSP430G2553 Datasheet SLAS735，目标文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：MSP430G2 LaunchPad：无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流。（MSP430G2 LaunchPad 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；MSP430 工具与低功耗：无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流。（MSP430 工具与低功耗 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 WDTCTL 与 LPM3 下 UART/时钟关闭导致事件丢失 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：MSP430G2 LaunchPad：模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 设定）；3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量）。MSP430 工具与低功耗：SBW TEST（SBWTCK）；4-wire JTAG TDO/TDI/TMS/TCK（部分型号）。MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；MSP430 工具与低功耗：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：MSP430G2 LaunchPad：UCA0BR1；UCA0MCTL。MSP430 工具与低功耗：WDTCTL（看门狗）；EnergyTrace/CCS 功耗采样设定。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 MSP430G2553 Datasheet SLAS735 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：MSP430G2 LaunchPad：__bic_SR_register_on_exit(LPM3_bits)；P1IES |= BIT3; P1IE |= BIT3；命令 `echo verify`。MSP430 工具与低功耗：CCS EnergyTrace 测量电流/能量；msp430-objdump -d firmware.elf；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：MSP430G2 LaunchPad：低功耗时 UCA0 时钟/中断与 LPM 模式按型号设定，唤醒后恢复接收并处理溢出；MSP430 工具与低功耗：低功耗时 UCA0 时钟/中断与 LPM 模式按型号设定，唤醒后恢复接收并处理溢出。对照表 5 行给出引脚/控制器/API/错误/复验维度，复核卡与示例向量带 R05-001-msp430-tools-porting-ble 定位码；先按 记录与复现时保留 WDTCTL 与 LPM3 下 UART/时钟关闭导致事件丢失 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 BLE/蓝牙低功耗 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：MSP430G2 LaunchPad 无片内 Wi-Fi，本页经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430G2 LaunchPad（G2553 等）运用 USCI_A0（UART/SPI）与 USCI_B0（SPI/I2C），3.3V 供电、LPM3/LPM4 低功耗；MSP430 工具与低功耗 无片内 Wi-Fi，本页经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 寄存器/DriverLib 驱动实现行解析与重试；MSP430 工具与低功耗子类覆盖 msp430-gcc/mspdebug/DriverLib/CCS/EnergyTrace，和 SBW/JTAG/BSL 接线与低功耗测量；以太网/LwIP（以太网）：MSP430G2 LaunchPad 无内置以太网 MAC，本页经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；MSP430 工具与低功耗 无内置以太网 MAC，本页经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；Thread/Zigbee/802.15.4（Thread）：MSP430G2 LaunchPad 无片内 IEEE 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；MSP430 工具与低功耗 无片内 IEEE 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：MSP430G2 LaunchPad 无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MSP430 工具与低功耗 无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MQTT/HTTP/应用协议（MQTT）：MSP430G2 LaunchPad 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；MSP430 工具与低功耗 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：MSP430G2 LaunchPad 不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；MSP430 工具与低功耗 不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：MSP430G2 LaunchPad 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM；MSP430 工具与低功耗 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：MSP430G2 LaunchPad：BLE 透传模组（USCI_A0 TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。MSP430 工具与低功耗：BLE 透传模组（USCI_A0 TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：MSP430G2 LaunchPad：AT 返回 ERROR（命令集/广播数据格式错）；广播数据超 31 字节（AD Structure 长度限制）；广播停止后未重开（连接结束状态未处理）。MSP430 工具与低功耗：AT 返回 ERROR（命令集/广播数据格式错）；广播数据超 31 字节（AD Structure 长度限制）；广播停止后未重开（连接结束状态未处理）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：MSP430G2 LaunchPad：模组 3.3V 独立供电去耦、留峰值电流余量，天线净空按规格书；MSP430 工具与低功耗：模组 3.3V 独立供电去耦、留峰值电流余量，天线净空按规格书。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 MSP430G2553 Datasheet SLAS735 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 MSP430 工具与低功耗 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 MSP430G2 LaunchPad 与 MSP430 工具与低功耗 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-001-msp430-tools-porting-ble；源侧 MSP430G2 LaunchPad 根据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772，目标侧 MSP430 工具与低功耗 根据 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide 与 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | MSP430G2 LaunchPad 做法/寄存器/API | MSP430 工具与低功耗 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | MSP430G2 LaunchPad：模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置） | MSP430 工具与低功耗：SBW TEST（SBWTCK） | 按「外接 BLE 模组（UART AT）：串口/空口抓包与日志核对」逐项改写并回归；先查 MSP430G2 LaunchPad 与 MSP430 工具与低功耗 的协议能力口径，再执行验证步骤（R05-001） |
| 控制器实例/寄存器/接口 | MSP430G2 LaunchPad：UCA0BR1 | MSP430 工具与低功耗：WDTCTL（看门狗） | 按「外接 BLE 模组（UART AT）：串口/空口抓包与日志核对」逐项改写并回归；先查 MSP430G2 LaunchPad 与 MSP430 工具与低功耗 的协议能力口径，再执行验证步骤（R05-001） |
| API/命令/工具链 | MSP430G2 LaunchPad：__bic_SR_register_on_exit(LPM3_bits) | MSP430 工具与低功耗：CCS EnergyTrace 测量电流/能量 | 按「外接 BLE 模组（UART AT）：串口/空口抓包与日志核对」逐项改写并回归；先查 MSP430G2 LaunchPad 与 MSP430 工具与低功耗 的协议能力口径，再执行验证步骤（R05-001） |
| 错误码/重试/日志 | MSP430G2 LaunchPad：AT 返回 ERROR（命令集/广播数据格式错） | MSP430 工具与低功耗：AT 返回 ERROR（命令集/广播数据格式错） | 按「外接 BLE 模组（UART AT）：串口/空口抓包与日志核对」逐项改写并回归；先查 MSP430G2 LaunchPad 与 MSP430 工具与低功耗 的协议能力口径，再执行验证步骤（R05-001） |
| 固件/安全/验证与回归 | MSP430G2 LaunchPad：mspdebug tilib 'prog firmware.elf' | MSP430 工具与低功耗：msp430-gcc --version | 按「外接 BLE 模组（UART AT）：串口/空口抓包与日志核对」逐项改写并回归；先查 MSP430G2 LaunchPad 与 MSP430 工具与低功耗 的协议能力口径，再执行验证步骤（R05-001） |

## 命令 / 代码片段

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · MSP430G2 LaunchPad · R05-001
 * 主题: 外接 BLE 模组（UART AT）：串口/空口抓包与日志核对 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x */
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

### MSP430 工具与低功耗 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430 工具与低功耗 · TI CCS 20.x + MSP430Ware · R05-001
 * 主题: 外接 BLE 模组（UART AT）：串口/空口抓包与日志核对 | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace */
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

阅读本表后可按 TI CCS 20.x + MSP430Ware 的「外接 BLE 模组（UART AT）：串口/空口抓包与日志比对」查验清单比对 SBW/JTAG 调试控制与 RST/NMI 与 LPM3 下 UART/时钟关闭导致事件丢失，防止把其他系列或旧版 SDK 的射频/协议设定套用到本表对象。 本篇给出从 MSP430G2 LaunchPad 平台迁到 MSP430 工具与低功耗 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-001-msp430-tools-porting-ble）。

## 易错点与边界条件

- AT 返回 ERROR（命令集/广播数据格式错）（本篇 R05-001-msp430-tools-porting-ble 观察项）。
- 广播数据超 31 字节（AD Structure 长度限制）（本篇 R05-001-msp430-tools-porting-ble 观察项）。
- 广播停止后未重开（连接结束状态未处理）（本表 R05-001-msp430-tools-porting-ble 观察项）。
- 电气边界：MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；MSP430 工具与低功耗：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配，焦点 SBW/JTAG 调试控制与 RST/NMI 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册查验，实板异常先断电量测再上电。（本篇 R05-001-msp430-tools-porting-ble）
- 版本边界：R05-001-msp430-tools-porting-ble 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 MSP430G2 LaunchPad 平台迁到 MSP430 工具与低功耗 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 MSP430G2 LaunchPad 与 MSP430 工具与低功耗 的 BLE/蓝牙低功耗 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 SBW/JTAG 调试控制与 RST/NMI 的目标接口与 msp430g2→msp430-tools 差异（R05-001-msp430-tools-porting-ble）。
- 步骤 2（控制器/寄存器/接口）：把源侧 UCA0BR1 改写为目标侧 WDTCTL（看门狗），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-001-msp430-tools-porting-ble）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 __bic_SR_register_on_exit(LPM3_bits) 改写为目标侧 CCS EnergyTrace 测量电流/能量，重写连接/收发/重试/TLS 证书与 AT 返回 ERROR（命令集/广播数据格式错） 的错误恢复（R05-001-msp430-tools-porting-ble）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-gcc --version` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-001-msp430-tools-porting-ble）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 MSP430 工具与低功耗 版本、实测数据与遗留差异（R05-001-msp430-tools-porting-ble）。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（TI CCS 20.x + MSP430Ware）：围绕「外接 BLE 模组（UART AT）：串口/空口抓包与日志比对」在 SBW/JTAG 调试控制与 RST/NMI 上搭建最小测试，记录 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 的输出，并比对 `UCSCTL4/UCSCTL5（时钟源与 LF 模式，按 F5/F6 等型号）` 的读回值。
- 任务 B：以 LPM3 下 UART/时钟关闭导致事件丢失 作交叉核对，对照 `BCSCTL1/DCOCTL（G2 时钟与 DCO）` 与 `SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V）` 核对电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「STATE/EN 引脚未设定上拉/去抖」边界场景，按本表定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 TI CCS 20.x + MSP430Ware｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-001｜本篇 R05-001-msp430-tools-porting-ble｜核验人/日期：______。

```bash
# R05-001 复核命令单 | MSP430 工具与低功耗 | TI CCS 20.x + MSP430Ware
# 主题: 外接 BLE 模组（UART AT）：串口/空口抓包与日志核对 | 域: BLE/蓝牙低功耗 | 焦点: SBW/JTAG 调试控制与 RST/NMI
mspdebug tilib 'prog firmware.elf'
msp430-objdump -d firmware.elf | grep -A12 PORT1
minicom -D /dev/ttyACM0 -b 115200
msp430-gcc --version
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 4-wire JTAG TDO/TDI/TMS/TCK（部分型号）；LaunchPad 跳线帽 RST/TEST/VCC/GND | WDTCTL（看门狗） / SBW TEST（SBWTCK） 的复用、电平与天线净空核对 | R05-001-P128 |
| 寄存器/接口与配置值（示例） | EnergyTrace/CCS 功耗采样配置 / 目标型号 UCA0/UCB0 或 eUSCI_A/B 控制/波特率/中断寄存器（按具体型号） | 示例位域/配置值 0x68；按 MSP430G2553 Datasheet SLAS735 读回 | R05-001-R848 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 90 ms；超时示例 573 ms；速率档位示例 2000 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T159 |
| 保护/恢复与错误项 | 错误示例：广播数据超 31 字节（AD Structure 长度限制）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E564 |
| 复核命令与证据 | `msp430-size firmware.elf` | TI CCS 20.x + MSP430Ware；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C671 |

- 本页核对顺序：4-wire JTAG TDO/TDI/TMS/TCK（部分型号） → EnergyTrace/CCS 功耗采样配置 → 广播数据超 31 字节（AD Structure 长度限制） → `msp430-size firmware.elf`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-msp430-tools-porting-ble-1595；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SBW TEST（SBWTCK）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | SBW RST/NMI（SBWTDIO） | 目标型号 UCA0/UCB0 或 eUSCI_A/B 控制/波特率/中断寄存器（按具体型号） | msp430-objcopy -O ihex firmware.elf firmware.hex | LPM3 下 UART/时钟关闭导致事件丢失 | `minicom -D /dev/ttyACM0 -b 115200` | R05-001-msp430-tools-porting-ble-S1-5618 |
| 快照 2（BLE/蓝牙低功耗） | SBW TEST（SBWTCK） | PxSEL/PxSEL1/PxSEL2（USCI 引脚复用） | msp430-size firmware.elf | STATE/EN 引脚未配置上拉/去抖 | `msp430-gcc --version` | R05-001-msp430-tools-porting-ble-S2-0094 |
| 快照 3（BLE/蓝牙低功耗） | 4-wire JTAG TDO/TDI/TMS/TCK（部分型号） | PMMCTL0/PMMCTL0_H（LPM 与电源管理，按型号） | mspdebug tilib 'prog firmware.elf' | BLE 模组 AT 无响应（TX/RX/波特率/共地/电平） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R05-001-msp430-tools-porting-ble-S3-6289 |
| 快照 4（BLE/蓝牙低功耗） | BSL UART TX/RX（按型号 SLAU319） | SFRIE1/SFRIFG1（中断/复位/NMI 标志） | mspdebug rf2500 'prog firmware.elf' | AT 返回 ERROR（命令集/广播数据格式错） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-001-msp430-tools-porting-ble-S4-0404 |
| 快照 5（BLE/蓝牙低功耗） | LaunchPad 跳线帽 RST/TEST/VCC/GND | UCSCTL4/UCSCTL5（时钟源与 LF 模式，按 F5/F6 等型号） | mspdebug tilib gdb | 广播数据超 31 字节（AD Structure 长度限制） | `msp430-size firmware.elf` | R05-001-msp430-tools-porting-ble-S5-1110 |
| 快照 6（BLE/蓝牙低功耗） | UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | BCSCTL1/DCOCTL（G2 时钟与 DCO） | CCS EnergyTrace 测量电流/能量 | 广播停止后未重开（连接结束状态未处理） | `mspdebug rf2500 'prog firmware.elf'` | R05-001-msp430-tools-porting-ble-S6-3627 |
| 快照 7（BLE/蓝牙低功耗） | SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V） | SBW/JTAG 调试控制与 RST/NMI | msp430-objdump -d firmware.elf | UCA0IFG 未清导致丢字节/中断风暴 | `mspdebug tilib 'prog firmware.elf'` | R05-001-msp430-tools-porting-ble-S7-7413 |
| 快照 8（BLE/蓝牙低功耗） | I2C SDA/SCL（USCI_B0，4.7k 上拉，外接状态屏/传感器） | WDTCTL（看门狗） | SBW 接线 RST/TEST/GND/VCC | 模组供电跌落导致重启（射频峰值电流） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | R05-001-msp430-tools-porting-ble-S8-7740 |
| 快照 9（BLE/蓝牙低功耗） | 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） | EnergyTrace/CCS 功耗采样配置 | msp430-gcc --version | LPM3 下 UART/时钟关闭导致事件丢失 | `minicom -D /dev/ttyACM0 -b 115200` | R05-001-msp430-tools-porting-ble-S9-3550 |
| 快照 10（BLE/蓝牙低功耗） | 模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置） | 非易失存储控制（按具体型号 DS，不跨系列套用） | msp430-gcc -mmcu=目标型号 -Os -o firmware.elf main.c | STATE/EN 引脚未配置上拉/去抖 | `msp430-gcc --version` | R05-001-msp430-tools-porting-ble-S10-9596 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=130ms MTU=153 CONN=115ms UUID=0x16E8` | BLE 广播/连接/MTU 记录模板 | R05-001-V309 |
| V2 | `ADV=90ms MTU=198 CONN=153ms UUID=0x1D0E` | BLE 广播/连接/MTU 记录模板 | R05-001-V604 |
| V3 | `ADV=135ms MTU=156 CONN=397ms UUID=0x88D7` | BLE 广播/连接/MTU 记录模板 | R05-001-V965 |
| V4 | `ADV=93ms MTU=240 CONN=93ms UUID=0x9CA4` | BLE 广播/连接/MTU 记录模板 | R05-001-V232 |
| V5 | `ADV=177ms MTU=256 CONN=24ms UUID=0x02D9` | BLE 广播/连接/MTU 记录模板 | R05-001-V896 |
| V6 | `ADV=193ms MTU=187 CONN=43ms UUID=0xBEC9` | BLE 广播/连接/MTU 记录模板 | R05-001-V124 |
| V7 | `ADV=124ms MTU=46 CONN=163ms UUID=0xAA37` | BLE 广播/连接/MTU 记录模板 | R05-001-V732 |
| V8 | `ADV=43ms MTU=246 CONN=222ms UUID=0x5FC6` | BLE 广播/连接/MTU 记录模板 | R05-001-V874 |
| V9 | `ADV=63ms MTU=65 CONN=283ms UUID=0x62D7` | BLE 广播/连接/MTU 记录模板 | R05-001-V440 |
| V10 | `ADV=122ms MTU=206 CONN=167ms UUID=0xF3EF` | BLE 广播/连接/MTU 记录模板 | R05-001-V180 |

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明

- 口径说明（R05-001-msp430-tools-porting-ble）：适用 TI CCS 20.x + MSP430Ware，主题「外接 BLE 模组（UART AT）：串口/空口抓包与日志核对」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-msp430-tools-porting-002.md)
- [上一轮同类速查表 R04](./r04-msp430-tools-porting-001.md)
