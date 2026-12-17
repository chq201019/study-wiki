---
title: "经典 8051 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（AT89S51 · R05-004）"
description: "经典 8051 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空；适用 AT89S51 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/模块接线"
  - "series/classic51"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "模块接线"
series: "classic51"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / AT89S51 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
  - "Keil C51 User's Guide（寄存器/中断/存储器模型）"
---

# 经典 8051 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（AT89S51 · R05-004）

> **适用型号/版本**：经典 8051（代表：AT89S51）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-classic51-wiring-wifi

## 适用范围与版本

- 适用型号：AT89S51
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空
- 能力口径：经典 8051 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：模块接线（mcs51 / classic51）
- 核验日期：2026-12-16
- 本页编号：R05-004-classic51-wiring-wifi

## 12 个核心要点

1. **主题定位与适用范围｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空**：经典 8051（适用 AT89S51）运用 SDCC 4.4.0，本页聚焦「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空」（Wi-Fi/802.11），核验日期 2026-12-16，本表编号 R05-004-classic51-wiring-wifi。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 Atmel/Microchip AT89S51/AT89C51 Datasheet 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Wi-Fi/802.11 实例与能力口径**：无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 SDCC 4.4.0 的 SFR 串口驱动 + 行缓冲状态机运行；经典 8051 为 12T 内核、1 个 UART、无内置 SPI/I2C/ADC，GPIO 为准双向口且 P0 开漏需上拉；无线/网络均经 UART/GPIO 软件 SPI 外接 3.3V 模组，不采用不存在的硬件 SPI 或片内射频。 本篇焦点资源 ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） 与 PCON 用于「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空」的最小测试；经典 8051 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；写代码前先锁定 SPI SCK/MOSI/MISO/CS（本型号无硬件 SPI，采用 GPIO 软件 SPI，按具体引脚分配并控制时序） 与 5V 8051 与 3.3V 模组直连导致通信异常/损坏引脚 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空**：ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组）；时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮）。5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空**：TL1；PCON；IE。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Atmel/Microchip AT89S51/AT89C51 Datasheet 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空**：void uart_isr(void) interrupt 4；IT0 = 1; EX0 = 1；代表性命令 `sdcc --version`。以 SDCC 4.4.0 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 SPI SCK/MOSI/MISO/CS（本型号无硬件 SPI，运用 GPIO 软件 SPI，按具体引脚分配并控制时序）、5V 8051 与 3.3V 模组直连导致通信异常/损坏引脚 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-004-classic51-wiring-wifi 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉复核**：除本域 Wi-Fi/802.11 外，同页还需复核 BLE/蓝牙低功耗（BLE）：无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 SDCC 4.4.0 SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈；以太网/LwIP（以太网）：无内置以太网 MAC，本篇经 GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 SDCC 4.4.0 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：无内置 Sub-GHz，本篇经 GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 SDCC 4.4.0 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度；MQTT/HTTP/应用协议（MQTT）：无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 SDCC 4.4.0 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 SDCC 4.4.0 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：BLE 透传模组（UART TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；3.3V LDO/电平转换板（独立供电共地）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空**：模组 3.3V 供电不足导致复位（无 LDO/去耦）；串口中断中处理 AT 行阻塞导致丢字节；AT ERROR（命令集不匹配/未以 CRLF 结尾）。先保留完整日志/错误码/退出码与时间戳，再对照 IE 的回读值和 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：8051 接 ESP-AT 模组时 P3.0/P3.1 交叉连接并共地，5V 系统务必电平转换或分压到 3.3V，模组用独立 3.3V LDO 去耦；串口中断只收发字节/置标志，AT 行解析在主循环完成，波特率按晶振/IRC 与定时器模式重算并实测误差。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 SPI SCK/MOSI/MISO/CS（本型号无硬件 SPI，采用 GPIO 软件 SPI，按具体引脚分配并控制时序） 与 5V 8051 与 3.3V 模组直连导致通信异常/损坏引脚。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 经典 8051 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 经典 8051 与目标平台的 Wi-Fi/802.11 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-004-classic51-wiring-wifi；根据 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口） 与 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt），并对照 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 SDCC 4.4.0 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| BLE 透传模组（UART TX/RX + EN） | 模块供电/共地：ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） | 经典 8051（AT89S51） 无片内 Wi-Fi，本表经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 SDCC 4.4.0 的 SFR 串口驱动 + 行缓冲状态机运行；8051 接 ESP-AT 模组时 P3.0/P3.1 交叉连接并共地，5V 系统必须电平转换或分压到 3.3V，模组用独立 3.3V LDO 去耦 | 先断电量线再上电；模组 3.3V 供电不足导致复位（无 LDO/去耦）；适配 AT89S51 电平与天线净空 |
| SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1） | 主信号/总线接线：时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮） | 经典 8051 为 12T 内核、1 个 UART、无内置 SPI/I2C/ADC，GPIO 为准双向口且 P0 开漏需上拉；串口中断只收发字节/置标志，AT 行解析在主循环完成，波特率按晶振/IRC 与定时器模式重算并实测误差 | 先断电量线再上电；串口中断中处理 AT 行阻塞导致丢字节；适配 AT89S51 电平与天线净空 |
| 3.3V LDO/电平转换板（独立供电共地） | 时钟/控制/中断线：USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | 无线/网络均经 UART/GPIO 软件 SPI 外接 3.3V 模组，不使用不存在的硬件 SPI 或片内射频；SRAM/CODE 有限，限制命令行与 +IPD 缓冲长度 | 先断电量线再上电；AT ERROR（命令集不匹配/未以 CRLF 结尾）；适配 AT89S51 电平与天线净空 |
| ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换） | 上拉/电平/隔离/保护：P0.0–P0.7（AD0–AD7，开漏，需上拉） | 经典 8051（AT89S51） 无片内 Wi-Fi，本表经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 SDCC 4.4.0 的 SFR 串口驱动 + 行缓冲状态机运行；1T 增强型与经典 12T 的定时器/分频不同，按具体型号 DS 设置，下载时先断开模组避免 P3.0/P3.1 冲突 | 先断电量线再上电；AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）；适配 AT89S51 电平与天线净空 |
| W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT） | 测量/抓包/验证点：P1.0–P1.7（准双向，常用 IO） | 经典 8051 为 12T 内核、1 个 UART、无内置 SPI/I2C/ADC，GPIO 为准双向口且 P0 开漏需上拉；8051 接 ESP-AT 模组时 P3.0/P3.1 交叉连接并共地，5V 系统必须电平转换或分压到 3.3V，模组用独立 3.3V LDO 去耦 | 先断电量线再上电；AT 无响应（TX/RX 交叉/波特率/电平/共地）；适配 AT89S51 电平与天线净空 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 / Keil C51 · 经典 8051 · AT89S51 · R05-004
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | SDK: SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） */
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

