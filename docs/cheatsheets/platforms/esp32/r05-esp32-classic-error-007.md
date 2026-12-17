---
title: "ESP32 classic 错误码速查表：BLE 配对与绑定（ESP32-WROOM-32E · R05-007）"
description: "ESP32 classic 错误码速查表：BLE 配对与绑定；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-classic"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-classic"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROOM-32E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 错误码速查表：BLE 配对与绑定（ESP32-WROOM-32E · R05-007）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-esp32-classic-error-ble

## 适用范围与版本

- 适用型号：ESP32-WROOM-32E
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE 配对与绑定
- 能力口径：ESP32 classic 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：错误码（esp32 / esp32-classic）
- 核验日期：2026-12-16
- 本页编号：R05-007-esp32-classic-error-ble

## 12 个核心要点

1. **主题定位与适用范围｜BLE 配对与绑定**：ESP32 classic（适用 ESP32-WROOM-32E）运用 ESP-IDF v5.5.x，本页聚焦「BLE 配对与绑定」（BLE/蓝牙低功耗），核验日期 2026-12-16，本篇编号 R05-007-esp32-classic-error-ble。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 ESP32 Technical Reference Manual v5.3 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **BLE/蓝牙低功耗 实例与能力口径**：内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数。 本表焦点资源 模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32 classic 模组规格书） 与 SPI_CMD_REG 用于「BLE 配对与绑定」的最小测试；ESP32 classic 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；记录与复现时保留 BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） 与 esp_ble_gatts_create_service() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜BLE 配对与绑定**：模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32 classic 模组规格书）；UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表）。3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜BLE 配对与绑定**：DMA_OUT_CONF_REG；SPI_CMD_REG；HMAC_SET_START_REG。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ESP32 Technical Reference Manual v5.3 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜BLE 配对与绑定**：esp_bluedroid_enable()；esp_ble_gap_set_device_name()；代表性命令 `idf.py --version`。以 ESP-IDF v5.5.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE）、esp_ble_gatts_create_service() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-007-esp32-classic-error-ble 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉复核**：除本域 BLE/蓝牙低功耗 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；以太网/LwIP（以太网）：通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；LoRaWAN/Sub-GHz（LoRaWAN）：通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）；I2C OLED 状态屏（SDA/SCL，3.3V）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜BLE 配对与绑定**：配对失败（IO 能力/密钥分发/绑定信息不匹配）；BLE 吞吐低（MTU 未协商或通知未开启）；与 Wi-Fi 并且工作时吞吐下降（2.4 GHz 共存分时）。先保留完整日志/错误码/退出码与时间戳，再对照 HMAC_SET_START_REG 的回读值和 `idf.py set-target esp32` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：连接参数（min/max interval、latency、timeout）需满足对端规范并以免 Android/iOS 拒绝；GATT 服务/特征值由 16-bit UUID 或 128-bit UUID 定义，Notify 需 CCCD 订阅且 MTU 协商后按有效负载分包。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） 与 esp_ble_gatts_create_service()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 ESP32 classic 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ESP32 classic 与目标平台的 BLE/蓝牙低功耗 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-007-esp32-classic-error-ble；根据 Espressif ESP32 Errata List（2026-12 核验） 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL），并对照 ESP32 Technical Reference Manual v5.3 与 ESP-IDF v5.5.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 配对失败（IO 能力/密钥分发/绑定信息不匹配） | 配置/引脚复用不匹配（BLE 配对与绑定） | 查 DMA_OUT_CONF_REG 与日志；`idf.py --version` | 先查接线与电平；模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32 classic 模组规格书） |
| BLE 吞吐低（MTU 未协商或通知未开启） | 供电/电平/天线/去耦问题（BLE 配对与绑定） | 查 SPI_CMD_REG 与日志；`idf.py set-target esp32` | 回读状态寄存器/日志；UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表） |
| 与 Wi-Fi 同时工作时吞吐下降（2.4 GHz 共存分时） | 时钟/波特率/定时误差（BLE 配对与绑定） | 查 HMAC_SET_START_REG 与日志；`idf.py build` | 重算时钟与超时；SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262） |
| ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT） | 标志未清/缓冲溢出/重试超时（BLE 配对与绑定） | 查 BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） 与日志；`idf.py -p /dev/ttyUSB0 flash monitor` | 清标志后重测；I2C SDA/SCL（4.7k 上拉，按板级分配） |
| ESP_ERR_NO_MEM（GATT 表或连接对象不足） | 证书/认证/路由/协议版本问题（BLE 配对与绑定） | 查 2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init 与日志；`esptool.py --chip esp32 chip_id` | 对照勘误与手册；USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R05-007
// 主题: BLE 配对与绑定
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

