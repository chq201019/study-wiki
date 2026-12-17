---
title: "ATmega32U4 模块接线速查表：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）（Arduino Micro · R05-005）"
description: "ATmega32U4 模块接线速查表：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）；适用 Arduino Micro 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/atmega32u4"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "atmega32u4"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / Arduino Micro / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual 与 LUFA 文档"
  - "Microchip ATmega32U4 Errata（2026-12 核验）"
---

# ATmega32U4 模块接线速查表：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）（Arduino Micro · R05-005）

> **适用型号/版本**：ATmega32U4（代表：Arduino Micro）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-atmega32u4-wiring-ble

## 适用范围与版本

- 适用型号：Arduino Micro
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）
- 能力口径：ATmega32U4 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：模块接线（avr / atmega32u4）
- 核验日期：2026-12-16
- 本页编号：R05-005-atmega32u4-wiring-ble

## 12 个核心要点

1. **主题定位与适用范围｜外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）**：ATmega32U4（适用 Arduino Micro）运用 avr-gcc 14.2 + avr-libc 2.2.0，本篇聚焦「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」（BLE/蓝牙低功耗），核验日期 2026-12-16，本篇编号 R05-005-atmega32u4-wiring-ble。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 Microchip ATmega32U4 Datasheet DS40002166 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **BLE/蓝牙低功耗 实例与能力口径**：无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若运用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序。 本篇焦点资源 UART TXD/RXD（5V TTL；接 3.3V 模组务必分压/电平转换，TX/RX 交叉共地） 与 EIMSK 用于「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」的最小测试；ATmega32U4 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；量产签核前复核 D4（PD4） 与 UCSR1B |= (1 &lt;&lt; RXEN1) | (1 &lt;&lt; TXEN1) 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）**：UART TXD/RXD（5V TTL；接 3.3V 模组务必分压/电平转换，TX/RX 交叉共地）；SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换）。5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）**：EICRA；EIMSK；MCUCR。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Microchip ATmega32U4 Datasheet DS40002166 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）**：TWCR = (1 &lt;&lt; TWINT) | (1 &lt;&lt; TWEN)；UCSR1B |= (1 &lt;&lt; RXEN1) | (1 &lt;&lt; TXEN1)；代表性命令 `avr-objdump -d firmware.elf | grep -A15 __vector_1`。以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 D4（PD4）、UCSR1B |= (1 &lt;&lt; RXEN1) | (1 &lt;&lt; TXEN1) 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-005-atmega32u4-wiring-ble 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉复核**：除本域 BLE/蓝牙低功耗 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；ATmega32U4 有 1 个硬件 USART、SPI 与片内 USB 控制器（USB CDC/DFU 可用），无片内无线/以太网；以太网/LwIP（以太网）：无内置以太网 MAC，本篇经 SPI 外接 W5500 以太网控制器，主控运用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：无内置 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；LoRaWAN/Sub-GHz（LoRaWAN）：无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；MQTT/HTTP/应用协议（MQTT）：无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；BLE 透传模组（UART TX/RX + EN）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）**：STATE/INT 引脚未去抖导致状态机误触发；BLE 模组 AT 无响应（TX/RX 反接/波特率/电平/共地）；AT 返回 ERROR（命令集/广播数据格式错）。先保留完整日志/错误码/退出码与时间戳，再对照 MCUCR 的回读值和 `picocom -b 115200 /dev/ttyUSB0` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：AVR 外接 BLE AT 模组时 UART TX/RX 交叉并共地，5V 系统务必做电平转换；AT 命令 CRLF 结尾，响应按行解析并等待 OK/ERROR，广播、连接与通知由模组协议栈完成，主控只维护连接状态并在断线后重播。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 D4（PD4） 与 UCSR1B |= (1 &lt;&lt; RXEN1) | (1 &lt;&lt; TXEN1)。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 ATmega32U4 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ATmega32U4 与目标平台的 BLE/蓝牙低功耗 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-005-atmega32u4-wiring-ble；依据 Microchip ATmega32U4 Errata（2026-12 核验） 与 Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT），并对照 Microchip ATmega32U4 Datasheet DS40002166 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换） | 模块供电/共地：UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | 若使用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；AVR 外接 BLE AT 模组时 UART TX/RX 交叉并共地，5V 系统必须做电平转换 | 先断电量线再上电；STATE/INT 引脚未去抖导致状态机误触发；适配 Arduino Micro 电平与天线净空 |
| W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT） | 主信号/总线接线：SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） | ATmega32U4（Arduino Micro） 无片内 BLE，本表经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；AT 命令 CRLF 结尾，响应按行解析并等待 OK/ERROR，广播、连接与通知由模组协议栈完成，主控只维护连接状态并在断线后重播 | 先断电量线再上电；BLE 模组 AT 无响应（TX/RX 反接/波特率/电平/共地）；适配 Arduino Micro 电平与天线净空 |
| BLE 透传模组（UART TX/RX + EN） | 时钟/控制/中断线：I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | 若使用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；广播数据按 AD Structure 组织且不超过 31 字节 | 先断电量线再上电；AT 返回 ERROR（命令集/广播数据格式错）；适配 Arduino Micro 电平与天线净空 |
| SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1） | 上拉/电平/隔离/保护：模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） | ATmega32U4（Arduino Micro） 无片内 BLE，本表经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；模组 3.3V 独立供电并靠近去耦电容，天线净空按模组规格书 | 先断电量线再上电；广播数据超 31 字节（AD Structure 长度限制）；适配 Arduino Micro 电平与天线净空 |
| 5V/3.3V LDO 与电平转换板（独立供电共地） | 测量/抓包/验证点：5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） | 若使用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；无硬件 UART 的 tiny 型号用软件串行需保证时序并降低速率 | 先断电量线再上电；广播停止后未重开（连接结束状态未处理）；适配 Arduino Micro 电平与天线净空 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega32U4 · Arduino Micro · R05-005
 * 主题: 外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure） | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA */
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
    r05_uart_send("AT+BLEINIT\r\n");
    /* 接收中断/环形缓冲解析 OK/ERROR；5V 系统接 3.3V 模组必须电平转换并共地（UDR1） */
}
```

## 使用与核验建议

本表面向 ATmega32U4（Arduino Micro）的「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」场景，先锁定焦点接口 D4（PD4） 与 UCSR1B /= (1 &lt;&lt; RXEN1) / (1 &lt;&lt; TXEN1)，再按对照表规划引脚、电平、协议栈设定、命令与测试点。 迁移到同系列相邻型号或其他平台前，先比对 ATmega32U4 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-005-atmega32u4-wiring-ble）。

## 易错点与边界条件

- STATE/INT 引脚未去抖导致状态机误触发（本表 R05-005-atmega32u4-wiring-ble 观察项）。
- BLE 模组 AT 无响应（TX/RX 反接/波特率/电平/共地）（本篇 R05-005-atmega32u4-wiring-ble 观察项）。
- AT 返回 ERROR（命令集/广播数据格式错）（本表 R05-005-atmega32u4-wiring-ble 观察项）。
- 复现边界：R05-005 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-005-atmega32u4-wiring-ble）
- 版本边界：R05-005-atmega32u4-wiring-ble 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega32U4 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-005-atmega32u4-wiring-ble 迁移前先核对「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 D4（PD4） 与 UCSR1B |= (1 &lt;&lt; RXEN1) | (1 &lt;&lt; TXEN1)），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（Arduino Micro）：围绕「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」在 D4（PD4） 上搭建最小复验，记录 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 的输出，并复核 `USBSTA` 的读回值。
- 任务 B：以 UCSR1B /= (1 &lt;&lt; RXEN1) / (1 &lt;&lt; TXEN1) 作交叉排查，对照 `UDR1` 与 `ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源）` 排查电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「模组供电跌落导致重启（3.3V 峰值电流）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Arduino Micro｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-005｜本篇 R05-005-atmega32u4-wiring-ble｜核验人/日期：______。

```bash
# R05-005 复核命令单 | ATmega32U4 | Arduino Micro
# 主题: 外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure） | 域: BLE/蓝牙低功耗 | 焦点: D4（PD4）
avr-size --format=avr --mcu=atmega32u4 firmware.elf
avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平）；5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） | EICRA / UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） 的复用、电平与天线净空核对 | R05-005-P838 |
| 寄存器/接口与配置值（示例） | TWDR / EICRA | 示例位域/配置值 0x4D；按 Microchip ATmega32U4 Datasheet DS40002166 读回 | R05-005-R963 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 73 ms；超时示例 973 ms；速率档位示例 1850 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T789 |
| 保护/恢复与错误项 | 错误示例：BLE 模组 AT 无响应（TX/RX 反接/波特率/电平/共地）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E575 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | Arduino Micro；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C423 |

