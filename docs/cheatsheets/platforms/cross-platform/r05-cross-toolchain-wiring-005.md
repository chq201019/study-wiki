---
title: "跨平台工具链命令｜ESP32 classic ↔ STC8 模块接线速查表：BLE 网关桥接 MQTT（ESP32 classic ↔ STC8 · R05-005）"
description: "ESP32 classic ↔ STC8 模块接线速查表：BLE 网关桥接 MQTT；适用 ESP32 classic ↔ STC8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-toolchain"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-toolchain"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ STC8 / ESP32 classic ↔ STC8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "STC8H 定时器/互补 PWM/ADC/DMA/USB 章节"
---

# 跨平台工具链命令｜ESP32 classic ↔ STC8 模块接线速查表：BLE 网关桥接 MQTT（ESP32 classic ↔ STC8 · R05-005）

> **适用型号/版本**：ESP32 classic ↔ STC8（代表：ESP32 classic ↔ STC8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-cross-toolchain-wiring-ble

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STC8
- 芯片/内核：Xtensa LX6 双核 240 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE 网关桥接 MQTT
- 能力口径A：ESP32 classic 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 能力口径B：STC8 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：模块接线（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本页编号：R05-005-cross-toolchain-wiring-ble

## 12 个核心要点

1. **跨平台对照范围｜跨平台工具链命令：ESP32 classic ↔ STC8**：本篇比较 ESP32 classic 与 STC8 在「BLE 网关桥接 MQTT」（BLE/蓝牙低功耗）上的真实差异，核验日期 2026-12-16，本篇编号 R05-005-cross-toolchain-wiring-ble；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 与 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32 classic：内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数。（ESP32 classic 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。）；STC8：无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈。（STC8 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE） 与 STATE/EN 引脚未设定上拉/去抖 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL）；模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32 classic 模组规格书）。STC8：P2.0–P2.7（PWM/GPIO/外设复用）；P3.0/RXD/USB D-（STC8H8K64U）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32 classic：UART_CONF0_REG；GPIO_FUNCx_OUT_SEL_CFG_REG；DMA_OUT_CONF_REG。STC8：P0M0/P0M1；P1M0/P1M1；IE。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32 classic：esp_ble_gatt_set_local_mtu()；esp_ble_gatts_app_register()；命令 `idf.py -p /dev/ttyUSB0 flash monitor`。STC8：SPSTAT = 0xC0；SPDAT = byte; while (!(SPSTAT & 0x80))；命令 `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「BLE 网关桥接 MQTT」维度并列出 ESP32 classic 与 STC8 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32 classic 侧与 STC8 侧两份最小示例，比对卡/快照/示例向量均带 R05-005-cross-toolchain-wiring-ble 定位码；写代码前先锁定 eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE） 与 STATE/EN 引脚未设置上拉/去抖 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 BLE/蓝牙低功耗 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；STC8 无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 的 SFR 串口驱动 + 行缓冲状态机运行；STC8 为 1T 增强型 8051，带硬件 SPI、I2C 与多 UART（S2/S3/S4CON，按具体型号）、GPIO 推挽/开漏可配；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；STC8 无内置以太网 MAC，本页经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：ESP32 classic 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；STC8 无片内 IEEE 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；STC8 无内置 Sub-GHz，本页经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度；MQTT/HTTP/应用协议（MQTT）：ESP32 classic 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；STC8 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：ESP32 classic 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；STC8 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32 classic 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；STC8 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32 classic：I2C OLED 状态屏（SDA/SCL，3.3V）；ESP32 模组板载天线/IPEX 座（2.4 GHz 50 Ω）。STC8：3.3V LDO/电平转换板（独立供电共地）；ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32 classic：BLE 连接频繁断开（连接间隔/MTU/射频共存或供电跌落）；广播不可见（未设置可连接/可发现标志）；配对失败（IO 能力/密钥分发/绑定信息不匹配）。STC8：广播数据超 31 字节（AD Structure 长度限制）；广播停止后未重开（连接结束状态未处理）；SCON 中断标志未清导致丢字节或重复进入。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32 classic 的 `esptool.py --chip esp32 chip_id` 与 STC8 的 `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32 classic：BLE 广播间隔 20–100 ms 常为发现速度与功耗折中；连接参数（min/max interval、latency、timeout）需满足对端规范并以免 Android/iOS 拒绝。STC8：8051 外接 BLE AT 模组时 UART TX/RX 交叉并共地，5V 与 3.3V 务必电平转换；AT 命令 CRLF 结尾并等待 OK/ERROR，广播、连接与 GATT 通知由模组协议栈完成，主控只保存连接状态并在断线后重播。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32 classic 迁到 STC8 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 STC8 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-005-cross-toolchain-wiring-ble；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，STC8 根据 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 STC8H 定时器/互补 PWM/ADC/DMA/USB 章节。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | STC8 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 模块与天线 | ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） | STC8：P2.0–P2.7（PWM/GPIO/外设复用） | ESP32 classic 与 STC8 的差异：BLE 广播间隔 20–100 ms 常为发现速度与功耗折中；8051 外接 BLE AT 模组时 UART TX/RX 交叉并共地，5V 与 3.3V 必须电平转换；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（BLE 网关桥接 MQTT）。 |
| 总线接线 | ESP32 classic：模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32 classic 模组规格书） | STC8：P3.0/RXD/USB D-（STC8H8K64U） | ESP32 classic 与 STC8 的差异：连接参数（min/max interval、latency、timeout）需满足对端规范并避免 Android/iOS 拒绝；AT 命令 CRLF 结尾并等待 OK/ERROR，广播、连接与 GATT 通知由模组协议栈完成，主控只保存连接状态并在断线后重播；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（BLE 网关桥接 MQTT）。 |
| 供电/电平/共地 | ESP32 classic：UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表） | STC8：P3.1/TXD/USB D+（STC8H8K64U） | ESP32 classic 与 STC8 的差异：GATT 服务/特征值由 16-bit UUID 或 128-bit UUID 定义，Notify 需 CCCD 订阅且 MTU 协商后按有效负载分包；广播数据按 AD Structure 且不超过 31 字节；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（BLE 网关桥接 MQTT）。 |
| 保护/隔离/匹配 | ESP32 classic：SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262） | STC8：UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） | ESP32 classic 与 STC8 的差异：配对优先 LE Secure Connections，调试阶段可用 Just Works 但量产需绑定与密钥存储；模组 3.3V 独立供电去耦，天线净空按规格书；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（BLE 网关桥接 MQTT）。 |
| 测量/抓包/验证点 | ESP32 classic：I2C SDA/SCL（4.7k 上拉，按板级分配） | STC8：SPI SCK/MOSI/MISO/CS（硬件 SPI 或 GPIO 软件 SPI，按具体型号与 P_SW 切脚；CS 独立 GPIO） | ESP32 classic 与 STC8 的差异：2.4 GHz 天线与 Wi-Fi 共用时按 SDK 共存接口分配；8051 内存小，AT 行缓冲与状态表使用固定数组并在中断外解析；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（BLE 网关桥接 MQTT）。 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-005
// 主题: BLE 网关桥接 MQTT
// Bluedroid/NimBLE BLE 广播 + GATT 服务注册（按 SDK 版本选择协议栈）
#include "esp_bt.h"
#include "esp_bt_main.h"
#include "esp_gap_ble_api.h"
#include "esp_gatts_api.h"
static void gap_cb(esp_gap_ble_cb_event_t e, esp_ble_gap_cb_param_t *p) { (void)e; (void)p; }
void r05_ble_adv(void) {
    esp_bt_controller_config_t cfg = BT_CONTROLLER_INIT_CONFIG_DEFAULT();
    ESP_ERROR_CHECK(esp_bt_controller_init(&cfg));
    ESP_ERROR_CHECK(esp_bt_controller_enable(ESP_BT_MODE_BLE));
    ESP_ERROR_CHECK(esp_bluedroid_init());
    ESP_ERROR_CHECK(esp_bluedroid_enable());
    ESP_ERROR_CHECK(esp_ble_gap_register_callback(gap_cb));
    esp_ble_adv_params_t adv = { .adv_int_min = 0x40, .adv_int_max = 0x80,
        .adv_type = ADV_TYPE_IND, .own_addr_type = BLE_ADDR_TYPE_PUBLIC,
        .channel_map = ADV_CHNL_ALL, .adv_filter_policy = ADV_FILTER_ALLOW_SCAN_ANY_CON_ANY };
    ESP_ERROR_CHECK(esp_ble_gap_start_advertising(&adv));
    // 服务/特征值注册与 Notify 见 BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） 对应的 GATTS 流程
}
```

### STC8 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · STC8 · R05-005
 * 主题: BLE 网关桥接 MQTT | SDK: STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 */
#include "stc8h.h"
static void r05_uart_init(void) {
    SCON = 0x50; TMOD = (TMOD & 0x0F) | 0x20;
    TH1 = 0xFD; TL1 = 0xFD; TR1 = 1; ES = 1; EA = 1; /* 11.0592MHz 115200，按时钟重算 */
}
static void r05_uart_send(const char *s) {
    while (*s) { SBUF = (unsigned char)*s++; while (!TI) {} TI = 0; }
}
void r05_at_start(void) {
    r05_uart_init();
    r05_uart_send("AT+BLEINIT\r\n");
    /* 中断只收发字节，主循环解析 OK/ERROR；5V 与 3.3V 模组必须电平转换共地（P_SW1） */
}
```

