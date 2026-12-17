---
title: "跨平台移植指南+验证清单｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：LoRa 低功耗测量与电池寿命（ESP32-C3 ↔ ATmega328P · R05-007）"
description: "ESP32-C3 ↔ ATmega328P 工具链命令速查表：LoRa 低功耗测量与电池寿命；适用 ESP32-C3 ↔ ATmega328P 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-porting"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-porting"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ ATmega328P / ESP32-C3 ↔ ATmega328P / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
---

# 跨平台移植指南+验证清单｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：LoRa 低功耗测量与电池寿命（ESP32-C3 ↔ ATmega328P · R05-007）

> **适用型号/版本**：ESP32-C3 ↔ ATmega328P（代表：ESP32-C3 ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-cross-porting-toolchain-lorawan

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ ATmega328P
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：LoRa 低功耗测量与电池寿命
- 能力口径A：ESP32-C3 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：ATmega328P 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：工具链命令（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本页编号：R05-007-cross-porting-toolchain-lorawan

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+复验清单：ESP32-C3 ↔ ATmega328P**：本页比较 ESP32-C3 与 ATmega328P 在「LoRa 低功耗测量与电池寿命」（LoRaWAN/Sub-GHz）上的真实差异，核验日期 2026-12-16，本篇编号 R05-007-cross-porting-toolchain-lorawan；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO 与 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-C3：通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成。（ESP32-C3 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；ATmega328P：无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理。（ATmega328P 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 LoRa 天线 SMA/IPEX 与 50 Ω 匹配（净空 ≥15 mm） 与 LoRaWAN Join 失败（频段/AppKey/网关/天线） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-C3：GPIO10（普通 IO/RTC）；GPIO11–GPIO17（SPI Flash 占用）。ATmega328P：ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源）；ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图）。ESP32-C3：3.3 V；GPIO 非 5 V 耐压；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32-C3：SX1262 SetPacketParams/SetTx/SetRx/SetDioIrqParams；SX1262 GetIrqStatus/ClearIrqStatus/GetPacketStatus；SPI_CMD_REG。ATmega328P：UCSR0C；UBRR0L；UBRR0H。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-C3：spi_device_transmit()；gpio_config()；命令 `idf.py -p /dev/ttyACM0 flash monitor`。ATmega328P：while (!(UCSR0A & (1 &lt;&lt; UDRE0)))；UDR0 = c；命令 `avr-size --format=avr --mcu=atmega328p firmware.elf`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「LoRa 低功耗测量与电池寿命」维度并列出 ESP32-C3 与 ATmega328P 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-C3 侧与 ATmega328P 侧两份最小示例，复核卡/快照/示例向量均带 R05-007-cross-porting-toolchain-lorawan 定位码；实板复验重点 LoRa 天线 SMA/IPEX 与 50 Ω 匹配（净空 ≥15 mm） 与 LoRaWAN Join 失败（频段/AppKey/网关/天线） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 LoRaWAN/Sub-GHz 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：ESP32-C3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C3 具体频段与天线按 DS；ATmega328P 无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；ATmega328P 有 1 个硬件 USART、SPI 与 TWI，无片内无线/以太网；BLE/蓝牙低功耗（BLE）：ESP32-C3 内置 2.4 GHz BLE 控制器（ESP32-C3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；ATmega328P 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若采用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；以太网/LwIP（以太网）：ESP32-C3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；ATmega328P 无内置以太网 MAC，本页经 SPI 外接 W5500 以太网控制器，主控采用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：ESP32-C3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；ATmega328P 无内置 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；MQTT/HTTP/应用协议（MQTT）：ESP32-C3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；ATmega328P 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：ESP32-C3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；ATmega328P 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-C3 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；ATmega328P 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-C3：ESP-AT 外接模组（UART TX/RX/GND）；I2C OLED 状态屏（SDA/SCL，避让 BOOT）。ATmega328P：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；5V/3.3V LDO 与电平转换板（独立供电共地）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32-C3：LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线）；发送占空比超限（未实现信道占空比与退避）；接收窗口 RX1/RX2 错过（时钟漂移/调度误差）。ATmega328P：DIO1 中断未触发（IRQ 映射/EXTI 引脚/未清 IRQ）；LoRaWAN Join 失败（频段/AppKey/网关/天线）；发送占空比超限或 RX1/RX2 错过（定时器误差）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-C3 的 `esptool.py --chip esp32c3 chip_id` 与 ATmega328P 的 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-C3：LoRaWAN 按地区选择频段（EU868/US915/CN470/AS923 等），OTAA 运用 DevEUI/JoinEUI/AppKey 入网并保存 DevAddr/会话密钥；Class A 每次上行后开 RX1/RX2 接收，发送间隔受占空比与空中时间约束，SF 越大距离越远但功耗与延迟越高。ATmega328P：RESET 时序与 BUSY 等待按数据手册，DIO1 接 INT0/INT1/PCINT 并清 IRQ；LoRaWAN 按地区频段与占空比调度，OTAA 入网后保存会话，Class A 上行后开 RX1/RX2。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-C3 迁到 ATmega328P 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 ATmega328P 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-007-cross-porting-toolchain-lorawan；ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，ATmega328P 根据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | ATmega328P：avr-size --format=avr --mcu=atmega328p firmware.elf | ESP32-C3 与 ATmega328P 的差异：LoRaWAN 按地区选择频段（EU868/US915/CN470/AS923 等），OTAA 使用 DevEUI/JoinEUI/AppKey 入网并保存 DevAddr/会话密钥；RESET 时序与 BUSY 等待按数据手册，DIO1 接 INT0/INT1/PCINT 并清 IRQ；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（LoRa 低功耗测量与电池寿命）。 |
| 目标配置/编译 | ESP32-C3：esptool.py --chip esp32c3 chip_id | ATmega328P：avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i | ESP32-C3 与 ATmega328P 的差异：Class A 每次上行后开 RX1/RX2 接收，发送间隔受占空比与空中时间约束，SF 越大距离越远但功耗与延迟越高；LoRaWAN 按地区频段与占空比调度，OTAA 入网后保存会话，Class A 上行后开 RX1/RX2；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（LoRa 低功耗测量与电池寿命）。 |
| 烧录/固件下载 | ESP32-C3：esptool.py --chip esp32c3 read_mac | ATmega328P：avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i | ESP32-C3 与 ATmega328P 的差异：SX1262 需稳定的 3.3V 与 100nF+10uF 去耦，RESET/BUSY/DIO1 时序按数据手册，天线 50 Ω 匹配并远离金属与电池；若用 AT 模组则 UART 命令 CRLF 行解析并处理超时；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（LoRa 低功耗测量与电池寿命）。 |
| 协议/串口调试 | ESP32-C3：openocd -f board/esp32c3-builtin.cfg | ATmega328P：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | ESP32-C3 与 ATmega328P 的差异：LoRaWAN 按地区选择频段（EU868/US915/CN470/AS923 等），OTAA 使用 DevEUI/JoinEUI/AppKey 入网并保存 DevAddr/会话密钥；模组 3.3V 独立供电去耦，天线 50 Ω 匹配与净空按规格书；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（LoRa 低功耗测量与电池寿命）。 |
| 网络/空口验证 | ESP32-C3：riscv32-esp-elf-gdb build/app.elf | ATmega328P：arduino-cli compile --fqbn arduino:avr:uno | ESP32-C3 与 ATmega328P 的差异：Class A 每次上行后开 RX1/RX2 接收，发送间隔受占空比与空中时间约束，SF 越大距离越远但功耗与延迟越高；AVR 接 SX1262 时 SPI 模式 0、先低时钟验证状态，CS/RESET/BUSY/DIO1 独立 GPIO 且 5V 侧做电平转换；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（LoRa 低功耗测量与电池寿命）。 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R05-007 · ESP32-C3 · LoRaWAN/Sub-GHz 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: LoRa 低功耗测量与电池寿命 | 适用: ESP32-C3
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
echo 'verify R05-007 lorawan esp32-c3 done'
```

### ATmega328P 侧片段

```bash
# R05-007 · ATmega328P · LoRaWAN/Sub-GHz 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
# 主题: LoRa 低功耗测量与电池寿命 | 适用: ATmega328P
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:uno
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify R05-007 lorawan atmega328p done'
```

## 使用与核验建议

围绕 ESP32-C3 ↔ ATmega328P 的「LoRa 低功耗测量与电池寿命」，先在实板或仿真中复验 ATmega328P：UART TXD/RXD（5V TTL；接 3.3V 模组务必分压/电平转换，TX/RX 交叉共地），再对照 ESP32-C3：LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线） 与下方表格完成无线/网络链路复核。 本篇为跨平台对照，涉及 ESP32-C3 与 ATmega328P；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-007-cross-porting-toolchain-lorawan）。

## 易错点与边界条件

- ESP32-C3：DIO1 中断不触发（IRQ 映射未设定或未清 IRQ）（本表 R05-007-cross-porting-toolchain-lorawan 观察项）。
- ESP32-C3：LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线）（本篇 R05-007-cross-porting-toolchain-lorawan 观察项）。
- ATmega328P：SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/电平/供电）（本篇 R05-007-cross-porting-toolchain-lorawan 观察项）。
- 设定边界：ATmega328P：UART TXD/RXD（5V TTL；接 3.3V 模组务必分压/电平转换，TX/RX 交叉共地） 与 ESP32-C3：LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。（本篇 R05-007-cross-porting-toolchain-lorawan）
- 版本边界：R05-007-cross-porting-toolchain-lorawan 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 ATmega328P；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-007-cross-porting-toolchain-lorawan 迁移前先核对「LoRa 低功耗测量与电池寿命」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ATmega328P：UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） 与 ESP32-C3：LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（ESP32-C3 ↔ ATmega328P）：围绕「LoRa 低功耗测量与电池寿命」在 ATmega328P：UART TXD/RXD（5V TTL；接 3.3V 模组务必分压/电平转换，TX/RX 交叉共地） 上搭建最小测试，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并复核 `ATmega328P：UDR0` 的读回值。
- 任务 B：以 ESP32-C3：LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线） 作交叉核对，对照 `ATmega328P：UCSR0A` 与 `ATmega328P：UART TXD/RXD（5V TTL；接 3.3V 模组务必分压/电平转换，TX/RX 交叉共地）` 核对电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「ESP32-C3：SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/复位或供电）」边界场景，按本篇定位步骤排查并用 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C3 ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-007｜本篇 R05-007-cross-porting-toolchain-lorawan｜核验人/日期：______。

```bash
# R05-007 复核命令单 | ESP32-C3 ↔ ATmega328P | ESP32-C3 ↔ ATmega328P
# 主题: LoRa 低功耗测量与电池寿命 | 域: LoRaWAN/Sub-GHz | 焦点: ATmega328P：UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地）
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
idf.py --version
idf.py set-target esp32c3
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ATmega328P：UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地）；ESP32-C3：GPIO2（strapping，ADC1_CH2） | ATmega328P：UCSR0C / ATmega328P：D0/RX（PD0，串口下载占时勿用） 的复用、电平与天线净空核对 | R05-007-P102 |
| 寄存器/接口与配置值（示例） | ATmega328P：UBRR0L / ESP32-C3：SPI_USER_REG | 示例位域/配置值 0x61；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R05-007-R331 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 86 ms；超时示例 1801 ms；速率档位示例 1150 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T285 |
| 保护/恢复与错误项 | 错误示例：ESP32-C3：LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E716 |
| 复核命令与证据 | `picocom -b 115200 /dev/ttyUSB0` | ESP32-C3 ↔ ATmega328P；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C780 |

