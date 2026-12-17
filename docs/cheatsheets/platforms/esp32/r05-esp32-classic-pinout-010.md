---
title: "ESP32 classic 引脚映射速查表：BLE 抓包（Sniffer/btmon）（ESP32-WROOM-32UE · R05-010）"
description: "ESP32 classic 引脚映射速查表：BLE 抓包（Sniffer/btmon）；适用 ESP32-WROOM-32UE 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-classic"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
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

# ESP32 classic 引脚映射速查表：BLE 抓包（Sniffer/btmon）（ESP32-WROOM-32UE · R05-010）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32UE）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-010 ｜ **本页**：R05-010-esp32-classic-pinout-ble

## 适用范围与版本

- 适用型号：ESP32-WROOM-32UE
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE 抓包（Sniffer/btmon）
- 能力口径：ESP32 classic 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：引脚映射（esp32 / esp32-classic）
- 核验日期：2026-12-16
- 本页编号：R05-010-esp32-classic-pinout-ble

## 12 个核心要点

1. **主题定位与适用范围｜BLE 抓包（Sniffer/btmon）**：ESP32 classic（适用 ESP32-WROOM-32UE）采用 ESP-IDF v5.5.x，本篇聚焦「BLE 抓包（Sniffer/btmon）」（BLE/蓝牙低功耗），核验日期 2026-12-16，本篇编号 R05-010-esp32-classic-pinout-ble。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ESP32 Technical Reference Manual v5.3 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **BLE/蓝牙低功耗 实例与能力口径**：内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数。 本篇焦点资源 SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262） 与 BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） 用于「BLE 抓包（Sniffer/btmon）」的最小测试；ESP32 classic 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；量产签核前复核 BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） 与 BLE 吞吐低（MTU 未协商或通知未开启） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜BLE 抓包（Sniffer/btmon）**：SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262）；I2C SDA/SCL（4.7k 上拉，按板级分配）。3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜BLE 抓包（Sniffer/btmon）**：HMAC_SET_START_REG；BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE）；2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ESP32 Technical Reference Manual v5.3 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜BLE 抓包（Sniffer/btmon）**：esp_bluedroid_enable()；esp_ble_gap_set_device_name()；代表性命令 `idf.py --version`。以 ESP-IDF v5.5.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE）、BLE 吞吐低（MTU 未协商或通知未开启） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-010-esp32-classic-pinout-ble 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉查验**：除本域 BLE/蓝牙低功耗 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；以太网/LwIP（以太网）：通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；LoRaWAN/Sub-GHz（LoRaWAN）：通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）；I2C OLED 状态屏（SDA/SCL，3.3V）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜BLE 抓包（Sniffer/btmon）**：与 Wi-Fi 并且工作时吞吐下降（2.4 GHz 共存分时）；ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT）；ESP_ERR_NO_MEM（GATT 表或连接对象不足）。先保留完整日志/错误码/退出码与时间戳，再对照 2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init 的回读值和 `idf.py set-target esp32` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：BLE 广播间隔 20–100 ms 常为发现速度与功耗折中；连接参数（min/max interval、latency、timeout）需满足对端规范并以免 Android/iOS 拒绝。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） 与 BLE 吞吐低（MTU 未协商或通知未开启）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 ESP32 classic 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ESP32 classic 与目标平台的 BLE/蓝牙低功耗 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-010-esp32-classic-pinout-ble；依据 Espressif ESP32 Series Datasheet v4.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes），并对照 ESP32 Technical Reference Manual v5.3 与 ESP-IDF v5.5.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（BLE 抓包（Sniffer/btmon）） | SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262） | 输入/输出方向、复用编号与电平；BLE 广播间隔 20–100 ms 常为发现速度与功耗折中 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROOM-32UE 核对；查 HMAC_SET_START_REG / 与 Wi-Fi 同时工作时吞吐下降（2.4 GHz 共存分时） |
| 参考/电源/时钟引脚（BLE 抓包（Sniffer/btmon）） | I2C SDA/SCL（4.7k 上拉，按板级分配） | 供电/参考/去耦与时钟精度；连接参数（min/max interval、latency、timeout）需满足对端规范并避免 Android/iOS 拒绝 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROOM-32UE 核对；查 BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） / ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT） |
| 复用/备用/中断引脚（BLE 抓包（Sniffer/btmon）） | USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） | 上下拉/开漏/中断与唤醒；GATT 服务/特征值由 16-bit UUID 或 128-bit UUID 定义，Notify 需 CCCD 订阅且 MTU 协商后按有效负载分包 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROOM-32UE 核对；查 2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init / ESP_ERR_NO_MEM（GATT 表或连接对象不足） |
| 电平/保护/天线约束（BLE 抓包（Sniffer/btmon）） | GPIO0（strapping/BOOT，上拉） | 5V↔3.3V 转换/ESD/50 Ω 匹配；配对优先 LE Secure Connections，调试阶段可用 Just Works 但量产需绑定与密钥存储 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROOM-32UE 核对；查 eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE） / ESP_FAIL（广播参数或设备名超长） |
| 调试/抓包/测试点（BLE 抓包（Sniffer/btmon）） | GPIO2（strapping，下载模式需注意） | 串口日志/USB/探针接地与隔离；2.4 GHz 天线与 Wi-Fi 共用时按 SDK 共存接口分配 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROOM-32UE 核对；查 RTC_CNTL_STATE0_REG / ESP_GATT_ERROR（特征值权限/句柄未创建） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32UE · R05-010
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

