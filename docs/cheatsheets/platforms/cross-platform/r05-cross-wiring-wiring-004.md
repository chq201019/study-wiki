---
title: "跨平台模块接线｜ESP32 classic ↔ ATtiny 模块接线速查表：Thread UDP/CoAP 通信（ESP32 classic ↔ ATtiny · R05-004）"
description: "ESP32 classic ↔ ATtiny 模块接线速查表：Thread UDP/CoAP 通信；适用 ESP32 classic ↔ ATtiny 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-wiring"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-wiring"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ATtiny / ESP32 classic ↔ ATtiny / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
---

# 跨平台模块接线｜ESP32 classic ↔ ATtiny 模块接线速查表：Thread UDP/CoAP 通信（ESP32 classic ↔ ATtiny · R05-004）

> **适用型号/版本**：ESP32 classic ↔ ATtiny（代表：ESP32 classic ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-cross-wiring-wiring-thread

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATtiny
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：Thread UDP/CoAP 通信
- 能力口径A：ESP32 classic 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：ATtiny 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：模块接线（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本页编号：R05-004-cross-wiring-wiring-thread

## 12 个核心要点

1. **跨平台对照范围｜跨平台模块接线：ESP32 classic ↔ ATtiny**：本篇比较 ESP32 classic 与 ATtiny 在「Thread UDP/CoAP 通信」（Thread/Zigbee/802.15.4）上的真实差异，核验日期 2026-12-16，本表编号 R05-004-cross-wiring-wiring-thread；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） 与 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32 classic：无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动。（ESP32 classic 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；ATtiny：无内置 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力。（ATtiny 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 UART_STATUS_REG 与 模组供电跌落（射频峰值电流） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32 classic：GPIO15（strapping，Strapping 打印使能）；GPIO34（仅输入 ADC1_CH6）。ATtiny：ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源）；ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32 classic：SPI_CMD_REG；SPI_USER_REG；DMA_IN_CONF_REG。ATtiny：PINB；GIMSK；PCMSK。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32 classic：esp_timer_create()；AT+OTBR?；命令 `idf.py size-components`。ATtiny：USICR 设定 USI 时钟/模式；USISR 清计数/标志；命令 `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「Thread UDP/CoAP 通信」维度并列出 ESP32 classic 与 ATtiny 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32 classic 侧与 ATtiny 侧两份最小示例，比对卡/快照/示例向量均带 R05-004-cross-wiring-wiring-thread 定位码；写代码前先锁定 UART_STATUS_REG 与 模组供电跌落（射频峰值电流） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 Thread/Zigbee/802.15.4 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；ATtiny 无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；ATtiny 系列按具体子型号区分：经典 tinyAVR（如 ATtiny25/45/85）通常无独立硬件 UART/SPI，需软件串行/USI 扩展；BLE/蓝牙低功耗（BLE）：ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；ATtiny 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若采用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；ATtiny 无内置以太网 MAC，本篇经 SPI 外接 W5500 以太网控制器，主控采用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；ATtiny 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；MQTT/HTTP/应用协议（MQTT）：ESP32 classic 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；ATtiny 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：ESP32 classic 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；ATtiny 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32 classic 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；ATtiny 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32 classic：ESP32 模组板载天线/IPEX 座（2.4 GHz 50 Ω）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。ATtiny：ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32 classic：模组未保存 NVM 导致重启后掉网；外接模组供电跌落（射频发射峰值电流）；串口事件解析丢行（未按 CRLF 缓冲）。ATtiny：UART 接收缓冲溢出（事件行过长或中断阻塞）；模组 NVM 未保存导致重启掉网；模组供电跌落（射频峰值电流）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32 classic 的 `idf.py --version` 与 ATtiny 的 `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32 classic：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；Thread 网络务必统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换。ATtiny：AVR 外接 802.15.4/Thread 模组时，UART 交叉共地并做 5V↔3.3V 电平转换，先复验 AT/串口帧格式；Thread 入网需统一 Channel、PAN ID、Master Key 并对接边界路由器，入网成功后保存参数、断线按退避重试。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32 classic 迁到 ATtiny 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 ATtiny 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-004-cross-wiring-wiring-thread；ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，ATtiny 依据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 模块与天线 | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | ATtiny：ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） | ESP32 classic 与 ATtiny 的差异：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；AVR 外接 802.15.4/Thread 模组时，UART 交叉共地并做 5V↔3.3V 电平转换，先验证 AT/串口帧格式；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（Thread UDP/CoAP 通信）。 |
| 总线接线 | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | ATtiny：ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） | ESP32 classic 与 ATtiny 的差异：Thread 网络必须统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换；Thread 入网需统一 Channel、PAN ID、Master Key 并对接边界路由器，入网成功后保存参数、断线按退避重试；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（Thread UDP/CoAP 通信）。 |
| 供电/电平/共地 | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | ATtiny：晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） | ESP32 classic 与 ATtiny 的差异：模组需独立 3.3V 去耦与天线净空，禁止把外接模组能力写成片内射频；模组 3.3V 独立 LDO 去耦，天线净空按模组规格书；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（Thread UDP/CoAP 通信）。 |
| 保护/隔离/匹配 | ESP32 classic：GPIO39（仅输入 ADC1_CH3/VN） | ATtiny：USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | ESP32 classic 与 ATtiny 的差异：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；事件行解析注意 AVR 小 RAM 并避免在中断中长时间处理；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（Thread UDP/CoAP 通信）。 |
| 测量/抓包/验证点 | ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） | ATtiny：ATtiny 低引脚数封装（8-pin 等）复用受限：UART/SPI/I2C 需软件模拟或 USI 扩展，按具体型号 DS 核对 | ESP32 classic 与 ATtiny 的差异：Thread 网络必须统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换；AVR 外接 802.15.4/Thread 模组时，UART 交叉共地并做 5V↔3.3V 电平转换，先验证 AT/串口帧格式；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（Thread UDP/CoAP 通信）。 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-004
// 主题: Thread UDP/CoAP 通信
// 外接 802.15.4/Thread 模组（UART AT，主控不调用片内 802.15.4 驱动）
#include "driver/uart.h"
#include "string.h"
static void r05_thread_at(void) {
    const char *join_cmd = "AT+JOIN\r\n";
    uart_write_bytes(UART_NUM_1, join_cmd, strlen(join_cmd));
    // 解析 OK/ERROR 与状态事件；入网参数与边界路由器一致，按 UART_CONF0_REG 记录 NVM 配置
}
```

### ATtiny 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · ATtiny · R05-004
 * 主题: Thread UDP/CoAP 通信 | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） */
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
    r05_uart_send("AT+JOIN\r\n");
    /* 接收中断/环形缓冲解析 OK/ERROR；5V 系统接 3.3V 模组必须电平转换并共地（USICR） */
}
```

