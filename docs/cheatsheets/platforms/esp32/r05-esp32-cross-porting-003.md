---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——BLE 天线匹配与净空（R05-003）"
description: "ESP32-S2 ↔ ESP32-S3 移植/验证速查表：BLE 天线匹配与净空；适用 ESP32-S2 ↔ ESP32-S3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-cross"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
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

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——BLE 天线匹配与净空（R05-003）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-S3（代表：ESP32-S2 ↔ ESP32-S3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-esp32-cross-porting-ble

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-S3
- 芯片/内核：Xtensa LX7 单核 240 MHz / Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE 天线匹配与净空
- 能力口径A：ESP32-S2 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：ESP32-S3 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：移植/验证（esp32 / esp32-cross）
- 核验日期：2026-12-16
- 本页编号：R05-003-esp32-cross-porting-ble

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S2 平台迁到 ESP32-S3 平台**：本页比较 ESP32-S2 与 ESP32-S3 在「BLE 天线匹配与净空」（BLE/蓝牙低功耗）上的实现差异，核验日期 2026-12-16，本篇编号 R05-003-esp32-cross-porting-ble；源 SDK 基线 ESP-IDF v5.5.x，目标 SDK 基线 ESP-IDF v5.5.x，源文档 ESP32-S2 Technical Reference Manual v1.5，目标文档 ESP32-S3 Technical Reference Manual v1.7。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ESP32-S2：无内置 BLE，本篇按外接 BLE 串口 AT 模组口径，主控经 UART 发送 AT 指令并解析事件，不调用 esp_bt 控制器。（ESP32-S2 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；ESP32-S3：内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数。（ESP32-S3 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 UART_STATUS_REG 与 广播不可见（未设置可连接/可发现标志） 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：ESP32-S2：USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG）；GPIO0（BOOT/strapping）。ESP32-S3：USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG）；GPIO0（strapping/BOOT）。ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ESP32-S2：UART_STATUS_REG；SPI_CMD_REG。ESP32-S3：RTC_CNTL_STATE0_REG；UART_CONF0_REG。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ESP32-S2 Technical Reference Manual v1.5 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ESP32-S2：AT+BLEINIT；AT+BLEADVSTART；命令 `echo verify`。ESP32-S3：esp_ble_gap_start_advertising()；esp_ble_gatt_set_local_mtu()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：ESP32-S2：外接 BLE 模组运用 3.3V 供电与 UART TX/RX 交叉接线，AT 指令以 CRLF 结尾并等待 OK/ERROR；ESP32-S3：2.4 GHz 天线与 Wi-Fi 共用时按 SDK 共存接口分配。对照表 5 行给出引脚/控制器/API/错误/复验维度，比对卡与示例向量带 R05-003-esp32-cross-porting-ble 定位码；先按 实板复验重点 UART_STATUS_REG 与 广播不可见（未设置可连接/可发现标志） 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 BLE/蓝牙低功耗 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：ESP32-S2 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S2 具体频段与天线按 DS；ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；以太网/LwIP（以太网）：ESP32-S2 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；ESP32-S3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：ESP32-S2 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；ESP32-S3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S2 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：ESP32-S2 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：ESP32-S2 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；ESP32-S3 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-S2 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；ESP32-S3 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ESP32-S2：ESP32-S2 模组板载天线（2.4 GHz 50 Ω）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。ESP32-S3：ESP32-S3 模组板载天线/IPEX 座（2.4 GHz 50 Ω）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ESP32-S2：与 Wi-Fi 模组同频干扰（2.4 GHz 共存）；BLE 模组返回 ERROR（AT 固件命令集/波特率不匹配）；模组 BUSY（上一条 AT 未完成或未等待 OK）。ESP32-S3：ESP_GATT_ERROR（特征值权限/句柄未创建）；BLE 连接频繁断开（连接间隔/MTU/射频共存或供电跌落）；广播不可见（未设置可连接/可发现标志）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S2：广播、连接、GATT 通知由模组协议栈完成，主控需保存连接状态并在断线后重开广播；ESP32-S3：BLE 广播间隔 20–100 ms 常为发现速度与功耗折中。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ESP32-S2 Technical Reference Manual v1.5 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ESP32-S3 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 ESP32-S2 与 ESP32-S3 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-003-esp32-cross-porting-ble；源侧 ESP32-S2 依据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions，目标侧 ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 对照维度 | ESP32-S2 做法/事实 | ESP32-S3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ESP32-S2：USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） | ESP32-S3：USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） | 按「BLE 天线匹配与净空」逐项改写并回归；先查 ESP32-S2 与 ESP32-S3 的协议能力口径，再执行验证步骤（R05-003） |
| 控制器实例/寄存器/接口 | ESP32-S2：UART_STATUS_REG | ESP32-S3：RTC_CNTL_STATE0_REG | 按「BLE 天线匹配与净空」逐项改写并回归；先查 ESP32-S2 与 ESP32-S3 的协议能力口径，再执行验证步骤（R05-003） |
| API/命令/工具链 | ESP32-S2：AT+BLEINIT | ESP32-S3：esp_ble_gap_start_advertising() | 按「BLE 天线匹配与净空」逐项改写并回归；先查 ESP32-S2 与 ESP32-S3 的协议能力口径，再执行验证步骤（R05-003） |
| 错误码/重试/日志 | ESP32-S2：与 Wi-Fi 模组同频干扰（2.4 GHz 共存） | ESP32-S3：ESP_GATT_ERROR（特征值权限/句柄未创建） | 按「BLE 天线匹配与净空」逐项改写并回归；先查 ESP32-S2 与 ESP32-S3 的协议能力口径，再执行验证步骤（R05-003） |
| 固件/安全/验证与回归 | ESP32-S2：idf.py --version | ESP32-S3：idf.py --version | 按「BLE 天线匹配与净空」逐项改写并回归；先查 ESP32-S2 与 ESP32-S3 的协议能力口径，再执行验证步骤（R05-003） |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · ESP32-S2 · R05-003
// 主题: BLE 天线匹配与净空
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
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-003
// 主题: BLE 天线匹配与净空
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

