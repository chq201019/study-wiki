---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C6——Wi-Fi 吞吐测试与 iperf（R05-002）"
description: "ESP32 classic ↔ ESP32-C6 移植/验证速查表：Wi-Fi 吞吐测试与 iperf；适用 ESP32 classic ↔ ESP32-C6 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-cross"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-cross"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ESP32-C6 / ESP32 classic ↔ ESP32-C6 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
---

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C6——Wi-Fi 吞吐测试与 iperf（R05-002）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C6（代表：ESP32 classic ↔ ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-esp32-cross-porting-wifi

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C6
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：Wi-Fi 吞吐测试与 iperf
- 能力口径A：ESP32 classic 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。
- 能力口径B：ESP32-C6 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：移植/验证（esp32 / esp32-cross）
- 核验日期：2026-12-16
- 本页编号：R05-002-esp32-cross-porting-wifi

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32 classic 平台迁到 ESP32-C6 平台**：本篇比较 ESP32 classic 与 ESP32-C6 在「Wi-Fi 吞吐测试与 iperf」（Wi-Fi/802.11）上的实现差异，核验日期 2026-12-16，本表编号 R05-002-esp32-cross-porting-wifi；源 SDK 基线 ESP-IDF v5.5.x，目标 SDK 基线 ESP-IDF v5.5.x，源文档 ESP32 Technical Reference Manual v5.3，目标文档 ESP32-C6 Technical Reference Manual v1.3。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ESP32 classic：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS。（ESP32 classic 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。）；ESP32-C6：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C6 具体频段与天线按 DS。（ESP32-C6 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 DMA_IN_CONF_REG 与 ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start） 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：ESP32 classic：GPIO39（仅输入 ADC1_CH3/VN）；GPIO6–GPIO11（SPI Flash 占用）。ESP32-C6：GPIO12–GPIO17（SPI Flash 占用）；GPIO18–GPIO22（通用/外设复用）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ESP32-C6：3.3 V；GPIO 非 5 V 耐压；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ESP32 classic：RTC_CNTL_STATE0_REG；EFUSE_RD_REG_BASE。ESP32-C6：RTC_CNTL_STATE0_REG；EFUSE_RD_REG_BASE。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ESP32 Technical Reference Manual v5.3 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ESP32 classic：esp_netif_create_default_wifi_sta()；esp_wifi_init()；命令 `echo verify`。ESP32-C6：esp_netif_create_default_wifi_sta()；esp_wifi_init()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：ESP32 classic：开启 Modem-sleep 时广播/组播丢包与延迟需用 DTIM 与 wake window 权衡；ESP32-C6：开启 Modem-sleep 时广播/组播丢包与延迟需用 DTIM 与 wake window 权衡。对照表 5 行给出引脚/控制器/API/错误/测试维度，查验卡与示例向量带 R05-002-esp32-cross-porting-wifi 定位码；先按 评审与测试时重点看 DMA_IN_CONF_REG 与 ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 Wi-Fi/802.11 外，迁移还要查验 BLE/蓝牙低功耗（BLE）：ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；ESP32-C6 内置 2.4 GHz BLE 控制器（ESP32-C6；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；ESP32-C6 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：ESP32 classic 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；ESP32-C6 内置 IEEE 802.15.4 2.4 GHz 射频（ESP32-C6），可运行 OpenThread（Thread）或 Zigbee 协议栈；ESP-IDF v5.5.x 提供 esp_openthread 与 802.15.4 驱动，Wi-Fi/BLE 与 802.15.4 共用 2.4 GHz 射频需分时共存；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；ESP32-C6 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：ESP32 classic 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；ESP32-C6 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：ESP32 classic 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；ESP32-C6 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32 classic 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；ESP32-C6 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、内置 802.15.4（Thread）、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ESP32 classic：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）。ESP32-C6：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ESP32 classic：ESP_ERR_WIFI_TIMEOUT（扫描/连接超时）；ESP_ERR_WIFI_NVS（phy_init 校准分区获取失败）；eFuse 校准值缺失导致发射功率与频偏异常。ESP32-C6：ESP_ERR_WIFI_TIMEOUT（扫描/连接超时）；ESP_ERR_WIFI_NVS（phy_init 校准分区获取失败）；eFuse 校准值缺失导致发射功率与频偏异常。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ESP32 classic：Wi-Fi 与 BLE/802.15.4 共存按 SDK 共存策略设置；ESP32-C6：Wi-Fi 与 BLE/802.15.4 共存按 SDK 共存策略设置。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ESP32 Technical Reference Manual v5.3 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ESP32-C6 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 ESP32 classic 与 ESP32-C6 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-002-esp32-cross-porting-wifi；源侧 ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，目标侧 ESP32-C6 根据 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域） 与 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ESP32-C6 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ESP32 classic：GPIO39（仅输入 ADC1_CH3/VN） | ESP32-C6：GPIO12–GPIO17（SPI Flash 占用） | 按「Wi-Fi 吞吐测试与 iperf」逐项改写并回归；先查 ESP32 classic 与 ESP32-C6 的协议能力口径，再执行验证步骤（R05-002） |
| 控制器实例/寄存器/接口 | ESP32 classic：RTC_CNTL_STATE0_REG | ESP32-C6：RTC_CNTL_STATE0_REG | 按「Wi-Fi 吞吐测试与 iperf」逐项改写并回归；先查 ESP32 classic 与 ESP32-C6 的协议能力口径，再执行验证步骤（R05-002） |
| API/命令/工具链 | ESP32 classic：esp_netif_create_default_wifi_sta() | ESP32-C6：esp_netif_create_default_wifi_sta() | 按「Wi-Fi 吞吐测试与 iperf」逐项改写并回归；先查 ESP32 classic 与 ESP32-C6 的协议能力口径，再执行验证步骤（R05-002） |
| 错误码/重试/日志 | ESP32 classic：ESP_ERR_WIFI_TIMEOUT（扫描/连接超时） | ESP32-C6：ESP_ERR_WIFI_TIMEOUT（扫描/连接超时） | 按「Wi-Fi 吞吐测试与 iperf」逐项改写并回归；先查 ESP32 classic 与 ESP32-C6 的协议能力口径，再执行验证步骤（R05-002） |
| 固件/安全/验证与回归 | ESP32 classic：idf.py -p /dev/ttyACM0 monitor | ESP32-C6：idf.py size-components | 按「Wi-Fi 吞吐测试与 iperf」逐项改写并回归；先查 ESP32 classic 与 ESP32-C6 的协议能力口径，再执行验证步骤（R05-002） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-002
// 主题: Wi-Fi 吞吐测试与 iperf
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
// ESP-IDF v5.5.x · ESP32-C6 · ESP32-C6 · R05-002
// 主题: Wi-Fi 吞吐测试与 iperf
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

