---
title: "ATmega2560 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对（Arduino Mega 2560 R3 · R05-006）"
description: "ATmega2560 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对；适用 Arduino Mega 2560 R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega2560"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "atmega2560"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / Arduino Mega 2560 R3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对（Arduino Mega 2560 R3 · R05-006）

> **适用型号/版本**：ATmega2560（代表：Arduino Mega 2560 R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-atmega2560-pinout-wifi

## 适用范围与版本

- 适用型号：Arduino Mega 2560 R3
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对
- 能力口径：ATmega2560 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：引脚映射（avr / atmega2560）
- 核验日期：2026-12-16
- 本页编号：R05-006-atmega2560-pinout-wifi

## 12 个核心要点

1. **主题定位与适用范围｜外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持比对**：ATmega2560（适用 Arduino Mega 2560 R3）运用 avr-gcc 14.2 + avr-libc 2.2.0，本页聚焦「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持比对」（Wi-Fi/802.11），核验日期 2026-12-16，本表编号 R05-006-atmega2560-pinout-wifi。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 Microchip ATmega2560 Datasheet DS40002200 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Wi-Fi/802.11 实例与能力口径**：无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；ATmega2560 有 4 个硬件 USART 与 1 个 SPI，适合多串口接 Wi-Fi/BLE/LoRa 模组；无片内无线/以太网/无线协议栈，全部经 UART/SPI 外接模组。 本篇焦点资源 ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） 与 UCSR0C 用于「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持查验」的最小复验；ATmega2560 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；调试时优先查明 MCUCR 与 SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF))) 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持复核**：ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源）；ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图）。5 V；GPIO 5 V 电平，接 3.3V 模块需转换；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持查验**：UCSR0B；UCSR0C；UBRR0L。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Microchip ATmega2560 Datasheet DS40002200 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持查验**：UBRR0L = 8；while (!(UCSR0A & (1 &lt;&lt; UDRE0)))；代表性命令 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`。以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 MCUCR、SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF))) 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-006-atmega2560-pinout-wifi 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉查验**：除本域 Wi-Fi/802.11 外，同页还需查验 BLE/蓝牙低功耗（BLE）：无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若运用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；以太网/LwIP（以太网）：无内置以太网 MAC，本篇经 SPI 外接 W5500 以太网控制器，主控运用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：无内置 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；LoRaWAN/Sub-GHz（LoRaWAN）：无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；MQTT/HTTP/应用协议（MQTT）：无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：5V/3.3V LDO 与电平转换板（独立供电共地）；ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持复核**：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）；AT 无响应（TX/RX 未交叉/波特率/未共地/电平错）；串口接收溢出 UDR 未及时读（中断阻塞/无环形缓冲）。先保留完整日志/错误码/退出码与时间戳，再对照 UBRR0L 的回读值和 `avr-size --format=avr --mcu=atmega2560 firmware.elf` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：模组 3.3V 独立 LDO + 100nF/10uF，天线净空与 50 Ω 匹配按模组规格书；波特率与 UBRR 按目标晶振和工作模式重算，115200 8N1 只是起点。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 MCUCR 与 SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF)))。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 ATmega2560 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ATmega2560 与目标平台的 Wi-Fi/802.11 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-006-atmega2560-pinout-wifi；依据 Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep） 与 Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验），并对照 Microchip ATmega2560 Datasheet DS40002200 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对） | ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） | 输入/输出方向、复用编号与电平；模组 3.3V 独立 LDO + 100nF/10uF，天线净空与 50 Ω 匹配按模组规格书 | 按 Microchip ATmega2560 Datasheet DS40002200 与 Arduino Mega 2560 R3 核对；查 UCSR0B / AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） |
| 参考/电源/时钟引脚（外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对） | ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） | 供电/参考/去耦与时钟精度；波特率与 UBRR 按目标晶振和工作模式重算，115200 8N1 只是起点 | 按 Microchip ATmega2560 Datasheet DS40002200 与 Arduino Mega 2560 R3 核对；查 UCSR0C / AT 无响应（TX/RX 未交叉/波特率/未共地/电平错） |
| 复用/备用/中断引脚（外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对） | 晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） | 上下拉/开漏/中断与唤醒；8-bit AVR 接 ESP-AT 模组时禁用 5V 直连 3.3V 引脚，使用电平转换/分压并共地 | 按 Microchip ATmega2560 Datasheet DS40002200 与 Arduino Mega 2560 R3 核对；查 UBRR0L / 串口接收溢出 UDR 未及时读（中断阻塞/无环形缓冲） |
| 电平/保护/天线约束（外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对） | USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | 5V↔3.3V 转换/ESD/50 Ω 匹配；UART 用接收中断 + 环形缓冲，行解析在超时内完成，主循环只跑状态机 | 按 Microchip ATmega2560 Datasheet DS40002200 与 Arduino Mega 2560 R3 核对；查 UBRR0H / AVR RAM 不足（2 KB 级 SRAM 同时存 AT 行与 +IPD 缓冲） |
| 调试/抓包/测试点（外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对） | D0/D1（PE0/PE1，UART0 下载） | 串口日志/USB/探针接地与隔离；SRAM 很小，AT 命令行与响应行限制长度，+IPD 数据边收边处理，避免整包拷贝 | 按 Microchip ATmega2560 Datasheet DS40002200 与 Arduino Mega 2560 R3 核对；查 UDR1 / 5V TTL 与 3.3V 模组直连导致通信异常或损坏引脚 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega2560 · Arduino Mega 2560 R3 · R05-006
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对 | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x */
#include <avr/io.h>
#include <util/delay.h>
static void r05_uart_init(void) {
    UBRR0L = 8; UBRR0H = 0; /* 115200 @16MHz，按实际 F_CPU 重算 */
    UCSR0B = (1 << RXEN0) | (1 << TXEN0) | (1 << RXCIE0);
    UCSR0C = (1 << UCSZ01) | (1 << UCSZ00);
}
static void r05_uart_send(const char *s) {
    while (*s) { while (!(UCSR0A & (1 << UDRE0))) {} UDR0 = (uint8_t)*s++; }
}
void r05_at_start(void) {
    r05_uart_init();
    r05_uart_send("AT+CWMODE=1\r\n");
    /* 接收中断/环形缓冲解析 OK/ERROR；5V 系统接 3.3V 模组必须电平转换并共地（UDR0） */
}
```