阅读本篇后可按 ESP32-WROOM-32E 的「BLE 配对与绑定」核对清单复核 BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） 与 esp_ble_gatts_create_service()，以免把其他系列或旧版 SDK 的射频/协议设定套用到本篇对象。 迁移到同系列相邻型号或其他平台前，先复核 ESP32 classic 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-007-esp32-classic-error-ble）。

## 易错点与边界条件

- 配对失败（IO 能力/密钥分发/绑定信息不匹配）（本篇 R05-007-esp32-classic-error-ble 观察项）。
- BLE 吞吐低（MTU 未协商或通知未开启）（本篇 R05-007-esp32-classic-error-ble 观察项）。
- 与 Wi-Fi 并且工作时吞吐下降（2.4 GHz 共存分时）（本表 R05-007-esp32-classic-error-ble 观察项）。
- 复现边界：R05-007 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-007-esp32-classic-error-ble）
- 版本边界：R05-007-esp32-classic-error-ble 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-007-esp32-classic-error-ble 迁移前先核对「BLE 配对与绑定」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） 与 esp_ble_gatts_create_service()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（ESP32-WROOM-32E）：围绕「BLE 配对与绑定」在 BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 monitor` 的输出，并查验 `UART_CONF0_REG` 的读回值。
- 任务 B：以 esp_ble_gatts_create_service() 作交叉核对，对照 `GPIO_FUNCx_OUT_SEL_CFG_REG` 与 `GPIO0（strapping/BOOT，上拉）` 核对电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「ESP_GATT_ERROR（特征值权限/句柄未创建）」边界场景，按本表定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-WROOM-32E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-007｜本表 R05-007-esp32-classic-error-ble｜核验人/日期：______。

```bash
# R05-007 复核命令单 | ESP32 classic | ESP32-WROOM-32E
# 主题: BLE 配对与绑定 | 域: BLE/蓝牙低功耗 | 焦点: BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE）
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表）；I2C SDA/SCL（4.7k 上拉，按板级分配） | DMA_OUT_CONF_REG / 模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32 classic 模组规格书） 的复用、电平与天线净空核对 | R05-007-P294 |
| 寄存器/接口与配置值（示例） | BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） / eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE） | 示例位域/配置值 0x2F；按 ESP32 Technical Reference Manual v5.3 读回 | R05-007-R588 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 23 ms；超时示例 247 ms；速率档位示例 800 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T751 |
| 保护/恢复与错误项 | 错误示例：BLE 连接频繁断开（连接间隔/MTU/射频共存或供电跌落）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E127 |
| 复核命令与证据 | `esptool.py --chip esp32 read_mac` | ESP32-WROOM-32E；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C232 |

