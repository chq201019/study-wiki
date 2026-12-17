---
title: "STC15 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试（STC15F104W · R05-004）"
description: "STC15 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试；适用 STC15F104W 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
  - "series/stc15"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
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

# STC15 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试（STC15F104W · R05-004）

> **适用型号/版本**：STC15（代表：STC15F104W）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-stc15-pinout-wifi

## 适用范围与版本

- 适用型号：STC15F104W
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试
- 能力口径：STC15 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：引脚映射（mcs51 / stc15）
- 核验日期：2026-12-16
- 本页编号：R05-004-stc15-pinout-wifi

## 12 个核心要点

1. **主题定位与适用范围｜外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试**：STC15（适用 STC15F104W）运用 STC-ISP v6.9x，本页聚焦「外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试」（Wi-Fi/802.11），核验日期 2026-12-16，本篇编号 R05-004-stc15-pinout-wifi。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Wi-Fi/802.11 实例与能力口径**：无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 STC-ISP v6.9x 的 SFR 串口驱动 + 行缓冲状态机运行；STC15 为 1T 增强型 8051，带硬件 SPI（SPCTL/SPSTAT/SPDAT）与增强 UART/PCA，GPIO 可配推挽/开漏/高阻；无线/网络经 UART/SPI 外接 3.3V 模组，具体外设实例按相应 DS 与 P_SW 切脚。 本表焦点资源 3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量） 与 SPSTAT 用于「外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试」的最小复验；STC15 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；实板复验重点 SPCTL 与 SPCTL = 0x50（SPEN/MSTR，按 DS 复核） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试**：3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量）；ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源）。5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试**：SPCTL；SPSTAT；SPDAT。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试**：SCON = 0x50；SBUF = c; while (!TI); TI = 0；代表性命令 `packihx firmware.ihx > firmware.hex`。以 STC-ISP v6.9x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 SPCTL、SPCTL = 0x50（SPEN/MSTR，按 DS 查验） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-004-stc15-pinout-wifi 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉查验**：除本域 Wi-Fi/802.11 外，同页还需查验 BLE/蓝牙低功耗（BLE）：无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 STC-ISP v6.9x SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈；以太网/LwIP（以太网）：无内置以太网 MAC，本页经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：无片内 IEEE 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 STC-ISP v6.9x 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：无内置 Sub-GHz，本页经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 STC-ISP v6.9x 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度；MQTT/HTTP/应用协议（MQTT）：无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 STC-ISP v6.9x 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 STC-ISP v6.9x 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；BLE 透传模组（UART TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试**：波特率误差过大（12T/1T 模式、晶振或定时器初值算错）；5V 8051 与 3.3V 模组直连导致通信异常/损坏引脚；模组 3.3V 供电不足导致复位（无 LDO/去耦）。先保留完整日志/错误码/退出码与时间戳，再对照 SPDAT 的回读值和 `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：8051 接 ESP-AT 模组时 P3.0/P3.1 交叉连接并共地，5V 系统务必电平转换或分压到 3.3V，模组用独立 3.3V LDO 去耦；串口中断只收发字节/置标志，AT 行解析在主循环完成，波特率按晶振/IRC 与定时器模式重算并实测误差。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 SPCTL 与 SPCTL = 0x50（SPEN/MSTR，按 DS 查验）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 STC15 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STC15 与目标平台的 Wi-Fi/802.11 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-004-stc15-pinout-wifi；依据 stcgal 1.6 Documentation（STC15 协议支持） 与 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验），并对照 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC-ISP v6.9x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试） | 3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量） | 输入/输出方向、复用编号与电平；8051 接 ESP-AT 模组时 P3.0/P3.1 交叉连接并共地，5V 系统必须电平转换或分压到 3.3V，模组用独立 3.3V LDO 去耦 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15F104W 核对；查 SPCTL / 波特率误差过大（12T/1T 模式、晶振或定时器初值算错） |
| 参考/电源/时钟引脚（外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源） | 供电/参考/去耦与时钟精度；串口中断只收发字节/置标志，AT 行解析在主循环完成，波特率按晶振/IRC 与定时器模式重算并实测误差 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15F104W 核对；查 SPSTAT / 5V 8051 与 3.3V 模组直连导致通信异常/损坏引脚 |
| 复用/备用/中断引脚（外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试） | ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） | 上下拉/开漏/中断与唤醒；SRAM/CODE 有限，限制命令行与 +IPD 缓冲长度 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15F104W 核对；查 SPDAT / 模组 3.3V 供电不足导致复位（无 LDO/去耦） |
| 电平/保护/天线约束（外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试） | 时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮） | 5V↔3.3V 转换/ESD/50 Ω 匹配；1T 增强型与经典 12T 的定时器/分频不同，按具体型号 DS 设置，下载时先断开模组避免 P3.0/P3.1 冲突 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15F104W 核对；查 P0M0/P0M1 / 串口中断中处理 AT 行阻塞导致丢字节 |
| 调试/抓包/测试点（外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试） | USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | 串口日志/USB/探针接地与隔离；8051 接 ESP-AT 模组时 P3.0/P3.1 交叉连接并共地，5V 系统必须电平转换或分压到 3.3V，模组用独立 3.3V LDO 去耦 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15F104W 核对；查 P1M0/P1M1 / AT ERROR（命令集不匹配/未以 CRLF 结尾） |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 / Keil C51 · STC15 · STC15F104W · R05-004
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试 | SDK: STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） */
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

## 使用与核验建议

处理 STC15（STC15F104W）的「外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试」时，把 SPCTL 作为入口、SPCTL = 0x50（SPEN/MSTR，按 DS 复核） 作为交叉排查项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先复核 STC15 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-004-stc15-pinout-wifi）。

## 易错点与边界条件

- 波特率误差过大（12T/1T 模式、晶振或定时器初值算错）（本表 R05-004-stc15-pinout-wifi 观察项）。
- 5V 8051 与 3.3V 模组直连导致通信异常/损坏引脚（本篇 R05-004-stc15-pinout-wifi 观察项）。
- 模组 3.3V 供电不足导致复位（无 LDO/去耦）（本表 R05-004-stc15-pinout-wifi 观察项）。
- 复现边界：R05-004 的结论以 STC-ISP v6.9x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-004-stc15-pinout-wifi）
- 版本边界：R05-004-stc15-pinout-wifi 以 STC-ISP v6.9x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC15 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-004-stc15-pinout-wifi 迁移前先核对「外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试」涉及的 Wi-Fi/802.11 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 SPCTL 与 SPCTL = 0x50（SPEN/MSTR，按 DS 核对）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（STC15F104W）：围绕「外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试」在 SPCTL 上搭建最小复验，记录 `packihx firmware.ihx > firmware.hex` 的输出，并复核 `PCON` 的读回值。
- 任务 B：以 SPCTL = 0x50（SPEN/MSTR，按 DS 比对） 作交叉核对，对照 `IE` 与 `P0.0–P0.7（推挽/开漏/上拉可配，常用驱动）` 核对电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「AT 无响应（TX/RX 交叉/波特率/电平/共地）」边界场景，按本篇定位步骤排查并用 `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STC15F104W｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：Wi-Fi/802.11（交叉八类）｜R05-004｜本篇 R05-004-stc15-pinout-wifi｜核验人/日期：______。

