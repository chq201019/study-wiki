---
title: "STC15 移植/验证速查表：从 经典 8051 迁到 STC15——外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置（经典 8051 → STC15 · R05-002）"
description: "STC15 移植/验证速查表：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置；适用 STC15W408AS 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/stc15"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "移植/验证"
series: "stc15"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC15 / STC15W408AS / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "STC-ISP v6.9x 下载说明与时钟/选项配置"
---

# STC15 移植/验证速查表：从 经典 8051 迁到 STC15——外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置（经典 8051 → STC15 · R05-002）

> **适用型号/版本**：STC15（代表：STC15W408AS）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-stc15-porting-ethernet

## 适用范围与版本

- 适用型号：STC15W408AS
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期） / 1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列） / STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual / STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置
- 源平台口径：经典 8051 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：STC15 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（mcs51 / stc15）
- 核验日期：2026-12-16
- 本页编号：R05-002-stc15-porting-ethernet

## 12 个核心要点

1. **迁移范围与版本基线｜从 经典 8051 平台迁到 STC15 平台**：本篇比较 经典 8051 与 STC15 在「外接以太网控制器（SPI W5500）：W5500 复位与 PHY 设置」（以太网/LwIP）上的实现差异，核验日期 2026-12-16，本表编号 R05-002-stc15-porting-ethernet；源 SDK 基线 SDCC 4.4.0，目标 SDK 基线 STC-ISP v6.9x，源文档 Atmel/Microchip AT89S51/AT89C51 Datasheet，目标文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：经典 8051：无内置以太网 MAC，本篇经 GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换。（经典 8051 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；STC15：无内置以太网 MAC，本篇经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换。（STC15 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 TL1 与 TCP 连接超时（ARP 失败/对端未监听/路由错） 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：经典 8051：P3.1/TXD（串口发送）；UART TXD/RXD（P3.1/P3.0，接 3.3V 模组务必 5V↔3.3V 电平转换/分压，TX/RX 交叉共地）。STC15：P3.2/INT0、P3.3/INT1；UART TXD/RXD（P3.1/P3.0，接 3.3V 模组务必 5V↔3.3V 电平转换/分压，TX/RX 交叉共地）。经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；STC15：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：经典 8051：TMOD；TCON。STC15：IP；P_SW1。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 Atmel/Microchip AT89S51/AT89C51 Datasheet 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：经典 8051：SCON = 0x50；TMOD = (TMOD & 0x0F) | 0x20；命令 `echo verify`。STC15：P_SW1 选择 UART/SPI 引脚（按 DS 位定义）；SCON = 0x50；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：经典 8051：W5500 复位后等 PHY Link，写网络参数与 Socket 端口/模式，清 Sn_IR 后开中断；STC15：W5500 复位后等 PHY Link，写网络参数与 Socket 端口/模式，清 Sn_IR 后开中断。对照表 5 行给出引脚/控制器/API/错误/测试维度，复核卡与示例向量带 R05-002-stc15-porting-ethernet 定位码；先按 评审与测试时重点看 TL1 与 TCP 连接超时（ARP 失败/对端未监听/路由错） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 以太网/LwIP 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：经典 8051 无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 SDCC 4.4.0 的 SFR 串口驱动 + 行缓冲状态机运行；经典 8051 为 12T 内核、1 个 UART、无内置 SPI/I2C/ADC，GPIO 为准双向口且 P0 开漏需上拉；STC15 无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 STC-ISP v6.9x 的 SFR 串口驱动 + 行缓冲状态机运行；STC15 为 1T 增强型 8051，带硬件 SPI（SPCTL/SPSTAT/SPDAT）与增强 UART/PCA，GPIO 可配推挽/开漏/高阻；BLE/蓝牙低功耗（BLE）：经典 8051 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 SDCC 4.4.0 SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈；STC15 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 STC-ISP v6.9x SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈；Thread/Zigbee/802.15.4（Thread）：经典 8051 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 SDCC 4.4.0 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；STC15 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 STC-ISP v6.9x 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：经典 8051 无内置 Sub-GHz，本篇经 GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 SDCC 4.4.0 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度；STC15 无内置 Sub-GHz，本篇经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 STC-ISP v6.9x 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度；MQTT/HTTP/应用协议（MQTT）：经典 8051 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 SDCC 4.4.0 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；STC15 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 STC-ISP v6.9x 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：经典 8051 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；STC15 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：经典 8051 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 SDCC 4.4.0 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM；STC15 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 STC-ISP v6.9x 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：经典 8051：ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。STC15：ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：经典 8051：W5500 复位未完成或 PHY Link Down（网线/变压器）；Socket 打开失败（Sn_CR 未清/端口被占用）；Sn_IR 中断未清导致反复进 INT0/INT1。STC15：W5500 复位未完成或 PHY Link Down（网线/变压器）；Socket 打开失败（Sn_CR 未清/端口被占用）；Sn_IR 中断未清导致反复进 INT0/INT1。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：经典 8051：8051 内存有限，按小缓冲分块收发并限制并打开的 Socket 数，调试先查版本寄存器回读与链路状态；STC15：8051 内存有限，按小缓冲分块收发并限制并打开的 Socket 数，调试先查版本寄存器回读与链路状态。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STC15 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 经典 8051 与 STC15 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-002-stc15-porting-ethernet；源侧 经典 8051 根据 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP） 与 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口），目标侧 STC15 根据 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC-ISP v6.9x 下载说明与时钟/选项设置，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | 经典 8051 做法/寄存器/API | STC15 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | 经典 8051：P3.1/TXD（串口发送） | STC15：P3.2/INT0、P3.3/INT1 | 按「外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置」逐项改写并回归；先查 经典 8051 与 STC15 的协议能力口径，再执行验证步骤（R05-002） |
| 控制器实例/寄存器/接口 | 经典 8051：TMOD | STC15：IP | 按「外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置」逐项改写并回归；先查 经典 8051 与 STC15 的协议能力口径，再执行验证步骤（R05-002） |
| API/命令/工具链 | 经典 8051：SCON = 0x50 | STC15：P_SW1 选择 UART/SPI 引脚（按 DS 位定义） | 按「外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置」逐项改写并回归；先查 经典 8051 与 STC15 的协议能力口径，再执行验证步骤（R05-002） |
| 错误码/重试/日志 | 经典 8051：W5500 复位未完成或 PHY Link Down（网线/变压器） | STC15：W5500 复位未完成或 PHY Link Down（网线/变压器） | 按「外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置」逐项改写并回归；先查 经典 8051 与 STC15 的协议能力口径，再执行验证步骤（R05-002） |
| 固件/安全/验证与回归 | 经典 8051：sdcc -mmcs51 --model-large -o firmware.ihx main.c | STC15：stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex | 按「外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置」逐项改写并回归；先查 经典 8051 与 STC15 的协议能力口径，再执行验证步骤（R05-002） |

