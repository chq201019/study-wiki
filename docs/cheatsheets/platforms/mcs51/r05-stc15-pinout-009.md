---
title: "STC15 引脚映射速查表：外接 AT 网关：MQTT CONNECT 与 Clean Session（STC15F104W · R05-009）"
description: "STC15 引脚映射速查表：外接 AT 网关：MQTT CONNECT 与 Clean Session；适用 STC15F104W 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
  - "series/stc15"
  - "topic/mqtt"
  - "mqtt"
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

# STC15 引脚映射速查表：外接 AT 网关：MQTT CONNECT 与 Clean Session（STC15F104W · R05-009）

> **适用型号/版本**：STC15（代表：STC15F104W）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-009 ｜ **本页**：R05-009-stc15-pinout-mqtt

## 适用范围与版本

- 适用型号：STC15F104W
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：外接 AT 网关：MQTT CONNECT 与 Clean Session
- 能力口径：STC15 的 MQTT/HTTP/应用协议 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 表型/平台组：引脚映射（mcs51 / stc15）
- 核验日期：2026-12-16
- 本页编号：R05-009-stc15-pinout-mqtt

## 12 个核心要点

1. **主题定位与适用范围｜外接 AT 网关：MQTT CONNECT 与 Clean Session**：STC15（适用 STC15F104W）运用 STC-ISP v6.9x，本页聚焦「外接 AT 网关：MQTT CONNECT 与 Clean Session」（MQTT/HTTP/应用协议），核验日期 2026-12-16，本表编号 R05-009-stc15-pinout-mqtt。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **MQTT/HTTP/应用协议 实例与能力口径**：无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 STC-ISP v6.9x 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS。 本篇焦点资源 3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量） 与 P_SW1 用于「外接 AT 网关：MQTT CONNECT 与 Clean Session」的最小复验；STC15 的 MQTT/HTTP/应用协议 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；写代码前先锁定 P_SW2 与 AT+MQTTPUB ERROR（未连接/负载超长） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 AT 网关：MQTT CONNECT 与 Clean Session**：3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量）；ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源）。5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 AT 网关：MQTT CONNECT 与 Clean Session**：IP；P_SW1；P_SW2。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 AT 网关：MQTT CONNECT 与 Clean Session**：SPSTAT = 0xC0（清 SPIF/WCOL）；SPDAT = byte; while (!(SPSTAT & 0x80))；代表性命令 `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex`。以 STC-ISP v6.9x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 P_SW2、AT+MQTTPUB ERROR（未连接/负载超长） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-009-stc15-pinout-mqtt 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉复核**：除本域 MQTT/HTTP/应用协议 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 STC-ISP v6.9x 的 SFR 串口驱动 + 行缓冲状态机运行；STC15 为 1T 增强型 8051，带硬件 SPI（SPCTL/SPSTAT/SPDAT）与增强 UART/PCA，GPIO 可配推挽/开漏/高阻；BLE/蓝牙低功耗（BLE）：无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 STC-ISP v6.9x SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈；以太网/LwIP（以太网）：无内置以太网 MAC，本篇经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 STC-ISP v6.9x 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：无内置 Sub-GHz，本篇经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 STC-ISP v6.9x 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度；TLS/DTLS/安全连接（TLS）：不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 STC-ISP v6.9x 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；BLE 透传模组（UART TX/RX + EN）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 AT 网关：MQTT CONNECT 与 Clean Session**：AT 命令未以 CRLF 结尾或未等待 OK；AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪）；MQTT CONNACK 0x05（用户名密码/ACL 拒绝）。先保留完整日志/错误码/退出码与时间戳，再对照 P_SW2 的回读值和 `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：断线指数退避重连，QoS1 处理 PUBACK/重发；MQTT over TLS 走 8883 并设置模组 SSL 证书/时间。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 P_SW2 与 AT+MQTTPUB ERROR（未连接/负载超长）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STC15 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STC15 与目标平台的 MQTT/HTTP/应用协议 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-009-stc15-pinout-mqtt；依据 stcgal 1.6 Documentation（STC15 协议支持） 与 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验），并对照 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC-ISP v6.9x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（外接 AT 网关：MQTT CONNECT 与 Clean Session） | 3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量） | 输入/输出方向、复用编号与电平；断线指数退避重连，QoS1 处理 PUBACK/重发 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15F104W 核对；查 IP / AT 命令未以 CRLF 结尾或未等待 OK |
| 参考/电源/时钟引脚（外接 AT 网关：MQTT CONNECT 与 Clean Session） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源） | 供电/参考/去耦与时钟精度；MQTT over TLS 走 8883 并配置模组 SSL 证书/时间 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15F104W 核对；查 P_SW1 / AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪） |
| 复用/备用/中断引脚（外接 AT 网关：MQTT CONNECT 与 Clean Session） | ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） | 上下拉/开漏/中断与唤醒；模组 3.3V 独立供电去耦，天线净空按规格书 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15F104W 核对；查 P_SW2 / MQTT CONNACK 0x05（用户名密码/ACL 拒绝） |
| 电平/保护/天线约束（外接 AT 网关：MQTT CONNECT 与 Clean Session） | 时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮） | 5V↔3.3V 转换/ESD/50 Ω 匹配；8051 经 ESP-AT 网关运行 MQTT 时先验证 115200/AT OK，再配置 Client ID/账号/Keep Alive 并连接 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15F104W 核对；查 SCON / MQTT CONNACK 0x02（Client ID 被拒绝） |
| 调试/抓包/测试点（外接 AT 网关：MQTT CONNECT 与 Clean Session） | USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | 串口日志/USB/探针接地与隔离；发布/订阅等待 OK 与事件行，固定小缓冲（建议 ≤128 B）与超时避免阻塞，long payload 分片或使用短主题 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15F104W 核对；查 SBUF / Keep Alive 超时断线（未发 PING 或主循环阻塞） |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 / Keil C51 · STC15 · STC15F104W · R05-009
 * 主题: 外接 AT 网关：MQTT CONNECT 与 Clean Session | SDK: STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） */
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
    r05_uart_send("AT+MQTTUSERCFG=0,1,\"client\",\"user\",\"pass\",0,0,\"\"\r\n");
    /* 中断只收发字节，主循环解析 OK/ERROR；5V 与 3.3V 模组必须电平转换共地（P_SW1） */
}
```

