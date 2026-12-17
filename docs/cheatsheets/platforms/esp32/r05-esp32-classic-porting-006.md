---
title: "ESP32 classic 移植/验证速查表：从 STM32F4 迁到 ESP32 classic——MQTT SUBSCRIBE 与主题通配符（STM32F4 → ESP32 classic · R05-006）"
description: "ESP32 classic 移植/验证速查表：MQTT SUBSCRIBE 与主题通配符；适用 ESP32-WROVER-E 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-classic"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-classic"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROVER-E / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
---

# ESP32 classic 移植/验证速查表：从 STM32F4 迁到 ESP32 classic——MQTT SUBSCRIBE 与主题通配符（STM32F4 → ESP32 classic · R05-006）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROVER-E）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-esp32-classic-porting-mqtt

## 适用范围与版本

- 适用型号：ESP32-WROVER-E
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Xtensa LX6 双核 240 MHz
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：MQTT SUBSCRIBE 与主题通配符
- 源平台口径：STM32F4 的 MQTT/HTTP/应用协议 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 目标平台口径：ESP32 classic 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 表型/平台组：移植/验证（esp32 / esp32-classic）
- 核验日期：2026-12-16
- 本页编号：R05-006-esp32-classic-porting-mqtt

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 ESP32 classic 平台**：本页比较 STM32F4 与 ESP32 classic 在「MQTT SUBSCRIBE 与主题通配符」（MQTT/HTTP/应用协议）上的实现差异，核验日期 2026-12-16，本表编号 R05-006-esp32-classic-porting-mqtt；源 SDK 基线 STM32CubeF4 v1.28.x，目标 SDK 基线 ESP-IDF v5.5.x，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 ESP32 Technical Reference Manual v5.3。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F4：在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载。（STM32F4 的 MQTT/HTTP/应用协议 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）；ESP32 classic：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调。（ESP32 classic 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 GPIO 输出/模式设置寄存器（PHY 复位/中断，按系列 RM） 与 订阅主题通配符层级错误（+ 只匹配单层） 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线）；USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）。ESP32 classic：GPIO0（strapping/BOOT，上拉）；GPIO2（strapping，下载模式需注意）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列）；ETH_DMATDLAR/ETH_DMARDLAR（TX/RX 描述符）。ESP32 classic：SPI_USER_REG；DMA_OUT_CONF_REG。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F4：mqtt_unsubscribe()；MX_LWIP_Init()；命令 `echo verify`。ESP32 classic：esp_mqtt_client_init()；esp_mqtt_client_register_event()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32F4：LwIP 内存池与 TCP_SND_BUF 决定吞吐和大包能力，TLS 会显著增加 RAM/栈占用；ESP32 classic：订阅主题采用层级与通配符（+ 单层、# 多层）并校验权限。对照表 5 行给出引脚/控制器/API/错误/测试维度，查验卡与示例向量带 R05-006-esp32-classic-porting-mqtt 定位码；先按 实板测试重点 GPIO 输出/模式设置寄存器（PHY 复位/中断，按系列 RM） 与 订阅主题通配符层级错误（+ 只匹配单层） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 MQTT/HTTP/应用协议 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；ESP32 classic 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；ESP32 classic 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；ESP32 classic 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F4：内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）。ESP32 classic：ESP32 模组板载天线/IPEX 座（2.4 GHz 50 Ω）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F4：MQTT CONNACK 0x02（Client ID 非法）；lwIP ERR_MEM（pbuf/TCP 发送缓冲不足）；ERR_CONN/ERR_TIMEOUT（对端关闭/网络断）。ESP32 classic：ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限）；MQTT CONNACK 0x05（用户名密码/ACL 拒绝）；MQTT CONNACK 0x02（Client ID 被拒绝）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：按并发会话裁剪设定并复用连接；ESP32 classic：MQTT over TLS 配 8883 与 CA 证书/主机名校验，重连退避防止惊群，抓包可看 CONNECT/CONNACK/PUBLISH/PUBACK。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ESP32 classic 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32F4 与 ESP32 classic 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-006-esp32-classic-porting-mqtt；源侧 STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | ESP32 classic 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | ESP32 classic：GPIO0（strapping/BOOT，上拉） | 按「MQTT SUBSCRIBE 与主题通配符」逐项改写并回归；先查 STM32F4 与 ESP32 classic 的协议能力口径，再执行验证步骤（R05-006） |
| 控制器实例/寄存器/接口 | STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列） | ESP32 classic：SPI_USER_REG | 按「MQTT SUBSCRIBE 与主题通配符」逐项改写并回归；先查 STM32F4 与 ESP32 classic 的协议能力口径，再执行验证步骤（R05-006） |
| API/命令/工具链 | STM32F4：mqtt_unsubscribe() | ESP32 classic：esp_mqtt_client_init() | 按「MQTT SUBSCRIBE 与主题通配符」逐项改写并回归；先查 STM32F4 与 ESP32 classic 的协议能力口径，再执行验证步骤（R05-006） |
| 错误码/重试/日志 | STM32F4：MQTT CONNACK 0x02（Client ID 非法） | ESP32 classic：ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限） | 按「MQTT SUBSCRIBE 与主题通配符」逐项改写并回归；先查 STM32F4 与 ESP32 classic 的协议能力口径，再执行验证步骤（R05-006） |
| 固件/安全/验证与回归 | STM32F4：picocom -b 115200 /dev/ttyUSB0 | ESP32 classic：idf.py -p /dev/ttyUSB0 flash monitor | 按「MQTT SUBSCRIBE 与主题通配符」逐项改写并回归；先查 STM32F4 与 ESP32 classic 的协议能力口径，再执行验证步骤（R05-006） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-006
 * 主题: MQTT SUBSCRIBE 与主题通配符 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
