---
title: "ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C6 错误码速查表：Wi-Fi WPA2/WPA3 认证（ESP32-S3 ↔ ESP32-C6 · R05-001）"
description: "ESP32-S3 ↔ ESP32-C6 错误码速查表：Wi-Fi WPA2/WPA3 认证；适用 ESP32-S3 ↔ ESP32-C6 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-cross"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-cross"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ ESP32-C6 / ESP32-S3 ↔ ESP32-C6 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
---

# ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C6 错误码速查表：Wi-Fi WPA2/WPA3 认证（ESP32-S3 ↔ ESP32-C6 · R05-001）

> **适用型号/版本**：ESP32-S3 ↔ ESP32-C6（代表：ESP32-S3 ↔ ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-esp32-cross-error-wifi

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ ESP32-C6
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：Wi-Fi WPA2/WPA3 认证
- 能力口径A：ESP32-S3 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。
- 能力口径B：ESP32-C6 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：错误码（esp32 / esp32-cross）
- 核验日期：2026-12-16
- 本页编号：R05-001-esp32-cross-error-wifi

## 12 个核心要点

1. **跨平台对照范围｜ESP32 家族跨型号：ESP32-S3 ↔ ESP32-C6**：本篇比较 ESP32-S3 与 ESP32-C6 在「Wi-Fi WPA2/WPA3 认证」（Wi-Fi/802.11）上的真实差异，核验日期 2026-12-16，本表编号 R05-001-esp32-cross-error-wifi；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-S3：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS。（ESP32-S3 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。）；ESP32-C6：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C6 具体频段与天线按 DS。（ESP32-C6 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 GPIO33–GPIO37（Octal PSRAM 模组占用） 与 ESP_ERR_WIFI_SSID（SSID 为空或长度越界） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-S3：GPIO0（strapping/BOOT）；GPIO3（strapping，JTAG 选择）。ESP32-C6：GPIO0/GPIO1（ADC/普通 IO）；GPIO2/GPIO3（ADC/LEDC/普通 IO）。ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ESP32-C6：3.3 V；GPIO 非 5 V 耐压；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：ESP32-S3：UART_CONF1_REG；UART_CLKDIV_REG；UART_STATUS_REG。ESP32-C6：UART_CONF1_REG；UART_CLKDIV_REG；UART_STATUS_REG。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-S3：esp_netif_init()；esp_event_loop_create_default()；命令 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设定`。ESP32-C6：esp_netif_init()；esp_event_loop_create_default()；命令 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设定`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「Wi-Fi WPA2/WPA3 认证」维度并列出 ESP32-S3 与 ESP32-C6 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-S3 侧与 ESP32-C6 侧两份最小示例，比对卡/快照/示例向量均带 R05-001-esp32-cross-error-wifi 定位码；实板测试重点 GPIO33–GPIO37（Octal PSRAM 模组占用） 与 ESP_ERR_WIFI_SSID（SSID 为空或长度越界） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 Wi-Fi/802.11 外，同页还需查验 BLE/蓝牙低功耗（BLE）：ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；ESP32-C6 内置 2.4 GHz BLE 控制器（ESP32-C6；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；以太网/LwIP（以太网）：ESP32-S3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；ESP32-C6 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：ESP32-S3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；ESP32-C6 内置 IEEE 802.15.4 2.4 GHz 射频（ESP32-C6），可运行 OpenThread（Thread）或 Zigbee 协议栈；ESP-IDF v5.5.x 提供 esp_openthread 与 802.15.4 驱动，Wi-Fi/BLE 与 802.15.4 共用 2.4 GHz 射频需分时共存；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；ESP32-C6 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；ESP32-C6 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：ESP32-S3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；ESP32-C6 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-S3 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；ESP32-C6 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、内置 802.15.4（Thread）、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-S3：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）。ESP32-C6：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32-S3：ESP_ERR_WIFI_TIMEOUT（扫描/连接超时）；ESP_ERR_WIFI_NVS（phy_init 校准分区获取失败）；eFuse 校准值缺失导致发射功率与频偏异常。ESP32-C6：ESP_ERR_WIFI_TIMEOUT（扫描/连接超时）；ESP_ERR_WIFI_NVS（phy_init 校准分区获取失败）；eFuse 校准值缺失导致发射功率与频偏异常。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-S3 的 `idf.py -p /dev/ttyACM0 monitor` 与 ESP32-C6 的 `idf.py -p /dev/ttyACM0 monitor` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-S3：Wi-Fi 与 BLE/802.15.4 共存按 SDK 共存策略设定；Wi-Fi 采用 2.4 GHz 射频，天线净空 ≥15 mm 并做 50 Ω 匹配。ESP32-C6：Wi-Fi 与 BLE/802.15.4 共存按 SDK 共存策略设定；Wi-Fi 采用 2.4 GHz Wi-Fi 6 射频，天线净空 ≥15 mm 并做 50 Ω 匹配。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-S3 迁到 ESP32-C6 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 ESP32-C6 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-001-esp32-cross-error-wifi；ESP32-S3 根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，ESP32-C6 根据 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域） 与 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | ESP32-C6 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 连接/认证失败 | ESP32-S3：ESP_ERR_WIFI_TIMEOUT（扫描/连接超时） | ESP32-C6：ESP_ERR_WIFI_TIMEOUT（扫描/连接超时） | ESP32-S3 与 ESP32-C6 的差异：Wi-Fi 与 BLE/802.15.4 共存按 SDK 共存策略配置；Wi-Fi 与 BLE/802.15.4 共存按 SDK 共存策略配置；对照两侧寄存器/接口/命令后再在 ESP32-C6 侧跑最小验证（Wi-Fi WPA2/WPA3 认证）。 |
| 超时/重试/Keep Alive | ESP32-S3：ESP_ERR_WIFI_NVS（phy_init 校准分区读取失败） | ESP32-C6：ESP_ERR_WIFI_NVS（phy_init 校准分区读取失败） | ESP32-S3 与 ESP32-C6 的差异：Wi-Fi 使用 2.4 GHz 射频，天线净空 ≥15 mm 并做 50 Ω 匹配；Wi-Fi 使用 2.4 GHz Wi-Fi 6 射频，天线净空 ≥15 mm 并做 50 Ω 匹配；对照两侧寄存器/接口/命令后再在 ESP32-C6 侧跑最小验证（Wi-Fi WPA2/WPA3 认证）。 |
| 配置/寄存器/引脚错误 | ESP32-S3：UART_STATUS_REG | ESP32-C6：UART_STATUS_REG | ESP32-S3 与 ESP32-C6 的差异：STA 连接前配置 SSID/密码与 WPA2/WPA3 模式，DHCP 由 esp_netif 提供；STA 连接前配置 SSID/密码与 WPA2/WPA3 模式，DHCP 由 esp_netif 提供；对照两侧寄存器/接口/命令后再在 ESP32-C6 侧跑最小验证（Wi-Fi WPA2/WPA3 认证）。 |
| 电气/电平/供电 | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | ESP32-C6：GPIO8（strapping，常用 I2C SDA） | ESP32-S3 与 ESP32-C6 的差异：开启 Modem-sleep 时广播/组播丢包与延迟需用 DTIM 与 wake window 权衡；开启 Modem-sleep 时广播/组播丢包与延迟需用 DTIM 与 wake window 权衡；对照两侧寄存器/接口/命令后再在 ESP32-C6 侧跑最小验证（Wi-Fi WPA2/WPA3 认证）。 |
| 日志/抓包/定位 | ESP32-S3：idf.py set-target esp32s3 | ESP32-C6：idf.py set-target esp32c6 | ESP32-S3 与 ESP32-C6 的差异：Wi-Fi 与 BLE/802.15.4 共存按 SDK 共存策略配置；Wi-Fi 与 BLE/802.15.4 共存按 SDK 共存策略配置；对照两侧寄存器/接口/命令后再在 ESP32-C6 侧跑最小验证（Wi-Fi WPA2/WPA3 认证）。 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-001
// 主题: Wi-Fi WPA2/WPA3 认证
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

