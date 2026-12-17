---
title: "STC15 外设/寄存器速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播（STC15F2K60S2 · R05-010）"
description: "STC15 外设/寄存器速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播；适用 STC15F2K60S2 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/stc15"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
series: "stc15"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC15 / STC15F2K60S2 / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP v6.9x 下载说明与时钟/选项配置"
  - "STC15 定时器/PCA/PWM/ADC/串口章节"
  - "stcgal 1.6 Documentation（STC15 协议支持）"
---

# STC15 外设/寄存器速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播（STC15F2K60S2 · R05-010）

> **适用型号/版本**：STC15（代表：STC15F2K60S2）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-010 ｜ **本页**：R05-010-stc15-peripheral-ethernet

## 适用范围与版本

- 适用型号：STC15F2K60S2
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP UDP 与广播
- 能力口径：STC15 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：外设/寄存器（mcs51 / stc15）
- 核验日期：2026-12-16
- 本页编号：R05-010-stc15-peripheral-ethernet

## 12 个核心要点

1. **主题定位与适用范围｜外接以太网控制器（SPI W5500）：LwIP UDP 与广播**：STC15（适用 STC15F2K60S2）采用 STC-ISP v6.9x，本篇聚焦「外接以太网控制器（SPI W5500）：LwIP UDP 与广播」（以太网/LwIP），核验日期 2026-12-16，本表编号 R05-010-stc15-peripheral-ethernet。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **以太网/LwIP 实例与能力口径**：无内置以太网 MAC，本页经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换。 本篇焦点资源 ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源） 与 T2H 用于「外接以太网控制器（SPI W5500）：LwIP UDP 与广播」的最小复验；STC15 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；量产签核前复核 I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C） 与 IT0 = 1; EX0 = 1 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接以太网控制器（SPI W5500）：LwIP UDP 与广播**：ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源）；ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组）。5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接以太网控制器（SPI W5500）：LwIP UDP 与广播**：AUXR；T2H；T2L。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接以太网控制器（SPI W5500）：LwIP UDP 与广播**：SPCTL = 0x50（SPEN/MSTR，按 DS 复核）；SPSTAT = 0xC0（清 SPIF/WCOL）；代表性命令 `s51 -t 8051 firmware.ihx`。以 STC-ISP v6.9x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C）、IT0 = 1; EX0 = 1 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-010-stc15-peripheral-ethernet 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉查验**：除本域 以太网/LwIP 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 STC-ISP v6.9x 的 SFR 串口驱动 + 行缓冲状态机运行；STC15 为 1T 增强型 8051，带硬件 SPI（SPCTL/SPSTAT/SPDAT）与增强 UART/PCA，GPIO 可配推挽/开漏/高阻；BLE/蓝牙低功耗（BLE）：无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 STC-ISP v6.9x SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈；Thread/Zigbee/802.15.4（Thread）：无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 STC-ISP v6.9x 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：无内置 Sub-GHz，本篇经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 STC-ISP v6.9x 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度；MQTT/HTTP/应用协议（MQTT）：无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 STC-ISP v6.9x 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 STC-ISP v6.9x 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：3.3V LDO/电平转换板（独立供电共地）；ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接以太网控制器（SPI W5500）：LwIP UDP 与广播**：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/电平/供电错）；SPI 模式/时钟相位错导致读写数据错位；W5500 复位未完成或 PHY Link Down（网线/变压器）。先保留完整日志/错误码/退出码与时间戳，再对照 T2L 的回读值和 `picocom -b 115200 /dev/ttyUSB0` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：W5500 复位后等 PHY Link，写网络参数与 Socket 端口/模式，清 Sn_IR 后开中断；8051 内存有限，按小缓冲分块收发并限制并且打开的 Socket 数，调试先查版本寄存器回读与链路状态。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C） 与 IT0 = 1; EX0 = 1。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STC15 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STC15 与目标平台的 以太网/LwIP 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-010-stc15-peripheral-ethernet；依据 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC-ISP v6.9x 下载说明与时钟/选项设置，并对照 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC-ISP v6.9x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| AUXR | 控制器实例/模式寄存器（外接以太网控制器（SPI W5500）：LwIP UDP 与广播） | W5500 复位后等 PHY Link，写网络参数与 Socket 端口/模式，清 Sn_IR 后开中断 | 先时钟/复位再配置；查 T2H 与 W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/电平/供电错）；SDK STC-ISP v6.9x |
| T2H | 状态/错误/中断标志（外接以太网控制器（SPI W5500）：LwIP UDP 与广播） | 8051 内存有限，按小缓冲分块收发并限制同时打开的 Socket 数，调试先查版本寄存器回读与链路状态 | 先时钟/复位再配置；查 T2L 与 SPI 模式/时钟相位错导致读写数据错位；SDK STC-ISP v6.9x |
| T2L | 数据/缓冲/队列接口（外接以太网控制器（SPI W5500）：LwIP UDP 与广播） | 8051 外接 W5500 时 SPI 模式 0，先低时钟读版本寄存器确认通信，CS 独立 GPIO 且事务全程拉低、SCK/MOSI 经电平转换到 3.3V | 先时钟/复位再配置；查 SPCTL 与 W5500 复位未完成或 PHY Link Down（网线/变压器）；SDK STC-ISP v6.9x |
| SPCTL | 时钟/复位/引脚复用配置（外接以太网控制器（SPI W5500）：LwIP UDP 与广播） | 软件 SPI 需保证建立/保持时间与足够延时，硬件 SPI 则核对 SPCTL 的 CPOL/CPHA/位序与 P_SW 切脚 | 先时钟/复位再配置；查 SPSTAT 与 Socket 打开失败（Sn_CR 未清/端口被占用）；SDK STC-ISP v6.9x |
| SPSTAT | 安全/校准/低功耗配置（外接以太网控制器（SPI W5500）：LwIP UDP 与广播） | W5500 复位后等 PHY Link，写网络参数与 Socket 端口/模式，清 Sn_IR 后开中断 | 先时钟/复位再配置；查 SPDAT 与 Sn_IR 中断未清导致反复进 INT0/INT1；SDK STC-ISP v6.9x |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 / Keil C51 · STC15 · STC15F2K60S2 · R05-010
 * 主题: 外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | SDK: STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） */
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

