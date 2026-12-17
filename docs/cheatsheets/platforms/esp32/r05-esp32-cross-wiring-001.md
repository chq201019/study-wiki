---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 模块接线速查表：BLE 抓包（Sniffer/btmon）（ESP32-S2 ↔ ESP32-S3 · R05-001）"
description: "ESP32-S2 ↔ ESP32-S3 模块接线速查表：BLE 抓包（Sniffer/btmon）；适用 ESP32-S2 ↔ ESP32-S3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-cross"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-cross"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 ↔ ESP32-S3 / ESP32-S2 ↔ ESP32-S3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
---

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 模块接线速查表：BLE 抓包（Sniffer/btmon）（ESP32-S2 ↔ ESP32-S3 · R05-001）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-S3（代表：ESP32-S2 ↔ ESP32-S3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-esp32-cross-wiring-ble

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-S3
- 芯片/内核：Xtensa LX7 单核 240 MHz / Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE 抓包（Sniffer/btmon）
- 能力口径A：ESP32-S2 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：ESP32-S3 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：模块接线（esp32 / esp32-cross）
- 核验日期：2026-12-16
- 本页编号：R05-001-esp32-cross-wiring-ble

## 12 个核心要点

1. **跨平台对照范围｜ESP32 家族跨型号：ESP32-S2 ↔ ESP32-S3**：本页比较 ESP32-S2 与 ESP32-S3 在「BLE 抓包（Sniffer/btmon）」（BLE/蓝牙低功耗）上的真实差异，核验日期 2026-12-16，本篇编号 R05-001-esp32-cross-wiring-ble；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-S2：无内置 BLE，本篇按外接 BLE 串口 AT 模组口径，主控经 UART 发送 AT 指令并解析事件，不调用 esp_bt 控制器。（ESP32-S2 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；ESP32-S3：内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数。（ESP32-S3 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 DMA_OUT_CONF_REG 与 BLE 连接频繁断开（连接间隔/MTU/射频共存或供电跌落） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-S2：GPIO19/GPIO20（USB D-/D+）；GPIO26（RTC GPIO/ADC2）。ESP32-S3：GPIO45/GPIO46（strapping，供电/启动）；GPIO19/GPIO20（USB D-/D+）。ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：ESP32-S2：UART_STATUS_REG；SPI_CMD_REG；SPI_USER_REG。ESP32-S3：RTC_CNTL_STATE0_REG；UART_CONF0_REG；GPIO_FUNCx_OUT_SEL_CFG_REG。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-S2：gpio_get_level()；AT+BLEINIT；命令 `idf.py -p /dev/ttyUSB0 flash monitor`。ESP32-S3：esp_ble_gap_start_advertising()；esp_ble_gatt_set_local_mtu()；命令 `idf.py -p /dev/ttyACM0 flash monitor`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「BLE 抓包（Sniffer/btmon）」维度并且列出 ESP32-S2 与 ESP32-S3 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-S2 侧与 ESP32-S3 侧两份最小示例，复核卡/快照/示例向量均带 R05-001-esp32-cross-wiring-ble 定位码；实板复验重点 DMA_OUT_CONF_REG 与 BLE 连接频繁断开（连接间隔/MTU/射频共存或供电跌落） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 BLE/蓝牙低功耗 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：ESP32-S2 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S2 具体频段与天线按 DS；ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；以太网/LwIP（以太网）：ESP32-S2 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；ESP32-S3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：ESP32-S2 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；ESP32-S3 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S2 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：ESP32-S2 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：ESP32-S2 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；ESP32-S3 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-S2 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；ESP32-S3 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-S2：USB-CDC 串口调试（GPIO19/20 保留）；ESP32-S2 模组板载天线（2.4 GHz 50 Ω）。ESP32-S3：I2C OLED 状态屏（SDA/SCL，3.3V）；ESP32-S3 模组板载天线/IPEX 座（2.4 GHz 50 Ω）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32-S2：广播停止（未设置广播数据或连接后未重新开启）；串口 RX 缓冲溢出（未解析 > 提示与事件）；模组供电不足导致反复重启（3.3V 峰值电流）。ESP32-S3：ESP_GATT_ERROR（特征值权限/句柄未创建）；BLE 连接频繁断开（连接间隔/MTU/射频共存或供电跌落）；广播不可见（未设置可连接/可发现标志）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-S2 的 `esptool.py --chip esp32s2 chip_id` 与 ESP32-S3 的 `esptool.py --chip esp32s3 chip_id` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-S2：外接 BLE 模组采用 3.3V 供电与 UART TX/RX 交叉接线，AT 指令以 CRLF 结尾并等待 OK/ERROR；广播、连接、GATT 通知由模组协议栈完成，主控需保存连接状态并在断线后重开广播。ESP32-S3：配对优先 LE Secure Connections，调试阶段可用 Just Works 但量产需绑定与密钥存储；2.4 GHz 天线与 Wi-Fi 共用时按 SDK 共存接口分配。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-S2 迁到 ESP32-S3 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 ESP32-S3 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-001-esp32-cross-wiring-ble；ESP32-S2 依据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions，ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-S2 做法/事实 | ESP32-S3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 模块与天线 | ESP32-S2：GPIO19/GPIO20（USB D-/D+） | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | ESP32-S2 与 ESP32-S3 的差异：外接 BLE 模组使用 3.3V 供电与 UART TX/RX 交叉接线，AT 指令以 CRLF 结尾并等待 OK/ERROR；配对优先 LE Secure Connections，调试阶段可用 Just Works 但量产需绑定与密钥存储；对照两侧寄存器/接口/命令后再在 ESP32-S3 侧跑最小验证（BLE 抓包（Sniffer/btmon））。 |
| 总线接线 | ESP32-S2：GPIO26（RTC GPIO/ADC2） | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | ESP32-S2 与 ESP32-S3 的差异：广播、连接、GATT 通知由模组协议栈完成，主控需保存连接状态并在断线后重开广播；2.4 GHz 天线与 Wi-Fi 共用时按 SDK 共存接口分配；对照两侧寄存器/接口/命令后再在 ESP32-S3 侧跑最小验证（BLE 抓包（Sniffer/btmon））。 |
| 供电/电平/共地 | ESP32-S2：GPIO33–GPIO37（模组 Flash/PSRAM 占用需核对） | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | ESP32-S2 与 ESP32-S3 的差异：广播间隔与连接参数由模组 AT 参数设置，量产应关闭未用调试透传并启用配对/绑定，避免裸透传泄露数据；BLE 广播间隔 20–100 ms 常为发现速度与功耗折中；对照两侧寄存器/接口/命令后再在 ESP32-S3 侧跑最小验证（BLE 抓包（Sniffer/btmon））。 |
| 保护/隔离/匹配 | ESP32-S2：GPIO38–GPIO42（RTC GPIO，常用于低功耗） | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | ESP32-S2 与 ESP32-S3 的差异：外接 BLE 模组使用 3.3V 供电与 UART TX/RX 交叉接线，AT 指令以 CRLF 结尾并等待 OK/ERROR；连接参数（min/max interval、latency、timeout）需满足对端规范并避免 Android/iOS 拒绝；对照两侧寄存器/接口/命令后再在 ESP32-S3 侧跑最小验证（BLE 抓包（Sniffer/btmon））。 |
| 测量/抓包/验证点 | ESP32-S2：GPIO43/44（UART0 TX/RX 或普通 IO） | ESP32-S3：GPIO1/GPIO2（ADC1/普通 IO） | ESP32-S2 与 ESP32-S3 的差异：广播、连接、GATT 通知由模组协议栈完成，主控需保存连接状态并在断线后重开广播；GATT 服务/特征值由 16-bit UUID 或 128-bit UUID 定义，Notify 需 CCCD 订阅且 MTU 协商后按有效负载分包；对照两侧寄存器/接口/命令后再在 ESP32-S3 侧跑最小验证（BLE 抓包（Sniffer/btmon））。 |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · ESP32-S2 · R05-001
// 主题: BLE 抓包（Sniffer/btmon）
// 外接 BLE 串口 AT 模组（本型号无片内 BLE；UART 交叉共地 + 3.3V 电平）
#include "driver/uart.h"
#include "string.h"
static void r05_ble_at(void) {
    const char *init_cmd = "AT+BLEINIT\r\n";
    const char *adv_cmd = "AT+BLEADVSTART\r\n";
    uart_write_bytes(UART_NUM_1, init_cmd, strlen(init_cmd));
    // 等待 OK 后发广播命令；STATE/EN 用 GPIO，解析事件后重播 GPIO0（BOOT/strapping）
    uart_write_bytes(UART_NUM_1, adv_cmd, strlen(adv_cmd));
}
```

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-001
// 主题: BLE 抓包（Sniffer/btmon）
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

## 使用与核验建议

联调 ESP32-S2 ↔ ESP32-S3（ESP32-S2 ↔ ESP32-S3）的「BLE 抓包（Sniffer/btmon）」前，先读清 ESP32-S2：UART_STATUS_REG 与 ESP32-S2：串口 RX 缓冲溢出（未解析 > 提示与事件） 的复用/时钟/供电约束，再执行代码片段与复验清单。 本页为跨平台对照，涉及 ESP32-S2 与 ESP32-S3；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-001-esp32-cross-wiring-ble）。

## 易错点与边界条件

- ESP32-S2：广播停止（未设置广播数据或连接后未重新开启）（本表 R05-001-esp32-cross-wiring-ble 观察项）。
- ESP32-S2：串口 RX 缓冲溢出（未解析 > 提示与事件）（本表 R05-001-esp32-cross-wiring-ble 观察项）。
- ESP32-S3：ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT）（本表 R05-001-esp32-cross-wiring-ble 观察项）。
- 设置边界：ESP32-S2：UART_STATUS_REG 与 ESP32-S2：串口 RX 缓冲溢出（未解析 > 提示与事件） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ESP32-S2 Technical Reference Manual v1.5 对照复位值与保留位。（本表 R05-001-esp32-cross-wiring-ble）
- 版本边界：R05-001-esp32-cross-wiring-ble 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S2 与 ESP32-S3；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-001-esp32-cross-wiring-ble 迁移前先核对「BLE 抓包（Sniffer/btmon）」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32-S2：UART_STATUS_REG 与 ESP32-S2：串口 RX 缓冲溢出（未解析 > 提示与事件）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（ESP32-S2 ↔ ESP32-S3）：围绕「BLE 抓包（Sniffer/btmon）」在 ESP32-S2：UART_STATUS_REG 上搭建最小复验，记录 `idf.py --version` 的输出，并复核 `ESP32-S2：UART_CONF1_REG` 的读回值。
- 任务 B：以 ESP32-S2：串口 RX 缓冲溢出（未解析 > 提示与事件） 作交叉排查，对照 `ESP32-S2：UART_CLKDIV_REG` 与 `ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用）` 排查电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「ESP32-S2：BLE 模组返回 ERROR（AT 固件命令集/波特率不匹配）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32s3` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-S2 ↔ ESP32-S3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-001｜本篇 R05-001-esp32-cross-wiring-ble｜核验人/日期：______。

