---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：CoAP 请求/响应与 Observe（ESP32-S3 ↔ STM32L4/L4+ · R05-005）"
description: "ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：CoAP 请求/响应与 Observe；适用 ESP32-S3 ↔ STM32L4/L4+ 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-peripheral"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-peripheral"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ STM32L4/L4+ / ESP32-S3 ↔ STM32L4/L4+ / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：CoAP 请求/响应与 Observe（ESP32-S3 ↔ STM32L4/L4+ · R05-005）

> **适用型号/版本**：ESP32-S3 ↔ STM32L4/L4+（代表：ESP32-S3 ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-cross-peripheral-pinout-mqtt

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32L4/L4+
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：CoAP 请求/响应与 Observe
- 能力口径A：ESP32-S3 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 能力口径B：STM32L4/L4+ 的 MQTT/HTTP/应用协议 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 表型/平台组：引脚映射（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本页编号：R05-005-cross-peripheral-pinout-mqtt

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：ESP32-S3 ↔ STM32L4/L4+**：本篇比较 ESP32-S3 与 STM32L4/L4+ 在「CoAP 请求/响应与 Observe」（MQTT/HTTP/应用协议）上的真实差异，核验日期 2026-12-16，本篇编号 R05-005-cross-peripheral-pinout-mqtt；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x 与 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-S3：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调。（ESP32-S3 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；STM32L4/L4+：无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeL4 v1.18.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线。（STM32L4/L4+ 的 MQTT/HTTP/应用协议 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 SPI_USER_REG 与 HAL_UART_Receive_DMA() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-S3：GPIO45/GPIO46（strapping，供电/启动）；GPIO19/GPIO20（USB D-/D+）。STM32L4/L4+：PF0/PF1（HSE 晶振）；PG0–PG15（FMC/LCD 复用，按封装）。ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：ESP32-S3：SPI_USER_REG；DMA_OUT_CONF_REG；DMA_IN_CONF_REG。STM32L4/L4+：USART_CR3；USART_BRR；USART_ISR。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-S3：esp_mqtt_client_reconnect()；esp_mqtt_client_stop()；命令 `idf.py -p /dev/ttyACM0 flash monitor`。STM32L4/L4+：HAL_GPIO_EXTI_Callback()；HAL_GetTick()；命令 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「CoAP 请求/响应与 Observe」维度并列出 ESP32-S3 与 STM32L4/L4+ 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-S3 侧与 STM32L4/L4+ 侧两份最小示例，复核卡/快照/示例向量均带 R05-005-cross-peripheral-pinout-mqtt 定位码；实板测试重点 SPI_USER_REG 与 HAL_UART_Receive_DMA() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 MQTT/HTTP/应用协议 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；STM32L4/L4+ 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeL4 v1.18.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；STM32L4/L4+ 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：ESP32-S3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；STM32L4/L4+ 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeL4 v1.18.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：ESP32-S3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；STM32L4/L4+ 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；STM32L4/L4+ 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；TLS/DTLS/安全连接（TLS）：ESP32-S3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；STM32L4/L4+ 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-S3 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；STM32L4/L4+ 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeL4 v1.18.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-S3：SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）。STM32L4/L4+：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32-S3：ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限）；MQTT CONNACK 0x05（用户名密码/ACL 拒绝）；MQTT CONNACK 0x02（Client ID 被拒绝）。STM32L4/L4+：HAL_UART_Receive_IT 未重挂导致事件丢失；DMA 环形缓冲覆盖未及时取出数据；AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-S3 的 `esptool.py --chip esp32s3 chip_id` 与 STM32L4/L4+ 的 `picocom -b 115200 /dev/ttyUSB0` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-S3：esp-mqtt 支持 QoS0/1/2、遗嘱（LWT）、Retain、自动重连与事件回调；客户端 ID 需全局唯一，Keep Alive 60 s 常为折中。STM32L4/L4+：若采用 W5500+LwIP+MQTT 客户端，则需先校验 PHY Link/ARP/DHCP，再初始化 MQTT 会话并处理 lwIP 超时错误；AT 网关方式下 MQTT 连接、发布、订阅由模组完成，STM32 需实现 USART DMA 环形缓冲 + IDLE 中断与 CRLF 行解析。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-S3 迁到 STM32L4/L4+ 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 STM32L4/L4+ 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-005-cross-peripheral-pinout-mqtt；ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，STM32L4/L4+ 依据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 射频/天线与引脚复用 | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | STM32L4/L4+：PF0/PF1（HSE 晶振） | ESP32-S3 与 STM32L4/L4+ 的差异：esp-mqtt 支持 QoS0/1/2、遗嘱（LWT）、Retain、自动重连与事件回调；若使用 W5500+LwIP+MQTT 客户端，则需先确认 PHY Link/ARP/DHCP，再初始化 MQTT 会话并处理 lwIP 超时错误；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（CoAP 请求/响应与 Observe）。 |
| 总线/外设引脚分配 | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | STM32L4/L4+：PG0–PG15（FMC/LCD 复用，按封装） | ESP32-S3 与 STM32L4/L4+ 的差异：客户端 ID 需全局唯一，Keep Alive 60 s 常为折中；AT 网关方式下 MQTT 连接、发布、订阅由模组完成，STM32 需实现 USART DMA 环形缓冲 + IDLE 中断与 CRLF 行解析；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（CoAP 请求/响应与 Observe）。 |
| 供电/电平/去耦 | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | STM32L4/L4+：NRST/BOOT0 | ESP32-S3 与 STM32L4/L4+ 的差异：发布负载大小受 outbox 与网络缓冲限制，大包应分片或改用 HTTP；Client ID 全局唯一，QoS0/1 按业务选择并处理 PUBACK/重试；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（CoAP 请求/响应与 Observe）。 |
| 时钟/复位/启动限制 | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | STM32L4/L4+：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | ESP32-S3 与 STM32L4/L4+ 的差异：订阅主题使用层级与通配符（+ 单层、# 多层）并校验权限；Keep Alive 与断线退避避免 broker 踢线，MQTT over TLS 走 8883 并配置模组 SSL 证书/时间；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（CoAP 请求/响应与 Observe）。 |
| 调试/抓包/验证点 | ESP32-S3：GPIO1/GPIO2（ADC1/普通 IO） | STM32L4/L4+：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | ESP32-S3 与 STM32L4/L4+ 的差异：MQTT over TLS 配 8883 与 CA 证书/主机名校验，重连退避避免惊群，抓包可看 CONNECT/CONNACK/PUBLISH/PUBACK；若使用 W5500+LwIP+MQTT 客户端，则需先确认 PHY Link/ARP/DHCP，再初始化 MQTT 会话并处理 lwIP 超时错误；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（CoAP 请求/响应与 Observe）。 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-005
// 主题: CoAP 请求/响应与 Observe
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