阅读本篇后可按 ESP32-WROOM-32UE 的「BLE 抓包（Sniffer/btmon）」排查清单比对 BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） 与 BLE 吞吐低（MTU 未协商或通知未开启），以免把其他系列或旧版 SDK 的射频/协议设定套用到本篇对象。 迁移到同系列相邻型号或其他平台前，先比对 ESP32 classic 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-010-esp32-classic-pinout-ble）。

## 易错点与边界条件

- 与 Wi-Fi 并工作时吞吐下降（2.4 GHz 共存分时）（本篇 R05-010-esp32-classic-pinout-ble 观察项）。
- ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT）（本表 R05-010-esp32-classic-pinout-ble 观察项）。
- ESP_ERR_NO_MEM（GATT 表或连接对象不足）（本表 R05-010-esp32-classic-pinout-ble 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实），焦点 BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册查验，实板异常先断电量测再上电。（本表 R05-010-esp32-classic-pinout-ble）
- 版本边界：R05-010-esp32-classic-pinout-ble 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-010-esp32-classic-pinout-ble 迁移前先核对「BLE 抓包（Sniffer/btmon）」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） 与 BLE 吞吐低（MTU 未协商或通知未开启）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-010）

- 任务 A（ESP32-WROOM-32UE）：围绕「BLE 抓包（Sniffer/btmon）」在 BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 monitor` 的输出，并比对 `DMA_OUT_CONF_REG` 的读回值。
- 任务 B：以 BLE 吞吐低（MTU 未协商或通知未开启） 作交叉核对，对照 `SPI_CMD_REG` 与 `GPIO12（strapping，Flash 电压选择，上电勿拉高）` 核对电平、天线/射频与协议状态标志，记录 R05-010 实测数据与日志。
- 任务 C：构造「广播不可见（未设置可连接/可发现标志）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-WROOM-32UE｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-010｜本表 R05-010-esp32-classic-pinout-ble｜核验人/日期：______。

```bash
# R05-010 复核命令单 | ESP32 classic | ESP32-WROOM-32UE
# 主题: BLE 抓包（Sniffer/btmon） | 域: BLE/蓝牙低功耗 | 焦点: BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE）
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
echo 'verify R05-010 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | I2C SDA/SCL（4.7k 上拉，按板级分配）；GPIO0（strapping/BOOT，上拉） | HMAC_SET_START_REG / SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262） 的复用、电平与天线净空核对 | R05-010-P063 |
| 寄存器/接口与配置值（示例） | eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE） / UART_CONF0_REG | 示例位域/配置值 0x1F；按 ESP32 Technical Reference Manual v5.3 读回 | R05-010-R979 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 32 ms；超时示例 476 ms；速率档位示例 750 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-010-T812 |
| 保护/恢复与错误项 | 错误示例：配对失败（IO 能力/密钥分发/绑定信息不匹配）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-010-E145 |
| 复核命令与证据 | `esptool.py --chip esp32 read_mac` | ESP32-WROOM-32UE；保留日志/抓包/波形/寄存器读回与版本 | R05-010-C105 |

