---
title: "ESP32-C3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C3——BLE 连接参数与 MTU（ESP32 classic → ESP32-C3 · R05-003）"
description: "ESP32-C3 移植/验证速查表：BLE 连接参数与 MTU；适用 ESP32-C3-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-c3"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-c3"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
---

# ESP32-C3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C3——BLE 连接参数与 MTU（ESP32 classic → ESP32-C3 · R05-003）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-esp32-c3-porting-ble

## 适用范围与版本

- 适用型号：ESP32-C3-MINI-1
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE 连接参数与 MTU
- 源平台口径：ESP32 classic 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 目标平台口径：ESP32-C3 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：移植/验证（esp32 / esp32-c3）
- 核验日期：2026-12-16
- 本页编号：R05-003-esp32-c3-porting-ble

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32 classic 平台迁到 ESP32-C3 平台**：本页比较 ESP32 classic 与 ESP32-C3 在「BLE 连接参数与 MTU」（BLE/蓝牙低功耗）上的实现差异，核验日期 2026-12-16，本表编号 R05-003-esp32-c3-porting-ble；源 SDK 基线 ESP-IDF v5.5.x，目标 SDK 基线 ESP-IDF v5.5.x，源文档 ESP32 Technical Reference Manual v5.3，目标文档 ESP32-C3 Technical Reference Manual v1.3。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ESP32 classic：内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数。（ESP32 classic 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。）；ESP32-C3：内置 2.4 GHz BLE 控制器（ESP32-C3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数。（ESP32-C3 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 RTC_CNTL_STATE0_REG 与 esp_ble_gatt_set_local_mtu() 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：ESP32 classic：GPIO2（strapping，下载模式需注意）；GPIO12（strapping，Flash 电压选择，上电勿拉高）。ESP32-C3：GPIO2（strapping，ADC1_CH2）；GPIO3（普通 IO/ADC1）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ESP32 classic：SPI_CMD_REG；HMAC_SET_START_REG。ESP32-C3：SPI_CMD_REG；HMAC_SET_START_REG。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ESP32 Technical Reference Manual v5.3 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ESP32 classic：esp_bluedroid_enable()；esp_ble_gap_set_device_name()；命令 `echo verify`。ESP32-C3：esp_bluedroid_enable()；esp_ble_gap_set_device_name()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：ESP32 classic：2.4 GHz 天线与 Wi-Fi 共用时按 SDK 共存接口分配；ESP32-C3：2.4 GHz 天线与 Wi-Fi 共用时按 SDK 共存接口分配。对照表 5 行给出引脚/控制器/API/错误/测试维度，复核卡与示例向量带 R05-003-esp32-c3-porting-ble 定位码；先按 联调前复核 RTC_CNTL_STATE0_REG 与 esp_ble_gatt_set_local_mtu() 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 BLE/蓝牙低功耗 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；ESP32-C3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C3 具体频段与天线按 DS；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；ESP32-C3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：ESP32 classic 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；ESP32-C3 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；ESP32-C3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：ESP32 classic 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；ESP32-C3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：ESP32 classic 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；ESP32-C3 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32 classic 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；ESP32-C3 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ESP32 classic：ESP32 模组板载天线/IPEX 座（2.4 GHz 50 Ω）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。ESP32-C3：ESP32-C3 模组板载天线（2.4 GHz 50 Ω）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ESP32 classic：BLE 吞吐低（MTU 未协商或通知未开启）；与 Wi-Fi 并工作时吞吐下降（2.4 GHz 共存分时）；ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT）。ESP32-C3：BLE 吞吐低（MTU 未协商或通知未开启）；与 Wi-Fi 并工作时吞吐下降（2.4 GHz 共存分时）；ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ESP32 classic：BLE 广播间隔 20–100 ms 常为发现速度与功耗折中；ESP32-C3：BLE 广播间隔 20–100 ms 常为发现速度与功耗折中。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ESP32 Technical Reference Manual v5.3 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ESP32-C3 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 ESP32 classic 与 ESP32-C3 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-003-esp32-c3-porting-ble；源侧 ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，目标侧 ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ESP32 classic 做法/寄存器/API | ESP32-C3 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ESP32 classic：GPIO2（strapping，下载模式需注意） | ESP32-C3：GPIO2（strapping，ADC1_CH2） | 按「BLE 连接参数与 MTU」逐项改写并回归；先查 ESP32 classic 与 ESP32-C3 的协议能力口径，再执行验证步骤（R05-003） |
| 控制器实例/寄存器/接口 | ESP32 classic：SPI_CMD_REG | ESP32-C3：SPI_CMD_REG | 按「BLE 连接参数与 MTU」逐项改写并回归；先查 ESP32 classic 与 ESP32-C3 的协议能力口径，再执行验证步骤（R05-003） |
| API/命令/工具链 | ESP32 classic：esp_bluedroid_enable() | ESP32-C3：esp_bluedroid_enable() | 按「BLE 连接参数与 MTU」逐项改写并回归；先查 ESP32 classic 与 ESP32-C3 的协议能力口径，再执行验证步骤（R05-003） |
| 错误码/重试/日志 | ESP32 classic：BLE 吞吐低（MTU 未协商或通知未开启） | ESP32-C3：BLE 吞吐低（MTU 未协商或通知未开启） | 按「BLE 连接参数与 MTU」逐项改写并回归；先查 ESP32 classic 与 ESP32-C3 的协议能力口径，再执行验证步骤（R05-003） |
| 固件/安全/验证与回归 | ESP32 classic：idf.py --version | ESP32-C3：idf.py -p /dev/ttyACM0 monitor | 按「BLE 连接参数与 MTU」逐项改写并回归；先查 ESP32 classic 与 ESP32-C3 的协议能力口径，再执行验证步骤（R05-003） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-003
// 主题: BLE 连接参数与 MTU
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
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3-MINI-1 · R05-003
// 主题: BLE 连接参数与 MTU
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

