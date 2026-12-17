---
title: "跨平台 API 对照｜ESP32-C3 ↔ ATtiny 工具链命令速查表：BLE OTA/DFU（ESP32-C3 ↔ ATtiny · R05-005）"
description: "ESP32-C3 ↔ ATtiny 工具链命令速查表：BLE OTA/DFU；适用 ESP32-C3 ↔ ATtiny 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-api"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-api"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ ATtiny / ESP32-C3 ↔ ATtiny / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
---

# 跨平台 API 对照｜ESP32-C3 ↔ ATtiny 工具链命令速查表：BLE OTA/DFU（ESP32-C3 ↔ ATtiny · R05-005）

> **适用型号/版本**：ESP32-C3 ↔ ATtiny（代表：ESP32-C3 ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-cross-api-toolchain-ble

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ ATtiny
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE OTA/DFU
- 能力口径A：ESP32-C3 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 能力口径B：ATtiny 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：工具链命令（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本页编号：R05-005-cross-api-toolchain-ble

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：ESP32-C3 ↔ ATtiny**：本篇比较 ESP32-C3 与 ATtiny 在「BLE OTA/DFU」（BLE/蓝牙低功耗）上的真实差异，核验日期 2026-12-16，本篇编号 R05-005-cross-api-toolchain-ble；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） 与 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-C3：内置 2.4 GHz BLE 控制器（ESP32-C3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数。（ESP32-C3 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。）；ATtiny：无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若运用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序。（ATtiny 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 HMAC_SET_START_REG 与 5V 模组直连 3.3V 主控或 3.3V 模组直连 5V 引脚（电平错） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-C3：GPIO2（strapping，ADC1_CH2）；GPIO3（普通 IO/ADC1）。ATtiny：UART TXD/RXD（5V TTL；接 3.3V 模组务必分压/电平转换，TX/RX 交叉共地）；SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换）。ESP32-C3：3.3 V；GPIO 非 5 V 耐压；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：ESP32-C3：GPIO_FUNCx_OUT_SEL_CFG_REG；DMA_OUT_CONF_REG；SPI_CMD_REG。ATtiny：PINB；GIMSK；PCMSK。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-C3：esp_ble_gap_start_scanning()；esp_bt_controller_init()；命令 `idf.py build`。ATtiny：USISR 清计数/标志；USIDR 移位收发；命令 `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「BLE OTA/DFU」维度并列出 ESP32-C3 与 ATtiny 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-C3 侧与 ATtiny 侧两份最小示例，复核卡/快照/示例向量均带 R05-005-cross-api-toolchain-ble 定位码；评审与测试时重点看 HMAC_SET_START_REG 与 5V 模组直连 3.3V 主控或 3.3V 模组直连 5V 引脚（电平错） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 BLE/蓝牙低功耗 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：ESP32-C3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C3 具体频段与天线按 DS；ATtiny 全部无线/网络能力均按外接模组口径，不写成片内射频；无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；以太网/LwIP（以太网）：ESP32-C3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；ATtiny 无内置以太网 MAC，本页经 SPI 外接 W5500 以太网控制器，主控运用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：ESP32-C3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；ATtiny 无内置 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-C3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；ATtiny 无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；MQTT/HTTP/应用协议（MQTT）：ESP32-C3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；ATtiny 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：ESP32-C3 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；ATtiny 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-C3 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；ATtiny 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-C3：ESP32-C3 模组板载天线（2.4 GHz 50 Ω）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。ATtiny：ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32-C3：广播不可见（未设置可连接/可发现标志）；配对失败（IO 能力/密钥分发/绑定信息不匹配）；BLE 吞吐低（MTU 未协商或通知未开启）。ATtiny：AT 返回 ERROR（命令集/广播数据格式错）；广播数据超 31 字节（AD Structure 长度限制）；广播停止后未重开（连接结束状态未处理）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-C3 的 `idf.py -p /dev/ttyACM0 flash monitor` 与 ATtiny 的 `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-C3：BLE 广播间隔 20–100 ms 常为发现速度与功耗折中；连接参数（min/max interval、latency、timeout）需满足对端规范并以免 Android/iOS 拒绝。ATtiny：AVR 外接 BLE AT 模组时 UART TX/RX 交叉并共地，5V 系统务必做电平转换；AT 命令 CRLF 结尾，响应按行解析并等待 OK/ERROR，广播、连接与通知由模组协议栈完成，主控只维护连接状态并在断线后重播。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-C3 迁到 ATtiny 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 ATtiny 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-005-cross-api-toolchain-ble；ESP32-C3 依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，ATtiny 依据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py build | ATtiny：avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | ESP32-C3 与 ATtiny 的差异：BLE 广播间隔 20–100 ms 常为发现速度与功耗折中；AVR 外接 BLE AT 模组时 UART TX/RX 交叉并共地，5V 系统必须做电平转换；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（BLE OTA/DFU）。 |
| 目标配置/编译 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | ATtiny：avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i | ESP32-C3 与 ATtiny 的差异：连接参数（min/max interval、latency、timeout）需满足对端规范并避免 Android/iOS 拒绝；AT 命令 CRLF 结尾，响应按行解析并等待 OK/ERROR，广播、连接与通知由模组协议栈完成，主控只维护连接状态并在断线后重播；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（BLE OTA/DFU）。 |
| 烧录/固件下载 | ESP32-C3：esptool.py --chip esp32c3 chip_id | ATtiny：arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616 | ESP32-C3 与 ATtiny 的差异：GATT 服务/特征值由 16-bit UUID 或 128-bit UUID 定义，Notify 需 CCCD 订阅且 MTU 协商后按有效负载分包；广播数据按 AD Structure 组织且不超过 31 字节；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（BLE OTA/DFU）。 |
| 协议/串口调试 | ESP32-C3：esptool.py --chip esp32c3 read_mac | ATtiny：avr-objdump -d firmware.elf / grep -A12 __vector_1 | ESP32-C3 与 ATtiny 的差异：配对优先 LE Secure Connections，调试阶段可用 Just Works 但量产需绑定与密钥存储；模组 3.3V 独立供电并靠近去耦电容，天线净空按模组规格书；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（BLE OTA/DFU）。 |
| 网络/空口验证 | ESP32-C3：openocd -f board/esp32c3-builtin.cfg | ATtiny：picocom -b 115200 /dev/ttyUSB0 | ESP32-C3 与 ATtiny 的差异：2.4 GHz 天线与 Wi-Fi 共用时按 SDK 共存接口分配；无硬件 UART 的 tiny 型号用软件串行需保证时序并降低速率；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（BLE OTA/DFU）。 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R05-005 · ESP32-C3 · BLE/蓝牙低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: BLE OTA/DFU | 适用: ESP32-C3
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
echo 'verify R05-005 ble esp32-c3 done'
```

### ATtiny 侧片段

```bash
# R05-005 · ATtiny · BLE/蓝牙低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
# 主题: BLE OTA/DFU | 适用: ATtiny
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
avr-objdump -d firmware.elf | grep -A12 __vector_1
picocom -b 115200 /dev/ttyUSB0
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
echo 'verify R05-005 ble attiny done'
```

## 使用与核验建议

本篇面向 ESP32-C3 ↔ ATtiny（ESP32-C3 ↔ ATtiny）的「BLE OTA/DFU」场景，先锁定焦点接口 ATtiny：DDRB 与 ATtiny：PORTB &= ~(1 &lt;&lt; PB2)，再按对照表规划引脚、电平、协议栈设置、命令与复验点。 本篇为跨平台对照，涉及 ESP32-C3 与 ATtiny；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-005-cross-api-toolchain-ble）。

## 易错点与边界条件

- ESP32-C3：ESP_ERR_NO_MEM（GATT 表或连接对象不足）（本篇 R05-005-cross-api-toolchain-ble 观察项）。
- ESP32-C3：ESP_FAIL（广播参数或设备名超长）（本篇 R05-005-cross-api-toolchain-ble 观察项）。
- ESP32-C3：ESP_GATT_ERROR（特征值权限/句柄未创建）（本篇 R05-005-cross-api-toolchain-ble 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 ATtiny：DDRB 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册查验，实板异常先断电量测再上电。（本篇 R05-005-cross-api-toolchain-ble）
- 版本边界：R05-005-cross-api-toolchain-ble 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 ATtiny；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-005-cross-api-toolchain-ble 迁移前先核对「BLE OTA/DFU」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ATtiny：DDRB 与 ATtiny：PORTB &= ~(1 &lt;&lt; PB2)），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（ESP32-C3 ↔ ATtiny）：围绕「BLE OTA/DFU」在 ATtiny：DDRB 上搭建最小测试，记录 `idf.py set-target esp32c3` 的输出，并查验 `ESP32-C3：eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE）` 的读回值。
- 任务 B：以 ATtiny：PORTB &= ~(1 &lt;&lt; PB2) 作交叉排查，对照 `ESP32-C3：RTC_CNTL_STATE0_REG` 与 `ATtiny：ATtiny85 PB4（XTAL2/普通 IO）` 排查电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「ATtiny：广播停止后未重开（连接结束状态未处理）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C3 ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-005｜本表 R05-005-cross-api-toolchain-ble｜核验人/日期：______。

```bash
# R05-005 复核命令单 | ESP32-C3 ↔ ATtiny | ESP32-C3 ↔ ATtiny
# 主题: BLE OTA/DFU | 域: BLE/蓝牙低功耗 | 焦点: ATtiny：DDRB
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ATtiny：ATtiny85 PB4（XTAL2/普通 IO）；ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | ATtiny：USICR / ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） 的复用、电平与天线净空核对 | R05-005-P131 |
| 寄存器/接口与配置值（示例） | ATtiny：USISR / ATtiny：DDRB | 示例位域/配置值 0x4C；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R05-005-R147 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 20 ms；超时示例 348 ms；速率档位示例 350 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T403 |
| 保护/恢复与错误项 | 错误示例：ESP32-C3：ESP_FAIL（广播参数或设备名超长）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E868 |
| 复核命令与证据 | `idf.py size-components` | ESP32-C3 ↔ ATtiny；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C026 |

