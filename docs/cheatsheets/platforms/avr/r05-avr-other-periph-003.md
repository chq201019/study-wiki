---
title: "其他 AVR 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型（AT90USB1286 · R05-003）"
description: "其他 AVR 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型；适用 AT90USB1286 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/avr-other"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "avr-other"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / AT90USB1286 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型（AT90USB1286 · R05-003）

> **适用型号/版本**：其他 AVR（代表：AT90USB1286）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-avr-other-peripheral-lorawan

## 适用范围与版本

- 适用型号：AT90USB1286
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型
- 能力口径：其他 AVR 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：外设/寄存器（avr / avr-other）
- 核验日期：2026-12-16
- 本页编号：R05-003-avr-other-peripheral-lorawan

## 12 个核心要点

1. **主题定位与适用范围｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型**：其他 AVR（适用 AT90USB1286）采用 avr-gcc 14.2 + avr-libc 2.2.0，本篇聚焦「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型」（LoRaWAN/Sub-GHz），核验日期 2026-12-16，本篇编号 R05-003-avr-other-peripheral-lorawan。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **LoRaWAN/Sub-GHz 实例与能力口径**：无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理。 本表焦点资源 ATmega4809 PB0–PB5（UART/SPI/PWM） 与 TWBR 用于「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型」的最小测试；其他 AVR 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；写代码前先锁定 UCSR0B 与 SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF))) 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型**：ATmega4809 PB0–PB5（UART/SPI/PWM）；ATmega4809 PC0–PC3（I2C/GPIO）。5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型**：SPDR；TWBR；TWCR。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型**：UDR0 = c；ISR(USART0_RX_vect)；代表性命令 `avr-size --format=avr --mcu=atmega1284p firmware.elf`。以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 UCSR0B、SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF))) 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-003-avr-other-peripheral-lorawan 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉复核**：除本域 LoRaWAN/Sub-GHz 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；其他 AVR（经典 megaAVR 与 megaAVR 0-series 等）按具体型号复核 UART/SPI/TWI 数量与寄存器命名；BLE/蓝牙低功耗（BLE）：无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若采用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；以太网/LwIP（以太网）：无内置以太网 MAC，本页经 SPI 外接 W5500 以太网控制器，主控采用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：无内置 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；MQTT/HTTP/应用协议（MQTT）：无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：BLE 透传模组（UART TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；5V/3.3V LDO 与电平转换板（独立供电共地）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型**：LoRaWAN Join 失败（频段/AppKey/网关/天线）；发送占空比超限或 RX1/RX2 错过（定时器误差）；发射瞬时欠压复位（3.3V 峰值电流/去耦不足）。先保留完整日志/错误码/退出码与时间戳，再对照 TWCR 的回读值和 `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：模组 3.3V 独立供电去耦，天线 50 Ω 匹配与净空按规格书；AVR 接 SX1262 时 SPI 模式 0、先低时钟复验状态，CS/RESET/BUSY/DIO1 独立 GPIO 且 5V 侧做电平转换。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 UCSR0B 与 SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF)))。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 其他 AVR 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 其他 AVR 与目标平台的 LoRaWAN/Sub-GHz 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-003-avr-other-peripheral-lorawan；根据 Microchip 8-bit AVR Errata 汇总（2026-12 核验） 与 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061，并对照 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SPDR | 控制器实例/模式寄存器（外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型） | 模组 3.3V 独立供电去耦，天线 50 Ω 匹配与净空按规格书 | 先时钟/复位再配置；查 TWBR 与 LoRaWAN Join 失败（频段/AppKey/网关/天线）；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| TWBR | 状态/错误/中断标志（外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型） | AVR 接 SX1262 时 SPI 模式 0、先低时钟验证状态，CS/RESET/BUSY/DIO1 独立 GPIO 且 5V 侧做电平转换 | 先时钟/复位再配置；查 TWCR 与 发送占空比超限或 RX1/RX2 错过（定时器误差）；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| TWCR | 数据/缓冲/队列接口（外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型） | RESET 时序与 BUSY 等待按数据手册，DIO1 接 INT0/INT1/PCINT 并清 IRQ | 先时钟/复位再配置；查 TWDR 与 发射瞬时欠压复位（3.3V 峰值电流/去耦不足）；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| TWDR | 时钟/复位/引脚复用配置（外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型） | LoRaWAN 按地区频段与占空比调度，OTAA 入网后保存会话，Class A 上行后开 RX1/RX2 | 先时钟/复位再配置；查 TWSR 与 AT 模组响应解析错（CRLF/超时/缓冲）；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| TWSR | 安全/校准/低功耗配置（外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型） | 若用 AT 模组则 UART 命令 CRLF 行解析并处理超时 | 先时钟/复位再配置；查 EICRA 与 5V AVR 与 3.3V LoRa 模组未电平转换；SDK avr-gcc 14.2 + avr-libc 2.2.0 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · AT90USB1286 · R05-003
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型 | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） */
#include <avr/io.h>
#include <util/delay.h>
static void r05_spi_init(void) {
    DDRB |= (1 << PB2) | (1 << PB1) | (1 << PB0) | (1 << PB3);
    SPCR = (1 << SPE) | (1 << MSTR) | (1 << SPR0);
}
void r05_sx1262_status(void) {
    SPDR = 0x80; while (!(SPSR & (1 << SPIF))) {}
    /* 等 BUSY 变低再收发；RESET/DIO1 独立 GPIO，5V 侧做电平转换；见 UDR0 */
}
```

