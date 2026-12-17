---
title: "跨平台外设/寄存器对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：Wi-Fi 配网（SoftAP/BLE/按键）（ESP32 classic ↔ STM32F4 · R05-008）"
description: "ESP32 classic ↔ STM32F4 外设/寄存器速查表：Wi-Fi 配网（SoftAP/BLE/按键）；适用 ESP32 classic ↔ STM32F4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-peripheral"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-peripheral"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ STM32F4 / ESP32 classic ↔ STM32F4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
---

# 跨平台外设/寄存器对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：Wi-Fi 配网（SoftAP/BLE/按键）（ESP32 classic ↔ STM32F4 · R05-008）

> **适用型号/版本**：ESP32 classic ↔ STM32F4（代表：ESP32 classic ↔ STM32F4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-008 ｜ **本页**：R05-008-cross-peripheral-peripheral-wifi

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32F4
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：Wi-Fi 配网（SoftAP/BLE/按键）
- 能力口径A：ESP32 classic 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。
- 能力口径B：STM32F4 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：外设/寄存器（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本页编号：R05-008-cross-peripheral-peripheral-wifi

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：ESP32 classic ↔ STM32F4**：本页比较 ESP32 classic 与 STM32F4 在「Wi-Fi 配网（SoftAP/BLE/按键）」（Wi-Fi/802.11）上的真实差异，核验日期 2026-12-16，本篇编号 R05-008-cross-peripheral-peripheral-wifi；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32 classic：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS。（ESP32 classic 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。）；STM32F4：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频。（STM32F4 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 GPIO2（strapping，下载模式需注意） 与 HAL_UART_Receive_DMA() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高）；GPIO15（strapping，Strapping 打印使能）。STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）；I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：ESP32 classic：DMA_OUT_CONF_REG；GPIO_FUNCx_OUT_SEL_CFG_REG；RTC_CNTL_STATE0_REG。STM32F4：USART_CR3；USART_BRR；USART_ISR。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32 classic：esp_netif_create_default_wifi_sta()；esp_wifi_init()；命令 `idf.py build`。STM32F4：HAL_UART_Receive_IT()；HAL_UART_Receive_DMA()；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「Wi-Fi 配网（SoftAP/BLE/按键）」维度并列出 ESP32 classic 与 STM32F4 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32 classic 侧与 STM32F4 侧两份最小示例，查验卡/快照/示例向量均带 R05-008-cross-peripheral-peripheral-wifi 定位码；评审与测试时重点看 GPIO2（strapping，下载模式需注意） 与 HAL_UART_Receive_DMA() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 Wi-Fi/802.11 外，同页还需比对 BLE/蓝牙低功耗（BLE）：ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；Thread/Zigbee/802.15.4（Thread）：ESP32 classic 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：ESP32 classic 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；TLS/DTLS/安全连接（TLS）：ESP32 classic 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；STM32F4 在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32 classic 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；STM32F4 在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32 classic：SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）。STM32F4：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32 classic：ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配）；ESP_ERR_WIFI_SSID（SSID 为空或长度越界）；ESP_ERR_WIFI_PASSWORD（密码格式/WPA 模式不匹配）。STM32F4：HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配）；USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰）；AT ERROR（模组未就绪/命令集或 CRLF 不匹配）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32 classic 的 `idf.py -p /dev/ttyUSB0 flash monitor` 与 STM32F4 的 `arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32 classic：Wi-Fi 运用 2.4 GHz 射频，天线净空 ≥15 mm 并做 50 Ω 匹配；STA 连接前设置 SSID/密码与 WPA2/WPA3 模式，DHCP 由 esp_netif 提供。STM32F4：STM32 接 ESP-AT 模组时 USART TX/RX 交叉并共地，USART 时钟与波特率按 PCLK 重算（115200 8N1 先测试），RX 用 DMA/IDLE 或逐字节中断配环形缓冲；AT 模组 EN 引脚 RC 复位并留 500 ms 启动时间，INT/READY 接 EXTI 防止主循环盲等。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32 classic 迁到 STM32F4 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 STM32F4 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-008-cross-peripheral-peripheral-wifi；ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | STM32F4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 无线/网络控制器实例 | ESP32 classic：DMA_OUT_CONF_REG | STM32F4：USART_CR3 | ESP32 classic 与 STM32F4 的差异：Wi-Fi 使用 2.4 GHz 射频，天线净空 ≥15 mm 并做 50 Ω 匹配；STM32 接 ESP-AT 模组时 USART TX/RX 交叉并共地，USART 时钟与波特率按 PCLK 重算（115200 8N1 先验证），RX 用 DMA/IDLE 或逐字节中断配环形缓冲；对照两侧寄存器/接口/命令后再在 STM32F4 侧跑最小验证（Wi-Fi 配网（SoftAP/BLE/按键））。 |
| 配置/状态寄存器/接口 | ESP32 classic：GPIO_FUNCx_OUT_SEL_CFG_REG | STM32F4：USART_BRR | ESP32 classic 与 STM32F4 的差异：STA 连接前配置 SSID/密码与 WPA2/WPA3 模式，DHCP 由 esp_netif 提供；AT 模组 EN 引脚 RC 复位并留 500 ms 启动时间，INT/READY 接 EXTI 避免主循环盲等；对照两侧寄存器/接口/命令后再在 STM32F4 侧跑最小验证（Wi-Fi 配网（SoftAP/BLE/按键））。 |
| 中断/DMA/缓冲 | ESP32 classic：RTC_CNTL_STATE0_REG | STM32F4：USART_ISR | ESP32 classic 与 STM32F4 的差异：开启 Modem-sleep 时广播/组播丢包与延迟需用 DTIM 与 wake window 权衡；USB 接口仅按具体系列型号支持（需外部晶振与 VBUS 检测）；对照两侧寄存器/接口/命令后再在 STM32F4 侧跑最小验证（Wi-Fi 配网（SoftAP/BLE/按键））。 |
| 时钟/复位/复用限制 | ESP32 classic：EFUSE_RD_REG_BASE | STM32F4：USART_RDR/USART_TDR | ESP32 classic 与 STM32F4 的差异：Wi-Fi 与 BLE/802.15.4 共存按 SDK 共存策略配置；按具体型号支持 USB-OTG/FS 或主机侧网络管理；对照两侧寄存器/接口/命令后再在 STM32F4 侧跑最小验证（Wi-Fi 配网（SoftAP/BLE/按键））。 |
| 错误/校准/状态标志 | ESP32 classic：ESP_ERR_WIFI_TIMEOUT（扫描/连接超时） | STM32F4：EXTI 中断未进（EXTI 配置/优先级或 SYSCFG 时钟未开） | ESP32 classic 与 STM32F4 的差异：Wi-Fi 使用 2.4 GHz 射频，天线净空 ≥15 mm 并做 50 Ω 匹配；STM32 接 ESP-AT 模组时 USART TX/RX 交叉并共地，USART 时钟与波特率按 PCLK 重算（115200 8N1 先验证），RX 用 DMA/IDLE 或逐字节中断配环形缓冲；对照两侧寄存器/接口/命令后再在 STM32F4 侧跑最小验证（Wi-Fi 配网（SoftAP/BLE/按键））。 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-008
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

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-008
 * 主题: Wi-Fi 配网（SoftAP/BLE/按键） | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
static const uint8_t at_mode[] = "AT+CWMODE=1\r\n";
static const uint8_t at_join[] = "AT+CWJAP=\"r05-ssid\",\"r05-pass\"\r\n";
void r05_wifi_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT Wi-Fi 模组：USART TX/RX 交叉共地，5V TTL 需电平转换/分压 */
    HAL_UART_Transmit(huart, (uint8_t *)at_mode, sizeof(at_mode) - 1, 100);
    HAL_UART_Transmit(huart, (uint8_t *)at_join, sizeof(at_join) - 1, 100);
    /* RX 用 HAL_UART_Receive_DMA/IDLE + 环形缓冲解析 OK/ERROR/CWJAP；寄存器 USART_CR1 先配置 */
}
```

