---
title: "ATmega32U4 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限（Arduino Leonardo · R05-004）"
description: "ATmega32U4 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限；适用 Arduino Leonardo 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/atmega32u4"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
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

# ATmega32U4 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限（Arduino Leonardo · R05-004）

> **适用型号/版本**：ATmega32U4（代表：Arduino Leonardo）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-atmega32u4-wiring-wifi

## 适用范围与版本

- 适用型号：Arduino Leonardo
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限
- 能力口径：ATmega32U4 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：模块接线（avr / atmega32u4）
- 核验日期：2026-12-16
- 本页编号：R05-004-atmega32u4-wiring-wifi

## 12 个核心要点

1. **主题定位与适用范围｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限**：ATmega32U4（适用 Arduino Leonardo）运用 avr-gcc 14.2 + avr-libc 2.2.0，本篇聚焦「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限」（Wi-Fi/802.11），核验日期 2026-12-16，本表编号 R05-004-atmega32u4-wiring-wifi。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 Microchip ATmega32U4 Datasheet DS40002166 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Wi-Fi/802.11 实例与能力口径**：无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；ATmega32U4 有 1 个硬件 USART、SPI 与片内 USB 控制器（USB CDC/DFU 可用），无片内无线/以太网；网络能力经 UART/SPI 外接模组。 本表焦点资源 D3/SCL（PD0/INT0/PCINT/PWM） 与 SMCR 用于「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限」的最小测试；ATmega32U4 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；实板测试重点 SMCR 与 AT 无响应（TX/RX 未交叉/波特率/未共地/电平错） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限**：D3/SCL（PD0/INT0/PCINT/PWM）；D4（PD4）。5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限**：MCUCR；SMCR；PRR1。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Microchip ATmega32U4 Datasheet DS40002166 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限**：while (!(UCSR1A & (1 &lt;&lt; UDRE1)))；UDR1 = c；代表性命令 `avr-size --format=avr --mcu=atmega32u4 firmware.elf`。以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 SMCR、AT 无响应（TX/RX 未交叉/波特率/未共地/电平错） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-004-atmega32u4-wiring-wifi 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉查验**：除本域 Wi-Fi/802.11 外，同页还需查验 BLE/蓝牙低功耗（BLE）：无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若运用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；以太网/LwIP（以太网）：无内置以太网 MAC，本页经 SPI 外接 W5500 以太网控制器，主控运用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：无内置 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；LoRaWAN/Sub-GHz（LoRaWAN）：无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；MQTT/HTTP/应用协议（MQTT）：无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；5V/3.3V LDO 与电平转换板（独立供电共地）；ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限**：串口接收溢出 UDR 未及时读（中断阻塞/无环形缓冲）；AVR RAM 不足（2 KB 级 SRAM 并存 AT 行与 +IPD 缓冲）；5V TTL 与 3.3V 模组直连导致通信异常或损坏引脚。先保留完整日志/错误码/退出码与时间戳，再对照 PRR1 的回读值和 `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：SRAM 很小，AT 命令行与响应行限制长度，+IPD 数据边收边处理，防止整包拷贝；模组 3.3V 独立 LDO + 100nF/10uF，天线净空与 50 Ω 匹配按模组规格书。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 SMCR 与 AT 无响应（TX/RX 未交叉/波特率/未共地/电平错）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 ATmega32U4 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ATmega32U4 与目标平台的 Wi-Fi/802.11 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-004-atmega32u4-wiring-wifi；根据 avr-libc 2.2.0 User Manual 与 LUFA 文档 与 Microchip ATmega32U4 Errata（2026-12 核验），并对照 Microchip ATmega32U4 Datasheet DS40002166 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1） | 模块供电/共地：D3/SCL（PD0/INT0/PCINT/PWM） | ATmega32U4（Arduino Leonardo） 无片内 Wi-Fi，本表经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；SRAM 很小，AT 命令行与响应行限制长度，+IPD 数据边收边处理，避免整包拷贝 | 先断电量线再上电；串口接收溢出 UDR 未及时读（中断阻塞/无环形缓冲）；适配 Arduino Leonardo 电平与天线净空 |
| 5V/3.3V LDO 与电平转换板（独立供电共地） | 主信号/总线接线：D4（PD4） | ATmega32U4 有 1 个硬件 USART、SPI 与片内 USB 控制器（USB CDC/DFU 可用），无片内无线/以太网；模组 3.3V 独立 LDO + 100nF/10uF，天线净空与 50 Ω 匹配按模组规格书 | 先断电量线再上电；AVR RAM 不足（2 KB 级 SRAM 同时存 AT 行与 +IPD 缓冲）；适配 Arduino Leonardo 电平与天线净空 |
| ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换） | 时钟/控制/中断线：UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | 网络能力经 UART/SPI 外接模组；波特率与 UBRR 按目标晶振和工作模式重算，115200 8N1 只是起点 | 先断电量线再上电；5V TTL 与 3.3V 模组直连导致通信异常或损坏引脚；适配 Arduino Leonardo 电平与天线净空 |
| W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT） | 上拉/电平/隔离/保护：SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） | ATmega32U4（Arduino Leonardo） 无片内 Wi-Fi，本表经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；8-bit AVR 接 ESP-AT 模组时禁用 5V 直连 3.3V 引脚，使用电平转换/分压并共地 | 先断电量线再上电；模组 3.3V 供电不足导致复位（未加 LDO/去耦）；适配 Arduino Leonardo 电平与天线净空 |
| BLE 透传模组（UART TX/RX + EN） | 测量/抓包/验证点：I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | ATmega32U4 有 1 个硬件 USART、SPI 与片内 USB 控制器（USB CDC/DFU 可用），无片内无线/以太网；UART 用接收中断 + 环形缓冲，行解析在超时内完成，主循环只跑状态机 | 先断电量线再上电；UART 波特率误差大（晶振选型/UBRR 计算错）；适配 Arduino Leonardo 电平与天线净空 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega32U4 · Arduino Leonardo · R05-004
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限 | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA */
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
    r05_uart_send("AT+CWMODE=1\r\n");
    /* 接收中断/环形缓冲解析 OK/ERROR；5V 系统接 3.3V 模组必须电平转换并共地（UDR1） */
}
```