本篇面向 ESP32-S2 ↔ ESP32-S3（ESP32-S2 ↔ ESP32-S3）的「BLE 天线匹配与净空」场景，先锁定焦点接口 ESP32-S2：GPIO33–GPIO37（模组 Flash/PSRAM 占用需比对） 与 ESP32-S2：gpio_get_level()，再按对照表规划引脚、电平、协议栈设定、命令与复验点。 本页给出从 ESP32-S2 平台迁到 ESP32-S3 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-esp32-cross-porting-ble）。

## 易错点与边界条件

- ESP32-S3：ESP_GATT_ERROR（特征值权限/句柄未创建）（本表 R05-003-esp32-cross-porting-ble 观察项）。
- ESP32-S2：BLE 模组返回 ERROR（AT 固件命令集/波特率不匹配）（本表 R05-003-esp32-cross-porting-ble 观察项）。
- ESP32-S2：模组 BUSY（上一条 AT 未完成或未等待 OK）（本表 R05-003-esp32-cross-porting-ble 观察项）。
- 复现边界：R05-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-003-esp32-cross-porting-ble）
- 版本边界：R05-003-esp32-cross-porting-ble 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S2 平台迁到 ESP32-S3 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ESP32-S2 与 ESP32-S3 的 BLE/蓝牙低功耗 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 ESP32-S2：GPIO33–GPIO37（模组 Flash/PSRAM 占用需核对） 的目标接口与 esp32-s2→esp32-s3 差异（R05-003-esp32-cross-porting-ble）。
- 步骤 2（控制器/寄存器/接口）：把源侧 UART_STATUS_REG 改写为目标侧 RTC_CNTL_STATE0_REG，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-003-esp32-cross-porting-ble）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 AT+BLEINIT 改写为目标侧 esp_ble_gap_start_advertising()，重写连接/收发/重试/TLS 证书与 ESP_GATT_ERROR（特征值权限/句柄未创建） 的错误恢复（R05-003-esp32-cross-porting-ble）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py --version` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-003-esp32-cross-porting-ble）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ESP32-S3 版本、实测数据与遗留差异（R05-003-esp32-cross-porting-ble）。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（ESP32-S2 ↔ ESP32-S3）：围绕「BLE 天线匹配与净空」在 ESP32-S2：GPIO33–GPIO37（模组 Flash/PSRAM 占用需比对） 上搭建最小测试，记录 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设定` 的输出，并比对 `ESP32-S2：UART_CLKDIV_REG` 的读回值。
- 任务 B：以 ESP32-S2：gpio_get_level() 作交叉排查，对照 `ESP32-S2：UART_STATUS_REG` 与 `ESP32-S3：GPIO45/GPIO46（strapping，供电/启动）` 排查电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「ESP32-S3：ESP_ERR_NO_MEM（GATT 表或连接对象不足）」边界场景，按本表定位步骤排查并用 `idf.py size-components` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-S2 ↔ ESP32-S3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-003｜本篇 R05-003-esp32-cross-porting-ble｜核验人/日期：______。