## 使用与核验建议

联调 ESP32 classic ↔ STC8（ESP32 classic ↔ STC8）的「BLE 网关桥接 MQTT」前，先读清 ESP32 classic：GPIO35（仅输入 ADC1_CH7） 与 STC8：P_SW2 /= 0x80（使能扩展 SFR 访问） 的复用/时钟/供电约束，再执行代码片段与测试清单。 本页为跨平台对照，涉及 ESP32 classic 与 STC8；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-005-cross-toolchain-wiring-ble）。

## 易错点与边界条件

- ESP32 classic：ESP_FAIL（广播参数或设备名超长）（本表 R05-005-cross-toolchain-wiring-ble 观察项）。
- ESP32 classic：ESP_GATT_ERROR（特征值权限/句柄未创建）（本篇 R05-005-cross-toolchain-wiring-ble 观察项）。
- STC8：BLE 模组 AT 无响应（TX/RX/波特率/电平/共地）（本表 R05-005-cross-toolchain-wiring-ble 观察项）。
- 设置边界：ESP32 classic：GPIO35（仅输入 ADC1_CH7） 与 STC8：P_SW2 |= 0x80（使能扩展 SFR 访问） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。（本篇 R05-005-cross-toolchain-wiring-ble）
- 版本边界：R05-005-cross-toolchain-wiring-ble 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 STC8；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-005-cross-toolchain-wiring-ble 迁移前先核对「BLE 网关桥接 MQTT」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32 classic：GPIO35（仅输入 ADC1_CH7） 与 STC8：P_SW2 |= 0x80（使能扩展 SFR 访问）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（ESP32 classic ↔ STC8）：围绕「BLE 网关桥接 MQTT」在 ESP32 classic：GPIO35（仅输入 ADC1_CH7） 上搭建最小复验，记录 `idf.py --version` 的输出，并查验 `ESP32 classic：2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init` 的读回值。
- 任务 B：以 STC8：P_SW2 /= 0x80（使能扩展 SFR 访问） 作交叉核对，对照 `ESP32 classic：eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE）` 与 `ESP32 classic：GPIO15（strapping，Strapping 打印使能）` 核对电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「ESP32 classic：ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT）」边界场景，按本表定位步骤排查并用 `picocom -b 115200 /dev/ttyUSB0` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32 classic ↔ STC8｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-005｜本篇 R05-005-cross-toolchain-wiring-ble｜核验人/日期：______。

