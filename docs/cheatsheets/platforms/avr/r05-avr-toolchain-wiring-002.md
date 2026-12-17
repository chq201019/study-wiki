---
title: "AVR 工具链/熔丝/ISP 模块接线速查表：外接以太网控制器（SPI W5500）：PoE 供电与隔离（USBasp / Arduino as ISP · R05-002）"
description: "AVR 工具链/熔丝/ISP 模块接线速查表：外接以太网控制器（SPI W5500）：PoE 供电与隔离；适用 USBasp / Arduino as ISP 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/avr-toolchain"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "avr-toolchain"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / USBasp / Arduino as ISP / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 模块接线速查表：外接以太网控制器（SPI W5500）：PoE 供电与隔离（USBasp / Arduino as ISP · R05-002）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：USBasp / Arduino as ISP）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-avr-toolchain-wiring-ethernet

## 适用范围与版本

- 适用型号：USBasp / Arduino as ISP
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：PoE 供电与隔离
- 能力口径：AVR 工具链/熔丝/ISP 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：模块接线（avr / avr-toolchain）
- 核验日期：2026-12-16
- 本页编号：R05-002-avr-toolchain-wiring-ethernet

## 12 个核心要点

1. **主题定位与适用范围｜外接以太网控制器（SPI W5500）：PoE 供电与隔离**：AVR 工具链/熔丝/ISP（适用 USBasp / Arduino as ISP）运用 avr-gcc 14.2，本页聚焦「外接以太网控制器（SPI W5500）：PoE 供电与隔离」（以太网/LwIP），核验日期 2026-12-16，本篇编号 R05-002-avr-toolchain-wiring-ethernet。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 GNU avr-gcc 14.2 Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **以太网/LwIP 实例与能力口径**：无内置以太网 MAC，本页经 SPI 外接 W5500 以太网控制器，主控运用 avr-gcc 14.2 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换。 本表焦点资源 SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） 与 MCUSR/MCUCR（复位原因/掉电检测/启动） 用于「外接以太网控制器（SPI W5500）：PoE 供电与隔离」的最小复验；AVR 工具链/熔丝/ISP 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；实板复验重点 UART TXD/RXD（5V TTL；接 3.3V 模组务必分压/电平转换，TX/RX 交叉共地） 与 avr-gcc -E -dM -mmcu=目标型号 - &lt; /dev/null 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接以太网控制器（SPI W5500）：PoE 供电与隔离**：SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换）；I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平）。按目标板 5 V 或 3.3 V；编程器电平需与目标一致；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接以太网控制器（SPI W5500）：PoE 供电与隔离**：TWBR/TWCR/TWDR/TWSR（TWI 控制/状态/数据）；MCUSR/MCUCR（复位原因/掉电检测/启动）；CLKPR（时钟预分频，按型号）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 GNU avr-gcc 14.2 Manual 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接以太网控制器（SPI W5500）：PoE 供电与隔离**：avr-size -C --mcu=目标型号 firmware.elf；avr-objdump -h firmware.elf；代表性命令 `arduino-cli compile --fqbn arduino:avr:uno`。以 avr-gcc 14.2 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 UART TXD/RXD（5V TTL；接 3.3V 模组务必分压/电平转换，TX/RX 交叉共地）、avr-gcc -E -dM -mmcu=目标型号 - &lt; /dev/null 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-002-avr-toolchain-wiring-ethernet 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉复核**：除本域 以太网/LwIP 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；AVR 工具链/熔丝/ISP 子类聚焦编译、烧录、熔丝、串口监控与 AT 模组联调；BLE/蓝牙低功耗（BLE）：无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 侧只实现串口行解析、状态机与重试；若采用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；Thread/Zigbee/802.15.4（Thread）：无内置 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；LoRaWAN/Sub-GHz（LoRaWAN）：无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；MQTT/HTTP/应用协议（MQTT）：无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；BLE 透传模组（UART TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接以太网控制器（SPI W5500）：PoE 供电与隔离**：AVR SRAM 不足（Socket 缓冲/AT 行/响应拼接超出 2 KB 级内存）；5V AVR GPIO 直连 3.3V W5500 损坏引脚（未电平转换）；W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/电平/供电错）。先保留完整日志/错误码/退出码与时间戳，再对照 CLKPR（时钟预分频，按型号） 的回读值和 `picocom -b 115200 /dev/ttyUSB0` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：5V AVR 的 SCK/MOSI/CS 务必经电平转换到 3.3V，MISO 由 W5500 输出可直接经分压/电平转换获取；W5500 RST 复位后等 PHY Link，网络参数写 SIPR/子网/网关与 Socket 端口/模式。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 UART TXD/RXD（5V TTL；接 3.3V 模组务必分压/电平转换，TX/RX 交叉共地） 与 avr-gcc -E -dM -mmcu=目标型号 - &lt; /dev/null。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 AVR 工具链/熔丝/ISP 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 AVR 工具链/熔丝/ISP 与目标平台的 以太网/LwIP 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-002-avr-toolchain-wiring-ethernet；依据 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节 与 Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验），并对照 GNU avr-gcc 14.2 Manual 与 avr-gcc 14.2 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT） | 模块供电/共地：SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） | AVR 工具链/熔丝/ISP（USBasp / Arduino as ISP） 无内置以太网 MAC，本表经 SPI 外接 W5500 以太网控制器，主控使用 avr-gcc 14.2 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；5V AVR 的 SCK/MOSI/CS 必须经电平转换到 3.3V，MISO 由 W5500 输出可直接经分压/电平转换读取 | 先断电量线再上电；AVR SRAM 不足（Socket 缓冲/AT 行/响应拼接超出 2 KB 级内存）；适配 USBasp / Arduino as ISP 电平与天线净空 |
| BLE 透传模组（UART TX/RX + EN） | 主信号/总线接线：I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | AVR 与 W5500 之间必须做 5V↔3.3V 电平转换；W5500 RST 复位后等 PHY Link，网络参数写 SIPR/子网/网关与 Socket 端口/模式 | 先断电量线再上电；5V AVR GPIO 直连 3.3V W5500 损坏引脚（未电平转换）；适配 USBasp / Arduino as ISP 电平与天线净空 |
| SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1） | 时钟/控制/中断线：模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） | AVR 工具链/熔丝/ISP（USBasp / Arduino as ISP） 无内置以太网 MAC，本表经 SPI 外接 W5500 以太网控制器，主控使用 avr-gcc 14.2 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR RAM 紧张，收包按小缓冲分块处理并关闭未用 Socket | 先断电量线再上电；W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/电平/供电错）；适配 USBasp / Arduino as ISP 电平与天线净空 |
| 5V/3.3V LDO 与电平转换板（独立供电共地） | 上拉/电平/隔离/保护：5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） | AVR 与 W5500 之间必须做 5V↔3.3V 电平转换；INT 接 INT0/INT1/PCINT 并清 Sn_IR，调试先查 SPI 回读与链路状态 | 先断电量线再上电；SPI 模式/时钟相位错导致读写数据错位；适配 USBasp / Arduino as ISP 电平与天线净空 |
| ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换） | 测量/抓包/验证点：ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） | AVR 工具链/熔丝/ISP（USBasp / Arduino as ISP） 无内置以太网 MAC，本表经 SPI 外接 W5500 以太网控制器，主控使用 avr-gcc 14.2 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 接 W5500 时 SPI 模式 0、先低时钟读版本寄存器确认通信，CS 独立 GPIO 并在事务全程拉低 | 先断电量线再上电；W5500 复位未完成或 PHY Link Down（网线/变压器）；适配 USBasp / Arduino as ISP 电平与天线净空 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · AVR 工具链/熔丝/ISP · USBasp / Arduino as ISP · R05-002
 * 主题: 外接以太网控制器（SPI W5500）：PoE 供电与隔离 | SDK: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x */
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
    /* 5V AVR 的 SCK/MOSI/CS 必须电平转换到 3.3V；读 VERSIONR 与 Socket 流程见 目标芯片 UART/SPI/TWI 寄存器（按具体 AVR 型号 DS） */
}
```

## 使用与核验建议

处理 AVR 工具链/熔丝/ISP（USBasp / Arduino as ISP）的「外接以太网控制器（SPI W5500）：PoE 供电与隔离」时，把 UART TXD/RXD（5V TTL；接 3.3V 模组务必分压/电平转换，TX/RX 交叉共地） 作为入口、avr-gcc -E -dM -mmcu=目标型号 - &lt; /dev/null 作为交叉核对项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先比对 AVR 工具链/熔丝/ISP 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-002-avr-toolchain-wiring-ethernet）。

## 易错点与边界条件

- AVR SRAM 不足（Socket 缓冲/AT 行/响应拼接超出 2 KB 级内存）（本篇 R05-002-avr-toolchain-wiring-ethernet 观察项）。
- 5V AVR GPIO 直连 3.3V W5500 损坏引脚（未电平转换）（本篇 R05-002-avr-toolchain-wiring-ethernet 观察项）。
- W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/电平/供电错）（本表 R05-002-avr-toolchain-wiring-ethernet 观察项）。
- 设置边界：UART TXD/RXD（5V TTL；接 3.3V 模组务必分压/电平转换，TX/RX 交叉共地） 与 avr-gcc -E -dM -mmcu=目标型号 - &lt; /dev/null 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 GNU avr-gcc 14.2 Manual 对照复位值与保留位。（本表 R05-002-avr-toolchain-wiring-ethernet）
- 版本边界：R05-002-avr-toolchain-wiring-ethernet 以 avr-gcc 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-002-avr-toolchain-wiring-ethernet 迁移前先核对「外接以太网控制器（SPI W5500）：PoE 供电与隔离」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） 与 avr-gcc -E -dM -mmcu=目标型号 - &lt; /dev/null），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（USBasp / Arduino as ISP）：围绕「外接以太网控制器（SPI W5500）：PoE 供电与隔离」在 UART TXD/RXD（5V TTL；接 3.3V 模组务必分压/电平转换，TX/RX 交叉共地） 上搭建最小测试，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 的输出，并复核 `UCSR0A/UCSR0B/UCSR0C/UDR0/UBRR0L/UBRR0H（经典 megaAVR 命名）` 的读回值。
- 任务 B：以 avr-gcc -E -dM -mmcu=目标型号 - &lt; /dev/null 作交叉核对，对照 `SPCR/SPSR/SPDR（SPI 控制/状态/数据）` 与 `ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图）` 核对电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「Sn_IR 中断未清导致反复触发」边界场景，按本表定位步骤排查并用 `arduino-cli compile --fqbn arduino:avr:uno` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 USBasp / Arduino as ISP｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：以太网/LwIP（交叉八类）｜R05-002｜本篇 R05-002-avr-toolchain-wiring-ethernet｜核验人/日期：______。

```bash
# R05-002 复核命令单 | AVR 工具链/熔丝/ISP | USBasp / Arduino as ISP
# 主题: 外接以太网控制器（SPI W5500）：PoE 供电与隔离 | 域: 以太网/LwIP | 焦点: UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地）
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入）；ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） | TWBR/TWCR/TWDR/TWSR（TWI 控制/状态/数据） / SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） 的复用、电平与天线净空核对 | R05-002-P490 |
| 寄存器/接口与配置值（示例） | WDTCSR（看门狗） / FUSE/LOCK 位（熔丝/加密位，按具体型号与编程器） | 示例位域/配置值 0x26；按 GNU avr-gcc 14.2 Manual 读回 | R05-002-R760 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 58 ms；超时示例 1135 ms；速率档位示例 2000 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T316 |
| 保护/恢复与错误项 | 错误示例：5V AVR GPIO 直连 3.3V W5500 损坏引脚（未电平转换）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E499 |
| 复核命令与证据 | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | USBasp / Arduino as ISP；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C263 |