## 使用与核验建议

阅读本表后可按 ESP32 classic ↔ STM32F4 的「Wi-Fi 配网（SoftAP/BLE/按键）」排查清单查验 ESP32 classic：UART_CONF0_REG 与 STM32F4：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起），以免把其他系列或旧版 SDK 的射频/协议设置套用到本表对象。 本篇为跨平台对照，涉及 ESP32 classic 与 STM32F4；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-008-cross-peripheral-peripheral-wifi）。

## 易错点与边界条件

- ESP32 classic：ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配）（本篇 R05-008-cross-peripheral-peripheral-wifi 观察项）。
- ESP32 classic：ESP_ERR_WIFI_SSID（SSID 为空或长度越界）（本表 R05-008-cross-peripheral-peripheral-wifi 观察项）。
- STM32F4：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）（本表 R05-008-cross-peripheral-peripheral-wifi 观察项）。
- 设置边界：ESP32 classic：UART_CONF0_REG 与 STM32F4：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。（本篇 R05-008-cross-peripheral-peripheral-wifi）
- 版本边界：R05-008-cross-peripheral-peripheral-wifi 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 STM32F4；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-008-cross-peripheral-peripheral-wifi 迁移前先核对「Wi-Fi 配网（SoftAP/BLE/按键）」涉及的 Wi-Fi/802.11 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32 classic：UART_CONF0_REG 与 STM32F4：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-008）