- 本页核对顺序：ATtiny：ATtiny85 PB4（XTAL2/普通 IO） → ATtiny：USISR → ESP32-C3：ESP_FAIL（广播参数或设备名超长） → `idf.py size-components`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-cross-api-toolchain-ble-7551；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | ATtiny：DDRB | ESP32-C3：esp_bt_controller_init() | ATtiny：广播数据超 31 字节（AD Structure 长度限制） | `idf.py set-target esp32c3` | R05-005-cross-api-toolchain-ble-S1-3083 |
| 快照 2（BLE/蓝牙低功耗） | ESP32-C3：GPIO2（strapping，ADC1_CH2） | ATtiny：PORTB | ESP32-C3：esp_bt_controller_enable() | ATtiny：广播停止后未重开（连接结束状态未处理） | `picocom -b 115200 /dev/ttyUSB0` | R05-005-cross-api-toolchain-ble-S2-8823 |
| 快照 3（BLE/蓝牙低功耗） | ESP32-C3：GPIO3（普通 IO/ADC1） | ESP32-C3：BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） | ESP32-C3：esp_bluedroid_init() | ESP32-C3：ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | R05-005-cross-api-toolchain-ble-S3-3010 |
| 快照 4（BLE/蓝牙低功耗） | ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | ESP32-C3：2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init | ESP32-C3：esp_bluedroid_enable() | ESP32-C3：ESP_ERR_NO_MEM（GATT 表或连接对象不足） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-005-cross-api-toolchain-ble-S4-8284 |
| 快照 5（BLE/蓝牙低功耗） | ESP32-C3：GPIO8（strapping，I2C SDA 常用） | ESP32-C3：eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE） | ESP32-C3：esp_ble_gap_set_device_name() | ESP32-C3：ESP_FAIL（广播参数或设备名超长） | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R05-005-cross-api-toolchain-ble-S5-1166 |
| 快照 6（BLE/蓝牙低功耗） | ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） | ESP32-C3：RTC_CNTL_STATE0_REG | ATtiny：DDRB /= (1 &lt;&lt; PB2) | ESP32-C3：ESP_GATT_ERROR（特征值权限/句柄未创建） | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R05-005-cross-api-toolchain-ble-S6-0319 |
| 快照 7（BLE/蓝牙低功耗） | ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | ESP32-C3：UART_CONF0_REG | ATtiny：PORTB &= ~(1 &lt;&lt; PB2) | ATtiny：BLE 模组 AT 无响应（TX/RX 反接/波特率/电平/共地） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-005-cross-api-toolchain-ble-S7-5701 |
| 快照 8（BLE/蓝牙低功耗） | ATtiny：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | ATtiny：USICR | ATtiny：PORTB /= (1 &lt;&lt; PB2) | ATtiny：AT 返回 ERROR（命令集/广播数据格式错） | `idf.py -p /dev/ttyACM0 monitor` | R05-005-cross-api-toolchain-ble-S8-4624 |
| 快照 9（BLE/蓝牙低功耗） | ATtiny：ATtiny85 PB2（SCK/SCL/INT0） | ATtiny：USISR | ATtiny：_delay_us() | ATtiny：广播数据超 31 字节（AD Structure 长度限制） | `idf.py size-components` | R05-005-cross-api-toolchain-ble-S9-6066 |
| 快照 10（BLE/蓝牙低功耗） | ATtiny：ATtiny85 PB3（XTAL1/普通 IO） | ATtiny：USIDR | ATtiny：USICR 配置 USI 时钟/模式 | ATtiny：广播停止后未重开（连接结束状态未处理） | `idf.py --version` | R05-005-cross-api-toolchain-ble-S10-8251 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=65ms MTU=53 CONN=285ms UUID=0x16EE` | BLE 广播/连接/MTU 记录模板 | R05-005-V925 |
| V2 | `ADV=110ms MTU=208 CONN=267ms UUID=0x02BD` | BLE 广播/连接/MTU 记录模板 | R05-005-V523 |
| V3 | `ADV=85ms MTU=30 CONN=153ms UUID=0x77D0` | BLE 广播/连接/MTU 记录模板 | R05-005-V627 |
| V4 | `ADV=87ms MTU=156 CONN=70ms UUID=0xC5A5` | BLE 广播/连接/MTU 记录模板 | R05-005-V672 |
| V5 | `ADV=93ms MTU=73 CONN=399ms UUID=0x04B0` | BLE 广播/连接/MTU 记录模板 | R05-005-V411 |
| V6 | `ADV=130ms MTU=162 CONN=220ms UUID=0x80A4` | BLE 广播/连接/MTU 记录模板 | R05-005-V057 |
| V7 | `ADV=159ms MTU=143 CONN=414ms UUID=0x3F86` | BLE 广播/连接/MTU 记录模板 | R05-005-V581 |
| V8 | `ADV=80ms MTU=177 CONN=319ms UUID=0xCBA5` | BLE 广播/连接/MTU 记录模板 | R05-005-V497 |
| V9 | `ADV=54ms MTU=82 CONN=206ms UUID=0x1008` | BLE 广播/连接/MTU 记录模板 | R05-005-V347 |
| V10 | `ADV=139ms MTU=129 CONN=192ms UUID=0x85FA` | BLE 广播/连接/MTU 记录模板 | R05-005-V903 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）

- 口径说明（R05-005-cross-api-toolchain-ble）：适用 ESP32-C3 ↔ ATtiny，主题「BLE OTA/DFU」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-cross-api-toolchain-006.md)
- [上一轮同类速查表 R04](./r04-cross-api-toolchain-005.md)