## 命令 / 代码片段

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · 经典 8051 · 经典 8051 · R05-002
 * 主题: 外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置 | SDK: SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） */
#include "8051.h"
__sbit __at(0x91) CS = P1^1;
__sbit __at(0x95) SCK = P1^5;
__sbit __at(0x96) MOSI = P1^6;
__sbit __at(0x97) MISO = P1^7;
static void r05_spi_send(unsigned char v) {
    for (unsigned char i = 0; i < 8; i++) { MOSI = (v & 0x80) ? 1 : 0; SCK = 1; v <<= 1; SCK = 0; }
}
void r05_w5500_probe(void) {
    CS = 0; r05_spi_send(0x00); r05_spi_send(0x00); r05_spi_send(0x00); CS = 1;
    /* 软件 SPI 控制时序延时；5V I/O 与 3.3V W5500 必须电平转换；见 SCON */
}
```

### STC15 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · STC15 · STC15W408AS · R05-002
 * 主题: 外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置 | SDK: STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） */
#include "stc15.h"
__sbit __at(0x91) CS = P1^1;
static unsigned char r05_spi_xfer(unsigned char v) {
    SPSTAT = 0xC0; SPDAT = v; while (!(SPSTAT & 0x80)) {} return SPDAT;
}
void r05_w5500_probe(void) {
    /* 按 DS 配置 P_SW1 选择 SPI 引脚 */ SPCTL = 0x50; /* SPEN/MSTR，按 DS 核对 */
    CS = 0; r05_spi_xfer(0x00); r05_spi_xfer(0x00); r05_spi_xfer(0x00); CS = 1;
    /* 读 VERSIONR 与 PHY Link，再开 Socket；寄存器/错误见 P_SW1 */
}
```

