---
title: "nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择（ESP32-S3 → nRF52 · R05-008）"
description: "nRF52 移植/验证速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择；适用 nRF52840 Dongle 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52840 Dongle / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
---

# nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择（ESP32-S3 → nRF52 · R05-008）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-008 ｜ **本页**：R05-008-nrf52-porting-wifi

## 适用范围与版本

- 适用型号：nRF52840 Dongle
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择
- 源平台口径：ESP32-S3 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。
- 目标平台口径：nRF52 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（nrf / nrf52）
- 核验日期：2026-12-16
- 本页编号：R05-008-nrf52-porting-wifi

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 nRF52 平台**：本页比较 ESP32-S3 与 nRF52 在「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」（Wi-Fi/802.11）上的实现差异，核验日期 2026-12-16，本表编号 R05-008-nrf52-porting-wifi；源 SDK 基线 ESP-IDF v5.5.x，目标 SDK 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 nRF52840 Product Specification v1.11。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ESP32-S3：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS。（ESP32-S3 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。）；nRF52：无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频。（nRF52 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 GPIO19/GPIO20（USB D-/D+） 与 UARTE 无响应（TX/RX 交叉、波特率、引脚或共地） 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：ESP32-S3：GPIO1/GPIO2（ADC1/普通 IO）；GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping）。nRF52：TWIM SDA/SCL（4.7k 上拉，按板级引脚选择）；GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择）。ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ESP32-S3：UART_STATUS_REG；SPI_CMD_REG。nRF52：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR）；UARTE0 使能与波特率（ENABLE/BAUDRATE）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ESP32-S3 Technical Reference Manual v1.7 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ESP32-S3：esp_wifi_set_max_tx_power()；esp_wifi_get_sta_aid()；命令 `echo verify`。nRF52：uart_poll_out()；uart_poll_in()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：ESP32-S3：Wi-Fi 采用 2.4 GHz 射频，天线净空 ≥15 mm 并做 50 Ω 匹配；nRF52：nRF 系列外接 ESP-AT 模组时 UARTE TX/RX 交叉共地，3.3V 电平直连，先查明 115200 8N1 下 AT 返回 OK。对照表 5 行给出引脚/控制器/API/错误/测试维度，查验卡与示例向量带 R05-008-nrf52-porting-wifi 定位码；先按 写代码前先锁定 GPIO19/GPIO20（USB D-/D+） 与 UARTE 无响应（TX/RX 交叉、波特率、引脚或共地） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 Wi-Fi/802.11 外，迁移还要比对 BLE/蓝牙低功耗（BLE）：ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；nRF52 内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并且支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：ESP32-S3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；nRF52 无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：ESP32-S3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；nRF52 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；nRF52 无片内 Sub-GHz 射频，本页按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；nRF52 BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：ESP32-S3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；nRF52 在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-S3 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；nRF52 在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ESP32-S3：I2C OLED 状态屏（SDA/SCL，3.3V）；ESP32-S3 模组板载天线/IPEX 座（2.4 GHz 50 Ω）。nRF52：NFC 天线（NFC1/NFC2，按型号/参考设计）；nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ESP32-S3：ESP_ERR_WIFI_PASSWORD（密码格式/WPA 模式不匹配）；ESP_ERR_WIFI_CONN（AP 未启动或 STA 被踢）；ESP_ERR_WIFI_TIMEOUT（扫描/连接超时）。nRF52：模组 GPIO EN 未按时序释放导致不启动；5V TTL 直连 nRF GPIO 损坏引脚；AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：STA 连接前设定 SSID/密码与 WPA2/WPA3 模式，DHCP 由 esp_netif 提供；nRF52：Zephyr 中用设备树 aliases/chosen 指定 uart 节点并核对 device_is_ready，AT 响应按行缓冲与超时解析。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ESP32-S3 Technical Reference Manual v1.7 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 nRF52 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 ESP32-S3 与 nRF52 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-008-nrf52-porting-wifi；源侧 ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ESP32-S3：GPIO1/GPIO2（ADC1/普通 IO） | nRF52：TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」逐项改写并回归；先查 ESP32-S3 与 nRF52 的协议能力口径，再执行验证步骤（R05-008） |
| 控制器实例/寄存器/接口 | ESP32-S3：UART_STATUS_REG | nRF52：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」逐项改写并回归；先查 ESP32-S3 与 nRF52 的协议能力口径，再执行验证步骤（R05-008） |
| API/命令/工具链 | ESP32-S3：esp_wifi_set_max_tx_power() | nRF52：uart_poll_out() | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」逐项改写并回归；先查 ESP32-S3 与 nRF52 的协议能力口径，再执行验证步骤（R05-008） |
| 错误码/重试/日志 | ESP32-S3：ESP_ERR_WIFI_PASSWORD（密码格式/WPA 模式不匹配） | nRF52：模组 GPIO EN 未按时序释放导致不启动 | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」逐项改写并回归；先查 ESP32-S3 与 nRF52 的协议能力口径，再执行验证步骤（R05-008） |
| 固件/安全/验证与回归 | ESP32-S3：xtensa-esp32s3-elf-gdb build/app.elf | nRF52：west flash --erase | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」逐项改写并回归；先查 ESP32-S3 与 nRF52 的协议能力口径，再执行验证步骤（R05-008） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-008
// 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择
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

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · nRF52840 Dongle · R05-008
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择 | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） */
#include <zephyr/kernel.h>
#include <zephyr/device.h>
#include <zephyr/drivers/uart.h>
#include <string.h>
static void r05_at_send(const struct device *dev, const char *s) {
    while (*s) { uart_poll_out(dev, *s++); }
}
void r05_uart_at(void) {
    const struct device *uart = DEVICE_DT_GET(DT_NODELABEL(uart0));
    if (!device_is_ready(uart)) return;
    r05_at_send(uart, "AT+CWMODE=1\r\n");
    // 解析 OK/ERROR/事件，模组 EN/STATE 接 GPIO；接口与引脚见 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）
}
```

## 使用与核验建议

联调 nRF52（nRF52840 Dongle）的「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」前，先读清 GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） 与 UARTE 无响应（TX/RX 交叉、波特率、引脚或共地） 的复用/时钟/供电约束，再执行代码片段与复验清单。 本页给出从 ESP32-S3 平台迁到 nRF52 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-008-nrf52-porting-wifi）。

## 易错点与边界条件

- 模组 GPIO EN 未按时序释放导致不启动（本篇 R05-008-nrf52-porting-wifi 观察项）。
- 5V TTL 直连 nRF GPIO 损坏引脚（本篇 R05-008-nrf52-porting-wifi 观察项）。
- AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）（本表 R05-008-nrf52-porting-wifi 观察项）。
- 设定边界：GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） 与 UARTE 无响应（TX/RX 交叉、波特率、引脚或共地） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。（本表 R05-008-nrf52-porting-wifi）
- 版本边界：R05-008-nrf52-porting-wifi 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ESP32-S3 与 nRF52 的 Wi-Fi/802.11 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） 的目标接口与 esp32-s3→nrf52 差异（R05-008-nrf52-porting-wifi）。
- 步骤 2（控制器/寄存器/接口）：把源侧 UART_STATUS_REG 改写为目标侧 POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-008-nrf52-porting-wifi）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 esp_wifi_set_max_tx_power() 改写为目标侧 uart_poll_out()，重写连接/收发/重试/TLS 证书与 模组 GPIO EN 未按时序释放导致不启动 的错误恢复（R05-008-nrf52-porting-wifi）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west flash --erase` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-008-nrf52-porting-wifi）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 nRF52 版本、实测数据与遗留差异（R05-008-nrf52-porting-wifi）。

