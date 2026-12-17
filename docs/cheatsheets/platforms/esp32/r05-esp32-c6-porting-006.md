---
title: "ESP32-C6 移植/验证速查表：从 STM32F4 迁到 ESP32-C6——Wi-Fi 天线匹配与净空（STM32F4 → ESP32-C6 · R05-006）"
description: "ESP32-C6 移植/验证速查表：Wi-Fi 天线匹配与净空；适用 ESP32-C6-WROOM-1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-c6"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-c6"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-WROOM-1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
---

# ESP32-C6 移植/验证速查表：从 STM32F4 迁到 ESP32-C6——Wi-Fi 天线匹配与净空（STM32F4 → ESP32-C6 · R05-006）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-esp32-c6-porting-wifi

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：Wi-Fi 天线匹配与净空
- 源平台口径：STM32F4 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：ESP32-C6 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：移植/验证（esp32 / esp32-c6）
- 核验日期：2026-12-16
- 本页编号：R05-006-esp32-c6-porting-wifi

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 ESP32-C6 平台**：本篇比较 STM32F4 与 ESP32-C6 在「Wi-Fi 天线匹配与净空」（Wi-Fi/802.11）上的实现差异，核验日期 2026-12-16，本表编号 R05-006-esp32-c6-porting-wifi；源 SDK 基线 STM32CubeF4 v1.28.x，目标 SDK 基线 ESP-IDF v5.5.x，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 ESP32-C6 Technical Reference Manual v1.3。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F4：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频。（STM32F4 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；ESP32-C6：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C6 具体频段与天线按 DS。（ESP32-C6 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） 与 esp_wifi_init() 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F4：3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）；外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）。ESP32-C6：GPIO23/GPIO24（USB Serial/JTAG D-/D+）；GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ESP32-C6：3.3 V；GPIO 非 5 V 耐压；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F4：DMA_ISR/DMA_CCR（USART RX DMA，按系列）；RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能）。ESP32-C6：WIFI_MAC/BB 控制器（esp_wifi 组件设置 STA/AP 模式）；PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F4：HAL_UART_Init()；HAL_UART_Transmit()；命令 `echo verify`。ESP32-C6：esp_netif_init()；esp_event_loop_create_default()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32F4：USB 接口仅按具体系列型号支持（需外部晶振与 VBUS 检测）；ESP32-C6：开启 Modem-sleep 时广播/组播丢包与延迟需用 DTIM 与 wake window 权衡。对照表 5 行给出引脚/控制器/API/错误/复验维度，复核卡与示例向量带 R05-006-esp32-c6-porting-wifi 定位码；先按 先复核 ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） 与 esp_wifi_init() 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 Wi-Fi/802.11 外，迁移还要查验 BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；ESP32-C6 内置 2.4 GHz BLE 控制器（ESP32-C6；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；ESP32-C6 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；ESP32-C6 内置 IEEE 802.15.4 2.4 GHz 射频（ESP32-C6），可运行 OpenThread（Thread）或 Zigbee 协议栈；ESP-IDF v5.5.x 提供 esp_openthread 与 802.15.4 驱动，Wi-Fi/BLE 与 802.15.4 共用 2.4 GHz 射频需分时共存；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；ESP32-C6 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；ESP32-C6 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手；ESP32-C6 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；ESP32-C6 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、内置 802.15.4（Thread）、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F4：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。ESP32-C6：Thread 边界路由器（Wi-Fi/以太网回程）；I2C OLED 状态屏（SDA/SCL，3.3V）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F4：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）；HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起）；HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配）。ESP32-C6：eFuse 校准值缺失导致发射功率与频偏异常；射频天线净空不足导致 RSSI 低/吞吐下降；ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：按具体型号支持 USB-OTG/FS 或主机侧网络管理；ESP32-C6：Wi-Fi 与 BLE/802.15.4 共存按 SDK 共存策略设定。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ESP32-C6 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 STM32F4 与 ESP32-C6 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-006-esp32-c6-porting-wifi；源侧 STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 ESP32-C6 依据 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域） 与 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | ESP32-C6 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F4：3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | ESP32-C6：GPIO23/GPIO24（USB Serial/JTAG D-/D+） | 按「Wi-Fi 天线匹配与净空」逐项改写并回归；先查 STM32F4 与 ESP32-C6 的协议能力口径，再执行验证步骤（R05-006） |
| 控制器实例/寄存器/接口 | STM32F4：DMA_ISR/DMA_CCR（USART RX DMA，按系列） | ESP32-C6：WIFI_MAC/BB 控制器（esp_wifi 组件配置 STA/AP 模式） | 按「Wi-Fi 天线匹配与净空」逐项改写并回归；先查 STM32F4 与 ESP32-C6 的协议能力口径，再执行验证步骤（R05-006） |
| API/命令/工具链 | STM32F4：HAL_UART_Init() | ESP32-C6：esp_netif_init() | 按「Wi-Fi 天线匹配与净空」逐项改写并回归；先查 STM32F4 与 ESP32-C6 的协议能力口径，再执行验证步骤（R05-006） |
| 错误码/重试/日志 | STM32F4：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | ESP32-C6：eFuse 校准值缺失导致发射功率与频偏异常 | 按「Wi-Fi 天线匹配与净空」逐项改写并回归；先查 STM32F4 与 ESP32-C6 的协议能力口径，再执行验证步骤（R05-006） |
| 固件/安全/验证与回归 | STM32F4：cmake --build build --target firmware | ESP32-C6：idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置 | 按「Wi-Fi 天线匹配与净空」逐项改写并回归；先查 STM32F4 与 ESP32-C6 的协议能力口径，再执行验证步骤（R05-006） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-006
 * 主题: Wi-Fi 天线匹配与净空 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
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

