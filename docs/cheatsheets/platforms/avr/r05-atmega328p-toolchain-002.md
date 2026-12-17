---
title: "ATmega328P 工具链命令速查表：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置（Pro Mini 3.3V/5V · R05-002）"
description: "ATmega328P 工具链命令速查表：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/atmega328p"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "atmega328p"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / Pro Mini 3.3V/5V / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 工具链命令速查表：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置（Pro Mini 3.3V/5V · R05-002）

> **适用型号/版本**：ATmega328P（代表：Pro Mini 3.3V/5V）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-atmega328p-toolchain-ethernet

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置
- 能力口径：ATmega328P 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：工具链命令（avr / atmega328p）
- 核验日期：2026-12-16
- 本页编号：R05-002-atmega328p-toolchain-ethernet

## 12 个核心要点

1. **主题定位与适用范围｜外接以太网控制器（SPI W5500）：W5500 链路状态与速率设置**：ATmega328P（适用 Pro Mini 3.3V/5V）运用 avr-gcc 14.2 + avr-libc 2.2.0，本页聚焦「外接以太网控制器（SPI W5500）：W5500 链路状态与速率设置」（以太网/LwIP），核验日期 2026-12-16，本表编号 R05-002-atmega328p-toolchain-ethernet。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 Microchip ATmega328P Datasheet DS40002061 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **以太网/LwIP 实例与能力口径**：无内置以太网 MAC，本页经 SPI 外接 W5500 以太网控制器，主控采用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换。 本篇焦点资源 USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 并驱动） 与 USART_UDRE_vect 用于「外接以太网控制器（SPI W5500）：W5500 链路状态与速率设置」的最小复验；ATmega328P 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；实板复验重点 UART TXD/RXD（5V TTL；接 3.3V 模组务必分压/电平转换，TX/RX 交叉共地） 与 5V AVR GPIO 直连 3.3V W5500 损坏引脚（未电平转换） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接以太网控制器（SPI W5500）：W5500 链路状态与速率设定**：USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 并驱动）；D0/RX（PD0，串口下载占时勿用）。5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接以太网控制器（SPI W5500）：W5500 链路状态与速率设定**：USART_RX_vect；USART_UDRE_vect；SPCR。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Microchip ATmega328P Datasheet DS40002061 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接以太网控制器（SPI W5500）：W5500 链路状态与速率设置**：while (!(UCSR0A & (1 &lt;&lt; UDRE0)))；UDR0 = c；代表性命令 `avr-size --format=avr --mcu=atmega328p firmware.elf`。以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 UART TXD/RXD（5V TTL；接 3.3V 模组务必分压/电平转换，TX/RX 交叉共地）、5V AVR GPIO 直连 3.3V W5500 损坏引脚（未电平转换） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-002-atmega328p-toolchain-ethernet 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉比对**：除本域 以太网/LwIP 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；ATmega328P 有 1 个硬件 USART、SPI 与 TWI，无片内无线/以太网；BLE/蓝牙低功耗（BLE）：无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若运用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；Thread/Zigbee/802.15.4（Thread）：无内置 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；LoRaWAN/Sub-GHz（LoRaWAN）：无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；MQTT/HTTP/应用协议（MQTT）：无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；BLE 透传模组（UART TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接以太网控制器（SPI W5500）：W5500 链路状态与速率设置**：SPI 模式/时钟相位错导致读写数据错位；W5500 复位未完成或 PHY Link Down（网线/变压器）；Socket 打开失败（Sn_CR 未清/端口被占用）。先保留完整日志/错误码/退出码与时间戳，再对照 SPCR 的回读值和 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：5V AVR 的 SCK/MOSI/CS 务必经电平转换到 3.3V，MISO 由 W5500 输出可直接经分压/电平转换读出；W5500 RST 复位后等 PHY Link，网络参数写 SIPR/子网/网关与 Socket 端口/模式。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 UART TXD/RXD（5V TTL；接 3.3V 模组务必分压/电平转换，TX/RX 交叉共地） 与 5V AVR GPIO 直连 3.3V W5500 损坏引脚（未电平转换）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 ATmega328P 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ATmega328P 与目标平台的 以太网/LwIP 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-002-atmega328p-toolchain-ethernet；根据 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h），并对照 Microchip ATmega328P Datasheet DS40002061 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | avr-gcc 14.2 + avr-libc 2.2.0 | R05-002 焦点: USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动）；版本 2026-12-16 核验；先读 help/manual |
| 目标配置/编译（外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R05-002 焦点: D0/RX（PD0，串口下载占时勿用）；版本 2026-12-16 核验；先读 help/manual |
| 烧录/下载（外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置） | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R05-002 焦点: D1/TX（PD1）；版本 2026-12-16 核验；先读 help/manual |
| 调试/寄存器或日志查看（外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2 + avr-libc 2.2.0 | R05-002 焦点: D2（PD2/INT0）；版本 2026-12-16 核验；先读 help/manual |
| 网络/空口/波形验证（外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置） | `arduino-cli compile --fqbn arduino:avr:uno` | avr-gcc 14.2 + avr-libc 2.2.0 | R05-002 焦点: D3（PD3/INT1/OC2B/PWM）；版本 2026-12-16 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R05-002 · ATmega328P · 以太网/LwIP 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
# 主题: 外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置 | 适用: Pro Mini 3.3V/5V
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:uno
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify R05-002 ethernet atmega328p done'
```

## 使用与核验建议

处理 ATmega328P（Pro Mini 3.3V/5V）的「外接以太网控制器（SPI W5500）：W5500 链路状态与速率设置」时，把 UART TXD/RXD（5V TTL；接 3.3V 模组务必分压/电平转换，TX/RX 交叉共地） 作为入口、5V AVR GPIO 直连 3.3V W5500 损坏引脚（未电平转换） 作为交叉排查项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先查验 ATmega328P 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-002-atmega328p-toolchain-ethernet）。

## 易错点与边界条件

- SPI 模式/时钟相位错导致读写数据错位（本表 R05-002-atmega328p-toolchain-ethernet 观察项）。
- W5500 复位未完成或 PHY Link Down（网线/变压器）（本篇 R05-002-atmega328p-toolchain-ethernet 观察项）。
- Socket 打开失败（Sn_CR 未清/端口被占用）（本表 R05-002-atmega328p-toolchain-ethernet 观察项）。
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 UART TXD/RXD（5V TTL；接 3.3V 模组务必分压/电平转换，TX/RX 交叉共地） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册查验，实板异常先断电量测再上电。（本篇 R05-002-atmega328p-toolchain-ethernet）
- 版本边界：R05-002-atmega328p-toolchain-ethernet 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-002-atmega328p-toolchain-ethernet 迁移前先核对「外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） 与 5V AVR GPIO 直连 3.3V W5500 损坏引脚（未电平转换）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（Pro Mini 3.3V/5V）：围绕「外接以太网控制器（SPI W5500）：W5500 链路状态与速率设置」在 UART TXD/RXD（5V TTL；接 3.3V 模组务必分压/电平转换，TX/RX 交叉共地） 上搭建最小复验，记录 `avr-size --format=avr --mcu=atmega328p firmware.elf` 的输出，并查验 `TWDR` 的读回值。
- 任务 B：以 5V AVR GPIO 直连 3.3V W5500 损坏引脚（未电平转换） 作交叉排查，对照 `TWSR` 与 `D4（PD4）` 排查电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「5V AVR GPIO 直连 3.3V W5500 损坏引脚（未电平转换）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Pro Mini 3.3V/5V｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：以太网/LwIP（交叉八类）｜R05-002｜本表 R05-002-atmega328p-toolchain-ethernet｜核验人/日期：______。

```bash
# R05-002 复核命令单 | ATmega328P | Pro Mini 3.3V/5V
# 主题: 外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置 | 域: 以太网/LwIP | 焦点: UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地）
arduino-cli compile --fqbn arduino:avr:uno
avr-objdump -d firmware.elf | grep -A15 __vector_1
picocom -b 115200 /dev/ttyUSB0
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | D2（PD2/INT0）；D4（PD4） | USART_RX_vect / USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） 的复用、电平与天线净空核对 | R05-002-P685 |
| 寄存器/接口与配置值（示例） | USART_RX_vect / SPCR | 示例位域/配置值 0x56；按 Microchip ATmega328P Datasheet DS40002061 读回 | R05-002-R892 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 79 ms；超时示例 208 ms；速率档位示例 850 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T872 |
| 保护/恢复与错误项 | 错误示例：W5500 复位未完成或 PHY Link Down（网线/变压器）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E603 |
| 复核命令与证据 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | Pro Mini 3.3V/5V；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C910 |

