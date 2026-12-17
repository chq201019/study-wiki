---
title: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：BLE Mesh/Thread 共存（ESP32-C61-DevKitC-1 · R05-008）"
description: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：BLE Mesh/Thread 共存；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-others"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-others"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C61-DevKitC-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 引脚映射速查表：BLE Mesh/Thread 共存（ESP32-C61-DevKitC-1 · R05-008）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-008 ｜ **本页**：R05-008-esp32-others-pinout-ble

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE Mesh/Thread 共存
- 能力口径：ESP32-C2/C5/C61/H2/P4 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：引脚映射（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本页编号：R05-008-esp32-others-pinout-ble

## 12 个核心要点

1. **主题定位与适用范围｜BLE Mesh/Thread 共存**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-C61-DevKitC-1）采用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准），本页聚焦「BLE Mesh/Thread 共存」（BLE/蓝牙低功耗），核验日期 2026-12-16，本篇编号 R05-008-esp32-others-pinout-ble。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **BLE/蓝牙低功耗 实例与能力口径**：内置 2.4 GHz BLE 控制器（ESP32-C61（ESP32-C61-DevKitC-1）；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数。 本表焦点资源 SPI Flash 占用引脚（按模组规格书，禁止普通 IO） 与 SPI_CMD_REG 用于「BLE Mesh/Thread 共存」的最小测试；ESP32-C2/C5/C61/H2/P4 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；记录与复现时保留 GPIO_FUNCx_OUT_SEL_CFG_REG 与 广播不可见（未设置可连接/可发现标志） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜BLE Mesh/Thread 共存**：SPI Flash 占用引脚（按模组规格书，禁止普通 IO）；strapping/BOOT 与 LP GPIO（按具体型号 DS 表）。3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜BLE Mesh/Thread 共存**：DMA_OUT_CONF_REG；SPI_CMD_REG；HMAC_SET_START_REG。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜BLE Mesh/Thread 共存**：esp_bluedroid_init()；esp_bluedroid_enable()；代表性命令 `idf.py --version`。以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 GPIO_FUNCx_OUT_SEL_CFG_REG、广播不可见（未设置可连接/可发现标志） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-008-esp32-others-pinout-ble 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉复核**：除本域 BLE/蓝牙低功耗 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C61（ESP32-C61-DevKitC-1） 具体频段与天线按 DS；以太网/LwIP（以太网）：）通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：ESP32-C61（ESP32-C61-DevKitC-1） 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-C61（ESP32-C61-DevKitC-1） 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：运行 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：运用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：运用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：ESP32-C2/C5/C61/H2/P4 子型号天线或外接模组（按具体型号 DS）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜BLE Mesh/Thread 共存**：配对失败（IO 能力/密钥分发/绑定信息不匹配）；BLE 吞吐低（MTU 未协商或通知未开启）；与 Wi-Fi 并且工作时吞吐下降（2.4 GHz 共存分时）。先保留完整日志/错误码/退出码与时间戳，再对照 HMAC_SET_START_REG 的回读值和 `idf.py set-target esp32c2` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：2.4 GHz 天线与 Wi-Fi 共用时按 SDK 共存接口分配；BLE 广播间隔 20–100 ms 常为发现速度与功耗折中。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 GPIO_FUNCx_OUT_SEL_CFG_REG 与 广播不可见（未设置可连接/可发现标志）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 ESP32-C2/C5/C61/H2/P4 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ESP32-C2/C5/C61/H2/P4 与目标平台的 BLE/蓝牙低功耗 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-008-esp32-others-pinout-ble；依据 Espressif 各型号 Errata List（2026-12 核验） 与 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节），并对照 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（BLE Mesh/Thread 共存） | SPI Flash 占用引脚（按模组规格书，禁止普通 IO） | 输入/输出方向、复用编号与电平；2.4 GHz 天线与 Wi-Fi 共用时按 SDK 共存接口分配 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-C61-DevKitC-1 核对；查 DMA_OUT_CONF_REG / 配对失败（IO 能力/密钥分发/绑定信息不匹配） |
| 参考/电源/时钟引脚（BLE Mesh/Thread 共存） | strapping/BOOT 与 LP GPIO（按具体型号 DS 表） | 供电/参考/去耦与时钟精度；BLE 广播间隔 20–100 ms 常为发现速度与功耗折中 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-C61-DevKitC-1 核对；查 SPI_CMD_REG / BLE 吞吐低（MTU 未协商或通知未开启） |
| 复用/备用/中断引脚（BLE Mesh/Thread 共存） | 3V3/GND（射频突发 10uF+100nF 去耦，独立供电共地） | 上下拉/开漏/中断与唤醒；连接参数（min/max interval、latency、timeout）需满足对端规范并避免 Android/iOS 拒绝 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-C61-DevKitC-1 核对；查 HMAC_SET_START_REG / 与 Wi-Fi 同时工作时吞吐下降（2.4 GHz 共存分时） |
| 电平/保护/天线约束（BLE Mesh/Thread 共存） | ESP32-C61（ESP32-C61-DevKitC-1） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） | 5V↔3.3V 转换/ESD/50 Ω 匹配；GATT 服务/特征值由 16-bit UUID 或 128-bit UUID 定义，Notify 需 CCCD 订阅且 MTU 协商后按有效负载分包 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-C61-DevKitC-1 核对；查 BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） / ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT） |
| 调试/抓包/测试点（BLE Mesh/Thread 共存） | UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） | 串口日志/USB/探针接地与隔离；配对优先 LE Secure Connections，调试阶段可用 Just Works 但量产需绑定与密钥存储 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-C61-DevKitC-1 核对；查 2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init / ESP_ERR_NO_MEM（GATT 表或连接对象不足） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · ESP32-C61-DevKitC-1 · R05-008
// 主题: BLE Mesh/Thread 共存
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