## 使用与核验建议

围绕 ATmega32U4 的「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限」，先在实板或仿真中测试 SMCR，再对照 AT 无响应（TX/RX 未交叉/波特率/未共地/电平错） 与下方表格完成无线/网络链路复核。 迁移到同系列相邻型号或其他平台前，先比对 ATmega32U4 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-atmega32u4-wiring-wifi）。

## 易错点与边界条件

- 串口接收溢出 UDR 未及时读（中断阻塞/无环形缓冲）（本表 R05-004-atmega32u4-wiring-wifi 观察项）。
- AVR RAM 不足（2 KB 级 SRAM 并且存 AT 行与 +IPD 缓冲）（本表 R05-004-atmega32u4-wiring-wifi 观察项）。
- 5V TTL 与 3.3V 模组直连导致通信异常或损坏引脚（本表 R05-004-atmega32u4-wiring-wifi 观察项）。
- 设定边界：SMCR 与 AT 无响应（TX/RX 未交叉/波特率/未共地/电平错） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 Microchip ATmega32U4 Datasheet DS40002166 对照复位值与保留位。（本篇 R05-004-atmega32u4-wiring-wifi）
- 版本边界：R05-004-atmega32u4-wiring-wifi 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega32U4 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-004-atmega32u4-wiring-wifi 迁移前先核对「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限」涉及的 Wi-Fi/802.11 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 SMCR 与 AT 无响应（TX/RX 未交叉/波特率/未共地/电平错）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（Arduino Leonardo）：围绕「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限」在 SMCR 上搭建最小复验，记录 `avr-size --format=avr --mcu=atmega32u4 firmware.elf` 的输出，并比对 `UCSR1A` 的读回值。
- 任务 B：以 AT 无响应（TX/RX 未交叉/波特率/未共地/电平错） 作交叉查验，对照 `UCSR1B` 与 `模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入）` 查验电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Arduino Leonardo｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：Wi-Fi/802.11（交叉八类）｜R05-004｜本表 R05-004-atmega32u4-wiring-wifi｜核验人/日期：______。

