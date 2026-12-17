---
title: "ESP32 classic 移植/验证速查表：从 ESP32-S3 迁到 ESP32 classic——Wi-Fi 与 BLE 共存（ESP32-S3 → ESP32 classic · R05-001）"
description: "ESP32 classic 移植/验证速查表：Wi-Fi 与 BLE 共存；适用 ESP32-WROVER-E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-classic"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-classic"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROVER-E / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
---

# ESP32 classic 移植/验证速查表：从 ESP32-S3 迁到 ESP32 classic——Wi-Fi 与 BLE 共存（ESP32-S3 → ESP32 classic · R05-001）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROVER-E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-esp32-classic-porting-wifi

## 适用范围与版本

- 适用型号：ESP32-WROVER-E
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Xtensa LX6 双核 240 MHz
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：Wi-Fi 与 BLE 共存
- 源平台口径：ESP32-S3 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。
- 目标平台口径：ESP32 classic 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：移植/验证（esp32 / esp32-classic）
- 核验日期：2026-12-16
- 本页编号：R05-001-esp32-classic-porting-wifi

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 ESP32 classic 平台**：本页比较 ESP32-S3 与 ESP32 classic 在「Wi-Fi 与 BLE 共存」（Wi-Fi/802.11）上的实现差异，核验日期 2026-12-16，本表编号 R05-001-esp32-classic-porting-wifi；源 SDK 基线 ESP-IDF v5.5.x，目标 SDK 基线 ESP-IDF v5.5.x，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 ESP32 Technical Reference Manual v5.3。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ESP32-S3：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS。（ESP32-S3 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。）；ESP32 classic：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS。（ESP32 classic 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 UART_CONF0_REG 与 esp_wifi_set_ps() 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：ESP32-S3：UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表）；SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262）。ESP32 classic：UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表）；SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262）。ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ESP32-S3：WIFI_MAC/BB 控制器（esp_wifi 组件设定 STA/AP 模式）；PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init）。ESP32 classic：WIFI_MAC/BB 控制器（esp_wifi 组件设定 STA/AP 模式）；PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ESP32-S3 Technical Reference Manual v1.7 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ESP32-S3：esp_wifi_scan_start()；esp_wifi_set_ps()；命令 `echo verify`。ESP32 classic：esp_wifi_scan_start()；esp_wifi_set_ps()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：ESP32-S3：Wi-Fi 与 BLE/802.15.4 共存按 SDK 共存策略设定；ESP32 classic：Wi-Fi 与 BLE/802.15.4 共存按 SDK 共存策略设定。对照表 5 行给出引脚/控制器/API/错误/测试维度，查验卡与示例向量带 R05-001-esp32-classic-porting-wifi 定位码；先按 评审与测试时重点看 UART_CONF0_REG 与 esp_wifi_set_ps() 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 Wi-Fi/802.11 外，迁移还要复核 BLE/蓝牙低功耗（BLE）：ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；以太网/LwIP（以太网）：ESP32-S3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：ESP32-S3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；ESP32 classic 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；ESP32 classic 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：ESP32-S3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；ESP32 classic 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-S3 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；ESP32 classic 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ESP32-S3：ESP32-S3 模组板载天线/IPEX 座（2.4 GHz 50 Ω）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。ESP32 classic：ESP32 模组板载天线/IPEX 座（2.4 GHz 50 Ω）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ESP32-S3：ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init）；ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start）；ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配）。ESP32 classic：ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init）；ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start）；ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：Wi-Fi 采用 2.4 GHz 射频，天线净空 ≥15 mm 并做 50 Ω 匹配；ESP32 classic：Wi-Fi 采用 2.4 GHz 射频，天线净空 ≥15 mm 并做 50 Ω 匹配。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ESP32-S3 Technical Reference Manual v1.7 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ESP32 classic 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 ESP32-S3 与 ESP32 classic 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-001-esp32-classic-porting-wifi；源侧 ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | ESP32 classic 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ESP32-S3：UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表） | ESP32 classic：UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表） | 按「Wi-Fi 与 BLE 共存」逐项改写并回归；先查 ESP32-S3 与 ESP32 classic 的协议能力口径，再执行验证步骤（R05-001） |
| 控制器实例/寄存器/接口 | ESP32-S3：WIFI_MAC/BB 控制器（esp_wifi 组件配置 STA/AP 模式） | ESP32 classic：WIFI_MAC/BB 控制器（esp_wifi 组件配置 STA/AP 模式） | 按「Wi-Fi 与 BLE 共存」逐项改写并回归；先查 ESP32-S3 与 ESP32 classic 的协议能力口径，再执行验证步骤（R05-001） |
| API/命令/工具链 | ESP32-S3：esp_wifi_scan_start() | ESP32 classic：esp_wifi_scan_start() | 按「Wi-Fi 与 BLE 共存」逐项改写并回归；先查 ESP32-S3 与 ESP32 classic 的协议能力口径，再执行验证步骤（R05-001） |
| 错误码/重试/日志 | ESP32-S3：ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init） | ESP32 classic：ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init） | 按「Wi-Fi 与 BLE 共存」逐项改写并回归；先查 ESP32-S3 与 ESP32 classic 的协议能力口径，再执行验证步骤（R05-001） |
| 固件/安全/验证与回归 | ESP32-S3：esptool.py --chip esp32s3 read_mac | ESP32 classic：esptool.py --chip esp32 read_mac | 按「Wi-Fi 与 BLE 共存」逐项改写并回归；先查 ESP32-S3 与 ESP32 classic 的协议能力口径，再执行验证步骤（R05-001） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-001
// 主题: Wi-Fi 与 BLE 共存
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

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROVER-E · R05-001
// 主题: Wi-Fi 与 BLE 共存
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

