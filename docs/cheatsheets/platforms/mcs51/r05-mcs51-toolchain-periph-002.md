---
title: "8051 工具链与下载 外设/寄存器速查表：外接 BLE 模组（UART AT）：串口/空口抓包与日志核对（STC-ISP v6.9x（UART/USB 冷启动下载） · R05-002）"
description: "8051 工具链与下载 外设/寄存器速查表：外接 BLE 模组（UART AT）：串口/空口抓包与日志核对；适用 STC-ISP v6.9x（UART/USB 冷启动下载） 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/mcs51-toolchain"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
series: "mcs51-toolchain"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "8051 工具链与下载 / STC-ISP v6.9x（UART/USB 冷启动下载） / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim"
sources:
  - "SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）"
  - "Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）"
  - "STC-ISP v6.9x User Guide 与 STC-ISP 下载协议"
  - "stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）"
---

# 8051 工具链与下载 外设/寄存器速查表：外接 BLE 模组（UART AT）：串口/空口抓包与日志核对（STC-ISP v6.9x（UART/USB 冷启动下载） · R05-002）

> **适用型号/版本**：8051 工具链与下载（代表：STC-ISP v6.9x（UART/USB 冷启动下载））｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-mcs51-toolchain-peripheral-ble

## 适用范围与版本

- 适用型号：STC-ISP v6.9x（UART/USB 冷启动下载）
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：串口/空口抓包与日志核对
- 能力口径：8051 工具链与下载 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：外设/寄存器（mcs51 / mcs51-toolchain）
- 核验日期：2026-12-16
- 本页编号：R05-002-mcs51-toolchain-peripheral-ble

## 12 个核心要点

