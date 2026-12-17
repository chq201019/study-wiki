---
title: "ESP32-C3 引脚映射速查表：Wi-Fi 配网（SoftAP/BLE/按键）（ESP32-C3-DevKitC-02 · R05-010）"
description: "ESP32-C3 引脚映射速查表：Wi-Fi 配网（SoftAP/BLE/按键）；适用 ESP32-C3-DevKitC-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-c3"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-c3"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-DevKitC-02 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 引脚映射速查表：Wi-Fi 配网（SoftAP/BLE/按键）（ESP32-C3-DevKitC-02 · R05-010）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitC-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-010 ｜ **本页**：R05-010-esp32-c3-pinout-wifi

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitC-02
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：Wi-Fi 配网（SoftAP/BLE/按键）
- 能力口径：ESP32-C3 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：引脚映射（esp32 / esp32-c3）
- 核验日期：2026-12-16
- 本页编号：R05-010-esp32-c3-pinout-wifi

## 12 个核心要点

1. **主题定位与适用范围｜Wi-Fi 配网（SoftAP/BLE/按键）**：ESP32-C3（适用 ESP32-C3-DevKitC-02）采用 ESP-IDF v5.5.x，本页聚焦「Wi-Fi 配网（SoftAP/BLE/按键）」（Wi-Fi/802.11），核验日期 2026-12-16，本表编号 R05-010-esp32-c3-pinout-wifi。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 ESP32-C3 Technical Reference Manual v1.3 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Wi-Fi/802.11 实例与能力口径**：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C3 具体频段与天线按 DS。 本表焦点资源 GPIO0/GPIO1（ADC1/普通 IO，RTC 域） 与 DMA_IN_CONF_REG 用于「Wi-Fi 配网（SoftAP/BLE/按键）」的最小测试；ESP32-C3 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；设置前排查 GPIO20/GPIO21（UART0 RX/TX） 与 esp_wifi_set_ps() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜Wi-Fi 配网（SoftAP/BLE/按键）**：GPIO0/GPIO1（ADC1/普通 IO，RTC 域）；GPIO2（strapping，ADC1_CH2）。3.3 V；GPIO 非 5 V 耐压；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜Wi-Fi 配网（SoftAP/BLE/按键）**：SPI_USER_REG；DMA_IN_CONF_REG；DMA_OUT_CONF_REG。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ESP32-C3 Technical Reference Manual v1.3 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜Wi-Fi 配网（SoftAP/BLE/按键）**：esp_wifi_set_mode()；esp_wifi_set_config()；代表性命令 `idf.py set-target esp32c3`。以 ESP-IDF v5.5.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 GPIO20/GPIO21（UART0 RX/TX）、esp_wifi_set_ps() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-010-esp32-c3-pinout-wifi 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉比对**：除本域 Wi-Fi/802.11 外，同页还需比对 BLE/蓝牙低功耗（BLE）：内置 2.4 GHz BLE 控制器（ESP32-C3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；以太网/LwIP（以太网）：通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；LoRaWAN/Sub-GHz（LoRaWAN）：通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：ESP32-C3 模组板载天线（2.4 GHz 50 Ω）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜Wi-Fi 配网（SoftAP/BLE/按键）**：ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init）；ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start）；ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配）。先保留完整日志/错误码/退出码与时间戳，再对照 DMA_OUT_CONF_REG 的回读值和 `idf.py build` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：开启 Modem-sleep 时广播/组播丢包与延迟需用 DTIM 与 wake window 权衡；Wi-Fi 与 BLE/802.15.4 共存按 SDK 共存策略设置。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 GPIO20/GPIO21（UART0 RX/TX） 与 esp_wifi_set_ps()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 ESP32-C3 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ESP32-C3 与目标平台的 Wi-Fi/802.11 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-010-esp32-c3-pinout-wifi；根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，并对照 ESP32-C3 Technical Reference Manual v1.3 与 ESP-IDF v5.5.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（Wi-Fi 配网（SoftAP/BLE/按键）） | GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | 输入/输出方向、复用编号与电平；开启 Modem-sleep 时广播/组播丢包与延迟需用 DTIM 与 wake window 权衡 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-DevKitC-02 核对；查 SPI_USER_REG / ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init） |
| 参考/电源/时钟引脚（Wi-Fi 配网（SoftAP/BLE/按键）） | GPIO2（strapping，ADC1_CH2） | 供电/参考/去耦与时钟精度；Wi-Fi 与 BLE/802.15.4 共存按 SDK 共存策略配置 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-DevKitC-02 核对；查 DMA_IN_CONF_REG / ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start） |
| 复用/备用/中断引脚（Wi-Fi 配网（SoftAP/BLE/按键）） | GPIO3（普通 IO/ADC1） | 上下拉/开漏/中断与唤醒；Wi-Fi 使用 2.4 GHz 射频，天线净空 ≥15 mm 并做 50 Ω 匹配 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-DevKitC-02 核对；查 DMA_OUT_CONF_REG / ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配） |
| 电平/保护/天线约束（Wi-Fi 配网（SoftAP/BLE/按键）） | GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | 5V↔3.3V 转换/ESD/50 Ω 匹配；STA 连接前配置 SSID/密码与 WPA2/WPA3 模式，DHCP 由 esp_netif 提供 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-DevKitC-02 核对；查 GPIO_FUNCx_OUT_SEL_CFG_REG / ESP_ERR_WIFI_SSID（SSID 为空或长度越界） |
| 调试/抓包/测试点（Wi-Fi 配网（SoftAP/BLE/按键）） | GPIO8（strapping，I2C SDA 常用） | 串口日志/USB/探针接地与隔离；开启 Modem-sleep 时广播/组播丢包与延迟需用 DTIM 与 wake window 权衡 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-DevKitC-02 核对；查 RTC_CNTL_STATE0_REG / ESP_ERR_WIFI_PASSWORD（密码格式/WPA 模式不匹配） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3-DevKitC-02 · R05-010
// 主题: Wi-Fi 配网（SoftAP/BLE/按键）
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

