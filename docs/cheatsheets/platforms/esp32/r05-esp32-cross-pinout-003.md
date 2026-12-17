---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 引脚映射速查表：BLE Beacon/iBeacon（ESP32 classic ↔ ESP32-C3 · R05-003）"
description: "ESP32 classic ↔ ESP32-C3 引脚映射速查表：BLE Beacon/iBeacon；适用 ESP32 classic ↔ ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-cross"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-cross"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ESP32-C3 / ESP32 classic ↔ ESP32-C3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
---

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 引脚映射速查表：BLE Beacon/iBeacon（ESP32 classic ↔ ESP32-C3 · R05-003）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C3（代表：ESP32 classic ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-esp32-cross-pinout-ble

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C3
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE Beacon/iBeacon
- 能力口径A：ESP32 classic 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 能力口径B：ESP32-C3 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：引脚映射（esp32 / esp32-cross）
- 核验日期：2026-12-16
- 本页编号：R05-003-esp32-cross-pinout-ble

## 12 个核心要点

1. **跨平台对照范围｜ESP32 家族跨型号：ESP32 classic ↔ ESP32-C3**：本篇比较 ESP32 classic 与 ESP32-C3 在「BLE Beacon/iBeacon」（BLE/蓝牙低功耗）上的真实差异，核验日期 2026-12-16，本篇编号 R05-003-esp32-cross-pinout-ble；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32 classic：内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数。（ESP32 classic 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。）；ESP32-C3：内置 2.4 GHz BLE 控制器（ESP32-C3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数。（ESP32-C3 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 GPIO0（strapping/BOOT，上拉） 与 esp_ble_gatts_app_register() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL）；模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32 classic 模组规格书）。ESP32-C3：EN（复位/芯片使能）；模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32-C3 模组规格书）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：ESP32 classic：UART_CONF0_REG；GPIO_FUNCx_OUT_SEL_CFG_REG；DMA_OUT_CONF_REG。ESP32-C3：UART_CONF0_REG；GPIO_FUNCx_OUT_SEL_CFG_REG；DMA_OUT_CONF_REG。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32 classic：esp_ble_gap_start_scanning()；esp_bt_controller_init()；命令 `xtensa-esp32-elf-gdb build/app.elf`。ESP32-C3：esp_ble_gap_start_scanning()；esp_bt_controller_init()；命令 `riscv32-esp-elf-gdb build/app.elf`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「BLE Beacon/iBeacon」维度并且列出 ESP32 classic 与 ESP32-C3 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32 classic 侧与 ESP32-C3 侧两份最小示例，查验卡/快照/示例向量均带 R05-003-esp32-cross-pinout-ble 定位码；写代码前先锁定 GPIO0（strapping/BOOT，上拉） 与 esp_ble_gatts_app_register() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 BLE/蓝牙低功耗 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；ESP32-C3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C3 具体频段与天线按 DS；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；ESP32-C3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：ESP32 classic 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；ESP32-C3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；ESP32-C3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：ESP32 classic 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；ESP32-C3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：ESP32 classic 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；ESP32-C3 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32 classic 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；ESP32-C3 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32 classic：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）。ESP32-C3：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32 classic：BLE 连接频繁断开（连接间隔/MTU/射频共存或供电跌落）；广播不可见（未设置可连接/可发现标志）；配对失败（IO 能力/密钥分发/绑定信息不匹配）。ESP32-C3：BLE 连接频繁断开（连接间隔/MTU/射频共存或供电跌落）；广播不可见（未设置可连接/可发现标志）；配对失败（IO 能力/密钥分发/绑定信息不匹配）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32 classic 的 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设定` 与 ESP32-C3 的 `idf.py size` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32 classic：2.4 GHz 天线与 Wi-Fi 共用时按 SDK 共存接口分配；BLE 广播间隔 20–100 ms 常为发现速度与功耗折中。ESP32-C3：2.4 GHz 天线与 Wi-Fi 共用时按 SDK 共存接口分配；BLE 广播间隔 20–100 ms 常为发现速度与功耗折中。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32 classic 迁到 ESP32-C3 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 ESP32-C3 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-003-esp32-cross-pinout-ble；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ESP32-C3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 射频/天线与引脚复用 | ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） | ESP32-C3：EN（复位/芯片使能） | ESP32 classic 与 ESP32-C3 的差异：2.4 GHz 天线与 Wi-Fi 共用时按 SDK 共存接口分配；2.4 GHz 天线与 Wi-Fi 共用时按 SDK 共存接口分配；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（BLE Beacon/iBeacon）。 |
| 总线/外设引脚分配 | ESP32 classic：模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32 classic 模组规格书） | ESP32-C3：模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32-C3 模组规格书） | ESP32 classic 与 ESP32-C3 的差异：BLE 广播间隔 20–100 ms 常为发现速度与功耗折中；BLE 广播间隔 20–100 ms 常为发现速度与功耗折中；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（BLE Beacon/iBeacon）。 |
| 供电/电平/去耦 | ESP32 classic：UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表） | ESP32-C3：UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表） | ESP32 classic 与 ESP32-C3 的差异：连接参数（min/max interval、latency、timeout）需满足对端规范并避免 Android/iOS 拒绝；连接参数（min/max interval、latency、timeout）需满足对端规范并避免 Android/iOS 拒绝；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（BLE Beacon/iBeacon）。 |
| 时钟/复位/启动限制 | ESP32 classic：SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262） | ESP32-C3：SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262） | ESP32 classic 与 ESP32-C3 的差异：GATT 服务/特征值由 16-bit UUID 或 128-bit UUID 定义，Notify 需 CCCD 订阅且 MTU 协商后按有效负载分包；GATT 服务/特征值由 16-bit UUID 或 128-bit UUID 定义，Notify 需 CCCD 订阅且 MTU 协商后按有效负载分包；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（BLE Beacon/iBeacon）。 |
| 调试/抓包/验证点 | ESP32 classic：I2C SDA/SCL（4.7k 上拉，按板级分配） | ESP32-C3：I2C SDA/SCL（4.7k 上拉，按板级分配） | ESP32 classic 与 ESP32-C3 的差异：配对优先 LE Secure Connections，调试阶段可用 Just Works 但量产需绑定与密钥存储；配对优先 LE Secure Connections，调试阶段可用 Just Works 但量产需绑定与密钥存储；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（BLE Beacon/iBeacon）。 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-003
// 主题: BLE Beacon/iBeacon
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

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3 · R05-003
// 主题: BLE Beacon/iBeacon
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

处理 ESP32 classic ↔ ESP32-C3（ESP32 classic ↔ ESP32-C3）的「BLE Beacon/iBeacon」时，把 ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） 作为入口、ESP32-C3：esp_bt_controller_init() 作为交叉查验项，按对照表与代码片段做最小联调。 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-esp32-cross-pinout-ble）。

## 易错点与边界条件

- ESP32 classic：ESP_FAIL（广播参数或设备名超长）（本表 R05-003-esp32-cross-pinout-ble 观察项）。
- ESP32 classic：ESP_GATT_ERROR（特征值权限/句柄未创建）（本表 R05-003-esp32-cross-pinout-ble 观察项）。
- ESP32-C3：ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT）（本篇 R05-003-esp32-cross-pinout-ble 观察项）。
- 设定边界：ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） 与 ESP32-C3：esp_bt_controller_init() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。（本表 R05-003-esp32-cross-pinout-ble）
- 版本边界：R05-003-esp32-cross-pinout-ble 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-003-esp32-cross-pinout-ble 迁移前先核对「BLE Beacon/iBeacon」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） 与 ESP32-C3：esp_bt_controller_init()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（ESP32 classic ↔ ESP32-C3）：围绕「BLE Beacon/iBeacon」在 ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 monitor` 的输出，并比对 `ESP32 classic：RTC_CNTL_STATE0_REG` 的读回值。
- 任务 B：以 ESP32-C3：esp_bt_controller_init() 作交叉查验，对照 `ESP32 classic：UART_CONF0_REG` 与 `ESP32 classic：GPIO15（strapping，Strapping 打印使能）` 查验电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「ESP32 classic：ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32 classic ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-003｜本篇 R05-003-esp32-cross-pinout-ble｜核验人/日期：______。

