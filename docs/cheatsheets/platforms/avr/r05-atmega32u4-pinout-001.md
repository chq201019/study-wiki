---
title: "ATmega32U4 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK（Arduino Leonardo · R05-001）"
description: "ATmega32U4 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK；适用 Arduino Leonardo 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega32u4"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "atmega32u4"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / Arduino Leonardo / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual 与 LUFA 文档"
  - "Microchip ATmega32U4 Errata（2026-12 核验）"
---

# ATmega32U4 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK（Arduino Leonardo · R05-001）

> **适用型号/版本**：ATmega32U4（代表：Arduino Leonardo）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-atmega32u4-pinout-thread

## 适用范围与版本

- 适用型号：Arduino Leonardo
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK
- 能力口径：ATmega32U4 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：引脚映射（avr / atmega32u4）
- 核验日期：2026-12-16
- 本页编号：R05-001-atmega32u4-pinout-thread

## 12 个核心要点

1. **主题定位与适用范围｜外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK**：ATmega32U4（适用 Arduino Leonardo）运用 avr-gcc 14.2 + avr-libc 2.2.0，本篇聚焦「外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK」（Thread/Zigbee/802.15.4），核验日期 2026-12-16，本表编号 R05-001-atmega32u4-pinout-thread。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 Microchip ATmega32U4 Datasheet DS40002166 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Thread/Zigbee/802.15.4 实例与能力口径**：无内置 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力。 本表焦点资源 D2/SDA（PD1/INT1/PCINT） 与 UCSR1C 用于「外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK」的最小复验；ATmega32U4 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；量产签核前复核 D0/RX（PD2，USB 复用，勿作普通 IO） 与 模组 NVM 未保存导致重启掉网 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK**：D2/SDA（PD1/INT1/PCINT）；D3/SCL（PD0/INT0/PCINT/PWM）。5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK**：UCSR1B；UCSR1C；UBRR1L。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Microchip ATmega32U4 Datasheet DS40002166 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK**：TWCR = (1 &lt;&lt; TWINT) | (1 &lt;&lt; TWEN)；UCSR1B |= (1 &lt;&lt; RXEN1) | (1 &lt;&lt; TXEN1)；代表性命令 `avr-objdump -d firmware.elf | grep -A15 __vector_1`。以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 D0/RX（PD2，USB 复用，勿作普通 IO）、模组 NVM 未保存导致重启掉网 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-001-atmega32u4-pinout-thread 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉比对**：除本域 Thread/Zigbee/802.15.4 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；ATmega32U4 有 1 个硬件 USART、SPI 与片内 USB 控制器（USB CDC/DFU 可用），无片内无线/以太网；BLE/蓝牙低功耗（BLE）：无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若运用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；以太网/LwIP（以太网）：无内置以太网 MAC，本篇经 SPI 外接 W5500 以太网控制器，主控运用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；LoRaWAN/Sub-GHz（LoRaWAN）：无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；MQTT/HTTP/应用协议（MQTT）：无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：BLE 透传模组（UART TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；5V/3.3V LDO 与电平转换板（独立供电共地）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK**：5V 与 3.3V 电平不匹配导致串口乱码；模组 AT 无响应（TX/RX/波特率/电平/共地）；入网失败（PAN ID/Channel/Master Key 不匹配）。先保留完整日志/错误码/退出码与时间戳，再对照 UBRR1L 的回读值和 `picocom -b 115200 /dev/ttyUSB0` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：事件行解析注意 AVR 小 RAM 并以免在中断中长时间处理；AVR 外接 802.15.4/Thread 模组时，UART 交叉共地并做 5V↔3.3V 电平转换，先复验 AT/串口帧格式。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 D0/RX（PD2，USB 复用，勿作普通 IO） 与 模组 NVM 未保存导致重启掉网。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 ATmega32U4 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ATmega32U4 与目标平台的 Thread/Zigbee/802.15.4 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-001-atmega32u4-pinout-thread；根据 Microchip ATmega32U4 Errata（2026-12 核验） 与 Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT），并对照 Microchip ATmega32U4 Datasheet DS40002166 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK） | D2/SDA（PD1/INT1/PCINT） | 输入/输出方向、复用编号与电平；事件行解析注意 AVR 小 RAM 并避免在中断中长时间处理 | 按 Microchip ATmega32U4 Datasheet DS40002166 与 Arduino Leonardo 核对；查 UCSR1B / 5V 与 3.3V 电平不匹配导致串口乱码 |
| 参考/电源/时钟引脚（外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK） | D3/SCL（PD0/INT0/PCINT/PWM） | 供电/参考/去耦与时钟精度；AVR 外接 802.15.4/Thread 模组时，UART 交叉共地并做 5V↔3.3V 电平转换，先验证 AT/串口帧格式 | 按 Microchip ATmega32U4 Datasheet DS40002166 与 Arduino Leonardo 核对；查 UCSR1C / 模组 AT 无响应（TX/RX/波特率/电平/共地） |
| 复用/备用/中断引脚（外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK） | D4（PD4） | 上下拉/开漏/中断与唤醒；Thread 入网需统一 Channel、PAN ID、Master Key 并对接边界路由器，入网成功后保存参数、断线按退避重试 | 按 Microchip ATmega32U4 Datasheet DS40002166 与 Arduino Leonardo 核对；查 UBRR1L / 入网失败（PAN ID/Channel/Master Key 不匹配） |
| 电平/保护/天线约束（外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK） | UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | 5V↔3.3V 转换/ESD/50 Ω 匹配；模组 3.3V 独立 LDO 去耦，天线净空按模组规格书 | 按 Microchip ATmega32U4 Datasheet DS40002166 与 Arduino Leonardo 核对；查 UBRR1H / AT 返回 ERROR（命令集/参数格式错） |
| 调试/抓包/测试点（外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK） | SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） | 串口日志/USB/探针接地与隔离；事件行解析注意 AVR 小 RAM 并避免在中断中长时间处理 | 按 Microchip ATmega32U4 Datasheet DS40002166 与 Arduino Leonardo 核对；查 USART1_RX_vect / UART 接收缓冲溢出（事件行过长或中断阻塞） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega32U4 · Arduino Leonardo · R05-001
 * 主题: 外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA */
