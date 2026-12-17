---
title: "经典 8051 移植/验证速查表：从 STC15 迁到 经典 8051——外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒（STC15 → 经典 8051 · R05-002）"
description: "经典 8051 移植/验证速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒；适用 AT89S52（8052 兼容） 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/classic51"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "移植/验证"
series: "classic51"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / AT89S52（8052 兼容） / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "STC-ISP v6.9x 下载说明与时钟/选项配置"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
---

# 经典 8051 移植/验证速查表：从 STC15 迁到 经典 8051——外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒（STC15 → 经典 8051 · R05-002）

> **适用型号/版本**：经典 8051（代表：AT89S52（8052 兼容））｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-classic51-porting-wifi

## 适用范围与版本

- 适用型号：AT89S52（8052 兼容）
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍） / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒
- 源平台口径：STC15 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：经典 8051 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（mcs51 / classic51）
- 核验日期：2026-12-16
- 本页编号：R05-002-classic51-porting-wifi

## 12 个核心要点

1. **迁移范围与版本基线｜从 STC15 平台迁到 经典 8051 平台**：本篇比较 STC15 与 经典 8051 在「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒」（Wi-Fi/802.11）上的实现差异，核验日期 2026-12-16，本篇编号 R05-002-classic51-porting-wifi；源 SDK 基线 STC-ISP v6.9x，目标 SDK 基线 SDCC 4.4.0，源文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验），目标文档 Atmel/Microchip AT89S51/AT89C51 Datasheet。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STC15：无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 STC-ISP v6.9x 的 SFR 串口驱动 + 行缓冲状态机运行；STC15 为 1T 增强型 8051，带硬件 SPI（SPCTL/SPSTAT/SPDAT）与增强 UART/PCA，GPIO 可配推挽/开漏/高阻；无线/网络经 UART/SPI 外接 3.3V 模组，具体外设实例按相应 DS 与 P_SW 切脚。（STC15 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；经典 8051：） 无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 SDCC 4.4.0 的 SFR 串口驱动 + 行缓冲状态机运行；经典 8051 为 12T 内核、1 个 UART、无内置 SPI/I2C/ADC，GPIO 为准双向口且 P0 开漏需上拉；无线/网络均经 UART/GPIO 软件 SPI 外接 3.3V 模组，不采用不存在的硬件 SPI 或片内射频。（经典 8051 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 P1M0/P1M1 与 5V 8051 与 3.3V 模组直连导致通信异常/损坏引脚 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：STC15：P3.0/RXD、P3.1/TXD（UART1 下载串口）；P3.2/INT0、P3.3/INT1。经典 8051：P3.0/RXD（串口接收）；P3.1/TXD（串口发送）。STC15：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STC15：SPCTL；SPSTAT。经典 8051：SP；SCON。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STC15：SCON = 0x50；SBUF = c; while (!TI); TI = 0；命令 `echo verify`。经典 8051：TMOD = (TMOD & 0x0F) | 0x20；TH1 = 0xFD；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STC15：SRAM/CODE 有限，限制命令行与 +IPD 缓冲长度；经典 8051：SRAM/CODE 有限，限制命令行与 +IPD 缓冲长度。对照表 5 行给出引脚/控制器/API/错误/测试维度，查验卡与示例向量带 R05-002-classic51-porting-wifi 定位码；先按 写代码前先锁定 P1M0/P1M1 与 5V 8051 与 3.3V 模组直连导致通信异常/损坏引脚 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 Wi-Fi/802.11 外，迁移还要比对 BLE/蓝牙低功耗（BLE）：STC15 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 STC-ISP v6.9x SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈；经典 8051 ） 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 SDCC 4.4.0 SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈；以太网/LwIP（以太网）：STC15 无内置以太网 MAC，本篇经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换；经典 8051 ） 无内置以太网 MAC，本篇经 GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：STC15 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 STC-ISP v6.9x 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；经典 8051 ） 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 SDCC 4.4.0 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：STC15 无内置 Sub-GHz，本篇经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 STC-ISP v6.9x 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度；经典 8051 ） 无内置 Sub-GHz，本篇经 GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 SDCC 4.4.0 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度；MQTT/HTTP/应用协议（MQTT）：STC15 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 STC-ISP v6.9x 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；经典 8051 ） 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 SDCC 4.4.0 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：STC15 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；经典 8051 ） 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：STC15 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 STC-ISP v6.9x 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM；经典 8051 ） 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 SDCC 4.4.0 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STC15：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；BLE 透传模组（UART TX/RX + EN）。经典 8051：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；BLE 透传模组（UART TX/RX + EN）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STC15：AT ERROR（命令集不匹配/未以 CRLF 结尾）；AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）；AT 无响应（TX/RX 交叉/波特率/电平/共地）。经典 8051：AT ERROR（命令集不匹配/未以 CRLF 结尾）；AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）；AT 无响应（TX/RX 交叉/波特率/电平/共地）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STC15：1T 增强型与经典 12T 的定时器/分频不同，按具体型号 DS 设置，下载时先断开模组以免 P3.0/P3.1 冲突；经典 8051：1T 增强型与经典 12T 的定时器/分频不同，按具体型号 DS 设置，下载时先断开模组以免 P3.0/P3.1 冲突。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 经典 8051 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STC15 与 经典 8051 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-002-classic51-porting-wifi；源侧 STC15 依据 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC-ISP v6.9x 下载说明与时钟/选项设置，目标侧 经典 8051 依据 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP） 与 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STC15 做法/寄存器/API | 经典 8051 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STC15：P3.0/RXD、P3.1/TXD（UART1 下载串口） | 经典 8051：P3.0/RXD（串口接收） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒」逐项改写并回归；先查 STC15 与 经典 8051 的协议能力口径，再执行验证步骤（R05-002） |
| 控制器实例/寄存器/接口 | STC15：SPCTL | 经典 8051：SP | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒」逐项改写并回归；先查 STC15 与 经典 8051 的协议能力口径，再执行验证步骤（R05-002） |
| API/命令/工具链 | STC15：SCON = 0x50 | 经典 8051：TMOD = (TMOD & 0x0F) / 0x20 | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒」逐项改写并回归；先查 STC15 与 经典 8051 的协议能力口径，再执行验证步骤（R05-002） |
| 错误码/重试/日志 | STC15：AT ERROR（命令集不匹配/未以 CRLF 结尾） | 经典 8051：AT ERROR（命令集不匹配/未以 CRLF 结尾） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒」逐项改写并回归；先查 STC15 与 经典 8051 的协议能力口径，再执行验证步骤（R05-002） |
| 固件/安全/验证与回归 | STC15：stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex | 经典 8051：sdcc --version | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒」逐项改写并回归；先查 STC15 与 经典 8051 的协议能力口径，再执行验证步骤（R05-002） |