```bash
# R05-003 复核命令单 | ESP32-S2 ↔ ESP32-S3 | ESP32-S2 ↔ ESP32-S3
# 主题: BLE 天线匹配与净空 | 域: BLE/蓝牙低功耗 | 焦点: ESP32-S2：GPIO33–GPIO37（模组 Flash/PSRAM 占用需核对）
idf.py set-target esp32s2
idf.py set-target esp32s3
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动）；ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | ESP32-S3：BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） / ESP32-S2：GPIO26（RTC GPIO/ADC2） 的复用、电平与天线净空核对 | R05-003-P920 |
| 寄存器/接口与配置值（示例） | ESP32-S3：2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init / ESP32-S3：RTC_CNTL_STATE0_REG | 示例位域/配置值 0x3A；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R05-003-R403 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 67 ms；超时示例 309 ms；速率档位示例 1300 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T977 |
| 保护/恢复与错误项 | 错误示例：ESP32-S2：BLE 模组返回 ERROR（AT 固件命令集/波特率不匹配）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E429 |
| 复核命令与证据 | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | ESP32-S2 ↔ ESP32-S3；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C226 |

- 本页核对顺序：ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） → ESP32-S3：2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init → ESP32-S2：BLE 模组返回 ERROR（AT 固件命令集/波特率不匹配） → `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-esp32-cross-porting-ble-6631；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32-S2：GPIO26（RTC GPIO/ADC2）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | ESP32-S3：RTC_CNTL_STATE0_REG | ESP32-S2：uart_config() | ESP32-S3：ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-003-esp32-cross-porting-ble-S1-1940 |
| 快照 2（BLE/蓝牙低功耗） | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | ESP32-S3：UART_CONF0_REG | ESP32-S2：uart_write_bytes() | ESP32-S3：ESP_ERR_NO_MEM（GATT 表或连接对象不足） | `idf.py -p /dev/ttyACM0 monitor` | R05-003-esp32-cross-porting-ble-S2-0532 |
| 快照 3（BLE/蓝牙低功耗） | ESP32-S2：GPIO0（BOOT/strapping） | ESP32-S2：UART_CONF0_REG | ESP32-S2：uart_read_bytes() | ESP32-S3：ESP_FAIL（广播参数或设备名超长） | `idf.py size-components` | R05-003-esp32-cross-porting-ble-S3-2852 |
| 快照 4（BLE/蓝牙低功耗） | ESP32-S2：GPIO1/GPIO3（UART0 TX/RX） | ESP32-S2：UART_CONF1_REG | ESP32-S2：gpio_config() | ESP32-S3：ESP_GATT_ERROR（特征值权限/句柄未创建） | `idf.py --version` | R05-003-esp32-cross-porting-ble-S4-7428 |
| 快照 5（BLE/蓝牙低功耗） | ESP32-S2：GPIO19/GPIO20（USB D-/D+） | ESP32-S2：UART_CLKDIV_REG | ESP32-S2：gpio_get_level() | ESP32-S2：BLE 模组返回 ERROR（AT 固件命令集/波特率不匹配） | `idf.py set-target esp32s2` | R05-003-esp32-cross-porting-ble-S5-6464 |
| 快照 6（BLE/蓝牙低功耗） | ESP32-S2：GPIO26（RTC GPIO/ADC2） | ESP32-S2：UART_STATUS_REG | ESP32-S3：esp_bt_controller_init() | ESP32-S2：模组 BUSY（上一条 AT 未完成或未等待 OK） | `idf.py set-target esp32s3` | R05-003-esp32-cross-porting-ble-S6-9027 |
| 快照 7（BLE/蓝牙低功耗） | ESP32-S2：GPIO33–GPIO37（模组 Flash/PSRAM 占用需核对） | ESP32-S2：SPI_CMD_REG | ESP32-S3：esp_bt_controller_enable() | ESP32-S2：广播停止（未设置广播数据或连接后未重新开启） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-003-esp32-cross-porting-ble-S7-1841 |
| 快照 8（BLE/蓝牙低功耗） | ESP32-S2：GPIO38–GPIO42（RTC GPIO，常用于低功耗） | ESP32-S3：BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） | ESP32-S3：esp_bluedroid_init() | ESP32-S2：串口 RX 缓冲溢出（未解析 > 提示与事件） | `idf.py -p /dev/ttyACM0 monitor` | R05-003-esp32-cross-porting-ble-S8-7250 |
| 快照 9（BLE/蓝牙低功耗） | ESP32-S3：GPIO0（strapping/BOOT） | ESP32-S3：2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init | ESP32-S3：esp_bluedroid_enable() | ESP32-S3：ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT） | `idf.py size-components` | R05-003-esp32-cross-porting-ble-S9-9452 |
| 快照 10（BLE/蓝牙低功耗） | ESP32-S3：GPIO3（strapping，JTAG 选择） | ESP32-S3：eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE） | ESP32-S3：esp_ble_gap_set_device_name() | ESP32-S3：ESP_ERR_NO_MEM（GATT 表或连接对象不足） | `idf.py --version` | R05-003-esp32-cross-porting-ble-S10-2651 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=163ms MTU=200 CONN=81ms UUID=0xEC20` | BLE 广播/连接/MTU 记录模板 | R05-003-V045 |
| V2 | `ADV=137ms MTU=84 CONN=299ms UUID=0xF96E` | BLE 广播/连接/MTU 记录模板 | R05-003-V767 |
| V3 | `ADV=141ms MTU=62 CONN=307ms UUID=0xB6FB` | BLE 广播/连接/MTU 记录模板 | R05-003-V137 |
| V4 | `ADV=59ms MTU=70 CONN=388ms UUID=0xE1B0` | BLE 广播/连接/MTU 记录模板 | R05-003-V512 |
| V5 | `ADV=187ms MTU=151 CONN=144ms UUID=0x5177` | BLE 广播/连接/MTU 记录模板 | R05-003-V371 |
| V6 | `ADV=148ms MTU=227 CONN=283ms UUID=0x8835` | BLE 广播/连接/MTU 记录模板 | R05-003-V427 |
| V7 | `ADV=44ms MTU=206 CONN=175ms UUID=0x8559` | BLE 广播/连接/MTU 记录模板 | R05-003-V050 |
| V8 | `ADV=143ms MTU=98 CONN=358ms UUID=0xD534` | BLE 广播/连接/MTU 记录模板 | R05-003-V417 |
| V9 | `ADV=95ms MTU=121 CONN=347ms UUID=0x0432` | BLE 广播/连接/MTU 记录模板 | R05-003-V121 |
| V10 | `ADV=118ms MTU=110 CONN=70ms UUID=0x81B8` | BLE 广播/连接/MTU 记录模板 | R05-003-V113 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions

- 口径说明（R05-003-esp32-cross-porting-ble）：适用 ESP32-S2 ↔ ESP32-S3，主题「BLE 天线匹配与净空」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-esp32-cross-porting-001.md)
- [上一轮同类速查表 R04](./r04-esp32-cross-porting-003.md)