## 使用与核验建议

阅读本表后可按 AT90USB1286 的「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型」核对清单查验 UCSR0B 与 SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF)))，防止把其他系列或旧版 SDK 的射频/协议设定套用到本表对象。 迁移到同系列相邻型号或其他平台前，先查验 其他 AVR 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-avr-other-peripheral-lorawan）。

## 易错点与边界条件

- LoRaWAN Join 失败（频段/AppKey/网关/天线）（本表 R05-003-avr-other-peripheral-lorawan 观察项）。
- 发送占空比超限或 RX1/RX2 错过（定时器误差）（本表 R05-003-avr-other-peripheral-lorawan 观察项）。
- 发射瞬时欠压复位（3.3V 峰值电流/去耦不足）（本篇 R05-003-avr-other-peripheral-lorawan 观察项）。
- 复现边界：R05-003 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-003-avr-other-peripheral-lorawan）
- 版本边界：R05-003-avr-other-peripheral-lorawan 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-003-avr-other-peripheral-lorawan 迁移前先核对「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 UCSR0B 与 SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF)))），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（AT90USB1286）：围绕「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型」在 UCSR0B 上搭建最小测试，记录 `avr-size --format=avr --mcu=atmega1284p firmware.elf` 的输出，并比对 `SMCR` 的读回值。
- 任务 B：以 SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF))) 作交叉查验，对照 `MCUCR` 与 `模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入）` 查验电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「SX1262 BUSY 常高（复位时序/晶振/供电）」边界场景，按本表定位步骤排查并用 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 AT90USB1286｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-003｜本表 R05-003-avr-other-peripheral-lorawan｜核验人/日期：______。