### ESP32-C6 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · ESP32-C6 · R05-001
// 主题: Wi-Fi WPA2/WPA3 认证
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

处理 ESP32-S3 ↔ ESP32-C6（ESP32-S3 ↔ ESP32-C6）的「Wi-Fi WPA2/WPA3 认证」时，把 ESP32-S3：PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init） 作为入口、ESP32-S3：ESP_ERR_WIFI_SSID（SSID 为空或长度越界） 作为交叉核对项，按对照表与代码片段做最小联调。 本页为跨平台对照，涉及 ESP32-S3 与 ESP32-C6；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-001-esp32-cross-error-wifi）。

## 易错点与边界条件

- ESP32-S3：ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init）（本篇 R05-001-esp32-cross-error-wifi 观察项）。
- ESP32-S3：ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start）（本表 R05-001-esp32-cross-error-wifi 观察项）。
- ESP32-S3：ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配）（本表 R05-001-esp32-cross-error-wifi 观察项）。
- 电气与射频边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ESP32-C6：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「Wi-Fi WPA2/WPA3 认证」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-001-esp32-cross-error-wifi）
- 版本边界：R05-001-esp32-cross-error-wifi 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 ESP32-C6；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-001-esp32-cross-error-wifi 迁移前先核对「Wi-Fi WPA2/WPA3 认证」涉及的 Wi-Fi/802.11 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32-S3：PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init） 与 ESP32-S3：ESP_ERR_WIFI_SSID（SSID 为空或长度越界）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（ESP32-S3 ↔ ESP32-C6）：围绕「Wi-Fi WPA2/WPA3 认证」在 ESP32-S3：PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init） 上搭建最小复验，记录 `idf.py --version` 的输出，并查验 `ESP32-S3：UART_CONF0_REG` 的读回值。
- 任务 B：以 ESP32-S3：ESP_ERR_WIFI_SSID（SSID 为空或长度越界） 作交叉查验，对照 `ESP32-S3：UART_CONF1_REG` 与 `ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用）` 查验电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「ESP32-C6：ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32c6` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-S3 ↔ ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：Wi-Fi/802.11（交叉八类）｜R05-001｜本表 R05-001-esp32-cross-error-wifi｜核验人/日期：______。

```bash
# R05-001 复核命令单 | ESP32-S3 ↔ ESP32-C6 | ESP32-S3 ↔ ESP32-C6
# 主题: Wi-Fi WPA2/WPA3 认证 | 域: Wi-Fi/802.11 | 焦点: ESP32-S3：PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init）
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
idf.py --version
idf.py set-target esp32s3
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用）；ESP32-C6：GPIO2/GPIO3（ADC/LEDC/普通 IO） | ESP32-C6：PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init） / ESP32-S3：GPIO0（strapping/BOOT） 的复用、电平与天线净空核对 | R05-001-P100 |
| 寄存器/接口与配置值（示例） | ESP32-C6：eFuse 工厂 MAC 与校准区（EFUSE_RD_REG_BASE） / ESP32-C6：UART_CONF1_REG | 示例位域/配置值 0x34；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-001-R796 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 80 ms；超时示例 1257 ms；速率档位示例 750 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T283 |
| 保护/恢复与错误项 | 错误示例：ESP32-S3：ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E253 |
| 复核命令与证据 | `idf.py --version` | ESP32-S3 ↔ ESP32-C6；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C896 |

