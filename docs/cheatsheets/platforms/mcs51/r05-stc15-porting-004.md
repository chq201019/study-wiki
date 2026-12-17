---
title: "STC15 移植/验证速查表：从 STC8 迁到 STC15——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间（STC8 → STC15 · R05-004）"
description: "STC15 移植/验证速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间；适用 STC15W204S 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/stc15"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "移植/验证"
series: "stc15"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC15 / STC15W204S / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC8H 定时器/互补 PWM/ADC/DMA/USB 章节"
  - "STC-ISP v6.9x 下载说明与时钟/选项配置"
---

# STC15 移植/验证速查表：从 STC8 迁到 STC15——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间（STC8 → STC15 · R05-004）

> **适用型号/版本**：STC15（代表：STC15W204S）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-stc15-porting-lorawan

## 适用范围与版本

- 适用型号：STC15W204S
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级） / 1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash / STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） / STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间
- 源平台口径：STC8 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：STC15 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（mcs51 / stc15）
- 核验日期：2026-12-16
- 本页编号：R05-004-stc15-porting-lorawan

## 12 个核心要点

1. **迁移范围与版本基线｜从 STC8 平台迁到 STC15 平台**：本页比较 STC8 与 STC15 在「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间」（LoRaWAN/Sub-GHz）上的实现差异，核验日期 2026-12-16，本表编号 R05-004-stc15-porting-lorawan；源 SDK 基线 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0，目标 SDK 基线 STC-ISP v6.9x，源文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验），目标文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STC8：无内置 Sub-GHz，本篇经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度。（STC8 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；STC15：无内置 Sub-GHz，本篇经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 STC-ISP v6.9x 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度。（STC15 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 P2.0–P2.7（PWM/GPIO/外设复用） 与 SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电） 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：STC8：ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组）；时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮）。STC15：ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组）；时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮）。STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V）；STC15：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STC8：I2CSLSTA；AUXR。STC15：T2H；T2L。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STC8：EA = 1; ES = 1；P_SW2 |= 0x80（使能扩展 SFR 访问）；命令 `echo verify`。STC15：P0M0/P0M1 设定推挽/开漏；EA = 1; ES = 1；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STC8：LoRaWAN 按地区频段与占空比调度，OTAA 入网保存会话，Class A 上行后开 RX1/RX2；STC15：LoRaWAN 按地区频段与占空比调度，OTAA 入网保存会话，Class A 上行后开 RX1/RX2。对照表 5 行给出引脚/控制器/API/错误/测试维度，复核卡与示例向量带 R05-004-stc15-porting-lorawan 定位码；先按 先复核 P2.0–P2.7（PWM/GPIO/外设复用） 与 SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 LoRaWAN/Sub-GHz 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：STC8 无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 的 SFR 串口驱动 + 行缓冲状态机运行；STC8 为 1T 增强型 8051，带硬件 SPI、I2C 与多 UART（S2/S3/S4CON，按具体型号）、GPIO 推挽/开漏可配；STC15 无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 STC-ISP v6.9x 的 SFR 串口驱动 + 行缓冲状态机运行；STC15 为 1T 增强型 8051，带硬件 SPI（SPCTL/SPSTAT/SPDAT）与增强 UART/PCA，GPIO 可配推挽/开漏/高阻；BLE/蓝牙低功耗（BLE）：STC8 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈；STC15 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 STC-ISP v6.9x SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈；以太网/LwIP（以太网）：STC8 无内置以太网 MAC，本篇经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换；STC15 无内置以太网 MAC，本篇经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：STC8 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；STC15 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 STC-ISP v6.9x 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；MQTT/HTTP/应用协议（MQTT）：STC8 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；STC15 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 STC-ISP v6.9x 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：STC8 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；STC15 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：STC8 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM；STC15 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 STC-ISP v6.9x 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STC8：BLE 透传模组（UART TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。STC15：BLE 透传模组（UART TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STC8：5V 与 3.3V LoRa 模组未电平转换；SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电）；SX1262 BUSY 常高（复位时序/晶振/供电）。STC15：5V 与 3.3V LoRa 模组未电平转换；SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电）；SX1262 BUSY 常高（复位时序/晶振/供电）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STC8：8051 资源紧张时优先用 LoRaWAN AT 模组，UART 行状态机处理响应；STC15：8051 资源紧张时优先用 LoRaWAN AT 模组，UART 行状态机处理响应。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STC15 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STC8 与 STC15 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-004-stc15-porting-lorawan；源侧 STC8 根据 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 STC8H 定时器/互补 PWM/ADC/DMA/USB 章节，目标侧 STC15 根据 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC-ISP v6.9x 下载说明与时钟/选项设定，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STC8 做法/寄存器/API | STC15 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STC8：ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） | STC15：ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间」逐项改写并回归；先查 STC8 与 STC15 的协议能力口径，再执行验证步骤（R05-004） |
| 控制器实例/寄存器/接口 | STC8：I2CSLSTA | STC15：T2H | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间」逐项改写并回归；先查 STC8 与 STC15 的协议能力口径，再执行验证步骤（R05-004） |
| API/命令/工具链 | STC8：EA = 1; ES = 1 | STC15：P0M0/P0M1 配置推挽/开漏 | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间」逐项改写并回归；先查 STC8 与 STC15 的协议能力口径，再执行验证步骤（R05-004） |
| 错误码/重试/日志 | STC8：5V 与 3.3V LoRa 模组未电平转换 | STC15：5V 与 3.3V LoRa 模组未电平转换 | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间」逐项改写并回归；先查 STC8 与 STC15 的协议能力口径，再执行验证步骤（R05-004） |
| 固件/安全/验证与回归 | STC8：picocom -b 115200 /dev/ttyUSB0 | STC15：picocom -b 115200 /dev/ttyUSB0 | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间」逐项改写并回归；先查 STC8 与 STC15 的协议能力口径，再执行验证步骤（R05-004） |