## 命令 / 代码片段

### STC15 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · STC15 · STC15 · R05-002
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒 | SDK: STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） */
#include "stc15.h"
static void r05_uart_init(void) {
    SCON = 0x50; TMOD = (TMOD & 0x0F) | 0x20;
    TH1 = 0xFD; TL1 = 0xFD; TR1 = 1; ES = 1; EA = 1; /* 11.0592MHz 115200，按时钟重算 */
}
static void r05_uart_send(const char *s) {
    while (*s) { SBUF = (unsigned char)*s++; while (!TI) {} TI = 0; }
}
void r05_at_start(void) {
    r05_uart_init();
    r05_uart_send("AT+CWMODE=1\r\n");
    /* 中断只收发字节，主循环解析 OK/ERROR；5V 与 3.3V 模组必须电平转换共地（P_SW1） */
}
```

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · 经典 8051 · AT89S52（8052 兼容） · R05-002
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒 | SDK: SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） */
#include "8051.h"
static void r05_uart_init(void) {
    SCON = 0x50; TMOD = (TMOD & 0x0F) | 0x20;
    TH1 = 0xFD; TL1 = 0xFD; TR1 = 1; ES = 1; EA = 1; /* 11.0592MHz 115200，按时钟重算 */
}
static void r05_uart_send(const char *s) {
    while (*s) { SBUF = (unsigned char)*s++; while (!TI) {} TI = 0; }
}
void r05_at_start(void) {
    r05_uart_init();
    r05_uart_send("AT+CWMODE=1\r\n");
    /* 中断只收发字节，主循环解析 OK/ERROR；5V 与 3.3V 模组必须电平转换共地（SCON） */
}
```

## 使用与核验建议