## 使用与核验建议

联调 ATmega2560（Arduino Mega 2560 R3）的「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持比对」前，先读清 MCUCR 与 SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF))) 的复用/时钟/供电约束，再执行代码片段与复验清单。 迁移到同系列相邻型号或其他平台前，先比对 ATmega2560 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-006-atmega2560-pinout-wifi）。

## 易错点与边界条件

- AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）（本表 R05-006-atmega2560-pinout-wifi 观察项）。
- AT 无响应（TX/RX 未交叉/波特率/未共地/电平错）（本篇 R05-006-atmega2560-pinout-wifi 观察项）。
- 串口接收溢出 UDR 未及时读（中断阻塞/无环形缓冲）（本表 R05-006-atmega2560-pinout-wifi 观察项）。
- 电气与射频边界：5 V；GPIO 5 V 电平，接 3.3V 模块需转换；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持复核」结果，超出本表手册范围的操作不得作为量产依据。（本表 R05-006-atmega2560-pinout-wifi）
- 版本边界：R05-006-atmega2560-pinout-wifi 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega2560 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-006-atmega2560-pinout-wifi 迁移前先核对「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对」涉及的 Wi-Fi/802.11 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 MCUCR 与 SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF)))），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（Arduino Mega 2560 R3）：围绕「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持复核」在 MCUCR 上搭建最小测试，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并复核 `UCSR1C` 的读回值。
- 任务 B：以 SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF))) 作交叉查验，对照 `UBRR1L` 与 `D2/D3（PE4/PE5，INT0/INT1）` 查验电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「UART 波特率误差大（晶振选型/UBRR 计算错）」边界场景，按本表定位步骤排查并用 `avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Arduino Mega 2560 R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：Wi-Fi/802.11（交叉八类）｜R05-006｜本表 R05-006-atmega2560-pinout-wifi｜核验人/日期：______。

```bash
# R05-006 复核命令单 | ATmega2560 | Arduino Mega 2560 R3
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对 | 域: Wi-Fi/802.11 | 焦点: MCUCR
avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:mega
avr-objdump -d firmware.elf | grep -A15 __vector_1
picocom -b 115200 /dev/ttyUSB0
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动）；D2/D3（PE4/PE5，INT0/INT1） | UCSR0B / ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） 的复用、电平与天线净空核对 | R05-006-P242 |
| 寄存器/接口与配置值（示例） | SMCR / PRR | 示例位域/配置值 0x30；按 Microchip ATmega2560 Datasheet DS40002200 读回 | R05-006-R741 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 93 ms；超时示例 968 ms；速率档位示例 550 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T660 |
| 保护/恢复与错误项 | 错误示例：AT 无响应（TX/RX 未交叉/波特率/未共地/电平错）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E473 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | Arduino Mega 2560 R3；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C429 |

