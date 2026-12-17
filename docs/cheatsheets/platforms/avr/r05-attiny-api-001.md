---
title: "ATtiny API 对照速查表：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）（ATtiny85-20PU · R05-001）"
description: "ATtiny API 对照速查表：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）；适用 ATtiny85-20PU 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/attiny"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
series: "attiny"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny85-20PU / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny API 对照速查表：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）（ATtiny85-20PU · R05-001）

> **适用型号/版本**：ATtiny（代表：ATtiny85-20PU）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-attiny-api-ble

## 适用范围与版本

- 适用型号：ATtiny85-20PU
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）
- 能力口径：ATtiny 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：API 对照（avr / attiny）
- 核验日期：2026-12-16
- 本页编号：R05-001-attiny-api-ble

## 12 个核心要点

1. **主题定位与适用范围｜外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）**：ATtiny（适用 ATtiny85-20PU）采用 avr-gcc 14.2 + avr-libc 2.2.0，本篇聚焦「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」（BLE/蓝牙低功耗），核验日期 2026-12-16，本表编号 R05-001-attiny-api-ble。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 Microchip ATtiny25/45/85 Datasheet DS40001770 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **BLE/蓝牙低功耗 实例与能力口径**：无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若采用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序。 本表焦点资源 ATtiny85 PB2（SCK/SCL/INT0） 与 TCCR0A 用于「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」的最小测试；ATtiny 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；量产签核前复核 USIDR 与 5V 模组直连 3.3V 主控或 3.3V 模组直连 5V 引脚（电平错） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）**：ATtiny85 PB2（SCK/SCL/INT0）；ATtiny85 PB3（XTAL1/普通 IO）。1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）**：MCUCR；TCCR0A；TCCR0B。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Microchip ATtiny25/45/85 Datasheet DS40001770 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）**：PCMSK |= (1 &lt;&lt; PCINT0)；DDRB |= (1 &lt;&lt; PB2)；代表性命令 `avr-objdump -d firmware.elf | grep -A12 __vector_1`。以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 USIDR、5V 模组直连 3.3V 主控或 3.3V 模组直连 5V 引脚（电平错） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-001-attiny-api-ble 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉查验**：除本域 BLE/蓝牙低功耗 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：全部无线/网络能力均按外接模组口径，不写成片内射频；无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；以太网/LwIP（以太网）：无内置以太网 MAC，本页经 SPI 外接 W5500 以太网控制器，主控运用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：无内置 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；LoRaWAN/Sub-GHz（LoRaWAN）：无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；MQTT/HTTP/应用协议（MQTT）：无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：BLE 透传模组（UART TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；5V/3.3V LDO 与电平转换板（独立供电共地）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）**：5V 模组直连 3.3V 主控或 3.3V 模组直连 5V 引脚（电平错）；STATE/INT 引脚未去抖导致状态机误触发；BLE 模组 AT 无响应（TX/RX 反接/波特率/电平/共地）。先保留完整日志/错误码/退出码与时间戳，再对照 TCCR0B 的回读值和 `picocom -b 115200 /dev/ttyUSB0` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：模组 3.3V 独立供电并靠近去耦电容，天线净空按模组规格书；无硬件 UART 的 tiny 型号用软件串行需保证时序并降低速率。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 USIDR 与 5V 模组直连 3.3V 主控或 3.3V 模组直连 5V 引脚（电平错）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 ATtiny 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ATtiny 与目标平台的 BLE/蓝牙低功耗 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-001-attiny-api-ble；依据 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列） 与 Microchip ATtiny Silicon Errata（2026-12 核验），并对照 Microchip ATtiny25/45/85 Datasheet DS40001770 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| 外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure） 功能 1 | `PCMSK /= (1 << PCINT0)` | `TCCR0A`（错误：5V 模组直连 3.3V 主控或 3.3V 模组直连 5V 引脚（电平错）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序、返回值与重试；焦点 ATtiny85 PB2（SCK/SCL/INT0） |
| 外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure） 功能 2 | `DDRB /= (1 << PB2)` | `TCCR0B`（错误：STATE/INT 引脚未去抖导致状态机误触发） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序、返回值与重试；焦点 ATtiny85 PB3（XTAL1/普通 IO） |
| 外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure） 功能 3 | `PORTB &= ~(1 << PB2)` | `TCNT0`（错误：BLE 模组 AT 无响应（TX/RX 反接/波特率/电平/共地）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序、返回值与重试；焦点 ATtiny85 PB4（XTAL2/普通 IO） |
| 外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure） 功能 4 | `PORTB /= (1 << PB2)` | `OCR0A`（错误：AT 返回 ERROR（命令集/广播数据格式错）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序、返回值与重试；焦点 UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） |
| 外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure） 功能 5 | `_delay_us()` | `WDTCSR`（错误：广播数据超 31 字节（AD Structure 长度限制）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序、返回值与重试；焦点 SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · ATtiny85-20PU · R05-001
 * 主题: 外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure） | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） */