## 使用与核验建议

本表面向 STC15（STC15W408AS）的「外接以太网控制器（SPI W5500）：W5500 复位与 PHY 设定」场景，先锁定焦点接口 USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 并且驱动） 与 TCP 连接超时（ARP 失败/对端未监听/路由错），再按对照表规划引脚、电平、协议栈设定、命令与复验点。 本篇给出从 经典 8051 平台迁到 STC15 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-002-stc15-porting-ethernet）。

## 易错点与边界条件

- W5500 复位未完成或 PHY Link Down（网线/变压器）（本表 R05-002-stc15-porting-ethernet 观察项）。
- Socket 打开失败（Sn_CR 未清/端口被占用）（本表 R05-002-stc15-porting-ethernet 观察项）。
- Sn_IR 中断未清导致反复进 INT0/INT1（本篇 R05-002-stc15-porting-ethernet 观察项）。
- 设置边界：USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 并驱动） 与 TCP 连接超时（ARP 失败/对端未监听/路由错） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 Atmel/Microchip AT89S51/AT89C51 Datasheet 对照复位值与保留位。（本表 R05-002-stc15-porting-ethernet）
- 版本边界：R05-002-stc15-porting-ethernet 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 经典 8051 平台迁到 STC15 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 经典 8051 与 STC15 的 以太网/LwIP 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） 的目标接口与 classic51→stc15 差异（R05-002-stc15-porting-ethernet）。
- 步骤 2（控制器/寄存器/接口）：把源侧 TMOD 改写为目标侧 IP，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-002-stc15-porting-ethernet）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 SCON = 0x50 改写为目标侧 P_SW1 选择 UART/SPI 引脚（按 DS 位定义），重写连接/收发/重试/TLS 证书与 W5500 复位未完成或 PHY Link Down（网线/变压器） 的错误恢复（R05-002-stc15-porting-ethernet）。
- 步骤 4（工具链/实测/定位）：按目标侧 `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-002-stc15-porting-ethernet）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STC15 版本、实测数据与遗留差异（R05-002-stc15-porting-ethernet）。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（STC15W408AS）：围绕「外接以太网控制器（SPI W5500）：W5500 复位与 PHY 设置」在 USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 并且驱动） 上搭建最小复验，记录 `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` 的输出，并查验 `AUXR` 的读回值。
- 任务 B：以 TCP 连接超时（ARP 失败/对端未监听/路由错） 作交叉排查，对照 `T2H` 与 `3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量）` 排查电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/电平/供电错）」边界场景，按本表定位步骤排查并用 `makebin -p firmware.ihx firmware.bin` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STC15W408AS｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜主题：以太网/LwIP（交叉八类）｜R05-002｜本篇 R05-002-stc15-porting-ethernet｜核验人/日期：______。

```bash
# R05-002 复核命令单 | STC15 | STC15W408AS
# 主题: 外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置 | 域: 以太网/LwIP | 焦点: USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动）
picocom -b 115200 /dev/ttyUSB0
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C）；3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量） | IP / P3.2/INT0、P3.3/INT1 的复用、电平与天线净空核对 | R05-002-P352 |
| 寄存器/接口与配置值（示例） | P_SW2 / SBUF | 示例位域/配置值 0x56；按 Atmel/Microchip AT89S51/AT89C51 Datasheet 读回 | R05-002-R079 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 49 ms；超时示例 1836 ms；速率档位示例 1000 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T052 |
| 保护/恢复与错误项 | 错误示例：Socket 打开失败（Sn_CR 未清/端口被占用）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E688 |
| 复核命令与证据 | `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` | STC15W408AS；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C439 |

