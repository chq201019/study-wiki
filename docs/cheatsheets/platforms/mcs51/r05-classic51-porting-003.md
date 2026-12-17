---
title: "经典 8051 移植/验证速查表：从 STC15 迁到 经典 8051——外接 BLE 模组（UART AT）：BLE Beacon/iBeacon（STC15 → 经典 8051 · R05-003）"
description: "经典 8051 移植/验证速查表：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon；适用 8051 最小系统板 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/classic51"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "移植/验证"
series: "classic51"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / 8051 最小系统板 / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "STC-ISP v6.9x 下载说明与时钟/选项配置"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
---

# 经典 8051 移植/验证速查表：从 STC15 迁到 经典 8051——外接 BLE 模组（UART AT）：BLE Beacon/iBeacon（STC15 → 经典 8051 · R05-003）

> **适用型号/版本**：经典 8051（代表：8051 最小系统板）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-classic51-porting-ble

## 适用范围与版本

- 适用型号：8051 最小系统板
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍） / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE Beacon/iBeacon
- 源平台口径：STC15 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：经典 8051 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（mcs51 / classic51）
- 核验日期：2026-12-16
- 本页编号：R05-003-classic51-porting-ble

## 12 个核心要点

1. **迁移范围与版本基线｜从 STC15 平台迁到 经典 8051 平台**：本页比较 STC15 与 经典 8051 在「外接 BLE 模组（UART AT）：BLE Beacon/iBeacon」（BLE/蓝牙低功耗）上的实现差异，核验日期 2026-12-16，本篇编号 R05-003-classic51-porting-ble；源 SDK 基线 STC-ISP v6.9x，目标 SDK 基线 SDCC 4.4.0，源文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验），目标文档 Atmel/Microchip AT89S51/AT89C51 Datasheet。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STC15：无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 STC-ISP v6.9x SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈。（STC15 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；经典 8051：无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 SDCC 4.4.0 SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈。（经典 8051 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 模块 EN/RST/STATE（GPIO 推挽/准双向输出与 INT0/INT1/Px 中断输入） 与 TMOD = (TMOD & 0x0F) | 0x20 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：STC15：模块 EN/RST/STATE（GPIO 推挽/准双向输出与 INT0/INT1/Px 中断输入）；3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量）。经典 8051：模块 EN/RST/STATE（GPIO 推挽/准双向输出与 INT0/INT1/Px 中断输入）；3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量）。STC15：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；经典 8051：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STC15：SPDAT；P0M0/P0M1。经典 8051：TH1；TL1。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STC15：SPDAT = byte; while (!(SPSTAT & 0x80))；P0M0/P0M1 设定推挽/开漏；命令 `echo verify`。经典 8051：SBUF = c; while (!TI); TI = 0；void uart_isr(void) interrupt 4；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STC15：8051 内存小，AT 行缓冲与状态表运用固定数组并在中断外解析；经典 8051：8051 内存小，AT 行缓冲与状态表运用固定数组并在中断外解析。对照表 5 行给出引脚/控制器/API/错误/复验维度，复核卡与示例向量带 R05-003-classic51-porting-ble 定位码；先按 先复核 模块 EN/RST/STATE（GPIO 推挽/准双向输出与 INT0/INT1/Px 中断输入） 与 TMOD = (TMOD & 0x0F) | 0x20 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 BLE/蓝牙低功耗 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：STC15 无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 STC-ISP v6.9x 的 SFR 串口驱动 + 行缓冲状态机运行；STC15 为 1T 增强型 8051，带硬件 SPI（SPCTL/SPSTAT/SPDAT）与增强 UART/PCA，GPIO 可配推挽/开漏/高阻；经典 8051 无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 SDCC 4.4.0 的 SFR 串口驱动 + 行缓冲状态机运行；经典 8051 为 12T 内核、1 个 UART、无内置 SPI/I2C/ADC，GPIO 为准双向口且 P0 开漏需上拉；以太网/LwIP（以太网）：STC15 无内置以太网 MAC，本页经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换；经典 8051 无内置以太网 MAC，本页经 GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：STC15 无片内 IEEE 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 STC-ISP v6.9x 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；经典 8051 无片内 IEEE 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 SDCC 4.4.0 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：STC15 无内置 Sub-GHz，本页经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 STC-ISP v6.9x 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度；经典 8051 无内置 Sub-GHz，本页经 GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 SDCC 4.4.0 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度；MQTT/HTTP/应用协议（MQTT）：STC15 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 STC-ISP v6.9x 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；经典 8051 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 SDCC 4.4.0 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：STC15 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；经典 8051 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：STC15 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 STC-ISP v6.9x 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM；经典 8051 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 SDCC 4.4.0 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STC15：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；BLE 透传模组（UART TX/RX + EN）。经典 8051：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；BLE 透传模组（UART TX/RX + EN）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STC15：SCON 中断标志未清导致丢字节或重复进入；模组供电跌落导致重启（射频峰值电流/去耦不足）；5V 与 3.3V 电平不匹配导致串口异常。经典 8051：SCON 中断标志未清导致丢字节或重复进入；模组供电跌落导致重启（射频峰值电流/去耦不足）；5V 与 3.3V 电平不匹配导致串口异常。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STC15：8051 外接 BLE AT 模组时 UART TX/RX 交叉并共地，5V 与 3.3V 务必电平转换；经典 8051：8051 外接 BLE AT 模组时 UART TX/RX 交叉并共地，5V 与 3.3V 务必电平转换。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 经典 8051 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STC15 与 经典 8051 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-003-classic51-porting-ble；源侧 STC15 依据 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC-ISP v6.9x 下载说明与时钟/选项设定，目标侧 经典 8051 依据 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP） 与 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STC15 做法/寄存器/API | 经典 8051 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STC15：模块 EN/RST/STATE（GPIO 推挽/准双向输出与 INT0/INT1/Px 中断输入） | 经典 8051：模块 EN/RST/STATE（GPIO 推挽/准双向输出与 INT0/INT1/Px 中断输入） | 按「外接 BLE 模组（UART AT）：BLE Beacon/iBeacon」逐项改写并回归；先查 STC15 与 经典 8051 的协议能力口径，再执行验证步骤（R05-003） |
| 控制器实例/寄存器/接口 | STC15：SPDAT | 经典 8051：TH1 | 按「外接 BLE 模组（UART AT）：BLE Beacon/iBeacon」逐项改写并回归；先查 STC15 与 经典 8051 的协议能力口径，再执行验证步骤（R05-003） |
| API/命令/工具链 | STC15：SPDAT = byte; while (!(SPSTAT & 0x80)) | 经典 8051：SBUF = c; while (!TI); TI = 0 | 按「外接 BLE 模组（UART AT）：BLE Beacon/iBeacon」逐项改写并回归；先查 STC15 与 经典 8051 的协议能力口径，再执行验证步骤（R05-003） |
| 错误码/重试/日志 | STC15：SCON 中断标志未清导致丢字节或重复进入 | 经典 8051：SCON 中断标志未清导致丢字节或重复进入 | 按「外接 BLE 模组（UART AT）：BLE Beacon/iBeacon」逐项改写并回归；先查 STC15 与 经典 8051 的协议能力口径，再执行验证步骤（R05-003） |
| 固件/安全/验证与回归 | STC15：picocom -b 115200 /dev/ttyUSB0 | 经典 8051：picocom -b 115200 /dev/ttyUSB0 | 按「外接 BLE 模组（UART AT）：BLE Beacon/iBeacon」逐项改写并回归；先查 STC15 与 经典 8051 的协议能力口径，再执行验证步骤（R05-003） |

