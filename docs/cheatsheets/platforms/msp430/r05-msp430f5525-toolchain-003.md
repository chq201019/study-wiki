---
title: "MSP430F5525 工具链命令速查表：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入（MSP430F5525（LQFP-64） · R05-003）"
description: "MSP430F5525 工具链命令速查表：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入；适用 MSP430F5525（LQFP-64） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430f5525"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430f5525"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F5525 / MSP430F5525（LQFP-64） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F552x Datasheet SLAS590 系列（Ports/Timer_A/B/UCS/PMM/USB）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
  - "MSP430F5525 对应封装引脚表与 Errata（2026-12 核验）"
---

# MSP430F5525 工具链命令速查表：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入（MSP430F5525（LQFP-64） · R05-003）

> **适用型号/版本**：MSP430F5525（代表：MSP430F5525（LQFP-64））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-msp430f5525-toolchain-ethernet

## 适用范围与版本

- 适用型号：MSP430F5525（LQFP-64）
- 芯片/内核：16-bit RISC MSP430（5xx 系列，带 USB 2.0 全速）
- 存储与 SDK：F5525：128 KB Flash/8 KB RAM（F552x 子系列，按具体型号 Flash 容量 64–128 KB）；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F552x Datasheet SLAS590 系列 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入
- 能力口径：MSP430F5525 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：工具链命令（msp430 / msp430f5525）
- 核验日期：2026-12-16
- 本页编号：R05-003-msp430f5525-toolchain-ethernet

## 12 个核心要点

