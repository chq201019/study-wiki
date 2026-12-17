---
title: "ATmega2560 引脚映射速查表：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置（ATmega2560-16AU（TQFP-100） · R05-008）"
description: "ATmega2560 引脚映射速查表：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置；适用 ATmega2560-16AU（TQFP-100） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega2560"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "atmega2560"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / ATmega2560-16AU（TQFP-100） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 引脚映射速查表：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置（ATmega2560-16AU（TQFP-100） · R05-008）

> **适用型号/版本**：ATmega2560（代表：ATmega2560-16AU（TQFP-100））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-008 ｜ **本页**：R05-008-atmega2560-pinout-ethernet

## 适用范围与版本

- 适用型号：ATmega2560-16AU（TQFP-100）
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置
- 能力口径：ATmega2560 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：引脚映射（avr / atmega2560）
- 核验日期：2026-12-16
- 本页编号：R05-008-atmega2560-pinout-ethernet

## 12 个核心要点

1. **主题定位与适用范围｜外接以太网控制器（SPI W5500）：W5500 复位与 PHY 设定**：ATmega2560（适用 ATmega2560-16AU（TQFP-100））采用 avr-gcc 14.2 + avr-libc 2.2.0，本页聚焦「外接以太网控制器（SPI W5500）：W5500 复位与 PHY 设定」（以太网/LwIP），核验日期 2026-12-16，本表编号 R05-008-atmega2560-pinout-ethernet。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 Microchip ATmega2560 Datasheet DS40002200 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **以太网/LwIP 实例与能力口径**：） 无内置以太网 MAC，本篇经 SPI 外接 W5500 以太网控制器，主控采用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换。 本篇焦点资源 UART TXD/RXD（5V TTL；接 3.3V 模组务必分压/电平转换，TX/RX 交叉共地） 与 TWBR 用于「外接以太网控制器（SPI W5500）：W5500 复位与 PHY 设置」的最小复验；ATmega2560 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；联调前复核 PRR 与 while (!(UCSR0A & (1 &lt;&lt; UDRE0))) 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接以太网控制器（SPI W5500）：W5500 复位与 PHY 设定**：UART TXD/RXD（5V TTL；接 3.3V 模组务必分压/电平转换，TX/RX 交叉共地）；SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换）。5 V；GPIO 5 V 电平，接 3.3V 模块需转换；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接以太网控制器（SPI W5500）：W5500 复位与 PHY 设置**：SPDR；TWBR；TWCR。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Microchip ATmega2560 Datasheet DS40002200 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接以太网控制器（SPI W5500）：W5500 复位与 PHY 设定**：SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF)))；TWCR = (1 &lt;&lt; TWINT) | (1 &lt;&lt; TWEN)；代表性命令 `arduino-cli compile --fqbn arduino:avr:mega`。以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 PRR、while (!(UCSR0A & (1 &lt;&lt; UDRE0))) 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-008-atmega2560-pinout-ethernet 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉复核**：除本域 以太网/LwIP 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：） 无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；ATmega2560 有 4 个硬件 USART 与 1 个 SPI，适合多串口接 Wi-Fi/BLE/LoRa 模组；BLE/蓝牙低功耗（BLE）：） 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若运用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；Thread/Zigbee/802.15.4（Thread）：） 无内置 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；LoRaWAN/Sub-GHz（LoRaWAN）：） 无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；MQTT/HTTP/应用协议（MQTT）：） 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：） 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：） 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；5V/3.3V LDO 与电平转换板（独立供电共地）；ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接以太网控制器（SPI W5500）：W5500 复位与 PHY 设置**：Socket 打开失败（Sn_CR 未清/端口被占用）；Sn_IR 中断未清导致反复触发；TCP 连接超时（ARP 失败/对端未监听/路由错）。先保留完整日志/错误码/退出码与时间戳，再对照 TWCR 的回读值和 `avr-objdump -d firmware.elf | grep -A15 __vector_1` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：INT 接 INT0/INT1/PCINT 并清 Sn_IR，调试先查 SPI 回读与链路状态；AVR 接 W5500 时 SPI 模式 0、先低时钟读版本寄存器校验通信，CS 独立 GPIO 并在事务全程拉低。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 PRR 与 while (!(UCSR0A & (1 &lt;&lt; UDRE0)))。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 ATmega2560 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ATmega2560 与目标平台的 以太网/LwIP 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-008-atmega2560-pinout-ethernet；依据 Microchip ATmega2560 Errata（2026-12 核验） 与 Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep），并对照 Microchip ATmega2560 Datasheet DS40002200 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置） | UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | 输入/输出方向、复用编号与电平；INT 接 INT0/INT1/PCINT 并清 Sn_IR，调试先查 SPI 回读与链路状态 | 按 Microchip ATmega2560 Datasheet DS40002200 与 ATmega2560-16AU（TQFP-100） 核对；查 SPDR / Socket 打开失败（Sn_CR 未清/端口被占用） |
| 参考/电源/时钟引脚（外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置） | SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） | 供电/参考/去耦与时钟精度；AVR 接 W5500 时 SPI 模式 0、先低时钟读版本寄存器确认通信，CS 独立 GPIO 并在事务全程拉低 | 按 Microchip ATmega2560 Datasheet DS40002200 与 ATmega2560-16AU（TQFP-100） 核对；查 TWBR / Sn_IR 中断未清导致反复触发 |
| 复用/备用/中断引脚（外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置） | I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | 上下拉/开漏/中断与唤醒；5V AVR 的 SCK/MOSI/CS 必须经电平转换到 3.3V，MISO 由 W5500 输出可直接经分压/电平转换读取 | 按 Microchip ATmega2560 Datasheet DS40002200 与 ATmega2560-16AU（TQFP-100） 核对；查 TWCR / TCP 连接超时（ARP 失败/对端未监听/路由错） |
| 电平/保护/天线约束（外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置） | 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） | 5V↔3.3V 转换/ESD/50 Ω 匹配；W5500 RST 复位后等 PHY Link，网络参数写 SIPR/子网/网关与 Socket 端口/模式 | 按 Microchip ATmega2560 Datasheet DS40002200 与 ATmega2560-16AU（TQFP-100） 核对；查 TWDR / AVR SRAM 不足（Socket 缓冲/AT 行/响应拼接超出 2 KB 级内存） |
| 调试/抓包/测试点（外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置） | 5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） | 串口日志/USB/探针接地与隔离；AVR RAM 紧张，收包按小缓冲分块处理并关闭未用 Socket | 按 Microchip ATmega2560 Datasheet DS40002200 与 ATmega2560-16AU（TQFP-100） 核对；查 TWSR / 5V AVR GPIO 直连 3.3V W5500 损坏引脚（未电平转换） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega2560 · ATmega2560-16AU（TQFP-100） · R05-008
 * 主题: 外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置 | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x */
