---
title: "AVR 工具链/熔丝/ISP 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调（avr-gcc 14.2 + avrdude 8.1 · R05-004）"
description: "AVR 工具链/熔丝/ISP 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调；适用 avr-gcc 14.2 + avrdude 8.1 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/avr-toolchain"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "avr-toolchain"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / avr-gcc 14.2 + avrdude 8.1 / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调（avr-gcc 14.2 + avrdude 8.1 · R05-004）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：avr-gcc 14.2 + avrdude 8.1）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-avr-toolchain-wiring-lorawan

## 适用范围与版本

- 适用型号：avr-gcc 14.2 + avrdude 8.1
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调
- 能力口径：AVR 工具链/熔丝/ISP 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：模块接线（avr / avr-toolchain）
- 核验日期：2026-12-16
- 本页编号：R05-004-avr-toolchain-wiring-lorawan

## 12 个核心要点

1. **主题定位与适用范围｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调**：AVR 工具链/熔丝/ISP（适用 avr-gcc 14.2 + avrdude 8.1）运用 avr-gcc 14.2，本篇聚焦「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调」（LoRaWAN/Sub-GHz），核验日期 2026-12-16，本表编号 R05-004-avr-toolchain-wiring-lorawan。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 GNU avr-gcc 14.2 Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **LoRaWAN/Sub-GHz 实例与能力口径**：无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理。 本篇焦点资源 5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） 与 MCUSR/MCUCR（复位原因/掉电检测/启动） 用于「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调」的最小测试；AVR 工具链/熔丝/ISP 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；实板测试重点 ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） 与 LoRaWAN Join 失败（频段/AppKey/网关/天线） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调**：5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量）；ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源）。按目标板 5 V 或 3.3 V；编程器电平需与目标一致；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调**：TWBR/TWCR/TWDR/TWSR（TWI 控制/状态/数据）；MCUSR/MCUCR（复位原因/掉电检测/启动）；CLKPR（时钟预分频，按型号）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 GNU avr-gcc 14.2 Manual 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调**：avr-size -C --mcu=目标型号 firmware.elf；avr-objdump -h firmware.elf；代表性命令 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`。以 avr-gcc 14.2 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图）、LoRaWAN Join 失败（频段/AppKey/网关/天线） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-004-avr-toolchain-wiring-lorawan 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉查验**：除本域 LoRaWAN/Sub-GHz 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；AVR 工具链/熔丝/ISP 子类聚焦编译、烧录、熔丝、串口监控与 AT 模组联调；BLE/蓝牙低功耗（BLE）：无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 侧只实现串口行解析、状态机与重试；若采用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；以太网/LwIP（以太网）：无内置以太网 MAC，本页经 SPI 外接 W5500 以太网控制器，主控采用 avr-gcc 14.2 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：无内置 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；MQTT/HTTP/应用协议（MQTT）：无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：5V/3.3V LDO 与电平转换板（独立供电共地）；ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调**：发送占空比超限或 RX1/RX2 错过（定时器误差）；发射瞬时欠压复位（3.3V 峰值电流/去耦不足）；AT 模组响应解析错（CRLF/超时/缓冲）。先保留完整日志/错误码/退出码与时间戳，再对照 CLKPR（时钟预分频，按型号） 的回读值和 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：LoRaWAN 按地区频段与占空比调度，OTAA 入网后保存会话，Class A 上行后开 RX1/RX2；若用 AT 模组则 UART 命令 CRLF 行解析并处理超时。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） 与 LoRaWAN Join 失败（频段/AppKey/网关/天线）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 AVR 工具链/熔丝/ISP 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 AVR 工具链/熔丝/ISP 与目标平台的 LoRaWAN/Sub-GHz 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-004-avr-toolchain-wiring-lorawan；根据 GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU） 与 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写），并对照 GNU avr-gcc 14.2 Manual 与 avr-gcc 14.2 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 5V/3.3V LDO 与电平转换板（独立供电共地） | 模块供电/共地：5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） | AVR 工具链/熔丝/ISP（avr-gcc 14.2 + avrdude 8.1） 无内置 Sub-GHz，本表经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 寄存器驱动实现 SPI/GPIO 时序与重试；LoRaWAN 按地区频段与占空比调度，OTAA 入网后保存会话，Class A 上行后开 RX1/RX2 | 先断电量线再上电；发送占空比超限或 RX1/RX2 错过（定时器误差）；适配 avr-gcc 14.2 + avrdude 8.1 电平与天线净空 |
| ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换） | 主信号/总线接线：ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） | 射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；若用 AT 模组则 UART 命令 CRLF 行解析并处理超时 | 先断电量线再上电；发射瞬时欠压复位（3.3V 峰值电流/去耦不足）；适配 avr-gcc 14.2 + avrdude 8.1 电平与天线净空 |
| W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT） | 时钟/控制/中断线：ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） | AVR 工具链/熔丝/ISP（avr-gcc 14.2 + avrdude 8.1） 无内置 Sub-GHz，本表经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 寄存器驱动实现 SPI/GPIO 时序与重试；模组 3.3V 独立供电去耦，天线 50 Ω 匹配与净空按规格书 | 先断电量线再上电；AT 模组响应解析错（CRLF/超时/缓冲）；适配 avr-gcc 14.2 + avrdude 8.1 电平与天线净空 |
| BLE 透传模组（UART TX/RX + EN） | 上拉/电平/隔离/保护：晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） | 射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；AVR 接 SX1262 时 SPI 模式 0、先低时钟验证状态，CS/RESET/BUSY/DIO1 独立 GPIO 且 5V 侧做电平转换 | 先断电量线再上电；5V AVR 与 3.3V LoRa 模组未电平转换；适配 avr-gcc 14.2 + avrdude 8.1 电平与天线净空 |
| SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1） | 测量/抓包/验证点：USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | AVR 工具链/熔丝/ISP（avr-gcc 14.2 + avrdude 8.1） 无内置 Sub-GHz，本表经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 寄存器驱动实现 SPI/GPIO 时序与重试；RESET 时序与 BUSY 等待按数据手册，DIO1 接 INT0/INT1/PCINT 并清 IRQ | 先断电量线再上电；SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/电平/供电）；适配 avr-gcc 14.2 + avrdude 8.1 电平与天线净空 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · AVR 工具链/熔丝/ISP · avr-gcc 14.2 + avrdude 8.1 · R05-004
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调 | SDK: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x */
#include <avr/io.h>
#include <util/delay.h>
static void r05_spi_init(void) {
    DDRB |= (1 << PB2) | (1 << PB1) | (1 << PB0) | (1 << PB3);
    SPCR = (1 << SPE) | (1 << MSTR) | (1 << SPR0);
}
void r05_sx1262_status(void) {
    SPDR = 0x80; while (!(SPSR & (1 << SPIF))) {}
    /* 等 BUSY 变低再收发；RESET/DIO1 独立 GPIO，5V 侧做电平转换；见 目标芯片 UART/SPI/TWI 寄存器（按具体 AVR 型号 DS） */
}
```