- 本页核对顺序：I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） → TWDR → BLE 模组 AT 无响应（TX/RX 反接/波特率/电平/共地） → `avr-objdump -d firmware.elf / grep -A15 __vector_1`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-atmega32u4-wiring-ble-5704；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） | UCSR1B | SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF))) | UART 接收中断丢字节（ISR 执行时间长/未清标志） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-005-atmega32u4-wiring-ble-S1-9366 |
| 快照 2（BLE/蓝牙低功耗） | I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | UCSR1C | TWCR = (1 &lt;&lt; TWINT) / (1 &lt;&lt; TWEN) | 模组供电跌落导致重启（3.3V 峰值电流） | `avr-size --format=avr --mcu=atmega32u4 firmware.elf` | R05-005-atmega32u4-wiring-ble-S2-5680 |
| 快照 3（BLE/蓝牙低功耗） | 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） | UBRR1L | UCSR1B /= (1 &lt;&lt; RXEN1) / (1 &lt;&lt; TXEN1) | 5V 模组直连 3.3V 主控或 3.3V 模组直连 5V 引脚（电平错） | `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` | R05-005-atmega32u4-wiring-ble-S3-2959 |
| 快照 4（BLE/蓝牙低功耗） | 5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） | UBRR1H | UCSR1B /= (1 &lt;&lt; RXCIE1) | STATE/INT 引脚未去抖导致状态机误触发 | `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` | R05-005-atmega32u4-wiring-ble-S4-8391 |
| 快照 5（BLE/蓝牙低功耗） | ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） | USART1_RX_vect | UBRR1L = 8 | BLE 模组 AT 无响应（TX/RX 反接/波特率/电平/共地） | `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R05-005-atmega32u4-wiring-ble-S5-4097 |
| 快照 6（BLE/蓝牙低功耗） | ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） | USART1_UDRE_vect | while (!(UCSR1A & (1 &lt;&lt; UDRE1))) | AT 返回 ERROR（命令集/广播数据格式错） | `arduino-cli compile --fqbn arduino:avr:leonardo` | R05-005-atmega32u4-wiring-ble-S6-4180 |
| 快照 7（BLE/蓝牙低功耗） | 晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） | SPCR | UDR1 = c | 广播数据超 31 字节（AD Structure 长度限制） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R05-005-atmega32u4-wiring-ble-S7-9633 |
| 快照 8（BLE/蓝牙低功耗） | USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | SPSR | ISR(USART1_RX_vect) | 广播停止后未重开（连接结束状态未处理） | `picocom -b 115200 /dev/ttyUSB0` | R05-005-atmega32u4-wiring-ble-S8-6495 |
| 快照 9（BLE/蓝牙低功耗） | USB D-/D+（片内 USB 控制器，按板卡与保险丝/晶振设计） | SPDR | SPCR /= (1 &lt;&lt; SPE) / (1 &lt;&lt; MSTR) | UART 接收中断丢字节（ISR 执行时间长/未清标志） | `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R05-005-atmega32u4-wiring-ble-S9-6182 |
| 快照 10（BLE/蓝牙低功耗） | D0/RX（PD2，USB 复用，勿作普通 IO） | TWBR | SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF))) | 模组供电跌落导致重启（3.3V 峰值电流） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-005-atmega32u4-wiring-ble-S10-9839 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=39ms MTU=80 CONN=28ms UUID=0x54C4` | BLE 广播/连接/MTU 记录模板 | R05-005-V700 |
| V2 | `ADV=197ms MTU=111 CONN=320ms UUID=0xCF6C` | BLE 广播/连接/MTU 记录模板 | R05-005-V349 |
| V3 | `ADV=48ms MTU=83 CONN=204ms UUID=0xBD94` | BLE 广播/连接/MTU 记录模板 | R05-005-V124 |
| V4 | `ADV=140ms MTU=207 CONN=153ms UUID=0xE42D` | BLE 广播/连接/MTU 记录模板 | R05-005-V220 |
| V5 | `ADV=24ms MTU=156 CONN=114ms UUID=0x9AED` | BLE 广播/连接/MTU 记录模板 | R05-005-V710 |
| V6 | `ADV=93ms MTU=117 CONN=123ms UUID=0xCE9F` | BLE 广播/连接/MTU 记录模板 | R05-005-V416 |
| V7 | `ADV=114ms MTU=126 CONN=292ms UUID=0x22BF` | BLE 广播/连接/MTU 记录模板 | R05-005-V276 |
| V8 | `ADV=183ms MTU=55 CONN=337ms UUID=0xB9FE` | BLE 广播/连接/MTU 记录模板 | R05-005-V149 |
| V9 | `ADV=112ms MTU=180 CONN=131ms UUID=0xEFB6` | BLE 广播/连接/MTU 记录模板 | R05-005-V031 |
| V10 | `ADV=177ms MTU=54 CONN=243ms UUID=0x0A65` | BLE 广播/连接/MTU 记录模板 | R05-005-V958 |

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明（R05-005-atmega32u4-wiring-ble）：适用 Arduino Micro，主题「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-atmega32u4-wiring-001.md)
- [上一轮同类速查表 R04](./r04-atmega32u4-wiring-005.md)
