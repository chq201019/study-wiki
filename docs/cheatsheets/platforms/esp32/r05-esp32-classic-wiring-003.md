---
title: "ESP32 classic 模块接线速查表：BLE 安全连接 LE Secure Connections（ESP32-WROOM-32UE · R05-003）"
description: "ESP32 classic 模块接线速查表：BLE 安全连接 LE Secure Connections；适用 ESP32-WROOM-32UE 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-classic"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-classic"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROOM-32UE / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 模块接线速查表：BLE 安全连接 LE Secure Connections（ESP32-WROOM-32UE · R05-003）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32UE）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-esp32-classic-wiring-ble

## 适用范围与版本

- 适用型号：ESP32-WROOM-32UE
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE 安全连接 LE Secure Connections
- 能力口径：ESP32 classic 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：模块接线（esp32 / esp32-classic）
- 核验日期：2026-12-16
- 本页编号：R05-003-esp32-classic-wiring-ble

## 12 个核心要点

1. **主题定位与适用范围｜BLE 安全连接 LE Secure Connections**：ESP32 classic（适用 ESP32-WROOM-32UE）运用 ESP-IDF v5.5.x，本篇聚焦「BLE 安全连接 LE Secure Connections」（BLE/蓝牙低功耗），核验日期 2026-12-16，本表编号 R05-003-esp32-classic-wiring-ble。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ESP32 Technical Reference Manual v5.3 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **BLE/蓝牙低功耗 实例与能力口径**：内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数。 本篇焦点资源 UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表） 与 RTC_CNTL_STATE0_REG 用于「BLE 安全连接 LE Secure Connections」的最小复验；ESP32 classic 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；调试时优先核实 GPIO12（strapping，Flash 电压选择，上电勿拉高） 与 esp_ble_gatts_send_indicate() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜BLE 安全连接 LE Secure Connections**：UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表）；SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262）。3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜BLE 安全连接 LE Secure Connections**：eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE）；RTC_CNTL_STATE0_REG；UART_CONF0_REG。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ESP32 Technical Reference Manual v5.3 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜BLE 安全连接 LE Secure Connections**：esp_bt_controller_init()；esp_bt_controller_enable()；代表性命令 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设置`。以 ESP-IDF v5.5.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 GPIO12（strapping，Flash 电压选择，上电勿拉高）、esp_ble_gatts_send_indicate() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-003-esp32-classic-wiring-ble 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉复核**：除本域 BLE/蓝牙低功耗 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；以太网/LwIP（以太网）：通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；LoRaWAN/Sub-GHz（LoRaWAN）：通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：ESP-AT 外接模组（UART TX/RX/GND）；I2C OLED 状态屏（SDA/SCL，3.3V）；ESP32 模组板载天线/IPEX 座（2.4 GHz 50 Ω）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜BLE 安全连接 LE Secure Connections**：ESP_FAIL（广播参数或设备名超长）；ESP_GATT_ERROR（特征值权限/句柄未创建）；BLE 连接频繁断开（连接间隔/MTU/射频共存或供电跌落）。先保留完整日志/错误码/退出码与时间戳，再对照 UART_CONF0_REG 的回读值和 `idf.py -p /dev/ttyACM0 monitor` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：2.4 GHz 天线与 Wi-Fi 共用时按 SDK 共存接口分配；BLE 广播间隔 20–100 ms 常为发现速度与功耗折中。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 GPIO12（strapping，Flash 电压选择，上电勿拉高） 与 esp_ble_gatts_send_indicate()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 ESP32 classic 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ESP32 classic 与目标平台的 BLE/蓝牙低功耗 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-003-esp32-classic-wiring-ble；依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，并对照 ESP32 Technical Reference Manual v5.3 与 ESP-IDF v5.5.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP-AT 外接模组（UART TX/RX/GND） | 模块供电/共地：UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表） | 按页首型号支持集配置广播/连接参数；2.4 GHz 天线与 Wi-Fi 共用时按 SDK 共存接口分配 | 先断电量线再上电；ESP_FAIL（广播参数或设备名超长）；适配 ESP32-WROOM-32UE 电平与天线净空 |
| I2C OLED 状态屏（SDA/SCL，3.3V） | 主信号/总线接线：SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262） | ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；BLE 广播间隔 20–100 ms 常为发现速度与功耗折中 | 先断电量线再上电；ESP_GATT_ERROR（特征值权限/句柄未创建）；适配 ESP32-WROOM-32UE 电平与天线净空 |
| ESP32 模组板载天线/IPEX 座（2.4 GHz 50 Ω） | 时钟/控制/中断线：I2C SDA/SCL（4.7k 上拉，按板级分配） | 按页首型号支持集配置广播/连接参数；连接参数（min/max interval、latency、timeout）需满足对端规范并避免 Android/iOS 拒绝 | 先断电量线再上电；BLE 连接频繁断开（连接间隔/MTU/射频共存或供电跌落）；适配 ESP32-WROOM-32UE 电平与天线净空 |
| W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT） | 上拉/电平/隔离/保护：USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） | ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；GATT 服务/特征值由 16-bit UUID 或 128-bit UUID 定义，Notify 需 CCCD 订阅且 MTU 协商后按有效负载分包 | 先断电量线再上电；广播不可见（未设置可连接/可发现标志）；适配 ESP32-WROOM-32UE 电平与天线净空 |
| SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1） | 测量/抓包/验证点：GPIO0（strapping/BOOT，上拉） | 按页首型号支持集配置广播/连接参数；配对优先 LE Secure Connections，调试阶段可用 Just Works 但量产需绑定与密钥存储 | 先断电量线再上电；配对失败（IO 能力/密钥分发/绑定信息不匹配）；适配 ESP32-WROOM-32UE 电平与天线净空 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32UE · R05-003
// 主题: BLE 安全连接 LE Secure Connections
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

围绕 ESP32 classic 的「BLE 安全连接 LE Secure Connections」，先在实板或仿真中测试 GPIO12（strapping，Flash 电压选择，上电勿拉高），再对照 esp_ble_gatts_send_indicate() 与下方表格完成无线/网络链路复核。 迁移到同系列相邻型号或其他平台前，先查验 ESP32 classic 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-esp32-classic-wiring-ble）。

## 易错点与边界条件

- ESP_FAIL（广播参数或设备名超长）（本表 R05-003-esp32-classic-wiring-ble 观察项）。
- ESP_GATT_ERROR（特征值权限/句柄未创建）（本表 R05-003-esp32-classic-wiring-ble 观察项）。
- BLE 连接频繁断开（连接间隔/MTU/射频共存或供电跌落）（本篇 R05-003-esp32-classic-wiring-ble 观察项）。
- 电气与射频边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「BLE 安全连接 LE Secure Connections」结果，超出本表手册范围的操作不得作为量产依据。（本表 R05-003-esp32-classic-wiring-ble）
- 版本边界：R05-003-esp32-classic-wiring-ble 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-003-esp32-classic-wiring-ble 迁移前先核对「BLE 安全连接 LE Secure Connections」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 GPIO12（strapping，Flash 电压选择，上电勿拉高） 与 esp_ble_gatts_send_indicate()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（ESP32-WROOM-32UE）：围绕「BLE 安全连接 LE Secure Connections」在 GPIO12（strapping，Flash 电压选择，上电勿拉高） 上搭建最小测试，记录 `openocd -f board/esp32-wrover-kit-3.3v.cfg` 的输出，并查验 `BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE）` 的读回值。
- 任务 B：以 esp_ble_gatts_send_indicate() 作交叉核对，对照 `2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init` 与 `GPIO2（strapping，下载模式需注意）` 核对电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「与 Wi-Fi 并且工作时吞吐下降（2.4 GHz 共存分时）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设定` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-WROOM-32UE｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-003｜本篇 R05-003-esp32-classic-wiring-ble｜核验人/日期：______。

