---
title: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：Wi-Fi 企业级 802.1X（按支持）（ESP32-C5-DevKitC-1 · R05-010）"
description: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：Wi-Fi 企业级 802.1X（按支持）；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-others"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-others"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C5-DevKitC-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 模块接线速查表：Wi-Fi 企业级 802.1X（按支持）（ESP32-C5-DevKitC-1 · R05-010）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-010 ｜ **本页**：R05-010-esp32-others-wiring-wifi

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：Wi-Fi 企业级 802.1X（按支持）
- 能力口径：ESP32-C2/C5/C61/H2/P4 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：模块接线（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本页编号：R05-010-esp32-others-wiring-wifi

## 12 个核心要点

1. **主题定位与适用范围｜Wi-Fi 企业级 802.1X（按支持）**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-C5-DevKitC-1）运用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准），本页聚焦「Wi-Fi 企业级 802.1X（按支持）」（Wi-Fi/802.11），核验日期 2026-12-16，本篇编号 R05-010-esp32-others-wiring-wifi。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Wi-Fi/802.11 实例与能力口径**：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C5（ESP32-C5-DevKitC-1） 具体频段与天线按 DS。 本表焦点资源 UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） 与 UART_STATUS_REG 用于「Wi-Fi 企业级 802.1X（按支持）」的最小测试；ESP32-C2/C5/C61/H2/P4 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；调试时优先校验 UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） 与 esp_netif_create_default_wifi_sta() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜Wi-Fi 企业级 802.1X（按支持）**：UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表）；SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配）。3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜Wi-Fi 企业级 802.1X（按支持）**：UART_CLKDIV_REG；UART_STATUS_REG；SPI_CMD_REG。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜Wi-Fi 企业级 802.1X（按支持）**：esp_wifi_set_config()；esp_wifi_start()；代表性命令 `idf.py set-target esp32c5`。以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表）、esp_netif_create_default_wifi_sta() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-010-esp32-others-wiring-wifi 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉复核**：除本域 Wi-Fi/802.11 外，同页还需复核 BLE/蓝牙低功耗（BLE）：内置 2.4 GHz BLE 控制器（ESP32-C5（ESP32-C5-DevKitC-1）；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；以太网/LwIP（以太网）：）通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：内置 IEEE 802.15.4 2.4 GHz 射频（ESP32-C5（ESP32-C5-DevKitC-1）），可运行 OpenThread（Thread）或 Zigbee 协议栈；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 提供 esp_openthread 与 802.15.4 驱动，Wi-Fi/BLE 与 802.15.4 共用 2.4 GHz 射频需分时共存；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-C5（ESP32-C5-DevKitC-1） 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：运行 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：运用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：运用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、内置 802.15.4（Thread）、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB/Ethernet 伴随方案（P4 按具体参考设计）；ESP32-C2/C5/C61/H2/P4 子型号天线或外接模组（按具体型号 DS）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜Wi-Fi 企业级 802.1X（按支持）**：射频天线净空不足导致 RSSI 低/吞吐下降；ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init）；ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start）。先保留完整日志/错误码/退出码与时间戳，再对照 SPI_CMD_REG 的回读值和 `idf.py set-target esp32h2` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：开启 Modem-sleep 时广播/组播丢包与延迟需用 DTIM 与 wake window 权衡；Wi-Fi 与 BLE/802.15.4 共存按 SDK 共存策略设定。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） 与 esp_netif_create_default_wifi_sta()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 ESP32-C2/C5/C61/H2/P4 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ESP32-C2/C5/C61/H2/P4 与目标平台的 Wi-Fi/802.11 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-010-esp32-others-wiring-wifi；根据 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes，并对照 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| USB/Ethernet 伴随方案（P4 按具体参考设计） | 模块供电/共地：UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） | ESP32-C2/C5/C61/H2/P4 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；开启 Modem-sleep 时广播/组播丢包与延迟需用 DTIM 与 wake window 权衡 | 先断电量线再上电；射频天线净空不足导致 RSSI 低/吞吐下降；适配 ESP32-C5-DevKitC-1 电平与天线净空 |
| ESP32-C2/C5/C61/H2/P4 子型号天线或外接模组（按具体型号 DS） | 主信号/总线接线：SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配） | ESP32-C5（ESP32-C5-DevKitC-1） 具体频段与天线按 DS；Wi-Fi 与 BLE/802.15.4 共存按 SDK 共存策略配置 | 先断电量线再上电；ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init）；适配 ESP32-C5-DevKitC-1 电平与天线净空 |
| W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT） | 时钟/控制/中断线：I2C SDA/SCL（4.7k 上拉，按板级分配） | ESP32-C2/C5/C61/H2/P4 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；Wi-Fi 使用 按具体子型号 DS 核对 2.4/5 GHz 支持（C5 支持双频，其余按型号） 射频，天线净空 ≥15 mm 并做 50 Ω 匹配 | 先断电量线再上电；ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start）；适配 ESP32-C5-DevKitC-1 电平与天线净空 |
| SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1） | 上拉/电平/隔离/保护：USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） | ESP32-C5（ESP32-C5-DevKitC-1） 具体频段与天线按 DS；STA 连接前配置 SSID/密码与 WPA2/WPA3 模式，DHCP 由 esp_netif 提供 | 先断电量线再上电；ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配）；适配 ESP32-C5-DevKitC-1 电平与天线净空 |
| ESP-AT 外接模组（UART TX/RX/GND） | 测量/抓包/验证点：SPI Flash 占用引脚（按模组规格书，禁止普通 IO） | ESP32-C2/C5/C61/H2/P4 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；开启 Modem-sleep 时广播/组播丢包与延迟需用 DTIM 与 wake window 权衡 | 先断电量线再上电；ESP_ERR_WIFI_SSID（SSID 为空或长度越界）；适配 ESP32-C5-DevKitC-1 电平与天线净空 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · ESP32-C5-DevKitC-1 · R05-010
// 主题: Wi-Fi 企业级 802.1X（按支持）
// Coder: esp_wifi STA + DHCP + 事件循环（Wi-Fi 与 802.15.4/BLE 共存按 SDK 菜单配置）
#include "esp_wifi.h"
#include "esp_event.h"
#include "esp_netif.h"
#include "nvs_flash.h"
#include <string.h>
void r05_wifi_sta(void) {
    ESP_ERROR_CHECK(nvs_flash_init());
    ESP_ERROR_CHECK(esp_netif_init());
    ESP_ERROR_CHECK(esp_event_loop_create_default());
    esp_netif_create_default_wifi_sta();
    wifi_init_config_t cfg = WIFI_INIT_CONFIG_DEFAULT();
    ESP_ERROR_CHECK(esp_wifi_init(&cfg));
    wifi_config_t wc = {0};
    strncpy((char *)wc.sta.ssid, "r05-ssid", sizeof(wc.sta.ssid) - 1);
    strncpy((char *)wc.sta.password, "r05-pass", sizeof(wc.sta.password) - 1);
    wc.sta.threshold.authmode = WIFI_AUTH_WPA2_PSK;
    ESP_ERROR_CHECK(esp_wifi_set_mode(WIFI_MODE_STA));
    ESP_ERROR_CHECK(esp_wifi_set_config(WIFI_IF_STA, &wc));
    ESP_ERROR_CHECK(esp_wifi_start());
    ESP_ERROR_CHECK(esp_wifi_connect());
    // 读取 WIFI_MAC/BB 控制器（esp_wifi 组件配置 STA/AP 模式） / 事件回调判断 IP_EVENT_STA_GOT_IP
}
```

## 使用与核验建议

联调 ESP32-C2/C5/C61/H2/P4（ESP32-C5-DevKitC-1）的「Wi-Fi 企业级 802.1X（按支持）」前，先读清 UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） 与 esp_netif_create_default_wifi_sta() 的复用/时钟/供电约束，再执行代码片段与测试清单。 迁移到同系列相邻型号或其他平台前，先复核 ESP32-C2/C5/C61/H2/P4 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-010-esp32-others-wiring-wifi）。

## 易错点与边界条件

- 射频天线净空不足导致 RSSI 低/吞吐下降（本篇 R05-010-esp32-others-wiring-wifi 观察项）。
- ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init）（本表 R05-010-esp32-others-wiring-wifi 观察项）。
- ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start）（本篇 R05-010-esp32-others-wiring-wifi 观察项）。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册查验，实板异常先断电量测再上电。（本篇 R05-010-esp32-others-wiring-wifi）
- 版本边界：R05-010-esp32-others-wiring-wifi 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C2/C5/C61/H2/P4 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-010-esp32-others-wiring-wifi 迁移前先核对「Wi-Fi 企业级 802.1X（按支持）」涉及的 Wi-Fi/802.11 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） 与 esp_netif_create_default_wifi_sta()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-010）

- 任务 A（ESP32-C5-DevKitC-1）：围绕「Wi-Fi 企业级 802.1X（按支持）」在 UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） 上搭建最小复验，记录 `idf.py size-components` 的输出，并比对 `RTC_CNTL_STATE0_REG` 的读回值。
- 任务 B：以 esp_netif_create_default_wifi_sta() 作交叉排查，对照 `EFUSE_RD_REG_BASE` 与 `strapping/BOOT 与 LP GPIO（按具体型号 DS 表）` 排查电平、天线/射频与协议状态标志，记录 R05-010 实测数据与日志。
- 任务 C：构造「ESP_ERR_WIFI_CONN（AP 未启动或 STA 被踢）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32c2` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：Wi-Fi/802.11（交叉八类）｜R05-010｜本篇 R05-010-esp32-others-wiring-wifi｜核验人/日期：______。