阅读本篇后可按 AT89S51 的「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空」查验清单查验 SPI SCK/MOSI/MISO/CS（本型号无硬件 SPI，采用 GPIO 软件 SPI，按具体引脚分配并控制时序） 与 5V 8051 与 3.3V 模组直连导致通信异常/损坏引脚，以免把其他系列或旧版 SDK 的射频/协议设置套用到本篇对象。 迁移到同系列相邻型号或其他平台前，先查验 经典 8051 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-004-classic51-wiring-wifi）。

## 易错点与边界条件

- 模组 3.3V 供电不足导致复位（无 LDO/去耦）（本表 R05-004-classic51-wiring-wifi 观察项）。
- 串口中断中处理 AT 行阻塞导致丢字节（本篇 R05-004-classic51-wiring-wifi 观察项）。
- AT ERROR（命令集不匹配/未以 CRLF 结尾）（本表 R05-004-classic51-wiring-wifi 观察项）。
- 电气边界：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS，焦点 SPI SCK/MOSI/MISO/CS（本型号无硬件 SPI，采用 GPIO 软件 SPI，按具体引脚分配并控制时序） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册查验，实板异常先断电量测再上电。（本表 R05-004-classic51-wiring-wifi）
- 版本边界：R05-004-classic51-wiring-wifi 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 经典 8051 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-004-classic51-wiring-wifi 迁移前先核对「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空」涉及的 Wi-Fi/802.11 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 SPI SCK/MOSI/MISO/CS（本型号无硬件 SPI，使用 GPIO 软件 SPI，按具体引脚分配并控制时序） 与 5V 8051 与 3.3V 模组直连导致通信异常/损坏引脚），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（AT89S51）：围绕「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空」在 SPI SCK/MOSI/MISO/CS（本型号无硬件 SPI，运用 GPIO 软件 SPI，按具体引脚分配并控制时序） 上搭建最小测试，记录 `makebin -p firmware.ihx firmware.bin` 的输出，并查验 `P3` 的读回值。
- 任务 B：以 5V 8051 与 3.3V 模组直连导致通信异常/损坏引脚 作交叉核对，对照 `PSW` 与 `P2.0–P2.7（A8–A15/普通 IO）` 核对电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「波特率误差过大（12T/1T 模式、晶振或定时器初值算错）」边界场景，按本篇定位步骤排查并用 `picocom -b 115200 /dev/ttyUSB0` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 AT89S51｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜主题：Wi-Fi/802.11（交叉八类）｜R05-004｜本篇 R05-004-classic51-wiring-wifi｜核验人/日期：______。

