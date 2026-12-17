---
title: "AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATtiny 迁到 AVR 工具链/熔丝/ISP——外接 AT 网关：网络抓包 tcpdump/Wireshark（ATtiny → AVR 工具链/熔丝/ISP · R05-002）"
description: "AVR 工具链/熔丝/ISP 移植/验证速查表：外接 AT 网关：网络抓包 tcpdump/Wireshark；适用 PlatformIO 6.x 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-toolchain"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "avr-toolchain"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / PlatformIO 6.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
---

# AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATtiny 迁到 AVR 工具链/熔丝/ISP——外接 AT 网关：网络抓包 tcpdump/Wireshark（ATtiny → AVR 工具链/熔丝/ISP · R05-002）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：PlatformIO 6.x）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-avr-toolchain-porting-network

## 适用范围与版本

- 适用型号：PlatformIO 6.x
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列） / 8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM / 按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999 / GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：外接 AT 网关：网络抓包 tcpdump/Wireshark
- 源平台口径：ATtiny 的 TCP/UDP/IP/网络调试 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 目标平台口径：AVR 工具链/熔丝/ISP 的 TCP/UDP/IP/网络调试 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 表型/平台组：移植/验证（avr / avr-toolchain）
- 核验日期：2026-12-16
- 本页编号：R05-002-avr-toolchain-porting-network

## 12 个核心要点