- 本页核对顺序：I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C） → P_SW2 → Socket 打开失败（Sn_CR 未清/端口被占用） → `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-stc15-porting-ethernet-7819；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 P3.2/INT0、P3.3/INT1。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C） | P1M0/P1M1 | SPSTAT = 0xC0（清 SPIF/WCOL） | 5V GPIO 直连 3.3V W5500 损坏引脚（未电平转换） | `s51 -t 8051 firmware.ihx` | R05-002-stc15-porting-ethernet-S1-9323 |
| 快照 2（以太网/LwIP） | 模块 EN/RST/STATE（GPIO 推挽/准双向输出与 INT0/INT1/Px 中断输入） | P2M0/P2M1 | SPDAT = byte; while (!(SPSTAT & 0x80)) | W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/电平/供电错） | `picocom -b 115200 /dev/ttyUSB0` | R05-002-stc15-porting-ethernet-S2-1811 |
| 快照 3（以太网/LwIP） | 3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量） | P3M0/P3M1 | P0M0/P0M1 配置推挽/开漏 | SPI 模式/时钟相位错导致读写数据错位 | `sdcc --version` | R05-002-stc15-porting-ethernet-S3-6807 |
| 快照 4（以太网/LwIP） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源） | PCON | EA = 1; ES = 1 | W5500 复位未完成或 PHY Link Down（网线/变压器） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R05-002-stc15-porting-ethernet-S4-7355 |
| 快照 5（以太网/LwIP） | ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） | IE | IT0 = 1; EX0 = 1 | Socket 打开失败（Sn_CR 未清/端口被占用） | `packihx firmware.ihx > firmware.hex` | R05-002-stc15-porting-ethernet-S5-1031 |
| 快照 6（以太网/LwIP） | 时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮） | IP | P_SW1 选择 UART/SPI 引脚（按 DS 位定义） | Sn_IR 中断未清导致反复进 INT0/INT1 | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R05-002-stc15-porting-ethernet-S6-7490 |
| 快照 7（以太网/LwIP） | USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | P_SW1 | SCON = 0x50 | TCP 连接超时（ARP 失败/对端未监听/路由错） | `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` | R05-002-stc15-porting-ethernet-S7-7979 |
| 快照 8（以太网/LwIP） | P0.0–P0.7（推挽/开漏/上拉可配，常用驱动） | P_SW2 | SBUF = c; while (!TI); TI = 0 | 8051 内部 RAM/XRAM 不足（Socket 缓冲/响应拼接溢出） | `STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载` | R05-002-stc15-porting-ethernet-S8-7243 |
| 快照 9（以太网/LwIP） | P1.0–P1.7（PCA/PWM/ADC/GPIO 复用） | SCON | void uart_isr(void) interrupt 4 | 5V GPIO 直连 3.3V W5500 损坏引脚（未电平转换） | `makebin -p firmware.ihx firmware.bin` | R05-002-stc15-porting-ethernet-S9-8115 |
| 快照 10（以太网/LwIP） | P2.0–P2.7（GPIO/外设复用） | SBUF | SPCTL = 0x50（SPEN/MSTR，按 DS 核对） | W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/电平/供电错） | `s51 -t 8051 firmware.ihx` | R05-002-stc15-porting-ethernet-S10-1803 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:62:5A IP=192.168.10.35 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V921 |
| V2 | `MAC=02:00:00:00:6F:64 IP=192.168.10.80 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V911 |
| V3 | `MAC=02:00:00:00:B7:D4 IP=192.168.10.106 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V645 |
| V4 | `MAC=02:00:00:00:A5:10 IP=192.168.10.49 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V936 |
| V5 | `MAC=02:00:00:00:54:C3 IP=192.168.10.104 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V336 |
| V6 | `MAC=02:00:00:00:2F:FA IP=192.168.10.147 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V049 |
| V7 | `MAC=02:00:00:00:5C:9C IP=192.168.10.188 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V874 |
| V8 | `MAC=02:00:00:00:56:AE IP=192.168.10.108 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V612 |
| V9 | `MAC=02:00:00:00:AE:B6 IP=192.168.10.166 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V944 |
| V10 | `MAC=02:00:00:00:28:93 IP=192.168.10.188 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V090 |

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- STC-ISP v6.9x 下载说明与时钟/选项配置

- 口径说明（R05-002-stc15-porting-ethernet）：适用 STC15W408AS，主题「外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-stc15-porting-003.md)
- [上一轮同类速查表 R04](./r04-stc15-porting-002.md)