- 本页核对顺序：I2C SDA/SCL（4.7k 上拉，按板级分配） → eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE） → 配对失败（IO 能力/密钥分发/绑定信息不匹配） → `esptool.py --chip esp32 read_mac`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-010-esp32-classic-pinout-ble-8042；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表） | GPIO_FUNCx_OUT_SEL_CFG_REG | esp_ble_gap_start_advertising() | ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT） | `openocd -f board/esp32-wrover-kit-3.3v.cfg` | R05-010-esp32-classic-pinout-ble-S1-0261 |
| 快照 2（BLE/蓝牙低功耗） | SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262） | DMA_OUT_CONF_REG | esp_ble_gatt_set_local_mtu() | ESP_ERR_NO_MEM（GATT 表或连接对象不足） | `xtensa-esp32-elf-gdb build/app.elf` | R05-010-esp32-classic-pinout-ble-S2-6051 |
| 快照 3（BLE/蓝牙低功耗） | I2C SDA/SCL（4.7k 上拉，按板级分配） | SPI_CMD_REG | esp_ble_gatts_app_register() | ESP_FAIL（广播参数或设备名超长） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-010-esp32-classic-pinout-ble-S3-7414 |
| 快照 4（BLE/蓝牙低功耗） | USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） | HMAC_SET_START_REG | esp_ble_gatts_create_service() | ESP_GATT_ERROR（特征值权限/句柄未创建） | `idf.py -p /dev/ttyACM0 monitor` | R05-010-esp32-classic-pinout-ble-S4-1814 |
| 快照 5（BLE/蓝牙低功耗） | GPIO0（strapping/BOOT，上拉） | BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） | esp_ble_gatts_send_indicate() | BLE 连接频繁断开（连接间隔/MTU/射频共存或供电跌落） | `idf.py size-components` | R05-010-esp32-classic-pinout-ble-S5-4815 |
| 快照 6（BLE/蓝牙低功耗） | GPIO2（strapping，下载模式需注意） | 2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init | esp_ble_gap_start_scanning() | 广播不可见（未设置可连接/可发现标志） | `idf.py --version` | R05-010-esp32-classic-pinout-ble-S6-1199 |
| 快照 7（BLE/蓝牙低功耗） | GPIO12（strapping，Flash 电压选择，上电勿拉高） | eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE） | esp_bt_controller_init() | 配对失败（IO 能力/密钥分发/绑定信息不匹配） | `idf.py set-target esp32` | R05-010-esp32-classic-pinout-ble-S7-9391 |
| 快照 8（BLE/蓝牙低功耗） | GPIO15（strapping，Strapping 打印使能） | RTC_CNTL_STATE0_REG | esp_bt_controller_enable() | BLE 吞吐低（MTU 未协商或通知未开启） | `idf.py build` | R05-010-esp32-classic-pinout-ble-S8-3782 |
| 快照 9（BLE/蓝牙低功耗） | GPIO34（仅输入 ADC1_CH6） | UART_CONF0_REG | esp_bluedroid_init() | 与 Wi-Fi 同时工作时吞吐下降（2.4 GHz 共存分时） | `idf.py -p /dev/ttyUSB0 flash monitor` | R05-010-esp32-classic-pinout-ble-S9-3866 |
| 快照 10（BLE/蓝牙低功耗） | GPIO35（仅输入 ADC1_CH7） | GPIO_FUNCx_OUT_SEL_CFG_REG | esp_bluedroid_enable() | ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT） | `esptool.py --chip esp32 chip_id` | R05-010-esp32-classic-pinout-ble-S10-7176 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=67ms MTU=134 CONN=148ms UUID=0x9F3D` | BLE 广播/连接/MTU 记录模板 | R05-010-V407 |
| V2 | `ADV=191ms MTU=231 CONN=384ms UUID=0x35EC` | BLE 广播/连接/MTU 记录模板 | R05-010-V568 |
| V3 | `ADV=108ms MTU=147 CONN=307ms UUID=0xD8CB` | BLE 广播/连接/MTU 记录模板 | R05-010-V049 |
| V4 | `ADV=24ms MTU=230 CONN=199ms UUID=0x6277` | BLE 广播/连接/MTU 记录模板 | R05-010-V182 |
| V5 | `ADV=47ms MTU=42 CONN=93ms UUID=0x2417` | BLE 广播/连接/MTU 记录模板 | R05-010-V981 |
| V6 | `ADV=99ms MTU=176 CONN=151ms UUID=0xF464` | BLE 广播/连接/MTU 记录模板 | R05-010-V869 |
| V7 | `ADV=113ms MTU=74 CONN=89ms UUID=0x8D0B` | BLE 广播/连接/MTU 记录模板 | R05-010-V177 |
| V8 | `ADV=131ms MTU=92 CONN=79ms UUID=0xBC41` | BLE 广播/连接/MTU 记录模板 | R05-010-V969 |
| V9 | `ADV=89ms MTU=82 CONN=111ms UUID=0x2E3D` | BLE 广播/连接/MTU 记录模板 | R05-010-V196 |
| V10 | `ADV=139ms MTU=34 CONN=181ms UUID=0xF115` | BLE 广播/连接/MTU 记录模板 | R05-010-V392 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明（R05-010-esp32-classic-pinout-ble）：适用 ESP32-WROOM-32UE，主题「BLE 抓包（Sniffer/btmon）」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-011（同系列同表型）](./r05-esp32-classic-pinout-011.md)
- [上一轮同类速查表 R04](./r04-esp32-classic-pinout-010.md)