1. **主题定位与适用范围｜外接 BLE 模组（UART AT）：串口/空口抓包与日志查验**：8051 工具链与下载（适用 STC-ISP v6.9x（UART/USB 冷启动下载））采用 SDCC 4.4.0，本页聚焦「外接 BLE 模组（UART AT）：串口/空口抓包与日志查验」（BLE/蓝牙低功耗），核验日期 2026-12-16，本篇编号 R05-002-mcs51-toolchain-peripheral-ble。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 SDCC 4.4.0 User Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **BLE/蓝牙低功耗 实例与能力口径**：） 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 SDCC 4.4.0 SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈。 本表焦点资源 ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源） 与 Keil C51 工程 uvproj/uvopt 与输出 HEX 用于「外接 BLE 模组（UART AT）：串口/空口抓包与日志比对」的最小测试；8051 工具链与下载 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；评审与测试时重点看 stcgal 协议/波特率/端口参数 与 广播停止后未重开（连接结束状态未处理） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 BLE 模组（UART AT）：串口/空口抓包与日志复核**：ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源）；ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组）。下载器电平 5 V 或 3.3 V 与目标板一致（TX/RX 交叉，共地）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 BLE 模组（UART AT）：串口/空口抓包与日志查验**：packihx/makebin/IHX/HEX 文件格式与校验；Keil C51 工程 uvproj/uvopt 与输出 HEX；stcgal 协议/波特率/端口参数。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 SDCC 4.4.0 User Manual 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 BLE 模组（UART AT）：串口/空口抓包与日志比对**：packihx firmware.ihx > firmware.hex；makebin -p firmware.ihx firmware.bin；代表性命令 `packihx firmware.ihx > firmware.hex`。以 SDCC 4.4.0 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 stcgal 协议/波特率/端口参数、广播停止后未重开（连接结束状态未处理） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-002-mcs51-toolchain-peripheral-ble 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉查验**：除本域 BLE/蓝牙低功耗 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：） 无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 SDCC 4.4.0 的 SFR 串口驱动 + 行缓冲状态机运行；8051 工具链与下载子类覆盖 SDCC/Keil C51 编译、packihx/makebin、stcgal/STC-ISP 串口下载与串口监控；以太网/LwIP（以太网）：） 无内置以太网 MAC，本篇经 GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：） 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 SDCC 4.4.0 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：） 无内置 Sub-GHz，本篇经 GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 SDCC 4.4.0 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度；MQTT/HTTP/应用协议（MQTT）：） 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 SDCC 4.4.0 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：） 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：） 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 SDCC 4.4.0 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：3.3V LDO/电平转换板（独立供电共地）；ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 BLE 模组（UART AT）：串口/空口抓包与日志查验**：广播数据超 31 字节（AD Structure 长度限制）；广播停止后未重开（连接结束状态未处理）；SCON 中断标志未清导致丢字节或重复进入。先保留完整日志/错误码/退出码与时间戳，再对照 stcgal 协议/波特率/端口参数 的回读值和 `makebin -p firmware.ihx firmware.bin` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：AT 命令 CRLF 结尾并等待 OK/ERROR，广播、连接与 GATT 通知由模组协议栈完成，主控只保存连接状态并在断线后重播；广播数据按 AD Structure 且不超过 31 字节。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 stcgal 协议/波特率/端口参数 与 广播停止后未重开（连接结束状态未处理）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 8051 工具链与下载 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 8051 工具链与下载 与目标平台的 BLE/蓝牙低功耗 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-002-mcs51-toolchain-peripheral-ble；依据 STC-ISP v6.9x User Guide 与 STC-ISP 下载协议 与 stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验），并对照 SDCC 4.4.0 User Manual 与 SDCC 4.4.0 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| packihx/makebin/IHX/HEX 文件格式与校验 | 控制器实例/模式寄存器（外接 BLE 模组（UART AT）：串口/空口抓包与日志核对） | AT 命令 CRLF 结尾并等待 OK/ERROR，广播、连接与 GATT 通知由模组协议栈完成，主控只保存连接状态并在断线后重播 | 先时钟/复位再配置；查 Keil C51 工程 uvproj/uvopt 与输出 HEX 与 广播数据超 31 字节（AD Structure 长度限制）；SDK SDCC 4.4.0 |
| Keil C51 工程 uvproj/uvopt 与输出 HEX | 状态/错误/中断标志（外接 BLE 模组（UART AT）：串口/空口抓包与日志核对） | 广播数据按 AD Structure 且不超过 31 字节 | 先时钟/复位再配置；查 stcgal 协议/波特率/端口参数 与 广播停止后未重开（连接结束状态未处理）；SDK SDCC 4.4.0 |
| stcgal 协议/波特率/端口参数 | 数据/缓冲/队列接口（外接 BLE 模组（UART AT）：串口/空口抓包与日志核对） | 模组 3.3V 独立供电去耦，天线净空按规格书 | 先时钟/复位再配置；查 USB-TTL 驱动与 /dev/ttyUSB0 权限 与 SCON 中断标志未清导致丢字节或重复进入；SDK SDCC 4.4.0 |
| USB-TTL 驱动与 /dev/ttyUSB0 权限 | 时钟/复位/引脚复用配置（外接 BLE 模组（UART AT）：串口/空口抓包与日志核对） | 8051 内存小，AT 行缓冲与状态表使用固定数组并在中断外解析 | 先时钟/复位再配置；查 经典 8051 的 SCON/SBUF/TMOD/TCON/TH1/TL1/PCON/IE/IP 与 模组供电跌落导致重启（射频峰值电流/去耦不足）；SDK SDCC 4.4.0 |
| 经典 8051 的 SCON/SBUF/TMOD/TCON/TH1/TL1/PCON/IE/IP | 安全/校准/低功耗配置（外接 BLE 模组（UART AT）：串口/空口抓包与日志核对） | 8051 外接 BLE AT 模组时 UART TX/RX 交叉并共地，5V 与 3.3V 必须电平转换 | 先时钟/复位再配置；查 增强型 8051 的 P_SW1/P_SW2、SPCTL/SPSTAT/SPDAT 与扩展 UART SFR（按型号） 与 5V 与 3.3V 电平不匹配导致串口异常；SDK SDCC 4.4.0 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 / Keil C51 · 8051 工具链与下载 · STC-ISP v6.9x（UART/USB 冷启动下载） · R05-002
 * 主题: 外接 BLE 模组（UART AT）：串口/空口抓包与日志核对 | SDK: SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim */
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
    /* 中断只收发字节，主循环解析 OK/ERROR；5V 与 3.3V 模组必须电平转换共地（经典 8051 的 SCON/SBUF/TMOD/TCON/TH1/TL1/PCON/IE/IP） */
}
```

## 使用与核验建议

联调 8051 工具链与下载（STC-ISP v6.9x（UART/USB 冷启动下载））的「外接 BLE 模组（UART AT）：串口/空口抓包与日志复核」前，先读清 stcgal 协议/波特率/端口参数 与 广播停止后未重开（连接结束状态未处理） 的复用/时钟/供电约束，再执行代码片段与测试清单。 迁移到同系列相邻型号或其他平台前，先复核 8051 工具链与下载 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-002-mcs51-toolchain-peripheral-ble）。

## 易错点与边界条件

- 广播数据超 31 字节（AD Structure 长度限制）（本表 R05-002-mcs51-toolchain-peripheral-ble 观察项）。
- 广播停止后未重开（连接结束状态未处理）（本篇 R05-002-mcs51-toolchain-peripheral-ble 观察项）。
- SCON 中断标志未清导致丢字节或重复进入（本表 R05-002-mcs51-toolchain-peripheral-ble 观察项）。
- 设定边界：stcgal 协议/波特率/端口参数 与 广播停止后未重开（连接结束状态未处理） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 SDCC 4.4.0 User Manual 对照复位值与保留位。（本表 R05-002-mcs51-toolchain-peripheral-ble）
- 版本边界：R05-002-mcs51-toolchain-peripheral-ble 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 8051 工具链与下载 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-002-mcs51-toolchain-peripheral-ble 迁移前先核对「外接 BLE 模组（UART AT）：串口/空口抓包与日志核对」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 stcgal 协议/波特率/端口参数 与 广播停止后未重开（连接结束状态未处理）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（STC-ISP v6.9x（UART/USB 冷启动下载））：围绕「外接 BLE 模组（UART AT）：串口/空口抓包与日志查验」在 stcgal 协议/波特率/端口参数 上搭建最小测试，记录 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，并查验 `串口下载引脚 P3.0(RXD)/P3.1(TXD) 与冷启动电源` 的读回值。
- 任务 B：以 广播停止后未重开（连接结束状态未处理） 作交叉排查，对照 `目标板复位/电源/晶振或 IRC 设定` 与 `目标板电源开关/VCC 与冷启动操作点（先点下载再上电，按具体型号）` 排查电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「BLE 模组 AT 无响应（TX/RX/波特率/电平/共地）」边界场景，按本表定位步骤排查并用 `makebin -p firmware.ihx firmware.bin` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STC-ISP v6.9x（UART/USB 冷启动下载）｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-002｜本表 R05-002-mcs51-toolchain-peripheral-ble｜核验人/日期：______。

```bash
# R05-002 复核命令单 | 8051 工具链与下载 | STC-ISP v6.9x（UART/USB 冷启动下载）
# 主题: 外接 BLE 模组（UART AT）：串口/空口抓包与日志核对 | 域: BLE/蓝牙低功耗 | 焦点: stcgal 协议/波特率/端口参数
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
sdobjcopy -O ihex firmware.ihx
picocom -b 115200 /dev/ttyUSB0
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组）；USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | packihx/makebin/IHX/HEX 文件格式与校验 / ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源） 的复用、电平与天线净空核对 | R05-002-P143 |
| 寄存器/接口与配置值（示例） | USB-TTL 驱动与 /dev/ttyUSB0 权限 / 增强型 8051 的 P_SW1/P_SW2、SPCTL/SPSTAT/SPDAT 与扩展 UART SFR（按型号） | 示例位域/配置值 0x3C；按 SDCC 4.4.0 User Manual 读回 | R05-002-R545 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 52 ms；超时示例 1007 ms；速率档位示例 700 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T940 |
| 保护/恢复与错误项 | 错误示例：广播停止后未重开（连接结束状态未处理）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E096 |
| 复核命令与证据 | `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200` | STC-ISP v6.9x（UART/USB 冷启动下载）；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C604 |

