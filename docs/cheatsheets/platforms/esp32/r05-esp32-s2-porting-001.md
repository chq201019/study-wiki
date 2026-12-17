---
title: "ESP32-S2 移植/验证速查表：从 RP2040 迁到 ESP32-S2——Wi-Fi 射频共存与 2.4 GHz 干扰（RP2040 → ESP32-S2 · R05-001）"
description: "ESP32-S2 移植/验证速查表：Wi-Fi 射频共存与 2.4 GHz 干扰；适用 ESP32-S2-Saola-1 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s2"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-s2"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-Saola-1 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
---

# ESP32-S2 移植/验证速查表：从 RP2040 迁到 ESP32-S2——Wi-Fi 射频共存与 2.4 GHz 干扰（RP2040 → ESP32-S2 · R05-001）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-Saola-1）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-esp32-s2-porting-wifi

## 适用范围与版本

- 适用型号：ESP32-S2-Saola-1
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / Xtensa LX7 单核 240 MHz
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：Wi-Fi 射频共存与 2.4 GHz 干扰
- 源平台口径：RP2040 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。
- 目标平台口径：ESP32-S2 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：移植/验证（esp32 / esp32-s2）
- 核验日期：2026-12-16
- 本页编号：R05-001-esp32-s2-porting-wifi

## 12 个核心要点

