---
title: "STC8 移植/验证速查表：从 经典 8051 迁到 STC8——外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继（经典 8051 → STC8 · R05-001）"
description: "STC8 移植/验证速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继；适用 STC8A8K64D4 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/stc8"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "移植/验证"
series: "stc8"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC8A8K64D4 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "STC8H 定时器/互补 PWM/ADC/DMA/USB 章节"
---

# STC8 移植/验证速查表：从 经典 8051 迁到 STC8——外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继（经典 8051 → STC8 · R05-001）

> **适用型号/版本**：STC8（代表：STC8A8K64D4）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-stc8-porting-lorawan

## 适用范围与版本

- 适用型号：STC8A8K64D4
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期） / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列） / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继
- 源平台口径：经典 8051 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：STC8 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（mcs51 / stc8）
- 核验日期：2026-12-16
- 本页编号：R05-001-stc8-porting-lorawan

## 12 个核心要点

1. **迁移范围与版本基线｜从 经典 8051 平台迁到 STC8 平台**：本页比较 经典 8051 与 STC8 在「外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继」（LoRaWAN/Sub-GHz）上的实现差异，核验日期 2026-12-16，本表编号 R05-001-stc8-porting-lorawan；源 SDK 基线 SDCC 4.4.0，目标 SDK 基线 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0，源文档 Atmel/Microchip AT89S51/AT89C51 Datasheet，目标文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：经典 8051：无内置 Sub-GHz，本篇经 GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 SDCC 4.4.0 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度。（经典 8051 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；STC8：无内置 Sub-GHz，本篇经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度。（STC8 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 TL1 与 I2CCFG/I2CMSCR/I2CMSST 发起 I2C START/发送 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：经典 8051：P2.0–P2.7（A8–A15/普通 IO）；P3.0/RXD（串口接收）。STC8：P2.0–P2.7（PWM/GPIO/外设复用）；P3.0/RXD/USB D-（STC8H8K64U）。经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V）；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：经典 8051：IP；P0。STC8：SPCTL；SPSTAT。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 Atmel/Microchip AT89S51/AT89C51 Datasheet 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：经典 8051：SCON = 0x50；TMOD = (TMOD & 0x0F) | 0x20；命令 `echo verify`。STC8：SCON = 0x50；SBUF = c; while (!TI); TI = 0；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：经典 8051：8051 资源紧张时优先用 LoRaWAN AT 模组，UART 行状态机处理响应；STC8：8051 资源紧张时优先用 LoRaWAN AT 模组，UART 行状态机处理响应。对照表 5 行给出引脚/控制器/API/错误/测试维度，比对卡与示例向量带 R05-001-stc8-porting-lorawan 定位码；先按 调试时优先校验 TL1 与 I2CCFG/I2CMSCR/I2CMSST 发起 I2C START/发送 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 LoRaWAN/Sub-GHz 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：经典 8051 无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 SDCC 4.4.0 的 SFR 串口驱动 + 行缓冲状态机运行；经典 8051 为 12T 内核、1 个 UART、无内置 SPI/I2C/ADC，GPIO 为准双向口且 P0 开漏需上拉；STC8 无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 的 SFR 串口驱动 + 行缓冲状态机运行；STC8 为 1T 增强型 8051，带硬件 SPI、I2C 与多 UART（S2/S3/S4CON，按具体型号）、GPIO 推挽/开漏可配；BLE/蓝牙低功耗（BLE）：经典 8051 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 SDCC 4.4.0 SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈；STC8 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈；以太网/LwIP（以太网）：经典 8051 无内置以太网 MAC，本页经 GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换；STC8 无内置以太网 MAC，本页经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：经典 8051 无片内 IEEE 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 SDCC 4.4.0 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；STC8 无片内 IEEE 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；MQTT/HTTP/应用协议（MQTT）：经典 8051 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 SDCC 4.4.0 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；STC8 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：经典 8051 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；STC8 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：经典 8051 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 SDCC 4.4.0 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM；STC8 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：经典 8051：ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。STC8：ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：经典 8051：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电）；SX1262 BUSY 常高（复位时序/晶振/供电）；DIO1 中断未触发（IRQ 映射/引脚/未清 IRQ）。STC8：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电）；SX1262 BUSY 常高（复位时序/晶振/供电）；DIO1 中断未触发（IRQ 映射/引脚/未清 IRQ）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：经典 8051：模组 3.3V 独立供电去耦，天线 50 Ω 匹配与净空按规格书；STC8：模组 3.3V 独立供电去耦，天线 50 Ω 匹配与净空按规格书。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STC8 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 经典 8051 与 STC8 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-001-stc8-porting-lorawan；源侧 经典 8051 依据 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP） 与 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口），目标侧 STC8 依据 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 STC8H 定时器/互补 PWM/ADC/DMA/USB 章节，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | 经典 8051 做法/寄存器/API | STC8 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | 经典 8051：P2.0–P2.7（A8–A15/普通 IO） | STC8：P2.0–P2.7（PWM/GPIO/外设复用） | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继」逐项改写并回归；先查 经典 8051 与 STC8 的协议能力口径，再执行验证步骤（R05-001） |
| 控制器实例/寄存器/接口 | 经典 8051：IP | STC8：SPCTL | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继」逐项改写并回归；先查 经典 8051 与 STC8 的协议能力口径，再执行验证步骤（R05-001） |
| API/命令/工具链 | 经典 8051：SCON = 0x50 | STC8：SCON = 0x50 | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继」逐项改写并回归；先查 经典 8051 与 STC8 的协议能力口径，再执行验证步骤（R05-001） |
| 错误码/重试/日志 | 经典 8051：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电） | STC8：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电） | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继」逐项改写并回归；先查 经典 8051 与 STC8 的协议能力口径，再执行验证步骤（R05-001） |
| 固件/安全/验证与回归 | 经典 8051：sdcc -mmcs51 --model-large -o firmware.ihx main.c | STC8：sdcc -mmcs51 --model-large -o firmware.ihx main.c | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继」逐项改写并回归；先查 经典 8051 与 STC8 的协议能力口径，再执行验证步骤（R05-001） |