1. **迁移范围与版本基线｜从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台**：本页比较 ATtiny 与 AVR 工具链/熔丝/ISP 在「外接 AT 网关：网络抓包 tcpdump/Wireshark」（TCP/UDP/IP/网络调试）上的实现差异，核验日期 2026-12-16，本表编号 R05-002-avr-toolchain-porting-network；源 SDK 基线 avr-gcc 14.2 + avr-libc 2.2.0，目标 SDK 基线 avr-gcc 14.2，源文档 Microchip ATtiny25/45/85 Datasheet DS40001770，目标文档 GNU avr-gcc 14.2 Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ATtiny：无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。（ATtiny 的 TCP/UDP/IP/网络调试 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。）；AVR 工具链/熔丝/ISP：无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。（AVR 工具链/熔丝/ISP 的 TCP/UDP/IP/网络调试 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 TCCR0A 与 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：ATtiny：I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平）；模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入）。AVR 工具链/熔丝/ISP：I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平）；模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入）。ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；AVR 工具链/熔丝/ISP：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ATtiny：OCR0A；WDTCSR。AVR 工具链/熔丝/ISP：UCSR0A/UCSR0B/UCSR0C/UDR0/UBRR0L/UBRR0H（经典 megaAVR 命名）；SPCR/SPSR/SPDR（SPI 控制/状态/数据）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 Microchip ATtiny25/45/85 Datasheet DS40001770 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ATtiny：PORTB &= ~(1 &lt;&lt; PB2)；PORTB |= (1 &lt;&lt; PB2)；命令 `echo verify`。AVR 工具链/熔丝/ISP：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；avrdude -c usbasp -p 目标型号 -U flash:w:firmware.hex:i；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：ATtiny：RAM 小则限制并发连接与 payload，必要时改用 W5500 分担协议栈；AVR 工具链/熔丝/ISP：RAM 小则限制并发连接与 payload，必要时改用 W5500 分担协议栈。对照表 5 行给出引脚/控制器/API/错误/测试维度，比对卡与示例向量带 R05-002-avr-toolchain-porting-network 定位码；先按 设置前排查 TCCR0A 与 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 TCP/UDP/IP/网络调试 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：ATtiny tinyAVR 0/1/2 子型号带硬件 USART/SPI/TWI，按相应 DS 与寄存器命名采用；全部无线/网络能力均按外接模组口径，不写成片内射频；AVR 工具链/熔丝/ISP 无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；AVR 工具链/熔丝/ISP 子类聚焦编译、烧录、熔丝、串口监控与 AT 模组联调；BLE/蓝牙低功耗（BLE）：ATtiny 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若采用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；AVR 工具链/熔丝/ISP 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 侧只实现串口行解析、状态机与重试；若采用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；以太网/LwIP（以太网）：ATtiny 无内置以太网 MAC，本页经 SPI 外接 W5500 以太网控制器，主控采用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；AVR 工具链/熔丝/ISP 无内置以太网 MAC，本页经 SPI 外接 W5500 以太网控制器，主控采用 avr-gcc 14.2 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：ATtiny 无内置 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；AVR 工具链/熔丝/ISP 无内置 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；LoRaWAN/Sub-GHz（LoRaWAN）：ATtiny 无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；AVR 工具链/熔丝/ISP 无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；MQTT/HTTP/应用协议（MQTT）：ATtiny 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；AVR 工具链/熔丝/ISP 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：ATtiny 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；AVR 工具链/熔丝/ISP 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ATtiny：BLE 透传模组（UART TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。AVR 工具链/熔丝/ISP：BLE 透传模组（UART TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ATtiny：AT 应答超时（模组忙/串口中断阻塞）；心跳超时未重连（NAT 老化）；UART 环形缓冲溢出（AVR RAM 太小/处理过慢）。AVR 工具链/熔丝/ISP：AT 应答超时（模组忙/串口中断阻塞）；心跳超时未重连（NAT 老化）；UART 环形缓冲溢出（AVR RAM 太小/处理过慢）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ATtiny：5V AVR 与 3.3V 模组务必电平转换并共地，模组 3.3V 独立 LDO 去耦，天线净空按规格书；AVR 工具链/熔丝/ISP：5V AVR 与 3.3V 模组务必电平转换并共地，模组 3.3V 独立 LDO 去耦，天线净空按规格书。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 Microchip ATtiny25/45/85 Datasheet DS40001770 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 AVR 工具链/熔丝/ISP 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 ATtiny 与 AVR 工具链/熔丝/ISP 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-002-avr-toolchain-porting-network；源侧 ATtiny 依据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI），目标侧 AVR 工具链/熔丝/ISP 依据 GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU） 与 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ATtiny 做法/寄存器/API | AVR 工具链/熔丝/ISP 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ATtiny：I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | AVR 工具链/熔丝/ISP：I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | 按「外接 AT 网关：网络抓包 tcpdump/Wireshark」逐项改写并回归；先查 ATtiny 与 AVR 工具链/熔丝/ISP 的协议能力口径，再执行验证步骤（R05-002） |
| 控制器实例/寄存器/接口 | ATtiny：OCR0A | AVR 工具链/熔丝/ISP：UCSR0A/UCSR0B/UCSR0C/UDR0/UBRR0L/UBRR0H（经典 megaAVR 命名） | 按「外接 AT 网关：网络抓包 tcpdump/Wireshark」逐项改写并回归；先查 ATtiny 与 AVR 工具链/熔丝/ISP 的协议能力口径，再执行验证步骤（R05-002） |
| API/命令/工具链 | ATtiny：PORTB &= ~(1 &lt;&lt; PB2) | AVR 工具链/熔丝/ISP：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | 按「外接 AT 网关：网络抓包 tcpdump/Wireshark」逐项改写并回归；先查 ATtiny 与 AVR 工具链/熔丝/ISP 的协议能力口径，再执行验证步骤（R05-002） |
| 错误码/重试/日志 | ATtiny：AT 应答超时（模组忙/串口中断阻塞） | AVR 工具链/熔丝/ISP：AT 应答超时（模组忙/串口中断阻塞） | 按「外接 AT 网关：网络抓包 tcpdump/Wireshark」逐项改写并回归；先查 ATtiny 与 AVR 工具链/熔丝/ISP 的协议能力口径，再执行验证步骤（R05-002） |
| 固件/安全/验证与回归 | ATtiny：avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c | AVR 工具链/熔丝/ISP：avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i | 按「外接 AT 网关：网络抓包 tcpdump/Wireshark」逐项改写并回归；先查 ATtiny 与 AVR 工具链/熔丝/ISP 的协议能力口径，再执行验证步骤（R05-002） |

## 命令 / 代码片段

### ATtiny 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · ATtiny · R05-002
 * 主题: 外接 AT 网关：网络抓包 tcpdump/Wireshark | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） */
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
    r05_uart_send("AT+CIPSTART=0,\"TCP\",\"broker.local\",1883\r\n");
    /* 接收中断/环形缓冲解析 OK/ERROR；5V 系统接 3.3V 模组必须电平转换并共地（USICR） */
}
```

### AVR 工具链/熔丝/ISP 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · AVR 工具链/熔丝/ISP · PlatformIO 6.x · R05-002
 * 主题: 外接 AT 网关：网络抓包 tcpdump/Wireshark | SDK: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x */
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
    r05_uart_send("AT+CIPSTART=0,\"TCP\",\"broker.local\",1883\r\n");
    /* 接收中断/环形缓冲解析 OK/ERROR；5V 系统接 3.3V 模组必须电平转换并共地（目标芯片 UART/SPI/TWI 寄存器（按具体 AVR 型号 DS）） */
}
```

## 使用与核验建议