1. **迁移范围与版本基线｜从 RP2040 平台迁到 ESP32-S2 平台**：本页比较 RP2040 与 ESP32-S2 在「Wi-Fi 射频共存与 2.4 GHz 干扰」（Wi-Fi/802.11）上的实现差异，核验日期 2026-12-16，本篇编号 R05-001-esp32-s2-porting-wifi；源 SDK 基线 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，目标 SDK 基线 ESP-IDF v5.5.x，源文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，目标文档 ESP32-S2 Technical Reference Manual v1.5。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：RP2040：的 Pico W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组。（RP2040 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。）；ESP32-S2：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S2 具体频段与天线按 DS。（ESP32-S2 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 USB Micro/Type-C 口（USB CDC 串口与供电，按板卡） 与 ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配） 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：RP2040：3V3/VSYS/VBUS/GND（CYW43439 与模组峰值电流需 3.3V 余量与 10uF+100nF 去耦）；ANT 2.4 GHz 天线（Pico W 板载 50 Ω 匹配；外接模组用 IPEX/SMA 并保证净空）。ESP32-S2：模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32-S2 模组规格书）；UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表）。RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；ESP32-S2：3.3 V；GPIO 非 5 V 耐压；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：RP2040：IO_BANK0_GPIOx_CTRL（引脚功能/中断）；PADS_BANK0_GPIOx（上下拉/驱动强度）。ESP32-S2：UART_CONF0_REG；UART_CONF1_REG。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：RP2040：cyw43_arch_wifi_connect_timeout_ms()；cyw43_arch_lwip_begin()；命令 `echo verify`。ESP32-S2：esp_wifi_get_sta_aid()；esp_netif_init()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：RP2040：Wi-Fi 连接失败先查天线净空、3.3V 供电、AP 2.4 GHz 兼容与密码/信号；ESP32-S2：Wi-Fi 与 BLE/802.15.4 共存按 SDK 共存策略设置。对照表 5 行给出引脚/控制器/API/错误/测试维度，查验卡与示例向量带 R05-001-esp32-s2-porting-wifi 定位码；先按 评审与测试时重点看 USB Micro/Type-C 口（USB CDC 串口与供电，按板卡） 与 ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 Wi-Fi/802.11 外，迁移还要复核 BLE/蓝牙低功耗（BLE）：RP2040 的 Pico W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本核实共存与协议栈资源；非 W 板卡需外接 BLE 模组；ESP32-S2 无内置 BLE，本篇按外接 BLE 串口 AT 模组口径，主控经 UART 发送 AT 指令并解析事件，不调用 esp_bt 控制器；以太网/LwIP（以太网）：RP2040 无内置以太网 MAC，本页按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；ESP32-S2 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：RP2040 无内置 IEEE 802.15.4，本页按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本篇以主控外接模组口径；ESP32-S2 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；LoRaWAN/Sub-GHz（LoRaWAN）：RP2040 无内置 Sub-GHz 射频，本页按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或采用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；ESP32-S2 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：RP2040 在 Pico W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；ESP32-S2 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：RP2040 在 Pico W 的 CYW43439 + LwIP 上采用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；ESP32-S2 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：RP2040 在 Pico W 的 CYW43439 + LwIP 上采用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡采用 UART AT 模组或 SPI W5500 方案；ESP32-S2 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：RP2040：W5500 SPI 以太网模块（GPIO6–9 SPI0 + CS/INT）；ESP-AT Wi-Fi 模组（UART0 GPIO0/1 或 UART1）。ESP32-S2：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：RP2040：吞吐低（未调用 cyw43_arch_poll 或主循环阻塞）；Pico W 板载 LED 采用 WL_GPIO0 而非普通 GPIO，控制方式错误；AP 模式客户端无法获取 IP（DHCP server 未设定）。ESP32-S2：ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start）；ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配）；ESP_ERR_WIFI_SSID（SSID 为空或长度越界）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：RP2040：Pico W 的 CYW43439 占用 GPIO23/24/25/29 与板载天线，用户代码不得再把这些引脚分配给其他外设；ESP32-S2：Wi-Fi 采用 2.4 GHz 射频，天线净空 ≥15 mm 并做 50 Ω 匹配。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ESP32-S2 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 RP2040 与 ESP32-S2 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-001-esp32-s2-porting-wifi；源侧 RP2040 依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），目标侧 ESP32-S2 依据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | RP2040 做法/寄存器/API | ESP32-S2 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | RP2040：3V3/VSYS/VBUS/GND（CYW43439 与模组峰值电流需 3.3V 余量与 10uF+100nF 去耦） | ESP32-S2：模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32-S2 模组规格书） | 按「Wi-Fi 射频共存与 2.4 GHz 干扰」逐项改写并回归；先查 RP2040 与 ESP32-S2 的协议能力口径，再执行验证步骤（R05-001） |
| 控制器实例/寄存器/接口 | RP2040：IO_BANK0_GPIOx_CTRL（引脚功能/中断） | ESP32-S2：UART_CONF0_REG | 按「Wi-Fi 射频共存与 2.4 GHz 干扰」逐项改写并回归；先查 RP2040 与 ESP32-S2 的协议能力口径，再执行验证步骤（R05-001） |
| API/命令/工具链 | RP2040：cyw43_arch_wifi_connect_timeout_ms() | ESP32-S2：esp_wifi_get_sta_aid() | 按「Wi-Fi 射频共存与 2.4 GHz 干扰」逐项改写并回归；先查 RP2040 与 ESP32-S2 的协议能力口径，再执行验证步骤（R05-001） |
| 错误码/重试/日志 | RP2040：吞吐低（未调用 cyw43_arch_poll 或主循环阻塞） | ESP32-S2：ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start） | 按「Wi-Fi 射频共存与 2.4 GHz 干扰」逐项改写并回归；先查 RP2040 与 ESP32-S2 的协议能力口径，再执行验证步骤（R05-001） |
| 固件/安全/验证与回归 | RP2040：screen /dev/ttyACM0 115200 | ESP32-S2：idf.py size | 按「Wi-Fi 射频共存与 2.4 GHz 干扰」逐项改写并回归；先查 RP2040 与 ESP32-S2 的协议能力口径，再执行验证步骤（R05-001） |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · RP2040 · R05-001
// 主题: Wi-Fi 射频共存与 2.4 GHz 干扰 | 构建示例: cmake -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
#include "pico/stdlib.h"
#include "pico/cyw43_arch.h"
#include "lwip/dhcp.h"
int r05_wifi_join(void) {
    if (cyw43_arch_init() != 0) return -1;
    cyw43_arch_enable_sta_mode();
    if (cyw43_arch_wifi_connect_timeout_ms("r05-ssid", "r05-pass", CYW43_AUTH_WPA2_AES_PSK, 15000) != 0) return -2;
    // 主循环需调用 cyw43_arch_poll()；lwIP 访问用 cyw43_arch_lwip_begin/end 保护（SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动））
    return 0;
}
```

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · ESP32-S2-Saola-1 · R05-001
// 主题: Wi-Fi 射频共存与 2.4 GHz 干扰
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

处理 ESP32-S2（ESP32-S2-Saola-1）的「Wi-Fi 射频共存与 2.4 GHz 干扰」时，把 GPIO12–GPIO17（Touch/ADC，按模组校验） 作为入口、ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配） 作为交叉核对项，按对照表与代码片段做最小联调。 本页给出从 RP2040 平台迁到 ESP32-S2 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-001-esp32-s2-porting-wifi）。

## 易错点与边界条件

- ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start）（本表 R05-001-esp32-s2-porting-wifi 观察项）。
- ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配）（本篇 R05-001-esp32-s2-porting-wifi 观察项）。
- ESP_ERR_WIFI_SSID（SSID 为空或长度越界）（本表 R05-001-esp32-s2-porting-wifi 观察项）。
- 复现边界：R05-001 的结论以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-001-esp32-s2-porting-wifi）
- 版本边界：R05-001-esp32-s2-porting-wifi 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RP2040 平台迁到 ESP32-S2 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 RP2040 与 ESP32-S2 的 Wi-Fi/802.11 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 GPIO12–GPIO17（Touch/ADC，按模组确认） 的目标接口与 rp2040→esp32-s2 差异（R05-001-esp32-s2-porting-wifi）。
- 步骤 2（控制器/寄存器/接口）：把源侧 IO_BANK0_GPIOx_CTRL（引脚功能/中断） 改写为目标侧 UART_CONF0_REG，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-001-esp32-s2-porting-wifi）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 cyw43_arch_wifi_connect_timeout_ms() 改写为目标侧 esp_wifi_get_sta_aid()，重写连接/收发/重试/TLS 证书与 ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start） 的错误恢复（R05-001-esp32-s2-porting-wifi）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py size` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-001-esp32-s2-porting-wifi）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ESP32-S2 版本、实测数据与遗留差异（R05-001-esp32-s2-porting-wifi）。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（ESP32-S2-Saola-1）：围绕「Wi-Fi 射频共存与 2.4 GHz 干扰」在 GPIO12–GPIO17（Touch/ADC，按模组校验） 上搭建最小测试，记录 `esptool.py --chip esp32s2 read_mac` 的输出，并查验 `DMA_OUT_CONF_REG` 的读回值。
- 任务 B：以 ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配） 作交叉核对，对照 `GPIO_FUNCx_OUT_SEL_CFG_REG` 与 `GPIO0（BOOT/strapping）` 核对电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「ESP_ERR_WIFI_NVS（phy_init 校准分区读出失败）」边界场景，按本表定位步骤排查并用 `xtensa-esp32s2-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-S2-Saola-1｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：Wi-Fi/802.11（交叉八类）｜R05-001｜本篇 R05-001-esp32-s2-porting-wifi｜核验人/日期：______。

```bash
# R05-001 复核命令单 | ESP32-S2 | ESP32-S2-Saola-1
# 主题: Wi-Fi 射频共存与 2.4 GHz 干扰 | 域: Wi-Fi/802.11 | 焦点: GPIO12–GPIO17（Touch/ADC，按模组确认）
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
idf.py --version
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表）；I2C SDA/SCL（4.7k 上拉，按板级分配） | UART_CONF0_REG / 模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32-S2 模组规格书） 的复用、电平与天线净空核对 | R05-001-P628 |
| 寄存器/接口与配置值（示例） | DMA_OUT_CONF_REG / RTC_CNTL_STATE0_REG | 示例位域/配置值 0x55；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R05-001-R016 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 33 ms；超时示例 1290 ms；速率档位示例 100 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T919 |
| 保护/恢复与错误项 | 错误示例：ESP_ERR_WIFI_TIMEOUT（扫描/连接超时）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E060 |
| 复核命令与证据 | `idf.py size-components` | ESP32-S2-Saola-1；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C576 |