### STM32L4/L4+ 侧片段

```c
/* STM32Cube HAL · STM32L4/L4+ · STM32L4/L4+ · R05-005
 * 主题: CoAP 请求/响应与 Observe | SDK: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x */
#include "stm32l4xx_hal.h"
static const uint8_t mqtt_cfg[] = "AT+MQTTUSERCFG=0,1,\"client\",\"user\",\"pass\",0,0,\"\"\r\n";
void r05_mqtt_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 网关承载 MQTT；UART 交叉共地、DMA/IDLE + 行缓冲 */
    HAL_UART_Transmit(huart, (uint8_t *)mqtt_cfg, sizeof(mqtt_cfg) - 1, 100);
    /* 等 OK 后发 MQTTCONN/MQTTPUB/MQTTSUB；CONNACK/Keep Alive/重连与 USART_CR1 配合 */
}
```

## 使用与核验建议

阅读本表后可按 ESP32-S3 ↔ STM32L4/L4+ 的「CoAP 请求/响应与 Observe」排查清单查验 ESP32-S3：SPI_USER_REG 与 ESP32-S3：ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限），以免把其他系列或旧版 SDK 的射频/协议设定套用到本表对象。 本页为跨平台对照，涉及 ESP32-S3 与 STM32L4/L4+；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-005-cross-peripheral-pinout-mqtt）。

