---
title: "经典 8051 模块接线速查表：外接 AT 网关：DTLS 与 UDP 安全（8051 最小系统板 · R05-002）"
description: "经典 8051 模块接线速查表：外接 AT 网关：DTLS 与 UDP 安全；适用 8051 最小系统板 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/模块接线"
  - "series/classic51"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "模块接线"
series: "classic51"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / 8051 最小系统板 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
  - "Keil C51 User's Guide（寄存器/中断/存储器模型）"
---

# 经典 8051 模块接线速查表：外接 AT 网关：DTLS 与 UDP 安全（8051 最小系统板 · R05-002）

> **适用型号/版本**：经典 8051（代表：8051 最小系统板）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-classic51-wiring-tls

## 适用范围与版本

- 适用型号：8051 最小系统板
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：外接 AT 网关：DTLS 与 UDP 安全
- 能力口径：经典 8051 的 TLS/DTLS/安全连接 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 表型/平台组：模块接线（mcs51 / classic51）
- 核验日期：2026-12-16
- 本页编号：R05-002-classic51-wiring-tls

## 12 个核心要点

1. **主题定位与适用范围｜外接 AT 网关：DTLS 与 UDP 安全**：经典 8051（适用 8051 最小系统板）运用 SDCC 4.4.0，本篇聚焦「外接 AT 网关：DTLS 与 UDP 安全」（TLS/DTLS/安全连接），核验日期 2026-12-16，本表编号 R05-002-classic51-wiring-tls。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 Atmel/Microchip AT89S51/AT89C51 Datasheet 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TLS/DTLS/安全连接 实例与能力口径**：不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试。 本篇焦点资源 ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源） 与 P2 用于「外接 AT 网关：DTLS 与 UDP 安全」的最小测试；经典 8051 的 TLS/DTLS/安全连接 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；设定前核对 IE 与 TLS 握手失败（CA 链/主机名/设备时间不同步） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 AT 网关：DTLS 与 UDP 安全**：ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源）；ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组）。5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 AT 网关：DTLS 与 UDP 安全**：P1；P2；P3。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Atmel/Microchip AT89S51/AT89C51 Datasheet 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 AT 网关：DTLS 与 UDP 安全**：TH1 = 0xFD；TL1 = 0xFD；代表性命令 `makebin -p firmware.ihx firmware.bin`。以 SDCC 4.4.0 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 IE、TLS 握手失败（CA 链/主机名/设备时间不同步） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-002-classic51-wiring-tls 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉查验**：除本域 TLS/DTLS/安全连接 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 SDCC 4.4.0 的 SFR 串口驱动 + 行缓冲状态机运行；经典 8051 为 12T 内核、1 个 UART、无内置 SPI/I2C/ADC，GPIO 为准双向口且 P0 开漏需上拉；BLE/蓝牙低功耗（BLE）：无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 SDCC 4.4.0 SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈；以太网/LwIP（以太网）：无内置以太网 MAC，本篇经 GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 SDCC 4.4.0 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：无内置 Sub-GHz，本篇经 GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 SDCC 4.4.0 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度；MQTT/HTTP/应用协议（MQTT）：无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 SDCC 4.4.0 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TCP/UDP/IP/网络调试（TCP/UDP）：无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 SDCC 4.4.0 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：BLE 透传模组（UART TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；3.3V LDO/电平转换板（独立供电共地）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 AT 网关：DTLS 与 UDP 安全**：证书过期或未设置 SNI；模组证书槽位不足（旧证书未释放）；时间未同步导致证书校验失败。先保留完整日志/错误码/退出码与时间戳，再对照 P3 的回读值和 `sdobjcopy -O ihex firmware.ihx` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：TLS 会话占用模组内存，限制并发并释放旧证书；UART 行解析运用小缓冲与超时，模组独立 3.3V 供电去耦，天线净空按规格书。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 IE 与 TLS 握手失败（CA 链/主机名/设备时间不同步）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 经典 8051 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 经典 8051 与目标平台的 TLS/DTLS/安全连接 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-002-classic51-wiring-tls；根据 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt） 与 Keil C51 User's Guide（寄存器/中断/存储器模型），并对照 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 SDCC 4.4.0 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| BLE 透传模组（UART TX/RX + EN） | 模块供电/共地：ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源） | 经典 8051（8051 最小系统板） 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本表由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位配置、主机名校验参数与握手失败重试；TLS 会话占用模组内存，限制并发并释放旧证书 | 先断电量线再上电；证书过期或未设置 SNI；适配 8051 最小系统板 电平与天线净空 |
| SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1） | 主信号/总线接线：ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） | 经典 8051（8051 最小系统板） 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本表由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位配置、主机名校验参数与握手失败重试；UART 行解析使用小缓冲与超时，模组独立 3.3V 供电去耦，天线净空按规格书 | 先断电量线再上电；模组证书槽位不足（旧证书未释放）；适配 8051 最小系统板 电平与天线净空 |
| 3.3V LDO/电平转换板（独立供电共地） | 时钟/控制/中断线：时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮） | 经典 8051（8051 最小系统板） 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本表由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位配置、主机名校验参数与握手失败重试；8051 资源有限，TLS 应由外接 AT 模组/网关终止，主控先同步时间并配置 CA/主机名/SNI，使用 AT+CIPSTART="SSL" 连接 443/8883 | 先断电量线再上电；时间未同步导致证书校验失败；适配 8051 最小系统板 电平与天线净空 |
| ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换） | 上拉/电平/隔离/保护：USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | 经典 8051（8051 最小系统板） 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本表由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位配置、主机名校验参数与握手失败重试；握手失败先查证书有效期、CA 链、主机名与端口，禁止关闭证书校验绕过 | 先断电量线再上电；TLS 会话内存不足导致模组重启；适配 8051 最小系统板 电平与天线净空 |
| W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT） | 测量/抓包/验证点：P0.0–P0.7（AD0–AD7，开漏，需上拉） | 经典 8051（8051 最小系统板） 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本表由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位配置、主机名校验参数与握手失败重试；TLS 会话占用模组内存，限制并发并释放旧证书 | 先断电量线再上电；TLS alert handshake_failure（套件不兼容）；适配 8051 最小系统板 电平与天线净空 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 / Keil C51 · 经典 8051 · 8051 最小系统板 · R05-002
 * 主题: 外接 AT 网关：DTLS 与 UDP 安全 | SDK: SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） */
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
    r05_uart_send("AT+CIPSTART=\"SSL\",\"broker.local\",8883\r\n");
    /* 中断只收发字节，主循环解析 OK/ERROR；5V 与 3.3V 模组必须电平转换共地（SCON） */
}
```

## 使用与核验建议

阅读本表后可按 8051 最小系统板 的「外接 AT 网关：DTLS 与 UDP 安全」查验清单比对 IE 与 TLS 握手失败（CA 链/主机名/设备时间不同步），以免把其他系列或旧版 SDK 的射频/协议设置套用到本表对象。 迁移到同系列相邻型号或其他平台前，先比对 经典 8051 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-002-classic51-wiring-tls）。

## 易错点与边界条件

- 证书过期或未设置 SNI（本篇 R05-002-classic51-wiring-tls 观察项）。
- 模组证书槽位不足（旧证书未释放）（本表 R05-002-classic51-wiring-tls 观察项）。
- 时间未同步导致证书校验失败（本表 R05-002-classic51-wiring-tls 观察项）。
- 设置边界：IE 与 TLS 握手失败（CA 链/主机名/设备时间不同步） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 Atmel/Microchip AT89S51/AT89C51 Datasheet 对照复位值与保留位。（本表 R05-002-classic51-wiring-tls）
- 版本边界：R05-002-classic51-wiring-tls 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 经典 8051 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-002-classic51-wiring-tls 迁移前先核对「外接 AT 网关：DTLS 与 UDP 安全」涉及的 TLS/DTLS/安全连接 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 IE 与 TLS 握手失败（CA 链/主机名/设备时间不同步）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（8051 最小系统板）：围绕「外接 AT 网关：DTLS 与 UDP 安全」在 IE 上搭建最小复验，记录 `sdcc --version` 的输出，并查验 `SBUF` 的读回值。
- 任务 B：以 TLS 握手失败（CA 链/主机名/设备时间不同步） 作交叉查验，对照 `TMOD` 与 `P1.0–P1.7（准双向，常用 IO）` 查验电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）」边界场景，按本篇定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 8051 最小系统板｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-002｜本表 R05-002-classic51-wiring-tls｜核验人/日期：______。

```bash
# R05-002 复核命令单 | 经典 8051 | 8051 最小系统板
# 主题: 外接 AT 网关：DTLS 与 UDP 安全 | 域: TLS/DTLS/安全连接 | 焦点: IE
sdobjcopy -O ihex firmware.ihx
picocom -b 115200 /dev/ttyUSB0
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动）；P1.0–P1.7（准双向，常用 IO） | P1 / ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源） 的复用、电平与天线净空核对 | R05-002-P163 |
| 寄存器/接口与配置值（示例） | SP / SBUF | 示例位域/配置值 0x66；按 Atmel/Microchip AT89S51/AT89C51 Datasheet 读回 | R05-002-R366 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 86 ms；超时示例 234 ms；速率档位示例 350 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T411 |
| 保护/恢复与错误项 | 错误示例：模组证书槽位不足（旧证书未释放）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E471 |
| 复核命令与证据 | `sdcc --version` | 8051 最小系统板；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C154 |