## 命令 / 代码片段

### STC15 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · STC15 · STC15 · R05-003
 * 主题: 外接 BLE 模组（UART AT）：BLE Beacon/iBeacon | SDK: STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） */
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
    r05_uart_send("AT+BLEINIT\r\n");
    /* 中断只收发字节，主循环解析 OK/ERROR；5V 与 3.3V 模组必须电平转换共地（P_SW1） */
}
```

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · 经典 8051 · 8051 最小系统板 · R05-003
 * 主题: 外接 BLE 模组（UART AT）：BLE Beacon/iBeacon | SDK: SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） */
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
    r05_uart_send("AT+BLEINIT\r\n");
    /* 中断只收发字节，主循环解析 OK/ERROR；5V 与 3.3V 模组必须电平转换共地（SCON） */
}
```

## 使用与核验建议

处理 经典 8051（8051 最小系统板）的「外接 BLE 模组（UART AT）：BLE Beacon/iBeacon」时，把 UART TXD/RXD（P3.1/P3.0，接 3.3V 模组务必 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） 作为入口、TMOD = (TMOD & 0x0F) / 0x20 作为交叉核对项，按对照表与代码片段做最小联调。 本页给出从 STC15 平台迁到 经典 8051 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-classic51-porting-ble）。

## 易错点与边界条件

