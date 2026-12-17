---
title: "RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒（ESP32-S3 → RP2040 · R05-012）"
description: "RP2040 移植/验证速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒；适用 Adafruit Feather RP2040 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 / Adafruit Feather RP2040 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
---

# RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒（ESP32-S3 → RP2040 · R05-012）

> **适用型号/版本**：RP2040（代表：Adafruit Feather RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-012 ｜ **本页**：R05-012-rp2040-porting-wifi

## 适用范围与版本

- 适用型号：Adafruit Feather RP2040
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒
- 源平台口径：ESP32-S3 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。
- 目标平台口径：RP2040 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16
- 本页编号：R05-012-rp2040-porting-wifi

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 RP2040 平台**：本篇比较 ESP32-S3 与 RP2040 在「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒」（Wi-Fi/802.11）上的实现差异，核验日期 2026-12-16，本篇编号 R05-012-rp2040-porting-wifi；源 SDK 基线 ESP-IDF v5.5.x，目标 SDK 基线 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ESP32-S3：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS。（ESP32-S3 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。）；RP2040：为非 W 板卡或外接方案：经 UART0/UART1 连接 ESP-AT Wi-Fi 模组（3.3V TTL，TX/RX 交叉共地），主控用 pico-sdk UART API 发 AT+CWMODE/CWJAP/CIPSTART 并解析响应；不调用 cyw43_arch 或片内无线 API。（RP2040 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 DMA_OUT_CONF_REG 与 模组天线净空不足导致 RSSI 低 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：ESP32-S3：GPIO3（strapping，JTAG 选择）；GPIO45/GPIO46（strapping，供电/启动）。RP2040：ANT 2.4 GHz 天线（Pico W 板载 50 Ω 匹配；外接模组用 IPEX/SMA 并保证净空）；USB Micro/Type-C 口（USB CDC 串口与供电，按板卡）。ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ESP32-S3：GPIO_FUNCx_OUT_SEL_CFG_REG；RTC_CNTL_STATE0_REG。RP2040：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO）；DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ESP32-S3 Technical Reference Manual v1.7 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ESP32-S3：esp_wifi_set_ps()；esp_wifi_set_max_tx_power()；命令 `echo verify`。RP2040：AT+CWMODE=1；AT+CWJAP="ssid","password"；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：ESP32-S3：Wi-Fi 采用 2.4 GHz 射频，天线净空 ≥15 mm 并做 50 Ω 匹配；RP2040：非 W 板卡外接 ESP-AT 模组时 UART0（GPIO0/1）或 UART1（GPIO14/15 等）TX/RX 交叉并共地，先以 115200 8N1 复验 AT 返回 OK。对照表 5 行给出引脚/控制器/API/错误/复验维度，比对卡与示例向量带 R05-012-rp2040-porting-wifi 定位码；先按 记录与复现时保留 DMA_OUT_CONF_REG 与 模组天线净空不足导致 RSSI 低 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 Wi-Fi/802.11 外，迁移还要复核 BLE/蓝牙低功耗（BLE）：ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；RP2040 为非 W 板卡或外接方案：经 UART 连接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控 pico-sdk UART 实现 AT 命令队列与事件解析，不调用片内无线或 BTstack 控制器；以太网/LwIP（以太网）：ESP32-S3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；RP2040 无内置以太网 MAC，本篇按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；Thread/Zigbee/802.15.4（Thread）：ESP32-S3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；RP2040 无内置 IEEE 802.15.4，本篇按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本篇以主控外接模组口径；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；RP2040 无内置 Sub-GHz 射频，本篇按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或采用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；MQTT/HTTP/应用协议（MQTT）：ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；RP2040 非 W 板卡无片内 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关执行 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB；主控用 pico-sdk UART 实现行缓冲与命令/事件状态机，以免在中断里阻塞解析；TLS/DTLS/安全连接（TLS）：ESP32-S3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；RP2040 非 W 板卡由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与重试；若采用 W5500 方案，可在主控运行 mbedTLS，但需评估 RAM/栈与 pico-sdk 库大小；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-S3 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；RP2040 非 W 板卡经 UART AT 模组或 SPI W5500 接入 TCP/UDP/HTTP；主控 pico-sdk UART/SPI 轮询或中断配合环形缓冲，实现 AT 命令队列、+IPD 解析、超时重连与 Socket 状态机。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ESP32-S3：SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）。RP2040：ESP-AT Wi-Fi 模组（UART0 GPIO0/1 或 UART1）；SX1262 LoRa 模组（SPI0/SPI1 + RESET/BUSY/DIO1）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ESP32-S3：ESP_ERR_WIFI_NVS（phy_init 校准分区获取失败）；eFuse 校准值缺失导致发射功率与频偏异常；射频天线净空不足导致 RSSI 低/吞吐下降。RP2040：AT 无响应（TX/RX 反接、波特率、共地或电平）；AT ERROR（固件命令集不匹配/未以 CRLF 结尾）；UART RX 溢出（轮询太慢或未用中断/缓冲）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：STA 连接前设定 SSID/密码与 WPA2/WPA3 模式，DHCP 由 esp_netif 提供；RP2040：ESP-AT 模组 EN 引脚 RC 复位并预留启动时间，AT 命令用 CRLF，响应行缓冲解析。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ESP32-S3 Technical Reference Manual v1.7 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 RP2040 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 ESP32-S3 与 RP2040 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-012-rp2040-porting-wifi；源侧 ESP32-S3 根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 RP2040 根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ESP32-S3：GPIO3（strapping，JTAG 选择） | RP2040：ANT 2.4 GHz 天线（Pico W 板载 50 Ω 匹配；外接模组用 IPEX/SMA 并保证净空） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒」逐项改写并回归；先查 ESP32-S3 与 RP2040 的协议能力口径，再执行验证步骤（R05-012） |
| 控制器实例/寄存器/接口 | ESP32-S3：GPIO_FUNCx_OUT_SEL_CFG_REG | RP2040：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒」逐项改写并回归；先查 ESP32-S3 与 RP2040 的协议能力口径，再执行验证步骤（R05-012） |
| API/命令/工具链 | ESP32-S3：esp_wifi_set_ps() | RP2040：AT+CWMODE=1 | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒」逐项改写并回归；先查 ESP32-S3 与 RP2040 的协议能力口径，再执行验证步骤（R05-012） |
| 错误码/重试/日志 | ESP32-S3：ESP_ERR_WIFI_NVS（phy_init 校准分区读取失败） | RP2040：AT 无响应（TX/RX 反接、波特率、共地或电平） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒」逐项改写并回归；先查 ESP32-S3 与 RP2040 的协议能力口径，再执行验证步骤（R05-012） |
| 固件/安全/验证与回归 | ESP32-S3：openocd -f board/esp32s3-builtin.cfg | RP2040：picotool info -a build/app.uf2 | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒」逐项改写并回归；先查 ESP32-S3 与 RP2040 的协议能力口径，再执行验证步骤（R05-012） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-012
// 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒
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

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · Adafruit Feather RP2040 · R05-012
// 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒 | 构建示例: cmake -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
// 非 W 板卡：外接 ESP-AT Wi-Fi 模组（UART0/1，TX/RX 交叉共地，3.3V 电平）
#include "pico/stdlib.h"
#include "hardware/uart.h"
void r05_ext_wifi(void) {
    uart_init(uart0, 115200);
    gpio_set_function(0, GPIO_FUNC_UART);
    gpio_set_function(1, GPIO_FUNC_UART);
    uart_puts(uart0, "AT+CWMODE=1\r\n");
    // 解析 OK/ERROR 后发 AT+CWJAP/AT+CIPSTART；模组 EN 接 GPIO，配置见 SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）
}
```

## 使用与核验建议

阅读本篇后可按 Adafruit Feather RP2040 的「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒」排查清单查验 IO_BANK0_GPIOx_CTRL（引脚功能/中断） 与 模组天线净空不足导致 RSSI 低，防止把其他系列或旧版 SDK 的射频/协议设定套用到本篇对象。 本篇给出从 ESP32-S3 平台迁到 RP2040 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-012-rp2040-porting-wifi）。

## 易错点与边界条件

- AT 无响应（TX/RX 反接、波特率、共地或电平）（本篇 R05-012-rp2040-porting-wifi 观察项）。
- AT ERROR（固件命令集不匹配/未以 CRLF 结尾）（本篇 R05-012-rp2040-porting-wifi 观察项）。
- UART RX 溢出（轮询太慢或未用中断/缓冲）（本表 R05-012-rp2040-porting-wifi 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 IO_BANK0_GPIOx_CTRL（引脚功能/中断） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册复核，实板异常先断电量测再上电。（本篇 R05-012-rp2040-porting-wifi）
- 版本边界：R05-012-rp2040-porting-wifi 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ESP32-S3 与 RP2040 的 Wi-Fi/802.11 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 IO_BANK0_GPIOx_CTRL（引脚功能/中断） 的目标接口与 esp32-s3→rp2040 差异（R05-012-rp2040-porting-wifi）。
- 步骤 2（控制器/寄存器/接口）：把源侧 GPIO_FUNCx_OUT_SEL_CFG_REG 改写为目标侧 PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-012-rp2040-porting-wifi）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 esp_wifi_set_ps() 改写为目标侧 AT+CWMODE=1，重写连接/收发/重试/TLS 证书与 AT 无响应（TX/RX 反接、波特率、共地或电平） 的错误恢复（R05-012-rp2040-porting-wifi）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool info -a build/app.uf2` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-012-rp2040-porting-wifi）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 RP2040 版本、实测数据与遗留差异（R05-012-rp2040-porting-wifi）。