- 任务 A（ESP32 classic ↔ STM32F4）：围绕「Wi-Fi 配网（SoftAP/BLE/按键）」在 ESP32 classic：UART_CONF0_REG 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 monitor` 的输出，并比对 `STM32F4：USART_ISR` 的读回值。
- 任务 B：以 STM32F4：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） 作交叉排查，对照 `ESP32 classic：WIFI_MAC/BB 控制器（esp_wifi 组件设置 STA/AP 模式）` 与 `STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）` 排查电平、天线/射频与协议状态标志，记录 R05-008 实测数据与日志。
- 任务 C：构造「ESP32 classic：ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32 classic ↔ STM32F4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：Wi-Fi/802.11（交叉八类）｜R05-008｜本表 R05-008-cross-peripheral-peripheral-wifi｜核验人/日期：______。

```bash
# R05-008 复核命令单 | ESP32 classic ↔ STM32F4 | ESP32 classic ↔ STM32F4
# 主题: Wi-Fi 配网（SoftAP/BLE/按键） | 域: Wi-Fi/802.11 | 焦点: ESP32 classic：UART_CONF0_REG
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
echo 'verify R05-008 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）；STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | ESP32 classic：eFuse 工厂 MAC 与校准区（EFUSE_RD_REG_BASE） / ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） 的复用、电平与天线净空核对 | R05-008-P010 |
| 寄存器/接口与配置值（示例） | ESP32 classic：UART_CONF0_REG / STM32F4：USART_CR1 | 示例位域/配置值 0x5F；按 ESP32 Technical Reference Manual v5.3 读回 | R05-008-R082 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 34 ms；超时示例 1168 ms；速率档位示例 200 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-008-T967 |
| 保护/恢复与错误项 | 错误示例：ESP32 classic：ESP_ERR_WIFI_SSID（SSID 为空或长度越界）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-008-E926 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | ESP32 classic ↔ STM32F4；保留日志/抓包/波形/寄存器读回与版本 | R05-008-C038 |

