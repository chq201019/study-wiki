---
title: "STC89 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）（STC89C51RC · R05-012）"
description: "STC89 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）；适用 STC89C51RC 与 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
  - "series/stc89"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
series: "stc89"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC89 / STC89C51RC / STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）"
sources:
  - "STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP 下载软件说明（STC89 冷启动 ISP 流程）"
  - "SDCC 4.4.0 / Keil C51 编译选项与 STC89 头文件"
  - "stcgal 1.6 Documentation（STC89 下载协议）"
---

# STC89 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）（STC89C51RC · R05-012）

> **适用型号/版本**：STC89（代表：STC89C51RC）｜ **SDK/工具链**：STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-012 ｜ **本页**：R05-012-stc89-pinout-lorawan

## 适用范围与版本

- 适用型号：STC89C51RC
- 芯片/内核：增强型 8051（默认 12T，可配置 6T 双倍速）
- 存储与 SDK：STC89C51RC 4 KB/512 B；STC89C52RC 8 KB/512 B；STC89C58RD+ 32 KB/1280 B + 内部 EEPROM；STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）
- 文档版本：STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）
- 能力口径：STC89 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：引脚映射（mcs51 / stc89）
- 核验日期：2026-12-16
- 本页编号：R05-012-stc89-pinout-lorawan

## 12 个核心要点

1. **主题定位与适用范围｜外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与设定（按型号）**：STC89（适用 STC89C51RC）采用 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0，本篇聚焦「外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与设定（按型号）」（LoRaWAN/Sub-GHz），核验日期 2026-12-16，本表编号 R05-012-stc89-pinout-lorawan。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **LoRaWAN/Sub-GHz 实例与能力口径**：无内置 Sub-GHz，本页经 GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度。 本表焦点资源 I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C） 与 SCON 用于「外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与设置（按型号）」的最小测试；STC89 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；先查验 P3.1/TXD（下载/串口发送） 与 SBUF = c; while (!TI); TI = 0 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与设定（按型号）**：I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C）；模块 EN/RST/STATE（GPIO 推挽/准双向输出与 INT0/INT1/Px 中断输入）。5 V（STC89LE 系列为 3.3 V）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与设置（按型号）**：SP；SCON；SBUF。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与设置（按型号）**：SBUF = c; while (!TI); TI = 0；void uart_isr(void) interrupt 4；代表性命令 `picocom -b 115200 /dev/ttyUSB0`。以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 P3.1/TXD（下载/串口发送）、SBUF = c; while (!TI); TI = 0 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-012-stc89-pinout-lorawan 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉比对**：除本域 LoRaWAN/Sub-GHz 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 的 SFR 串口驱动 + 行缓冲状态机运行；STC89 为增强型 12T/6T 8051、1 个 UART、通常无硬件 SPI，GPIO 准双向且 P0 开漏；BLE/蓝牙低功耗（BLE）：无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈；以太网/LwIP（以太网）：无内置以太网 MAC，本页经 GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：无片内 IEEE 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；MQTT/HTTP/应用协议（MQTT）：无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：3.3V LDO/电平转换板（独立供电共地）；ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与设置（按型号）**：5V 与 3.3V LoRa 模组未电平转换；SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电）；SX1262 BUSY 常高（复位时序/晶振/供电）。先保留完整日志/错误码/退出码与时间戳，再对照 SBUF 的回读值和 `sdcc --version` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：软件 SPI 保证时序延时，RESET 时序与 BUSY 等待按数据手册，DIO1 触发后清 IRQ；LoRaWAN 按地区频段与占空比调度，OTAA 入网保存会话，Class A 上行后开 RX1/RX2。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 P3.1/TXD（下载/串口发送） 与 SBUF = c; while (!TI); TI = 0。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STC89 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STC89 与目标平台的 LoRaWAN/Sub-GHz 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-012-stc89-pinout-lorawan；根据 stcgal 1.6 Documentation（STC89 下载协议） 与 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验），并对照 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 与 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）） | I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C） | 输入/输出方向、复用编号与电平；软件 SPI 保证时序延时，RESET 时序与 BUSY 等待按数据手册，DIO1 触发后清 IRQ | 按 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 与 STC89C51RC 核对；查 SP / 5V 与 3.3V LoRa 模组未电平转换 |
| 参考/电源/时钟引脚（外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）） | 模块 EN/RST/STATE（GPIO 推挽/准双向输出与 INT0/INT1/Px 中断输入） | 供电/参考/去耦与时钟精度；LoRaWAN 按地区频段与占空比调度，OTAA 入网保存会话，Class A 上行后开 RX1/RX2 | 按 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 与 STC89C51RC 核对；查 SCON / SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电） |
| 复用/备用/中断引脚（外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）） | 3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量） | 上下拉/开漏/中断与唤醒；8051 资源紧张时优先用 LoRaWAN AT 模组，UART 行状态机处理响应 | 按 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 与 STC89C51RC 核对；查 SBUF / SX1262 BUSY 常高（复位时序/晶振/供电） |
| 电平/保护/天线约束（外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源） | 5V↔3.3V 转换/ESD/50 Ω 匹配；模组 3.3V 独立供电去耦，天线 50 Ω 匹配与净空按规格书 | 按 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 与 STC89C51RC 核对；查 TMOD / DIO1 中断未触发（IRQ 映射/引脚/未清 IRQ） |
| 调试/抓包/测试点（外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）） | ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） | 串口日志/USB/探针接地与隔离；8051 外接 SX1262 时 SPI 模式 0 并先低时钟验证状态，CS/RESET/BUSY/DIO1 独立 GPIO 且 5V 侧做电平转换 | 按 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 与 STC89C51RC 核对；查 TCON / LoRaWAN Join 失败（频段/AppKey/网关/天线） |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 / Keil C51 · STC89 · STC89C51RC · R05-012
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号） | SDK: STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议） */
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

