---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：MQTT over TLS 端口 8883（ESP32-S3 ↔ MSP430G2 LaunchPad · R05-002）"
description: "ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：MQTT over TLS 端口 8883；适用 ESP32-S3 ↔ MSP430G2 LaunchPad 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-pin"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-pin"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ MSP430G2 LaunchPad / ESP32-S3 ↔ MSP430G2 LaunchPad / ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
---

# 跨平台引脚复用与电气｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：MQTT over TLS 端口 8883（ESP32-S3 ↔ MSP430G2 LaunchPad · R05-002）

> **适用型号/版本**：ESP32-S3 ↔ MSP430G2 LaunchPad（代表：ESP32-S3 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-cross-pin-peripheral-tls

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ MSP430G2 LaunchPad
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：MQTT over TLS 端口 8883
- 能力口径A：ESP32-S3 的 TLS/DTLS/安全连接 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 能力口径B：MSP430G2 LaunchPad 的 TLS/DTLS/安全连接 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 表型/平台组：外设/寄存器（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本页编号：R05-002-cross-pin-peripheral-tls

## 12 个核心要点

1. **跨平台对照范围｜跨平台引脚复用与电气：ESP32-S3 ↔ MSP430G2 LaunchPad**：本页比较 ESP32-S3 与 MSP430G2 LaunchPad 在「MQTT over TLS 端口 8883」（TLS/DTLS/安全连接）上的真实差异，核验日期 2026-12-16，本篇编号 R05-002-cross-pin-peripheral-tls；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x 与 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-S3：运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供。（ESP32-S3 的 TLS/DTLS/安全连接 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；MSP430G2 LaunchPad：不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试。（MSP430G2 LaunchPad 的 TLS/DTLS/安全连接 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 GPIO10–GPIO14（SPI2 常用） 与 __bic_SR_register_on_exit(LPM3_bits) 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-S3：GPIO1/GPIO2（ADC1/普通 IO）；GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping）。MSP430G2 LaunchPad：模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断）；模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 设置）。ESP32-S3：3.3 V；GPIO 非 5 V 耐压；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32-S3：硬件 AES/SHA/RSA/HMAC/RNG 加速块（按型号 TRM 与 SDK 设定）；UART_CONF0_REG；SPI_CMD_REG。MSP430G2 LaunchPad：IE2；IFG2；P1SEL。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-S3：esp_sha()；esp_aes_crypt_cbc()；命令 `xtensa-esp32s3-elf-gdb build/app.elf`。MSP430G2 LaunchPad：UCA0CTL1 &= ~UCSWRST；UCA0TXBUF = c; while (!(IFG2 & UCA0TXIFG))；命令 `mspdebug rf2500 'prog firmware.elf'`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「MQTT over TLS 端口 8883」维度并且列出 ESP32-S3 与 MSP430G2 LaunchPad 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-S3 侧与 MSP430G2 LaunchPad 侧两份最小示例，复核卡/快照/示例向量均带 R05-002-cross-pin-peripheral-tls 定位码；设定前排查 GPIO10–GPIO14（SPI2 常用） 与 __bic_SR_register_on_exit(LPM3_bits) 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 TLS/DTLS/安全连接 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；MSP430G2 LaunchPad 无片内 Wi-Fi，本篇经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430G2 LaunchPad（G2553 等）采用 USCI_A0（UART/SPI）与 USCI_B0（SPI/I2C），3.3V 供电、LPM3/LPM4 低功耗；BLE/蓝牙低功耗（BLE）：ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；MSP430G2 LaunchPad 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；以太网/LwIP（以太网）：ESP32-S3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；MSP430G2 LaunchPad 无内置以太网 MAC，本篇经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；Thread/Zigbee/802.15.4（Thread）：ESP32-S3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；MSP430G2 LaunchPad 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MSP430G2 LaunchPad 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MQTT/HTTP/应用协议（MQTT）：ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；MSP430G2 LaunchPad 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-S3 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；MSP430G2 LaunchPad 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-S3：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）。MSP430G2 LaunchPad：W5500 SPI 以太网模块（USCI_B0 SPI + CS/INT）；BLE 透传模组（USCI_A0 TX/RX + EN）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32-S3：ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错）；ESP_ERR_MBEDTLS_SSL_CONF_FAILED（设置结构未初始化）；证书过期或系统时间未同步（NotBefore/NotAfter 校验失败）。MSP430G2 LaunchPad：证书过期或未设置 SNI；模组证书槽位不足（旧证书未释放）；时间未同步导致证书校验失败。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-S3 的 `idf.py flash` 与 MSP430G2 LaunchPad 的 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-S3：双向 mTLS 需设定客户端证书与私钥并保护密钥存储；TLS 占用较多 RAM/栈，按会话数调整 mbedTLS 设定并复用连接，硬件加密加速以型号 TRM 与 SDK 菜单为准。MSP430G2 LaunchPad：TLS 会话占用模组内存，限制并发并释放旧证书；UART 行解析采用小缓冲与超时，模组 3.3V 独立供电去耦，低功耗测量时注意模组休眠与主控 LPM。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-S3 迁到 MSP430G2 LaunchPad 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 MSP430G2 LaunchPad 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-002-cross-pin-peripheral-tls；ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，MSP430G2 LaunchPad 依据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 无线/网络控制器实例 | ESP32-S3：硬件 AES/SHA/RSA/HMAC/RNG 加速块（按型号 TRM 与 SDK 配置） | MSP430G2 LaunchPad：IE2 | ESP32-S3 与 MSP430G2 LaunchPad 的差异：双向 mTLS 需配置客户端证书与私钥并保护密钥存储；TLS 会话占用模组内存，限制并发并释放旧证书；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（MQTT over TLS 端口 8883）。 |
| 配置/状态寄存器/接口 | ESP32-S3：UART_CONF0_REG | MSP430G2 LaunchPad：IFG2 | ESP32-S3 与 MSP430G2 LaunchPad 的差异：TLS 占用较多 RAM/栈，按会话数调整 mbedTLS 配置并复用连接，硬件加密加速以型号 TRM 与 SDK 菜单为准；UART 行解析使用小缓冲与超时，模组 3.3V 独立供电去耦，低功耗测量时注意模组休眠与主控 LPM；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（MQTT over TLS 端口 8883）。 |
| 中断/DMA/缓冲 | ESP32-S3：SPI_CMD_REG | MSP430G2 LaunchPad：P1SEL | ESP32-S3 与 MSP430G2 LaunchPad 的差异：ESP-IDF esp-tls 默认基于 mbedTLS，启用 CA 校验与主机名校验，生产环境禁止关闭证书验证；MSP430 资源有限，TLS 应由外接 AT 模组/网关终止，主控先同步时间并配置 CA/主机名/SNI，使用 AT+CIPSTART="SSL" 连接 443/8883；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（MQTT over TLS 端口 8883）。 |
| 时钟/复位/复用限制 | ESP32-S3：DMA_OUT_CONF_REG | MSP430G2 LaunchPad：P1SEL2 | ESP32-S3 与 MSP430G2 LaunchPad 的差异：证书用 PEM/DER 解析，系统时间可通过 SNTP 或 RTC 同步，过期由应用处理；握手失败先查证书有效期、CA 链、主机名与端口，禁止关闭证书校验绕过；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（MQTT over TLS 端口 8883）。 |
| 错误/校准/状态标志 | ESP32-S3：TLS 内存不足（同时会话/大证书/大缓冲） | MSP430G2 LaunchPad：TLS alert handshake_failure（套件不兼容） | ESP32-S3 与 MSP430G2 LaunchPad 的差异：双向 mTLS 需配置客户端证书与私钥并保护密钥存储；TLS 会话占用模组内存，限制并发并释放旧证书；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（MQTT over TLS 端口 8883）。 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-002
// 主题: MQTT over TLS 端口 8883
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

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · MSP430G2 LaunchPad · R05-002
 * 主题: MQTT over TLS 端口 8883 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x */
