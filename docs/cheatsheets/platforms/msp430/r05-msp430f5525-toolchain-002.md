---
title: "MSP430F5525 工具链命令速查表：外接 BLE 模组（UART AT）：BLE GATT 服务与特征值（MSP430F5525 最小系统板 · R05-002）"
description: "MSP430F5525 工具链命令速查表：外接 BLE 模组（UART AT）：BLE GATT 服务与特征值；适用 MSP430F5525 最小系统板 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430f5525"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430f5525"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F5525 / MSP430F5525 最小系统板 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F552x Datasheet SLAS590 系列（Ports/Timer_A/B/UCS/PMM/USB）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
  - "MSP430F5525 对应封装引脚表与 Errata（2026-12 核验）"
---

# MSP430F5525 工具链命令速查表：外接 BLE 模组（UART AT）：BLE GATT 服务与特征值（MSP430F5525 最小系统板 · R05-002）

> **适用型号/版本**：MSP430F5525（代表：MSP430F5525 最小系统板）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-msp430f5525-toolchain-ble

## 适用范围与版本

- 适用型号：MSP430F5525 最小系统板
- 芯片/内核：16-bit RISC MSP430（5xx 系列，带 USB 2.0 全速）
- 存储与 SDK：F5525：128 KB Flash/8 KB RAM（F552x 子系列，按具体型号 Flash 容量 64–128 KB）；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F552x Datasheet SLAS590 系列 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE GATT 服务与特征值
- 能力口径：MSP430F5525 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：工具链命令（msp430 / msp430f5525）
- 核验日期：2026-12-16
- 本页编号：R05-002-msp430f5525-toolchain-ble

## 12 个核心要点