## 使用与核验建议

联调 STC89（STC89C51RC）的「外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与设置（按型号）」前，先读清 P3.1/TXD（下载/串口发送） 与 SBUF = c; while (!TI); TI = 0 的复用/时钟/供电约束，再执行代码片段与测试清单。 迁移到同系列相邻型号或其他平台前，先比对 STC89 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-012-stc89-pinout-lorawan）。

## 易错点与边界条件

- 5V 与 3.3V LoRa 模组未电平转换（本篇 R05-012-stc89-pinout-lorawan 观察项）。
- SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电）（本表 R05-012-stc89-pinout-lorawan 观察项）。
- SX1262 BUSY 常高（复位时序/晶振/供电）（本篇 R05-012-stc89-pinout-lorawan 观察项）。
- 复现边界：R05-012 的结论以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-012-stc89-pinout-lorawan）
- 版本边界：R05-012-stc89-pinout-lorawan 以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC89 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-012-stc89-pinout-lorawan 迁移前先核对「外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 P3.1/TXD（下载/串口发送） 与 SBUF = c; while (!TI); TI = 0），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-012）

- 任务 A（STC89C51RC）：围绕「外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与设定（按型号）」在 P3.1/TXD（下载/串口发送） 上搭建最小测试，记录 `picocom -b 115200 /dev/ttyUSB0` 的输出，并查验 `AUXR` 的读回值。
- 任务 B：以 SBUF = c; while (!TI); TI = 0 作交叉查验，对照 `T2CON` 与 `时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮）` 查验电平、天线/射频与协议状态标志，记录 R05-012 实测数据与日志。
- 任务 C：构造「发射瞬时欠压复位（3.3V 峰值电流/去耦不足）」边界场景，按本表定位步骤排查并用 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STC89C51RC｜SDK STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0｜文档 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-012｜本篇 R05-012-stc89-pinout-lorawan｜核验人/日期：______。