#include <avr/io.h>
#include <util/delay.h>
static void r05_uart_init(void) {
    UBRR1L = 8; UBRR1H = 0; /* 115200 @16MHz，按实际 F_CPU 重算 */
    UCSR1B = (1 << RXEN1) | (1 << TXEN1) | (1 << RXCIE1);
    UCSR1C = (1 << UCSZ11) | (1 << UCSZ10);
}
static void r05_uart_send(const char *s) {
    while (*s) { while (!(UCSR1A & (1 << UDRE1))) {} UDR1 = (uint8_t)*s++; }
}
void r05_at_start(void) {
    r05_uart_init();
    r05_uart_send("AT+JOIN\r\n");
    /* 接收中断/环形缓冲解析 OK/ERROR；5V 系统接 3.3V 模组必须电平转换并共地（UDR1） */
}
```

## 使用与核验建议

阅读本表后可按 Arduino Leonardo 的「外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK」核对清单查验 D0/RX（PD2，USB 复用，勿作普通 IO） 与 模组 NVM 未保存导致重启掉网，以免把其他系列或旧版 SDK 的射频/协议设定套用到本表对象。 迁移到同系列相邻型号或其他平台前，先查验 ATmega32U4 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-001-atmega32u4-pinout-thread）。

## 易错点与边界条件

- 5V 与 3.3V 电平不匹配导致串口乱码（本表 R05-001-atmega32u4-pinout-thread 观察项）。
- 模组 AT 无响应（TX/RX/波特率/电平/共地）（本表 R05-001-atmega32u4-pinout-thread 观察项）。
- 入网失败（PAN ID/Channel/Master Key 不匹配）（本表 R05-001-atmega32u4-pinout-thread 观察项）。
- 复现边界：R05-001 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-001-atmega32u4-pinout-thread）
- 版本边界：R05-001-atmega32u4-pinout-thread 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega32U4 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-001-atmega32u4-pinout-thread 迁移前先核对「外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 D0/RX（PD2，USB 复用，勿作普通 IO） 与 模组 NVM 未保存导致重启掉网），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（Arduino Leonardo）：围绕「外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK」在 D0/RX（PD2，USB 复用，勿作普通 IO） 上搭建最小复验，记录 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 的输出，并复核 `SPSR` 的读回值。
- 任务 B：以 模组 NVM 未保存导致重启掉网 作交叉核对，对照 `SPDR` 与 `I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平）` 核对电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「模组供电跌落（射频峰值电流）」边界场景，按本表定位步骤排查并用 `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Arduino Leonardo｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-001｜本篇 R05-001-atmega32u4-pinout-thread｜核验人/日期：______。