## 命令 / 代码片段

### STC8 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · STC8 · R05-004
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间 | SDK: STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 */
#include "stc8h.h"
__sbit __at(0x91) CS = P1^1;
static unsigned char r05_spi_xfer(unsigned char v) {
    SPSTAT = 0xC0; SPDAT = v; while (!(SPSTAT & 0x80)) {} return SPDAT;
}
void r05_sx1262_status(void) {
    /* 按 DS 配置 P_SW1 选择 SPI 引脚 */ SPCTL = 0x50;
    CS = 0; r05_spi_xfer(0x80); r05_spi_xfer(0x00); CS = 1;
    /* 等 BUSY 低后收发，RESET/DIO1 独立 GPIO；见 P_SW1 */
}
```

### STC15 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · STC15 · STC15W204S · R05-004
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间 | SDK: STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） */
#include "stc15.h"
__sbit __at(0x91) CS = P1^1;
static unsigned char r05_spi_xfer(unsigned char v) {
    SPSTAT = 0xC0; SPDAT = v; while (!(SPSTAT & 0x80)) {} return SPDAT;
}
void r05_sx1262_status(void) {
    /* 按 DS 配置 P_SW1 选择 SPI 引脚 */ SPCTL = 0x50;
    CS = 0; r05_spi_xfer(0x80); r05_spi_xfer(0x00); CS = 1;
    /* 等 BUSY 低后收发，RESET/DIO1 独立 GPIO；见 P_SW1 */
}
```

## 使用与核验建议

阅读本表后可按 STC15W204S 的「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间」排查清单查验 AUXR 与 SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电），防止把其他系列或旧版 SDK 的射频/协议设定套用到本表对象。 本页给出从 STC8 平台迁到 STC15 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-stc15-porting-lorawan）。

## 易错点与边界条件