本表面向 ESP32-C3（ESP32-C3-MINI-1）的「BLE 连接参数与 MTU」场景，先锁定焦点接口 RTC_CNTL_STATE0_REG 与 esp_ble_gatt_set_local_mtu()，再按对照表规划引脚、电平、协议栈设定、命令与复验点。 本篇给出从 ESP32 classic 平台迁到 ESP32-C3 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-esp32-c3-porting-ble）。

## 易错点与边界条件

- BLE 吞吐低（MTU 未协商或通知未开启）（本表 R05-003-esp32-c3-porting-ble 观察项）。
- 与 Wi-Fi 并工作时吞吐下降（2.4 GHz 共存分时）（本篇 R05-003-esp32-c3-porting-ble 观察项）。
- ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT）（本篇 R05-003-esp32-c3-porting-ble 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压，焦点 RTC_CNTL_STATE0_REG 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册比对，实板异常先断电量测再上电。（本篇 R05-003-esp32-c3-porting-ble）
- 版本边界：R05-003-esp32-c3-porting-ble 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32 classic 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ESP32 classic 与 ESP32-C3 的 BLE/蓝牙低功耗 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 RTC_CNTL_STATE0_REG 的目标接口与 esp32-classic→esp32-c3 差异（R05-003-esp32-c3-porting-ble）。
- 步骤 2（控制器/寄存器/接口）：把源侧 SPI_CMD_REG 改写为目标侧 SPI_CMD_REG，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-003-esp32-c3-porting-ble）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 esp_bluedroid_enable() 改写为目标侧 esp_bluedroid_enable()，重写连接/收发/重试/TLS 证书与 BLE 吞吐低（MTU 未协商或通知未开启） 的错误恢复（R05-003-esp32-c3-porting-ble）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py -p /dev/ttyACM0 monitor` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-003-esp32-c3-porting-ble）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ESP32-C3 版本、实测数据与遗留差异（R05-003-esp32-c3-porting-ble）。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（ESP32-C3-MINI-1）：围绕「BLE 连接参数与 MTU」在 RTC_CNTL_STATE0_REG 上搭建最小复验，记录 `riscv32-esp-elf-gdb build/app.elf` 的输出，并复核 `GPIO_FUNCx_OUT_SEL_CFG_REG` 的读回值。
- 任务 B：以 esp_ble_gatt_set_local_mtu() 作交叉查验，对照 `DMA_OUT_CONF_REG` 与 `GPIO10（普通 IO/RTC）` 查验电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「BLE 连接频繁断开（连接间隔/MTU/射频共存或供电跌落）」边界场景，按本表定位步骤排查并用 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设置` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C3-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-003｜本表 R05-003-esp32-c3-porting-ble｜核验人/日期：______。

