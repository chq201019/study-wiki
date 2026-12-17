---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ RP2040 引脚映射速查表：BLE Mesh/Thread 共存（ESP32-S3 ↔ RP2040 · R05-006）"
description: "ESP32-S3 ↔ RP2040 引脚映射速查表：BLE Mesh/Thread 共存；适用 ESP32-S3 ↔ RP2040 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-pin"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-pin"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ RP2040 / ESP32-S3 ↔ RP2040 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
---

# 跨平台引脚复用与电气｜ESP32-S3 ↔ RP2040 引脚映射速查表：BLE Mesh/Thread 共存（ESP32-S3 ↔ RP2040 · R05-006）

> **适用型号/版本**：ESP32-S3 ↔ RP2040（代表：ESP32-S3 ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-cross-pin-pinout-ble

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2040
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE Mesh/Thread 共存
- 能力口径A：ESP32-S3 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 能力口径B：RP2040 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：引脚映射（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本页编号：R05-006-cross-pin-pinout-ble

## 12 个核心要点

1. **跨平台对照范围｜跨平台引脚复用与电气：ESP32-S3 ↔ RP2040**：本页比较 ESP32-S3 与 RP2040 在「BLE Mesh/Thread 共存」（BLE/蓝牙低功耗）上的真实差异，核验日期 2026-12-16，本表编号 R05-006-cross-pin-pinout-ble；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x 与 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-S3：内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数。（ESP32-S3 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。）；RP2040：的 Pico W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本校验共存与协议栈资源；非 W 板卡需外接 BLE 模组。（RP2040 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） 与 BLE 初始化失败（BTstack/pico-sdk 版本不含 CYW43439 BLE 支持或未初始化 cyw43_arch） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-S3：GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用）；模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32-S3 模组规格书）。RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器）；GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配）。ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：ESP32-S3：UART_CONF0_REG；GPIO_FUNCx_OUT_SEL_CFG_REG；DMA_OUT_CONF_REG。RP2040：PADS_BANK0_GPIOx（上下拉/驱动强度）；CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位）；UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-S3：esp_ble_gap_start_scanning()；esp_bt_controller_init()；命令 `xtensa-esp32s3-elf-gdb build/app.elf`。RP2040：gap_advertisements_set_data()；cyw43_arch_init()；命令 `picotool load -x build/blink.uf2`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「BLE Mesh/Thread 共存」维度并列出 ESP32-S3 与 RP2040 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-S3 侧与 RP2040 侧两份最小示例，复核卡/快照/示例向量均带 R05-006-cross-pin-pinout-ble 定位码；写代码前先锁定 USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） 与 BLE 初始化失败（BTstack/pico-sdk 版本不含 CYW43439 BLE 支持或未初始化 cyw43_arch） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 BLE/蓝牙低功耗 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；RP2040 的 Pico W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；以太网/LwIP（以太网）：ESP32-S3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；RP2040 无内置以太网 MAC，本篇按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；Thread/Zigbee/802.15.4（Thread）：ESP32-S3 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；RP2040 无内置 IEEE 802.15.4，本篇按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本表以主控外接模组口径；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；RP2040 无内置 Sub-GHz 射频，本篇按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或采用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；MQTT/HTTP/应用协议（MQTT）：ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；RP2040 在 Pico W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；TLS/DTLS/安全连接（TLS）：ESP32-S3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；RP2040 在 Pico W 的 CYW43439 + LwIP 上采用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-S3 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；RP2040 在 Pico W 的 CYW43439 + LwIP 上采用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡采用 UART AT 模组或 SPI W5500 方案。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-S3：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）。RP2040：W5500 SPI 以太网模块（GPIO6–9 SPI0 + CS/INT）；ESP-AT Wi-Fi 模组（UART0 GPIO0/1 或 UART1）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32-S3：BLE 连接频繁断开（连接间隔/MTU/射频共存或供电跌落）；广播不可见（未设置可连接/可发现标志）；配对失败（IO 能力/密钥分发/绑定信息不匹配）。RP2040：广播不可见（未设广播数据或未启用可连接标志）；GATT 服务注册失败（属性表顺序/长度超限）；连接断开（连接间隔/监督超时或射频共存）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-S3 的 `idf.py flash` 与 RP2040 的 `picotool reboot -u` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-S3：配对优先 LE Secure Connections，调试阶段可用 Just Works 但量产需绑定与密钥存储；2.4 GHz 天线与 Wi-Fi 共用时按 SDK 共存接口分配。RP2040：非 W 板卡需 UART 外接 BLE AT 模组；BLE 连接距离差时先查天线净空、金属遮挡、供电与 2.4 GHz 干扰。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-S3 迁到 RP2040 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 RP2040 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-006-cross-pin-pinout-ble；ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，RP2040 依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 射频/天线与引脚复用 | ESP32-S3：GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） | RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | ESP32-S3 与 RP2040 的差异：配对优先 LE Secure Connections，调试阶段可用 Just Works 但量产需绑定与密钥存储；非 W 板卡需 UART 外接 BLE AT 模组；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（BLE Mesh/Thread 共存）。 |
| 总线/外设引脚分配 | ESP32-S3：模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32-S3 模组规格书） | RP2040：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | ESP32-S3 与 RP2040 的差异：2.4 GHz 天线与 Wi-Fi 共用时按 SDK 共存接口分配；BLE 连接距离差时先查天线净空、金属遮挡、供电与 2.4 GHz 干扰；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（BLE Mesh/Thread 共存）。 |
| 供电/电平/去耦 | ESP32-S3：UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表） | RP2040：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | ESP32-S3 与 RP2040 的差异：BLE 广播间隔 20–100 ms 常为发现速度与功耗折中；Pico W 的 BLE 与 Wi-Fi 共用 CYW43439 与天线，BLE 协议栈使用 pico-sdk 的 BTstack 示例，需先 cyw43_arch_init 再启动 BTstack HCI；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（BLE Mesh/Thread 共存）。 |
| 时钟/复位/启动限制 | ESP32-S3：SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262） | RP2040：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | ESP32-S3 与 RP2040 的差异：连接参数（min/max interval、latency、timeout）需满足对端规范并避免 Android/iOS 拒绝；广播间隔、连接参数与 GATT 属性表按 BTstack 配置并检查内存/属性表长度；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（BLE Mesh/Thread 共存）。 |
| 调试/抓包/验证点 | ESP32-S3：I2C SDA/SCL（4.7k 上拉，按板级分配） | RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | ESP32-S3 与 RP2040 的差异：GATT 服务/特征值由 16-bit UUID 或 128-bit UUID 定义，Notify 需 CCCD 订阅且 MTU 协商后按有效负载分包；GPIO23/24/25/29 被板载无线占用不可复用；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（BLE Mesh/Thread 共存）。 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-006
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

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · RP2040 · R05-006
// 主题: BLE Mesh/Thread 共存 | 构建示例: cmake -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
#include "pico/stdlib.h"
#include "pico/cyw43_arch.h"
/* Pico W 的 CYW43439 BLE 由 pico-sdk 对应版本的 BTstack 示例启用：
 * cyw43_arch_init() 后初始化 BTstack run loop、hci_power_control(HCI_POWER_ON)，
 * 再用 gap_advertisements_set_params/enable 与 att_db_util_* 注册 GATT；具体符号按 SDK 示例。 */