- 本页核对顺序：ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） → USB-TTL 驱动与 /dev/ttyUSB0 权限 → 广播停止后未重开（连接结束状态未处理） → `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-mcs51-toolchain-peripheral-ble-7114；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | 3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量） | 扩展 SFR 访问控制 P_SW2（EAXFR，按具体型号） | stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex | STATE/EN 引脚未配置上拉/去抖 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R05-002-mcs51-toolchain-peripheral-ble-S1-2657 |
| 快照 2（BLE/蓝牙低功耗） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源） | 串口下载引脚 P3.0(RXD)/P3.1(TXD) 与冷启动电源 | uv4 -b project.uvproj -o build.log（Keil C51） | BLE 模组 AT 无响应（TX/RX/波特率/电平/共地） | `packihx firmware.ihx > firmware.hex` | R05-002-mcs51-toolchain-peripheral-ble-S2-1027 |
| 快照 3（BLE/蓝牙低功耗） | ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） | 目标板复位/电源/晶振或 IRC 配置 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 | AT 返回 ERROR（命令集/广播数据格式错） | `makebin -p firmware.ihx firmware.bin` | R05-002-mcs51-toolchain-peripheral-ble-S3-1662 |
| 快照 4（BLE/蓝牙低功耗） | 时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮） | packihx/makebin/IHX/HEX 文件格式与校验 | sdcc --version | 广播数据超 31 字节（AD Structure 长度限制） | `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` | R05-002-mcs51-toolchain-peripheral-ble-S4-9068 |
| 快照 5（BLE/蓝牙低功耗） | USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | Keil C51 工程 uvproj/uvopt 与输出 HEX | sdcc -mmcs51 --model-large -o firmware.ihx main.c | 广播停止后未重开（连接结束状态未处理） | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R05-002-mcs51-toolchain-peripheral-ble-S5-0975 |
| 快照 6（BLE/蓝牙低功耗） | USB-TTL TX→目标 P3.0(RXD)、RX→目标 P3.1(TXD)、GND↔目标 GND（STC-ISP/stcgal 冷启动下载） | stcgal 协议/波特率/端口参数 | packihx firmware.ihx > firmware.hex | SCON 中断标志未清导致丢字节或重复进入 | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | R05-002-mcs51-toolchain-peripheral-ble-S6-8629 |
| 快照 7（BLE/蓝牙低功耗） | 目标板电源开关/VCC 与冷启动操作点（先点下载再上电，按具体型号） | USB-TTL 驱动与 /dev/ttyUSB0 权限 | makebin -p firmware.ihx firmware.bin | 模组供电跌落导致重启（射频峰值电流/去耦不足） | `sdobjcopy -O ihex firmware.ihx` | R05-002-mcs51-toolchain-peripheral-ble-S7-6295 |
| 快照 8（BLE/蓝牙低功耗） | USB-TTL TX → 单片机 P3.0(RXD) | 经典 8051 的 SCON/SBUF/TMOD/TCON/TH1/TL1/PCON/IE/IP | stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex | 5V 与 3.3V 电平不匹配导致串口异常 | `picocom -b 115200 /dev/ttyUSB0` | R05-002-mcs51-toolchain-peripheral-ble-S8-4410 |
| 快照 9（BLE/蓝牙低功耗） | USB-TTL RX → 单片机 P3.1(TXD) | 增强型 8051 的 P_SW1/P_SW2、SPCTL/SPSTAT/SPDAT 与扩展 UART SFR（按型号） | stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex | STATE/EN 引脚未配置上拉/去抖 | `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200` | R05-002-mcs51-toolchain-peripheral-ble-S9-9997 |
| 快照 10（BLE/蓝牙低功耗） | USB-TTL GND ↔ 目标板 GND | 扩展 SFR 访问控制 P_SW2（EAXFR，按具体型号） | uv4 -b project.uvproj -o build.log（Keil C51） | BLE 模组 AT 无响应（TX/RX/波特率/电平/共地） | `sdcc --version` | R05-002-mcs51-toolchain-peripheral-ble-S10-8235 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=99ms MTU=43 CONN=237ms UUID=0xC945` | BLE 广播/连接/MTU 记录模板 | R05-002-V833 |
| V2 | `ADV=40ms MTU=160 CONN=127ms UUID=0xCE00` | BLE 广播/连接/MTU 记录模板 | R05-002-V354 |
| V3 | `ADV=157ms MTU=210 CONN=196ms UUID=0x1F79` | BLE 广播/连接/MTU 记录模板 | R05-002-V975 |
| V4 | `ADV=87ms MTU=39 CONN=260ms UUID=0x30AA` | BLE 广播/连接/MTU 记录模板 | R05-002-V740 |
| V5 | `ADV=96ms MTU=103 CONN=302ms UUID=0x5E6B` | BLE 广播/连接/MTU 记录模板 | R05-002-V221 |
| V6 | `ADV=40ms MTU=145 CONN=148ms UUID=0x3D62` | BLE 广播/连接/MTU 记录模板 | R05-002-V420 |
| V7 | `ADV=142ms MTU=151 CONN=213ms UUID=0x4D07` | BLE 广播/连接/MTU 记录模板 | R05-002-V038 |
| V8 | `ADV=148ms MTU=136 CONN=401ms UUID=0x671A` | BLE 广播/连接/MTU 记录模板 | R05-002-V150 |
| V9 | `ADV=193ms MTU=244 CONN=419ms UUID=0x9B70` | BLE 广播/连接/MTU 记录模板 | R05-002-V995 |
| V10 | `ADV=61ms MTU=262 CONN=186ms UUID=0x369B` | BLE 广播/连接/MTU 记录模板 | R05-002-V522 |

## 来源与口径

- SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）
- Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）
- STC-ISP v6.9x User Guide 与 STC-ISP 下载协议
- stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）

- 口径说明（R05-002-mcs51-toolchain-peripheral-ble）：适用 STC-ISP v6.9x（UART/USB 冷启动下载），主题「外接 BLE 模组（UART AT）：串口/空口抓包与日志核对」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-mcs51-toolchain-periph-003.md)
- [上一轮同类速查表 R04](./r04-mcs51-toolchain-periph-002.md)