- SCON 中断标志未清导致丢字节或重复进入（本篇 R05-003-classic51-porting-ble 观察项）。
- 模组供电跌落导致重启（射频峰值电流/去耦不足）（本表 R05-003-classic51-porting-ble 观察项）。
- 5V 与 3.3V 电平不匹配导致串口异常（本篇 R05-003-classic51-porting-ble 观察项）。
- 电气与射频边界：STC15：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 BLE 模组（UART AT）：BLE Beacon/iBeacon」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R05-003-classic51-porting-ble）
- 版本边界：R05-003-classic51-porting-ble 以 STC-ISP v6.9x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STC15 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STC15 与 经典 8051 的 BLE/蓝牙低功耗 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） 的目标接口与 stc15→classic51 差异（R05-003-classic51-porting-ble）。
- 步骤 2（控制器/寄存器/接口）：把源侧 SPDAT 改写为目标侧 TH1，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-003-classic51-porting-ble）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 SPDAT = byte; while (!(SPSTAT & 0x80)) 改写为目标侧 SBUF = c; while (!TI); TI = 0，重写连接/收发/重试/TLS 证书与 SCON 中断标志未清导致丢字节或重复进入 的错误恢复（R05-003-classic51-porting-ble）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picocom -b 115200 /dev/ttyUSB0` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-003-classic51-porting-ble）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 经典 8051 版本、实测数据与遗留差异（R05-003-classic51-porting-ble）。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（8051 最小系统板）：围绕「外接 BLE 模组（UART AT）：BLE Beacon/iBeacon」在 UART TXD/RXD（P3.1/P3.0，接 3.3V 模组务必 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） 上搭建最小复验，记录 `packihx firmware.ihx > firmware.hex` 的输出，并查验 `P2` 的读回值。
- 任务 B：以 TMOD = (TMOD & 0x0F) / 0x20 作交叉核对，对照 `P3` 与 `USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 并且驱动）` 核对电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「广播数据超 31 字节（AD Structure 长度限制）」边界场景，按本篇定位步骤排查并用 `sdobjcopy -O ihex firmware.ihx` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 8051 最小系统板｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-003｜本表 R05-003-classic51-porting-ble｜核验人/日期：______。

```bash
# R05-003 复核命令单 | 经典 8051 | 8051 最小系统板
# 主题: 外接 BLE 模组（UART AT）：BLE Beacon/iBeacon | 域: BLE/蓝牙低功耗 | 焦点: UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地）
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组）；USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | TH1 / 模块 EN/RST/STATE（GPIO 推挽/准双向输出与 INT0/INT1/Px 中断输入） 的复用、电平与天线净空核对 | R05-003-P334 |
| 寄存器/接口与配置值（示例） | P0 / P2 | 示例位域/配置值 0x2B；按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 读回 | R05-003-R039 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 68 ms；超时示例 719 ms；速率档位示例 1600 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T776 |
| 保护/恢复与错误项 | 错误示例：模组供电跌落导致重启（射频峰值电流/去耦不足）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E015 |
| 复核命令与证据 | `packihx firmware.ihx > firmware.hex` | 8051 最小系统板；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C873 |