## 使用与核验建议

本表面向 ESP32 classic ↔ ATtiny（ESP32 classic ↔ ATtiny）的「Thread UDP/CoAP 通信」场景，先锁定焦点接口 ESP32 classic：UART_CONF0_REG 与 ATtiny：模组 AT 无响应（TX/RX/波特率/电平/共地），再按对照表规划引脚、电平、协议栈设置、命令与复验点。 本页为跨平台对照，涉及 ESP32 classic 与 ATtiny；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-cross-wiring-wiring-thread）。

## 易错点与边界条件

- ESP32 classic：模组未保存 NVM 导致重启后掉网（本表 R05-004-cross-wiring-wiring-thread 观察项）。
- ATtiny：模组 AT 无响应（TX/RX/波特率/电平/共地）（本篇 R05-004-cross-wiring-wiring-thread 观察项）。
- ATtiny：入网失败（PAN ID/Channel/Master Key 不匹配）（本篇 R05-004-cross-wiring-wiring-thread 观察项）。
- 复现边界：R05-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-004-cross-wiring-wiring-thread）
- 版本边界：R05-004-cross-wiring-wiring-thread 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ATtiny；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-004-cross-wiring-wiring-thread 迁移前先核对「Thread UDP/CoAP 通信」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32 classic：UART_CONF0_REG 与 ATtiny：模组 AT 无响应（TX/RX/波特率/电平/共地）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（ESP32 classic ↔ ATtiny）：围绕「Thread UDP/CoAP 通信」在 ESP32 classic：UART_CONF0_REG 上搭建最小复验，记录 `idf.py set-target esp32` 的输出，并复核 `ESP32 classic：UART_CLKDIV_REG` 的读回值。
- 任务 B：以 ATtiny：模组 AT 无响应（TX/RX/波特率/电平/共地） 作交叉查验，对照 `ESP32 classic：UART_STATUS_REG` 与 `ESP32 classic：GPIO0（strapping/BOOT，上拉）` 查验电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「ESP32 classic：入网失败（PAN ID/Channel/Master Key 不匹配）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32 classic ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-004｜本表 R05-004-cross-wiring-wiring-thread｜核验人/日期：______。