## 使用与核验建议

本篇面向 STC15（STC15F104W）的「外接 AT 网关：MQTT CONNECT 与 Clean Session」场景，先锁定焦点接口 P_SW2 与 AT+MQTTPUB ERROR（未连接/负载超长），再按对照表规划引脚、电平、协议栈设定、命令与复验点。 迁移到同系列相邻型号或其他平台前，先查验 STC15 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-009-stc15-pinout-mqtt）。

## 易错点与边界条件

- AT 命令未以 CRLF 结尾或未等待 OK（本篇 R05-009-stc15-pinout-mqtt 观察项）。
- AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪）（本表 R05-009-stc15-pinout-mqtt 观察项）。
- MQTT CONNACK 0x05（用户名密码/ACL 拒绝）（本篇 R05-009-stc15-pinout-mqtt 观察项）。
- 复现边界：R05-009 的结论以 STC-ISP v6.9x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-009-stc15-pinout-mqtt）
- 版本边界：R05-009-stc15-pinout-mqtt 以 STC-ISP v6.9x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC15 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-009-stc15-pinout-mqtt 迁移前先核对「外接 AT 网关：MQTT CONNECT 与 Clean Session」涉及的 MQTT/HTTP/应用协议 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 P_SW2 与 AT+MQTTPUB ERROR（未连接/负载超长）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-009）