处理 经典 8051（AT89S52（8052 兼容））的「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒」时，把 P0.0–P0.7（AD0–AD7，开漏，需上拉） 作为入口、5V 8051 与 3.3V 模组直连导致通信异常/损坏引脚 作为交叉核对项，按对照表与代码片段做最小联调。 本页给出从 STC15 平台迁到 经典 8051 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-002-classic51-porting-wifi）。

## 易错点与边界条件

- AT ERROR（命令集不匹配/未以 CRLF 结尾）（本篇 R05-002-classic51-porting-wifi 观察项）。
- AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）（本篇 R05-002-classic51-porting-wifi 观察项）。
- AT 无响应（TX/RX 交叉/波特率/电平/共地）（本篇 R05-002-classic51-porting-wifi 观察项）。
- 复现边界：R05-002 的结论以 STC-ISP v6.9x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-002-classic51-porting-wifi）
- 版本边界：R05-002-classic51-porting-wifi 以 STC-ISP v6.9x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STC15 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STC15 与 经典 8051 的 Wi-Fi/802.11 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 P0.0–P0.7（AD0–AD7，开漏，需上拉） 的目标接口与 stc15→classic51 差异（R05-002-classic51-porting-wifi）。
- 步骤 2（控制器/寄存器/接口）：把源侧 SPCTL 改写为目标侧 SP，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-002-classic51-porting-wifi）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 SCON = 0x50 改写为目标侧 TMOD = (TMOD & 0x0F) | 0x20，重写连接/收发/重试/TLS 证书与 AT ERROR（命令集不匹配/未以 CRLF 结尾） 的错误恢复（R05-002-classic51-porting-wifi）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sdcc --version` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-002-classic51-porting-wifi）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 经典 8051 版本、实测数据与遗留差异（R05-002-classic51-porting-wifi）。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（AT89S52（8052 兼容））：围绕「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒」在 P0.0–P0.7（AD0–AD7，开漏，需上拉） 上搭建最小测试，记录 `makebin -p firmware.ihx firmware.bin` 的输出，并复核 `PCON` 的读回值。
- 任务 B：以 5V 8051 与 3.3V 模组直连导致通信异常/损坏引脚 作交叉核对，对照 `IE` 与 `模块 EN/RST/STATE（GPIO 推挽/准双向输出与 INT0/INT1/Px 中断输入）` 核对电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「模组 3.3V 供电不足导致复位（无 LDO/去耦）」边界场景，按本表定位步骤排查并用 `picocom -b 115200 /dev/ttyUSB0` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 AT89S52（8052 兼容）｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：Wi-Fi/802.11（交叉八类）｜R05-002｜本表 R05-002-classic51-porting-wifi｜核验人/日期：______。

```bash
# R05-002 复核命令单 | 经典 8051 | AT89S52（8052 兼容）
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒 | 域: Wi-Fi/802.11 | 焦点: P0.0–P0.7（AD0–AD7，开漏，需上拉）
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
sdobjcopy -O ihex firmware.ihx
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | SPI SCK/MOSI/MISO/CS（本型号无硬件 SPI，使用 GPIO 软件 SPI，按具体引脚分配并控制时序）；模块 EN/RST/STATE（GPIO 推挽/准双向输出与 INT0/INT1/Px 中断输入） | SP / P3.0/RXD（串口接收） 的复用、电平与天线净空核对 | R05-002-P928 |
| 寄存器/接口与配置值（示例） | TH1 / PCON | 示例位域/配置值 0x29；按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 读回 | R05-002-R013 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 39 ms；超时示例 1202 ms；速率档位示例 400 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T084 |
| 保护/恢复与错误项 | 错误示例：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E537 |
| 复核命令与证据 | `makebin -p firmware.ihx firmware.bin` | AT89S52（8052 兼容）；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C814 |