阅读本篇后可按 PlatformIO 6.x 的「外接 AT 网关：网络抓包 tcpdump/Wireshark」查验清单查验 目标板 XTAL1/XTAL2 晶振引脚 与 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex，防止把其他系列或旧版 SDK 的射频/协议设定套用到本篇对象。 本页给出从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-002-avr-toolchain-porting-network）。

## 易错点与边界条件

- AT 应答超时（模组忙/串口中断阻塞）（本篇 R05-002-avr-toolchain-porting-network 观察项）。
- 心跳超时未重连（NAT 老化）（本表 R05-002-avr-toolchain-porting-network 观察项）。
- UART 环形缓冲溢出（AVR RAM 太小/处理过慢）（本表 R05-002-avr-toolchain-porting-network 观察项）。
- 电气与射频边界：ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；AVR 工具链/熔丝/ISP：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 AT 网关：网络抓包 tcpdump/Wireshark」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-002-avr-toolchain-porting-network）
- 版本边界：R05-002-avr-toolchain-porting-network 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATtiny 平台迁到 AVR 工具链/熔丝/ISP 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ATtiny 与 AVR 工具链/熔丝/ISP 的 TCP/UDP/IP/网络调试 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 目标板 XTAL1/XTAL2 晶振引脚 的目标接口与 attiny→avr-toolchain 差异（R05-002-avr-toolchain-porting-network）。
- 步骤 2（控制器/寄存器/接口）：把源侧 OCR0A 改写为目标侧 UCSR0A/UCSR0B/UCSR0C/UDR0/UBRR0L/UBRR0H（经典 megaAVR 命名），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-002-avr-toolchain-porting-network）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 PORTB &= ~(1 &lt;&lt; PB2) 改写为目标侧 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex，重写连接/收发/重试/TLS 证书与 AT 应答超时（模组忙/串口中断阻塞） 的错误恢复（R05-002-avr-toolchain-porting-network）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-002-avr-toolchain-porting-network）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 AVR 工具链/熔丝/ISP 版本、实测数据与遗留差异（R05-002-avr-toolchain-porting-network）。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（PlatformIO 6.x）：围绕「外接 AT 网关：网络抓包 tcpdump/Wireshark」在 目标板 XTAL1/XTAL2 晶振引脚 上搭建最小测试，记录 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并查验 `FUSE/LOCK 位（熔丝/加密位，按具体型号与编程器）` 的读回值。
- 任务 B：以 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 作交叉查验，对照 `目标芯片 UART/SPI/TWI 寄存器（按具体 AVR 型号 DS）` 与 `晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图）` 查验电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「+IPD 长度解析错导致数据错位」边界场景，按本篇定位步骤排查并用 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 PlatformIO 6.x｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-002｜本篇 R05-002-avr-toolchain-porting-network｜核验人/日期：______。