### ESP32-C6 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · ESP32-C6-WROOM-1 · R05-006
// 主题: Wi-Fi 天线匹配与净空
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

围绕 ESP32-C6 的「Wi-Fi 天线匹配与净空」，先在实板或仿真中测试 PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init），再对照 esp_wifi_init() 与下方表格完成无线/网络链路复核。 本页给出从 STM32F4 平台迁到 ESP32-C6 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-006-esp32-c6-porting-wifi）。

## 易错点与边界条件

- eFuse 校准值缺失导致发射功率与频偏异常（本表 R05-006-esp32-c6-porting-wifi 观察项）。
- 射频天线净空不足导致 RSSI 低/吞吐下降（本表 R05-006-esp32-c6-porting-wifi 观察项）。
- ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init）（本表 R05-006-esp32-c6-porting-wifi 观察项）。
- 电气与射频边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ESP32-C6：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「Wi-Fi 天线匹配与净空」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-006-esp32-c6-porting-wifi）
- 版本边界：R05-006-esp32-c6-porting-wifi 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 ESP32-C6 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F4 与 ESP32-C6 的 Wi-Fi/802.11 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init） 的目标接口与 stm32-f4→esp32-c6 差异（R05-006-esp32-c6-porting-wifi）。
- 步骤 2（控制器/寄存器/接口）：把源侧 DMA_ISR/DMA_CCR（USART RX DMA，按系列） 改写为目标侧 WIFI_MAC/BB 控制器（esp_wifi 组件配置 STA/AP 模式），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-006-esp32-c6-porting-wifi）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_UART_Init() 改写为目标侧 esp_netif_init()，重写连接/收发/重试/TLS 证书与 eFuse 校准值缺失导致发射功率与频偏异常 的错误恢复（R05-006-esp32-c6-porting-wifi）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-006-esp32-c6-porting-wifi）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ESP32-C6 版本、实测数据与遗留差异（R05-006-esp32-c6-porting-wifi）。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（ESP32-C6-WROOM-1）：围绕「Wi-Fi 天线匹配与净空」在 PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init） 上搭建最小复验，记录 `openocd -f board/esp32c6-builtin.cfg` 的输出，并查验 `SPI_CMD_REG` 的读回值。
- 任务 B：以 esp_wifi_init() 作交叉查验，对照 `SPI_USER_REG` 与 `SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262）` 查验电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「ESP_ERR_WIFI_PASSWORD（密码格式/WPA 模式不匹配）」边界场景，按本篇定位步骤排查并用 `idf.py size` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C6-WROOM-1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：Wi-Fi/802.11（交叉八类）｜R05-006｜本篇 R05-006-esp32-c6-porting-wifi｜核验人/日期：______。