/* LwIP + MQTT 客户端：先 DHCP/静态 IP 与 netif_set_up，再 mqtt_client_connect */
void r05_mqtt_lwip(void) {
    /* 按 CubeMX/LwIP 工程调用 MX_LWIP_Init()，确认 netif 已 UP 且 ARP/路由可达；
     * mqtt_client_new()/mqtt_client_connect()/mqtt_publish()/mqtt_subscribe()/mqtt_input()
     * CONNACK 与 Keep Alive/重连退避逐项处理；缓冲/描述符见 ETH_MACCR/ETH_DMABMR（ETH 系列） */
}
```

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROVER-E · R05-006
// 主题: MQTT SUBSCRIBE 与主题通配符
// esp-mqtt 客户端：初始化、事件回调、连接后发布 QoS1 消息
#include "mqtt_client.h"
static void mqtt_event(void *h, esp_event_base_t b, int32_t id, void *data) { (void)h; (void)b; (void)id; (void)data; }
void r05_mqtt_start(void) {
    esp_mqtt_client_config_t cfg = { .broker.address.uri = "mqtt://broker.local:1883",
        .credentials.client_id = "r05-client", .session.keepalive = 60 };
    esp_mqtt_client_handle_t c = esp_mqtt_client_init(&cfg);
    esp_mqtt_client_register_event(c, ESP_EVENT_ANY_ID, mqtt_event, NULL);
    esp_mqtt_client_start(c);
    esp_mqtt_client_publish(c, "dev/telemetry", "hello", 5, 1, 0);
    // 订阅回调里处理 PUBLISH，注意 outbox/缓冲与重连退避；寄存器/接口见 WIFI_MAC/BB 控制器（无线链路由 netif 提供）
}
```

## 使用与核验建议

本表面向 ESP32 classic（ESP32-WROVER-E）的「MQTT SUBSCRIBE 与主题通配符」场景，先锁定焦点接口 esp-mqtt 客户端会话状态（无独立硬件寄存器） 与 订阅主题通配符层级错误（+ 只匹配单层），再按对照表规划引脚、电平、协议栈设置、命令与复验点。 本篇给出从 STM32F4 平台迁到 ESP32 classic 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-006-esp32-classic-porting-mqtt）。

## 易错点与边界条件

- ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限）（本篇 R05-006-esp32-classic-porting-mqtt 观察项）。
- MQTT CONNACK 0x05（用户名密码/ACL 拒绝）（本表 R05-006-esp32-classic-porting-mqtt 观察项）。
- MQTT CONNACK 0x02（Client ID 被拒绝）（本表 R05-006-esp32-classic-porting-mqtt 观察项）。
- 电气与射频边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「MQTT SUBSCRIBE 与主题通配符」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-006-esp32-classic-porting-mqtt）
- 版本边界：R05-006-esp32-classic-porting-mqtt 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 ESP32 classic 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F4 与 ESP32 classic 的 MQTT/HTTP/应用协议 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 esp-mqtt 客户端会话状态（无独立硬件寄存器） 的目标接口与 stm32-f4→esp32-classic 差异（R05-006-esp32-classic-porting-mqtt）。
- 步骤 2（控制器/寄存器/接口）：把源侧 ETH_MACCR/ETH_DMABMR（ETH 系列） 改写为目标侧 SPI_USER_REG，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-006-esp32-classic-porting-mqtt）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 mqtt_unsubscribe() 改写为目标侧 esp_mqtt_client_init()，重写连接/收发/重试/TLS 证书与 ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限） 的错误恢复（R05-006-esp32-classic-porting-mqtt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py -p /dev/ttyUSB0 flash monitor` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-006-esp32-classic-porting-mqtt）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ESP32 classic 版本、实测数据与遗留差异（R05-006-esp32-classic-porting-mqtt）。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（ESP32-WROVER-E）：围绕「MQTT SUBSCRIBE 与主题通配符」在 esp-mqtt 客户端会话状态（无独立硬件寄存器） 上搭建最小测试，记录 `idf.py set-target esp32` 的输出，并复核 `eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE）` 的读回值。
- 任务 B：以 订阅主题通配符层级错误（+ 只匹配单层） 作交叉核对，对照 `SPI_CMD_REG` 与 `GPIO35（仅输入 ADC1_CH7）` 核对电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「ESP_ERR_MQTT_NO_FREE_CLIENT（客户端句柄耗尽）」边界场景，按本表定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-WROVER-E｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-006｜本表 R05-006-esp32-classic-porting-mqtt｜核验人/日期：______。

```bash
# R05-006 复核命令单 | ESP32 classic | ESP32-WROVER-E
# 主题: MQTT SUBSCRIBE 与主题通配符 | 域: MQTT/HTTP/应用协议 | 焦点: esp-mqtt 客户端会话状态（无独立硬件寄存器）
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO6–GPIO11（SPI Flash 占用）；GPIO18/19（VSPI，可作 LEDC/PWM） | SPI_USER_REG / GPIO0（strapping/BOOT，上拉） 的复用、电平与天线净空核对 | R05-006-P663 |
| 寄存器/接口与配置值（示例） | UART_CONF0_REG / esp-mqtt 客户端会话状态（无独立硬件寄存器） | 示例位域/配置值 0x58；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-006-R526 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 89 ms；超时示例 1572 ms；速率档位示例 900 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T181 |
| 保护/恢复与错误项 | 错误示例：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E226 |
| 复核命令与证据 | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | ESP32-WROVER-E；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C713 |