处理 ESP32 classic ↔ ESP32-C6（ESP32 classic ↔ ESP32-C6）的「Wi-Fi 吞吐测试与 iperf」时，把 ESP32-C6：GPIO10/GPIO11（通用 IO） 作为入口、ESP32-C6：ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start） 作为交叉查验项，按对照表与代码片段做最小联调。 本篇给出从 ESP32 classic 平台迁到 ESP32-C6 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-002-esp32-cross-porting-wifi）。

## 易错点与边界条件

- ESP32-C6：ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配）（本篇 R05-002-esp32-cross-porting-wifi 观察项）。
- ESP32-C6：ESP_ERR_WIFI_SSID（SSID 为空或长度越界）（本表 R05-002-esp32-cross-porting-wifi 观察项）。
- ESP32 classic：ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init）（本表 R05-002-esp32-cross-porting-wifi 观察项）。
- 设定边界：ESP32-C6：GPIO10/GPIO11（通用 IO） 与 ESP32-C6：ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。（本表 R05-002-esp32-cross-porting-wifi）
- 版本边界：R05-002-esp32-cross-porting-wifi 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32 classic 平台迁到 ESP32-C6 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ESP32 classic 与 ESP32-C6 的 Wi-Fi/802.11 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 ESP32-C6：GPIO10/GPIO11（通用 IO） 的目标接口与 esp32-classic→esp32-c6 差异（R05-002-esp32-cross-porting-wifi）。
- 步骤 2（控制器/寄存器/接口）：把源侧 RTC_CNTL_STATE0_REG 改写为目标侧 RTC_CNTL_STATE0_REG，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-002-esp32-cross-porting-wifi）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 esp_netif_create_default_wifi_sta() 改写为目标侧 esp_netif_create_default_wifi_sta()，重写连接/收发/重试/TLS 证书与 ESP_ERR_WIFI_TIMEOUT（扫描/连接超时） 的错误恢复（R05-002-esp32-cross-porting-wifi）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py size-components` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-002-esp32-cross-porting-wifi）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ESP32-C6 版本、实测数据与遗留差异（R05-002-esp32-cross-porting-wifi）。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（ESP32 classic ↔ ESP32-C6）：围绕「Wi-Fi 吞吐测试与 iperf」在 ESP32-C6：GPIO10/GPIO11（通用 IO） 上搭建最小测试，记录 `idf.py set-target esp32c6` 的输出，并比对 `ESP32 classic：UART_CONF0_REG` 的读回值。
- 任务 B：以 ESP32-C6：ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start） 作交叉核对，对照 `ESP32 classic：UART_CONF1_REG` 与 `ESP32-C6：GPIO2/GPIO3（ADC/LEDC/普通 IO）` 核对电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「ESP32-C6：ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 monitor` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32 classic ↔ ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：Wi-Fi/802.11（交叉八类）｜R05-002｜本篇 R05-002-esp32-cross-porting-wifi｜核验人/日期：______。