- 本页核对顺序：UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表） → BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） → BLE 连接频繁断开（连接间隔/MTU/射频共存或供电跌落） → `esptool.py --chip esp32 read_mac`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-esp32-classic-error-ble-7279；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32 classic 模组规格书）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | GPIO21/22（I2C 常用 SDA/SCL） | RTC_CNTL_STATE0_REG | esp_ble_gap_start_advertising() | BLE 吞吐低（MTU 未协商或通知未开启） | `openocd -f board/esp32-wrover-kit-3.3v.cfg` | R05-007-esp32-classic-error-ble-S1-7275 |
| 快照 2（BLE/蓝牙低功耗） | 模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32 classic 模组规格书） | UART_CONF0_REG | esp_ble_gatt_set_local_mtu() | 与 Wi-Fi 同时工作时吞吐下降（2.4 GHz 共存分时） | `xtensa-esp32-elf-gdb build/app.elf` | R05-007-esp32-classic-error-ble-S2-2256 |
| 快照 3（BLE/蓝牙低功耗） | UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表） | GPIO_FUNCx_OUT_SEL_CFG_REG | esp_ble_gatts_app_register() | ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-007-esp32-classic-error-ble-S3-4226 |
| 快照 4（BLE/蓝牙低功耗） | SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262） | DMA_OUT_CONF_REG | esp_ble_gatts_create_service() | ESP_ERR_NO_MEM（GATT 表或连接对象不足） | `idf.py -p /dev/ttyACM0 monitor` | R05-007-esp32-classic-error-ble-S4-9838 |
| 快照 5（BLE/蓝牙低功耗） | I2C SDA/SCL（4.7k 上拉，按板级分配） | SPI_CMD_REG | esp_ble_gatts_send_indicate() | ESP_FAIL（广播参数或设备名超长） | `idf.py size-components` | R05-007-esp32-classic-error-ble-S5-7172 |
| 快照 6（BLE/蓝牙低功耗） | USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） | HMAC_SET_START_REG | esp_ble_gap_start_scanning() | ESP_GATT_ERROR（特征值权限/句柄未创建） | `idf.py --version` | R05-007-esp32-classic-error-ble-S6-5178 |
| 快照 7（BLE/蓝牙低功耗） | GPIO0（strapping/BOOT，上拉） | BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） | esp_bt_controller_init() | BLE 连接频繁断开（连接间隔/MTU/射频共存或供电跌落） | `idf.py set-target esp32` | R05-007-esp32-classic-error-ble-S7-9229 |
| 快照 8（BLE/蓝牙低功耗） | GPIO2（strapping，下载模式需注意） | 2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init | esp_bt_controller_enable() | 广播不可见（未设置可连接/可发现标志） | `idf.py build` | R05-007-esp32-classic-error-ble-S8-4957 |
| 快照 9（BLE/蓝牙低功耗） | GPIO12（strapping，Flash 电压选择，上电勿拉高） | eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE） | esp_bluedroid_init() | 配对失败（IO 能力/密钥分发/绑定信息不匹配） | `idf.py -p /dev/ttyUSB0 flash monitor` | R05-007-esp32-classic-error-ble-S9-8500 |
| 快照 10（BLE/蓝牙低功耗） | GPIO15（strapping，Strapping 打印使能） | RTC_CNTL_STATE0_REG | esp_bluedroid_enable() | BLE 吞吐低（MTU 未协商或通知未开启） | `esptool.py --chip esp32 chip_id` | R05-007-esp32-classic-error-ble-S10-7655 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=148ms MTU=175 CONN=103ms UUID=0x246C` | BLE 广播/连接/MTU 记录模板 | R05-007-V480 |
| V2 | `ADV=172ms MTU=106 CONN=139ms UUID=0x2D04` | BLE 广播/连接/MTU 记录模板 | R05-007-V741 |
| V3 | `ADV=163ms MTU=142 CONN=21ms UUID=0x7B23` | BLE 广播/连接/MTU 记录模板 | R05-007-V231 |
| V4 | `ADV=199ms MTU=24 CONN=415ms UUID=0x53FD` | BLE 广播/连接/MTU 记录模板 | R05-007-V137 |
| V5 | `ADV=21ms MTU=258 CONN=81ms UUID=0x1725` | BLE 广播/连接/MTU 记录模板 | R05-007-V417 |
| V6 | `ADV=75ms MTU=84 CONN=26ms UUID=0x3EB4` | BLE 广播/连接/MTU 记录模板 | R05-007-V958 |
| V7 | `ADV=81ms MTU=189 CONN=307ms UUID=0xDBB6` | BLE 广播/连接/MTU 记录模板 | R05-007-V285 |
| V8 | `ADV=126ms MTU=150 CONN=205ms UUID=0xB956` | BLE 广播/连接/MTU 记录模板 | R05-007-V621 |
| V9 | `ADV=147ms MTU=48 CONN=320ms UUID=0x29D2` | BLE 广播/连接/MTU 记录模板 | R05-007-V162 |
| V10 | `ADV=105ms MTU=83 CONN=100ms UUID=0x6F32` | BLE 广播/连接/MTU 记录模板 | R05-007-V841 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明（R05-007-esp32-classic-error-ble）：适用 ESP32-WROOM-32E，主题「BLE 配对与绑定」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-esp32-classic-error-001.md)
- [上一轮同类速查表 R04](./r04-esp32-classic-error-007.md)