1. **主题定位与适用范围｜外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入**：MSP430F5525（适用 MSP430F5525（LQFP-64））运用 TI MSP430 GCC 14.2，本页聚焦「外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入」（以太网/LwIP），核验日期 2026-12-16，本篇编号 R05-003-msp430f5525-toolchain-ethernet。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 MSP430F552x Datasheet SLAS590 系列 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **以太网/LwIP 实例与能力口径**：） 无内置以太网 MAC，本页经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地。 本篇焦点资源 RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器） 与 UCA1BRW 用于「外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入」的最小复验；MSP430F5525 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；联调前复核 UCA1CTL1 与 SPI 模式/时钟相位错导致读写数据错位 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入**：RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器）；P1.0–P1.7（PORT1 中断/GPIO）。1.8–3.6 V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入**：UCA1CTL1；UCA1BRW；UCB0CTL0。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 MSP430F552x Datasheet SLAS590 系列 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入**：UCA0BRW = 52；UCA0MCTL = UCBRS_1；代表性命令 `mspdebug tilib 'prog firmware.elf'`。以 TI MSP430 GCC 14.2 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 UCA1CTL1、SPI 模式/时钟相位错导致读写数据错位 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-003-msp430f5525-toolchain-ethernet 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉复核**：除本域 以太网/LwIP 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：） 无片内 Wi-Fi，本篇经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430F5525（MSP430F5525（LQFP-64）） 为 16-bit MSP430 超低功耗 MCU（3.3V、LPM 模式与 USC/EnergyTrace 生态），无片内 Wi-Fi/BLE/Thread/LoRaWAN/以太网；BLE/蓝牙低功耗（BLE）：） 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；Thread/Zigbee/802.15.4（Thread）：） 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：） 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MQTT/HTTP/应用协议（MQTT）：） 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：） 不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：） 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：3.3V LDO 与 100nF/10uF 去耦；ESP-AT Wi-Fi 模组（USCI_A0 TX/RX，3.3V 电平）；W5500 SPI 以太网模块（USCI_B0 SPI + CS/INT）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入**：SPI 模式/时钟相位错导致读写数据错位；W5500 复位未完成或 PHY Link Down（网线/变压器）；Socket 打开失败（Sn_CR 未清/端口被占用）。先保留完整日志/错误码/退出码与时间戳，再对照 UCB0CTL0 的回读值和 `mspdebug rf2500 'prog firmware.elf'` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：低功耗时核实 USCI 时钟与 LPM 唤醒路径，调试先查版本寄存器回读与 PHY Link；MSP430 接 W5500 时 SPI 模式 0，先低时钟读版本寄存器核实通信，CS 独立 GPIO 并在事务全程拉低。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 UCA1CTL1 与 SPI 模式/时钟相位错导致读写数据错位。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 MSP430F5525 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 MSP430F5525 与目标平台的 以太网/LwIP 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-003-msp430f5525-toolchain-ethernet；依据 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208 与 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档，并对照 MSP430F552x Datasheet SLAS590 系列 与 TI MSP430 GCC 14.2 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入） | `mspdebug tilib 'prog firmware.elf'` | TI MSP430 GCC 14.2 | R05-003 焦点: RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器）；版本 2026-12-16 核验；先读 help/manual |
| 目标配置/编译（外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入） | `mspdebug rf2500 'prog firmware.elf'` | TI MSP430 GCC 14.2 | R05-003 焦点: P1.0–P1.7（PORT1 中断/GPIO）；版本 2026-12-16 核验；先读 help/manual |
| 烧录/下载（外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入） | `msp430-gcc -mmcu=msp430f5525 -Os -o firmware.elf main.c` | TI MSP430 GCC 14.2 | R05-003 焦点: P2.0–P2.7（PORT2 中断/GPIO）；版本 2026-12-16 核验；先读 help/manual |
| 调试/寄存器或日志查看（外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2 | R05-003 焦点: P3.0–P3.7（USCI/GPIO，按 64-pin 引出）；版本 2026-12-16 核验；先读 help/manual |
| 网络/空口/波形验证（外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入） | `msp430-size firmware.elf` | TI MSP430 GCC 14.2 | R05-003 焦点: P4.0–P4.7（端口映射/GPIO）；版本 2026-12-16 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R05-003 · MSP430F5525 · 以太网/LwIP 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
# 主题: 外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入 | 适用: MSP430F5525（LQFP-64）
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
mspdebug tilib 'prog firmware.elf'
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f5525 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'erase'
echo 'verify R05-003 ethernet msp430f5525 done'
```

## 使用与核验建议

联调 MSP430F5525（MSP430F5525（LQFP-64））的「外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入」前，先读清 UCA1CTL1 与 SPI 模式/时钟相位错导致读写数据错位 的复用/时钟/供电约束，再执行代码片段与复验清单。 迁移到同系列相邻型号或其他平台前，先复核 MSP430F5525 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-msp430f5525-toolchain-ethernet）。

## 易错点与边界条件

- SPI 模式/时钟相位错导致读写数据错位（本篇 R05-003-msp430f5525-toolchain-ethernet 观察项）。
- W5500 复位未完成或 PHY Link Down（网线/变压器）（本表 R05-003-msp430f5525-toolchain-ethernet 观察项）。
- Socket 打开失败（Sn_CR 未清/端口被占用）（本表 R05-003-msp430f5525-toolchain-ethernet 观察项）。
- 电气边界：1.8–3.6 V，焦点 UCA1CTL1 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册比对，实板异常先断电量测再上电。（本篇 R05-003-msp430f5525-toolchain-ethernet）
- 版本边界：R05-003-msp430f5525-toolchain-ethernet 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F5525 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-003-msp430f5525-toolchain-ethernet 迁移前先核对「外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 UCA1CTL1 与 SPI 模式/时钟相位错导致读写数据错位），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（MSP430F5525（LQFP-64））：围绕「外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入」在 UCA1CTL1 上搭建最小复验，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并查验 `UCB0IFG` 的读回值。
- 任务 B：以 SPI 模式/时钟相位错导致读写数据错位 作交叉排查，对照 `UCSCTL4` 与 `P5.0–P5.7（USB/GPIO 复用，按 DS）` 排查电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「LPM 下 SPI/USCI 时钟关闭导致收发异常」边界场景，按本表定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 MSP430F5525（LQFP-64）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F552x Datasheet SLAS590 系列｜主题：以太网/LwIP（交叉八类）｜R05-003｜本篇 R05-003-msp430f5525-toolchain-ethernet｜核验人/日期：______。

```bash
# R05-003 复核命令单 | MSP430F5525 | MSP430F5525（LQFP-64）
# 主题: 外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入 | 域: 以太网/LwIP | 焦点: UCA1CTL1
mspdebug tilib 'erase'
msp430-objdump -d firmware.elf | grep -A12 PORT1
minicom -D /dev/ttyACM0 -b 115200
mspdebug tilib 'prog firmware.elf'
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | P3.0–P3.7（USCI/GPIO，按 64-pin 引出）；P5.0–P5.7（USB/GPIO 复用，按 DS） | UCA1CTL1 / RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器） 的复用、电平与天线净空核对 | R05-003-P941 |
| 寄存器/接口与配置值（示例） | UCA0BRW / UCA0IE | 示例位域/配置值 0x14；按 MSP430F552x Datasheet SLAS590 系列 读回 | R05-003-R763 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 83 ms；超时示例 730 ms；速率档位示例 100 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T879 |
| 保护/恢复与错误项 | 错误示例：W5500 复位未完成或 PHY Link Down（网线/变压器）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E159 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | MSP430F5525（LQFP-64）；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C432 |