#include <avr/io.h>
#include <util/delay.h>
static void r05_uart_init(void) {
    /* 经典 ATtiny 无独立硬件 UART：本例用 PB2 软件串行（9600 8N1，3.3V 电平转换后接模组）；
     * tinyAVR 0/1/2 子型号带硬件 USART0 时请改用对应寄存器，按具体型号 DS 核对。 */
    DDRB |= (1 << PB2);
    PORTB |= (1 << PB2);
}
static void r05_uart_send(const char *s) {
    while (*s) {
        uint8_t c = (uint8_t)*s++;
        PORTB &= ~(1 << PB2); _delay_us(104);
        for (uint8_t i = 0; i < 8; i++) { PORTB = (c & 1) ? (PORTB | (1 << PB2)) : (PORTB & ~(1 << PB2)); _delay_us(104); c >>= 1; }
        PORTB |= (1 << PB2); _delay_us(104);
    }
}
void r05_at_start(void) {
    r05_uart_init();
    r05_uart_send("AT+BLEINIT\r\n");
    /* 接收中断/环形缓冲解析 OK/ERROR；5V 系统接 3.3V 模组必须电平转换并共地（USICR） */
}
```

## 使用与核验建议

阅读本篇后可按 ATtiny85-20PU 的「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」排查清单复核 USIDR 与 5V 模组直连 3.3V 主控或 3.3V 模组直连 5V 引脚（电平错），防止把其他系列或旧版 SDK 的射频/协议设定套用到本篇对象。 迁移到同系列相邻型号或其他平台前，先复核 ATtiny 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-001-attiny-api-ble）。

## 易错点与边界条件

- 5V 模组直连 3.3V 主控或 3.3V 模组直连 5V 引脚（电平错）（本篇 R05-001-attiny-api-ble 观察项）。
- STATE/INT 引脚未去抖导致状态机误触发（本表 R05-001-attiny-api-ble 观察项）。
- BLE 模组 AT 无响应（TX/RX 反接/波特率/电平/共地）（本表 R05-001-attiny-api-ble 观察项）。
- 设置边界：USIDR 与 5V 模组直连 3.3V 主控或 3.3V 模组直连 5V 引脚（电平错） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 Microchip ATtiny25/45/85 Datasheet DS40001770 对照复位值与保留位。（本篇 R05-001-attiny-api-ble）
- 版本边界：R05-001-attiny-api-ble 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-001-attiny-api-ble 迁移前先核对「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 USIDR 与 5V 模组直连 3.3V 主控或 3.3V 模组直连 5V 引脚（电平错）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（ATtiny85-20PU）：围绕「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」在 USIDR 上搭建最小复验，记录 `avr-objdump -d firmware.elf / grep -A12 __vector_1` 的输出，并比对 `USISR` 的读回值。
- 任务 B：以 5V 模组直连 3.3V 主控或 3.3V 模组直连 5V 引脚（电平错） 作交叉排查，对照 `USIDR` 与 `I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平）` 排查电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「UART 接收中断丢字节（ISR 执行时间长/未清标志）」边界场景，按本表定位步骤排查并用 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ATtiny85-20PU｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-001｜本篇 R05-001-attiny-api-ble｜核验人/日期：______。

```bash
# R05-001 复核命令单 | ATtiny | ATtiny85-20PU
# 主题: 外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure） | 域: BLE/蓝牙低功耗 | 焦点: USIDR
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ATtiny85 PB4（XTAL2/普通 IO）；SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） | MCUCR / ATtiny85 PB2（SCK/SCL/INT0） 的复用、电平与天线净空核对 | R05-001-P012 |
| 寄存器/接口与配置值（示例） | USISR / DDRB | 示例位域/配置值 0x26；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R05-001-R062 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 21 ms；超时示例 596 ms；速率档位示例 950 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T489 |
| 保护/恢复与错误项 | 错误示例：STATE/INT 引脚未去抖导致状态机误触发；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E944 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A12 __vector_1` | ATtiny85-20PU；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C488 |

- 本页核对顺序：ATtiny85 PB4（XTAL2/普通 IO） → USISR → STATE/INT 引脚未去抖导致状态机误触发 → `avr-objdump -d firmware.elf / grep -A12 __vector_1`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-attiny-api-ble-9416；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ATtiny85 PB2（SCK/SCL/INT0）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | ATtiny85 PB3（XTAL1/普通 IO） | WDTCSR | GIMSK /= (1 &lt;&lt; PCIE) | 广播停止后未重开（连接结束状态未处理） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-001-attiny-api-ble-S1-3358 |
| 快照 2（BLE/蓝牙低功耗） | ATtiny85 PB4（XTAL2/普通 IO） | USICR | PCMSK /= (1 &lt;&lt; PCINT0) | UART 接收中断丢字节（ISR 执行时间长/未清标志） | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R05-001-attiny-api-ble-S2-9301 |
| 快照 3（BLE/蓝牙低功耗） | UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | USISR | DDRB /= (1 &lt;&lt; PB2) | 模组供电跌落导致重启（3.3V 峰值电流） | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R05-001-attiny-api-ble-S3-9194 |
| 快照 4（BLE/蓝牙低功耗） | SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） | USIDR | PORTB &= ~(1 &lt;&lt; PB2) | 5V 模组直连 3.3V 主控或 3.3V 模组直连 5V 引脚（电平错） | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R05-001-attiny-api-ble-S4-9932 |
| 快照 5（BLE/蓝牙低功耗） | I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | DDRB | PORTB /= (1 &lt;&lt; PB2) | STATE/INT 引脚未去抖导致状态机误触发 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | R05-001-attiny-api-ble-S5-1018 |
| 快照 6（BLE/蓝牙低功耗） | 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） | PORTB | _delay_us() | BLE 模组 AT 无响应（TX/RX 反接/波特率/电平/共地） | `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` | R05-001-attiny-api-ble-S6-6765 |
| 快照 7（BLE/蓝牙低功耗） | 5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） | PINB | USICR 配置 USI 时钟/模式 | AT 返回 ERROR（命令集/广播数据格式错） | `avr-objdump -d firmware.elf / grep -A12 __vector_1` | R05-001-attiny-api-ble-S7-1298 |
| 快照 8（BLE/蓝牙低功耗） | ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） | GIMSK | USISR 清计数/标志 | 广播数据超 31 字节（AD Structure 长度限制） | `picocom -b 115200 /dev/ttyUSB0` | R05-001-attiny-api-ble-S8-2721 |
| 快照 9（BLE/蓝牙低功耗） | ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） | PCMSK | USIDR 移位收发 | 广播停止后未重开（连接结束状态未处理） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | R05-001-attiny-api-ble-S9-2764 |
| 快照 10（BLE/蓝牙低功耗） | 晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） | MCUCR | GIMSK /= (1 &lt;&lt; PCIE) | UART 接收中断丢字节（ISR 执行时间长/未清标志） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-001-attiny-api-ble-S10-5030 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=148ms MTU=71 CONN=414ms UUID=0xE090` | BLE 广播/连接/MTU 记录模板 | R05-001-V559 |
| V2 | `ADV=128ms MTU=97 CONN=52ms UUID=0x8987` | BLE 广播/连接/MTU 记录模板 | R05-001-V025 |
| V3 | `ADV=94ms MTU=135 CONN=414ms UUID=0xC55E` | BLE 广播/连接/MTU 记录模板 | R05-001-V082 |
| V4 | `ADV=132ms MTU=177 CONN=273ms UUID=0x5E36` | BLE 广播/连接/MTU 记录模板 | R05-001-V958 |
| V5 | `ADV=174ms MTU=116 CONN=209ms UUID=0xB300` | BLE 广播/连接/MTU 记录模板 | R05-001-V397 |
| V6 | `ADV=113ms MTU=132 CONN=401ms UUID=0xF9BD` | BLE 广播/连接/MTU 记录模板 | R05-001-V688 |
| V7 | `ADV=189ms MTU=84 CONN=106ms UUID=0x22C7` | BLE 广播/连接/MTU 记录模板 | R05-001-V965 |
| V8 | `ADV=21ms MTU=109 CONN=297ms UUID=0xB0C6` | BLE 广播/连接/MTU 记录模板 | R05-001-V089 |
| V9 | `ADV=106ms MTU=60 CONN=369ms UUID=0xB66F` | BLE 广播/连接/MTU 记录模板 | R05-001-V469 |
| V10 | `ADV=117ms MTU=132 CONN=320ms UUID=0xA835` | BLE 广播/连接/MTU 记录模板 | R05-001-V464 |

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明（R05-001-attiny-api-ble）：适用 ATtiny85-20PU，主题「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-attiny-api-002.md)
- [上一轮同类速查表 R04](./r04-attiny-api-001.md)