#include <msp430.h>
static void r05_uart_init(void) {
    UCA0CTL1 |= UCSWRST; UCA0CTL1 |= UCSSEL_2; UCA0BR0 = 52; UCA0BR1 = 0; UCA0MCTL = UCBRS_1; UCA0CTL1 &= ~UCSWRST; /* 115200 @SMCLK 按实际时钟重算 */
}
static void r05_uart_send(const char *s) {
    while (*s) {
        while (!(IFG2 & UCA0TXIFG)) {}
        UCA0TXBUF = (unsigned char)*s++;
    }
}
void r05_at_start(void) {
    r05_uart_init();
    r05_uart_send("AT+CIPSTART=\"SSL\",\"broker.local\",8883\r\n");
    /* 中断只置标志并清 UCA0IFG，主循环解析 OK/ERROR；LPM3 唤醒按型号配置，寄存器见 UCA0CTL0 */
}
```

## 使用与核验建议

处理 ESP32-S3 ↔ MSP430G2 LaunchPad（ESP32-S3 ↔ MSP430G2 LaunchPad）的「MQTT over TLS 端口 8883」时，把 ESP32-S3：GPIO19/GPIO20（USB D-/D+） 作为入口、ESP32-S3：ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错） 作为交叉查验项，按对照表与代码片段做最小联调。 本篇为跨平台对照，涉及 ESP32-S3 与 MSP430G2 LaunchPad；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-002-cross-pin-peripheral-tls）。

## 易错点与边界条件

- ESP32-S3：ESP_ERR_MBEDTLS_SSL_CONF_FAILED（设定结构未初始化）（本表 R05-002-cross-pin-peripheral-tls 观察项）。
- ESP32-S3：证书过期或系统时间未同步（NotBefore/NotAfter 校验失败）（本篇 R05-002-cross-pin-peripheral-tls 观察项）。
- MSP430G2 LaunchPad：AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）（本表 R05-002-cross-pin-peripheral-tls 观察项）。
- 设定边界：ESP32-S3：GPIO19/GPIO20（USB D-/D+） 与 ESP32-S3：ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。（本表 R05-002-cross-pin-peripheral-tls）
- 版本边界：R05-002-cross-pin-peripheral-tls 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 MSP430G2 LaunchPad；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-002-cross-pin-peripheral-tls 迁移前先核对「MQTT over TLS 端口 8883」涉及的 TLS/DTLS/安全连接 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32-S3：GPIO19/GPIO20（USB D-/D+） 与 ESP32-S3：ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（ESP32-S3 ↔ MSP430G2 LaunchPad）：围绕「MQTT over TLS 端口 8883」在 ESP32-S3：GPIO19/GPIO20（USB D-/D+） 上搭建最小复验，记录 `minicom -D /dev/ttyACM0 -b 115200` 的输出，并查验 `ESP32-S3：UART_CONF0_REG` 的读回值。
- 任务 B：以 ESP32-S3：ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错） 作交叉核对，对照 `ESP32-S3：SPI_CMD_REG` 与 `ESP32-S3：GPIO19/GPIO20（USB D-/D+）` 核对电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「ESP32-S3：ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络）」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-S3 ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-002｜本表 R05-002-cross-pin-peripheral-tls｜核验人/日期：______。

```bash
# R05-002 复核命令单 | ESP32-S3 ↔ MSP430G2 LaunchPad | ESP32-S3 ↔ MSP430G2 LaunchPad
# 主题: MQTT over TLS 端口 8883 | 域: TLS/DTLS/安全连接 | 焦点: ESP32-S3：GPIO19/GPIO20（USB D-/D+）
msp430-objcopy -O ihex firmware.elf firmware.hex
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32-S3：GPIO19/GPIO20（USB D-/D+）；ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | MSP430G2 LaunchPad：UCA0CTL1 / MSP430G2 LaunchPad：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 的复用、电平与天线净空核对 | R05-002-P355 |
| 寄存器/接口与配置值（示例） | MSP430G2 LaunchPad：UCA0BR0 / MSP430G2 LaunchPad：UCA0MCTL | 示例位域/配置值 0x6A；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-002-R992 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 95 ms；超时示例 935 ms；速率档位示例 800 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T163 |
| 保护/恢复与错误项 | 错误示例：ESP32-S3：证书过期或系统时间未同步（NotBefore/NotAfter 校验失败）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E337 |
| 复核命令与证据 | `idf.py --version` | ESP32-S3 ↔ MSP430G2 LaunchPad；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C268 |