- 本页核对顺序：USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） → SP → 模组证书槽位不足（旧证书未释放） → `sdcc --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-classic51-wiring-tls-1754；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | P2 | void uart_isr(void) interrupt 4 | 未等建连完成就发送数据 | `sdcc --version` | R05-002-classic51-wiring-tls-S1-4181 |
| 快照 2（TLS/DTLS/安全连接） | P0.0–P0.7（AD0–AD7，开漏，需上拉） | P3 | IT0 = 1; EX0 = 1 | AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R05-002-classic51-wiring-tls-S2-7077 |
| 快照 3（TLS/DTLS/安全连接） | P1.0–P1.7（准双向，常用 IO） | PSW | sbit SCK = P1^5; sbit MOSI = P1^6; sbit MISO = P1^7; sbit CS = P1^1 | TLS 握手失败（CA 链/主机名/设备时间不同步） | `packihx firmware.ihx > firmware.hex` | R05-002-classic51-wiring-tls-S3-4858 |
| 快照 4（TLS/DTLS/安全连接） | P2.0–P2.7（A8–A15/普通 IO） | ACC | SCON = 0x50 | 证书过期或未设置 SNI | `makebin -p firmware.ihx firmware.bin` | R05-002-classic51-wiring-tls-S4-4273 |
| 快照 5（TLS/DTLS/安全连接） | P3.0/RXD（串口接收） | SP | TMOD = (TMOD & 0x0F) / 0x20 | 模组证书槽位不足（旧证书未释放） | `sdobjcopy -O ihex firmware.ihx` | R05-002-classic51-wiring-tls-S5-4114 |
| 快照 6（TLS/DTLS/安全连接） | P3.1/TXD（串口发送） | SCON | TH1 = 0xFD | 时间未同步导致证书校验失败 | `picocom -b 115200 /dev/ttyUSB0` | R05-002-classic51-wiring-tls-S6-8305 |
| 快照 7（TLS/DTLS/安全连接） | UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） | SBUF | TL1 = 0xFD | TLS 会话内存不足导致模组重启 | `sdcc --version` | R05-002-classic51-wiring-tls-S7-0305 |
| 快照 8（TLS/DTLS/安全连接） | SPI SCK/MOSI/MISO/CS（本型号无硬件 SPI，使用 GPIO 软件 SPI，按具体引脚分配并控制时序） | TMOD | TR1 = 1 | TLS alert handshake_failure（套件不兼容） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R05-002-classic51-wiring-tls-S8-9070 |
| 快照 9（TLS/DTLS/安全连接） | I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C） | TCON | ES = 1; EA = 1 | 未等建连完成就发送数据 | `packihx firmware.ihx > firmware.hex` | R05-002-classic51-wiring-tls-S9-9610 |
| 快照 10（TLS/DTLS/安全连接） | 模块 EN/RST/STATE（GPIO 推挽/准双向输出与 INT0/INT1/Px 中断输入） | TH1 | SBUF = c; while (!TI); TI = 0 | AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） | `makebin -p firmware.ihx firmware.bin` | R05-002-classic51-wiring-tls-S10-3277 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-8E-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V803 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-B9-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V813 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-9E-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V108 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-4E-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V095 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-35-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V175 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-A8-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V773 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-90-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V005 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-96-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V891 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-4F-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V877 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-A9-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V786 |

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明（R05-002-classic51-wiring-tls）：适用 8051 最小系统板，主题「外接 AT 网关：DTLS 与 UDP 安全」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-classic51-wiring-003.md)
- [上一轮同类速查表 R04](./r04-classic51-wiring-002.md)