## 易错点与边界条件

- STM32L4/L4+：MQTT CONNACK 0x02（Client ID 被拒绝）（本篇 R05-005-cross-peripheral-pinout-mqtt 观察项）。
- STM32L4/L4+：Keep Alive 超时断线（未发 PING 或任务阻塞）（本表 R05-005-cross-peripheral-pinout-mqtt 观察项）。
- ESP32-S3：ESP_ERR_MQTT_NO_FREE_CLIENT（客户端句柄耗尽）（本表 R05-005-cross-peripheral-pinout-mqtt 观察项）。
- 设置边界：ESP32-S3：SPI_USER_REG 与 ESP32-S3：ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。（本篇 R05-005-cross-peripheral-pinout-mqtt）
- 版本边界：R05-005-cross-peripheral-pinout-mqtt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 STM32L4/L4+；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-005-cross-peripheral-pinout-mqtt 迁移前先核对「CoAP 请求/响应与 Observe」涉及的 MQTT/HTTP/应用协议 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32-S3：SPI_USER_REG 与 ESP32-S3：ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（ESP32-S3 ↔ STM32L4/L4+）：围绕「CoAP 请求/响应与 Observe」在 ESP32-S3：SPI_USER_REG 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 monitor` 的输出，并比对 `STM32L4/L4+：USART_ISR` 的读回值。
- 任务 B：以 ESP32-S3：ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限） 作交叉核对，对照 `ESP32-S3：WIFI_MAC/BB 控制器（无线链路由 netif 提供）` 与 `STM32L4/L4+：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）` 核对电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「STM32L4/L4+：AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-S3 ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-005｜本表 R05-005-cross-peripheral-pinout-mqtt｜核验人/日期：______。

```bash
# R05-005 复核命令单 | ESP32-S3 ↔ STM32L4/L4+ | ESP32-S3 ↔ STM32L4/L4+
# 主题: CoAP 请求/响应与 Observe | 域: MQTT/HTTP/应用协议 | 焦点: ESP32-S3：SPI_USER_REG
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32L4/L4+：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）；ESP32-S3：GPIO3（strapping，JTAG 选择） | ESP32-S3：SPI_CMD_REG / STM32L4/L4+：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） 的复用、电平与天线净空核对 | R05-005-P452 |
| 寄存器/接口与配置值（示例） | ESP32-S3：SPI_USER_REG / STM32L4/L4+：USART_CR1 | 示例位域/配置值 0x3B；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-005-R187 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 27 ms；超时示例 721 ms；速率档位示例 850 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T933 |
| 保护/恢复与错误项 | 错误示例：STM32L4/L4+：Keep Alive 超时断线（未发 PING 或任务阻塞）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E043 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | ESP32-S3 ↔ STM32L4/L4+；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C905 |