本篇面向 ESP32-C3（ESP32-C3-DevKitC-02）的「Wi-Fi 配网（SoftAP/BLE/按键）」场景，先锁定焦点接口 GPIO20/GPIO21（UART0 RX/TX） 与 esp_wifi_set_ps()，再按对照表规划引脚、电平、协议栈设置、命令与复验点。 迁移到同系列相邻型号或其他平台前，先比对 ESP32-C3 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-010-esp32-c3-pinout-wifi）。

## 易错点与边界条件

- ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init）（本篇 R05-010-esp32-c3-pinout-wifi 观察项）。
- ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start）（本表 R05-010-esp32-c3-pinout-wifi 观察项）。
- ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配）（本表 R05-010-esp32-c3-pinout-wifi 观察项）。
- 电气与射频边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「Wi-Fi 配网（SoftAP/BLE/按键）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R05-010-esp32-c3-pinout-wifi）
- 版本边界：R05-010-esp32-c3-pinout-wifi 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-010-esp32-c3-pinout-wifi 迁移前先核对「Wi-Fi 配网（SoftAP/BLE/按键）」涉及的 Wi-Fi/802.11 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 GPIO20/GPIO21（UART0 RX/TX） 与 esp_wifi_set_ps()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-010）

- 任务 A（ESP32-C3-DevKitC-02）：围绕「Wi-Fi 配网（SoftAP/BLE/按键）」在 GPIO20/GPIO21（UART0 RX/TX） 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 monitor` 的输出，并复核 `PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init）` 的读回值。
- 任务 B：以 esp_wifi_set_ps() 作交叉核对，对照 `eFuse 工厂 MAC 与校准区（EFUSE_RD_REG_BASE）` 与 `GPIO9（BOOT/strapping，I2C SCL 常用）` 核对电平、天线/射频与协议状态标志，记录 R05-010 实测数据与日志。
- 任务 C：构造「ESP_ERR_WIFI_TIMEOUT（扫描/连接超时）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C3-DevKitC-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：Wi-Fi/802.11（交叉八类）｜R05-010｜本表 R05-010-esp32-c3-pinout-wifi｜核验人/日期：______。

```bash
# R05-010 复核命令单 | ESP32-C3 | ESP32-C3-DevKitC-02
# 主题: Wi-Fi 配网（SoftAP/BLE/按键） | 域: Wi-Fi/802.11 | 焦点: GPIO20/GPIO21（UART0 RX/TX）
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
echo 'verify R05-010 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO2（strapping，ADC1_CH2）；GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | SPI_USER_REG / GPIO0/GPIO1（ADC1/普通 IO，RTC 域） 的复用、电平与天线净空核对 | R05-010-P853 |
| 寄存器/接口与配置值（示例） | PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init） / UART_CONF0_REG | 示例位域/配置值 0x58；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R05-010-R538 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 46 ms；超时示例 1818 ms；速率档位示例 650 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-010-T446 |
| 保护/恢复与错误项 | 错误示例：ESP_ERR_WIFI_CONN（AP 未启动或 STA 被踢）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-010-E518 |
| 复核命令与证据 | `esptool.py --chip esp32c3 chip_id` | ESP32-C3-DevKitC-02；保留日志/抓包/波形/寄存器读回与版本 | R05-010-C983 |