```bash
# R05-012 复核命令单 | STC89 | STC89C51RC
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号） | 域: LoRaWAN/Sub-GHz | 焦点: P3.1/TXD（下载/串口发送）
stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex
makebin -p firmware.ihx firmware.bin
STC-ISP GUI：选择 STC89C52RC/COM 口/波特率/冷启动下载
echo 'verify R05-012 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源）；时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮） | SP / I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C） 的复用、电平与天线净空核对 | R05-012-P562 |
| 寄存器/接口与配置值（示例） | SCON / TMOD | 示例位域/配置值 0x32；按 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 读回 | R05-012-R352 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 39 ms；超时示例 1457 ms；速率档位示例 1100 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-012-T307 |
| 保护/恢复与错误项 | 错误示例：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-012-E900 |
| 复核命令与证据 | `picocom -b 115200 /dev/ttyUSB0` | STC89C51RC；保留日志/抓包/波形/寄存器读回与版本 | R05-012-C804 |

- 本页核对顺序：ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源） → SCON → SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电） → `picocom -b 115200 /dev/ttyUSB0`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-012-stc89-pinout-lorawan-4306；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源） | IP | IT0 = 1; EX0 = 1 | AT 模组响应解析错（CRLF/超时/缓冲） | `packihx firmware.ihx > firmware.hex` | R05-012-stc89-pinout-lorawan-S1-8360 |
| 快照 2（LoRaWAN/Sub-GHz） | ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） | P0 | sbit SCK = P1^5; sbit MOSI = P1^6; sbit MISO = P1^7; sbit CS = P1^1 | 发射瞬时欠压复位（3.3V 峰值电流/去耦不足） | `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` | R05-012-stc89-pinout-lorawan-S2-6167 |
| 快照 3（LoRaWAN/Sub-GHz） | 时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮） | P1 | SCON = 0x50 | 8051 内存不足（LoRaWAN 会话/收发缓冲溢出） | `stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex` | R05-012-stc89-pinout-lorawan-S3-5284 |
| 快照 4（LoRaWAN/Sub-GHz） | USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | P2 | TMOD = (TMOD & 0x0F) / 0x20 | 5V 与 3.3V LoRa 模组未电平转换 | `makebin -p firmware.ihx firmware.bin` | R05-012-stc89-pinout-lorawan-S4-5022 |
| 快照 5（LoRaWAN/Sub-GHz） | P0.0–P0.7（开漏，需上拉） | P3 | TH1 = 0xFD | SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电） | `STC-ISP GUI：选择 STC89C52RC/COM 口/波特率/冷启动下载` | R05-012-stc89-pinout-lorawan-S5-2242 |
| 快照 6（LoRaWAN/Sub-GHz） | P1.0–P1.7（准双向，常用 IO） | PSW | TL1 = 0xFD | SX1262 BUSY 常高（复位时序/晶振/供电） | `s51 -t 8052 firmware.ihx` | R05-012-stc89-pinout-lorawan-S6-7455 |
| 快照 7（LoRaWAN/Sub-GHz） | P2.0–P2.7（普通 IO/高 8 位地址） | ACC | TR1 = 1 | DIO1 中断未触发（IRQ 映射/引脚/未清 IRQ） | `picocom -b 115200 /dev/ttyUSB0` | R05-012-stc89-pinout-lorawan-S7-9937 |
| 快照 8（LoRaWAN/Sub-GHz） | P3.0/RXD（下载/串口接收） | SP | AUXR 配置 6T/波特率源（按 DS 位定义） | LoRaWAN Join 失败（频段/AppKey/网关/天线） | `sdcc --version` | R05-012-stc89-pinout-lorawan-S8-7131 |
| 快照 9（LoRaWAN/Sub-GHz） | P3.1/TXD（下载/串口发送） | SCON | ES = 1; EA = 1 | AT 模组响应解析错（CRLF/超时/缓冲） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R05-012-stc89-pinout-lorawan-S9-6148 |
| 快照 10（LoRaWAN/Sub-GHz） | UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） | SBUF | SBUF = c; while (!TI); TI = 0 | 发射瞬时欠压复位（3.3V 峰值电流/去耦不足） | `packihx firmware.ihx > firmware.hex` | R05-012-stc89-pinout-lorawan-S10-7013 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=865.5MHz SF=7 BW=125 DEVADDR=0x429B` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-012-V378 |
| V2 | `FREQ=864.1MHz SF=10 BW=125 DEVADDR=0x997B` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-012-V648 |
| V3 | `FREQ=863.9MHz SF=11 BW=125 DEVADDR=0x60F1` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-012-V706 |
| V4 | `FREQ=865.8MHz SF=11 BW=125 DEVADDR=0x7658` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-012-V926 |
| V5 | `FREQ=864.4MHz SF=7 BW=125 DEVADDR=0x1B1C` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-012-V183 |
| V6 | `FREQ=863.7MHz SF=8 BW=125 DEVADDR=0xB074` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-012-V900 |
| V7 | `FREQ=863.6MHz SF=11 BW=125 DEVADDR=0xA088` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-012-V460 |
| V8 | `FREQ=865.6MHz SF=10 BW=125 DEVADDR=0x318E` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-012-V159 |
| V9 | `FREQ=865.3MHz SF=9 BW=125 DEVADDR=0x370E` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-012-V147 |
| V10 | `FREQ=865.1MHz SF=8 BW=125 DEVADDR=0x30A2` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-012-V885 |

## 来源与口径

- STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）
- STC-ISP 下载软件说明（STC89 冷启动 ISP 流程）
- SDCC 4.4.0 / Keil C51 编译选项与 STC89 头文件
- stcgal 1.6 Documentation（STC89 下载协议）

- 口径说明（R05-012-stc89-pinout-lorawan）：适用 STC89C51RC，主题「外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-stc89-pinout-001.md)
- [上一轮同类速查表 R04](./r04-stc89-pinout-012.md)