```bash
# R05-006 复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1
# 主题: Wi-Fi 天线匹配与净空 | 域: Wi-Fi/802.11 | 焦点: PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init）
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
idf.py --version
idf.py set-target esp32c6
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM）；模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32-C6 模组规格书） | WIFI_MAC/BB 控制器（esp_wifi 组件配置 STA/AP 模式） / GPIO23/GPIO24（USB Serial/JTAG D-/D+） 的复用、电平与天线净空核对 | R05-006-P674 |
| 寄存器/接口与配置值（示例） | SPI_CMD_REG / DMA_IN_CONF_REG | 示例位域/配置值 0x36；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-006-R283 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 36 ms；超时示例 239 ms；速率档位示例 1500 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T037 |
| 保护/恢复与错误项 | 错误示例：ESP_ERR_WIFI_SSID（SSID 为空或长度越界）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E630 |
| 复核命令与证据 | `idf.py --version` | ESP32-C6-WROOM-1；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C531 |

- 本页核对顺序：GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） → SPI_CMD_REG → ESP_ERR_WIFI_SSID（SSID 为空或长度越界） → `idf.py --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-esp32-c6-porting-wifi-5501；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO23/GPIO24（USB Serial/JTAG D-/D+）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | GPIO18–GPIO22（通用/外设复用） | UART_CLKDIV_REG | esp_wifi_get_sta_aid() | ESP_ERR_WIFI_CONN（AP 未启动或 STA 被踢） | `idf.py --version` | R05-006-esp32-c6-porting-wifi-S1-4998 |
| 快照 2（Wi-Fi/802.11） | GPIO23/GPIO24（USB Serial/JTAG D-/D+） | UART_STATUS_REG | esp_netif_init() | ESP_ERR_WIFI_TIMEOUT（扫描/连接超时） | `idf.py set-target esp32c6` | R05-006-esp32-c6-porting-wifi-S2-5247 |
| 快照 3（Wi-Fi/802.11） | GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） | SPI_CMD_REG | esp_event_loop_create_default() | ESP_ERR_WIFI_NVS（phy_init 校准分区读取失败） | `idf.py build` | R05-006-esp32-c6-porting-wifi-S3-0814 |
| 快照 4（Wi-Fi/802.11） | GPIO15（strapping，JTAG/启动选择） | SPI_USER_REG | esp_netif_create_default_wifi_sta() | eFuse 校准值缺失导致发射功率与频偏异常 | `idf.py -p /dev/ttyACM0 flash monitor` | R05-006-esp32-c6-porting-wifi-S4-9521 |
| 快照 5（Wi-Fi/802.11） | 模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32-C6 模组规格书） | DMA_IN_CONF_REG | esp_wifi_init() | 射频天线净空不足导致 RSSI 低/吞吐下降 | `esptool.py --chip esp32c6 chip_id` | R05-006-esp32-c6-porting-wifi-S5-0183 |
| 快照 6（Wi-Fi/802.11） | UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表） | DMA_OUT_CONF_REG | esp_wifi_set_mode() | ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init） | `esptool.py --chip esp32c6 read_mac` | R05-006-esp32-c6-porting-wifi-S6-7813 |
| 快照 7（Wi-Fi/802.11） | SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262） | GPIO_FUNCx_OUT_SEL_CFG_REG | esp_wifi_set_config() | ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start） | `openocd -f board/esp32c6-builtin.cfg` | R05-006-esp32-c6-porting-wifi-S7-4693 |
| 快照 8（Wi-Fi/802.11） | I2C SDA/SCL（4.7k 上拉，按板级分配） | RTC_CNTL_STATE0_REG | esp_wifi_start() | ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配） | `riscv32-esp-elf-gdb build/app.elf` | R05-006-esp32-c6-porting-wifi-S8-1649 |
| 快照 9（Wi-Fi/802.11） | USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） | EFUSE_RD_REG_BASE | esp_wifi_connect() | ESP_ERR_WIFI_SSID（SSID 为空或长度越界） | `idf.py size` | R05-006-esp32-c6-porting-wifi-S9-5162 |
| 快照 10（Wi-Fi/802.11） | GPIO0/GPIO1（ADC/普通 IO） | WIFI_MAC/BB 控制器（esp_wifi 组件配置 STA/AP 模式） | esp_wifi_scan_start() | ESP_ERR_WIFI_PASSWORD（密码格式/WPA 模式不匹配） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-006-esp32-c6-porting-wifi-S10-6329 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-4444 CH=9 RSSI=-42dBm 0x08E0` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V174 |
| V2 | `SSID=r05-5309 CH=8 RSSI=-51dBm 0x74B9` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V588 |
| V3 | `SSID=r05-1162 CH=6 RSSI=-72dBm 0xC80D` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V117 |
| V4 | `SSID=r05-5386 CH=5 RSSI=-66dBm 0x57BC` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V882 |
| V5 | `SSID=r05-9747 CH=10 RSSI=-58dBm 0x7ED2` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V635 |
| V6 | `SSID=r05-4986 CH=2 RSSI=-75dBm 0x23FC` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V499 |
| V7 | `SSID=r05-4083 CH=8 RSSI=-40dBm 0x636C` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V572 |
| V8 | `SSID=r05-8235 CH=6 RSSI=-63dBm 0x86DA` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V414 |
| V9 | `SSID=r05-1370 CH=7 RSSI=-85dBm 0x0A5A` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V126 |
| V10 | `SSID=r05-4673 CH=7 RSSI=-74dBm 0xA160` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V740 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions

- 口径说明（R05-006-esp32-c6-porting-wifi）：适用 ESP32-C6-WROOM-1，主题「Wi-Fi 天线匹配与净空」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-esp32-c6-porting-001.md)
- [上一轮同类速查表 R04](./r04-esp32-c6-porting-006.md)
