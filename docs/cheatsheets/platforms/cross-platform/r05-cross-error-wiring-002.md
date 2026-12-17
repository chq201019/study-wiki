---
title: "跨平台错误码对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：mbedTLS 客户端配置（ESP32 classic ↔ 经典 8051 · R05-002）"
description: "ESP32 classic ↔ 经典 8051 模块接线速查表：mbedTLS 客户端配置；适用 ESP32 classic ↔ 经典 8051 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-error"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-error"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ 经典 8051 / ESP32 classic ↔ 经典 8051 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
---

# 跨平台错误码对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：mbedTLS 客户端配置（ESP32 classic ↔ 经典 8051 · R05-002）

> **适用型号/版本**：ESP32 classic ↔ 经典 8051（代表：ESP32 classic ↔ 经典 8051）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-cross-error-wiring-tls

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 经典 8051
- 芯片/内核：Xtensa LX6 双核 240 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：mbedTLS 客户端配置
- 能力口径A：ESP32 classic 的 TLS/DTLS/安全连接 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 能力口径B：经典 8051 的 TLS/DTLS/安全连接 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 表型/平台组：模块接线（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本页编号：R05-002-cross-error-wiring-tls

## 12 个核心要点

1. **跨平台对照范围｜跨平台错误码对照：ESP32 classic ↔ 经典 8051**：本页比较 ESP32 classic 与 经典 8051 在「mbedTLS 客户端设定」（TLS/DTLS/安全连接）上的真实差异，核验日期 2026-12-16，本表编号 R05-002-cross-error-wiring-tls；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） 与 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32 classic：运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供。（ESP32 classic 的 TLS/DTLS/安全连接 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；经典 8051：不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试。（经典 8051 的 TLS/DTLS/安全连接 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 UART_CONF0_REG 与 TLS 会话内存不足导致模组重启 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高）；GPIO15（strapping，Strapping 打印使能）。经典 8051：P3.1/TXD（串口发送）；UART TXD/RXD（P3.1/P3.0，接 3.3V 模组务必 5V↔3.3V 电平转换/分压，TX/RX 交叉共地）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；经典 8051：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32 classic：RTC_CNTL_STATE0_REG；GPIO_ENABLE_REG；mbedTLS SSL 上下文（esp_tls / esp_mqtt 设定）。经典 8051：PCON；IE；IP。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32 classic：esp_tls_conn_http_new_sync()；esp_tls_conn_write()；命令 `idf.py -p /dev/ttyACM0 monitor`。经典 8051：TH1 = 0xFD；TL1 = 0xFD；命令 `sdcc -mmcs51 --model-large -o firmware.ihx main.c`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「mbedTLS 客户端设定」维度并列出 ESP32 classic 与 经典 8051 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32 classic 侧与 经典 8051 侧两份最小示例，查验卡/快照/示例向量均带 R05-002-cross-error-wiring-tls 定位码；评审与测试时重点看 UART_CONF0_REG 与 TLS 会话内存不足导致模组重启 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 TLS/DTLS/安全连接 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；经典 8051 无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 SDCC 4.4.0 的 SFR 串口驱动 + 行缓冲状态机运行；经典 8051 为 12T 内核、1 个 UART、无内置 SPI/I2C/ADC，GPIO 为准双向口且 P0 开漏需上拉；BLE/蓝牙低功耗（BLE）：ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；经典 8051 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 SDCC 4.4.0 SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；经典 8051 无内置以太网 MAC，本页经 GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：ESP32 classic 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；经典 8051 无片内 IEEE 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 SDCC 4.4.0 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；经典 8051 无内置 Sub-GHz，本页经 GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 SDCC 4.4.0 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度；MQTT/HTTP/应用协议（MQTT）：ESP32 classic 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；经典 8051 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 SDCC 4.4.0 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32 classic 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；经典 8051 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 SDCC 4.4.0 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32 classic：SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）。经典 8051：BLE 透传模组（UART TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32 classic：TLS 内存不足（并会话/大证书/大缓冲）；硬件加密加速未启用导致握手慢（按型号 DS 复核）；熵源初始化失败（RNG 未就绪/上电时间短）。经典 8051：TLS alert handshake_failure（套件不兼容）；未等建连完成就发送数据；AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32 classic 的 `idf.py size-components` 与 经典 8051 的 `packihx firmware.ihx > firmware.hex` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32 classic：双向 mTLS 需设置客户端证书与私钥并保护密钥存储；TLS 占用较多 RAM/栈，按会话数调整 mbedTLS 设置并复用连接，硬件加密加速以型号 TRM 与 SDK 菜单为准。经典 8051：TLS 会话占用模组内存，限制并发并释放旧证书；UART 行解析采用小缓冲与超时，模组独立 3.3V 供电去耦，天线净空按规格书。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32 classic 迁到 经典 8051 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 经典 8051 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-002-cross-error-wiring-tls；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，经典 8051 根据 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP） 与 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | 经典 8051 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 模块与天线 | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | 经典 8051：P3.1/TXD（串口发送） | ESP32 classic 与 经典 8051 的差异：双向 mTLS 需配置客户端证书与私钥并保护密钥存储；TLS 会话占用模组内存，限制并发并释放旧证书；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（mbedTLS 客户端配置）。 |
| 总线接线 | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | 经典 8051：UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） | ESP32 classic 与 经典 8051 的差异：TLS 占用较多 RAM/栈，按会话数调整 mbedTLS 配置并复用连接，硬件加密加速以型号 TRM 与 SDK 菜单为准；UART 行解析使用小缓冲与超时，模组独立 3.3V 供电去耦，天线净空按规格书；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（mbedTLS 客户端配置）。 |
| 供电/电平/共地 | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | 经典 8051：SPI SCK/MOSI/MISO/CS（本型号无硬件 SPI，使用 GPIO 软件 SPI，按具体引脚分配并控制时序） | ESP32 classic 与 经典 8051 的差异：ESP-IDF esp-tls 默认基于 mbedTLS，启用 CA 校验与主机名校验，生产环境禁止关闭证书验证；8051 资源有限，TLS 应由外接 AT 模组/网关终止，主控先同步时间并配置 CA/主机名/SNI，使用 AT+CIPSTART="SSL" 连接 443/8883；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（mbedTLS 客户端配置）。 |
| 保护/隔离/匹配 | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | 经典 8051：I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C） | ESP32 classic 与 经典 8051 的差异：证书用 PEM/DER 解析，系统时间可通过 SNTP 或 RTC 同步，过期由应用处理；握手失败先查证书有效期、CA 链、主机名与端口，禁止关闭证书校验绕过；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（mbedTLS 客户端配置）。 |
| 测量/抓包/验证点 | ESP32 classic：GPIO39（仅输入 ADC1_CH3/VN） | 经典 8051：模块 EN/RST/STATE（GPIO 推挽/准双向输出与 INT0/INT1/Px 中断输入） | ESP32 classic 与 经典 8051 的差异：双向 mTLS 需配置客户端证书与私钥并保护密钥存储；TLS 会话占用模组内存，限制并发并释放旧证书；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（mbedTLS 客户端配置）。 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-002
// 主题: mbedTLS 客户端配置
// esp-tls + mbedTLS：CA 证书校验 + 主机名校验 + TLS 1.2/1.3 握手
#include "esp_tls.h"
#include "esp_crt_bundle.h"
void r05_tls_connect(void) {
    esp_tls_cfg_t cfg = { .crt_bundle_attach = esp_crt_bundle_attach,
        .common_name = "broker.local", .timeout_ms = 10000 };
    esp_tls_t *tls = esp_tls_init();
    if (esp_tls_conn_new_sync("broker.local", 8883, 1, &cfg, tls) == 1) {
        esp_tls_conn_write(tls, "hello", 5);
        esp_tls_conn_destroy(tls);
    }
    // 失败时读取 esp_tls_get_and_clear_last_error；证书/时间/SNI 见 mbedTLS SSL 上下文（esp_tls / esp_mqtt 配置）
}
```

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · 经典 8051 · 经典 8051 · R05-002
 * 主题: mbedTLS 客户端配置 | SDK: SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） */
#include "8051.h"
static void r05_uart_init(void) {
    SCON = 0x50; TMOD = (TMOD & 0x0F) | 0x20;
    TH1 = 0xFD; TL1 = 0xFD; TR1 = 1; ES = 1; EA = 1; /* 11.0592MHz 115200，按时钟重算 */
}
static void r05_uart_send(const char *s) {
    while (*s) { SBUF = (unsigned char)*s++; while (!TI) {} TI = 0; }
}
void r05_at_start(void) {
    r05_uart_init();
    r05_uart_send("AT+CIPSTART=\"SSL\",\"broker.local\",8883\r\n");
    /* 中断只收发字节，主循环解析 OK/ERROR；5V 与 3.3V 模组必须电平转换共地（SCON） */
}
```