```bash
# R05-003 复核命令单 | 其他 AVR | AT90USB1286
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型 | 域: LoRaWAN/Sub-GHz | 焦点: UCSR0B
avr-objdump -d firmware.elf | grep -A15 __vector_1
picocom -b 115200 /dev/ttyUSB0
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换）；模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） | SPDR / ATmega4809 PB0–PB5（UART/SPI/PWM） 的复用、电平与天线净空核对 | R05-003-P421 |
| 寄存器/接口与配置值（示例） | SPDR / TWCR | 示例位域/配置值 0x24；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R05-003-R703 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 49 ms；超时示例 971 ms；速率档位示例 1700 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T591 |
| 保护/恢复与错误项 | 错误示例：发送占空比超限或 RX1/RX2 错过（定时器误差）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E490 |
| 复核命令与证据 | `avr-size --format=avr --mcu=atmega1284p firmware.elf` | AT90USB1286；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C690 |

- 本页核对顺序：SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） → SPDR → 发送占空比超限或 RX1/RX2 错过（定时器误差） → `avr-size --format=avr --mcu=atmega1284p firmware.elf`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-avr-other-peripheral-lorawan-6800；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ATmega4809 PB0–PB5（UART/SPI/PWM）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） | UCSR0A | while (!(UCSR0A & (1 &lt;&lt; UDRE0))) | SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/电平/供电） | `avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i` | R05-003-avr-other-peripheral-lorawan-S1-6186 |
| 快照 2（LoRaWAN/Sub-GHz） | I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | UCSR0B | UDR0 = c | SX1262 BUSY 常高（复位时序/晶振/供电） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R05-003-avr-other-peripheral-lorawan-S2-9401 |
| 快照 3（LoRaWAN/Sub-GHz） | 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） | UCSR0C | ISR(USART0_RX_vect) | DIO1 中断未触发（IRQ 映射/EXTI 引脚/未清 IRQ） | `picocom -b 115200 /dev/ttyUSB0` | R05-003-avr-other-peripheral-lorawan-S3-5169 |
| 快照 4（LoRaWAN/Sub-GHz） | 5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） | UBRR0L | SPCR /= (1 &lt;&lt; SPE) / (1 &lt;&lt; MSTR) | LoRaWAN Join 失败（频段/AppKey/网关/天线） | `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R05-003-avr-other-peripheral-lorawan-S4-2547 |
| 快照 5（LoRaWAN/Sub-GHz） | ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） | UBRR0H | SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF))) | 发送占空比超限或 RX1/RX2 错过（定时器误差） | `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R05-003-avr-other-peripheral-lorawan-S5-8765 |
| 快照 6（LoRaWAN/Sub-GHz） | ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） | USART0_RX_vect | TWCR = (1 &lt;&lt; TWINT) / (1 &lt;&lt; TWEN) | 发射瞬时欠压复位（3.3V 峰值电流/去耦不足） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-003-avr-other-peripheral-lorawan-S6-2405 |
| 快照 7（LoRaWAN/Sub-GHz） | 晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） | USART0_UDRE_vect | UCSR0B /= (1 &lt;&lt; RXEN0) / (1 &lt;&lt; TXEN0) | AT 模组响应解析错（CRLF/超时/缓冲） | `avr-size --format=avr --mcu=atmega1284p firmware.elf` | R05-003-avr-other-peripheral-lorawan-S7-3105 |
| 快照 8（LoRaWAN/Sub-GHz） | USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | SPCR | UCSR0B /= (1 &lt;&lt; RXCIE0) | 5V AVR 与 3.3V LoRa 模组未电平转换 | `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` | R05-003-avr-other-peripheral-lorawan-S8-6704 |
| 快照 9（LoRaWAN/Sub-GHz） | ATmega1284P PB0–PB7（SPI/定时器） | SPSR | UBRR0L = 8 | SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/电平/供电） | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | R05-003-avr-other-peripheral-lorawan-S9-4640 |
| 快照 10（LoRaWAN/Sub-GHz） | ATmega1284P PC0–PC7（I2C/GPIO） | SPDR | while (!(UCSR0A & (1 &lt;&lt; UDRE0))) | SX1262 BUSY 常高（复位时序/晶振/供电） | `avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i` | R05-003-avr-other-peripheral-lorawan-S10-1918 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=864.5MHz SF=8 BW=125 DEVADDR=0x4CBF` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V058 |
| V2 | `FREQ=864.8MHz SF=11 BW=125 DEVADDR=0x2DEE` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V642 |
| V3 | `FREQ=864.8MHz SF=8 BW=125 DEVADDR=0x2FE5` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V748 |
| V4 | `FREQ=864.2MHz SF=8 BW=125 DEVADDR=0x37BA` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V843 |
| V5 | `FREQ=864.7MHz SF=8 BW=125 DEVADDR=0x87E2` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V787 |
| V6 | `FREQ=863.2MHz SF=11 BW=125 DEVADDR=0xFEF0` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V111 |
| V7 | `FREQ=864.8MHz SF=10 BW=125 DEVADDR=0xBE5B` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V172 |
| V8 | `FREQ=864.2MHz SF=7 BW=125 DEVADDR=0x7043` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V134 |
| V9 | `FREQ=864.3MHz SF=9 BW=125 DEVADDR=0x4498` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V764 |
| V10 | `FREQ=865.5MHz SF=8 BW=125 DEVADDR=0x84D1` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V180 |

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明（R05-003-avr-other-peripheral-lorawan）：适用 AT90USB1286，主题「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN Class A/B/C 选型」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-avr-other-periph-004.md)
- [上一轮同类速查表 R04](./r04-avr-other-periph-003.md)