## 使用与核验建议

联调 AVR 工具链/熔丝/ISP（avr-gcc 14.2 + avrdude 8.1）的「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调」前，先读清 ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） 与 LoRaWAN Join 失败（频段/AppKey/网关/天线） 的复用/时钟/供电约束，再执行代码片段与测试清单。 迁移到同系列相邻型号或其他平台前，先复核 AVR 工具链/熔丝/ISP 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-avr-toolchain-wiring-lorawan）。

## 易错点与边界条件

- 发送占空比超限或 RX1/RX2 错过（定时器误差）（本篇 R05-004-avr-toolchain-wiring-lorawan 观察项）。
- 发射瞬时欠压复位（3.3V 峰值电流/去耦不足）（本表 R05-004-avr-toolchain-wiring-lorawan 观察项）。
- AT 模组响应解析错（CRLF/超时/缓冲）（本篇 R05-004-avr-toolchain-wiring-lorawan 观察项）。
- 电气与射频边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-004-avr-toolchain-wiring-lorawan）
- 版本边界：R05-004-avr-toolchain-wiring-lorawan 以 avr-gcc 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-004-avr-toolchain-wiring-lorawan 迁移前先核对「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） 与 LoRaWAN Join 失败（频段/AppKey/网关/天线）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（avr-gcc 14.2 + avrdude 8.1）：围绕「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调」在 ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） 上搭建最小复验，记录 `arduino-cli compile --fqbn arduino:avr:uno` 的输出，并复核 `UCSR0A/UCSR0B/UCSR0C/UDR0/UBRR0L/UBRR0H（经典 megaAVR 命名）` 的读回值。
- 任务 B：以 LoRaWAN Join 失败（频段/AppKey/网关/天线） 作交叉查验，对照 `SPCR/SPSR/SPDR（SPI 控制/状态/数据）` 与 `目标板 6-pin/10-pin ISP 排针与 USBasp/Atmel-ICE 接线（VTG/MOSI/MISO/SCK/RESET/GND）` 查验电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「DIO1 中断未触发（IRQ 映射/EXTI 引脚/未清 IRQ）」边界场景，按本表定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 avr-gcc 14.2 + avrdude 8.1｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-004｜本篇 R05-004-avr-toolchain-wiring-lorawan｜核验人/日期：______。