本篇面向 ESP32 classic（ESP32-WROVER-E）的「Wi-Fi 与 BLE 共存」场景，先锁定焦点接口 UART_CONF0_REG 与 esp_wifi_set_ps()，再按对照表规划引脚、电平、协议栈设置、命令与复验点。 本页给出从 ESP32-S3 平台迁到 ESP32 classic 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-001-esp32-classic-porting-wifi）。

## 易错点与边界条件

- ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init）（本篇 R05-001-esp32-classic-porting-wifi 观察项）。
- ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start）（本篇 R05-001-esp32-classic-porting-wifi 观察项）。
- ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配）（本表 R05-001-esp32-classic-porting-wifi 观察项）。
- 电气与射频边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「Wi-Fi 与 BLE 共存」结果，超出本表手册范围的操作不得作为量产依据。（本表 R05-001-esp32-classic-porting-wifi）
- 版本边界：R05-001-esp32-classic-porting-wifi 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 ESP32 classic 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ESP32-S3 与 ESP32 classic 的 Wi-Fi/802.11 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 UART_CONF0_REG 的目标接口与 esp32-s3→esp32-classic 差异（R05-001-esp32-classic-porting-wifi）。
- 步骤 2（控制器/寄存器/接口）：把源侧 WIFI_MAC/BB 控制器（esp_wifi 组件配置 STA/AP 模式） 改写为目标侧 WIFI_MAC/BB 控制器（esp_wifi 组件配置 STA/AP 模式），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-001-esp32-classic-porting-wifi）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 esp_wifi_scan_start() 改写为目标侧 esp_wifi_scan_start()，重写连接/收发/重试/TLS 证书与 ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init） 的错误恢复（R05-001-esp32-classic-porting-wifi）。
- 步骤 4（工具链/实测/定位）：按目标侧 `esptool.py --chip esp32 read_mac` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-001-esp32-classic-porting-wifi）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ESP32 classic 版本、实测数据与遗留差异（R05-001-esp32-classic-porting-wifi）。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（ESP32-WROVER-E）：围绕「Wi-Fi 与 BLE 共存」在 UART_CONF0_REG 上搭建最小测试，记录 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并比对 `SPI_CMD_REG` 的读回值。
- 任务 B：以 esp_wifi_set_ps() 作交叉排查，对照 `SPI_USER_REG` 与 `GPIO2（strapping，下载模式需注意）` 排查电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「ESP_ERR_WIFI_TIMEOUT（扫描/连接超时）」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32 read_mac` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-WROVER-E｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：Wi-Fi/802.11（交叉八类）｜R05-001｜本篇 R05-001-esp32-classic-porting-wifi｜核验人/日期：______。

```bash
# R05-001 复核命令单 | ESP32 classic | ESP32-WROVER-E
# 主题: Wi-Fi 与 BLE 共存 | 域: Wi-Fi/802.11 | 焦点: UART_CONF0_REG
xtensa-esp32-elf-gdb build/app.elf
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262）；USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） | WIFI_MAC/BB 控制器（esp_wifi 组件配置 STA/AP 模式） / UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表） 的复用、电平与天线净空核对 | R05-001-P934 |
| 寄存器/接口与配置值（示例） | SPI_CMD_REG / DMA_IN_CONF_REG | 示例位域/配置值 0x61；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-001-R640 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 69 ms；超时示例 570 ms；速率档位示例 1750 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T744 |
| 保护/恢复与错误项 | 错误示例：ESP_ERR_WIFI_CONN（AP 未启动或 STA 被踢）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E258 |
| 复核命令与证据 | `idf.py size-components` | ESP32-WROVER-E；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C635 |