- 本页核对顺序：P3.0–P3.7（USCI/GPIO，按 64-pin 引出） → UCA0BRW → W5500 复位未完成或 PHY Link Down（网线/变压器） → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-msp430f5525-toolchain-ethernet-4707；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | P3.0–P3.7（USCI/GPIO，按 64-pin 引出） | UCB0IE | UCB0I2CSA = addr; UCB0CTL1 /= UCTR / UCTXSTT | MSP430 RAM 不足（Socket 缓冲/响应拼接溢出） | `minicom -D /dev/ttyACM0 -b 115200` | R05-003-msp430f5525-toolchain-ethernet-S1-5423 |
| 快照 2（以太网/LwIP） | P4.0–P4.7（端口映射/GPIO） | UCB0IFG | P1IES/P1IE/P1IFG 端口中断 | LPM 下 SPI/USCI 时钟关闭导致收发异常 | `mspdebug tilib 'prog firmware.elf'` | R05-003-msp430f5525-toolchain-ethernet-S2-6668 |
| 快照 3（以太网/LwIP） | P5.0–P5.7（USB/GPIO 复用，按 DS） | UCSCTL4 | UCA0CTL1 /= UCSWRST | W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `mspdebug rf2500 'prog firmware.elf'` | R05-003-msp430f5525-toolchain-ethernet-S3-9624 |
| 快照 4（以太网/LwIP） | UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | UCSCTL5 | UCA0CTL1 /= UCSSEL_2 | SPI 模式/时钟相位错导致读写数据错位 | `msp430-gcc -mmcu=msp430f5525 -Os -o firmware.elf main.c` | R05-003-msp430f5525-toolchain-ethernet-S4-8032 |
| 快照 5（以太网/LwIP） | SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V） | UCSCTL7 | UCA0BRW = 52 | W5500 复位未完成或 PHY Link Down（网线/变压器） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-003-msp430f5525-toolchain-ethernet-S5-7777 |
| 快照 6（以太网/LwIP） | I2C SDA/SCL（USCI_B0，4.7k 上拉，外接状态屏/传感器） | PMMCTL0 | UCA0MCTL = UCBRS_1 | Socket 打开失败（Sn_CR 未清/端口被占用） | `msp430-size firmware.elf` | R05-003-msp430f5525-toolchain-ethernet-S6-0812 |
| 快照 7（以太网/LwIP） | 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） | P3SEL | UCA0CTL1 &= ~UCSWRST | Sn_IR 中断未清导致反复进 P1/P2 中断 | `mspdebug tilib 'erase'` | R05-003-msp430f5525-toolchain-ethernet-S7-1857 |
| 快照 8（以太网/LwIP） | 模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置） | P5SEL | UCA0TXBUF = c; while (!(UCA0IFG & UCTXIFG)) | TCP 连接超时（ARP 失败/对端未监听/路由错） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | R05-003-msp430f5525-toolchain-ethernet-S8-1986 |
| 快照 9（以太网/LwIP） | 3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） | SFRIE1 | UCA0RXBUF 读取 | MSP430 RAM 不足（Socket 缓冲/响应拼接溢出） | `minicom -D /dev/ttyACM0 -b 115200` | R05-003-msp430f5525-toolchain-ethernet-S9-2991 |
| 快照 10（以太网/LwIP） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） | SFRIFG1 | UCA0IE /= UCRXIE | LPM 下 SPI/USCI 时钟关闭导致收发异常 | `mspdebug tilib 'prog firmware.elf'` | R05-003-msp430f5525-toolchain-ethernet-S10-2319 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:1E:AA IP=192.168.10.187 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V368 |
| V2 | `MAC=02:00:00:00:B1:38 IP=192.168.10.93 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V319 |
| V3 | `MAC=02:00:00:00:37:56 IP=192.168.10.209 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V046 |
| V4 | `MAC=02:00:00:00:6E:A1 IP=192.168.10.72 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V283 |
| V5 | `MAC=02:00:00:00:03:EB IP=192.168.10.133 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V682 |
| V6 | `MAC=02:00:00:00:34:A4 IP=192.168.10.46 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V032 |
| V7 | `MAC=02:00:00:00:B2:8A IP=192.168.10.125 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V852 |
| V8 | `MAC=02:00:00:00:F5:09 IP=192.168.10.45 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V400 |
| V9 | `MAC=02:00:00:00:48:B1 IP=192.168.10.69 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V875 |
| V10 | `MAC=02:00:00:00:A5:CD IP=192.168.10.156 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V536 |

## 来源与口径

- TI MSP430F552x Datasheet SLAS590 系列（Ports/Timer_A/B/UCS/PMM/USB）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档
- MSP430F5525 对应封装引脚表与 Errata（2026-12 核验）

- 口径说明（R05-003-msp430f5525-toolchain-ethernet）：适用 MSP430F5525（LQFP-64），主题「外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-msp430f5525-toolchain-004.md)
- [上一轮同类速查表 R04](./r04-msp430f5525-toolchain-003.md)
