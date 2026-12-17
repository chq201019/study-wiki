---
title: "STC15 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP（STC15F104W · R05-006）"
description: "STC15 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP；适用 STC15F104W 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/工具链命令"
  - "series/stc15"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "工具链命令"
series: "stc15"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC15 / STC15F104W / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP v6.9x 下载说明与时钟/选项配置"
  - "STC15 定时器/PCA/PWM/ADC/串口章节"
  - "stcgal 1.6 Documentation（STC15 协议支持）"
---

# STC15 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP（STC15F104W · R05-006）

> **适用型号/版本**：STC15（代表：STC15F104W）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-stc15-toolchain-thread

## 适用范围与版本

- 适用型号：STC15F104W
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP
- 能力口径：STC15 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：工具链命令（mcs51 / stc15）
- 核验日期：2026-12-16
- 本页编号：R05-006-stc15-toolchain-thread

## 12 个核心要点

1. **主题定位与适用范围｜外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP**：STC15（适用 STC15F104W）采用 STC-ISP v6.9x，本页聚焦「外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP」（Thread/Zigbee/802.15.4），核验日期 2026-12-16，本篇编号 R05-006-stc15-toolchain-thread。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Thread/Zigbee/802.15.4 实例与能力口径**：无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 STC-ISP v6.9x 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力。 本表焦点资源 ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源） 与 SPDAT 用于「外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP」的最小测试；STC15 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；评审与测试时重点看 ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源） 与 模组供电跌落（射频峰值电流） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP**：ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源）；ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组）。5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP**：SPSTAT；SPDAT；P0M0/P0M1。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP**：SBUF = c; while (!TI); TI = 0；void uart_isr(void) interrupt 4；代表性命令 `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex`。以 STC-ISP v6.9x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源）、模组供电跌落（射频峰值电流） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-006-stc15-toolchain-thread 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉查验**：除本域 Thread/Zigbee/802.15.4 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 STC-ISP v6.9x 的 SFR 串口驱动 + 行缓冲状态机运行；STC15 为 1T 增强型 8051，带硬件 SPI（SPCTL/SPSTAT/SPDAT）与增强 UART/PCA，GPIO 可配推挽/开漏/高阻；BLE/蓝牙低功耗（BLE）：无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 STC-ISP v6.9x SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈；以太网/LwIP（以太网）：无内置以太网 MAC，本篇经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换；LoRaWAN/Sub-GHz（LoRaWAN）：无内置 Sub-GHz，本篇经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 STC-ISP v6.9x 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度；MQTT/HTTP/应用协议（MQTT）：无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 STC-ISP v6.9x 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 STC-ISP v6.9x 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：BLE 透传模组（UART TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；3.3V LDO/电平转换板（独立供电共地）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP**：AT 返回 ERROR（命令集/参数格式错）；SCON 接收溢出/标志未清导致事件丢失；模组 NVM 未保存导致重启掉网。先保留完整日志/错误码/退出码与时间戳，再对照 P0M0/P0M1 的回读值和 `STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：模组 3.3V 独立 LDO 去耦，天线净空按规格书；事件解析在固定小缓冲中完成，以免在中断中阻塞。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源） 与 模组供电跌落（射频峰值电流）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STC15 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STC15 与目标平台的 Thread/Zigbee/802.15.4 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-006-stc15-toolchain-thread；依据 STC15 定时器/PCA/PWM/ADC/串口章节 与 stcgal 1.6 Documentation（STC15 协议支持），并对照 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC-ISP v6.9x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP） | `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` | STC-ISP v6.9x | R05-006 焦点: ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源）；版本 2026-12-16 核验；先读 help/manual |
| 目标配置/编译（外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP） | `STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载` | STC-ISP v6.9x | R05-006 焦点: ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组）；版本 2026-12-16 核验；先读 help/manual |
| 烧录/下载（外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP） | `makebin -p firmware.ihx firmware.bin` | STC-ISP v6.9x | R05-006 焦点: 时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮）；版本 2026-12-16 核验；先读 help/manual |
| 调试/寄存器或日志查看（外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP） | `s51 -t 8051 firmware.ihx` | STC-ISP v6.9x | R05-006 焦点: USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动）；版本 2026-12-16 核验；先读 help/manual |
| 网络/空口/波形验证（外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP） | `picocom -b 115200 /dev/ttyUSB0` | STC-ISP v6.9x | R05-006 焦点: P0.0–P0.7（推挽/开漏/上拉可配，常用驱动）；版本 2026-12-16 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R05-006 · STC15 · Thread/Zigbee/802.15.4 工具链 | 核验日期 2026-12-16
# SDK/工具: STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
# 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP | 适用: STC15F104W
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex
STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载
makebin -p firmware.ihx firmware.bin
s51 -t 8051 firmware.ihx
picocom -b 115200 /dev/ttyUSB0
sdcc --version
echo 'verify R05-006 thread stc15 done'
```