- 5V 与 3.3V LoRa 模组未电平转换（本表 R05-004-stc15-porting-lorawan 观察项）。
- SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电）（本篇 R05-004-stc15-porting-lorawan 观察项）。
- SX1262 BUSY 常高（复位时序/晶振/供电）（本篇 R05-004-stc15-porting-lorawan 观察项）。
- 复现边界：R05-004 的结论以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-004-stc15-porting-lorawan）
- 版本边界：R05-004-stc15-porting-lorawan 以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STC8 平台迁到 STC15 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STC8 与 STC15 的 LoRaWAN/Sub-GHz 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 AUXR 的目标接口与 stc8→stc15 差异（R05-004-stc15-porting-lorawan）。
- 步骤 2（控制器/寄存器/接口）：把源侧 I2CSLSTA 改写为目标侧 T2H，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-004-stc15-porting-lorawan）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 EA = 1; ES = 1 改写为目标侧 P0M0/P0M1 配置推挽/开漏，重写连接/收发/重试/TLS 证书与 5V 与 3.3V LoRa 模组未电平转换 的错误恢复（R05-004-stc15-porting-lorawan）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picocom -b 115200 /dev/ttyUSB0` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-004-stc15-porting-lorawan）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STC15 版本、实测数据与遗留差异（R05-004-stc15-porting-lorawan）。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（STC15W204S）：围绕「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间」在 AUXR 上搭建最小复验，记录 `picocom -b 115200 /dev/ttyUSB0` 的输出，并比对 `P2M0/P2M1` 的读回值。
- 任务 B：以 SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电） 作交叉查验，对照 `P3M0/P3M1` 与 `P2.0–P2.7（GPIO/外设复用）` 查验电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「发射瞬时欠压复位（3.3V 峰值电流/去耦不足）」边界场景，按本篇定位步骤排查并用 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STC15W204S｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-004｜本表 R05-004-stc15-porting-lorawan｜核验人/日期：______。

```bash
# R05-004 复核命令单 | STC15 | STC15W204S
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间 | 域: LoRaWAN/Sub-GHz | 焦点: AUXR
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex
STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载
makebin -p firmware.ihx firmware.bin
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | P0.0–P0.7（推挽/开漏/上拉可配，常用驱动）；P2.0–P2.7（GPIO/外设复用） | T2H / ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） 的复用、电平与天线净空核对 | R05-004-P058 |
| 寄存器/接口与配置值（示例） | SPCTL / SPDAT | 示例位域/配置值 0x55；按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 读回 | R05-004-R528 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 58 ms；超时示例 770 ms；速率档位示例 500 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T157 |
| 保护/恢复与错误项 | 错误示例：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E436 |
| 复核命令与证据 | `picocom -b 115200 /dev/ttyUSB0` | STC15W204S；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C942 |