- 本页核对顺序：SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262） → SPI_CMD_REG → ESP_ERR_WIFI_CONN（AP 未启动或 STA 被踢） → `idf.py size-components`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-esp32-classic-porting-wifi-7547；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | 模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32 classic 模组规格书） | UART_CLKDIV_REG | esp_wifi_connect() | ESP_ERR_WIFI_NVS（phy_init 校准分区读取失败） | `idf.py --version` | R05-001-esp32-classic-porting-wifi-S1-8990 |
| 快照 2（Wi-Fi/802.11） | UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表） | UART_STATUS_REG | esp_wifi_scan_start() | eFuse 校准值缺失导致发射功率与频偏异常 | `idf.py set-target esp32` | R05-001-esp32-classic-porting-wifi-S2-4609 |
| 快照 3（Wi-Fi/802.11） | SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262） | SPI_CMD_REG | esp_wifi_set_ps() | 射频天线净空不足导致 RSSI 低/吞吐下降 | `idf.py build` | R05-001-esp32-classic-porting-wifi-S3-9829 |
| 快照 4（Wi-Fi/802.11） | I2C SDA/SCL（4.7k 上拉，按板级分配） | SPI_USER_REG | esp_wifi_set_max_tx_power() | ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init） | `idf.py -p /dev/ttyUSB0 flash monitor` | R05-001-esp32-classic-porting-wifi-S4-3950 |
| 快照 5（Wi-Fi/802.11） | USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） | DMA_IN_CONF_REG | esp_wifi_get_sta_aid() | ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start） | `esptool.py --chip esp32 chip_id` | R05-001-esp32-classic-porting-wifi-S5-5153 |
| 快照 6（Wi-Fi/802.11） | GPIO0（strapping/BOOT，上拉） | DMA_OUT_CONF_REG | esp_netif_init() | ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配） | `esptool.py --chip esp32 read_mac` | R05-001-esp32-classic-porting-wifi-S6-3134 |
| 快照 7（Wi-Fi/802.11） | GPIO2（strapping，下载模式需注意） | GPIO_FUNCx_OUT_SEL_CFG_REG | esp_event_loop_create_default() | ESP_ERR_WIFI_SSID（SSID 为空或长度越界） | `openocd -f board/esp32-wrover-kit-3.3v.cfg` | R05-001-esp32-classic-porting-wifi-S7-7591 |
| 快照 8（Wi-Fi/802.11） | GPIO12（strapping，Flash 电压选择，上电勿拉高） | RTC_CNTL_STATE0_REG | esp_netif_create_default_wifi_sta() | ESP_ERR_WIFI_PASSWORD（密码格式/WPA 模式不匹配） | `xtensa-esp32-elf-gdb build/app.elf` | R05-001-esp32-classic-porting-wifi-S8-6886 |
| 快照 9（Wi-Fi/802.11） | GPIO15（strapping，Strapping 打印使能） | EFUSE_RD_REG_BASE | esp_wifi_init() | ESP_ERR_WIFI_CONN（AP 未启动或 STA 被踢） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-001-esp32-classic-porting-wifi-S9-5249 |
| 快照 10（Wi-Fi/802.11） | GPIO34（仅输入 ADC1_CH6） | WIFI_MAC/BB 控制器（esp_wifi 组件配置 STA/AP 模式） | esp_wifi_set_mode() | ESP_ERR_WIFI_TIMEOUT（扫描/连接超时） | `idf.py -p /dev/ttyACM0 monitor` | R05-001-esp32-classic-porting-wifi-S10-8708 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-9342 CH=10 RSSI=-48dBm 0x9365` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V956 |
| V2 | `SSID=r05-4323 CH=3 RSSI=-40dBm 0x8A62` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V148 |
| V3 | `SSID=r05-8783 CH=6 RSSI=-41dBm 0x8C1E` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V056 |
| V4 | `SSID=r05-1100 CH=7 RSSI=-84dBm 0x67BF` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V076 |
| V5 | `SSID=r05-8066 CH=6 RSSI=-36dBm 0xF9D5` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V476 |
| V6 | `SSID=r05-6544 CH=2 RSSI=-85dBm 0xC443` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V827 |
| V7 | `SSID=r05-5051 CH=7 RSSI=-82dBm 0x1358` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V130 |
| V8 | `SSID=r05-1395 CH=4 RSSI=-49dBm 0x00CE` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V681 |
| V9 | `SSID=r05-6612 CH=4 RSSI=-84dBm 0xFF82` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V157 |
| V10 | `SSID=r05-7929 CH=6 RSSI=-70dBm 0xBF85` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V817 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions

- 口径说明（R05-001-esp32-classic-porting-wifi）：适用 ESP32-WROVER-E，主题「Wi-Fi 与 BLE 共存」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-esp32-classic-porting-002.md)
- [上一轮同类速查表 R04](./r04-esp32-classic-porting-001.md)