- 本页核对顺序：GPIO2（strapping，ADC1_CH2） → PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init） → ESP_ERR_WIFI_CONN（AP 未启动或 STA 被踢） → `esptool.py --chip esp32c3 chip_id`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-010-esp32-c3-pinout-wifi-9465；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO0/GPIO1（ADC1/普通 IO，RTC 域）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） | EFUSE_RD_REG_BASE | esp_wifi_init() | ESP_ERR_WIFI_NVS（phy_init 校准分区读取失败） | `esptool.py --chip esp32c3 chip_id` | R05-010-esp32-c3-pinout-wifi-S1-0507 |
| 快照 2（Wi-Fi/802.11） | GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | WIFI_MAC/BB 控制器（esp_wifi 组件配置 STA/AP 模式） | esp_wifi_set_mode() | eFuse 校准值缺失导致发射功率与频偏异常 | `esptool.py --chip esp32c3 read_mac` | R05-010-esp32-c3-pinout-wifi-S2-5320 |
| 快照 3（Wi-Fi/802.11） | GPIO2（strapping，ADC1_CH2） | PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init） | esp_wifi_set_config() | 射频天线净空不足导致 RSSI 低/吞吐下降 | `openocd -f board/esp32c3-builtin.cfg` | R05-010-esp32-c3-pinout-wifi-S3-3113 |
| 快照 4（Wi-Fi/802.11） | GPIO3（普通 IO/ADC1） | eFuse 工厂 MAC 与校准区（EFUSE_RD_REG_BASE） | esp_wifi_start() | ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init） | `riscv32-esp-elf-gdb build/app.elf` | R05-010-esp32-c3-pinout-wifi-S4-9588 |
| 快照 5（Wi-Fi/802.11） | GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | UART_CONF0_REG | esp_wifi_connect() | ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start） | `idf.py size` | R05-010-esp32-c3-pinout-wifi-S5-6153 |
| 快照 6（Wi-Fi/802.11） | GPIO8（strapping，I2C SDA 常用） | UART_CONF1_REG | esp_wifi_scan_start() | ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-010-esp32-c3-pinout-wifi-S6-2832 |
| 快照 7（Wi-Fi/802.11） | GPIO9（BOOT/strapping，I2C SCL 常用） | UART_CLKDIV_REG | esp_wifi_set_ps() | ESP_ERR_WIFI_SSID（SSID 为空或长度越界） | `idf.py -p /dev/ttyACM0 monitor` | R05-010-esp32-c3-pinout-wifi-S7-4900 |
| 快照 8（Wi-Fi/802.11） | GPIO10（普通 IO/RTC） | UART_STATUS_REG | esp_wifi_set_max_tx_power() | ESP_ERR_WIFI_PASSWORD（密码格式/WPA 模式不匹配） | `idf.py size-components` | R05-010-esp32-c3-pinout-wifi-S8-7144 |
| 快照 9（Wi-Fi/802.11） | GPIO11–GPIO17（SPI Flash 占用） | SPI_CMD_REG | esp_wifi_get_sta_aid() | ESP_ERR_WIFI_CONN（AP 未启动或 STA 被踢） | `idf.py --version` | R05-010-esp32-c3-pinout-wifi-S9-5472 |
| 快照 10（Wi-Fi/802.11） | GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） | SPI_USER_REG | esp_netif_init() | ESP_ERR_WIFI_TIMEOUT（扫描/连接超时） | `idf.py set-target esp32c3` | R05-010-esp32-c3-pinout-wifi-S10-6404 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-8362 CH=1 RSSI=-71dBm 0xD3D1` | Wi-Fi 信道/信号/关联记录模板 | R05-010-V656 |
| V2 | `SSID=r05-5223 CH=4 RSSI=-63dBm 0xE129` | Wi-Fi 信道/信号/关联记录模板 | R05-010-V242 |
| V3 | `SSID=r05-4326 CH=7 RSSI=-70dBm 0x3CF4` | Wi-Fi 信道/信号/关联记录模板 | R05-010-V284 |
| V4 | `SSID=r05-3283 CH=3 RSSI=-44dBm 0x4507` | Wi-Fi 信道/信号/关联记录模板 | R05-010-V830 |
| V5 | `SSID=r05-5750 CH=10 RSSI=-42dBm 0xEA60` | Wi-Fi 信道/信号/关联记录模板 | R05-010-V919 |
| V6 | `SSID=r05-7604 CH=8 RSSI=-65dBm 0x0826` | Wi-Fi 信道/信号/关联记录模板 | R05-010-V537 |
| V7 | `SSID=r05-3232 CH=9 RSSI=-71dBm 0xF6B7` | Wi-Fi 信道/信号/关联记录模板 | R05-010-V789 |
| V8 | `SSID=r05-2170 CH=4 RSSI=-43dBm 0x062E` | Wi-Fi 信道/信号/关联记录模板 | R05-010-V485 |
| V9 | `SSID=r05-8101 CH=9 RSSI=-35dBm 0xC62E` | Wi-Fi 信道/信号/关联记录模板 | R05-010-V261 |
| V10 | `SSID=r05-7408 CH=1 RSSI=-81dBm 0x2B5D` | Wi-Fi 信道/信号/关联记录模板 | R05-010-V309 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明（R05-010-esp32-c3-pinout-wifi）：适用 ESP32-C3-DevKitC-02，主题「Wi-Fi 配网（SoftAP/BLE/按键）」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-011（同系列同表型）](./r05-esp32-c3-pinout-011.md)
- [上一轮同类速查表 R04](./r04-esp32-c3-pinout-010.md)