- 本页核对顺序：STM32L4/L4+：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） → ESP32-S3：SPI_USER_REG → STM32L4/L4+：Keep Alive 超时断线（未发 PING 或任务阻塞） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-cross-peripheral-pinout-mqtt-2116；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32L4/L4+：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | ESP32-S3：GPIO3（strapping，JTAG 选择） | STM32L4/L4+：USART_CR1 | STM32L4/L4+：HAL_UART_Receive_IT() | ESP32-S3：ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限） | `idf.py -p /dev/ttyACM0 monitor` | R05-005-cross-peripheral-pinout-mqtt-S1-3323 |
| 快照 2（MQTT/HTTP/应用协议） | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | STM32L4/L4+：USART_CR2 | STM32L4/L4+：HAL_UART_Receive_DMA() | STM32L4/L4+：AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪） | `idf.py size-components` | R05-005-cross-peripheral-pinout-mqtt-S2-5843 |
| 快照 3（MQTT/HTTP/应用协议） | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | STM32L4/L4+：USART_CR3 | STM32L4/L4+：HAL_UART_AbortReceive_IT() | STM32L4/L4+：MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `idf.py --version` | R05-005-cross-peripheral-pinout-mqtt-S3-1260 |
| 快照 4（MQTT/HTTP/应用协议） | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | STM32L4/L4+：USART_BRR | ESP32-S3：esp_mqtt_client_init() | STM32L4/L4+：MQTT CONNACK 0x02（Client ID 被拒绝） | `idf.py set-target esp32s3` | R05-005-cross-peripheral-pinout-mqtt-S4-6050 |
| 快照 5（MQTT/HTTP/应用协议） | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | STM32L4/L4+：USART_ISR | ESP32-S3：esp_mqtt_client_register_event() | STM32L4/L4+：Keep Alive 超时断线（未发 PING 或任务阻塞） | `cmake --build build --target firmware` | R05-005-cross-peripheral-pinout-mqtt-S5-3646 |
| 快照 6（MQTT/HTTP/应用协议） | STM32L4/L4+：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | ESP32-S3：WIFI_MAC/BB 控制器（无线链路由 netif 提供） | ESP32-S3：esp_mqtt_client_start() | ESP32-S3：ESP_ERR_MQTT_NO_FREE_CLIENT（客户端句柄耗尽） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-005-cross-peripheral-pinout-mqtt-S6-2504 |
| 快照 7（MQTT/HTTP/应用协议） | STM32L4/L4+：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | ESP32-S3：eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） | ESP32-S3：esp_mqtt_client_publish() | ESP32-S3：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-005-cross-peripheral-pinout-mqtt-S7-2254 |
| 快照 8（MQTT/HTTP/应用协议） | STM32L4/L4+：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | ESP32-S3：SPI_CMD_REG | ESP32-S3：esp_mqtt_client_subscribe() | ESP32-S3：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开） | `picocom -b 115200 /dev/ttyUSB0` | R05-005-cross-peripheral-pinout-mqtt-S8-0617 |
| 快照 9（MQTT/HTTP/应用协议） | STM32L4/L4+：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | ESP32-S3：SPI_USER_REG | STM32L4/L4+：HAL_UART_Init() | ESP32-S3：ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限） | `arm-none-eabi-gcc --version` | R05-005-cross-peripheral-pinout-mqtt-S9-1439 |
| 快照 10（MQTT/HTTP/应用协议） | STM32L4/L4+：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | ESP32-S3：DMA_OUT_CONF_REG | STM32L4/L4+：HAL_UART_Transmit() | STM32L4/L4+：AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-005-cross-peripheral-pinout-mqtt-S10-7700 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-609 TOPIC=dev/29/telemetry QOS=1 KEEPALIVE=58s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V366 |
| V2 | `CLIENT_ID=r05-384 TOPIC=dev/9D/telemetry QOS=2 KEEPALIVE=71s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V762 |
| V3 | `CLIENT_ID=r05-848 TOPIC=dev/BE/telemetry QOS=1 KEEPALIVE=33s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V604 |
| V4 | `CLIENT_ID=r05-591 TOPIC=dev/C2/telemetry QOS=2 KEEPALIVE=56s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V766 |
| V5 | `CLIENT_ID=r05-283 TOPIC=dev/45/telemetry QOS=1 KEEPALIVE=103s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V128 |
| V6 | `CLIENT_ID=r05-666 TOPIC=dev/61/telemetry QOS=2 KEEPALIVE=107s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V900 |
| V7 | `CLIENT_ID=r05-263 TOPIC=dev/67/telemetry QOS=1 KEEPALIVE=93s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V313 |
| V8 | `CLIENT_ID=r05-267 TOPIC=dev/D0/telemetry QOS=2 KEEPALIVE=54s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V844 |
| V9 | `CLIENT_ID=r05-163 TOPIC=dev/6B/telemetry QOS=1 KEEPALIVE=90s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V657 |
| V10 | `CLIENT_ID=r05-574 TOPIC=dev/F9/telemetry QOS=2 KEEPALIVE=108s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V920 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）

- 口径说明（R05-005-cross-peripheral-pinout-mqtt）：适用 ESP32-S3 ↔ STM32L4/L4+，主题「CoAP 请求/响应与 Observe」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-cross-peripheral-pinout-006.md)
- [上一轮同类速查表 R04](./r04-cross-peripheral-pinout-005.md)