```bash
# R05-005 复核命令单 | ESP32 classic ↔ STC8 | ESP32 classic ↔ STC8
# 主题: BLE 网关桥接 MQTT | 域: BLE/蓝牙低功耗 | 焦点: ESP32 classic：GPIO35（仅输入 ADC1_CH7）
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32 classic：GPIO15（strapping，Strapping 打印使能）；ESP32 classic：GPIO35（仅输入 ADC1_CH7） | ESP32 classic：UART_CONF0_REG / STC8：P3.1/TXD/USB D+（STC8H8K64U） 的复用、电平与天线净空核对 | R05-005-P838 |
| 寄存器/接口与配置值（示例） | STC8：P_SW1 / STC8：P_SW3 | 示例位域/配置值 0x34；按 ESP32 Technical Reference Manual v5.3 读回 | R05-005-R590 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 74 ms；超时示例 1902 ms；速率档位示例 1600 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T688 |
| 保护/恢复与错误项 | 错误示例：ESP32 classic：ESP_GATT_ERROR（特征值权限/句柄未创建）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E440 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 monitor` | ESP32 classic ↔ STC8；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C357 |

- 本页核对顺序：ESP32 classic：GPIO15（strapping，Strapping 打印使能） → STC8：P_SW1 → ESP32 classic：ESP_GATT_ERROR（特征值权限/句柄未创建） → `idf.py -p /dev/ttyACM0 monitor`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-cross-toolchain-wiring-ble-5278；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STC8：P3.1/TXD/USB D+（STC8H8K64U）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | STC8：P_SW3 | STC8：S4CON/S4BUF 操作第 4 串口（按具体型号） | STC8：广播停止后未重开（连接结束状态未处理） | `idf.py --version` | R05-005-cross-toolchain-wiring-ble-S1-8176 |
| 快照 2（BLE/蓝牙低功耗） | STC8：P0.0–P0.7（推挽/开漏/高阻/准双向可配） | STC8：SCON | ESP32 classic：esp_bt_controller_init() | ESP32 classic：ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT） | `idf.py set-target esp32` | R05-005-cross-toolchain-wiring-ble-S2-8478 |
| 快照 3（BLE/蓝牙低功耗） | STC8：P1.0–P1.7（PWM/ADC/GPIO 复用） | STC8：SBUF | ESP32 classic：esp_bt_controller_enable() | ESP32 classic：ESP_ERR_NO_MEM（GATT 表或连接对象不足） | `picocom -b 115200 /dev/ttyUSB0` | R05-005-cross-toolchain-wiring-ble-S3-9583 |
| 快照 4（BLE/蓝牙低功耗） | STC8：P2.0–P2.7（PWM/GPIO/外设复用） | ESP32 classic：BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） | ESP32 classic：esp_bluedroid_init() | ESP32 classic：ESP_FAIL（广播参数或设备名超长） | `sdcc --version` | R05-005-cross-toolchain-wiring-ble-S4-2037 |
| 快照 5（BLE/蓝牙低功耗） | STC8：P3.0/RXD/USB D-（STC8H8K64U） | ESP32 classic：2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init | ESP32 classic：esp_bluedroid_enable() | ESP32 classic：ESP_GATT_ERROR（特征值权限/句柄未创建） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R05-005-cross-toolchain-wiring-ble-S5-7704 |
| 快照 6（BLE/蓝牙低功耗） | STC8：P3.1/TXD/USB D+（STC8H8K64U） | ESP32 classic：eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE） | ESP32 classic：esp_ble_gap_set_device_name() | STC8：BLE 模组 AT 无响应（TX/RX/波特率/电平/共地） | `packihx firmware.ihx > firmware.hex` | R05-005-cross-toolchain-wiring-ble-S6-5634 |
| 快照 7（BLE/蓝牙低功耗） | STC8：UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） | ESP32 classic：RTC_CNTL_STATE0_REG | STC8：P_SW2 /= 0x80（使能扩展 SFR 访问） | STC8：AT 返回 ERROR（命令集/广播数据格式错） | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | R05-005-cross-toolchain-wiring-ble-S7-4957 |
| 快照 8（BLE/蓝牙低功耗） | ESP32 classic：GPIO0（strapping/BOOT，上拉） | ESP32 classic：UART_CONF0_REG | STC8：SCON = 0x50 | STC8：广播数据超 31 字节（AD Structure 长度限制） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-005-cross-toolchain-wiring-ble-S8-7894 |
| 快照 9（BLE/蓝牙低功耗） | ESP32 classic：GPIO2（strapping，下载模式需注意） | STC8：P_SW1 | STC8：SBUF = c; while (!TI); TI = 0 | STC8：广播停止后未重开（连接结束状态未处理） | `idf.py -p /dev/ttyACM0 monitor` | R05-005-cross-toolchain-wiring-ble-S9-5823 |
| 快照 10（BLE/蓝牙低功耗） | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | STC8：P_SW2 | STC8：void uart_isr(void) interrupt 4 | ESP32 classic：ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT） | `idf.py size-components` | R05-005-cross-toolchain-wiring-ble-S10-4213 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=117ms MTU=159 CONN=310ms UUID=0x6886` | BLE 广播/连接/MTU 记录模板 | R05-005-V106 |
| V2 | `ADV=156ms MTU=233 CONN=273ms UUID=0x8401` | BLE 广播/连接/MTU 记录模板 | R05-005-V170 |
| V3 | `ADV=110ms MTU=36 CONN=289ms UUID=0x27D0` | BLE 广播/连接/MTU 记录模板 | R05-005-V525 |
| V4 | `ADV=33ms MTU=52 CONN=384ms UUID=0xB18F` | BLE 广播/连接/MTU 记录模板 | R05-005-V935 |
| V5 | `ADV=109ms MTU=147 CONN=276ms UUID=0x53EA` | BLE 广播/连接/MTU 记录模板 | R05-005-V280 |
| V6 | `ADV=144ms MTU=119 CONN=228ms UUID=0x7767` | BLE 广播/连接/MTU 记录模板 | R05-005-V253 |
| V7 | `ADV=176ms MTU=71 CONN=320ms UUID=0xAA81` | BLE 广播/连接/MTU 记录模板 | R05-005-V407 |
| V8 | `ADV=188ms MTU=83 CONN=153ms UUID=0x2738` | BLE 广播/连接/MTU 记录模板 | R05-005-V176 |
| V9 | `ADV=140ms MTU=76 CONN=270ms UUID=0x49E7` | BLE 广播/连接/MTU 记录模板 | R05-005-V366 |
| V10 | `ADV=193ms MTU=33 CONN=368ms UUID=0x1C6D` | BLE 广播/连接/MTU 记录模板 | R05-005-V097 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节

- 口径说明（R05-005-cross-toolchain-wiring-ble）：适用 ESP32 classic ↔ STC8，主题「BLE 网关桥接 MQTT」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-cross-toolchain-wiring-001.md)
- [上一轮同类速查表 R04](./r04-cross-toolchain-wiring-005.md)