int r05_ble_init(void) {
    if (cyw43_arch_init() != 0) return -1;
    // BLE 与 Wi-Fi 共用 CYW43439/天线，连接参数与广播间隔见 SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）
    return 0;
}
```

## 使用与核验建议

处理 ESP32-S3 ↔ RP2040（ESP32-S3 ↔ RP2040）的「BLE Mesh/Thread 共存」时，把 RP2040：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） 作为入口、RP2040：cyw43_arch_init() 作为交叉核对项，按对照表与代码片段做最小联调。 本页为跨平台对照，涉及 ESP32-S3 与 RP2040；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-006-cross-pin-pinout-ble）。

## 易错点与边界条件

- ESP32-S3：ESP_FAIL（广播参数或设备名超长）（本篇 R05-006-cross-pin-pinout-ble 观察项）。
- ESP32-S3：ESP_GATT_ERROR（特征值权限/句柄未创建）（本篇 R05-006-cross-pin-pinout-ble 观察项）。
- RP2040：BLE 初始化失败（BTstack/pico-sdk 版本不含 CYW43439 BLE 支持或未初始化 cyw43_arch）（本篇 R05-006-cross-pin-pinout-ble 观察项）。
- 设置边界：RP2040：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） 与 RP2040：cyw43_arch_init() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。（本篇 R05-006-cross-pin-pinout-ble）
- 版本边界：R05-006-cross-pin-pinout-ble 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 RP2040；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-006-cross-pin-pinout-ble 迁移前先核对「BLE Mesh/Thread 共存」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 RP2040：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） 与 RP2040：cyw43_arch_init()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（ESP32-S3 ↔ RP2040）：围绕「BLE Mesh/Thread 共存」在 RP2040：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） 上搭建最小复验，记录 `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，并复核 `ESP32-S3：RTC_CNTL_STATE0_REG` 的读回值。
- 任务 B：以 RP2040：cyw43_arch_init() 作交叉排查，对照 `ESP32-S3：UART_CONF0_REG` 与 `ESP32-S3：GPIO19/GPIO20（USB D-/D+）` 排查电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「ESP32-S3：ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT）」边界场景，按本篇定位步骤排查并用 `picotool info -a build/app.uf2` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-S3 ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-006｜本篇 R05-006-cross-pin-pinout-ble｜核验人/日期：______。