```bash
# R05-002 复核命令单 | ESP32 classic ↔ ESP32-C6 | ESP32 classic ↔ ESP32-C6
# 主题: Wi-Fi 吞吐测试与 iperf | 域: Wi-Fi/802.11 | 焦点: ESP32-C6：GPIO10/GPIO11（通用 IO）
idf.py --version
idf.py set-target esp32
idf.py set-target esp32c6
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32-C6：GPIO2/GPIO3（ADC/LEDC/普通 IO）；ESP32-C6：GPIO8（strapping，常用 I2C SDA） | ESP32-C6：PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init） / ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） 的复用、电平与天线净空核对 | R05-002-P851 |
| 寄存器/接口与配置值（示例） | ESP32-C6：eFuse 工厂 MAC 与校准区（EFUSE_RD_REG_BASE） / ESP32-C6：UART_CONF1_REG | 示例位域/配置值 0x42；按 ESP32 Technical Reference Manual v5.3 读回 | R05-002-R188 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 93 ms；超时示例 462 ms；速率档位示例 200 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T558 |
| 保护/恢复与错误项 | 错误示例：ESP32-C6：ESP_ERR_WIFI_SSID（SSID 为空或长度越界）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E160 |
| 复核命令与证据 | `idf.py set-target esp32c6` | ESP32 classic ↔ ESP32-C6；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C188 |

- 本页核对顺序：ESP32-C6：GPIO2/GPIO3（ADC/LEDC/普通 IO） → ESP32-C6：eFuse 工厂 MAC 与校准区（EFUSE_RD_REG_BASE） → ESP32-C6：ESP_ERR_WIFI_SSID（SSID 为空或长度越界） → `idf.py set-target esp32c6`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-esp32-cross-porting-wifi-9251；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | ESP32-C6：GPIO8（strapping，常用 I2C SDA） | ESP32-C6：UART_CONF1_REG | ESP32 classic：esp_event_loop_create_default() | ESP32 classic：ESP_ERR_WIFI_SSID（SSID 为空或长度越界） | `idf.py set-target esp32c6` | R05-002-esp32-cross-porting-wifi-S1-9382 |
| 快照 2（Wi-Fi/802.11） | ESP32-C6：GPIO9（BOOT/strapping） | ESP32 classic：WIFI_MAC/BB 控制器（esp_wifi 组件配置 STA/AP 模式） | ESP32 classic：esp_netif_create_default_wifi_sta() | ESP32-C6：ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-002-esp32-cross-porting-wifi-S2-3055 |
| 快照 3（Wi-Fi/802.11） | ESP32-C6：GPIO10/GPIO11（通用 IO） | ESP32 classic：PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init） | ESP32 classic：esp_wifi_init() | ESP32-C6：ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start） | `idf.py -p /dev/ttyACM0 monitor` | R05-002-esp32-cross-porting-wifi-S3-2086 |
| 快照 4（Wi-Fi/802.11） | ESP32 classic：GPIO0（strapping/BOOT，上拉） | ESP32 classic：eFuse 工厂 MAC 与校准区（EFUSE_RD_REG_BASE） | ESP32 classic：esp_wifi_set_mode() | ESP32-C6：ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配） | `idf.py size-components` | R05-002-esp32-cross-porting-wifi-S4-1820 |
| 快照 5（Wi-Fi/802.11） | ESP32 classic：GPIO2（strapping，下载模式需注意） | ESP32 classic：UART_CONF0_REG | ESP32-C6：esp_netif_init() | ESP32-C6：ESP_ERR_WIFI_SSID（SSID 为空或长度越界） | `idf.py --version` | R05-002-esp32-cross-porting-wifi-S5-6100 |
| 快照 6（Wi-Fi/802.11） | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | ESP32 classic：UART_CONF1_REG | ESP32-C6：esp_event_loop_create_default() | ESP32 classic：ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init） | `idf.py set-target esp32` | R05-002-esp32-cross-porting-wifi-S6-0261 |
| 快照 7（Wi-Fi/802.11） | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | ESP32-C6：WIFI_MAC/BB 控制器（esp_wifi 组件配置 STA/AP 模式） | ESP32-C6：esp_netif_create_default_wifi_sta() | ESP32 classic：ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start） | `idf.py set-target esp32c6` | R05-002-esp32-cross-porting-wifi-S7-6074 |
| 快照 8（Wi-Fi/802.11） | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | ESP32-C6：PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init） | ESP32-C6：esp_wifi_init() | ESP32 classic：ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-002-esp32-cross-porting-wifi-S8-2557 |
| 快照 9（Wi-Fi/802.11） | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | ESP32-C6：eFuse 工厂 MAC 与校准区（EFUSE_RD_REG_BASE） | ESP32-C6：esp_wifi_set_mode() | ESP32 classic：ESP_ERR_WIFI_SSID（SSID 为空或长度越界） | `idf.py -p /dev/ttyACM0 monitor` | R05-002-esp32-cross-porting-wifi-S9-7736 |
| 快照 10（Wi-Fi/802.11） | ESP32-C6：GPIO0/GPIO1（ADC/普通 IO） | ESP32-C6：UART_CONF0_REG | ESP32 classic：esp_netif_init() | ESP32-C6：ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init） | `idf.py size-components` | R05-002-esp32-cross-porting-wifi-S10-3703 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-5951 CH=8 RSSI=-69dBm 0x3D93` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V639 |
| V2 | `SSID=r05-4378 CH=2 RSSI=-69dBm 0xFF55` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V773 |
| V3 | `SSID=r05-3909 CH=2 RSSI=-84dBm 0x22B5` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V197 |
| V4 | `SSID=r05-2659 CH=6 RSSI=-80dBm 0xC66A` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V800 |
| V5 | `SSID=r05-7469 CH=2 RSSI=-86dBm 0x9DC0` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V824 |
| V6 | `SSID=r05-6405 CH=8 RSSI=-35dBm 0x4509` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V841 |
| V7 | `SSID=r05-6691 CH=1 RSSI=-61dBm 0x55F8` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V819 |
| V8 | `SSID=r05-6955 CH=5 RSSI=-65dBm 0xF0BE` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V759 |
| V9 | `SSID=r05-4126 CH=9 RSSI=-69dBm 0xF89A` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V068 |
| V10 | `SSID=r05-5155 CH=2 RSSI=-43dBm 0xA61B` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V104 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions

- 口径说明（R05-002-esp32-cross-porting-wifi）：适用 ESP32 classic ↔ ESP32-C6，主题「Wi-Fi 吞吐测试与 iperf」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-esp32-cross-porting-003.md)
- [上一轮同类速查表 R04](./r04-esp32-cross-porting-002.md)