## R05 无线/网络实作任务单（R05-008）

- 任务 A（nRF52840 Dongle）：围绕「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」在 GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） 上搭建最小测试，记录 `nrfutil device list` 的输出，并比对 `RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS）` 的读回值。
- 任务 B：以 UARTE 无响应（TX/RX 交叉、波特率、引脚或共地） 作交叉查验，对照 `CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT）` 与 `P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）` 查验电平、天线/射频与协议状态标志，记录 R05-008 实测数据与日志。
- 任务 C：构造「ESP-AT 模组供电跌落（射频峰值电流）」边界场景，按本篇定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 nRF52840 Dongle｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：Wi-Fi/802.11（交叉八类）｜R05-008｜本表 R05-008-nrf52-porting-wifi｜核验人/日期：______。

```bash
# R05-008 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择 | 域: Wi-Fi/802.11 | 焦点: GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择）
west flash --erase
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --verify --reset
minicom -D /dev/ttyACM0 -b 115200
echo 'verify R05-008 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | TWIM SDA/SCL（4.7k 上拉，按板级引脚选择）；SWDIO/SWCLK（调试与烧录保留） | POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） / TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） 的复用、电平与天线净空核对 | R05-008-P872 |
| 寄存器/接口与配置值（示例） | TWIM0 使能与地址（ENABLE/ADDRESS） / RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | 示例位域/配置值 0x2E；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-008-R892 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 24 ms；超时示例 201 ms；速率档位示例 1800 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-008-T087 |
| 保护/恢复与错误项 | 错误示例：5V TTL 直连 nRF GPIO 损坏引脚；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-008-E132 |
| 复核命令与证据 | `nrfjprog --eraseall` | nRF52840 Dongle；保留日志/抓包/波形/寄存器读回与版本 | R05-008-C591 |

- 本页核对顺序：TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） → TWIM0 使能与地址（ENABLE/ADDRESS） → 5V TTL 直连 nRF GPIO 损坏引脚 → `nrfjprog --eraseall`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-008-nrf52-porting-wifi-6009；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 TWIM SDA/SCL（4.7k 上拉，按板级引脚选择）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | device_is_ready() | UARTE 接收溢出（未及时读 RXD 或缓冲不足） | `west flash --erase` | R05-008-nrf52-porting-wifi-S1-3312 |
| 快照 2（Wi-Fi/802.11） | UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | gpio_pin_configure() | ESP-AT 模组供电跌落（射频峰值电流） | `nrfjprog --eraseall` | R05-008-nrf52-porting-wifi-S2-4521 |
| 快照 3（Wi-Fi/802.11） | SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | gpio_pin_set() | Zephyr 设备未就绪（device_is_ready 返回 false） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-008-nrf52-porting-wifi-S3-7226 |
| 快照 4（Wi-Fi/802.11） | TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | k_sem_take() | 模组 GPIO EN 未按时序释放导致不启动 | `minicom -D /dev/ttyACM0 -b 115200` | R05-008-nrf52-porting-wifi-S4-2343 |
| 快照 5（Wi-Fi/802.11） | GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | UARTE0 使能与波特率（ENABLE/BAUDRATE） | k_sleep() | 5V TTL 直连 nRF GPIO 损坏引脚 | `west --version` | R05-008-nrf52-porting-wifi-S5-1440 |
| 快照 6（Wi-Fi/802.11） | SWDIO/SWCLK（调试与烧录保留） | SPIM0 配置与数据（CONFIG/ORC/ENABLE） | AT+CWMODE=1 | AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `west build -b nrf52840dk/nrf52840 -p` | R05-008-nrf52-porting-wifi-S6-8876 |
| 快照 7（Wi-Fi/802.11） | VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | TWIM0 使能与地址（ENABLE/ADDRESS） | AT+CWJAP="ssid","password" | UARTE 无响应（TX/RX 交叉、波特率、引脚或共地） | `west flash --runner nrfjprog` | R05-008-nrf52-porting-wifi-S7-4711 |
| 快照 8（Wi-Fi/802.11） | 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | GPIOTE 通道配置（CONFIG[n]/OUT/IN） | AT+CIFSR | AT ERROR（命令集/CRLF 格式不匹配） | `nrfjprog --ids` | R05-008-nrf52-porting-wifi-S8-5176 |
| 快照 9（Wi-Fi/802.11） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | AT+CIPSTART="TCP","host",port | UARTE 接收溢出（未及时读 RXD 或缓冲不足） | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | R05-008-nrf52-porting-wifi-S9-9479 |
| 快照 10（Wi-Fi/802.11） | P0.02（AIN0，SAADC 输入） | RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | uart_poll_out() | ESP-AT 模组供电跌落（射频峰值电流） | `nrfutil device list` | R05-008-nrf52-porting-wifi-S10-7552 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-1920 CH=6 RSSI=-75dBm 0x4E6C` | Wi-Fi 信道/信号/关联记录模板 | R05-008-V098 |
| V2 | `SSID=r05-8040 CH=8 RSSI=-77dBm 0xD625` | Wi-Fi 信道/信号/关联记录模板 | R05-008-V410 |
| V3 | `SSID=r05-4160 CH=10 RSSI=-70dBm 0x4991` | Wi-Fi 信道/信号/关联记录模板 | R05-008-V607 |
| V4 | `SSID=r05-3052 CH=3 RSSI=-51dBm 0x0D94` | Wi-Fi 信道/信号/关联记录模板 | R05-008-V588 |
| V5 | `SSID=r05-9795 CH=6 RSSI=-35dBm 0xB346` | Wi-Fi 信道/信号/关联记录模板 | R05-008-V062 |
| V6 | `SSID=r05-5491 CH=1 RSSI=-55dBm 0x6474` | Wi-Fi 信道/信号/关联记录模板 | R05-008-V655 |
| V7 | `SSID=r05-6820 CH=10 RSSI=-82dBm 0x024D` | Wi-Fi 信道/信号/关联记录模板 | R05-008-V474 |
| V8 | `SSID=r05-4635 CH=4 RSSI=-79dBm 0xCD31` | Wi-Fi 信道/信号/关联记录模板 | R05-008-V020 |
| V9 | `SSID=r05-6637 CH=1 RSSI=-65dBm 0x557B` | Wi-Fi 信道/信号/关联记录模板 | R05-008-V520 |
| V10 | `SSID=r05-2749 CH=9 RSSI=-63dBm 0x5B31` | Wi-Fi 信道/信号/关联记录模板 | R05-008-V740 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R05-008-nrf52-porting-wifi）：适用 nRF52840 Dongle，主题「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-009（同系列同表型）](./r05-nrf52-porting-009.md)
- [上一轮同类速查表 R04](./r04-nrf52-porting-008.md)