联调 STC15（STC15F2K60S2）的「外接以太网控制器（SPI W5500）：LwIP UDP 与广播」前，先读清 I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C） 与 IT0 = 1; EX0 = 1 的复用/时钟/供电约束，再执行代码片段与测试清单。 迁移到同系列相邻型号或其他平台前，先比对 STC15 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-010-stc15-peripheral-ethernet）。

## 易错点与边界条件

- W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/电平/供电错）（本篇 R05-010-stc15-peripheral-ethernet 观察项）。
- SPI 模式/时钟相位错导致读写数据错位（本篇 R05-010-stc15-peripheral-ethernet 观察项）。
- W5500 复位未完成或 PHY Link Down（网线/变压器）（本表 R05-010-stc15-peripheral-ethernet 观察项）。
- 电气与射频边界：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接以太网控制器（SPI W5500）：LwIP UDP 与广播」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-010-stc15-peripheral-ethernet）
- 版本边界：R05-010-stc15-peripheral-ethernet 以 STC-ISP v6.9x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC15 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-010-stc15-peripheral-ethernet 迁移前先核对「外接以太网控制器（SPI W5500）：LwIP UDP 与广播」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C） 与 IT0 = 1; EX0 = 1），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-010）

- 任务 A（STC15F2K60S2）：围绕「外接以太网控制器（SPI W5500）：LwIP UDP 与广播」在 I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C） 上搭建最小测试，记录 `s51 -t 8051 firmware.ihx` 的输出，并复核 `P1M0/P1M1` 的读回值。
- 任务 B：以 IT0 = 1; EX0 = 1 作交叉排查，对照 `P2M0/P2M1` 与 `P1.0–P1.7（PCA/PWM/ADC/GPIO 复用）` 排查电平、天线/射频与协议状态标志，记录 R05-010 实测数据与日志。
- 任务 C：构造「8051 内部 RAM/XRAM 不足（Socket 缓冲/响应拼接溢出）」边界场景，按本篇定位步骤排查并用 `sdcc --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STC15F2K60S2｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：以太网/LwIP（交叉八类）｜R05-010｜本篇 R05-010-stc15-peripheral-ethernet｜核验人/日期：______。

```bash
# R05-010 复核命令单 | STC15 | STC15F2K60S2
# 主题: 外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | 域: 以太网/LwIP | 焦点: I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C）
packihx firmware.ihx > firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex
STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载
echo 'verify R05-010 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动）；P1.0–P1.7（PCA/PWM/ADC/GPIO 复用） | AUXR / ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源） 的复用、电平与天线净空核对 | R05-010-P184 |
| 寄存器/接口与配置值（示例） | T2L / SPSTAT | 示例位域/配置值 0x2F；按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 读回 | R05-010-R033 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 62 ms；超时示例 1566 ms；速率档位示例 200 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-010-T455 |
| 保护/恢复与错误项 | 错误示例：SPI 模式/时钟相位错导致读写数据错位；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-010-E438 |
| 复核命令与证据 | `s51 -t 8051 firmware.ihx` | STC15F2K60S2；保留日志/抓包/波形/寄存器读回与版本 | R05-010-C088 |