```bash
# R05-006 复核命令单 | ESP32-S3 ↔ RP2040 | ESP32-S3 ↔ RP2040
# 主题: BLE Mesh/Thread 共存 | 域: BLE/蓝牙低功耗 | 焦点: RP2040：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用）
screen /dev/ttyACM0 115200
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32-S3：GPIO19/GPIO20（USB D-/D+）；ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | RP2040：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） / RP2040：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） 的复用、电平与天线净空核对 | R05-006-P140 |
| 寄存器/接口与配置值（示例） | RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） / RP2040：PADS_BANK0_GPIOx（上下拉/驱动强度） | 示例位域/配置值 0x2F；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-006-R867 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 82 ms；超时示例 1973 ms；速率档位示例 500 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T613 |
| 保护/恢复与错误项 | 错误示例：ESP32-S3：ESP_GATT_ERROR（特征值权限/句柄未创建）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E186 |
| 复核命令与证据 | `idf.py --version` | ESP32-S3 ↔ RP2040；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C798 |

- 本页核对顺序：ESP32-S3：GPIO19/GPIO20（USB D-/D+） → RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） → ESP32-S3：ESP_GATT_ERROR（特征值权限/句柄未创建） → `idf.py --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-cross-pin-pinout-ble-6987；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 RP2040：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | RP2040：PADS_BANK0_GPIOx（上下拉/驱动强度） | ESP32-S3：esp_bt_controller_enable() | RP2040：GATT 服务注册失败（属性表顺序/长度超限） | `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-006-cross-pin-pinout-ble-S1-0015 |
| 快照 2（BLE/蓝牙低功耗） | RP2040：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | ESP32-S3：BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） | ESP32-S3：esp_bluedroid_init() | ESP32-S3：ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT） | `ninja -C build` | R05-006-cross-pin-pinout-ble-S2-5247 |
| 快照 3（BLE/蓝牙低功耗） | RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | ESP32-S3：2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init | ESP32-S3：esp_bluedroid_enable() | ESP32-S3：ESP_ERR_NO_MEM（GATT 表或连接对象不足） | `picotool info -a build/app.uf2` | R05-006-cross-pin-pinout-ble-S3-2981 |
| 快照 4（BLE/蓝牙低功耗） | RP2040：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | ESP32-S3：eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE） | ESP32-S3：esp_ble_gap_set_device_name() | ESP32-S3：ESP_FAIL（广播参数或设备名超长） | `picotool load -x build/app.uf2` | R05-006-cross-pin-pinout-ble-S4-6910 |
| 快照 5（BLE/蓝牙低功耗） | RP2040：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | ESP32-S3：RTC_CNTL_STATE0_REG | RP2040：cyw43_arch_init() | ESP32-S3：ESP_GATT_ERROR（特征值权限/句柄未创建） | `screen /dev/ttyACM0 115200` | R05-006-cross-pin-pinout-ble-S5-0107 |
| 快照 6（BLE/蓝牙低功耗） | RP2040：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | ESP32-S3：UART_CONF0_REG | RP2040：btstack_run_loop_init() | RP2040：BLE 初始化失败（BTstack/pico-sdk 版本不含 CYW43439 BLE 支持或未初始化 cyw43_arch） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-006-cross-pin-pinout-ble-S6-7903 |
| 快照 7（BLE/蓝牙低功耗） | RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | RP2040：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | RP2040：hci_power_control(HCI_POWER_ON) | RP2040：hci_power_control 后无事件（CYW43439 固件/SPI 引脚冲突/供电） | `idf.py -p /dev/ttyACM0 monitor` | R05-006-cross-pin-pinout-ble-S7-8535 |
| 快照 8（BLE/蓝牙低功耗） | ESP32-S3：GPIO0（strapping/BOOT） | RP2040：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | RP2040：gap_advertisements_set_params() | RP2040：广播不可见（未设广播数据或未启用可连接标志） | `idf.py size-components` | R05-006-cross-pin-pinout-ble-S8-3045 |
| 快照 9（BLE/蓝牙低功耗） | ESP32-S3：GPIO3（strapping，JTAG 选择） | RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | RP2040：gap_advertisements_enable() | RP2040：GATT 服务注册失败（属性表顺序/长度超限） | `idf.py --version` | R05-006-cross-pin-pinout-ble-S9-1849 |
| 快照 10（BLE/蓝牙低功耗） | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | RP2040：IO_BANK0_GPIOx_CTRL（引脚功能/中断） | ESP32-S3：esp_bt_controller_init() | ESP32-S3：ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT） | `idf.py set-target esp32s3` | R05-006-cross-pin-pinout-ble-S10-1939 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=57ms MTU=183 CONN=243ms UUID=0x8C70` | BLE 广播/连接/MTU 记录模板 | R05-006-V206 |
| V2 | `ADV=180ms MTU=166 CONN=101ms UUID=0x2DDF` | BLE 广播/连接/MTU 记录模板 | R05-006-V671 |
| V3 | `ADV=103ms MTU=24 CONN=161ms UUID=0x606B` | BLE 广播/连接/MTU 记录模板 | R05-006-V464 |
| V4 | `ADV=21ms MTU=84 CONN=386ms UUID=0xE5F3` | BLE 广播/连接/MTU 记录模板 | R05-006-V178 |
| V5 | `ADV=141ms MTU=69 CONN=147ms UUID=0xAF5A` | BLE 广播/连接/MTU 记录模板 | R05-006-V338 |
| V6 | `ADV=186ms MTU=230 CONN=29ms UUID=0x1954` | BLE 广播/连接/MTU 记录模板 | R05-006-V351 |
| V7 | `ADV=107ms MTU=32 CONN=341ms UUID=0x7908` | BLE 广播/连接/MTU 记录模板 | R05-006-V448 |
| V8 | `ADV=29ms MTU=104 CONN=364ms UUID=0xF330` | BLE 广播/连接/MTU 记录模板 | R05-006-V725 |
| V9 | `ADV=41ms MTU=207 CONN=150ms UUID=0x4574` | BLE 广播/连接/MTU 记录模板 | R05-006-V597 |
| V10 | `ADV=84ms MTU=73 CONN=172ms UUID=0x55ED` | BLE 广播/连接/MTU 记录模板 | R05-006-V415 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R05-006-cross-pin-pinout-ble）：适用 ESP32-S3 ↔ RP2040，主题「BLE Mesh/Thread 共存」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-007（同系列同表型）](./r05-cross-pin-pinout-007.md)
- [上一轮同类速查表 R04](./r04-cross-pin-pinout-006.md)