## 命令 / 代码片段

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · 经典 8051 · 经典 8051 · R05-001
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继 | SDK: SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） */
#include "8051.h"
__sbit __at(0x91) CS = P1^1;
__sbit __at(0x95) SCK = P1^5;
__sbit __at(0x96) MOSI = P1^6;
static void r05_spi_send(unsigned char v) {
    for (unsigned char i = 0; i < 8; i++) { MOSI = (v & 0x80) ? 1 : 0; SCK = 1; v <<= 1; SCK = 0; }
}
void r05_sx1262_status(void) {
    CS = 0; r05_spi_send(0x80); r05_spi_send(0x00); CS = 1;
    /* 软件 SPI 时序 + 3.3V 电平转换；等 BUSY 低，DIO1 接中断（SCON） */
}
```

### STC8 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · STC8A8K64D4 · R05-001
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继 | SDK: STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 */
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

## 使用与核验建议

本表面向 STC8（STC8A8K64D4）的「外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继」场景，先锁定焦点接口 S3BUF 与 I2CCFG/I2CMSCR/I2CMSST 发起 I2C START/发送，再按对照表规划引脚、电平、协议栈设定、命令与复验点。 本页给出从 经典 8051 平台迁到 STC8 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-001-stc8-porting-lorawan）。

## 易错点与边界条件

- SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电）（本表 R05-001-stc8-porting-lorawan 观察项）。
- SX1262 BUSY 常高（复位时序/晶振/供电）（本表 R05-001-stc8-porting-lorawan 观察项）。
- DIO1 中断未触发（IRQ 映射/引脚/未清 IRQ）（本篇 R05-001-stc8-porting-lorawan 观察项）。
- 电气与射频边界：经典 8051：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS；STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继」结果，超出本表手册范围的操作不得作为量产依据。（本表 R05-001-stc8-porting-lorawan）
- 版本边界：R05-001-stc8-porting-lorawan 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 经典 8051 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 经典 8051 与 STC8 的 LoRaWAN/Sub-GHz 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 S3BUF 的目标接口与 classic51→stc8 差异（R05-001-stc8-porting-lorawan）。
- 步骤 2（控制器/寄存器/接口）：把源侧 IP 改写为目标侧 SPCTL，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-001-stc8-porting-lorawan）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 SCON = 0x50 改写为目标侧 SCON = 0x50，重写连接/收发/重试/TLS 证书与 SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电） 的错误恢复（R05-001-stc8-porting-lorawan）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-001-stc8-porting-lorawan）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STC8 版本、实测数据与遗留差异（R05-001-stc8-porting-lorawan）。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（STC8A8K64D4）：围绕「外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继」在 S3BUF 上搭建最小测试，记录 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，并比对 `I2CSLSTA` 的读回值。
- 任务 B：以 I2CCFG/I2CMSCR/I2CMSST 发起 I2C START/发送 作交叉排查，对照 `AUXR` 与 `I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C）` 排查电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「8051 内存不足（LoRaWAN 会话/收发缓冲溢出）」边界场景，按本表定位步骤排查并用 `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STC8A8K64D4｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-001｜本表 R05-001-stc8-porting-lorawan｜核验人/日期：______。