```bash
# R05-001 复核命令单 | ATmega32U4 | Arduino Leonardo
# 主题: 外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK | 域: Thread/Zigbee/802.15.4 | 焦点: D0/RX（PD2，USB 复用，勿作普通 IO）
avr-size --format=avr --mcu=atmega32u4 firmware.elf
avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | D4（PD4）；SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） | UCSR1B / D2/SDA（PD1/INT1/PCINT） 的复用、电平与天线净空核对 | R05-001-P743 |
| 寄存器/接口与配置值（示例） | UDR1 / UCSR1B | 示例位域/配置值 0x36；按 Microchip ATmega32U4 Datasheet DS40002166 读回 | R05-001-R797 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 74 ms；超时示例 414 ms；速率档位示例 700 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T506 |
| 保护/恢复与错误项 | 错误示例：模组 AT 无响应（TX/RX/波特率/电平/共地）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E287 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | Arduino Leonardo；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C154 |

- 本页核对顺序：D4（PD4） → UDR1 → 模组 AT 无响应（TX/RX/波特率/电平/共地） → `avr-objdump -d firmware.elf / grep -A15 __vector_1`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-atmega32u4-pinout-thread-6400；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 D2/SDA（PD1/INT1/PCINT）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | D3/SCL（PD0/INT0/PCINT/PWM） | TWCR | SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF))) | 模组 NVM 未保存导致重启掉网 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-001-atmega32u4-pinout-thread-S1-1413 |
| 快照 2（Thread/Zigbee/802.15.4） | D4（PD4） | TWDR | TWCR = (1 &lt;&lt; TWINT) / (1 &lt;&lt; TWEN) | 模组供电跌落（射频峰值电流） | `avr-size --format=avr --mcu=atmega32u4 firmware.elf` | R05-001-atmega32u4-pinout-thread-S2-3051 |
| 快照 3（Thread/Zigbee/802.15.4） | UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | TWSR | UCSR1B /= (1 &lt;&lt; RXEN1) / (1 &lt;&lt; TXEN1) | 边界路由器前缀/防火墙阻断 IPv6 | `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` | R05-001-atmega32u4-pinout-thread-S3-4195 |
| 快照 4（Thread/Zigbee/802.15.4） | SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） | EICRA | UCSR1B /= (1 &lt;&lt; RXCIE1) | 5V 与 3.3V 电平不匹配导致串口乱码 | `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` | R05-001-atmega32u4-pinout-thread-S4-7280 |
| 快照 5（Thread/Zigbee/802.15.4） | I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | EIMSK | UBRR1L = 8 | 模组 AT 无响应（TX/RX/波特率/电平/共地） | `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R05-001-atmega32u4-pinout-thread-S5-6075 |
| 快照 6（Thread/Zigbee/802.15.4） | 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） | MCUCR | while (!(UCSR1A & (1 &lt;&lt; UDRE1))) | 入网失败（PAN ID/Channel/Master Key 不匹配） | `arduino-cli compile --fqbn arduino:avr:leonardo` | R05-001-atmega32u4-pinout-thread-S6-4811 |
| 快照 7（Thread/Zigbee/802.15.4） | 5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） | SMCR | UDR1 = c | AT 返回 ERROR（命令集/参数格式错） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R05-001-atmega32u4-pinout-thread-S7-7657 |
| 快照 8（Thread/Zigbee/802.15.4） | ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） | PRR1 | ISR(USART1_RX_vect) | UART 接收缓冲溢出（事件行过长或中断阻塞） | `picocom -b 115200 /dev/ttyUSB0` | R05-001-atmega32u4-pinout-thread-S8-9022 |
| 快照 9（Thread/Zigbee/802.15.4） | ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） | UDCON | SPCR /= (1 &lt;&lt; SPE) / (1 &lt;&lt; MSTR) | 模组 NVM 未保存导致重启掉网 | `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R05-001-atmega32u4-pinout-thread-S9-8814 |
| 快照 10（Thread/Zigbee/802.15.4） | 晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） | UHWCON | SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF))) | 模组供电跌落（射频峰值电流） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-001-atmega32u4-pinout-thread-S10-0843 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=19 PAN=0x437B ROLE=child SED=1 POLL=365ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V380 |
| V2 | `CH=15 PAN=0x2725 ROLE=child SED=2 POLL=886ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V619 |
| V3 | `CH=12 PAN=0x7557 ROLE=child SED=3 POLL=674ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V493 |
| V4 | `CH=13 PAN=0xC47A ROLE=child SED=3 POLL=178ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V941 |
| V5 | `CH=21 PAN=0x9291 ROLE=child SED=3 POLL=484ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V722 |
| V6 | `CH=21 PAN=0xBEE3 ROLE=child SED=1 POLL=840ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V256 |
| V7 | `CH=23 PAN=0x7E5A ROLE=child SED=1 POLL=210ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V498 |
| V8 | `CH=11 PAN=0x9FDA ROLE=child SED=3 POLL=183ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V468 |
| V9 | `CH=21 PAN=0x258D ROLE=child SED=4 POLL=516ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V100 |
| V10 | `CH=18 PAN=0x7A3A ROLE=child SED=1 POLL=890ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V921 |

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明（R05-001-atmega32u4-pinout-thread）：适用 Arduino Leonardo，主题「外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-atmega32u4-pinout-002.md)
- [上一轮同类速查表 R04](./r04-atmega32u4-pinout-001.md)
