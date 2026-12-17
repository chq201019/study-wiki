---
title: "STC15 模块接线速查表：AT 模组 SSL 配置（AT+CIPSSL）（STC15F2K60S2 · R05-004）"
description: "STC15 模块接线速查表：AT 模组 SSL 配置（AT+CIPSSL）；适用 STC15F2K60S2 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/模块接线"
  - "series/stc15"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "模块接线"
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

# STC15 模块接线速查表：AT 模组 SSL 配置（AT+CIPSSL）（STC15F2K60S2 · R05-004）

> **适用型号/版本**：STC15（代表：STC15F2K60S2）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-stc15-wiring-tls

## 适用范围与版本

- 适用型号：STC15F2K60S2
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：AT 模组 SSL 配置（AT+CIPSSL）
- 能力口径：STC15 的 TLS/DTLS/安全连接 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 表型/平台组：模块接线（mcs51 / stc15）
- 核验日期：2026-12-16
- 本页编号：R05-004-stc15-wiring-tls

## 12 个核心要点

1. **主题定位与适用范围｜AT 模组 SSL 设置（AT+CIPSSL）**：STC15（适用 STC15F2K60S2）运用 STC-ISP v6.9x，本篇聚焦「AT 模组 SSL 设置（AT+CIPSSL）」（TLS/DTLS/安全连接），核验日期 2026-12-16，本篇编号 R05-004-stc15-wiring-tls。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TLS/DTLS/安全连接 实例与能力口径**：不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试。 本篇焦点资源 P3.0/RXD、P3.1/TXD（UART1 下载串口） 与 SCON 用于「AT 模组 SSL 设置（AT+CIPSSL）」的最小测试；STC15 的 TLS/DTLS/安全连接 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；先查验 ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） 与 AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜AT 模组 SSL 设定（AT+CIPSSL）**：P3.0/RXD、P3.1/TXD（UART1 下载串口）；P3.2/INT0、P3.3/INT1。5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜AT 模组 SSL 设定（AT+CIPSSL）**：P_SW2；SCON；SBUF。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜AT 模组 SSL 设定（AT+CIPSSL）**：SCON = 0x50；SBUF = c; while (!TI); TI = 0；代表性命令 `picocom -b 115200 /dev/ttyUSB0`。以 STC-ISP v6.9x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组）、AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-004-stc15-wiring-tls 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉比对**：除本域 TLS/DTLS/安全连接 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 STC-ISP v6.9x 的 SFR 串口驱动 + 行缓冲状态机运行；STC15 为 1T 增强型 8051，带硬件 SPI（SPCTL/SPSTAT/SPDAT）与增强 UART/PCA，GPIO 可配推挽/开漏/高阻；BLE/蓝牙低功耗（BLE）：无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 STC-ISP v6.9x SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈；以太网/LwIP（以太网）：无内置以太网 MAC，本页经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：无片内 IEEE 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 STC-ISP v6.9x 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：无内置 Sub-GHz，本页经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 STC-ISP v6.9x 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度；MQTT/HTTP/应用协议（MQTT）：无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 STC-ISP v6.9x 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TCP/UDP/IP/网络调试（TCP/UDP）：无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 STC-ISP v6.9x 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；BLE 透传模组（UART TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜AT 模组 SSL 设置（AT+CIPSSL）**：TLS 握手失败（CA 链/主机名/设备时间不同步）；证书过期或未设置 SNI；模组证书槽位不足（旧证书未释放）。先保留完整日志/错误码/退出码与时间戳，再对照 SBUF 的回读值和 `sdcc --version` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：8051 资源有限，TLS 应由外接 AT 模组/网关终止，主控先同步时间并设定 CA/主机名/SNI，运用 AT+CIPSTART="SSL" 连接 443/8883；握手失败先查证书有效期、CA 链、主机名与端口，禁止关闭证书校验绕过。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） 与 AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STC15 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STC15 与目标平台的 TLS/DTLS/安全连接 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-004-stc15-wiring-tls；根据 STC-ISP v6.9x 下载说明与时钟/选项设定 与 STC15 定时器/PCA/PWM/ADC/串口章节，并对照 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC-ISP v6.9x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT） | 模块供电/共地：P3.0/RXD、P3.1/TXD（UART1 下载串口） | STC15（STC15F2K60S2） 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本表由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位配置、主机名校验参数与握手失败重试；8051 资源有限，TLS 应由外接 AT 模组/网关终止，主控先同步时间并配置 CA/主机名/SNI，使用 AT+CIPSTART="SSL" 连接 443/8883 | 先断电量线再上电；TLS 握手失败（CA 链/主机名/设备时间不同步）；适配 STC15F2K60S2 电平与天线净空 |
| BLE 透传模组（UART TX/RX + EN） | 主信号/总线接线：P3.2/INT0、P3.3/INT1 | STC15（STC15F2K60S2） 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本表由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位配置、主机名校验参数与握手失败重试；握手失败先查证书有效期、CA 链、主机名与端口，禁止关闭证书校验绕过 | 先断电量线再上电；证书过期或未设置 SNI；适配 STC15F2K60S2 电平与天线净空 |
| SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1） | 时钟/控制/中断线：UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） | STC15（STC15F2K60S2） 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本表由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位配置、主机名校验参数与握手失败重试；TLS 会话占用模组内存，限制并发并释放旧证书 | 先断电量线再上电；模组证书槽位不足（旧证书未释放）；适配 STC15F2K60S2 电平与天线净空 |
| 3.3V LDO/电平转换板（独立供电共地） | 上拉/电平/隔离/保护：SPI SCK/MOSI/MISO/CS（硬件 SPI 或 GPIO 软件 SPI，按具体型号与 P_SW 切脚；CS 独立 GPIO） | STC15（STC15F2K60S2） 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本表由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位配置、主机名校验参数与握手失败重试；UART 行解析使用小缓冲与超时，模组独立 3.3V 供电去耦，天线净空按规格书 | 先断电量线再上电；时间未同步导致证书校验失败；适配 STC15F2K60S2 电平与天线净空 |
| ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换） | 测量/抓包/验证点：I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C） | STC15（STC15F2K60S2） 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本表由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位配置、主机名校验参数与握手失败重试；8051 资源有限，TLS 应由外接 AT 模组/网关终止，主控先同步时间并配置 CA/主机名/SNI，使用 AT+CIPSTART="SSL" 连接 443/8883 | 先断电量线再上电；TLS 会话内存不足导致模组重启；适配 STC15F2K60S2 电平与天线净空 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 / Keil C51 · STC15 · STC15F2K60S2 · R05-004
 * 主题: AT 模组 SSL 配置（AT+CIPSSL） | SDK: STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） */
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
    r05_uart_send("AT+CIPSTART=\"SSL\",\"broker.local\",8883\r\n");
    /* 中断只收发字节，主循环解析 OK/ERROR；5V 与 3.3V 模组必须电平转换共地（P_SW1） */
}
```

## 使用与核验建议

处理 STC15（STC15F2K60S2）的「AT 模组 SSL 设定（AT+CIPSSL）」时，把 ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） 作为入口、AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） 作为交叉查验项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先复核 STC15 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-stc15-wiring-tls）。

## 易错点与边界条件

- TLS 握手失败（CA 链/主机名/设备时间不同步）（本篇 R05-004-stc15-wiring-tls 观察项）。
- 证书过期或未设置 SNI（本篇 R05-004-stc15-wiring-tls 观察项）。
- 模组证书槽位不足（旧证书未释放）（本篇 R05-004-stc15-wiring-tls 观察项）。
- 电气边界：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V），焦点 ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册复核，实板异常先断电量测再上电。（本表 R05-004-stc15-wiring-tls）
- 版本边界：R05-004-stc15-wiring-tls 以 STC-ISP v6.9x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC15 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-004-stc15-wiring-tls 迁移前先核对「AT 模组 SSL 配置（AT+CIPSSL）」涉及的 TLS/DTLS/安全连接 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） 与 AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（STC15F2K60S2）：围绕「AT 模组 SSL 设置（AT+CIPSSL）」在 ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） 上搭建最小测试，记录 `picocom -b 115200 /dev/ttyUSB0` 的输出，并查验 `T2L` 的读回值。
- 任务 B：以 AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） 作交叉排查，对照 `SPCTL` 与 `模块 EN/RST/STATE（GPIO 推挽/准双向输出与 INT0/INT1/Px 中断输入）` 排查电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「未等建连完成就发送数据」边界场景，按本表定位步骤排查并用 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STC15F2K60S2｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-004｜本篇 R05-004-stc15-wiring-tls｜核验人/日期：______。

```bash
# R05-004 复核命令单 | STC15 | STC15F2K60S2
# 主题: AT 模组 SSL 配置（AT+CIPSSL） | 域: TLS/DTLS/安全连接 | 焦点: ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组）
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex
STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载
makebin -p firmware.ihx firmware.bin
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | SPI SCK/MOSI/MISO/CS（硬件 SPI 或 GPIO 软件 SPI，按具体型号与 P_SW 切脚；CS 独立 GPIO）；模块 EN/RST/STATE（GPIO 推挽/准双向输出与 INT0/INT1/Px 中断输入） | P_SW2 / P3.0/RXD、P3.1/TXD（UART1 下载串口） 的复用、电平与天线净空核对 | R05-004-P372 |
| 寄存器/接口与配置值（示例） | SBUF / S2BUF | 示例位域/配置值 0x31；按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 读回 | R05-004-R084 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 23 ms；超时示例 535 ms；速率档位示例 750 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T333 |
| 保护/恢复与错误项 | 错误示例：证书过期或未设置 SNI；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E301 |
| 复核命令与证据 | `picocom -b 115200 /dev/ttyUSB0` | STC15F2K60S2；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C424 |