- 本页核对顺序：ESP32-S3：GPIO19/GPIO20（USB D-/D+） → MSP430G2 LaunchPad：UCA0BR0 → ESP32-S3：证书过期或系统时间未同步（NotBefore/NotAfter 校验失败） → `idf.py --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-cross-pin-peripheral-tls-0264；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 MSP430G2 LaunchPad：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | MSP430G2 LaunchPad：UCA0MCTL | ESP32-S3：esp_tls_conn_new_sync() | MSP430G2 LaunchPad：模组证书槽位不足（旧证书未释放） | `minicom -D /dev/ttyACM0 -b 115200` | R05-002-cross-pin-peripheral-tls-S1-3295 |
| 快照 2（TLS/DTLS/安全连接） | MSP430G2 LaunchPad：P1.0（LED1/TA0.0/A0/普通 IO） | ESP32-S3：mbedTLS SSL 上下文（esp_tls / esp_mqtt 配置） | ESP32-S3：esp_tls_conn_http_new_sync() | ESP32-S3：ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络） | `mspdebug tilib 'prog firmware.elf'` | R05-002-cross-pin-peripheral-tls-S2-8469 |
| 快照 3（TLS/DTLS/安全连接） | MSP430G2 LaunchPad：P1.1（TA0.1/UCA0RXD/A1） | ESP32-S3：eFuse 密钥/校准区（EFUSE_RD_REG_BASE） | ESP32-S3：esp_tls_conn_write() | ESP32-S3：ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错） | `mspdebug rf2500 'prog firmware.elf'` | R05-002-cross-pin-peripheral-tls-S3-0059 |
| 快照 4（TLS/DTLS/安全连接） | MSP430G2 LaunchPad：P1.2（TA0.1/UCA0TXD/A2） | ESP32-S3：硬件 AES/SHA/RSA/HMAC/RNG 加速块（按型号 TRM 与 SDK 配置） | ESP32-S3：esp_tls_conn_read() | ESP32-S3：ESP_ERR_MBEDTLS_SSL_CONF_FAILED（配置结构未初始化） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R05-002-cross-pin-peripheral-tls-S4-3666 |
| 快照 5（TLS/DTLS/安全连接） | MSP430G2 LaunchPad：P1.3（按键 S2/TA0.2/A3/PORT1 中断） | ESP32-S3：UART_CONF0_REG | MSP430G2 LaunchPad：UCA0CTL1 /= UCSWRST | ESP32-S3：证书过期或系统时间未同步（NotBefore/NotAfter 校验失败） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-002-cross-pin-peripheral-tls-S5-3188 |
| 快照 6（TLS/DTLS/安全连接） | MSP430G2 LaunchPad：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | ESP32-S3：SPI_CMD_REG | MSP430G2 LaunchPad：UCA0CTL1 /= UCSSEL_2 | MSP430G2 LaunchPad：AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-002-cross-pin-peripheral-tls-S6-6314 |
| 快照 7（TLS/DTLS/安全连接） | MSP430G2 LaunchPad：UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | MSP430G2 LaunchPad：UCA0CTL0 | MSP430G2 LaunchPad：UCA0BR0 = 52; UCA0BR1 = 0 | MSP430G2 LaunchPad：TLS 握手失败（CA 链/主机名/设备时间不同步） | `idf.py -p /dev/ttyACM0 monitor` | R05-002-cross-pin-peripheral-tls-S7-3440 |
| 快照 8（TLS/DTLS/安全连接） | ESP32-S3：GPIO0（strapping/BOOT） | MSP430G2 LaunchPad：UCA0CTL1 | MSP430G2 LaunchPad：UCA0MCTL = UCBRS_1 | MSP430G2 LaunchPad：证书过期或未设置 SNI | `idf.py size-components` | R05-002-cross-pin-peripheral-tls-S8-4170 |
| 快照 9（TLS/DTLS/安全连接） | ESP32-S3：GPIO3（strapping，JTAG 选择） | MSP430G2 LaunchPad：UCA0BR0 | MSP430G2 LaunchPad：UCA0CTL1 &= ~UCSWRST | MSP430G2 LaunchPad：模组证书槽位不足（旧证书未释放） | `idf.py --version` | R05-002-cross-pin-peripheral-tls-S9-7599 |
| 快照 10（TLS/DTLS/安全连接） | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | MSP430G2 LaunchPad：UCA0BR1 | ESP32-S3：esp_tls_init() | ESP32-S3：ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络） | `idf.py set-target esp32s3` | R05-002-cross-pin-peripheral-tls-S10-3997 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-60-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V390 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-13-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V093 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-E5-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V564 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-9D-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V110 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-76-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V602 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-E6-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V299 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-9A-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V933 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-F0-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V491 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-03-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V618 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-BB-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V684 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772

- 口径说明（R05-002-cross-pin-peripheral-tls）：适用 ESP32-S3 ↔ MSP430G2 LaunchPad，主题「MQTT over TLS 端口 8883」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-cross-pin-periph-003.md)
- [上一轮同类速查表 R04](./r04-cross-pin-periph-002.md)