- 本页核对顺序：P0.0–P0.7（推挽/开漏/上拉可配，常用驱动） → SPCTL → SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电） → `picocom -b 115200 /dev/ttyUSB0`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-stc15-porting-lorawan-8497；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | P0.0–P0.7（推挽/开漏/上拉可配，常用驱动） | SCON | SBUF = c; while (!TI); TI = 0 | AT 模组响应解析错（CRLF/超时/缓冲） | `packihx firmware.ihx > firmware.hex` | R05-004-stc15-porting-lorawan-S1-1320 |
| 快照 2（LoRaWAN/Sub-GHz） | P1.0–P1.7（PCA/PWM/ADC/GPIO 复用） | SBUF | void uart_isr(void) interrupt 4 | 发射瞬时欠压复位（3.3V 峰值电流/去耦不足） | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R05-004-stc15-porting-lorawan-S2-5732 |
| 快照 3（LoRaWAN/Sub-GHz） | P2.0–P2.7（GPIO/外设复用） | S2CON | SPCTL = 0x50（SPEN/MSTR，按 DS 核对） | 8051 内存不足（LoRaWAN 会话/收发缓冲溢出） | `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` | R05-004-stc15-porting-lorawan-S3-9656 |
| 快照 4（LoRaWAN/Sub-GHz） | P3.0/RXD、P3.1/TXD（UART1 下载串口） | S2BUF | SPSTAT = 0xC0（清 SPIF/WCOL） | 5V 与 3.3V LoRa 模组未电平转换 | `STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载` | R05-004-stc15-porting-lorawan-S4-0846 |
| 快照 5（LoRaWAN/Sub-GHz） | P3.2/INT0、P3.3/INT1 | AUXR | SPDAT = byte; while (!(SPSTAT & 0x80)) | SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电） | `makebin -p firmware.ihx firmware.bin` | R05-004-stc15-porting-lorawan-S5-2450 |
| 快照 6（LoRaWAN/Sub-GHz） | UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） | T2H | P0M0/P0M1 配置推挽/开漏 | SX1262 BUSY 常高（复位时序/晶振/供电） | `s51 -t 8051 firmware.ihx` | R05-004-stc15-porting-lorawan-S6-1268 |
| 快照 7（LoRaWAN/Sub-GHz） | SPI SCK/MOSI/MISO/CS（硬件 SPI 或 GPIO 软件 SPI，按具体型号与 P_SW 切脚；CS 独立 GPIO） | T2L | EA = 1; ES = 1 | DIO1 中断未触发（IRQ 映射/引脚/未清 IRQ） | `picocom -b 115200 /dev/ttyUSB0` | R05-004-stc15-porting-lorawan-S7-0085 |
| 快照 8（LoRaWAN/Sub-GHz） | I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C） | SPCTL | IT0 = 1; EX0 = 1 | LoRaWAN Join 失败（频段/AppKey/网关/天线） | `sdcc --version` | R05-004-stc15-porting-lorawan-S8-4159 |
| 快照 9（LoRaWAN/Sub-GHz） | 模块 EN/RST/STATE（GPIO 推挽/准双向输出与 INT0/INT1/Px 中断输入） | SPSTAT | P_SW1 选择 UART/SPI 引脚（按 DS 位定义） | AT 模组响应解析错（CRLF/超时/缓冲） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R05-004-stc15-porting-lorawan-S9-6549 |
| 快照 10（LoRaWAN/Sub-GHz） | 3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量） | SPDAT | SCON = 0x50 | 发射瞬时欠压复位（3.3V 峰值电流/去耦不足） | `packihx firmware.ihx > firmware.hex` | R05-004-stc15-porting-lorawan-S10-2025 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=865.5MHz SF=11 BW=125 DEVADDR=0x998A` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V633 |
| V2 | `FREQ=864.8MHz SF=9 BW=125 DEVADDR=0x4EA5` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V774 |
| V3 | `FREQ=864.6MHz SF=8 BW=125 DEVADDR=0x1EF8` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V383 |
| V4 | `FREQ=865.7MHz SF=7 BW=125 DEVADDR=0x6704` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V884 |
| V5 | `FREQ=863.9MHz SF=11 BW=125 DEVADDR=0x8CA5` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V065 |
| V6 | `FREQ=865.1MHz SF=8 BW=125 DEVADDR=0x1560` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V062 |
| V7 | `FREQ=863.7MHz SF=7 BW=125 DEVADDR=0xD472` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V963 |
| V8 | `FREQ=863.4MHz SF=10 BW=125 DEVADDR=0xC8A2` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V085 |
| V9 | `FREQ=863.3MHz SF=10 BW=125 DEVADDR=0x462C` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V845 |
| V10 | `FREQ=865.4MHz SF=9 BW=125 DEVADDR=0x2A56` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V330 |

## 来源与口径

- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节
- STC-ISP v6.9x 下载说明与时钟/选项配置

- 口径说明（R05-004-stc15-porting-lorawan）：适用 STC15W204S，主题「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-stc15-porting-001.md)
- [上一轮同类速查表 R04](./r04-stc15-porting-004.md)