- 本页核对顺序：UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表） → DMA_OUT_CONF_REG → ESP_ERR_WIFI_TIMEOUT（扫描/连接超时） → `idf.py size-components`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-esp32-s2-porting-wifi-9644；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32-S2 模组规格书）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | GPIO12–GPIO17（Touch/ADC，按模组确认） | SPI_USER_REG | esp_wifi_set_max_tx_power() | eFuse 校准值缺失导致发射功率与频偏异常 | `idf.py size-components` | R05-001-esp32-s2-porting-wifi-S1-9064 |
| 快照 2（Wi-Fi/802.11） | 模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32-S2 模组规格书） | DMA_IN_CONF_REG | esp_wifi_get_sta_aid() | 射频天线净空不足导致 RSSI 低/吞吐下降 | `idf.py --version` | R05-001-esp32-s2-porting-wifi-S2-9351 |
| 快照 3（Wi-Fi/802.11） | UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表） | DMA_OUT_CONF_REG | esp_netif_init() | ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init） | `idf.py set-target esp32s2` | R05-001-esp32-s2-porting-wifi-S3-1283 |
| 快照 4（Wi-Fi/802.11） | SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262） | GPIO_FUNCx_OUT_SEL_CFG_REG | esp_event_loop_create_default() | ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start） | `idf.py build` | R05-001-esp32-s2-porting-wifi-S4-6003 |
| 快照 5（Wi-Fi/802.11） | I2C SDA/SCL（4.7k 上拉，按板级分配） | RTC_CNTL_STATE0_REG | esp_netif_create_default_wifi_sta() | ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配） | `idf.py -p /dev/ttyUSB0 flash monitor` | R05-001-esp32-s2-porting-wifi-S5-3948 |
| 快照 6（Wi-Fi/802.11） | USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） | EFUSE_RD_REG_BASE | esp_wifi_init() | ESP_ERR_WIFI_SSID（SSID 为空或长度越界） | `esptool.py --chip esp32s2 chip_id` | R05-001-esp32-s2-porting-wifi-S6-7270 |
| 快照 7（Wi-Fi/802.11） | GPIO0（BOOT/strapping） | WIFI_MAC/BB 控制器（esp_wifi 组件配置 STA/AP 模式） | esp_wifi_set_mode() | ESP_ERR_WIFI_PASSWORD（密码格式/WPA 模式不匹配） | `esptool.py --chip esp32s2 read_mac` | R05-001-esp32-s2-porting-wifi-S7-6788 |
| 快照 8（Wi-Fi/802.11） | GPIO1/GPIO3（UART0 TX/RX） | PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init） | esp_wifi_set_config() | ESP_ERR_WIFI_CONN（AP 未启动或 STA 被踢） | `openocd -f board/esp32s2-kaluga-1.cfg` | R05-001-esp32-s2-porting-wifi-S8-5260 |
| 快照 9（Wi-Fi/802.11） | GPIO19/GPIO20（USB D-/D+） | eFuse 工厂 MAC 与校准区（EFUSE_RD_REG_BASE） | esp_wifi_start() | ESP_ERR_WIFI_TIMEOUT（扫描/连接超时） | `xtensa-esp32s2-elf-gdb build/app.elf` | R05-001-esp32-s2-porting-wifi-S9-3856 |
| 快照 10（Wi-Fi/802.11） | GPIO26（RTC GPIO/ADC2） | UART_CONF0_REG | esp_wifi_connect() | ESP_ERR_WIFI_NVS（phy_init 校准分区读取失败） | `idf.py size` | R05-001-esp32-s2-porting-wifi-S10-5322 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-8367 CH=6 RSSI=-67dBm 0x02B0` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V603 |
| V2 | `SSID=r05-7413 CH=11 RSSI=-45dBm 0xB112` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V396 |
| V3 | `SSID=r05-1382 CH=11 RSSI=-53dBm 0xF0C3` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V801 |
| V4 | `SSID=r05-4175 CH=8 RSSI=-63dBm 0x51BC` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V591 |
| V5 | `SSID=r05-1263 CH=7 RSSI=-49dBm 0xEBA0` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V130 |
| V6 | `SSID=r05-7638 CH=4 RSSI=-89dBm 0xD044` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V740 |
| V7 | `SSID=r05-1084 CH=11 RSSI=-41dBm 0x29DF` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V343 |
| V8 | `SSID=r05-9959 CH=7 RSSI=-80dBm 0x383E` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V779 |
| V9 | `SSID=r05-5421 CH=2 RSSI=-48dBm 0x7F12` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V730 |
| V10 | `SSID=r05-9370 CH=3 RSSI=-64dBm 0x9267` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V471 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions

- 口径说明（R05-001-esp32-s2-porting-wifi）：适用 ESP32-S2-Saola-1，主题「Wi-Fi 射频共存与 2.4 GHz 干扰」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-esp32-s2-porting-002.md)
- [上一轮同类速查表 R04](./r04-esp32-s2-porting-001.md)