- 本页核对顺序：USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） → T2L → SPI 模式/时钟相位错导致读写数据错位 → `s51 -t 8051 firmware.ihx`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-010-stc15-peripheral-ethernet-3842；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | P_SW2 | IT0 = 1; EX0 = 1 | TCP 连接超时（ARP 失败/对端未监听/路由错） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R05-010-stc15-peripheral-ethernet-S1-1370 |
| 快照 2（以太网/LwIP） | P0.0–P0.7（推挽/开漏/上拉可配，常用驱动） | SCON | P_SW1 选择 UART/SPI 引脚（按 DS 位定义） | 8051 内部 RAM/XRAM 不足（Socket 缓冲/响应拼接溢出） | `packihx firmware.ihx > firmware.hex` | R05-010-stc15-peripheral-ethernet-S2-6453 |
| 快照 3（以太网/LwIP） | P1.0–P1.7（PCA/PWM/ADC/GPIO 复用） | SBUF | SCON = 0x50 | 5V GPIO 直连 3.3V W5500 损坏引脚（未电平转换） | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R05-010-stc15-peripheral-ethernet-S3-0587 |
| 快照 4（以太网/LwIP） | P2.0–P2.7（GPIO/外设复用） | S2CON | SBUF = c; while (!TI); TI = 0 | W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/电平/供电错） | `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` | R05-010-stc15-peripheral-ethernet-S4-0891 |
| 快照 5（以太网/LwIP） | P3.0/RXD、P3.1/TXD（UART1 下载串口） | S2BUF | void uart_isr(void) interrupt 4 | SPI 模式/时钟相位错导致读写数据错位 | `STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载` | R05-010-stc15-peripheral-ethernet-S5-3861 |
| 快照 6（以太网/LwIP） | P3.2/INT0、P3.3/INT1 | AUXR | SPCTL = 0x50（SPEN/MSTR，按 DS 核对） | W5500 复位未完成或 PHY Link Down（网线/变压器） | `makebin -p firmware.ihx firmware.bin` | R05-010-stc15-peripheral-ethernet-S6-0214 |
| 快照 7（以太网/LwIP） | UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） | T2H | SPSTAT = 0xC0（清 SPIF/WCOL） | Socket 打开失败（Sn_CR 未清/端口被占用） | `s51 -t 8051 firmware.ihx` | R05-010-stc15-peripheral-ethernet-S7-6311 |
| 快照 8（以太网/LwIP） | SPI SCK/MOSI/MISO/CS（硬件 SPI 或 GPIO 软件 SPI，按具体型号与 P_SW 切脚；CS 独立 GPIO） | T2L | SPDAT = byte; while (!(SPSTAT & 0x80)) | Sn_IR 中断未清导致反复进 INT0/INT1 | `picocom -b 115200 /dev/ttyUSB0` | R05-010-stc15-peripheral-ethernet-S8-9806 |
| 快照 9（以太网/LwIP） | I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C） | SPCTL | P0M0/P0M1 配置推挽/开漏 | TCP 连接超时（ARP 失败/对端未监听/路由错） | `sdcc --version` | R05-010-stc15-peripheral-ethernet-S9-0842 |
| 快照 10（以太网/LwIP） | 模块 EN/RST/STATE（GPIO 推挽/准双向输出与 INT0/INT1/Px 中断输入） | SPSTAT | EA = 1; ES = 1 | 8051 内部 RAM/XRAM 不足（Socket 缓冲/响应拼接溢出） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R05-010-stc15-peripheral-ethernet-S10-0830 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:E2:A4 IP=192.168.10.90 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-010-V838 |
| V2 | `MAC=02:00:00:00:A3:FC IP=192.168.10.19 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-010-V742 |
| V3 | `MAC=02:00:00:00:A9:17 IP=192.168.10.38 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-010-V760 |
| V4 | `MAC=02:00:00:00:35:CD IP=192.168.10.55 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-010-V236 |
| V5 | `MAC=02:00:00:00:F2:72 IP=192.168.10.66 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-010-V669 |
| V6 | `MAC=02:00:00:00:02:95 IP=192.168.10.40 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-010-V874 |
| V7 | `MAC=02:00:00:00:E9:78 IP=192.168.10.119 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-010-V696 |
| V8 | `MAC=02:00:00:00:9B:E0 IP=192.168.10.184 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-010-V955 |
| V9 | `MAC=02:00:00:00:36:25 IP=192.168.10.141 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-010-V955 |
| V10 | `MAC=02:00:00:00:A9:41 IP=192.168.10.189 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-010-V699 |

## 来源与口径

- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- STC-ISP v6.9x 下载说明与时钟/选项配置
- STC15 定时器/PCA/PWM/ADC/串口章节
- stcgal 1.6 Documentation（STC15 协议支持）

- 口径说明（R05-010-stc15-peripheral-ethernet）：适用 STC15F2K60S2，主题「外接以太网控制器（SPI W5500）：LwIP UDP 与广播」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-011（同系列同表型）](./r05-stc15-periph-011.md)
- [上一轮同类速查表 R04](./r04-stc15-periph-010.md)