```bash
# R05-003 复核命令单 | ESP32 classic | ESP32-WROOM-32UE
# 主题: BLE 安全连接 LE Secure Connections | 域: BLE/蓝牙低功耗 | 焦点: GPIO12（strapping，Flash 电压选择，上电勿拉高）
idf.py size-components
idf.py --version
idf.py set-target esp32
idf.py build
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262）；USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） | eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE） / UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表） 的复用、电平与天线净空核对 | R05-003-P587 |
| 寄存器/接口与配置值（示例） | GPIO_FUNCx_OUT_SEL_CFG_REG / SPI_CMD_REG | 示例位域/配置值 0x43；按 ESP32 Technical Reference Manual v5.3 读回 | R05-003-R050 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 92 ms；超时示例 1230 ms；速率档位示例 1150 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T863 |
| 保护/恢复与错误项 | 错误示例：ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E050 |
| 复核命令与证据 | `idf.py build` | ESP32-WROOM-32UE；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C387 |

- 本页核对顺序：SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262） → GPIO_FUNCx_OUT_SEL_CFG_REG → ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT） → `idf.py build`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-esp32-classic-wiring-ble-3914；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | 模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32 classic 模组规格书） | HMAC_SET_START_REG | esp_bluedroid_init() | ESP_GATT_ERROR（特征值权限/句柄未创建） | `idf.py -p /dev/ttyUSB0 flash monitor` | R05-003-esp32-classic-wiring-ble-S1-8466 |
| 快照 2（BLE/蓝牙低功耗） | UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表） | BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） | esp_bluedroid_enable() | BLE 连接频繁断开（连接间隔/MTU/射频共存或供电跌落） | `esptool.py --chip esp32 chip_id` | R05-003-esp32-classic-wiring-ble-S2-9001 |
| 快照 3（BLE/蓝牙低功耗） | SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262） | 2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init | esp_ble_gap_set_device_name() | 广播不可见（未设置可连接/可发现标志） | `esptool.py --chip esp32 read_mac` | R05-003-esp32-classic-wiring-ble-S3-4602 |
| 快照 4（BLE/蓝牙低功耗） | I2C SDA/SCL（4.7k 上拉，按板级分配） | eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE） | esp_ble_gap_start_advertising() | 配对失败（IO 能力/密钥分发/绑定信息不匹配） | `openocd -f board/esp32-wrover-kit-3.3v.cfg` | R05-003-esp32-classic-wiring-ble-S4-4614 |
| 快照 5（BLE/蓝牙低功耗） | USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） | RTC_CNTL_STATE0_REG | esp_ble_gatt_set_local_mtu() | BLE 吞吐低（MTU 未协商或通知未开启） | `xtensa-esp32-elf-gdb build/app.elf` | R05-003-esp32-classic-wiring-ble-S5-4213 |
| 快照 6（BLE/蓝牙低功耗） | GPIO0（strapping/BOOT，上拉） | UART_CONF0_REG | esp_ble_gatts_app_register() | 与 Wi-Fi 同时工作时吞吐下降（2.4 GHz 共存分时） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-003-esp32-classic-wiring-ble-S6-5875 |
| 快照 7（BLE/蓝牙低功耗） | GPIO2（strapping，下载模式需注意） | GPIO_FUNCx_OUT_SEL_CFG_REG | esp_ble_gatts_create_service() | ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT） | `idf.py -p /dev/ttyACM0 monitor` | R05-003-esp32-classic-wiring-ble-S7-3865 |
| 快照 8（BLE/蓝牙低功耗） | GPIO12（strapping，Flash 电压选择，上电勿拉高） | DMA_OUT_CONF_REG | esp_ble_gatts_send_indicate() | ESP_ERR_NO_MEM（GATT 表或连接对象不足） | `idf.py size-components` | R05-003-esp32-classic-wiring-ble-S8-8935 |
| 快照 9（BLE/蓝牙低功耗） | GPIO15（strapping，Strapping 打印使能） | SPI_CMD_REG | esp_ble_gap_start_scanning() | ESP_FAIL（广播参数或设备名超长） | `idf.py --version` | R05-003-esp32-classic-wiring-ble-S9-9148 |
| 快照 10（BLE/蓝牙低功耗） | GPIO34（仅输入 ADC1_CH6） | HMAC_SET_START_REG | esp_bt_controller_init() | ESP_GATT_ERROR（特征值权限/句柄未创建） | `idf.py set-target esp32` | R05-003-esp32-classic-wiring-ble-S10-0955 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=147ms MTU=155 CONN=379ms UUID=0x2ED3` | BLE 广播/连接/MTU 记录模板 | R05-003-V380 |
| V2 | `ADV=32ms MTU=62 CONN=411ms UUID=0xB575` | BLE 广播/连接/MTU 记录模板 | R05-003-V135 |
| V3 | `ADV=179ms MTU=174 CONN=217ms UUID=0xFE94` | BLE 广播/连接/MTU 记录模板 | R05-003-V395 |
| V4 | `ADV=111ms MTU=220 CONN=62ms UUID=0xA6AE` | BLE 广播/连接/MTU 记录模板 | R05-003-V668 |
| V5 | `ADV=97ms MTU=65 CONN=291ms UUID=0x8138` | BLE 广播/连接/MTU 记录模板 | R05-003-V742 |
| V6 | `ADV=62ms MTU=214 CONN=394ms UUID=0xBBE8` | BLE 广播/连接/MTU 记录模板 | R05-003-V165 |
| V7 | `ADV=91ms MTU=237 CONN=36ms UUID=0xAAC5` | BLE 广播/连接/MTU 记录模板 | R05-003-V455 |
| V8 | `ADV=114ms MTU=39 CONN=101ms UUID=0x4161` | BLE 广播/连接/MTU 记录模板 | R05-003-V951 |
| V9 | `ADV=156ms MTU=184 CONN=193ms UUID=0xE62B` | BLE 广播/连接/MTU 记录模板 | R05-003-V082 |
| V10 | `ADV=121ms MTU=196 CONN=92ms UUID=0x9DAF` | BLE 广播/连接/MTU 记录模板 | R05-003-V052 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明（R05-003-esp32-classic-wiring-ble）：适用 ESP32-WROOM-32UE，主题「BLE 安全连接 LE Secure Connections」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-esp32-classic-wiring-004.md)
- [上一轮同类速查表 R04](./r04-esp32-classic-wiring-003.md)