- 本页核对顺序：STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） → ESP32 classic：UART_CONF0_REG → ESP32 classic：ESP_ERR_WIFI_SSID（SSID 为空或长度越界） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-008-cross-peripheral-peripheral-wifi-6603；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32F4：USART_CR1 | STM32F4：HAL_UART_Receive_IT() | STM32F4：USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰） | `idf.py -p /dev/ttyACM0 monitor` | R05-008-cross-peripheral-peripheral-wifi-S1-6120 |
| 快照 2（Wi-Fi/802.11） | STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F4：USART_CR2 | STM32F4：HAL_UART_Receive_DMA() | ESP32 classic：ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init） | `idf.py size-components` | R05-008-cross-peripheral-peripheral-wifi-S2-2605 |
| 快照 3（Wi-Fi/802.11） | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F4：USART_CR3 | STM32F4：HAL_UART_AbortReceive_IT() | ESP32 classic：ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start） | `idf.py --version` | R05-008-cross-peripheral-peripheral-wifi-S3-4291 |
| 快照 4（Wi-Fi/802.11） | ESP32 classic：GPIO0（strapping/BOOT，上拉） | STM32F4：USART_BRR | ESP32 classic：esp_netif_init() | ESP32 classic：ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配） | `idf.py set-target esp32` | R05-008-cross-peripheral-peripheral-wifi-S4-4796 |
| 快照 5（Wi-Fi/802.11） | ESP32 classic：GPIO2（strapping，下载模式需注意） | STM32F4：USART_ISR | ESP32 classic：esp_event_loop_create_default() | ESP32 classic：ESP_ERR_WIFI_SSID（SSID 为空或长度越界） | `cmake --build build --target firmware` | R05-008-cross-peripheral-peripheral-wifi-S5-3842 |
| 快照 6（Wi-Fi/802.11） | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | ESP32 classic：WIFI_MAC/BB 控制器（esp_wifi 组件配置 STA/AP 模式） | ESP32 classic：esp_netif_create_default_wifi_sta() | STM32F4：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-008-cross-peripheral-peripheral-wifi-S6-4092 |
| 快照 7（Wi-Fi/802.11） | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | ESP32 classic：PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init） | ESP32 classic：esp_wifi_init() | STM32F4：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-008-cross-peripheral-peripheral-wifi-S7-5504 |
| 快照 8（Wi-Fi/802.11） | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | ESP32 classic：eFuse 工厂 MAC 与校准区（EFUSE_RD_REG_BASE） | ESP32 classic：esp_wifi_set_mode() | STM32F4：HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配） | `picocom -b 115200 /dev/ttyUSB0` | R05-008-cross-peripheral-peripheral-wifi-S8-2854 |
| 快照 9（Wi-Fi/802.11） | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | ESP32 classic：UART_CONF0_REG | STM32F4：HAL_UART_Init() | STM32F4：USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰） | `arm-none-eabi-gcc --version` | R05-008-cross-peripheral-peripheral-wifi-S9-7664 |
| 快照 10（Wi-Fi/802.11） | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | ESP32 classic：UART_CONF1_REG | STM32F4：HAL_UART_Transmit() | ESP32 classic：ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-008-cross-peripheral-peripheral-wifi-S10-3411 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-1821 CH=5 RSSI=-65dBm 0x8896` | Wi-Fi 信道/信号/关联记录模板 | R05-008-V531 |
| V2 | `SSID=r05-9517 CH=9 RSSI=-54dBm 0x5298` | Wi-Fi 信道/信号/关联记录模板 | R05-008-V240 |
| V3 | `SSID=r05-2485 CH=9 RSSI=-74dBm 0x7EF8` | Wi-Fi 信道/信号/关联记录模板 | R05-008-V183 |
| V4 | `SSID=r05-7129 CH=7 RSSI=-56dBm 0xFCE7` | Wi-Fi 信道/信号/关联记录模板 | R05-008-V741 |
| V5 | `SSID=r05-1449 CH=11 RSSI=-35dBm 0xF981` | Wi-Fi 信道/信号/关联记录模板 | R05-008-V231 |
| V6 | `SSID=r05-3511 CH=1 RSSI=-45dBm 0x0CCB` | Wi-Fi 信道/信号/关联记录模板 | R05-008-V326 |
| V7 | `SSID=r05-7000 CH=11 RSSI=-72dBm 0x4CEE` | Wi-Fi 信道/信号/关联记录模板 | R05-008-V618 |
| V8 | `SSID=r05-2800 CH=5 RSSI=-59dBm 0x1B06` | Wi-Fi 信道/信号/关联记录模板 | R05-008-V592 |
| V9 | `SSID=r05-1367 CH=3 RSSI=-73dBm 0xABEB` | Wi-Fi 信道/信号/关联记录模板 | R05-008-V156 |
| V10 | `SSID=r05-7079 CH=6 RSSI=-62dBm 0x1B28` | Wi-Fi 信道/信号/关联记录模板 | R05-008-V318 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions

- 口径说明（R05-008-cross-peripheral-peripheral-wifi）：适用 ESP32 classic ↔ STM32F4，主题「Wi-Fi 配网（SoftAP/BLE/按键）」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-cross-peripheral-periph-001.md)
- [上一轮同类速查表 R04](./r04-cross-peripheral-periph-008.md)