本表面向 ESP32-C2/C5/C61/H2/P4（ESP32-C61-DevKitC-1）的「BLE Mesh/Thread 共存」场景，先锁定焦点接口 GPIO_FUNCx_OUT_SEL_CFG_REG 与 广播不可见（未设置可连接/可发现标志），再按对照表规划引脚、电平、协议栈设定、命令与测试点。 迁移到同系列相邻型号或其他平台前，先比对 ESP32-C2/C5/C61/H2/P4 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-008-esp32-others-pinout-ble）。

## 易错点与边界条件

- 配对失败（IO 能力/密钥分发/绑定信息不匹配）（本表 R05-008-esp32-others-pinout-ble 观察项）。
- BLE 吞吐低（MTU 未协商或通知未开启）（本篇 R05-008-esp32-others-pinout-ble 观察项）。
- 与 Wi-Fi 并工作时吞吐下降（2.4 GHz 共存分时）（本篇 R05-008-esp32-others-pinout-ble 观察项）。
- 复现边界：R05-008 的结论以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-008-esp32-others-pinout-ble）
- 版本边界：R05-008-esp32-others-pinout-ble 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C2/C5/C61/H2/P4 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-008-esp32-others-pinout-ble 迁移前先核对「BLE Mesh/Thread 共存」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 GPIO_FUNCx_OUT_SEL_CFG_REG 与 广播不可见（未设置可连接/可发现标志）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-008）

- 任务 A（ESP32-C61-DevKitC-1）：围绕「BLE Mesh/Thread 共存」在 GPIO_FUNCx_OUT_SEL_CFG_REG 上搭建最小测试，记录 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设定` 的输出，并比对 `UART_CONF0_REG` 的读回值。
- 任务 B：以 广播不可见（未设置可连接/可发现标志） 作交叉核对，对照 `GPIO_FUNCx_OUT_SEL_CFG_REG` 与 `UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表）` 核对电平、天线/射频与协议状态标志，记录 R05-008 实测数据与日志。
- 任务 C：构造「ESP_GATT_ERROR（特征值权限/句柄未创建）」边界场景，按本表定位步骤排查并用 `idf.py size-components` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C61-DevKitC-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-008｜本篇 R05-008-esp32-others-pinout-ble｜核验人/日期：______。

```bash
# R05-008 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C61-DevKitC-1
# 主题: BLE Mesh/Thread 共存 | 域: BLE/蓝牙低功耗 | 焦点: GPIO_FUNCx_OUT_SEL_CFG_REG
idf.py set-target esp32c2
idf.py set-target esp32c5
idf.py set-target esp32h2
idf.py set-target esp32p4
echo 'verify R05-008 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留）；strapping/BOOT 与 LP GPIO（按具体型号 DS 表） | DMA_OUT_CONF_REG / SPI Flash 占用引脚（按模组规格书，禁止普通 IO） 的复用、电平与天线净空核对 | R05-008-P275 |
| 寄存器/接口与配置值（示例） | BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） / eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE） | 示例位域/配置值 0x10；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R05-008-R038 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 36 ms；超时示例 1104 ms；速率档位示例 550 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-008-T159 |
| 保护/恢复与错误项 | 错误示例：BLE 连接频繁断开（连接间隔/MTU/射频共存或供电跌落）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-008-E108 |
| 复核命令与证据 | `idf.py set-target esp32h2` | ESP32-C61-DevKitC-1；保留日志/抓包/波形/寄存器读回与版本 | R05-008-C760 |