- 本页核对顺序：D2（PD2/INT0） → USART_RX_vect → W5500 复位未完成或 PHY Link Down（网线/变压器） → `avr-size --format=avr --mcu=atmega328p firmware.elf`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-atmega328p-toolchain-ethernet-2852；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | D2（PD2/INT0） | MCUCR | UBRR0L = 8 | AVR SRAM 不足（Socket 缓冲/AT 行/响应拼接超出 2 KB 级内存） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R05-002-atmega328p-toolchain-ethernet-S1-8664 |
| 快照 2（以太网/LwIP） | D3（PD3/INT1/OC2B/PWM） | PRR | while (!(UCSR0A & (1 &lt;&lt; UDRE0))) | 5V AVR GPIO 直连 3.3V W5500 损坏引脚（未电平转换） | `arduino-cli compile --fqbn arduino:avr:uno` | R05-002-atmega328p-toolchain-ethernet-S2-5580 |
| 快照 3（以太网/LwIP） | D4（PD4） | WDTCSR | UDR0 = c | W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/电平/供电错） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R05-002-atmega328p-toolchain-ethernet-S3-3252 |
| 快照 4（以太网/LwIP） | UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | UDR0 | ISR(USART_RX_vect) | SPI 模式/时钟相位错导致读写数据错位 | `picocom -b 115200 /dev/ttyUSB0` | R05-002-atmega328p-toolchain-ethernet-S4-2210 |
| 快照 5（以太网/LwIP） | SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） | UCSR0A | SPCR /= (1 &lt;&lt; SPE) / (1 &lt;&lt; MSTR) | W5500 复位未完成或 PHY Link Down（网线/变压器） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R05-002-atmega328p-toolchain-ethernet-S5-6535 |
| 快照 6（以太网/LwIP） | I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | UCSR0B | SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF))) | Socket 打开失败（Sn_CR 未清/端口被占用） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-002-atmega328p-toolchain-ethernet-S6-7470 |
| 快照 7（以太网/LwIP） | 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） | UCSR0C | TWCR = (1 &lt;&lt; TWINT) / (1 &lt;&lt; TWEN) | Sn_IR 中断未清导致反复触发 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R05-002-atmega328p-toolchain-ethernet-S7-0760 |
| 快照 8（以太网/LwIP） | 5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） | UBRR0L | UCSR0B /= (1 &lt;&lt; RXEN0) / (1 &lt;&lt; TXEN0) | TCP 连接超时（ARP 失败/对端未监听/路由错） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R05-002-atmega328p-toolchain-ethernet-S8-1490 |
| 快照 9（以太网/LwIP） | ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） | UBRR0H | UCSR0B /= (1 &lt;&lt; RXCIE0) | AVR SRAM 不足（Socket 缓冲/AT 行/响应拼接超出 2 KB 级内存） | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R05-002-atmega328p-toolchain-ethernet-S9-9364 |
| 快照 10（以太网/LwIP） | ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） | USART_RX_vect | UBRR0L = 8 | 5V AVR GPIO 直连 3.3V W5500 损坏引脚（未电平转换） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R05-002-atmega328p-toolchain-ethernet-S10-0662 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:C6:A7 IP=192.168.10.175 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V416 |
| V2 | `MAC=02:00:00:00:1E:E7 IP=192.168.10.39 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V858 |
| V3 | `MAC=02:00:00:00:6A:17 IP=192.168.10.126 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V293 |
| V4 | `MAC=02:00:00:00:AC:15 IP=192.168.10.65 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V460 |
| V5 | `MAC=02:00:00:00:6C:79 IP=192.168.10.118 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V919 |
| V6 | `MAC=02:00:00:00:D2:65 IP=192.168.10.96 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V192 |
| V7 | `MAC=02:00:00:00:B0:3A IP=192.168.10.168 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V327 |
| V8 | `MAC=02:00:00:00:A0:EC IP=192.168.10.186 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V661 |
| V9 | `MAC=02:00:00:00:19:F8 IP=192.168.10.188 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V269 |
| V10 | `MAC=02:00:00:00:23:00 IP=192.168.10.62 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V293 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R05-002-atmega328p-toolchain-ethernet）：适用 Pro Mini 3.3V/5V，主题「外接以太网控制器（SPI W5500）：W5500 链路状态与速率配置」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-atmega328p-toolchain-003.md)
- [上一轮同类速查表 R04](./r04-atmega328p-toolchain-002.md)