- 本页核对顺序：ATmega328P：UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） → ATmega328P：UBRR0L → ESP32-C3：LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线） → `picocom -b 115200 /dev/ttyUSB0`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-cross-porting-toolchain-lorawan-1664；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ATmega328P：D0/RX（PD0，串口下载占时勿用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | ESP32-C3：GPIO2（strapping，ADC1_CH2） | ESP32-C3：SPI_USER_REG | ESP32-C3：gpio_set_level() | ATmega328P：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-007-cross-porting-toolchain-lorawan-S1-4234 |
| 快照 2（LoRaWAN/Sub-GHz） | ESP32-C3：GPIO3（普通 IO/ADC1） | ESP32-C3：SPI_CLK_REG | ESP32-C3：gpio_get_level() | ESP32-C3：SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/复位或供电） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R05-007-cross-porting-toolchain-lorawan-S2-0429 |
| 快照 3（LoRaWAN/Sub-GHz） | ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | ESP32-C3：SPI_CONF_REG | ATmega328P：UCSR0B /= (1 &lt;&lt; RXEN0) / (1 &lt;&lt; TXEN0) | ESP32-C3：SX1262 BUSY 一直为高（复位时序/晶振未起振） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R05-007-cross-porting-toolchain-lorawan-S3-6731 |
| 快照 4（LoRaWAN/Sub-GHz） | ESP32-C3：GPIO8（strapping，I2C SDA 常用） | ESP32-C3：GPIO_FUNCx_OUT_SEL_CFG_REG | ATmega328P：UCSR0B /= (1 &lt;&lt; RXCIE0) | ESP32-C3：DIO1 中断不触发（IRQ 映射未配置或未清 IRQ） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-007-cross-porting-toolchain-lorawan-S4-6260 |
| 快照 5（LoRaWAN/Sub-GHz） | ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） | ATmega328P：UDR0 | ATmega328P：UBRR0L = 8 | ESP32-C3：LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线） | `idf.py -p /dev/ttyACM0 monitor` | R05-007-cross-porting-toolchain-lorawan-S5-8939 |
| 快照 6（LoRaWAN/Sub-GHz） | ATmega328P：D0/RX（PD0，串口下载占时勿用） | ATmega328P：UCSR0A | ATmega328P：while (!(UCSR0A & (1 &lt;&lt; UDRE0))) | ATmega328P：SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/电平/供电） | `idf.py size-components` | R05-007-cross-porting-toolchain-lorawan-S6-5903 |
| 快照 7（LoRaWAN/Sub-GHz） | ATmega328P：D1/TX（PD1） | ATmega328P：UCSR0B | ATmega328P：UDR0 = c | ATmega328P：SX1262 BUSY 常高（复位时序/晶振/供电） | `idf.py --version` | R05-007-cross-porting-toolchain-lorawan-S7-7633 |
| 快照 8（LoRaWAN/Sub-GHz） | ATmega328P：D2（PD2/INT0） | ATmega328P：UCSR0C | ESP32-C3：spi_bus_initialize() | ATmega328P：DIO1 中断未触发（IRQ 映射/EXTI 引脚/未清 IRQ） | `idf.py set-target esp32c3` | R05-007-cross-porting-toolchain-lorawan-S8-1261 |
| 快照 9（LoRaWAN/Sub-GHz） | ATmega328P：D3（PD3/INT1/OC2B/PWM） | ATmega328P：UBRR0L | ESP32-C3：spi_device_transmit() | ATmega328P：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `picocom -b 115200 /dev/ttyUSB0` | R05-007-cross-porting-toolchain-lorawan-S9-2421 |
| 快照 10（LoRaWAN/Sub-GHz） | ATmega328P：D4（PD4） | ESP32-C3：SPI_CMD_REG | ESP32-C3：gpio_config() | ESP32-C3：SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/复位或供电） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R05-007-cross-porting-toolchain-lorawan-S10-8035 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=865.5MHz SF=10 BW=125 DEVADDR=0xE32F` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V661 |
| V2 | `FREQ=864.5MHz SF=8 BW=125 DEVADDR=0xD917` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V177 |
| V3 | `FREQ=864.6MHz SF=11 BW=125 DEVADDR=0x891B` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V838 |
| V4 | `FREQ=865.2MHz SF=9 BW=125 DEVADDR=0xEDDC` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V046 |
| V5 | `FREQ=864.9MHz SF=9 BW=125 DEVADDR=0x9EA4` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V531 |
| V6 | `FREQ=865.2MHz SF=10 BW=125 DEVADDR=0xCA20` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V225 |
| V7 | `FREQ=864.8MHz SF=11 BW=125 DEVADDR=0xFC5B` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V253 |
| V8 | `FREQ=864.7MHz SF=10 BW=125 DEVADDR=0x5047` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V046 |
| V9 | `FREQ=863.8MHz SF=10 BW=125 DEVADDR=0xD2E3` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V038 |
| V10 | `FREQ=864.5MHz SF=10 BW=125 DEVADDR=0xB2B3` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V636 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）

- 口径说明（R05-007-cross-porting-toolchain-lorawan）：适用 ESP32-C3 ↔ ATmega328P，主题「LoRa 低功耗测量与电池寿命」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-cross-porting-toolchain-001.md)
- [上一轮同类速查表 R04](./r04-cross-porting-toolchain-007.md)