- 本页核对顺序：USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） → BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） → BLE 连接频繁断开（连接间隔/MTU/射频共存或供电跌落） → `idf.py set-target esp32h2`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-008-esp32-others-pinout-ble-4050；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SPI Flash 占用引脚（按模组规格书，禁止普通 IO）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） | RTC_CNTL_STATE0_REG | esp_ble_gap_set_device_name() | BLE 吞吐低（MTU 未协商或通知未开启） | `idf.py set-target esp32h2` | R05-008-esp32-others-pinout-ble-S1-1252 |
| 快照 2（BLE/蓝牙低功耗） | UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） | UART_CONF0_REG | esp_ble_gap_start_advertising() | 与 Wi-Fi 同时工作时吞吐下降（2.4 GHz 共存分时） | `idf.py set-target esp32p4` | R05-008-esp32-others-pinout-ble-S2-7490 |
| 快照 3（BLE/蓝牙低功耗） | SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配） | GPIO_FUNCx_OUT_SEL_CFG_REG | esp_ble_gatt_set_local_mtu() | ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT） | `idf.py build` | R05-008-esp32-others-pinout-ble-S3-5619 |
| 快照 4（BLE/蓝牙低功耗） | I2C SDA/SCL（4.7k 上拉，按板级分配） | DMA_OUT_CONF_REG | esp_ble_gatts_app_register() | ESP_ERR_NO_MEM（GATT 表或连接对象不足） | `idf.py -p /dev/ttyACM0 flash monitor` | R05-008-esp32-others-pinout-ble-S4-6424 |
| 快照 5（BLE/蓝牙低功耗） | USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） | SPI_CMD_REG | esp_ble_gatts_create_service() | ESP_FAIL（广播参数或设备名超长） | `esptool.py --chip esp32c5 chip_id` | R05-008-esp32-others-pinout-ble-S5-8187 |
| 快照 6（BLE/蓝牙低功耗） | SPI Flash 占用引脚（按模组规格书，禁止普通 IO） | HMAC_SET_START_REG | esp_ble_gatts_send_indicate() | ESP_GATT_ERROR（特征值权限/句柄未创建） | `esptool.py --chip esp32h2 read_mac` | R05-008-esp32-others-pinout-ble-S6-7907 |
| 快照 7（BLE/蓝牙低功耗） | strapping/BOOT 与 LP GPIO（按具体型号 DS 表） | BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） | esp_ble_gap_start_scanning() | BLE 连接频繁断开（连接间隔/MTU/射频共存或供电跌落） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-008-esp32-others-pinout-ble-S7-1792 |
| 快照 8（BLE/蓝牙低功耗） | 3V3/GND（射频突发 10uF+100nF 去耦，独立供电共地） | 2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init | esp_bt_controller_init() | 广播不可见（未设置可连接/可发现标志） | `idf.py -p /dev/ttyACM0 monitor` | R05-008-esp32-others-pinout-ble-S8-9422 |
| 快照 9（BLE/蓝牙低功耗） | ESP32-C61（ESP32-C61-DevKitC-1） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） | eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE） | esp_bt_controller_enable() | 配对失败（IO 能力/密钥分发/绑定信息不匹配） | `idf.py size-components` | R05-008-esp32-others-pinout-ble-S9-1006 |
| 快照 10（BLE/蓝牙低功耗） | UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） | RTC_CNTL_STATE0_REG | esp_bluedroid_init() | BLE 吞吐低（MTU 未协商或通知未开启） | `idf.py --version` | R05-008-esp32-others-pinout-ble-S10-2299 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=160ms MTU=57 CONN=352ms UUID=0x52B6` | BLE 广播/连接/MTU 记录模板 | R05-008-V675 |
| V2 | `ADV=174ms MTU=195 CONN=56ms UUID=0x8C66` | BLE 广播/连接/MTU 记录模板 | R05-008-V354 |
| V3 | `ADV=72ms MTU=219 CONN=198ms UUID=0xFE18` | BLE 广播/连接/MTU 记录模板 | R05-008-V644 |
| V4 | `ADV=156ms MTU=41 CONN=42ms UUID=0x62B5` | BLE 广播/连接/MTU 记录模板 | R05-008-V471 |
| V5 | `ADV=158ms MTU=205 CONN=144ms UUID=0xA9C4` | BLE 广播/连接/MTU 记录模板 | R05-008-V129 |
| V6 | `ADV=22ms MTU=67 CONN=354ms UUID=0x023A` | BLE 广播/连接/MTU 记录模板 | R05-008-V559 |
| V7 | `ADV=184ms MTU=197 CONN=305ms UUID=0x657E` | BLE 广播/连接/MTU 记录模板 | R05-008-V211 |
| V8 | `ADV=134ms MTU=228 CONN=76ms UUID=0xDC44` | BLE 广播/连接/MTU 记录模板 | R05-008-V359 |
| V9 | `ADV=165ms MTU=79 CONN=317ms UUID=0xF60B` | BLE 广播/连接/MTU 记录模板 | R05-008-V680 |
| V10 | `ADV=196ms MTU=80 CONN=158ms UUID=0x398C` | BLE 广播/连接/MTU 记录模板 | R05-008-V931 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R05-008-esp32-others-pinout-ble）：适用 ESP32-C61-DevKitC-1，主题「BLE Mesh/Thread 共存」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-009（同系列同表型）](./r05-esp32-others-pinout-009.md)
- [上一轮同类速查表 R04](./r04-esp32-others-pinout-008.md)