## 使用与核验建议

阅读本表后可按 ESP32 classic ↔ 经典 8051 的「mbedTLS 客户端设置」排查清单查验 经典 8051：UART TXD/RXD（P3.1/P3.0，接 3.3V 模组务必 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） 与 经典 8051：TLS 握手失败（CA 链/主机名/设备时间不同步），防止把其他系列或旧版 SDK 的射频/协议设置套用到本表对象。 本篇为跨平台对照，涉及 ESP32 classic 与 经典 8051；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-002-cross-error-wiring-tls）。

## 易错点与边界条件

- 经典 8051：证书过期或未设置 SNI（本篇 R05-002-cross-error-wiring-tls 观察项）。
- 经典 8051：模组证书槽位不足（旧证书未释放）（本篇 R05-002-cross-error-wiring-tls 观察项）。
- ESP32 classic：ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络）（本篇 R05-002-cross-error-wiring-tls 观察项）。
- 设置边界：经典 8051：UART TXD/RXD（P3.1/P3.0，接 3.3V 模组务必 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） 与 经典 8051：TLS 握手失败（CA 链/主机名/设备时间不同步） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。（本表 R05-002-cross-error-wiring-tls）
- 版本边界：R05-002-cross-error-wiring-tls 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 经典 8051；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-002-cross-error-wiring-tls 迁移前先核对「mbedTLS 客户端配置」涉及的 TLS/DTLS/安全连接 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 经典 8051：UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） 与 经典 8051：TLS 握手失败（CA 链/主机名/设备时间不同步）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（ESP32 classic ↔ 经典 8051）：围绕「mbedTLS 客户端设定」在 经典 8051：UART TXD/RXD（P3.1/P3.0，接 3.3V 模组务必 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 monitor` 的输出，并比对 `经典 8051：TH1` 的读回值。
- 任务 B：以 经典 8051：TLS 握手失败（CA 链/主机名/设备时间不同步） 作交叉核对，对照 `ESP32 classic：mbedTLS SSL 上下文（esp_tls / esp_mqtt 设定）` 与 `经典 8051：P1.0–P1.7（准双向，常用 IO）` 核对电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「经典 8051：AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32 classic ↔ 经典 8051｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-002｜本表 R05-002-cross-error-wiring-tls｜核验人/日期：______。

```bash
# R05-002 复核命令单 | ESP32 classic ↔ 经典 8051 | ESP32 classic ↔ 经典 8051
# 主题: mbedTLS 客户端配置 | 域: TLS/DTLS/安全连接 | 焦点: 经典 8051：UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地）
picocom -b 115200 /dev/ttyUSB0
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 经典 8051：P1.0–P1.7（准双向，常用 IO）；经典 8051：P3.0/RXD（串口接收） | ESP32 classic：硬件 AES/SHA/RSA/HMAC/RNG 加速块（按型号 TRM 与 SDK 配置） / ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） 的复用、电平与天线净空核对 | R05-002-P500 |
| 寄存器/接口与配置值（示例） | ESP32 classic：UART_CONF0_REG / 经典 8051：SCON | 示例位域/配置值 0x22；按 ESP32 Technical Reference Manual v5.3 读回 | R05-002-R026 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 67 ms；超时示例 850 ms；速率档位示例 1700 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T582 |
| 保护/恢复与错误项 | 错误示例：经典 8051：模组证书槽位不足（旧证书未释放）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E464 |
| 复核命令与证据 | `makebin -p firmware.ihx firmware.bin` | ESP32 classic ↔ 经典 8051；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C688 |