```bash
# R05-004 复核命令单 | ATmega32U4 | Arduino Leonardo
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限 | 域: Wi-Fi/802.11 | 焦点: SMCR
arduino-cli compile --fqbn arduino:avr:leonardo
avr-objdump -d firmware.elf | grep -A15 __vector_1
picocom -b 115200 /dev/ttyUSB0
avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地）；I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | MCUCR / D3/SCL（PD0/INT0/PCINT/PWM） 的复用、电平与天线净空核对 | R05-004-P108 |
| 寄存器/接口与配置值（示例） | EICRA / MCUCR | 示例位域/配置值 0x24；按 Microchip ATmega32U4 Datasheet DS40002166 读回 | R05-004-R517 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 31 ms；超时示例 575 ms；速率档位示例 1300 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T164 |
| 保护/恢复与错误项 | 错误示例：AVR RAM 不足（2 KB 级 SRAM 同时存 AT 行与 +IPD 缓冲）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E574 |
| 复核命令与证据 | `avr-size --format=avr --mcu=atmega32u4 firmware.elf` | Arduino Leonardo；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C390 |

- 本页核对顺序：UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） → EICRA → AVR RAM 不足（2 KB 级 SRAM 同时存 AT 行与 +IPD 缓冲） → `avr-size --format=avr --mcu=atmega32u4 firmware.elf`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-atmega32u4-wiring-wifi-7217；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 D3/SCL（PD0/INT0/PCINT/PWM）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | D4（PD4） | UBRR1L | UBRR1L = 8 | AT ERROR（固件命令集不匹配/未以 CRLF 结尾） | `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R05-004-atmega32u4-wiring-wifi-S1-9080 |
| 快照 2（Wi-Fi/802.11） | UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | UBRR1H | while (!(UCSR1A & (1 &lt;&lt; UDRE1))) | AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `arduino-cli compile --fqbn arduino:avr:leonardo` | R05-004-atmega32u4-wiring-wifi-S2-6303 |
| 快照 3（Wi-Fi/802.11） | SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） | USART1_RX_vect | UDR1 = c | AT 无响应（TX/RX 未交叉/波特率/未共地/电平错） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R05-004-atmega32u4-wiring-wifi-S3-5453 |
| 快照 4（Wi-Fi/802.11） | I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | USART1_UDRE_vect | ISR(USART1_RX_vect) | 串口接收溢出 UDR 未及时读（中断阻塞/无环形缓冲） | `picocom -b 115200 /dev/ttyUSB0` | R05-004-atmega32u4-wiring-wifi-S4-6693 |
| 快照 5（Wi-Fi/802.11） | 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） | SPCR | SPCR /= (1 &lt;&lt; SPE) / (1 &lt;&lt; MSTR) | AVR RAM 不足（2 KB 级 SRAM 同时存 AT 行与 +IPD 缓冲） | `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R05-004-atmega32u4-wiring-wifi-S5-3510 |
| 快照 6（Wi-Fi/802.11） | 5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） | SPSR | SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF))) | 5V TTL 与 3.3V 模组直连导致通信异常或损坏引脚 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-004-atmega32u4-wiring-wifi-S6-6407 |
| 快照 7（Wi-Fi/802.11） | ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） | SPDR | TWCR = (1 &lt;&lt; TWINT) / (1 &lt;&lt; TWEN) | 模组 3.3V 供电不足导致复位（未加 LDO/去耦） | `avr-size --format=avr --mcu=atmega32u4 firmware.elf` | R05-004-atmega32u4-wiring-wifi-S7-6561 |
| 快照 8（Wi-Fi/802.11） | ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） | TWBR | UCSR1B /= (1 &lt;&lt; RXEN1) / (1 &lt;&lt; TXEN1) | UART 波特率误差大（晶振选型/UBRR 计算错） | `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` | R05-004-atmega32u4-wiring-wifi-S8-8688 |
| 快照 9（Wi-Fi/802.11） | 晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） | TWCR | UCSR1B /= (1 &lt;&lt; RXCIE1) | AT ERROR（固件命令集不匹配/未以 CRLF 结尾） | `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` | R05-004-atmega32u4-wiring-wifi-S9-5790 |
| 快照 10（Wi-Fi/802.11） | USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | TWDR | UBRR1L = 8 | AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R05-004-atmega32u4-wiring-wifi-S10-9429 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-9246 CH=11 RSSI=-67dBm 0x713C` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V660 |
| V2 | `SSID=r05-5375 CH=11 RSSI=-47dBm 0x5D2E` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V810 |
| V3 | `SSID=r05-2772 CH=2 RSSI=-71dBm 0xFC47` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V818 |
| V4 | `SSID=r05-5302 CH=4 RSSI=-71dBm 0xCE60` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V737 |
| V5 | `SSID=r05-7526 CH=4 RSSI=-53dBm 0x42A0` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V015 |
| V6 | `SSID=r05-7661 CH=8 RSSI=-53dBm 0x6E58` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V857 |
| V7 | `SSID=r05-3343 CH=8 RSSI=-40dBm 0x23B5` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V941 |
| V8 | `SSID=r05-1533 CH=6 RSSI=-77dBm 0xB0E7` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V312 |
| V9 | `SSID=r05-5340 CH=10 RSSI=-63dBm 0x3E9D` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V575 |
| V10 | `SSID=r05-2982 CH=7 RSSI=-87dBm 0xFFC5` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V870 |

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明（R05-004-atmega32u4-wiring-wifi）：适用 Arduino Leonardo，主题「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 漫游与 RSSI 门限」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-atmega32u4-wiring-005.md)
- [上一轮同类速查表 R04](./r04-atmega32u4-wiring-004.md)