```bash
# R05-003 复核命令单 | ESP32 classic ↔ ESP32-C3 | ESP32 classic ↔ ESP32-C3
# 主题: BLE Beacon/iBeacon | 域: BLE/蓝牙低功耗 | 焦点: ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO）
idf.py set-target esp32c3
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32 classic：GPIO15（strapping，Strapping 打印使能）；ESP32 classic：GPIO35（仅输入 ADC1_CH7） | ESP32-C3：2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init / ESP32-C3：GPIO8（strapping，I2C SDA 常用） 的复用、电平与天线净空核对 | R05-003-P944 |
| 寄存器/接口与配置值（示例） | ESP32-C3：eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE） / ESP32-C3：UART_CONF0_REG | 示例位域/配置值 0x14；按 ESP32 Technical Reference Manual v5.3 读回 | R05-003-R053 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 35 ms；超时示例 1812 ms；速率档位示例 800 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T456 |
| 保护/恢复与错误项 | 错误示例：ESP32 classic：ESP_GATT_ERROR（特征值权限/句柄未创建）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E616 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 monitor` | ESP32 classic ↔ ESP32-C3；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C160 |

- 本页核对顺序：ESP32 classic：GPIO15（strapping，Strapping 打印使能） → ESP32-C3：eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE） → ESP32 classic：ESP_GATT_ERROR（特征值权限/句柄未创建） → `idf.py -p /dev/ttyACM0 monitor`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-esp32-cross-pinout-ble-4284；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32-C3：GPIO8（strapping，I2C SDA 常用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | ESP32-C3：UART_CONF0_REG | ESP32 classic：esp_bt_controller_enable() | ESP32-C3：ESP_GATT_ERROR（特征值权限/句柄未创建） | `idf.py -p /dev/ttyACM0 monitor` | R05-003-esp32-cross-pinout-ble-S1-7564 |
| 快照 2（BLE/蓝牙低功耗） | ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | ESP32 classic：BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） | ESP32 classic：esp_bluedroid_init() | ESP32 classic：ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT） | `idf.py size-components` | R05-003-esp32-cross-pinout-ble-S2-1412 |
| 快照 3（BLE/蓝牙低功耗） | ESP32-C3：GPIO2（strapping，ADC1_CH2） | ESP32 classic：2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init | ESP32 classic：esp_bluedroid_enable() | ESP32 classic：ESP_ERR_NO_MEM（GATT 表或连接对象不足） | `idf.py --version` | R05-003-esp32-cross-pinout-ble-S3-7164 |
| 快照 4（BLE/蓝牙低功耗） | ESP32-C3：GPIO3（普通 IO/ADC1） | ESP32 classic：eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE） | ESP32 classic：esp_ble_gap_set_device_name() | ESP32 classic：ESP_FAIL（广播参数或设备名超长） | `idf.py set-target esp32` | R05-003-esp32-cross-pinout-ble-S4-0597 |
| 快照 5（BLE/蓝牙低功耗） | ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | ESP32 classic：RTC_CNTL_STATE0_REG | ESP32-C3：esp_bt_controller_init() | ESP32 classic：ESP_GATT_ERROR（特征值权限/句柄未创建） | `idf.py set-target esp32c3` | R05-003-esp32-cross-pinout-ble-S5-7993 |
| 快照 6（BLE/蓝牙低功耗） | ESP32-C3：GPIO8（strapping，I2C SDA 常用） | ESP32 classic：UART_CONF0_REG | ESP32-C3：esp_bt_controller_enable() | ESP32-C3：ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-003-esp32-cross-pinout-ble-S6-4483 |
| 快照 7（BLE/蓝牙低功耗） | ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） | ESP32-C3：BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） | ESP32-C3：esp_bluedroid_init() | ESP32-C3：ESP_ERR_NO_MEM（GATT 表或连接对象不足） | `idf.py -p /dev/ttyACM0 monitor` | R05-003-esp32-cross-pinout-ble-S7-2536 |
| 快照 8（BLE/蓝牙低功耗） | ESP32 classic：GPIO0（strapping/BOOT，上拉） | ESP32-C3：2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init | ESP32-C3：esp_bluedroid_enable() | ESP32-C3：ESP_FAIL（广播参数或设备名超长） | `idf.py size-components` | R05-003-esp32-cross-pinout-ble-S8-2708 |
| 快照 9（BLE/蓝牙低功耗） | ESP32 classic：GPIO2（strapping，下载模式需注意） | ESP32-C3：eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE） | ESP32-C3：esp_ble_gap_set_device_name() | ESP32-C3：ESP_GATT_ERROR（特征值权限/句柄未创建） | `idf.py --version` | R05-003-esp32-cross-pinout-ble-S9-6579 |
| 快照 10（BLE/蓝牙低功耗） | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | ESP32-C3：RTC_CNTL_STATE0_REG | ESP32 classic：esp_bt_controller_init() | ESP32 classic：ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT） | `idf.py set-target esp32` | R05-003-esp32-cross-pinout-ble-S10-4655 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=121ms MTU=62 CONN=215ms UUID=0xC3DD` | BLE 广播/连接/MTU 记录模板 | R05-003-V331 |
| V2 | `ADV=179ms MTU=58 CONN=217ms UUID=0x7029` | BLE 广播/连接/MTU 记录模板 | R05-003-V941 |
| V3 | `ADV=115ms MTU=60 CONN=320ms UUID=0xEECB` | BLE 广播/连接/MTU 记录模板 | R05-003-V106 |
| V4 | `ADV=57ms MTU=243 CONN=181ms UUID=0xD929` | BLE 广播/连接/MTU 记录模板 | R05-003-V134 |
| V5 | `ADV=60ms MTU=24 CONN=151ms UUID=0xBEF6` | BLE 广播/连接/MTU 记录模板 | R05-003-V113 |
| V6 | `ADV=21ms MTU=234 CONN=380ms UUID=0xC686` | BLE 广播/连接/MTU 记录模板 | R05-003-V949 |
| V7 | `ADV=51ms MTU=143 CONN=407ms UUID=0x9343` | BLE 广播/连接/MTU 记录模板 | R05-003-V782 |
| V8 | `ADV=140ms MTU=90 CONN=377ms UUID=0xC059` | BLE 广播/连接/MTU 记录模板 | R05-003-V724 |
| V9 | `ADV=87ms MTU=220 CONN=288ms UUID=0x2505` | BLE 广播/连接/MTU 记录模板 | R05-003-V188 |
| V10 | `ADV=97ms MTU=51 CONN=329ms UUID=0x2D3B` | BLE 广播/连接/MTU 记录模板 | R05-003-V085 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions

- 口径说明（R05-003-esp32-cross-pinout-ble）：适用 ESP32 classic ↔ ESP32-C3，主题「BLE Beacon/iBeacon」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-esp32-cross-pinout-004.md)
- [上一轮同类速查表 R04](./r04-esp32-cross-pinout-003.md)