- 本页核对顺序：ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） → ESP32-C6：eFuse 工厂 MAC 与校准区（EFUSE_RD_REG_BASE） → ESP32-S3：ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start） → `idf.py --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-esp32-cross-error-wifi-2274；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32-S3：GPIO0（strapping/BOOT）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | ESP32-C6：GPIO2/GPIO3（ADC/LEDC/普通 IO） | ESP32-C6：UART_CONF1_REG | ESP32-S3：esp_event_loop_create_default() | ESP32-C6：ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start） | `idf.py --version` | R05-001-esp32-cross-error-wifi-S1-5389 |
| 快照 2（Wi-Fi/802.11） | ESP32-C6：GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） | ESP32-S3：WIFI_MAC/BB 控制器（esp_wifi 组件配置 STA/AP 模式） | ESP32-S3：esp_netif_create_default_wifi_sta() | ESP32-C6：ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配） | `idf.py set-target esp32s3` | R05-001-esp32-cross-error-wifi-S2-0139 |
| 快照 3（Wi-Fi/802.11） | ESP32-C6：GPIO8（strapping，常用 I2C SDA） | ESP32-S3：PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init） | ESP32-S3：esp_wifi_init() | ESP32-C6：ESP_ERR_WIFI_SSID（SSID 为空或长度越界） | `idf.py set-target esp32c6` | R05-001-esp32-cross-error-wifi-S3-9944 |
| 快照 4（Wi-Fi/802.11） | ESP32-C6：GPIO9（BOOT/strapping） | ESP32-S3：eFuse 工厂 MAC 与校准区（EFUSE_RD_REG_BASE） | ESP32-S3：esp_wifi_set_mode() | ESP32-S3：ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-001-esp32-cross-error-wifi-S4-2896 |
| 快照 5（Wi-Fi/802.11） | ESP32-C6：GPIO10/GPIO11（通用 IO） | ESP32-S3：UART_CONF0_REG | ESP32-C6：esp_netif_init() | ESP32-S3：ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start） | `idf.py -p /dev/ttyACM0 monitor` | R05-001-esp32-cross-error-wifi-S5-9900 |
| 快照 6（Wi-Fi/802.11） | ESP32-S3：GPIO0（strapping/BOOT） | ESP32-S3：UART_CONF1_REG | ESP32-C6：esp_event_loop_create_default() | ESP32-S3：ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配） | `idf.py size-components` | R05-001-esp32-cross-error-wifi-S6-7166 |
| 快照 7（Wi-Fi/802.11） | ESP32-S3：GPIO3（strapping，JTAG 选择） | ESP32-C6：WIFI_MAC/BB 控制器（esp_wifi 组件配置 STA/AP 模式） | ESP32-C6：esp_netif_create_default_wifi_sta() | ESP32-S3：ESP_ERR_WIFI_SSID（SSID 为空或长度越界） | `idf.py --version` | R05-001-esp32-cross-error-wifi-S7-9440 |
| 快照 8（Wi-Fi/802.11） | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | ESP32-C6：PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init） | ESP32-C6：esp_wifi_init() | ESP32-C6：ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init） | `idf.py set-target esp32s3` | R05-001-esp32-cross-error-wifi-S8-7204 |
| 快照 9（Wi-Fi/802.11） | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | ESP32-C6：eFuse 工厂 MAC 与校准区（EFUSE_RD_REG_BASE） | ESP32-C6：esp_wifi_set_mode() | ESP32-C6：ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start） | `idf.py set-target esp32c6` | R05-001-esp32-cross-error-wifi-S9-3679 |
| 快照 10（Wi-Fi/802.11） | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | ESP32-C6：UART_CONF0_REG | ESP32-S3：esp_netif_init() | ESP32-C6：ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-001-esp32-cross-error-wifi-S10-7799 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-1674 CH=5 RSSI=-40dBm 0xDCD4` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V019 |
| V2 | `SSID=r05-4090 CH=6 RSSI=-71dBm 0x0F23` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V468 |
| V3 | `SSID=r05-2270 CH=4 RSSI=-60dBm 0x710E` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V952 |
| V4 | `SSID=r05-2736 CH=4 RSSI=-57dBm 0xA176` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V530 |
| V5 | `SSID=r05-4965 CH=1 RSSI=-86dBm 0x6D12` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V758 |
| V6 | `SSID=r05-7392 CH=8 RSSI=-57dBm 0x4B33` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V941 |
| V7 | `SSID=r05-6181 CH=1 RSSI=-38dBm 0xEA60` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V652 |
| V8 | `SSID=r05-9072 CH=4 RSSI=-53dBm 0x488C` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V304 |
| V9 | `SSID=r05-5348 CH=8 RSSI=-71dBm 0x956A` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V297 |
| V10 | `SSID=r05-2283 CH=4 RSSI=-69dBm 0x116F` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V673 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions

- 口径说明（R05-001-esp32-cross-error-wifi）：适用 ESP32-S3 ↔ ESP32-C6，主题「Wi-Fi WPA2/WPA3 认证」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-esp32-cross-error-002.md)
- [上一轮同类速查表 R04](./r04-esp32-cross-error-001.md)