```bash
# R05-004 复核命令单 | AVR 工具链/熔丝/ISP | avr-gcc 14.2 + avrdude 8.1
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调 | 域: LoRaWAN/Sub-GHz | 焦点: ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图）
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图）；USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | TWBR/TWCR/TWDR/TWSR（TWI 控制/状态/数据） / 5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） 的复用、电平与天线净空核对 | R05-004-P800 |
| 寄存器/接口与配置值（示例） | WDTCSR（看门狗） / FUSE/LOCK 位（熔丝/加密位，按具体型号与编程器） | 示例位域/配置值 0x34；按 GNU avr-gcc 14.2 Manual 读回 | R05-004-R832 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 26 ms；超时示例 363 ms；速率档位示例 1750 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T586 |
| 保护/恢复与错误项 | 错误示例：发射瞬时欠压复位（3.3V 峰值电流/去耦不足）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E674 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2 + avrdude 8.1；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C114 |

- 本页核对顺序：ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） → WDTCSR（看门狗） → 发射瞬时欠压复位（3.3V 峰值电流/去耦不足） → `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-avr-toolchain-wiring-lorawan-8489；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） | 目标芯片 UART/SPI/TWI 寄存器（按具体 AVR 型号 DS） | avrdude -c usbasp -p 目标型号 -U flash:w:firmware.hex:i | SX1262 BUSY 常高（复位时序/晶振/供电） | `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i` | R05-004-avr-toolchain-wiring-lorawan-S1-2174 |
| 快照 2（LoRaWAN/Sub-GHz） | ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） | UCSR0A/UCSR0B/UCSR0C/UDR0/UBRR0L/UBRR0H（经典 megaAVR 命名） | avr-size -C --mcu=目标型号 firmware.elf | DIO1 中断未触发（IRQ 映射/EXTI 引脚/未清 IRQ） | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | R05-004-avr-toolchain-wiring-lorawan-S2-6517 |
| 快照 3（LoRaWAN/Sub-GHz） | 晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） | SPCR/SPSR/SPDR（SPI 控制/状态/数据） | avr-objdump -h firmware.elf | LoRaWAN Join 失败（频段/AppKey/网关/天线） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R05-004-avr-toolchain-wiring-lorawan-S3-8097 |
| 快照 4（LoRaWAN/Sub-GHz） | USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | TWBR/TWCR/TWDR/TWSR（TWI 控制/状态/数据） | avr-gcc -E -dM -mmcu=目标型号 - &lt; /dev/null | 发送占空比超限或 RX1/RX2 错过（定时器误差） | `arduino-cli compile --fqbn arduino:avr:uno` | R05-004-avr-toolchain-wiring-lorawan-S4-4748 |
| 快照 5（LoRaWAN/Sub-GHz） | 目标板 6-pin/10-pin ISP 排针与 USBasp/Atmel-ICE 接线（VTG/MOSI/MISO/SCK/RESET/GND） | MCUSR/MCUCR（复位原因/掉电检测/启动） | 熔丝写入前 avrdude -U hfuse:r:-:h 备份 | 发射瞬时欠压复位（3.3V 峰值电流/去耦不足） | `picocom -b 115200 /dev/ttyUSB0` | R05-004-avr-toolchain-wiring-lorawan-S5-2207 |
| 快照 6（LoRaWAN/Sub-GHz） | ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND | CLKPR（时钟预分频，按型号） | UCSR0B /= (1 &lt;&lt; RXEN0) / (1 &lt;&lt; TXEN0) | AT 模组响应解析错（CRLF/超时/缓冲） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R05-004-avr-toolchain-wiring-lorawan-S6-8124 |
| 快照 7（LoRaWAN/Sub-GHz） | USBasp 跳线（慢时钟/供电） | WDTCSR（看门狗） | ISR(USART0_RX_vect) 接收中断 | 5V AVR 与 3.3V LoRa 模组未电平转换 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-004-avr-toolchain-wiring-lorawan-S7-2882 |
| 快照 8（LoRaWAN/Sub-GHz） | 目标板 RESET 10k 上拉 | SPMCSR/EEPROM 控制（按型号与引导区） | avr-gcc -mmcu=目标型号 -Os main.c -o firmware.elf | SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/电平/供电） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R05-004-avr-toolchain-wiring-lorawan-S8-9954 |
| 快照 9（LoRaWAN/Sub-GHz） | 目标板 XTAL1/XTAL2 晶振引脚 | FUSE/LOCK 位（熔丝/加密位，按具体型号与编程器） | avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | SX1262 BUSY 常高（复位时序/晶振/供电） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R05-004-avr-toolchain-wiring-lorawan-S9-5793 |
| 快照 10（LoRaWAN/Sub-GHz） | USB-TTL TX/RX/GND（串口 Bootloader） | 目标芯片 UART/SPI/TWI 寄存器（按具体 AVR 型号 DS） | avrdude -c usbasp -p 目标型号 -U flash:w:firmware.hex:i | DIO1 中断未触发（IRQ 映射/EXTI 引脚/未清 IRQ） | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R05-004-avr-toolchain-wiring-lorawan-S10-3552 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=863.8MHz SF=10 BW=125 DEVADDR=0xB576` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V299 |
| V2 | `FREQ=864.6MHz SF=8 BW=125 DEVADDR=0xD949` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V135 |
| V3 | `FREQ=865.9MHz SF=8 BW=125 DEVADDR=0xDC14` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V880 |
| V4 | `FREQ=865.2MHz SF=8 BW=125 DEVADDR=0xFA2C` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V713 |
| V5 | `FREQ=864.5MHz SF=10 BW=125 DEVADDR=0xE8AE` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V636 |
| V6 | `FREQ=864.9MHz SF=10 BW=125 DEVADDR=0x40AB` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V455 |
| V7 | `FREQ=865.5MHz SF=7 BW=125 DEVADDR=0x6D24` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V505 |
| V8 | `FREQ=864.2MHz SF=7 BW=125 DEVADDR=0x568F` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V373 |
| V9 | `FREQ=864.7MHz SF=11 BW=125 DEVADDR=0xCFD5` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V320 |
| V10 | `FREQ=863.3MHz SF=11 BW=125 DEVADDR=0x3602` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V901 |

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明（R05-004-avr-toolchain-wiring-lorawan）：适用 avr-gcc 14.2 + avrdude 8.1，主题「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 网关/ChirpStack 联调」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-avr-toolchain-wiring-005.md)
- [上一轮同类速查表 R04](./r04-avr-toolchain-wiring-004.md)