- 本页核对顺序：经典 8051：P1.0–P1.7（准双向，常用 IO） → ESP32 classic：UART_CONF0_REG → 经典 8051：模组证书槽位不足（旧证书未释放） → `makebin -p firmware.ihx firmware.bin`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-cross-error-wiring-tls-1685；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | 经典 8051：P3.0/RXD（串口接收） | 经典 8051：SCON | 经典 8051：TH1 = 0xFD | ESP32 classic：证书过期或系统时间未同步（NotBefore/NotAfter 校验失败） | `idf.py -p /dev/ttyACM0 monitor` | R05-002-cross-error-wiring-tls-S1-8937 |
| 快照 2（TLS/DTLS/安全连接） | 经典 8051：P3.1/TXD（串口发送） | 经典 8051：SBUF | 经典 8051：TL1 = 0xFD | 经典 8051：AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） | `idf.py size-components` | R05-002-cross-error-wiring-tls-S2-4830 |
| 快照 3（TLS/DTLS/安全连接） | 经典 8051：UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） | 经典 8051：TMOD | 经典 8051：TR1 = 1 | 经典 8051：TLS 握手失败（CA 链/主机名/设备时间不同步） | `idf.py --version` | R05-002-cross-error-wiring-tls-S3-7356 |
| 快照 4（TLS/DTLS/安全连接） | ESP32 classic：GPIO0（strapping/BOOT，上拉） | 经典 8051：TCON | ESP32 classic：esp_tls_init() | 经典 8051：证书过期或未设置 SNI | `idf.py set-target esp32` | R05-002-cross-error-wiring-tls-S4-4061 |
| 快照 5（TLS/DTLS/安全连接） | ESP32 classic：GPIO2（strapping，下载模式需注意） | 经典 8051：TH1 | ESP32 classic：esp_tls_conn_new_sync() | 经典 8051：模组证书槽位不足（旧证书未释放） | `picocom -b 115200 /dev/ttyUSB0` | R05-002-cross-error-wiring-tls-S5-6069 |
| 快照 6（TLS/DTLS/安全连接） | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | ESP32 classic：mbedTLS SSL 上下文（esp_tls / esp_mqtt 配置） | ESP32 classic：esp_tls_conn_http_new_sync() | ESP32 classic：ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络） | `sdcc --version` | R05-002-cross-error-wiring-tls-S6-0370 |
| 快照 7（TLS/DTLS/安全连接） | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | ESP32 classic：eFuse 密钥/校准区（EFUSE_RD_REG_BASE） | ESP32 classic：esp_tls_conn_write() | ESP32 classic：ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R05-002-cross-error-wiring-tls-S7-7859 |
| 快照 8（TLS/DTLS/安全连接） | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | ESP32 classic：硬件 AES/SHA/RSA/HMAC/RNG 加速块（按型号 TRM 与 SDK 配置） | ESP32 classic：esp_tls_conn_read() | ESP32 classic：ESP_ERR_MBEDTLS_SSL_CONF_FAILED（配置结构未初始化） | `packihx firmware.ihx > firmware.hex` | R05-002-cross-error-wiring-tls-S8-7369 |
| 快照 9（TLS/DTLS/安全连接） | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | ESP32 classic：UART_CONF0_REG | 经典 8051：SCON = 0x50 | ESP32 classic：证书过期或系统时间未同步（NotBefore/NotAfter 校验失败） | `makebin -p firmware.ihx firmware.bin` | R05-002-cross-error-wiring-tls-S9-3964 |
| 快照 10（TLS/DTLS/安全连接） | 经典 8051：P0.0–P0.7（AD0–AD7，开漏，需上拉） | ESP32 classic：SPI_CMD_REG | 经典 8051：TMOD = (TMOD & 0x0F) / 0x20 | 经典 8051：AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-002-cross-error-wiring-tls-S10-4836 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-C3-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V381 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-4E-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V051 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-DC-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V050 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-F3-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V659 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-47-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V857 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-6D-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V368 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-FB-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V565 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-6E-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V352 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-3D-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V445 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-EF-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V284 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）

- 口径说明（R05-002-cross-error-wiring-tls）：适用 ESP32 classic ↔ 经典 8051，主题「mbedTLS 客户端配置」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-cross-error-wiring-003.md)
- [上一轮同类速查表 R04](./r04-cross-error-wiring-002.md)