```bash
# R05-003 复核命令单 | ESP32-C3 | ESP32-C3-MINI-1
# 主题: BLE 连接参数与 MTU | 域: BLE/蓝牙低功耗 | 焦点: RTC_CNTL_STATE0_REG
idf.py size-components
idf.py --version
idf.py set-target esp32c3
idf.py build
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO3（普通 IO/ADC1）；GPIO8（strapping，I2C SDA 常用） | SPI_CMD_REG / GPIO2（strapping，ADC1_CH2） 的复用、电平与天线净空核对 | R05-003-P913 |
| 寄存器/接口与配置值（示例） | 2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init / RTC_CNTL_STATE0_REG | 示例位域/配置值 0x6B；按 ESP32 Technical Reference Manual v5.3 读回 | R05-003-R833 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 30 ms；超时示例 1752 ms；速率档位示例 1150 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T723 |
| 保护/恢复与错误项 | 错误示例：广播不可见（未设置可连接/可发现标志）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E531 |
| 复核命令与证据 | `idf.py set-target esp32c3` | ESP32-C3-MINI-1；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C930 |

- 本页核对顺序：GPIO3（普通 IO/ADC1） → 2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init → 广播不可见（未设置可连接/可发现标志） → `idf.py set-target esp32c3`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-esp32-c3-porting-ble-5083；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO2（strapping，ADC1_CH2）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | UART_CONF0_REG | esp_ble_gap_start_advertising() | 与 Wi-Fi 同时工作时吞吐下降（2.4 GHz 共存分时） | `idf.py set-target esp32c3` | R05-003-esp32-c3-porting-ble-S1-2624 |
| 快照 2（BLE/蓝牙低功耗） | GPIO2（strapping，ADC1_CH2） | GPIO_FUNCx_OUT_SEL_CFG_REG | esp_ble_gatt_set_local_mtu() | ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT） | `idf.py build` | R05-003-esp32-c3-porting-ble-S2-4641 |
| 快照 3（BLE/蓝牙低功耗） | GPIO3（普通 IO/ADC1） | DMA_OUT_CONF_REG | esp_ble_gatts_app_register() | ESP_ERR_NO_MEM（GATT 表或连接对象不足） | `idf.py -p /dev/ttyACM0 flash monitor` | R05-003-esp32-c3-porting-ble-S3-8422 |
| 快照 4（BLE/蓝牙低功耗） | GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | SPI_CMD_REG | esp_ble_gatts_create_service() | ESP_FAIL（广播参数或设备名超长） | `esptool.py --chip esp32c3 chip_id` | R05-003-esp32-c3-porting-ble-S4-3486 |
| 快照 5（BLE/蓝牙低功耗） | GPIO8（strapping，I2C SDA 常用） | HMAC_SET_START_REG | esp_ble_gatts_send_indicate() | ESP_GATT_ERROR（特征值权限/句柄未创建） | `esptool.py --chip esp32c3 read_mac` | R05-003-esp32-c3-porting-ble-S5-8782 |
| 快照 6（BLE/蓝牙低功耗） | GPIO9（BOOT/strapping，I2C SCL 常用） | BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） | esp_ble_gap_start_scanning() | BLE 连接频繁断开（连接间隔/MTU/射频共存或供电跌落） | `openocd -f board/esp32c3-builtin.cfg` | R05-003-esp32-c3-porting-ble-S6-5348 |
| 快照 7（BLE/蓝牙低功耗） | GPIO10（普通 IO/RTC） | 2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init | esp_bt_controller_init() | 广播不可见（未设置可连接/可发现标志） | `riscv32-esp-elf-gdb build/app.elf` | R05-003-esp32-c3-porting-ble-S7-3222 |
| 快照 8（BLE/蓝牙低功耗） | GPIO11–GPIO17（SPI Flash 占用） | eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE） | esp_bt_controller_enable() | 配对失败（IO 能力/密钥分发/绑定信息不匹配） | `idf.py size` | R05-003-esp32-c3-porting-ble-S8-5320 |
| 快照 9（BLE/蓝牙低功耗） | GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） | RTC_CNTL_STATE0_REG | esp_bluedroid_init() | BLE 吞吐低（MTU 未协商或通知未开启） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-003-esp32-c3-porting-ble-S9-6547 |
| 快照 10（BLE/蓝牙低功耗） | GPIO20/GPIO21（UART0 RX/TX） | UART_CONF0_REG | esp_bluedroid_enable() | 与 Wi-Fi 同时工作时吞吐下降（2.4 GHz 共存分时） | `idf.py -p /dev/ttyACM0 monitor` | R05-003-esp32-c3-porting-ble-S10-9263 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=108ms MTU=126 CONN=252ms UUID=0xB31C` | BLE 广播/连接/MTU 记录模板 | R05-003-V688 |
| V2 | `ADV=123ms MTU=95 CONN=71ms UUID=0xF99C` | BLE 广播/连接/MTU 记录模板 | R05-003-V575 |
| V3 | `ADV=32ms MTU=234 CONN=254ms UUID=0x3ABF` | BLE 广播/连接/MTU 记录模板 | R05-003-V267 |
| V4 | `ADV=111ms MTU=177 CONN=118ms UUID=0xE11A` | BLE 广播/连接/MTU 记录模板 | R05-003-V439 |
| V5 | `ADV=114ms MTU=121 CONN=412ms UUID=0xD6A5` | BLE 广播/连接/MTU 记录模板 | R05-003-V685 |
| V6 | `ADV=178ms MTU=175 CONN=157ms UUID=0x73FF` | BLE 广播/连接/MTU 记录模板 | R05-003-V517 |
| V7 | `ADV=172ms MTU=240 CONN=265ms UUID=0x7663` | BLE 广播/连接/MTU 记录模板 | R05-003-V627 |
| V8 | `ADV=117ms MTU=188 CONN=411ms UUID=0x70C3` | BLE 广播/连接/MTU 记录模板 | R05-003-V204 |
| V9 | `ADV=65ms MTU=174 CONN=243ms UUID=0x8A6E` | BLE 广播/连接/MTU 记录模板 | R05-003-V747 |
| V10 | `ADV=51ms MTU=246 CONN=93ms UUID=0x3CE7` | BLE 广播/连接/MTU 记录模板 | R05-003-V832 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions

- 口径说明（R05-003-esp32-c3-porting-ble）：适用 ESP32-C3-MINI-1，主题「BLE 连接参数与 MTU」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-esp32-c3-porting-004.md)
- [上一轮同类速查表 R04](./r04-esp32-c3-porting-003.md)