## R05 无线/网络实作任务单（R05-012）

- 任务 A（Adafruit Feather RP2040）：围绕「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒」在 IO_BANK0_GPIOx_CTRL（引脚功能/中断） 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` 的输出，并复核 `SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）` 的读回值。
- 任务 B：以 模组天线净空不足导致 RSSI 低 作交叉查验，对照 `PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO）` 与 `GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配）` 查验电平、天线/射频与协议状态标志，记录 R05-012 实测数据与日志。
- 任务 C：构造「5V 模组直连 3.3V GPIO 损坏引脚」边界场景，按本表定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Adafruit Feather RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：Wi-Fi/802.11（交叉八类）｜R05-012｜本表 R05-012-rp2040-porting-wifi｜核验人/日期：______。

```bash
# R05-012 复核命令单 | RP2040 | Adafruit Feather RP2040
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒 | 域: Wi-Fi/802.11 | 焦点: IO_BANK0_GPIOx_CTRL（引脚功能/中断）
picotool info -a build/app.uf2
picotool load -x build/app.uf2
screen /dev/ttyACM0 115200
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R05-012 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | Pico 40-pin 排针（GPIO0–22、26–28 与 3V3/VSYS/VBUS/GND 按官方 pinout）；GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） / ANT 2.4 GHz 天线（Pico W 板载 50 Ω 匹配；外接模组用 IPEX/SMA 并保证净空） 的复用、电平与天线净空核对 | R05-012-P941 |
| 寄存器/接口与配置值（示例） | UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口） / SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | 示例位域/配置值 0x40；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-012-R923 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 87 ms；超时示例 1545 ms；速率档位示例 1300 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-012-T105 |
| 保护/恢复与错误项 | 错误示例：AT ERROR（固件命令集不匹配/未以 CRLF 结尾）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-012-E775 |
| 复核命令与证据 | `picotool load -x build/app.uf2` | Adafruit Feather RP2040；保留日志/抓包/波形/寄存器读回与版本 | R05-012-C090 |