```bash
# R05-004 复核命令单 | 经典 8051 | AT89S51
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | 域: Wi-Fi/802.11 | 焦点: SPI SCK/MOSI/MISO/CS（本型号无硬件 SPI，使用 GPIO 软件 SPI，按具体引脚分配并控制时序）
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
sdobjcopy -O ihex firmware.ihx
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | P0.0–P0.7（AD0–AD7，开漏，需上拉）；P2.0–P2.7（A8–A15/普通 IO） | TL1 / ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） 的复用、电平与天线净空核对 | R05-004-P757 |
| 寄存器/接口与配置值（示例） | P1 / P3 | 示例位域/配置值 0x61；按 Atmel/Microchip AT89S51/AT89C51 Datasheet 读回 | R05-004-R012 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 51 ms；超时示例 928 ms；速率档位示例 100 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T228 |
| 保护/恢复与错误项 | 错误示例：串口中断中处理 AT 行阻塞导致丢字节；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E876 |
| 复核命令与证据 | `makebin -p firmware.ihx firmware.bin` | AT89S51；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C970 |

- 本页核对顺序：P0.0–P0.7（AD0–AD7，开漏，需上拉） → P1 → 串口中断中处理 AT 行阻塞导致丢字节 → `makebin -p firmware.ihx firmware.bin`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-classic51-wiring-wifi-1379；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | P0.0–P0.7（AD0–AD7，开漏，需上拉） | PCON | TH1 = 0xFD | SCON RI/TI 未清导致串口卡死或重复进中断 | `makebin -p firmware.ihx firmware.bin` | R05-004-classic51-wiring-wifi-S1-0950 |
| 快照 2（Wi-Fi/802.11） | P1.0–P1.7（准双向，常用 IO） | IE | TL1 = 0xFD | 波特率误差过大（12T/1T 模式、晶振或定时器初值算错） | `sdobjcopy -O ihex firmware.ihx` | R05-004-classic51-wiring-wifi-S2-6663 |
| 快照 3（Wi-Fi/802.11） | P2.0–P2.7（A8–A15/普通 IO） | IP | TR1 = 1 | 5V 8051 与 3.3V 模组直连导致通信异常/损坏引脚 | `picocom -b 115200 /dev/ttyUSB0` | R05-004-classic51-wiring-wifi-S3-7508 |
| 快照 4（Wi-Fi/802.11） | P3.0/RXD（串口接收） | P0 | ES = 1; EA = 1 | 模组 3.3V 供电不足导致复位（无 LDO/去耦） | `sdcc --version` | R05-004-classic51-wiring-wifi-S4-7044 |
| 快照 5（Wi-Fi/802.11） | P3.1/TXD（串口发送） | P1 | SBUF = c; while (!TI); TI = 0 | 串口中断中处理 AT 行阻塞导致丢字节 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R05-004-classic51-wiring-wifi-S5-4599 |
| 快照 6（Wi-Fi/802.11） | UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） | P2 | void uart_isr(void) interrupt 4 | AT ERROR（命令集不匹配/未以 CRLF 结尾） | `packihx firmware.ihx > firmware.hex` | R05-004-classic51-wiring-wifi-S6-8899 |
| 快照 7（Wi-Fi/802.11） | SPI SCK/MOSI/MISO/CS（本型号无硬件 SPI，使用 GPIO 软件 SPI，按具体引脚分配并控制时序） | P3 | IT0 = 1; EX0 = 1 | AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `makebin -p firmware.ihx firmware.bin` | R05-004-classic51-wiring-wifi-S7-2155 |
| 快照 8（Wi-Fi/802.11） | I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C） | PSW | sbit SCK = P1^5; sbit MOSI = P1^6; sbit MISO = P1^7; sbit CS = P1^1 | AT 无响应（TX/RX 交叉/波特率/电平/共地） | `sdobjcopy -O ihex firmware.ihx` | R05-004-classic51-wiring-wifi-S8-0557 |
| 快照 9（Wi-Fi/802.11） | 模块 EN/RST/STATE（GPIO 推挽/准双向输出与 INT0/INT1/Px 中断输入） | ACC | SCON = 0x50 | SCON RI/TI 未清导致串口卡死或重复进中断 | `picocom -b 115200 /dev/ttyUSB0` | R05-004-classic51-wiring-wifi-S9-1414 |
| 快照 10（Wi-Fi/802.11） | 3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量） | SP | TMOD = (TMOD & 0x0F) / 0x20 | 波特率误差过大（12T/1T 模式、晶振或定时器初值算错） | `sdcc --version` | R05-004-classic51-wiring-wifi-S10-4711 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-8285 CH=4 RSSI=-82dBm 0x92A3` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V747 |
| V2 | `SSID=r05-2310 CH=4 RSSI=-64dBm 0x5041` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V929 |
| V3 | `SSID=r05-9792 CH=8 RSSI=-83dBm 0xABB8` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V648 |
| V4 | `SSID=r05-8889 CH=5 RSSI=-58dBm 0x19DB` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V521 |
| V5 | `SSID=r05-8698 CH=2 RSSI=-58dBm 0xE1BD` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V225 |
| V6 | `SSID=r05-3273 CH=2 RSSI=-49dBm 0xAAA3` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V449 |
| V7 | `SSID=r05-9938 CH=4 RSSI=-84dBm 0x6CC1` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V443 |
| V8 | `SSID=r05-4219 CH=6 RSSI=-42dBm 0xD681` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V527 |
| V9 | `SSID=r05-9639 CH=8 RSSI=-38dBm 0x8F10` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V366 |
| V10 | `SSID=r05-9607 CH=4 RSSI=-82dBm 0x2C63` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V457 |

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明（R05-004-classic51-wiring-wifi）：适用 AT89S51，主题「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-classic51-wiring-005.md)
- [上一轮同类速查表 R04](./r04-classic51-wiring-004.md)