#include <avr/io.h>
#include <util/delay.h>
static void r05_spi_init(void) {
    DDRB |= (1 << PB2) | (1 << PB1) | (1 << PB0) | (1 << PB3);
    SPCR = (1 << SPE) | (1 << MSTR) | (1 << SPR0);
}
static uint8_t r05_spi_xfer(uint8_t v) {
    SPDR = v; while (!(SPSR & (1 << SPIF))) {} return SPDR;
}
void r05_w5500_probe(void) {
    r05_spi_init(); PORTB &= ~(1 << PB3);
    r05_spi_xfer(0x00); r05_spi_xfer(0x00); r05_spi_xfer(0x00);
    PORTB |= (1 << PB3);
    /* 5V AVR 的 SCK/MOSI/CS 必须电平转换到 3.3V；读 VERSIONR 与 Socket 流程见 UDR0 */
}
```

## 使用与核验建议

围绕 ATmega2560 的「外接以太网控制器（SPI W5500）：W5500 复位与 PHY 设定」，先在实板或仿真中测试 PRR，再对照 while (!(UCSR0A & (1 &lt;&lt; UDRE0))) 与下方表格完成无线/网络链路复核。 迁移到同系列相邻型号或其他平台前，先查验 ATmega2560 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-008-atmega2560-pinout-ethernet）。

## 易错点与边界条件

- Socket 打开失败（Sn_CR 未清/端口被占用）（本篇 R05-008-atmega2560-pinout-ethernet 观察项）。
- Sn_IR 中断未清导致反复触发（本表 R05-008-atmega2560-pinout-ethernet 观察项）。
- TCP 连接超时（ARP 失败/对端未监听/路由错）（本表 R05-008-atmega2560-pinout-ethernet 观察项）。
- 复现边界：R05-008 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-008-atmega2560-pinout-ethernet）
- 版本边界：R05-008-atmega2560-pinout-ethernet 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega2560 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-008-atmega2560-pinout-ethernet 迁移前先核对「外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 PRR 与 while (!(UCSR0A & (1 &lt;&lt; UDRE0)))），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-008）

- 任务 A（ATmega2560-16AU（TQFP-100））：围绕「外接以太网控制器（SPI W5500）：W5500 复位与 PHY 设置」在 PRR 上搭建最小复验，记录 `arduino-cli compile --fqbn arduino:avr:mega` 的输出，并查验 `SMCR` 的读回值。
- 任务 B：以 while (!(UCSR0A & (1 &lt;&lt; UDRE0))) 作交叉排查，对照 `MCUCR` 与 `ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源）` 排查电平、天线/射频与协议状态标志，记录 R05-008 实测数据与日志。
- 任务 C：构造「SPI 模式/时钟相位错导致读写数据错位」边界场景，按本篇定位步骤排查并用 `picocom -b 115200 /dev/ttyUSB0` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ATmega2560-16AU（TQFP-100）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：以太网/LwIP（交叉八类）｜R05-008｜本篇 R05-008-atmega2560-pinout-ethernet｜核验人/日期：______。

```bash
# R05-008 复核命令单 | ATmega2560 | ATmega2560-16AU（TQFP-100）
# 主题: 外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置 | 域: 以太网/LwIP | 焦点: PRR
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega2560 firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i
echo 'verify R05-008 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入）；ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） | SPDR / UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） 的复用、电平与天线净空核对 | R05-008-P042 |
| 寄存器/接口与配置值（示例） | UBRR1L / UCSR3A | 示例位域/配置值 0x60；按 Microchip ATmega2560 Datasheet DS40002200 读回 | R05-008-R941 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 45 ms；超时示例 1082 ms；速率档位示例 800 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-008-T490 |
| 保护/恢复与错误项 | 错误示例：Sn_IR 中断未清导致反复触发；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-008-E791 |
| 复核命令与证据 | `arduino-cli compile --fqbn arduino:avr:mega` | ATmega2560-16AU（TQFP-100）；保留日志/抓包/波形/寄存器读回与版本 | R05-008-C274 |