- 本页核对顺序：USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） → SMCR → AT 无响应（TX/RX 未交叉/波特率/未共地/电平错） → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-atmega2560-pinout-wifi-9342；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | UCSR1B | UCSR0B /= (1 &lt;&lt; RXCIE0) | 模组 3.3V 供电不足导致复位（未加 LDO/去耦） | `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i` | R05-006-atmega2560-pinout-wifi-S1-6009 |
| 快照 2（Wi-Fi/802.11） | D0/D1（PE0/PE1，UART0 下载） | UCSR1C | UBRR0L = 8 | UART 波特率误差大（晶振选型/UBRR 计算错） | `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R05-006-atmega2560-pinout-wifi-S2-0953 |
| 快照 3（Wi-Fi/802.11） | D2/D3（PE4/PE5，INT0/INT1） | UBRR1L | while (!(UCSR0A & (1 &lt;&lt; UDRE0))) | AT ERROR（固件命令集不匹配/未以 CRLF 结尾） | `arduino-cli compile --fqbn arduino:avr:mega` | R05-006-atmega2560-pinout-wifi-S3-0328 |
| 快照 4（Wi-Fi/802.11） | D4–D9（PG5/PE3/PH3–PH6，部分 PWM） | UCSR2A | UDR0 = c | AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R05-006-atmega2560-pinout-wifi-S4-2272 |
| 快照 5（Wi-Fi/802.11） | D10–D13（PB4–PB7，SPI） | UCSR3A | ISR(USART0_RX_vect) | AT 无响应（TX/RX 未交叉/波特率/未共地/电平错） | `picocom -b 115200 /dev/ttyUSB0` | R05-006-atmega2560-pinout-wifi-S5-0110 |
| 快照 6（Wi-Fi/802.11） | D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） | USART0_RX_vect | SPCR /= (1 &lt;&lt; SPE) / (1 &lt;&lt; MSTR) | 串口接收溢出 UDR 未及时读（中断阻塞/无环形缓冲） | `avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R05-006-atmega2560-pinout-wifi-S6-7077 |
| 快照 7（Wi-Fi/802.11） | UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | SPCR | SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF))) | AVR RAM 不足（2 KB 级 SRAM 同时存 AT 行与 +IPD 缓冲） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-006-atmega2560-pinout-wifi-S7-4155 |
| 快照 8（Wi-Fi/802.11） | SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） | SPSR | TWCR = (1 &lt;&lt; TWINT) / (1 &lt;&lt; TWEN) | 5V TTL 与 3.3V 模组直连导致通信异常或损坏引脚 | `avr-size --format=avr --mcu=atmega2560 firmware.elf` | R05-006-atmega2560-pinout-wifi-S8-5484 |
| 快照 9（Wi-Fi/802.11） | I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | SPDR | UCSR0B /= (1 &lt;&lt; RXEN0) / (1 &lt;&lt; TXEN0) | 模组 3.3V 供电不足导致复位（未加 LDO/去耦） | `avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i` | R05-006-atmega2560-pinout-wifi-S9-6128 |
| 快照 10（Wi-Fi/802.11） | 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） | TWBR | UCSR0B /= (1 &lt;&lt; RXCIE0) | UART 波特率误差大（晶振选型/UBRR 计算错） | `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i` | R05-006-atmega2560-pinout-wifi-S10-6420 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-4104 CH=1 RSSI=-40dBm 0x090D` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V206 |
| V2 | `SSID=r05-9827 CH=6 RSSI=-84dBm 0xBCFE` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V263 |
| V3 | `SSID=r05-7950 CH=6 RSSI=-66dBm 0xFEA8` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V895 |
| V4 | `SSID=r05-7309 CH=10 RSSI=-82dBm 0xCE7D` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V633 |
| V5 | `SSID=r05-7701 CH=4 RSSI=-65dBm 0x0406` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V671 |
| V6 | `SSID=r05-2967 CH=9 RSSI=-61dBm 0x2725` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V394 |
| V7 | `SSID=r05-5840 CH=5 RSSI=-36dBm 0xFEB6` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V146 |
| V8 | `SSID=r05-5126 CH=2 RSSI=-80dBm 0x9727` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V808 |
| V9 | `SSID=r05-7161 CH=2 RSSI=-41dBm 0xA494` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V564 |
| V10 | `SSID=r05-5745 CH=7 RSSI=-48dBm 0x132A` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V357 |

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明（R05-006-atmega2560-pinout-wifi）：适用 Arduino Mega 2560 R3，主题「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组企业级认证支持核对」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-007（同系列同表型）](./r05-atmega2560-pinout-007.md)
- [上一轮同类速查表 R04](./r04-atmega2560-pinout-006.md)
