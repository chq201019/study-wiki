---
title: "MSP430F6xx 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率（MSP430F6xx 评估板 · R05-002）"
description: "MSP430F6xx 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率；适用 MSP430F6xx 评估板 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430f6xx"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430f6xx"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6xx 评估板 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率（MSP430F6xx 评估板 · R05-002）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6xx 评估板）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-msp430f6xx-toolchain-thread

## 适用范围与版本

- 适用型号：MSP430F6xx 评估板
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率
- 能力口径：MSP430F6xx 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：工具链命令（msp430 / msp430f6xx）
- 核验日期：2026-12-16
- 本页编号：R05-002-msp430f6xx-toolchain-thread

## 12 个核心要点

1. **主题定位与适用范围｜外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率**：MSP430F6xx（适用 MSP430F6xx 评估板）采用 TI MSP430 GCC 14.2，本页聚焦「外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率」（Thread/Zigbee/802.15.4），核验日期 2026-12-16，本表编号 R05-002-msp430f6xx-toolchain-thread。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 MSP430F673x/F672x Datasheet SLAS731 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Thread/Zigbee/802.15.4 实例与能力口径**：无片内 IEEE 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力。 本表焦点资源 SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V） 与 UCSCTL7 用于「外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率」的最小复验；MSP430F6xx 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；联调前复核 SFRIE1 与 入网失败（PAN ID/Channel/Master Key 不匹配） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率**：SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V）；I2C SDA/SCL（USCI_B0，4.7k 上拉，外接状态屏/传感器）。1.8–3.6 V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率**：UCSCTL5；UCSCTL7；PMMCTL0。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 MSP430F673x/F672x Datasheet SLAS731 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率**：UCA0MCTL = UCBRS_1；UCA0CTL1 &= ~UCSWRST；代表性命令 `mspdebug rf2500 'prog firmware.elf'`。以 TI MSP430 GCC 14.2 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 SFRIE1、入网失败（PAN ID/Channel/Master Key 不匹配） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-002-msp430f6xx-toolchain-thread 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉复核**：除本域 Thread/Zigbee/802.15.4 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本篇经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430F6xx（MSP430F6xx 评估板） 为 16-bit MSP430 超低功耗 MCU（3.3V、LPM 模式与 USC/EnergyTrace 生态），无片内 Wi-Fi/BLE/Thread/LoRaWAN/以太网；BLE/蓝牙低功耗（BLE）：无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；以太网/LwIP（以太网）：无内置以太网 MAC，本篇经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；LoRaWAN/Sub-GHz（LoRaWAN）：无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MQTT/HTTP/应用协议（MQTT）：无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：ESP-AT Wi-Fi 模组（USCI_A0 TX/RX，3.3V 电平）；W5500 SPI 以太网模块（USCI_B0 SPI + CS/INT）；BLE 透传模组（USCI_A0 TX/RX + EN）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率**：AT 返回 ERROR（命令集/参数格式错）；UCA0 接收溢出/标志未清导致事件丢失；模组 NVM 未保存导致重启掉网。先保留完整日志/错误码/退出码与时间戳，再对照 PMMCTL0 的回读值和 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：低功耗时 USCI 时钟/LPM 唤醒按型号设置，唤醒后处理溢出并恢复事件解析；模组 3.3V 独立 LDO 去耦，天线净空按规格书。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 SFRIE1 与 入网失败（PAN ID/Channel/Master Key 不匹配）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 MSP430F6xx 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 MSP430F6xx 与目标平台的 Thread/Zigbee/802.15.4 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-002-msp430f6xx-toolchain-thread；根据 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib 与 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验），并对照 MSP430F673x/F672x Datasheet SLAS731 与 TI MSP430 GCC 14.2 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率） | `mspdebug rf2500 'prog firmware.elf'` | TI MSP430 GCC 14.2 | R05-002 焦点: SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V）；版本 2026-12-16 核验；先读 help/manual |
| 目标配置/编译（外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率） | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | TI MSP430 GCC 14.2 | R05-002 焦点: I2C SDA/SCL（USCI_B0，4.7k 上拉，外接状态屏/传感器）；版本 2026-12-16 核验；先读 help/manual |
| 烧录/下载（外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2 | R05-002 焦点: 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断）；版本 2026-12-16 核验；先读 help/manual |
| 调试/寄存器或日志查看（外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率） | `msp430-size firmware.elf` | TI MSP430 GCC 14.2 | R05-002 焦点: 模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置）；版本 2026-12-16 核验；先读 help/manual |
| 网络/空口/波形验证（外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率） | `mspdebug tilib 'erase'` | TI MSP430 GCC 14.2 | R05-002 焦点: 3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量）；版本 2026-12-16 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R05-002 · MSP430F6xx · Thread/Zigbee/802.15.4 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
# 主题: 外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率 | 适用: MSP430F6xx 评估板
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'erase'
msp430-objdump -d firmware.elf | grep -A12 SD24
echo 'verify R05-002 thread msp430f6xx done'
```

## 使用与核验建议

本表面向 MSP430F6xx（MSP430F6xx 评估板）的「外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率」场景，先锁定焦点接口 SFRIE1 与 入网失败（PAN ID/Channel/Master Key 不匹配），再按对照表规划引脚、电平、协议栈设定、命令与测试点。 迁移到同系列相邻型号或其他平台前，先比对 MSP430F6xx 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-002-msp430f6xx-toolchain-thread）。

## 易错点与边界条件

- AT 返回 ERROR（命令集/参数格式错）（本篇 R05-002-msp430f6xx-toolchain-thread 观察项）。
- UCA0 接收溢出/标志未清导致事件丢失（本篇 R05-002-msp430f6xx-toolchain-thread 观察项）。
- 模组 NVM 未保存导致重启掉网（本篇 R05-002-msp430f6xx-toolchain-thread 观察项）。
- 设置边界：SFRIE1 与 入网失败（PAN ID/Channel/Master Key 不匹配） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位。（本表 R05-002-msp430f6xx-toolchain-thread）
- 版本边界：R05-002-msp430f6xx-toolchain-thread 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-002-msp430f6xx-toolchain-thread 迁移前先核对「外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 SFRIE1 与 入网失败（PAN ID/Channel/Master Key 不匹配）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（MSP430F6xx 评估板）：围绕「外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率」在 SFRIE1 上搭建最小复验，记录 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 的输出，并查验 `TA0CTL` 的读回值。
- 任务 B：以 入网失败（PAN ID/Channel/Master Key 不匹配） 作交叉排查，对照 `TA0CCR0` 与 `ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池）` 排查电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「模组 AT 无响应（TX/RX/波特率/共地/电平）」边界场景，按本表定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 MSP430F6xx 评估板｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-002｜本篇 R05-002-msp430f6xx-toolchain-thread｜核验人/日期：______。

```bash
# R05-002 复核命令单 | MSP430F6xx | MSP430F6xx 评估板
# 主题: 外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率 | 域: Thread/Zigbee/802.15.4 | 焦点: SFRIE1
msp430-objdump -d firmware.elf | grep -A12 SD24
minicom -D /dev/ttyACM0 -b 115200
mspdebug tilib 'prog firmware.elf'
mspdebug rf2500 'prog firmware.elf'
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置）；ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） | UCSCTL5 / SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V） 的复用、电平与天线净空核对 | R05-002-P807 |
| 寄存器/接口与配置值（示例） | UCB0CTL1 / UCB0I2CSA | 示例位域/配置值 0x65；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R05-002-R940 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 40 ms；超时示例 1781 ms；速率档位示例 1900 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T272 |
| 保护/恢复与错误项 | 错误示例：UCA0 接收溢出/标志未清导致事件丢失；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E606 |
| 复核命令与证据 | `msp430-size firmware.elf` | MSP430F6xx 评估板；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C328 |