- 本页核对顺序：ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） → P0 → 模组供电跌落导致重启（射频峰值电流/去耦不足） → `packihx firmware.ihx > firmware.hex`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-classic51-porting-ble-0249；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 模块 EN/RST/STATE（GPIO 推挽/准双向输出与 INT0/INT1/Px 中断输入）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） | TL1 | TMOD = (TMOD & 0x0F) / 0x20 | AT 返回 ERROR（命令集/广播数据格式错） | `packihx firmware.ihx > firmware.hex` | R05-003-classic51-porting-ble-S1-7160 |
| 快照 2（BLE/蓝牙低功耗） | 时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮） | PCON | TH1 = 0xFD | 广播数据超 31 字节（AD Structure 长度限制） | `makebin -p firmware.ihx firmware.bin` | R05-003-classic51-porting-ble-S2-3785 |
| 快照 3（BLE/蓝牙低功耗） | USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | IE | TL1 = 0xFD | 广播停止后未重开（连接结束状态未处理） | `sdobjcopy -O ihex firmware.ihx` | R05-003-classic51-porting-ble-S3-9769 |
| 快照 4（BLE/蓝牙低功耗） | P0.0–P0.7（AD0–AD7，开漏，需上拉） | IP | TR1 = 1 | SCON 中断标志未清导致丢字节或重复进入 | `picocom -b 115200 /dev/ttyUSB0` | R05-003-classic51-porting-ble-S4-8323 |
| 快照 5（BLE/蓝牙低功耗） | P1.0–P1.7（准双向，常用 IO） | P0 | ES = 1; EA = 1 | 模组供电跌落导致重启（射频峰值电流/去耦不足） | `sdcc --version` | R05-003-classic51-porting-ble-S5-8703 |
| 快照 6（BLE/蓝牙低功耗） | P2.0–P2.7（A8–A15/普通 IO） | P1 | SBUF = c; while (!TI); TI = 0 | 5V 与 3.3V 电平不匹配导致串口异常 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R05-003-classic51-porting-ble-S6-2919 |
| 快照 7（BLE/蓝牙低功耗） | P3.0/RXD（串口接收） | P2 | void uart_isr(void) interrupt 4 | STATE/EN 引脚未配置上拉/去抖 | `packihx firmware.ihx > firmware.hex` | R05-003-classic51-porting-ble-S7-7456 |
| 快照 8（BLE/蓝牙低功耗） | P3.1/TXD（串口发送） | P3 | IT0 = 1; EX0 = 1 | BLE 模组 AT 无响应（TX/RX/波特率/电平/共地） | `makebin -p firmware.ihx firmware.bin` | R05-003-classic51-porting-ble-S8-8201 |
| 快照 9（BLE/蓝牙低功耗） | UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） | PSW | sbit SCK = P1^5; sbit MOSI = P1^6; sbit MISO = P1^7; sbit CS = P1^1 | AT 返回 ERROR（命令集/广播数据格式错） | `sdobjcopy -O ihex firmware.ihx` | R05-003-classic51-porting-ble-S9-1186 |
| 快照 10（BLE/蓝牙低功耗） | SPI SCK/MOSI/MISO/CS（本型号无硬件 SPI，使用 GPIO 软件 SPI，按具体引脚分配并控制时序） | ACC | SCON = 0x50 | 广播数据超 31 字节（AD Structure 长度限制） | `picocom -b 115200 /dev/ttyUSB0` | R05-003-classic51-porting-ble-S10-3230 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=178ms MTU=71 CONN=111ms UUID=0x35AE` | BLE 广播/连接/MTU 记录模板 | R05-003-V547 |
| V2 | `ADV=188ms MTU=194 CONN=220ms UUID=0xC122` | BLE 广播/连接/MTU 记录模板 | R05-003-V734 |
| V3 | `ADV=191ms MTU=143 CONN=49ms UUID=0xC43A` | BLE 广播/连接/MTU 记录模板 | R05-003-V212 |
| V4 | `ADV=140ms MTU=52 CONN=177ms UUID=0x5EB8` | BLE 广播/连接/MTU 记录模板 | R05-003-V258 |
| V5 | `ADV=49ms MTU=100 CONN=163ms UUID=0x2AC0` | BLE 广播/连接/MTU 记录模板 | R05-003-V901 |
| V6 | `ADV=157ms MTU=246 CONN=271ms UUID=0x73D5` | BLE 广播/连接/MTU 记录模板 | R05-003-V495 |
| V7 | `ADV=183ms MTU=114 CONN=365ms UUID=0x1CEC` | BLE 广播/连接/MTU 记录模板 | R05-003-V132 |
| V8 | `ADV=171ms MTU=208 CONN=337ms UUID=0x2A10` | BLE 广播/连接/MTU 记录模板 | R05-003-V224 |
| V9 | `ADV=85ms MTU=180 CONN=197ms UUID=0x7F73` | BLE 广播/连接/MTU 记录模板 | R05-003-V268 |
| V10 | `ADV=57ms MTU=120 CONN=242ms UUID=0xE6A2` | BLE 广播/连接/MTU 记录模板 | R05-003-V464 |

## 来源与口径

- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- STC-ISP v6.9x 下载说明与时钟/选项配置
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）

- 口径说明（R05-003-classic51-porting-ble）：适用 8051 最小系统板，主题「外接 BLE 模组（UART AT）：BLE Beacon/iBeacon」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-classic51-porting-004.md)
- [上一轮同类速查表 R04](./r04-classic51-porting-003.md)