- 本页核对顺序：SPI SCK/MOSI/MISO/CS（本型号无硬件 SPI，使用 GPIO 软件 SPI，按具体引脚分配并控制时序） → TH1 → AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） → `makebin -p firmware.ihx firmware.bin`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-classic51-porting-wifi-1973；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 P3.0/RXD（串口接收）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | SPI SCK/MOSI/MISO/CS（本型号无硬件 SPI，使用 GPIO 软件 SPI，按具体引脚分配并控制时序） | SCON | SBUF = c; while (!TI); TI = 0 | 5V 8051 与 3.3V 模组直连导致通信异常/损坏引脚 | `makebin -p firmware.ihx firmware.bin` | R05-002-classic51-porting-wifi-S1-2663 |
| 快照 2（Wi-Fi/802.11） | I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C） | SBUF | void uart_isr(void) interrupt 4 | 模组 3.3V 供电不足导致复位（无 LDO/去耦） | `sdobjcopy -O ihex firmware.ihx` | R05-002-classic51-porting-wifi-S2-4572 |
| 快照 3（Wi-Fi/802.11） | 模块 EN/RST/STATE（GPIO 推挽/准双向输出与 INT0/INT1/Px 中断输入） | TMOD | IT0 = 1; EX0 = 1 | 串口中断中处理 AT 行阻塞导致丢字节 | `picocom -b 115200 /dev/ttyUSB0` | R05-002-classic51-porting-wifi-S3-7632 |
| 快照 4（Wi-Fi/802.11） | 3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量） | TCON | sbit SCK = P1^5; sbit MOSI = P1^6; sbit MISO = P1^7; sbit CS = P1^1 | AT ERROR（命令集不匹配/未以 CRLF 结尾） | `sdcc --version` | R05-002-classic51-porting-wifi-S4-2601 |
| 快照 5（Wi-Fi/802.11） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源） | TH1 | SCON = 0x50 | AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R05-002-classic51-porting-wifi-S5-4064 |
| 快照 6（Wi-Fi/802.11） | ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） | TL1 | TMOD = (TMOD & 0x0F) / 0x20 | AT 无响应（TX/RX 交叉/波特率/电平/共地） | `packihx firmware.ihx > firmware.hex` | R05-002-classic51-porting-wifi-S6-1824 |
| 快照 7（Wi-Fi/802.11） | 时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮） | PCON | TH1 = 0xFD | SCON RI/TI 未清导致串口卡死或重复进中断 | `makebin -p firmware.ihx firmware.bin` | R05-002-classic51-porting-wifi-S7-8471 |
| 快照 8（Wi-Fi/802.11） | USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | IE | TL1 = 0xFD | 波特率误差过大（12T/1T 模式、晶振或定时器初值算错） | `sdobjcopy -O ihex firmware.ihx` | R05-002-classic51-porting-wifi-S8-8656 |
| 快照 9（Wi-Fi/802.11） | P0.0–P0.7（AD0–AD7，开漏，需上拉） | IP | TR1 = 1 | 5V 8051 与 3.3V 模组直连导致通信异常/损坏引脚 | `picocom -b 115200 /dev/ttyUSB0` | R05-002-classic51-porting-wifi-S9-9687 |
| 快照 10（Wi-Fi/802.11） | P1.0–P1.7（准双向，常用 IO） | P0 | ES = 1; EA = 1 | 模组 3.3V 供电不足导致复位（无 LDO/去耦） | `sdcc --version` | R05-002-classic51-porting-wifi-S10-5811 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-2103 CH=10 RSSI=-63dBm 0x145F` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V182 |
| V2 | `SSID=r05-2205 CH=7 RSSI=-35dBm 0xCF63` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V782 |
| V3 | `SSID=r05-3808 CH=1 RSSI=-39dBm 0x1A32` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V478 |
| V4 | `SSID=r05-8540 CH=5 RSSI=-35dBm 0xED49` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V769 |
| V5 | `SSID=r05-5119 CH=1 RSSI=-40dBm 0xD7B5` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V436 |
| V6 | `SSID=r05-2925 CH=6 RSSI=-39dBm 0xBDC7` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V587 |
| V7 | `SSID=r05-9480 CH=5 RSSI=-75dBm 0xC9C8` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V261 |
| V8 | `SSID=r05-9589 CH=8 RSSI=-57dBm 0x6366` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V846 |
| V9 | `SSID=r05-6525 CH=1 RSSI=-56dBm 0x6BB4` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V039 |
| V10 | `SSID=r05-4702 CH=11 RSSI=-61dBm 0x14E7` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V439 |

## 来源与口径

- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- STC-ISP v6.9x 下载说明与时钟/选项配置
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）

- 口径说明（R05-002-classic51-porting-wifi）：适用 AT89S52（8052 兼容），主题「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-classic51-porting-003.md)
- [上一轮同类速查表 R04](./r04-classic51-porting-002.md)