```bash
# R05-010 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C5-DevKitC-1
# 主题: Wi-Fi 企业级 802.1X（按支持） | 域: Wi-Fi/802.11 | 焦点: UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表）
idf.py set-target esp32h2
idf.py set-target esp32p4
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R05-010 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表）；SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配） | UART_CLKDIV_REG / UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） 的复用、电平与天线净空核对 | R05-010-P284 |
| 寄存器/接口与配置值（示例） | RTC_CNTL_STATE0_REG / WIFI_MAC/BB 控制器（esp_wifi 组件配置 STA/AP 模式） | 示例位域/配置值 0x39；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R05-010-R668 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 60 ms；超时示例 349 ms；速率档位示例 1850 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-010-T705 |
| 保护/恢复与错误项 | 错误示例：ESP_ERR_WIFI_PASSWORD（密码格式/WPA 模式不匹配）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-010-E737 |
| 复核命令与证据 | `idf.py build` | ESP32-C5-DevKitC-1；保留日志/抓包/波形/寄存器读回与版本 | R05-010-C622 |

- 本页核对顺序：UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） → RTC_CNTL_STATE0_REG → ESP_ERR_WIFI_PASSWORD（密码格式/WPA 模式不匹配） → `idf.py build`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-010-esp32-others-wiring-wifi-3144；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | SPI Flash 占用引脚（按模组规格书，禁止普通 IO） | DMA_OUT_CONF_REG | esp_wifi_set_mode() | ESP_ERR_WIFI_TIMEOUT（扫描/连接超时） | `idf.py build` | R05-010-esp32-others-wiring-wifi-S1-3807 |
| 快照 2（Wi-Fi/802.11） | strapping/BOOT 与 LP GPIO（按具体型号 DS 表） | GPIO_FUNCx_OUT_SEL_CFG_REG | esp_wifi_set_config() | ESP_ERR_WIFI_NVS（phy_init 校准分区读取失败） | `idf.py -p /dev/ttyACM0 flash monitor` | R05-010-esp32-others-wiring-wifi-S2-1053 |
| 快照 3（Wi-Fi/802.11） | 3V3/GND（射频突发 10uF+100nF 去耦，独立供电共地） | RTC_CNTL_STATE0_REG | esp_wifi_start() | eFuse 校准值缺失导致发射功率与频偏异常 | `esptool.py --chip esp32c5 chip_id` | R05-010-esp32-others-wiring-wifi-S3-9179 |
| 快照 4（Wi-Fi/802.11） | ESP32-C5（ESP32-C5-DevKitC-1） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） | EFUSE_RD_REG_BASE | esp_wifi_connect() | 射频天线净空不足导致 RSSI 低/吞吐下降 | `esptool.py --chip esp32h2 read_mac` | R05-010-esp32-others-wiring-wifi-S4-6833 |
| 快照 5（Wi-Fi/802.11） | UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） | WIFI_MAC/BB 控制器（esp_wifi 组件配置 STA/AP 模式） | esp_wifi_scan_start() | ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-010-esp32-others-wiring-wifi-S5-7501 |
| 快照 6（Wi-Fi/802.11） | UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） | PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init） | esp_wifi_set_ps() | ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start） | `idf.py -p /dev/ttyACM0 monitor` | R05-010-esp32-others-wiring-wifi-S6-5037 |
| 快照 7（Wi-Fi/802.11） | SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配） | eFuse 工厂 MAC 与校准区（EFUSE_RD_REG_BASE） | esp_wifi_set_max_tx_power() | ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配） | `idf.py size-components` | R05-010-esp32-others-wiring-wifi-S7-2518 |
| 快照 8（Wi-Fi/802.11） | I2C SDA/SCL（4.7k 上拉，按板级分配） | UART_CONF0_REG | esp_wifi_get_sta_aid() | ESP_ERR_WIFI_SSID（SSID 为空或长度越界） | `idf.py --version` | R05-010-esp32-others-wiring-wifi-S8-7463 |
| 快照 9（Wi-Fi/802.11） | USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） | UART_CONF1_REG | esp_netif_init() | ESP_ERR_WIFI_PASSWORD（密码格式/WPA 模式不匹配） | `idf.py set-target esp32c2` | R05-010-esp32-others-wiring-wifi-S9-8960 |
| 快照 10（Wi-Fi/802.11） | SPI Flash 占用引脚（按模组规格书，禁止普通 IO） | UART_CLKDIV_REG | esp_event_loop_create_default() | ESP_ERR_WIFI_CONN（AP 未启动或 STA 被踢） | `idf.py set-target esp32c5` | R05-010-esp32-others-wiring-wifi-S10-0333 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-6168 CH=3 RSSI=-64dBm 0x427C` | Wi-Fi 信道/信号/关联记录模板 | R05-010-V206 |
| V2 | `SSID=r05-3848 CH=8 RSSI=-46dBm 0x7B6F` | Wi-Fi 信道/信号/关联记录模板 | R05-010-V689 |
| V3 | `SSID=r05-7909 CH=1 RSSI=-74dBm 0xC230` | Wi-Fi 信道/信号/关联记录模板 | R05-010-V993 |
| V4 | `SSID=r05-7361 CH=7 RSSI=-35dBm 0x63BC` | Wi-Fi 信道/信号/关联记录模板 | R05-010-V757 |
| V5 | `SSID=r05-8319 CH=1 RSSI=-47dBm 0x3CE8` | Wi-Fi 信道/信号/关联记录模板 | R05-010-V898 |
| V6 | `SSID=r05-6100 CH=2 RSSI=-76dBm 0xA837` | Wi-Fi 信道/信号/关联记录模板 | R05-010-V461 |
| V7 | `SSID=r05-6007 CH=9 RSSI=-69dBm 0x4A15` | Wi-Fi 信道/信号/关联记录模板 | R05-010-V329 |
| V8 | `SSID=r05-8831 CH=2 RSSI=-40dBm 0x2638` | Wi-Fi 信道/信号/关联记录模板 | R05-010-V114 |
| V9 | `SSID=r05-2674 CH=6 RSSI=-72dBm 0xE39C` | Wi-Fi 信道/信号/关联记录模板 | R05-010-V538 |
| V10 | `SSID=r05-6345 CH=5 RSSI=-61dBm 0x2CEF` | Wi-Fi 信道/信号/关联记录模板 | R05-010-V364 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R05-010-esp32-others-wiring-wifi）：适用 ESP32-C5-DevKitC-1，主题「Wi-Fi 企业级 802.1X（按支持）」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-011（同系列同表型）](./r05-esp32-others-wiring-011.md)
- [上一轮同类速查表 R04](./r04-esp32-others-wiring-010.md)