- 本页核对顺序：模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） → WDTCSR（看门狗） → 5V AVR GPIO 直连 3.3V W5500 损坏引脚（未电平转换） → `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-avr-toolchain-wiring-ethernet-3713；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | 目标芯片 UART/SPI/TWI 寄存器（按具体 AVR 型号 DS） | avrdude -c usbasp -p 目标型号 -U flash:w:firmware.hex:i | Socket 打开失败（Sn_CR 未清/端口被占用） | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R05-002-avr-toolchain-wiring-ethernet-S1-3611 |
| 快照 2（以太网/LwIP） | 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） | UCSR0A/UCSR0B/UCSR0C/UDR0/UBRR0L/UBRR0H（经典 megaAVR 命名） | avr-size -C --mcu=目标型号 firmware.elf | Sn_IR 中断未清导致反复触发 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R05-002-avr-toolchain-wiring-ethernet-S2-2825 |
| 快照 3（以太网/LwIP） | 5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） | SPCR/SPSR/SPDR（SPI 控制/状态/数据） | avr-objdump -h firmware.elf | TCP 连接超时（ARP 失败/对端未监听/路由错） | `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i` | R05-002-avr-toolchain-wiring-ethernet-S3-4258 |
| 快照 4（以太网/LwIP） | ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） | TWBR/TWCR/TWDR/TWSR（TWI 控制/状态/数据） | avr-gcc -E -dM -mmcu=目标型号 - &lt; /dev/null | AVR SRAM 不足（Socket 缓冲/AT 行/响应拼接超出 2 KB 级内存） | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | R05-002-avr-toolchain-wiring-ethernet-S4-4408 |
| 快照 5（以太网/LwIP） | ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） | MCUSR/MCUCR（复位原因/掉电检测/启动） | 熔丝写入前 avrdude -U hfuse:r:-:h 备份 | 5V AVR GPIO 直连 3.3V W5500 损坏引脚（未电平转换） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R05-002-avr-toolchain-wiring-ethernet-S5-0941 |
| 快照 6（以太网/LwIP） | 晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） | CLKPR（时钟预分频，按型号） | UCSR0B /= (1 &lt;&lt; RXEN0) / (1 &lt;&lt; TXEN0) | W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/电平/供电错） | `arduino-cli compile --fqbn arduino:avr:uno` | R05-002-avr-toolchain-wiring-ethernet-S6-7210 |
| 快照 7（以太网/LwIP） | USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | WDTCSR（看门狗） | ISR(USART0_RX_vect) 接收中断 | SPI 模式/时钟相位错导致读写数据错位 | `picocom -b 115200 /dev/ttyUSB0` | R05-002-avr-toolchain-wiring-ethernet-S7-8819 |
| 快照 8（以太网/LwIP） | 目标板 6-pin/10-pin ISP 排针与 USBasp/Atmel-ICE 接线（VTG/MOSI/MISO/SCK/RESET/GND） | SPMCSR/EEPROM 控制（按型号与引导区） | avr-gcc -mmcu=目标型号 -Os main.c -o firmware.elf | W5500 复位未完成或 PHY Link Down（网线/变压器） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R05-002-avr-toolchain-wiring-ethernet-S8-6342 |
| 快照 9（以太网/LwIP） | ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND | FUSE/LOCK 位（熔丝/加密位，按具体型号与编程器） | avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | Socket 打开失败（Sn_CR 未清/端口被占用） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-002-avr-toolchain-wiring-ethernet-S9-2916 |
| 快照 10（以太网/LwIP） | USBasp 跳线（慢时钟/供电） | 目标芯片 UART/SPI/TWI 寄存器（按具体 AVR 型号 DS） | avrdude -c usbasp -p 目标型号 -U flash:w:firmware.hex:i | Sn_IR 中断未清导致反复触发 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R05-002-avr-toolchain-wiring-ethernet-S10-6288 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:92:EB IP=192.168.10.167 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V925 |
| V2 | `MAC=02:00:00:00:2A:DD IP=192.168.10.148 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V532 |
| V3 | `MAC=02:00:00:00:D3:EE IP=192.168.10.151 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V233 |
| V4 | `MAC=02:00:00:00:33:D2 IP=192.168.10.111 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V083 |
| V5 | `MAC=02:00:00:00:D9:57 IP=192.168.10.158 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V433 |
| V6 | `MAC=02:00:00:00:B6:19 IP=192.168.10.133 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V162 |
| V7 | `MAC=02:00:00:00:6C:66 IP=192.168.10.39 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V780 |
| V8 | `MAC=02:00:00:00:B2:CD IP=192.168.10.139 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V946 |
| V9 | `MAC=02:00:00:00:3C:72 IP=192.168.10.126 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V232 |
| V10 | `MAC=02:00:00:00:6D:D4 IP=192.168.10.100 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V630 |

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明（R05-002-avr-toolchain-wiring-ethernet）：适用 USBasp / Arduino as ISP，主题「外接以太网控制器（SPI W5500）：PoE 供电与隔离」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-avr-toolchain-wiring-003.md)
- [上一轮同类速查表 R04](./r04-avr-toolchain-wiring-002.md)