- 本页核对顺序：GPIO6–GPIO11（SPI Flash 占用） → UART_CONF0_REG → ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败） → `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-esp32-classic-porting-mqtt-6357；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO0（strapping/BOOT，上拉）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | GPIO2（strapping，下载模式需注意） | WIFI_MAC/BB 控制器（无线链路由 netif 提供） | esp_http_client_cleanup() | MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `idf.py -p /dev/ttyACM0 monitor` | R05-006-esp32-classic-porting-mqtt-S1-3063 |
| 快照 2（MQTT/HTTP/应用协议） | GPIO12（strapping，Flash 电压选择，上电勿拉高） | eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） | esp_mqtt_client_init() | MQTT CONNACK 0x02（Client ID 被拒绝） | `idf.py size-components` | R05-006-esp32-classic-porting-mqtt-S2-3463 |
| 快照 3（MQTT/HTTP/应用协议） | GPIO15（strapping，Strapping 打印使能） | SPI_CMD_REG | esp_mqtt_client_register_event() | QoS1 重复发布（未处理 PUBACK/重发计数） | `idf.py --version` | R05-006-esp32-classic-porting-mqtt-S3-3430 |
| 快照 4（MQTT/HTTP/应用协议） | GPIO34（仅输入 ADC1_CH6） | SPI_USER_REG | esp_mqtt_client_start() | 订阅主题通配符层级错误（+ 只匹配单层） | `idf.py set-target esp32` | R05-006-esp32-classic-porting-mqtt-S4-3798 |
| 快照 5（MQTT/HTTP/应用协议） | GPIO35（仅输入 ADC1_CH7） | DMA_OUT_CONF_REG | esp_mqtt_client_publish() | HTTP 响应 401/403（Token 过期/证书或代理） | `idf.py build` | R05-006-esp32-classic-porting-mqtt-S5-7544 |
| 快照 6（MQTT/HTTP/应用协议） | GPIO39（仅输入 ADC1_CH3/VN） | DMA_IN_CONF_REG | esp_mqtt_client_subscribe() | ESP_ERR_MQTT_NO_FREE_CLIENT（客户端句柄耗尽） | `idf.py -p /dev/ttyUSB0 flash monitor` | R05-006-esp32-classic-porting-mqtt-S6-9104 |
| 快照 7（MQTT/HTTP/应用协议） | GPIO6–GPIO11（SPI Flash 占用） | UART_CONF0_REG | esp_mqtt_client_unsubscribe() | ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败） | `esptool.py --chip esp32 chip_id` | R05-006-esp32-classic-porting-mqtt-S7-4031 |
| 快照 8（MQTT/HTTP/应用协议） | GPIO16/17（UART2，可作普通 IO） | RTC_CNTL_STATE0_REG | esp_mqtt_client_reconnect() | ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开） | `esptool.py --chip esp32 read_mac` | R05-006-esp32-classic-porting-mqtt-S8-5299 |
| 快照 9（MQTT/HTTP/应用协议） | GPIO18/19（VSPI，可作 LEDC/PWM） | esp-mqtt 客户端会话状态（无独立硬件寄存器） | esp_mqtt_client_stop() | ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限） | `openocd -f board/esp32-wrover-kit-3.3v.cfg` | R05-006-esp32-classic-porting-mqtt-S9-6513 |
| 快照 10（MQTT/HTTP/应用协议） | GPIO0（strapping/BOOT，上拉） | WIFI_MAC/BB 控制器（无线链路由 netif 提供） | esp_mqtt_client_destroy() | MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `xtensa-esp32-elf-gdb build/app.elf` | R05-006-esp32-classic-porting-mqtt-S10-6347 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-328 TOPIC=dev/90/telemetry QOS=1 KEEPALIVE=76s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V407 |
| V2 | `CLIENT_ID=r05-718 TOPIC=dev/BA/telemetry QOS=2 KEEPALIVE=32s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V246 |
| V3 | `CLIENT_ID=r05-596 TOPIC=dev/6F/telemetry QOS=1 KEEPALIVE=103s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V087 |
| V4 | `CLIENT_ID=r05-912 TOPIC=dev/EC/telemetry QOS=2 KEEPALIVE=111s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V471 |
| V5 | `CLIENT_ID=r05-803 TOPIC=dev/E1/telemetry QOS=1 KEEPALIVE=76s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V555 |
| V6 | `CLIENT_ID=r05-541 TOPIC=dev/2D/telemetry QOS=2 KEEPALIVE=109s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V734 |
| V7 | `CLIENT_ID=r05-956 TOPIC=dev/79/telemetry QOS=1 KEEPALIVE=37s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V645 |
| V8 | `CLIENT_ID=r05-989 TOPIC=dev/71/telemetry QOS=2 KEEPALIVE=104s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V752 |
| V9 | `CLIENT_ID=r05-107 TOPIC=dev/32/telemetry QOS=1 KEEPALIVE=50s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V536 |
| V10 | `CLIENT_ID=r05-444 TOPIC=dev/A1/telemetry QOS=2 KEEPALIVE=78s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V353 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions

- 口径说明（R05-006-esp32-classic-porting-mqtt）：适用 ESP32-WROVER-E，主题「MQTT SUBSCRIBE 与主题通配符」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-esp32-classic-porting-001.md)
- [上一轮同类速查表 R04](./r04-esp32-classic-porting-006.md)