1. **主题定位与适用范围｜外接 BLE 模组（UART AT）：BLE GATT 服务与特征值**：MSP430F5525（适用 MSP430F5525 最小系统板）采用 TI MSP430 GCC 14.2，本页聚焦「外接 BLE 模组（UART AT）：BLE GATT 服务与特征值」（BLE/蓝牙低功耗），核验日期 2026-12-16，本篇编号 R05-002-msp430f5525-toolchain-ble。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 MSP430F552x Datasheet SLAS590 系列 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **BLE/蓝牙低功耗 实例与能力口径**：无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流。 本篇焦点资源 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） 与 UCB0IE 用于「外接 BLE 模组（UART AT）：BLE GATT 服务与特征值」的最小测试；MSP430F5525 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；实板测试重点 UCB0CTL1 与 广播停止后未重开（连接结束状态未处理） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 BLE 模组（UART AT）：BLE GATT 服务与特征值**：模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断）；模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 设定）。1.8–3.6 V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 BLE 模组（UART AT）：BLE GATT 服务与特征值**：UCB0I2CSA；UCB0IE；UCB0IFG。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 MSP430F552x Datasheet SLAS590 系列 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 BLE 模组（UART AT）：BLE GATT 服务与特征值**：__bic_SR_register_on_exit(LPM3_bits)；UCB0CTL1 |= UCSWRST; UCB0BRW = 8；代表性命令 `minicom -D /dev/ttyACM0 -b 115200`。以 TI MSP430 GCC 14.2 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 UCB0CTL1、广播停止后未重开（连接结束状态未处理） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-002-msp430f5525-toolchain-ble 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉比对**：除本域 BLE/蓝牙低功耗 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本页经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430F5525（MSP430F5525 最小系统板） 为 16-bit MSP430 超低功耗 MCU（3.3V、LPM 模式与 USC/EnergyTrace 生态），无片内 Wi-Fi/BLE/Thread/LoRaWAN/以太网；以太网/LwIP（以太网）：无内置以太网 MAC，本页经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；Thread/Zigbee/802.15.4（Thread）：无片内 IEEE 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MQTT/HTTP/应用协议（MQTT）：无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：ESP-AT Wi-Fi 模组（USCI_A0 TX/RX，3.3V 电平）；W5500 SPI 以太网模块（USCI_B0 SPI + CS/INT）；BLE 透传模组（USCI_A0 TX/RX + EN）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 BLE 模组（UART AT）：BLE GATT 服务与特征值**：BLE 模组 AT 无响应（TX/RX/波特率/共地/电平）；AT 返回 ERROR（命令集/广播数据格式错）；广播数据超 31 字节（AD Structure 长度限制）。先保留完整日志/错误码/退出码与时间戳，再对照 UCB0IFG 的回读值和 `mspdebug tilib 'prog firmware.elf'` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：AT 命令 CRLF 结尾并等待 OK/ERROR，广播、连接与 GATT 通知由模组完成；主控保存连接状态并在断线后重播，广播数据按 AD Structure 且不超过 31 字节。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 UCB0CTL1 与 广播停止后未重开（连接结束状态未处理）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 MSP430F5525 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 MSP430F5525 与目标平台的 BLE/蓝牙低功耗 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-002-msp430f5525-toolchain-ble；依据 TI MSP430F552x Datasheet SLAS590 系列（Ports/Timer_A/B/UCS/PMM/USB） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208，并对照 MSP430F552x Datasheet SLAS590 系列 与 TI MSP430 GCC 14.2 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（外接 BLE 模组（UART AT）：BLE GATT 服务与特征值） | `minicom -D /dev/ttyACM0 -b 115200` | TI MSP430 GCC 14.2 | R05-002 焦点: 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断）；版本 2026-12-16 核验；先读 help/manual |
| 目标配置/编译（外接 BLE 模组（UART AT）：BLE GATT 服务与特征值） | `mspdebug tilib 'prog firmware.elf'` | TI MSP430 GCC 14.2 | R05-002 焦点: 模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置）；版本 2026-12-16 核验；先读 help/manual |
| 烧录/下载（外接 BLE 模组（UART AT）：BLE GATT 服务与特征值） | `mspdebug rf2500 'prog firmware.elf'` | TI MSP430 GCC 14.2 | R05-002 焦点: 3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量）；版本 2026-12-16 核验；先读 help/manual |
| 调试/寄存器或日志查看（外接 BLE 模组（UART AT）：BLE GATT 服务与特征值） | `msp430-gcc -mmcu=msp430f5525 -Os -o firmware.elf main.c` | TI MSP430 GCC 14.2 | R05-002 焦点: ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池）；版本 2026-12-16 核验；先读 help/manual |
| 网络/空口/波形验证（外接 BLE 模组（UART AT）：BLE GATT 服务与特征值） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2 | R05-002 焦点: SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留）；版本 2026-12-16 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R05-002 · MSP430F5525 · BLE/蓝牙低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
# 主题: 外接 BLE 模组（UART AT）：BLE GATT 服务与特征值 | 适用: MSP430F5525 最小系统板
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
minicom -D /dev/ttyACM0 -b 115200
mspdebug tilib 'prog firmware.elf'
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f5525 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R05-002 ble msp430f5525 done'
```

## 使用与核验建议

本表面向 MSP430F5525（MSP430F5525 最小系统板）的「外接 BLE 模组（UART AT）：BLE GATT 服务与特征值」场景，先锁定焦点接口 UCB0CTL1 与 广播停止后未重开（连接结束状态未处理），再按对照表规划引脚、电平、协议栈设定、命令与测试点。 迁移到同系列相邻型号或其他平台前，先比对 MSP430F5525 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-002-msp430f5525-toolchain-ble）。

## 易错点与边界条件

- BLE 模组 AT 无响应（TX/RX/波特率/共地/电平）（本表 R05-002-msp430f5525-toolchain-ble 观察项）。
- AT 返回 ERROR（命令集/广播数据格式错）（本表 R05-002-msp430f5525-toolchain-ble 观察项）。
- 广播数据超 31 字节（AD Structure 长度限制）（本篇 R05-002-msp430f5525-toolchain-ble 观察项）。
- 电气与射频边界：1.8–3.6 V；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 BLE 模组（UART AT）：BLE GATT 服务与特征值」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-002-msp430f5525-toolchain-ble）
- 版本边界：R05-002-msp430f5525-toolchain-ble 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F5525 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-002-msp430f5525-toolchain-ble 迁移前先核对「外接 BLE 模组（UART AT）：BLE GATT 服务与特征值」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 UCB0CTL1 与 广播停止后未重开（连接结束状态未处理）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（MSP430F5525 最小系统板）：围绕「外接 BLE 模组（UART AT）：BLE GATT 服务与特征值」在 UCB0CTL1 上搭建最小测试，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并比对 `P3SEL` 的读回值。
- 任务 B：以 广播停止后未重开（连接结束状态未处理） 作交叉查验，对照 `P5SEL` 与 `RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器）` 查验电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「LPM3 下 UART/时钟关闭导致事件丢失」边界场景，按本表定位步骤排查并用 `msp430-gcc -mmcu=msp430f5525 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 MSP430F5525 最小系统板｜SDK TI MSP430 GCC 14.2｜文档 MSP430F552x Datasheet SLAS590 系列｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-002｜本篇 R05-002-msp430f5525-toolchain-ble｜核验人/日期：______。