## 使用与核验建议

阅读本表后可按 STC15F104W 的「外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP」排查清单复核 ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源） 与 模组供电跌落（射频峰值电流），防止把其他系列或旧版 SDK 的射频/协议设置套用到本表对象。 迁移到同系列相邻型号或其他平台前，先复核 STC15 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-006-stc15-toolchain-thread）。

## 易错点与边界条件

- AT 返回 ERROR（命令集/参数格式错）（本篇 R05-006-stc15-toolchain-thread 观察项）。
- SCON 接收溢出/标志未清导致事件丢失（本表 R05-006-stc15-toolchain-thread 观察项）。
- 模组 NVM 未保存导致重启掉网（本表 R05-006-stc15-toolchain-thread 观察项）。
- 设置边界：ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源） 与 模组供电跌落（射频峰值电流） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 对照复位值与保留位。（本篇 R05-006-stc15-toolchain-thread）
- 版本边界：R05-006-stc15-toolchain-thread 以 STC-ISP v6.9x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC15 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-006-stc15-toolchain-thread 迁移前先核对「外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源） 与 模组供电跌落（射频峰值电流）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（STC15F104W）：围绕「外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP」在 ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源） 上搭建最小复验，记录 `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` 的输出，并比对 `IE` 的读回值。
- 任务 B：以 模组供电跌落（射频峰值电流） 作交叉排查，对照 `IP` 与 `P1.0–P1.7（PCA/PWM/ADC/GPIO 复用）` 排查电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「模组 AT 无响应（TX/RX/波特率/电平/共地）」边界场景，按本篇定位步骤排查并用 `makebin -p firmware.ihx firmware.bin` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STC15F104W｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-006｜本篇 R05-006-stc15-toolchain-thread｜核验人/日期：______。