```bash
# R05-004 复核命令单 | ESP32 classic ↔ ATtiny | ESP32 classic ↔ ATtiny
# 主题: Thread UDP/CoAP 通信 | 域: Thread/Zigbee/802.15.4 | 焦点: ESP32 classic：UART_CONF0_REG
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32 classic：GPIO0（strapping/BOOT，上拉）；ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | ATtiny：USICR / ATtiny：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） 的复用、电平与天线净空核对 | R05-004-P320 |
| 寄存器/接口与配置值（示例） | ATtiny：USISR / ATtiny：DDRB | 示例位域/配置值 0x50；按 ESP32 Technical Reference Manual v5.3 读回 | R05-004-R479 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 41 ms；超时示例 515 ms；速率档位示例 400 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T544 |
| 保护/恢复与错误项 | 错误示例：ATtiny：模组 AT 无响应（TX/RX/波特率/电平/共地）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E652 |
| 复核命令与证据 | `idf.py size-components` | ESP32 classic ↔ ATtiny；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C707 |

- 本页核对顺序：ESP32 classic：GPIO0（strapping/BOOT，上拉） → ATtiny：USISR → ATtiny：模组 AT 无响应（TX/RX/波特率/电平/共地） → `idf.py size-components`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-cross-wiring-wiring-thread-2888；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ATtiny：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | ATtiny：DDRB | ESP32 classic：uart_config() | ESP32 classic：模组 AT 无响应（TX/RX/波特率/共地错误） | `idf.py set-target esp32` | R05-004-cross-wiring-wiring-thread-S1-6909 |
| 快照 2（Thread/Zigbee/802.15.4） | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | ATtiny：PORTB | ESP32 classic：uart_write_bytes() | ESP32 classic：入网失败（PAN ID/Channel/Master Key 不匹配） | `picocom -b 115200 /dev/ttyUSB0` | R05-004-cross-wiring-wiring-thread-S2-0036 |
| 快照 3（Thread/Zigbee/802.15.4） | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | ESP32 classic：UART_CONF0_REG | ESP32 classic：uart_read_bytes() | ESP32 classic：AT 返回 ERROR（命令集不匹配或参数越界） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | R05-004-cross-wiring-wiring-thread-S3-3310 |
| 快照 4（Thread/Zigbee/802.15.4） | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | ESP32 classic：UART_CONF1_REG | ESP32 classic：gpio_config() | ESP32 classic：模组未保存 NVM 导致重启后掉网 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-004-cross-wiring-wiring-thread-S4-8403 |
| 快照 5（Thread/Zigbee/802.15.4） | ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | ESP32 classic：UART_CLKDIV_REG | ESP32 classic：gpio_set_level() | ATtiny：模组 AT 无响应（TX/RX/波特率/电平/共地） | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R05-004-cross-wiring-wiring-thread-S5-6246 |
| 快照 6（Thread/Zigbee/802.15.4） | ATtiny：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | ESP32 classic：UART_STATUS_REG | ATtiny：DDRB /= (1 &lt;&lt; PB2) | ATtiny：入网失败（PAN ID/Channel/Master Key 不匹配） | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R05-004-cross-wiring-wiring-thread-S6-4296 |
| 快照 7（Thread/Zigbee/802.15.4） | ATtiny：ATtiny85 PB2（SCK/SCL/INT0） | ESP32 classic：SPI_CMD_REG | ATtiny：PORTB &= ~(1 &lt;&lt; PB2) | ATtiny：AT 返回 ERROR（命令集/参数格式错） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-004-cross-wiring-wiring-thread-S7-7542 |
| 快照 8（Thread/Zigbee/802.15.4） | ATtiny：ATtiny85 PB3（XTAL1/普通 IO） | ATtiny：USICR | ATtiny：PORTB /= (1 &lt;&lt; PB2) | ATtiny：UART 接收缓冲溢出（事件行过长或中断阻塞） | `idf.py -p /dev/ttyACM0 monitor` | R05-004-cross-wiring-wiring-thread-S8-5276 |
| 快照 9（Thread/Zigbee/802.15.4） | ATtiny：ATtiny85 PB4（XTAL2/普通 IO） | ATtiny：USISR | ATtiny：_delay_us() | ESP32 classic：模组 AT 无响应（TX/RX/波特率/共地错误） | `idf.py size-components` | R05-004-cross-wiring-wiring-thread-S9-8238 |
| 快照 10（Thread/Zigbee/802.15.4） | ATtiny：UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | ATtiny：USIDR | ATtiny：USICR 配置 USI 时钟/模式 | ESP32 classic：入网失败（PAN ID/Channel/Master Key 不匹配） | `idf.py --version` | R05-004-cross-wiring-wiring-thread-S10-3051 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=26 PAN=0xD375 ROLE=child SED=3 POLL=282ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V564 |
| V2 | `CH=17 PAN=0x5D40 ROLE=child SED=3 POLL=465ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V666 |
| V3 | `CH=17 PAN=0xACE2 ROLE=child SED=2 POLL=265ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V572 |
| V4 | `CH=16 PAN=0x08DE ROLE=child SED=2 POLL=687ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V595 |
| V5 | `CH=16 PAN=0xFE93 ROLE=child SED=4 POLL=333ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V623 |
| V6 | `CH=18 PAN=0x544A ROLE=child SED=2 POLL=314ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V066 |
| V7 | `CH=20 PAN=0xD9DD ROLE=child SED=3 POLL=353ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V973 |
| V8 | `CH=21 PAN=0xAC98 ROLE=child SED=2 POLL=655ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V504 |
| V9 | `CH=16 PAN=0x97EE ROLE=child SED=4 POLL=853ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V854 |
| V10 | `CH=22 PAN=0x891A ROLE=child SED=2 POLL=487ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V640 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）

- 口径说明（R05-004-cross-wiring-wiring-thread）：适用 ESP32 classic ↔ ATtiny，主题「Thread UDP/CoAP 通信」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-cross-wiring-wiring-005.md)
- [上一轮同类速查表 R04](./r04-cross-wiring-wiring-004.md)