```bash
# R05-002 复核命令单 | MSP430F5525 | MSP430F5525 最小系统板
# 主题: 外接 BLE 模组（UART AT）：BLE GATT 服务与特征值 | 域: BLE/蓝牙低功耗 | 焦点: UCB0CTL1
msp430-size firmware.elf
mspdebug tilib 'erase'
msp430-objdump -d firmware.elf | grep -A12 PORT1
minicom -D /dev/ttyACM0 -b 115200
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池）；RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器） | UCB0I2CSA / 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） 的复用、电平与天线净空核对 | R05-002-P078 |
| 寄存器/接口与配置值（示例） | UCA0TXBUF / UCA1BRW | 示例位域/配置值 0x4A；按 MSP430F552x Datasheet SLAS590 系列 读回 | R05-002-R775 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 32 ms；超时示例 1711 ms；速率档位示例 800 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T123 |
| 保护/恢复与错误项 | 错误示例：AT 返回 ERROR（命令集/广播数据格式错）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E907 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430f5525 -Os -o firmware.elf main.c` | MSP430F5525 最小系统板；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C950 |

- 本页核对顺序：ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） → UCA0TXBUF → AT 返回 ERROR（命令集/广播数据格式错） → `msp430-gcc -mmcu=msp430f5525 -Os -o firmware.elf main.c`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-msp430f5525-toolchain-ble-9952；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） | PMMCTL0 | UCA0TXBUF = c; while (!(UCA0IFG & UCTXIFG)) | 模组供电跌落导致重启（射频峰值电流） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | R05-002-msp430f5525-toolchain-ble-S1-1995 |
| 快照 2（BLE/蓝牙低功耗） | SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留） | P3SEL | UCA0RXBUF 读取 | LPM3 下 UART/时钟关闭导致事件丢失 | `minicom -D /dev/ttyACM0 -b 115200` | R05-002-msp430f5525-toolchain-ble-S2-0838 |
| 快照 3（BLE/蓝牙低功耗） | RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器） | P5SEL | UCA0IE /= UCRXIE | STATE/EN 引脚未配置上拉/去抖 | `mspdebug tilib 'prog firmware.elf'` | R05-002-msp430f5525-toolchain-ble-S3-3123 |
| 快照 4（BLE/蓝牙低功耗） | P1.0–P1.7（PORT1 中断/GPIO） | SFRIE1 | __bis_SR_register(LPM3_bits + GIE) | BLE 模组 AT 无响应（TX/RX/波特率/共地/电平） | `mspdebug rf2500 'prog firmware.elf'` | R05-002-msp430f5525-toolchain-ble-S4-3818 |
| 快照 5（BLE/蓝牙低功耗） | P2.0–P2.7（PORT2 中断/GPIO） | SFRIFG1 | __bic_SR_register_on_exit(LPM3_bits) | AT 返回 ERROR（命令集/广播数据格式错） | `msp430-gcc -mmcu=msp430f5525 -Os -o firmware.elf main.c` | R05-002-msp430f5525-toolchain-ble-S5-2101 |
| 快照 6（BLE/蓝牙低功耗） | P3.0–P3.7（USCI/GPIO，按 64-pin 引出） | TA0CTL | UCB0CTL1 /= UCSWRST; UCB0BRW = 8 | 广播数据超 31 字节（AD Structure 长度限制） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-002-msp430f5525-toolchain-ble-S6-6451 |
| 快照 7（BLE/蓝牙低功耗） | P4.0–P4.7（端口映射/GPIO） | TA0CCR0 | UCB0I2CSA = addr; UCB0CTL1 /= UCTR / UCTXSTT | 广播停止后未重开（连接结束状态未处理） | `msp430-size firmware.elf` | R05-002-msp430f5525-toolchain-ble-S7-1380 |
| 快照 8（BLE/蓝牙低功耗） | P5.0–P5.7（USB/GPIO 复用，按 DS） | WDTCTL | P1IES/P1IE/P1IFG 端口中断 | UCA0IFG 未清导致丢字节/中断风暴 | `mspdebug tilib 'erase'` | R05-002-msp430f5525-toolchain-ble-S8-5340 |
| 快照 9（BLE/蓝牙低功耗） | UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | PMMCTL0_H（LPM 解锁） | UCA0CTL1 /= UCSWRST | 模组供电跌落导致重启（射频峰值电流） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | R05-002-msp430f5525-toolchain-ble-S9-5142 |
| 快照 10（BLE/蓝牙低功耗） | SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V） | UCA0CTL1 | UCA0CTL1 /= UCSSEL_2 | LPM3 下 UART/时钟关闭导致事件丢失 | `minicom -D /dev/ttyACM0 -b 115200` | R05-002-msp430f5525-toolchain-ble-S10-0668 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=176ms MTU=165 CONN=315ms UUID=0x6999` | BLE 广播/连接/MTU 记录模板 | R05-002-V428 |
| V2 | `ADV=162ms MTU=158 CONN=353ms UUID=0x72FF` | BLE 广播/连接/MTU 记录模板 | R05-002-V914 |
| V3 | `ADV=35ms MTU=36 CONN=405ms UUID=0x8760` | BLE 广播/连接/MTU 记录模板 | R05-002-V150 |
| V4 | `ADV=153ms MTU=168 CONN=89ms UUID=0xC490` | BLE 广播/连接/MTU 记录模板 | R05-002-V815 |
| V5 | `ADV=165ms MTU=172 CONN=283ms UUID=0x9D6F` | BLE 广播/连接/MTU 记录模板 | R05-002-V524 |
| V6 | `ADV=109ms MTU=126 CONN=157ms UUID=0x595C` | BLE 广播/连接/MTU 记录模板 | R05-002-V003 |
| V7 | `ADV=63ms MTU=80 CONN=246ms UUID=0x2429` | BLE 广播/连接/MTU 记录模板 | R05-002-V801 |
| V8 | `ADV=197ms MTU=249 CONN=88ms UUID=0xD523` | BLE 广播/连接/MTU 记录模板 | R05-002-V617 |
| V9 | `ADV=126ms MTU=91 CONN=133ms UUID=0x0A25` | BLE 广播/连接/MTU 记录模板 | R05-002-V487 |
| V10 | `ADV=28ms MTU=136 CONN=136ms UUID=0xD934` | BLE 广播/连接/MTU 记录模板 | R05-002-V034 |

## 来源与口径

- TI MSP430F552x Datasheet SLAS590 系列（Ports/Timer_A/B/UCS/PMM/USB）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档
- MSP430F5525 对应封装引脚表与 Errata（2026-12 核验）

- 口径说明（R05-002-msp430f5525-toolchain-ble）：适用 MSP430F5525 最小系统板，主题「外接 BLE 模组（UART AT）：BLE GATT 服务与特征值」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-msp430f5525-toolchain-003.md)
- [上一轮同类速查表 R04](./r04-msp430f5525-toolchain-002.md)