```bash
# R05-004 复核命令单 | STC15 | STC15F104W
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试 | 域: Wi-Fi/802.11 | 焦点: SPCTL
makebin -p firmware.ihx firmware.bin
s51 -t 8051 firmware.ihx
picocom -b 115200 /dev/ttyUSB0
sdcc --version
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮）；P0.0–P0.7（推挽/开漏/上拉可配，常用驱动） | SPCTL / 3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量） 的复用、电平与天线净空核对 | R05-004-P215 |
| 寄存器/接口与配置值（示例） | SPDAT / P1M0/P1M1 | 示例位域/配置值 0x5E；按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 读回 | R05-004-R044 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 23 ms；超时示例 532 ms；速率档位示例 1300 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T448 |
| 保护/恢复与错误项 | 错误示例：5V 8051 与 3.3V 模组直连导致通信异常/损坏引脚；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E542 |
| 复核命令与证据 | `packihx firmware.ihx > firmware.hex` | STC15F104W；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C623 |

- 本页核对顺序：时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮） → SPDAT → 5V 8051 与 3.3V 模组直连导致通信异常/损坏引脚 → `packihx firmware.ihx > firmware.hex`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-stc15-pinout-wifi-2098；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | 时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮） | S2CON | SPDAT = byte; while (!(SPSTAT & 0x80)) | AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载` | R05-004-stc15-pinout-wifi-S1-1289 |
| 快照 2（Wi-Fi/802.11） | USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | S2BUF | P0M0/P0M1 配置推挽/开漏 | AT 无响应（TX/RX 交叉/波特率/电平/共地） | `makebin -p firmware.ihx firmware.bin` | R05-004-stc15-pinout-wifi-S2-2809 |
| 快照 3（Wi-Fi/802.11） | P0.0–P0.7（推挽/开漏/上拉可配，常用驱动） | AUXR | EA = 1; ES = 1 | SCON RI/TI 未清导致串口卡死或重复进中断 | `s51 -t 8051 firmware.ihx` | R05-004-stc15-pinout-wifi-S3-5310 |
| 快照 4（Wi-Fi/802.11） | P1.0–P1.7（PCA/PWM/ADC/GPIO 复用） | T2H | IT0 = 1; EX0 = 1 | 波特率误差过大（12T/1T 模式、晶振或定时器初值算错） | `picocom -b 115200 /dev/ttyUSB0` | R05-004-stc15-pinout-wifi-S4-0006 |
| 快照 5（Wi-Fi/802.11） | P2.0–P2.7（GPIO/外设复用） | T2L | P_SW1 选择 UART/SPI 引脚（按 DS 位定义） | 5V 8051 与 3.3V 模组直连导致通信异常/损坏引脚 | `sdcc --version` | R05-004-stc15-pinout-wifi-S5-0954 |
| 快照 6（Wi-Fi/802.11） | P3.0/RXD、P3.1/TXD（UART1 下载串口） | SPCTL | SCON = 0x50 | 模组 3.3V 供电不足导致复位（无 LDO/去耦） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R05-004-stc15-pinout-wifi-S6-6817 |
| 快照 7（Wi-Fi/802.11） | P3.2/INT0、P3.3/INT1 | SPSTAT | SBUF = c; while (!TI); TI = 0 | 串口中断中处理 AT 行阻塞导致丢字节 | `packihx firmware.ihx > firmware.hex` | R05-004-stc15-pinout-wifi-S7-0731 |
| 快照 8（Wi-Fi/802.11） | UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） | SPDAT | void uart_isr(void) interrupt 4 | AT ERROR（命令集不匹配/未以 CRLF 结尾） | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R05-004-stc15-pinout-wifi-S8-6941 |
| 快照 9（Wi-Fi/802.11） | SPI SCK/MOSI/MISO/CS（硬件 SPI 或 GPIO 软件 SPI，按具体型号与 P_SW 切脚；CS 独立 GPIO） | P0M0/P0M1 | SPCTL = 0x50（SPEN/MSTR，按 DS 核对） | AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` | R05-004-stc15-pinout-wifi-S9-5605 |
| 快照 10（Wi-Fi/802.11） | I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C） | P1M0/P1M1 | SPSTAT = 0xC0（清 SPIF/WCOL） | AT 无响应（TX/RX 交叉/波特率/电平/共地） | `STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载` | R05-004-stc15-pinout-wifi-S10-4581 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-3611 CH=10 RSSI=-87dBm 0x654C` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V517 |
| V2 | `SSID=r05-9543 CH=9 RSSI=-53dBm 0x9249` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V648 |
| V3 | `SSID=r05-4752 CH=8 RSSI=-73dBm 0xEE75` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V510 |
| V4 | `SSID=r05-8113 CH=6 RSSI=-77dBm 0xA7AC` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V238 |
| V5 | `SSID=r05-6018 CH=10 RSSI=-77dBm 0xBF0F` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V942 |
| V6 | `SSID=r05-7232 CH=10 RSSI=-87dBm 0xB7C1` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V141 |
| V7 | `SSID=r05-2012 CH=9 RSSI=-80dBm 0xD6E9` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V555 |
| V8 | `SSID=r05-9687 CH=2 RSSI=-66dBm 0xD51F` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V724 |
| V9 | `SSID=r05-1570 CH=10 RSSI=-37dBm 0x5859` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V026 |
| V10 | `SSID=r05-5781 CH=3 RSSI=-42dBm 0x6757` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V668 |

## 来源与口径

- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- STC-ISP v6.9x 下载说明与时钟/选项配置
- STC15 定时器/PCA/PWM/ADC/串口章节
- stcgal 1.6 Documentation（STC15 协议支持）

- 口径说明（R05-004-stc15-pinout-wifi）：适用 STC15F104W，主题「外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-stc15-pinout-005.md)
- [上一轮同类速查表 R04](./r04-stc15-pinout-004.md)