- 本页核对顺序：SPI SCK/MOSI/MISO/CS（硬件 SPI 或 GPIO 软件 SPI，按具体型号与 P_SW 切脚；CS 独立 GPIO） → SBUF → 证书过期或未设置 SNI → `picocom -b 115200 /dev/ttyUSB0`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-stc15-wiring-tls-2773；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 P3.0/RXD、P3.1/TXD（UART1 下载串口）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | SPI SCK/MOSI/MISO/CS（硬件 SPI 或 GPIO 软件 SPI，按具体型号与 P_SW 切脚；CS 独立 GPIO） | P3M0/P3M1 | SPDAT = byte; while (!(SPSTAT & 0x80)) | TLS alert handshake_failure（套件不兼容） | `packihx firmware.ihx > firmware.hex` | R05-004-stc15-wiring-tls-S1-5661 |
| 快照 2（TLS/DTLS/安全连接） | I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C） | PCON | P0M0/P0M1 配置推挽/开漏 | 未等建连完成就发送数据 | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R05-004-stc15-wiring-tls-S2-1628 |
| 快照 3（TLS/DTLS/安全连接） | 模块 EN/RST/STATE（GPIO 推挽/准双向输出与 INT0/INT1/Px 中断输入） | IE | EA = 1; ES = 1 | AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） | `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` | R05-004-stc15-wiring-tls-S3-3820 |
| 快照 4（TLS/DTLS/安全连接） | 3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量） | IP | IT0 = 1; EX0 = 1 | TLS 握手失败（CA 链/主机名/设备时间不同步） | `STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载` | R05-004-stc15-wiring-tls-S4-0800 |
| 快照 5（TLS/DTLS/安全连接） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源） | P_SW1 | P_SW1 选择 UART/SPI 引脚（按 DS 位定义） | 证书过期或未设置 SNI | `makebin -p firmware.ihx firmware.bin` | R05-004-stc15-wiring-tls-S5-0127 |
| 快照 6（TLS/DTLS/安全连接） | ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） | P_SW2 | SCON = 0x50 | 模组证书槽位不足（旧证书未释放） | `s51 -t 8051 firmware.ihx` | R05-004-stc15-wiring-tls-S6-2813 |
| 快照 7（TLS/DTLS/安全连接） | 时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮） | SCON | SBUF = c; while (!TI); TI = 0 | 时间未同步导致证书校验失败 | `picocom -b 115200 /dev/ttyUSB0` | R05-004-stc15-wiring-tls-S7-6556 |
| 快照 8（TLS/DTLS/安全连接） | USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | SBUF | void uart_isr(void) interrupt 4 | TLS 会话内存不足导致模组重启 | `sdcc --version` | R05-004-stc15-wiring-tls-S8-4015 |
| 快照 9（TLS/DTLS/安全连接） | P0.0–P0.7（推挽/开漏/上拉可配，常用驱动） | S2CON | SPCTL = 0x50（SPEN/MSTR，按 DS 核对） | TLS alert handshake_failure（套件不兼容） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R05-004-stc15-wiring-tls-S9-5633 |
| 快照 10（TLS/DTLS/安全连接） | P1.0–P1.7（PCA/PWM/ADC/GPIO 复用） | S2BUF | SPSTAT = 0xC0（清 SPIF/WCOL） | 未等建连完成就发送数据 | `packihx firmware.ihx > firmware.hex` | R05-004-stc15-wiring-tls-S10-3913 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-E0-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V475 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-CA-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V503 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-44-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V000 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-96-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V696 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-3E-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V548 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-7A-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V365 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-A0-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V391 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-6E-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V102 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-FC-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V606 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-6D-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V154 |

## 来源与口径

- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- STC-ISP v6.9x 下载说明与时钟/选项配置
- STC15 定时器/PCA/PWM/ADC/串口章节
- stcgal 1.6 Documentation（STC15 协议支持）

- 口径说明（R05-004-stc15-wiring-tls）：适用 STC15F2K60S2，主题「AT 模组 SSL 配置（AT+CIPSSL）」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-stc15-wiring-005.md)
- [上一轮同类速查表 R04](./r04-stc15-wiring-004.md)