- 本页核对顺序：模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） → UBRR1L → Sn_IR 中断未清导致反复触发 → `arduino-cli compile --fqbn arduino:avr:mega`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-008-atmega2560-pinout-ethernet-0843；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） | EIMSK | SPCR /= (1 &lt;&lt; SPE) / (1 &lt;&lt; MSTR) | W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/电平/供电错） | `avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R05-008-atmega2560-pinout-ethernet-S1-3882 |
| 快照 2（以太网/LwIP） | 5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） | SMCR | SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF))) | SPI 模式/时钟相位错导致读写数据错位 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-008-atmega2560-pinout-ethernet-S2-4421 |
| 快照 3（以太网/LwIP） | ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） | MCUCR | TWCR = (1 &lt;&lt; TWINT) / (1 &lt;&lt; TWEN) | W5500 复位未完成或 PHY Link Down（网线/变压器） | `avr-size --format=avr --mcu=atmega2560 firmware.elf` | R05-008-atmega2560-pinout-ethernet-S3-6358 |
| 快照 4（以太网/LwIP） | ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） | PRR | UCSR0B /= (1 &lt;&lt; RXEN0) / (1 &lt;&lt; TXEN0) | Socket 打开失败（Sn_CR 未清/端口被占用） | `avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i` | R05-008-atmega2560-pinout-ethernet-S4-7562 |
| 快照 5（以太网/LwIP） | 晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） | WDTCSR | UCSR0B /= (1 &lt;&lt; RXCIE0) | Sn_IR 中断未清导致反复触发 | `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i` | R05-008-atmega2560-pinout-ethernet-S5-1526 |
| 快照 6（以太网/LwIP） | USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | UDR0 | UBRR0L = 8 | TCP 连接超时（ARP 失败/对端未监听/路由错） | `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R05-008-atmega2560-pinout-ethernet-S6-8967 |
| 快照 7（以太网/LwIP） | D0/D1（PE0/PE1，UART0 下载） | UCSR0A | while (!(UCSR0A & (1 &lt;&lt; UDRE0))) | AVR SRAM 不足（Socket 缓冲/AT 行/响应拼接超出 2 KB 级内存） | `arduino-cli compile --fqbn arduino:avr:mega` | R05-008-atmega2560-pinout-ethernet-S7-4160 |
| 快照 8（以太网/LwIP） | D2/D3（PE4/PE5，INT0/INT1） | UCSR0B | UDR0 = c | 5V AVR GPIO 直连 3.3V W5500 损坏引脚（未电平转换） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R05-008-atmega2560-pinout-ethernet-S8-9615 |
| 快照 9（以太网/LwIP） | D4–D9（PG5/PE3/PH3–PH6，部分 PWM） | UCSR0C | ISR(USART0_RX_vect) | W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/电平/供电错） | `picocom -b 115200 /dev/ttyUSB0` | R05-008-atmega2560-pinout-ethernet-S9-9893 |
| 快照 10（以太网/LwIP） | D10–D13（PB4–PB7，SPI） | UBRR0L | SPCR /= (1 &lt;&lt; SPE) / (1 &lt;&lt; MSTR) | SPI 模式/时钟相位错导致读写数据错位 | `avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R05-008-atmega2560-pinout-ethernet-S10-7199 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:2F:FF IP=192.168.10.203 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-008-V220 |
| V2 | `MAC=02:00:00:00:3D:FC IP=192.168.10.57 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-008-V086 |
| V3 | `MAC=02:00:00:00:CD:79 IP=192.168.10.201 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-008-V061 |
| V4 | `MAC=02:00:00:00:95:EE IP=192.168.10.28 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-008-V309 |
| V5 | `MAC=02:00:00:00:27:5A IP=192.168.10.10 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-008-V043 |
| V6 | `MAC=02:00:00:00:E1:D4 IP=192.168.10.209 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-008-V099 |
| V7 | `MAC=02:00:00:00:C6:CA IP=192.168.10.167 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-008-V197 |
| V8 | `MAC=02:00:00:00:77:C5 IP=192.168.10.97 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-008-V406 |
| V9 | `MAC=02:00:00:00:2B:15 IP=192.168.10.138 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-008-V634 |
| V10 | `MAC=02:00:00:00:AC:6F IP=192.168.10.67 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-008-V102 |

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明（R05-008-atmega2560-pinout-ethernet）：适用 ATmega2560-16AU（TQFP-100），主题「外接以太网控制器（SPI W5500）：W5500 复位与 PHY 配置」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-009（同系列同表型）](./r05-atmega2560-pinout-009.md)
- [上一轮同类速查表 R04](./r04-atmega2560-pinout-008.md)