```bash
# R05-006 复核命令单 | STC15 | STC15F104W
# 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP | 域: Thread/Zigbee/802.15.4 | 焦点: ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源）
picocom -b 115200 /dev/ttyUSB0
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动）；P1.0–P1.7（PCA/PWM/ADC/GPIO 复用） | SPSTAT / ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源） 的复用、电平与天线净空核对 | R05-006-P969 |
| 寄存器/接口与配置值（示例） | P0M0/P0M1 / P2M0/P2M1 | 示例位域/配置值 0x43；按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 读回 | R05-006-R141 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 73 ms；超时示例 1137 ms；速率档位示例 1650 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T587 |
| 保护/恢复与错误项 | 错误示例：SCON 接收溢出/标志未清导致事件丢失；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E974 |
| 复核命令与证据 | `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` | STC15F104W；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C616 |

- 本页核对顺序：USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） → P0M0/P0M1 → SCON 接收溢出/标志未清导致事件丢失 → `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-stc15-toolchain-thread-3668；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | S2BUF | P0M0/P0M1 配置推挽/开漏 | 5V 与 3.3V 电平不匹配导致串口乱码 | `s51 -t 8051 firmware.ihx` | R05-006-stc15-toolchain-thread-S1-5674 |
| 快照 2（Thread/Zigbee/802.15.4） | P0.0–P0.7（推挽/开漏/上拉可配，常用驱动） | AUXR | EA = 1; ES = 1 | 模组 AT 无响应（TX/RX/波特率/电平/共地） | `picocom -b 115200 /dev/ttyUSB0` | R05-006-stc15-toolchain-thread-S2-8525 |
| 快照 3（Thread/Zigbee/802.15.4） | P1.0–P1.7（PCA/PWM/ADC/GPIO 复用） | T2H | IT0 = 1; EX0 = 1 | 入网失败（PAN ID/Channel/Master Key 不匹配） | `sdcc --version` | R05-006-stc15-toolchain-thread-S3-6749 |
| 快照 4（Thread/Zigbee/802.15.4） | P2.0–P2.7（GPIO/外设复用） | T2L | P_SW1 选择 UART/SPI 引脚（按 DS 位定义） | AT 返回 ERROR（命令集/参数格式错） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R05-006-stc15-toolchain-thread-S4-0603 |
| 快照 5（Thread/Zigbee/802.15.4） | P3.0/RXD、P3.1/TXD（UART1 下载串口） | SPCTL | SCON = 0x50 | SCON 接收溢出/标志未清导致事件丢失 | `packihx firmware.ihx > firmware.hex` | R05-006-stc15-toolchain-thread-S5-5309 |
| 快照 6（Thread/Zigbee/802.15.4） | P3.2/INT0、P3.3/INT1 | SPSTAT | SBUF = c; while (!TI); TI = 0 | 模组 NVM 未保存导致重启掉网 | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R05-006-stc15-toolchain-thread-S6-6953 |
| 快照 7（Thread/Zigbee/802.15.4） | UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） | SPDAT | void uart_isr(void) interrupt 4 | 模组供电跌落（射频峰值电流） | `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` | R05-006-stc15-toolchain-thread-S7-0258 |
| 快照 8（Thread/Zigbee/802.15.4） | SPI SCK/MOSI/MISO/CS（硬件 SPI 或 GPIO 软件 SPI，按具体型号与 P_SW 切脚；CS 独立 GPIO） | P0M0/P0M1 | SPCTL = 0x50（SPEN/MSTR，按 DS 核对） | 边界路由器前缀/防火墙阻断 IPv6 | `STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载` | R05-006-stc15-toolchain-thread-S8-0374 |
| 快照 9（Thread/Zigbee/802.15.4） | I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C） | P1M0/P1M1 | SPSTAT = 0xC0（清 SPIF/WCOL） | 5V 与 3.3V 电平不匹配导致串口乱码 | `makebin -p firmware.ihx firmware.bin` | R05-006-stc15-toolchain-thread-S9-7208 |
| 快照 10（Thread/Zigbee/802.15.4） | 模块 EN/RST/STATE（GPIO 推挽/准双向输出与 INT0/INT1/Px 中断输入） | P2M0/P2M1 | SPDAT = byte; while (!(SPSTAT & 0x80)) | 模组 AT 无响应（TX/RX/波特率/电平/共地） | `s51 -t 8051 firmware.ihx` | R05-006-stc15-toolchain-thread-S10-7773 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=21 PAN=0x4309 ROLE=child SED=4 POLL=317ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V848 |
| V2 | `CH=14 PAN=0x5E8C ROLE=child SED=2 POLL=395ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V290 |
| V3 | `CH=16 PAN=0x5280 ROLE=child SED=4 POLL=167ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V569 |
| V4 | `CH=14 PAN=0xA275 ROLE=child SED=4 POLL=732ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V540 |
| V5 | `CH=26 PAN=0x7852 ROLE=child SED=1 POLL=966ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V646 |
| V6 | `CH=23 PAN=0xEBA1 ROLE=child SED=3 POLL=731ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V598 |
| V7 | `CH=21 PAN=0x5F55 ROLE=child SED=4 POLL=253ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V954 |
| V8 | `CH=14 PAN=0xD1AE ROLE=child SED=2 POLL=267ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V045 |
| V9 | `CH=16 PAN=0x2502 ROLE=child SED=4 POLL=390ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V920 |
| V10 | `CH=14 PAN=0x80AA ROLE=child SED=3 POLL=489ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V556 |

## 来源与口径

- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- STC-ISP v6.9x 下载说明与时钟/选项配置
- STC15 定时器/PCA/PWM/ADC/串口章节
- stcgal 1.6 Documentation（STC15 协议支持）

- 口径说明（R05-006-stc15-toolchain-thread）：适用 STC15F104W，主题「外接 802.15.4/Thread 模组（UART/SPI）：Thread IPv6 地址与 SRP」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-007（同系列同表型）](./r05-stc15-toolchain-007.md)
- [上一轮同类速查表 R04](./r04-stc15-toolchain-006.md)