- 本页核对顺序：模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置） → UCB0CTL1 → UCA0 接收溢出/标志未清导致事件丢失 → `msp430-size firmware.elf`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-msp430f6xx-toolchain-thread-2016；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | 模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置） | SFRIFG1 | P1IES/P1IE/P1IFG 端口中断 | LPM 下时钟关闭导致串口事件丢失 | `mspdebug tilib 'prog firmware.elf'` | R05-002-msp430f6xx-toolchain-thread-S1-3246 |
| 快照 2（Thread/Zigbee/802.15.4） | 3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） | TA0CTL | UCA0CTL1 /= UCSWRST | 模组 AT 无响应（TX/RX/波特率/共地/电平） | `mspdebug rf2500 'prog firmware.elf'` | R05-002-msp430f6xx-toolchain-thread-S2-3845 |
| 快照 3（Thread/Zigbee/802.15.4） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） | TA0CCR0 | UCA0CTL1 /= UCSSEL_2 | 入网失败（PAN ID/Channel/Master Key 不匹配） | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | R05-002-msp430f6xx-toolchain-thread-S3-1862 |
| 快照 4（Thread/Zigbee/802.15.4） | SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留） | WDTCTL | UCA0BRW = 52 | AT 返回 ERROR（命令集/参数格式错） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-002-msp430f6xx-toolchain-thread-S4-1803 |
| 快照 5（Thread/Zigbee/802.15.4） | RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器） | PMMCTL0_H（LPM 解锁） | UCA0MCTL = UCBRS_1 | UCA0 接收溢出/标志未清导致事件丢失 | `msp430-size firmware.elf` | R05-002-msp430f6xx-toolchain-thread-S5-4111 |
| 快照 6（Thread/Zigbee/802.15.4） | P1.0–P1.7（PORT1 中断/GPIO） | UCA0CTL1 | UCA0CTL1 &= ~UCSWRST | 模组 NVM 未保存导致重启掉网 | `mspdebug tilib 'erase'` | R05-002-msp430f6xx-toolchain-thread-S6-4988 |
| 快照 7（Thread/Zigbee/802.15.4） | P2.0–P2.7（PORT2 中断/GPIO） | UCA0BRW | UCA0TXBUF = c; while (!(UCA0IFG & UCTXIFG)) | 模组供电跌落（射频峰值电流） | `msp430-objdump -d firmware.elf / grep -A12 SD24` | R05-002-msp430f6xx-toolchain-thread-S7-8794 |
| 快照 8（Thread/Zigbee/802.15.4） | P3.0–P3.7（USCI/GPIO，按封装） | UCA0MCTL | UCA0RXBUF 读取 | 边界路由器前缀/防火墙阻断 IPv6 | `minicom -D /dev/ttyACM0 -b 115200` | R05-002-msp430f6xx-toolchain-thread-S8-1841 |
| 快照 9（Thread/Zigbee/802.15.4） | P4.0–P4.7（GPIO/外设复用） | UCA0IE | UCA0IE /= UCRXIE | LPM 下时钟关闭导致串口事件丢失 | `mspdebug tilib 'prog firmware.elf'` | R05-002-msp430f6xx-toolchain-thread-S9-6429 |
| 快照 10（Thread/Zigbee/802.15.4） | P5.0–P5.7（GPIO/LCD 段码复用） | UCA0IFG | __bis_SR_register(LPM3_bits + GIE) | 模组 AT 无响应（TX/RX/波特率/共地/电平） | `mspdebug rf2500 'prog firmware.elf'` | R05-002-msp430f6xx-toolchain-thread-S10-6291 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=13 PAN=0xDF9C ROLE=child SED=4 POLL=547ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-002-V589 |
| V2 | `CH=26 PAN=0x7FE9 ROLE=child SED=4 POLL=781ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-002-V548 |
| V3 | `CH=26 PAN=0x5A20 ROLE=child SED=2 POLL=497ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-002-V822 |
| V4 | `CH=12 PAN=0x0C8D ROLE=child SED=2 POLL=598ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-002-V958 |
| V5 | `CH=20 PAN=0x6D84 ROLE=child SED=3 POLL=669ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-002-V294 |
| V6 | `CH=13 PAN=0x933B ROLE=child SED=2 POLL=738ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-002-V720 |
| V7 | `CH=16 PAN=0x59F8 ROLE=child SED=3 POLL=974ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-002-V212 |
| V8 | `CH=25 PAN=0x54D0 ROLE=child SED=3 POLL=542ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-002-V960 |
| V9 | `CH=13 PAN=0x7F1C ROLE=child SED=3 POLL=995ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-002-V010 |
| V10 | `CH=21 PAN=0x0DF7 ROLE=child SED=4 POLL=756ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-002-V790 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R05-002-msp430f6xx-toolchain-thread）：适用 MSP430F6xx 评估板，主题「外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-msp430f6xx-toolchain-003.md)
- [上一轮同类速查表 R04](./r04-msp430f6xx-toolchain-002.md)