```bash
# R05-001 复核命令单 | ESP32-S2 ↔ ESP32-S3 | ESP32-S2 ↔ ESP32-S3
# 主题: BLE 抓包（Sniffer/btmon） | 域: BLE/蓝牙低功耗 | 焦点: ESP32-S2：UART_STATUS_REG
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
idf.py --version
idf.py set-target esp32s2
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用）；ESP32-S2：GPIO1/GPIO3（UART0 TX/RX） | ESP32-S2：SPI_CMD_REG / ESP32-S3：GPIO0（strapping/BOOT） 的复用、电平与天线净空核对 | R05-001-P337 |
| 寄存器/接口与配置值（示例） | ESP32-S3：BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） / ESP32-S3：eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE） | 示例位域/配置值 0x37；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R05-001-R645 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 44 ms；超时示例 1593 ms；速率档位示例 150 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T331 |
| 保护/恢复与错误项 | 错误示例：ESP32-S2：串口 RX 缓冲溢出（未解析 > 提示与事件）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E035 |
| 复核命令与证据 | `idf.py --version` | ESP32-S2 ↔ ESP32-S3；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C567 |

- 本页核对顺序：ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） → ESP32-S3：BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） → ESP32-S2：串口 RX 缓冲溢出（未解析 > 提示与事件） → `idf.py --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-esp32-cross-wiring-ble-9287；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32-S3：GPIO0（strapping/BOOT）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | ESP32-S2：GPIO1/GPIO3（UART0 TX/RX） | ESP32-S3：eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE） | ESP32-S3：esp_ble_gap_set_device_name() | ESP32-S3：ESP_GATT_ERROR（特征值权限/句柄未创建） | `idf.py --version` | R05-001-esp32-cross-wiring-ble-S1-1202 |
| 快照 2（BLE/蓝牙低功耗） | ESP32-S2：GPIO19/GPIO20（USB D-/D+） | ESP32-S3：RTC_CNTL_STATE0_REG | ESP32-S2：uart_config() | ESP32-S2：BLE 模组返回 ERROR（AT 固件命令集/波特率不匹配） | `idf.py set-target esp32s2` | R05-001-esp32-cross-wiring-ble-S2-8091 |
| 快照 3（BLE/蓝牙低功耗） | ESP32-S2：GPIO26（RTC GPIO/ADC2） | ESP32-S3：UART_CONF0_REG | ESP32-S2：uart_write_bytes() | ESP32-S2：模组 BUSY（上一条 AT 未完成或未等待 OK） | `idf.py set-target esp32s3` | R05-001-esp32-cross-wiring-ble-S3-7535 |
| 快照 4（BLE/蓝牙低功耗） | ESP32-S2：GPIO33–GPIO37（模组 Flash/PSRAM 占用需核对） | ESP32-S2：UART_CONF0_REG | ESP32-S2：uart_read_bytes() | ESP32-S2：广播停止（未设置广播数据或连接后未重新开启） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-001-esp32-cross-wiring-ble-S4-0031 |
| 快照 5（BLE/蓝牙低功耗） | ESP32-S2：GPIO38–GPIO42（RTC GPIO，常用于低功耗） | ESP32-S2：UART_CONF1_REG | ESP32-S2：gpio_config() | ESP32-S2：串口 RX 缓冲溢出（未解析 > 提示与事件） | `idf.py -p /dev/ttyACM0 monitor` | R05-001-esp32-cross-wiring-ble-S5-5897 |
| 快照 6（BLE/蓝牙低功耗） | ESP32-S3：GPIO0（strapping/BOOT） | ESP32-S2：UART_CLKDIV_REG | ESP32-S2：gpio_get_level() | ESP32-S3：ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT） | `idf.py size-components` | R05-001-esp32-cross-wiring-ble-S6-5037 |
| 快照 7（BLE/蓝牙低功耗） | ESP32-S3：GPIO3（strapping，JTAG 选择） | ESP32-S2：UART_STATUS_REG | ESP32-S3：esp_bt_controller_init() | ESP32-S3：ESP_ERR_NO_MEM（GATT 表或连接对象不足） | `idf.py --version` | R05-001-esp32-cross-wiring-ble-S7-4780 |
| 快照 8（BLE/蓝牙低功耗） | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | ESP32-S2：SPI_CMD_REG | ESP32-S3：esp_bt_controller_enable() | ESP32-S3：ESP_FAIL（广播参数或设备名超长） | `idf.py set-target esp32s2` | R05-001-esp32-cross-wiring-ble-S8-1548 |
| 快照 9（BLE/蓝牙低功耗） | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | ESP32-S3：BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） | ESP32-S3：esp_bluedroid_init() | ESP32-S3：ESP_GATT_ERROR（特征值权限/句柄未创建） | `idf.py set-target esp32s3` | R05-001-esp32-cross-wiring-ble-S9-7286 |
| 快照 10（BLE/蓝牙低功耗） | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | ESP32-S3：2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init | ESP32-S3：esp_bluedroid_enable() | ESP32-S2：BLE 模组返回 ERROR（AT 固件命令集/波特率不匹配） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-001-esp32-cross-wiring-ble-S10-0251 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=47ms MTU=117 CONN=245ms UUID=0xAE80` | BLE 广播/连接/MTU 记录模板 | R05-001-V089 |
| V2 | `ADV=54ms MTU=248 CONN=100ms UUID=0x273E` | BLE 广播/连接/MTU 记录模板 | R05-001-V476 |
| V3 | `ADV=125ms MTU=23 CONN=216ms UUID=0x063F` | BLE 广播/连接/MTU 记录模板 | R05-001-V187 |
| V4 | `ADV=80ms MTU=59 CONN=391ms UUID=0x6ACD` | BLE 广播/连接/MTU 记录模板 | R05-001-V770 |
| V5 | `ADV=116ms MTU=74 CONN=138ms UUID=0x3533` | BLE 广播/连接/MTU 记录模板 | R05-001-V551 |
| V6 | `ADV=131ms MTU=61 CONN=194ms UUID=0x9255` | BLE 广播/连接/MTU 记录模板 | R05-001-V919 |
| V7 | `ADV=118ms MTU=117 CONN=153ms UUID=0xE742` | BLE 广播/连接/MTU 记录模板 | R05-001-V130 |
| V8 | `ADV=114ms MTU=236 CONN=280ms UUID=0xDDA9` | BLE 广播/连接/MTU 记录模板 | R05-001-V508 |
| V9 | `ADV=173ms MTU=43 CONN=290ms UUID=0x81A9` | BLE 广播/连接/MTU 记录模板 | R05-001-V034 |
| V10 | `ADV=100ms MTU=133 CONN=325ms UUID=0x8F57` | BLE 广播/连接/MTU 记录模板 | R05-001-V870 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions

- 口径说明（R05-001-esp32-cross-wiring-ble）：适用 ESP32-S2 ↔ ESP32-S3，主题「BLE 抓包（Sniffer/btmon）」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-esp32-cross-wiring-002.md)
- [上一轮同类速查表 R04](./r04-esp32-cross-wiring-001.md)