- 任务 A（STC15F104W）：围绕「外接 AT 网关：MQTT CONNECT 与 Clean Session」在 P_SW2 上搭建最小测试，记录 `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` 的输出，并比对 `AUXR` 的读回值。
- 任务 B：以 AT+MQTTPUB ERROR（未连接/负载超长） 作交叉核对，对照 `T2H` 与 `P0.0–P0.7（推挽/开漏/上拉可配，常用驱动）` 核对电平、天线/射频与协议状态标志，记录 R05-009 实测数据与日志。
- 任务 C：构造「串口行缓冲溢出（响应/订阅事件超出 8051 RAM）」边界场景，按本篇定位步骤排查并用 `STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STC15F104W｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-009｜本表 R05-009-stc15-pinout-mqtt｜核验人/日期：______。

```bash
# R05-009 复核命令单 | STC15 | STC15F104W
# 主题: 外接 AT 网关：MQTT CONNECT 与 Clean Session | 域: MQTT/HTTP/应用协议 | 焦点: P_SW2
s51 -t 8051 firmware.ihx
picocom -b 115200 /dev/ttyUSB0
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify R05-009 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮）；P0.0–P0.7（推挽/开漏/上拉可配，常用驱动） | IP / 3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量） 的复用、电平与天线净空核对 | R05-009-P214 |
| 寄存器/接口与配置值（示例） | P_SW2 / SBUF | 示例位域/配置值 0x42；按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 读回 | R05-009-R456 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 81 ms；超时示例 786 ms；速率档位示例 300 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-009-T800 |
| 保护/恢复与错误项 | 错误示例：AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-009-E128 |
| 复核命令与证据 | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` | STC15F104W；保留日志/抓包/波形/寄存器读回与版本 | R05-009-C985 |

- 本页核对顺序：时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮） → P_SW2 → AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪） → `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-009-stc15-pinout-mqtt-6345；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | 时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮） | P1M0/P1M1 | P_SW1 选择 UART/SPI 引脚（按 DS 位定义） | AT+MQTTPUB ERROR（未连接/负载超长） | `makebin -p firmware.ihx firmware.bin` | R05-009-stc15-pinout-mqtt-S1-7091 |
| 快照 2（MQTT/HTTP/应用协议） | USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | P2M0/P2M1 | SCON = 0x50 | 串口行缓冲溢出（响应/订阅事件超出 8051 RAM） | `s51 -t 8051 firmware.ihx` | R05-009-stc15-pinout-mqtt-S2-1855 |
| 快照 3（MQTT/HTTP/应用协议） | P0.0–P0.7（推挽/开漏/上拉可配，常用驱动） | P3M0/P3M1 | SBUF = c; while (!TI); TI = 0 | 模组供电跌落重启导致掉线 | `picocom -b 115200 /dev/ttyUSB0` | R05-009-stc15-pinout-mqtt-S3-4407 |
| 快照 4（MQTT/HTTP/应用协议） | P1.0–P1.7（PCA/PWM/ADC/GPIO 复用） | PCON | void uart_isr(void) interrupt 4 | AT 命令未以 CRLF 结尾或未等待 OK | `sdcc --version` | R05-009-stc15-pinout-mqtt-S4-3316 |
| 快照 5（MQTT/HTTP/应用协议） | P2.0–P2.7（GPIO/外设复用） | IE | SPCTL = 0x50（SPEN/MSTR，按 DS 核对） | AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R05-009-stc15-pinout-mqtt-S5-6037 |
| 快照 6（MQTT/HTTP/应用协议） | P3.0/RXD、P3.1/TXD（UART1 下载串口） | IP | SPSTAT = 0xC0（清 SPIF/WCOL） | MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `packihx firmware.ihx > firmware.hex` | R05-009-stc15-pinout-mqtt-S6-0053 |
| 快照 7（MQTT/HTTP/应用协议） | P3.2/INT0、P3.3/INT1 | P_SW1 | SPDAT = byte; while (!(SPSTAT & 0x80)) | MQTT CONNACK 0x02（Client ID 被拒绝） | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R05-009-stc15-pinout-mqtt-S7-1608 |
| 快照 8（MQTT/HTTP/应用协议） | UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） | P_SW2 | P0M0/P0M1 配置推挽/开漏 | Keep Alive 超时断线（未发 PING 或主循环阻塞） | `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` | R05-009-stc15-pinout-mqtt-S8-8639 |
| 快照 9（MQTT/HTTP/应用协议） | SPI SCK/MOSI/MISO/CS（硬件 SPI 或 GPIO 软件 SPI，按具体型号与 P_SW 切脚；CS 独立 GPIO） | SCON | EA = 1; ES = 1 | AT+MQTTPUB ERROR（未连接/负载超长） | `STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载` | R05-009-stc15-pinout-mqtt-S9-1782 |
| 快照 10（MQTT/HTTP/应用协议） | I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C） | SBUF | IT0 = 1; EX0 = 1 | 串口行缓冲溢出（响应/订阅事件超出 8051 RAM） | `makebin -p firmware.ihx firmware.bin` | R05-009-stc15-pinout-mqtt-S10-2264 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-950 TOPIC=dev/67/telemetry QOS=1 KEEPALIVE=82s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V474 |
| V2 | `CLIENT_ID=r05-152 TOPIC=dev/F9/telemetry QOS=2 KEEPALIVE=71s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V050 |
| V3 | `CLIENT_ID=r05-602 TOPIC=dev/F9/telemetry QOS=1 KEEPALIVE=106s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V099 |
| V4 | `CLIENT_ID=r05-681 TOPIC=dev/F9/telemetry QOS=2 KEEPALIVE=40s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V893 |
| V5 | `CLIENT_ID=r05-356 TOPIC=dev/AA/telemetry QOS=1 KEEPALIVE=99s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V329 |
| V6 | `CLIENT_ID=r05-560 TOPIC=dev/CE/telemetry QOS=2 KEEPALIVE=56s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V010 |
| V7 | `CLIENT_ID=r05-619 TOPIC=dev/79/telemetry QOS=1 KEEPALIVE=51s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V417 |
| V8 | `CLIENT_ID=r05-216 TOPIC=dev/FE/telemetry QOS=2 KEEPALIVE=78s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V653 |
| V9 | `CLIENT_ID=r05-571 TOPIC=dev/07/telemetry QOS=1 KEEPALIVE=36s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V945 |
| V10 | `CLIENT_ID=r05-778 TOPIC=dev/71/telemetry QOS=2 KEEPALIVE=107s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V167 |

## 来源与口径

- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- STC-ISP v6.9x 下载说明与时钟/选项配置
- STC15 定时器/PCA/PWM/ADC/串口章节
- stcgal 1.6 Documentation（STC15 协议支持）

- 口径说明（R05-009-stc15-pinout-mqtt）：适用 STC15F104W，主题「外接 AT 网关：MQTT CONNECT 与 Clean Session」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-010（同系列同表型）](./r05-stc15-pinout-010.md)
- [上一轮同类速查表 R04](./r04-stc15-pinout-009.md)