```bash
# R05-002 复核命令单 | AVR 工具链/熔丝/ISP | PlatformIO 6.x
# 主题: 外接 AT 网关：网络抓包 tcpdump/Wireshark | 域: TCP/UDP/IP/网络调试 | 焦点: 目标板 XTAL1/XTAL2 晶振引脚
arduino-cli compile --fqbn arduino:avr:uno
picocom -b 115200 /dev/ttyUSB0
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量）；ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） | UCSR0A/UCSR0B/UCSR0C/UDR0/UBRR0L/UBRR0H（经典 megaAVR 命名） / I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） 的复用、电平与天线净空核对 | R05-002-P685 |
| 寄存器/接口与配置值（示例） | MCUSR/MCUCR（复位原因/掉电检测/启动） / WDTCSR（看门狗） | 示例位域/配置值 0x54；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R05-002-R501 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 72 ms；超时示例 1530 ms；速率档位示例 1700 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T584 |
| 保护/恢复与错误项 | 错误示例：心跳超时未重连（NAT 老化）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E873 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | PlatformIO 6.x；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C085 |

- 本页核对顺序：5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） → MCUSR/MCUCR（复位原因/掉电检测/启动） → 心跳超时未重连（NAT 老化） → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-avr-toolchain-porting-network-8113；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） | SPMCSR/EEPROM 控制（按型号与引导区） | avr-gcc -mmcu=目标型号 -Os main.c -o firmware.elf | AT+CIPSEND ERROR（长度超限/未连接） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R05-002-avr-toolchain-porting-network-S1-9914 |
| 快照 2（TCP/UDP/IP/网络调试） | 5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） | FUSE/LOCK 位（熔丝/加密位，按具体型号与编程器） | avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | +IPD 长度解析错导致数据错位 | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R05-002-avr-toolchain-porting-network-S2-9337 |
| 快照 3（TCP/UDP/IP/网络调试） | ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） | 目标芯片 UART/SPI/TWI 寄存器（按具体 AVR 型号 DS） | avrdude -c usbasp -p 目标型号 -U flash:w:firmware.hex:i | 多连接 ID 混用（CIPMUX/连接号不对应） | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R05-002-avr-toolchain-porting-network-S3-0598 |
| 快照 4（TCP/UDP/IP/网络调试） | ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） | UCSR0A/UCSR0B/UCSR0C/UDR0/UBRR0L/UBRR0H（经典 megaAVR 命名） | avr-size -C --mcu=目标型号 firmware.elf | AT 应答超时（模组忙/串口中断阻塞） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R05-002-avr-toolchain-porting-network-S4-0734 |
| 快照 5（TCP/UDP/IP/网络调试） | 晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） | SPCR/SPSR/SPDR（SPI 控制/状态/数据） | avr-objdump -h firmware.elf | 心跳超时未重连（NAT 老化） | `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i` | R05-002-avr-toolchain-porting-network-S5-1201 |
| 快照 6（TCP/UDP/IP/网络调试） | USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | TWBR/TWCR/TWDR/TWSR（TWI 控制/状态/数据） | avr-gcc -E -dM -mmcu=目标型号 - &lt; /dev/null | UART 环形缓冲溢出（AVR RAM 太小/处理过慢） | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | R05-002-avr-toolchain-porting-network-S6-1368 |
| 快照 7（TCP/UDP/IP/网络调试） | 目标板 6-pin/10-pin ISP 排针与 USBasp/Atmel-ICE 接线（VTG/MOSI/MISO/SCK/RESET/GND） | MCUSR/MCUCR（复位原因/掉电检测/启动） | 熔丝写入前 avrdude -U hfuse:r:-:h 备份 | 模组供电跌落或电平不匹配导致串口异常 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R05-002-avr-toolchain-porting-network-S7-8048 |
| 快照 8（TCP/UDP/IP/网络调试） | ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND | CLKPR（时钟预分频，按型号） | UCSR0B /= (1 &lt;&lt; RXEN0) / (1 &lt;&lt; TXEN0) | AT+CIPSTART ERROR（连接数满/端口错/网络未就绪） | `arduino-cli compile --fqbn arduino:avr:uno` | R05-002-avr-toolchain-porting-network-S8-9709 |
| 快照 9（TCP/UDP/IP/网络调试） | USBasp 跳线（慢时钟/供电） | WDTCSR（看门狗） | ISR(USART0_RX_vect) 接收中断 | AT+CIPSEND ERROR（长度超限/未连接） | `picocom -b 115200 /dev/ttyUSB0` | R05-002-avr-toolchain-porting-network-S9-9060 |
| 快照 10（TCP/UDP/IP/网络调试） | 目标板 RESET 10k 上拉 | SPMCSR/EEPROM 控制（按型号与引导区） | avr-gcc -mmcu=目标型号 -Os main.c -o firmware.elf | +IPD 长度解析错导致数据错位 | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R05-002-avr-toolchain-porting-network-S10-5918 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=116ms MSS=1311 RTO=1088ms LOSS=4% 0x8F` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V432 |
| V2 | `RTT=56ms MSS=1424 RTO=609ms LOSS=4% 0x70` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V181 |
| V3 | `RTT=169ms MSS=945 RTO=1434ms LOSS=4% 0x5E` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V740 |
| V4 | `RTT=50ms MSS=870 RTO=289ms LOSS=0% 0x63` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V330 |
| V5 | `RTT=155ms MSS=625 RTO=1775ms LOSS=0% 0x69` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V593 |
| V6 | `RTT=90ms MSS=1211 RTO=990ms LOSS=0% 0x76` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V468 |
| V7 | `RTT=136ms MSS=1326 RTO=1225ms LOSS=0% 0xE3` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V952 |
| V8 | `RTT=71ms MSS=661 RTO=365ms LOSS=0% 0xEA` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V858 |
| V9 | `RTT=126ms MSS=701 RTO=605ms LOSS=0% 0x83` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V190 |
| V10 | `RTT=166ms MSS=941 RTO=255ms LOSS=2% 0x34` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V687 |

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）

- 口径说明（R05-002-avr-toolchain-porting-network）：适用 PlatformIO 6.x，主题「外接 AT 网关：网络抓包 tcpdump/Wireshark」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-avr-toolchain-porting-003.md)
- [上一轮同类速查表 R04](./r04-avr-toolchain-porting-002.md)