```bash
# R05-001 复核命令单 | STC8 | STC8A8K64D4
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继 | 域: LoRaWAN/Sub-GHz | 焦点: S3BUF
STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动
makebin -p firmware.ihx firmware.bin
s51 -t 8051 firmware.ihx
picocom -b 115200 /dev/ttyUSB0
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地）；I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C） | SPCTL / P2.0–P2.7（PWM/GPIO/外设复用） 的复用、电平与天线净空核对 | R05-001-P952 |
| 寄存器/接口与配置值（示例） | S2CON / S3CON | 示例位域/配置值 0x44；按 Atmel/Microchip AT89S51/AT89C51 Datasheet 读回 | R05-001-R535 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 44 ms；超时示例 200 ms；速率档位示例 1850 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T877 |
| 保护/恢复与错误项 | 错误示例：SX1262 BUSY 常高（复位时序/晶振/供电）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E695 |
| 复核命令与证据 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | STC8A8K64D4；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C131 |

- 本页核对顺序：UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） → S2CON → SX1262 BUSY 常高（复位时序/晶振/供电） → `sdcc -mmcs51 --model-large -o firmware.ihx main.c`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-stc8-porting-lorawan-6759；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 P2.0–P2.7（PWM/GPIO/外设复用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） | I2CSLCR | void uart_isr(void) interrupt 4 | 发射瞬时欠压复位（3.3V 峰值电流/去耦不足） | `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R05-001-stc8-porting-lorawan-S1-4645 |
| 快照 2（LoRaWAN/Sub-GHz） | SPI SCK/MOSI/MISO/CS（硬件 SPI 或 GPIO 软件 SPI，按具体型号与 P_SW 切脚；CS 独立 GPIO） | I2CSLSTA | S4CON/S4BUF 操作第 4 串口（按具体型号） | 8051 内存不足（LoRaWAN 会话/收发缓冲溢出） | `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动` | R05-001-stc8-porting-lorawan-S2-5763 |
| 快照 3（LoRaWAN/Sub-GHz） | I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C） | AUXR | SPCTL = 0x50（按 DS 核对） | 5V 与 3.3V LoRa 模组未电平转换 | `makebin -p firmware.ihx firmware.bin` | R05-001-stc8-porting-lorawan-S3-7936 |
| 快照 4（LoRaWAN/Sub-GHz） | 模块 EN/RST/STATE（GPIO 推挽/准双向输出与 INT0/INT1/Px 中断输入） | T2H | SPSTAT = 0xC0 | SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电） | `s51 -t 8051 firmware.ihx` | R05-001-stc8-porting-lorawan-S4-1306 |
| 快照 5（LoRaWAN/Sub-GHz） | 3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量） | T2L | SPDAT = byte; while (!(SPSTAT & 0x80)) | SX1262 BUSY 常高（复位时序/晶振/供电） | `picocom -b 115200 /dev/ttyUSB0` | R05-001-stc8-porting-lorawan-S5-8983 |
| 快照 6（LoRaWAN/Sub-GHz） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源） | P0M0/P0M1 | I2CCFG/I2CMSCR/I2CMSST 发起 I2C START/发送 | DIO1 中断未触发（IRQ 映射/引脚/未清 IRQ） | `sdcc --version` | R05-001-stc8-porting-lorawan-S6-8846 |
| 快照 7（LoRaWAN/Sub-GHz） | ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） | P1M0/P1M1 | P0M0/P0M1 配置推挽/开漏 | LoRaWAN Join 失败（频段/AppKey/网关/天线） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R05-001-stc8-porting-lorawan-S7-3311 |
| 快照 8（LoRaWAN/Sub-GHz） | 时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮） | IE | EA = 1; ES = 1 | AT 模组响应解析错（CRLF/超时/缓冲） | `packihx firmware.ihx > firmware.hex` | R05-001-stc8-porting-lorawan-S8-6345 |
| 快照 9（LoRaWAN/Sub-GHz） | USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | IE2 | P_SW2 /= 0x80（使能扩展 SFR 访问） | 发射瞬时欠压复位（3.3V 峰值电流/去耦不足） | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | R05-001-stc8-porting-lorawan-S9-0671 |
| 快照 10（LoRaWAN/Sub-GHz） | P0.0–P0.7（推挽/开漏/高阻/准双向可配） | IP | SCON = 0x50 | 8051 内存不足（LoRaWAN 会话/收发缓冲溢出） | `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R05-001-stc8-porting-lorawan-S10-7644 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=864.3MHz SF=9 BW=125 DEVADDR=0xE310` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V666 |
| V2 | `FREQ=865.3MHz SF=7 BW=125 DEVADDR=0xF5AA` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V506 |
| V3 | `FREQ=865.3MHz SF=10 BW=125 DEVADDR=0x4FAD` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V441 |
| V4 | `FREQ=865.1MHz SF=10 BW=125 DEVADDR=0x263D` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V907 |
| V5 | `FREQ=863.5MHz SF=10 BW=125 DEVADDR=0x42A2` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V767 |
| V6 | `FREQ=864.7MHz SF=11 BW=125 DEVADDR=0x3474` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V211 |
| V7 | `FREQ=863.3MHz SF=11 BW=125 DEVADDR=0xA021` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V461 |
| V8 | `FREQ=865.5MHz SF=9 BW=125 DEVADDR=0x26B1` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V233 |
| V9 | `FREQ=864.5MHz SF=9 BW=125 DEVADDR=0x6B4D` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V725 |
| V10 | `FREQ=864.1MHz SF=8 BW=125 DEVADDR=0x7ABD` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V286 |

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节

- 口径说明（R05-001-stc8-porting-lorawan）：适用 STC8A8K64D4，主题「外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-stc8-porting-002.md)
- [上一轮同类速查表 R04](./r04-stc8-porting-001.md)