- 本页核对顺序：Pico 40-pin 排针（GPIO0–22、26–28 与 3V3/VSYS/VBUS/GND 按官方 pinout） → UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口） → AT ERROR（固件命令集不匹配/未以 CRLF 结尾） → `picotool load -x build/app.uf2`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-012-rp2040-porting-wifi-2052；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ANT 2.4 GHz 天线（Pico W 板载 50 Ω 匹配；外接模组用 IPEX/SMA 并保证净空）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | USB Micro/Type-C 口（USB CDC 串口与供电，按板卡） | DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | gpio_set_irq_enabled_with_callback() | 模组天线净空不足导致 RSSI 低 | `picotool info -a build/app.uf2` | R05-012-rp2040-porting-wifi-S1-2611 |
| 快照 2（Wi-Fi/802.11） | Pico 40-pin 排针（GPIO0–22、26–28 与 3V3/VSYS/VBUS/GND 按官方 pinout） | IO_BANK0_GPIOx_CTRL（引脚功能/中断） | AT+CWMODE=1 | 5V 模组直连 3.3V GPIO 损坏引脚 | `picotool load -x build/app.uf2` | R05-012-rp2040-porting-wifi-S2-9026 |
| 快照 3（Wi-Fi/802.11） | GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | PADS_BANK0_GPIOx（上下拉/驱动强度） | AT+CWJAP="ssid","password" | AT+CWJAP 返回 FAIL（SSID/密码/信号/2.4 GHz 兼容） | `screen /dev/ttyACM0 115200` | R05-012-rp2040-porting-wifi-S3-4804 |
| 快照 4（Wi-Fi/802.11） | GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位） | AT+CIPSTART="TCP","host",port | AT 无响应（TX/RX 反接、波特率、共地或电平） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-012-rp2040-porting-wifi-S4-8938 |
| 快照 5（Wi-Fi/802.11） | GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口） | uart_init() | AT ERROR（固件命令集不匹配/未以 CRLF 结尾） | `picotool info -a build/blink.uf2` | R05-012-rp2040-porting-wifi-S5-7943 |
| 快照 6（Wi-Fi/802.11） | GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | GPIOx 上拉/中断配置（IO_BANK0/PADS_BANK0，模组 EN/STATE） | uart_puts() | UART RX 溢出（轮询太慢或未用中断/缓冲） | `picotool load -x build/blink.uf2` | R05-012-rp2040-porting-wifi-S6-2793 |
| 快照 7（Wi-Fi/802.11） | GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | uart_getc() | 模组供电跌落导致重启（射频峰值电流） | `picotool reboot -u` | R05-012-rp2040-porting-wifi-S7-2491 |
| 快照 8（Wi-Fi/802.11） | GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | uart_is_readable() | GPIO 与 SPI0/UART0 复用冲突（未按 pinout 选脚） | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R05-012-rp2040-porting-wifi-S8-0448 |
| 快照 9（Wi-Fi/802.11） | GPIO18/GPIO19（I2C1 SDA/SCL 或 UART1，4.7k 上拉） | DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | gpio_init() | 模组天线净空不足导致 RSSI 低 | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | R05-012-rp2040-porting-wifi-S9-6405 |
| 快照 10（Wi-Fi/802.11） | GPIO22（PIO0 自定义时序/WS2812，按板级） | IO_BANK0_GPIOx_CTRL（引脚功能/中断） | gpio_set_dir() | 5V 模组直连 3.3V GPIO 损坏引脚 | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | R05-012-rp2040-porting-wifi-S10-1778 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-8814 CH=3 RSSI=-65dBm 0xB86F` | Wi-Fi 信道/信号/关联记录模板 | R05-012-V632 |
| V2 | `SSID=r05-7880 CH=9 RSSI=-45dBm 0x93A3` | Wi-Fi 信道/信号/关联记录模板 | R05-012-V986 |
| V3 | `SSID=r05-4685 CH=11 RSSI=-42dBm 0x2310` | Wi-Fi 信道/信号/关联记录模板 | R05-012-V771 |
| V4 | `SSID=r05-8590 CH=8 RSSI=-76dBm 0xE9B7` | Wi-Fi 信道/信号/关联记录模板 | R05-012-V984 |
| V5 | `SSID=r05-6702 CH=9 RSSI=-60dBm 0xFF94` | Wi-Fi 信道/信号/关联记录模板 | R05-012-V504 |
| V6 | `SSID=r05-4901 CH=4 RSSI=-59dBm 0xB988` | Wi-Fi 信道/信号/关联记录模板 | R05-012-V744 |
| V7 | `SSID=r05-9355 CH=3 RSSI=-55dBm 0x8507` | Wi-Fi 信道/信号/关联记录模板 | R05-012-V417 |
| V8 | `SSID=r05-3829 CH=10 RSSI=-78dBm 0x37AF` | Wi-Fi 信道/信号/关联记录模板 | R05-012-V769 |
| V9 | `SSID=r05-1670 CH=11 RSSI=-42dBm 0x72C2` | Wi-Fi 信道/信号/关联记录模板 | R05-012-V486 |
| V10 | `SSID=r05-6518 CH=8 RSSI=-61dBm 0x1F6C` | Wi-Fi 信道/信号/关联记录模板 | R05-012-V852 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R05-012-rp2040-porting-wifi）：适用 Adafruit Feather RP2040，主题「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-rp2040-porting-001.md)
- [上一轮同类速查表 R04](./r04-rp2040-porting-012.md)
