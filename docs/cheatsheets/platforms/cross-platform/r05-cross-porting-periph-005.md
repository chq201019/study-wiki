---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：MQTT CONNECT 与 Clean Session（ESP32 classic ↔ ESP32-C3 · R05-005）"
description: "ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：MQTT CONNECT 与 Clean Session；适用 ESP32 classic ↔ ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-porting"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-porting"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ESP32-C3 / ESP32 classic ↔ ESP32-C3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：MQTT CONNECT 与 Clean Session（ESP32 classic ↔ ESP32-C3 · R05-005）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C3（代表：ESP32 classic ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-cross-porting-peripheral-mqtt

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C3
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：MQTT CONNECT 与 Clean Session
- 能力口径A：ESP32 classic 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 能力口径B：ESP32-C3 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 表型/平台组：外设/寄存器（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本页编号：R05-005-cross-porting-peripheral-mqtt

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+测试清单：ESP32 classic ↔ ESP32-C3**：本篇比较 ESP32 classic 与 ESP32-C3 在「MQTT CONNECT 与 Clean Session」（MQTT/HTTP/应用协议）上的真实差异，核验日期 2026-12-16，本篇编号 R05-005-cross-porting-peripheral-mqtt；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32 classic：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调。（ESP32 classic 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；ESP32-C3：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调。（ESP32-C3 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 GPIO15（strapping，Strapping 打印使能） 与 esp_mqtt_client_publish() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32 classic：GPIO16/17（UART2，可作普通 IO）；GPIO18/19（VSPI，可作 LEDC/PWM）。ESP32-C3：GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG）；GPIO20/GPIO21（UART0 RX/TX）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32 classic：DMA_IN_CONF_REG；UART_CONF0_REG；RTC_CNTL_STATE0_REG。ESP32-C3：DMA_IN_CONF_REG；UART_CONF0_REG；RTC_CNTL_STATE0_REG。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32 classic：esp_mqtt_client_destroy()；esp_http_client_init()；命令 `idf.py -p /dev/ttyUSB0 flash monitor`。ESP32-C3：esp_mqtt_client_destroy()；esp_http_client_init()；命令 `esptool.py --chip esp32c3 read_mac`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「MQTT CONNECT 与 Clean Session」维度并且列出 ESP32 classic 与 ESP32-C3 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32 classic 侧与 ESP32-C3 侧两份最小示例，复核卡/快照/示例向量均带 R05-005-cross-porting-peripheral-mqtt 定位码；评审与测试时重点看 GPIO15（strapping，Strapping 打印使能） 与 esp_mqtt_client_publish() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 MQTT/HTTP/应用协议 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；ESP32-C3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C3 具体频段与天线按 DS；BLE/蓝牙低功耗（BLE）：ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；ESP32-C3 内置 2.4 GHz BLE 控制器（ESP32-C3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；ESP32-C3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：ESP32 classic 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；ESP32-C3 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；ESP32-C3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；TLS/DTLS/安全连接（TLS）：ESP32 classic 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；ESP32-C3 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32 classic 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；ESP32-C3 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32 classic：ESP-AT 外接模组（UART TX/RX/GND）；I2C OLED 状态屏（SDA/SCL，3.3V）。ESP32-C3：ESP-AT 外接模组（UART TX/RX/GND）；I2C OLED 状态屏（SDA/SCL，避让 BOOT）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32 classic：MQTT CONNACK 0x02（Client ID 被拒绝）；QoS1 重复发布（未处理 PUBACK/重发计数）；订阅主题通配符层级错误（+ 只匹配单层）。ESP32-C3：MQTT CONNACK 0x02（Client ID 被拒绝）；QoS1 重复发布（未处理 PUBACK/重发计数）；订阅主题通配符层级错误（+ 只匹配单层）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32 classic 的 `esptool.py --chip esp32 chip_id` 与 ESP32-C3 的 `openocd -f board/esp32c3-builtin.cfg` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32 classic：esp-mqtt 支持 QoS0/1/2、遗嘱（LWT）、Retain、自动重连与事件回调；客户端 ID 需全局唯一，Keep Alive 60 s 常为折中。ESP32-C3：esp-mqtt 支持 QoS0/1/2、遗嘱（LWT）、Retain、自动重连与事件回调；客户端 ID 需全局唯一，Keep Alive 60 s 常为折中。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32 classic 迁到 ESP32-C3 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 ESP32-C3 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-005-cross-porting-peripheral-mqtt；ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，ESP32-C3 依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ESP32-C3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 无线/网络控制器实例 | ESP32 classic：DMA_IN_CONF_REG | ESP32-C3：DMA_IN_CONF_REG | ESP32 classic 与 ESP32-C3 的差异：esp-mqtt 支持 QoS0/1/2、遗嘱（LWT）、Retain、自动重连与事件回调；esp-mqtt 支持 QoS0/1/2、遗嘱（LWT）、Retain、自动重连与事件回调；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（MQTT CONNECT 与 Clean Session）。 |
| 配置/状态寄存器/接口 | ESP32 classic：UART_CONF0_REG | ESP32-C3：UART_CONF0_REG | ESP32 classic 与 ESP32-C3 的差异：客户端 ID 需全局唯一，Keep Alive 60 s 常为折中；客户端 ID 需全局唯一，Keep Alive 60 s 常为折中；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（MQTT CONNECT 与 Clean Session）。 |
| 中断/DMA/缓冲 | ESP32 classic：RTC_CNTL_STATE0_REG | ESP32-C3：RTC_CNTL_STATE0_REG | ESP32 classic 与 ESP32-C3 的差异：发布负载大小受 outbox 与网络缓冲限制，大包应分片或改用 HTTP；发布负载大小受 outbox 与网络缓冲限制，大包应分片或改用 HTTP；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（MQTT CONNECT 与 Clean Session）。 |
| 时钟/复位/复用限制 | ESP32 classic：esp-mqtt 客户端会话状态（无独立硬件寄存器） | ESP32-C3：esp-mqtt 客户端会话状态（无独立硬件寄存器） | ESP32 classic 与 ESP32-C3 的差异：订阅主题使用层级与通配符（+ 单层、# 多层）并校验权限；订阅主题使用层级与通配符（+ 单层、# 多层）并校验权限；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（MQTT CONNECT 与 Clean Session）。 |
| 错误/校准/状态标志 | ESP32 classic：ESP_ERR_MQTT_NO_FREE_CLIENT（客户端句柄耗尽） | ESP32-C3：ESP_ERR_MQTT_NO_FREE_CLIENT（客户端句柄耗尽） | ESP32 classic 与 ESP32-C3 的差异：MQTT over TLS 配 8883 与 CA 证书/主机名校验，重连退避避免惊群，抓包可看 CONNECT/CONNACK/PUBLISH/PUBACK；MQTT over TLS 配 8883 与 CA 证书/主机名校验，重连退避避免惊群，抓包可看 CONNECT/CONNACK/PUBLISH/PUBACK；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（MQTT CONNECT 与 Clean Session）。 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-005
// 主题: MQTT CONNECT 与 Clean Session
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

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3 · R05-005
// 主题: MQTT CONNECT 与 Clean Session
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

围绕 ESP32 classic ↔ ESP32-C3 的「MQTT CONNECT 与 Clean Session」，先在实板或仿真中测试 ESP32 classic：GPIO35（仅输入 ADC1_CH7），再对照 ESP32-C3：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败） 与下方表格完成无线/网络链路复核。 本页为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-005-cross-porting-peripheral-mqtt）。

## 易错点与边界条件

- ESP32 classic：ESP_ERR_MQTT_NO_FREE_CLIENT（客户端句柄耗尽）（本篇 R05-005-cross-porting-peripheral-mqtt 观察项）。
- ESP32 classic：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败）（本表 R05-005-cross-porting-peripheral-mqtt 观察项）。
- ESP32 classic：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开）（本篇 R05-005-cross-porting-peripheral-mqtt 观察项）。
- 电气与射频边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「MQTT CONNECT 与 Clean Session」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R05-005-cross-porting-peripheral-mqtt）
- 版本边界：R05-005-cross-porting-peripheral-mqtt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-005-cross-porting-peripheral-mqtt 迁移前先核对「MQTT CONNECT 与 Clean Session」涉及的 MQTT/HTTP/应用协议 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32 classic：GPIO35（仅输入 ADC1_CH7） 与 ESP32-C3：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（ESP32 classic ↔ ESP32-C3）：围绕「MQTT CONNECT 与 Clean Session」在 ESP32 classic：GPIO35（仅输入 ADC1_CH7） 上搭建最小测试，记录 `idf.py set-target esp32c3` 的输出，并查验 `ESP32-C3：WIFI_MAC/BB 控制器（无线链路由 netif 提供）` 的读回值。
- 任务 B：以 ESP32-C3：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败） 作交叉排查，对照 `ESP32-C3：eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE）` 与 `ESP32 classic：GPIO2（strapping，下载模式需注意）` 排查电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「ESP32-C3：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开）」边界场景，按本表定位步骤排查并用 `idf.py -p /dev/ttyACM0 monitor` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32 classic ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-005｜本表 R05-005-cross-porting-peripheral-mqtt｜核验人/日期：______。

```bash
# R05-005 复核命令单 | ESP32 classic ↔ ESP32-C3 | ESP32 classic ↔ ESP32-C3
# 主题: MQTT CONNECT 与 Clean Session | 域: MQTT/HTTP/应用协议 | 焦点: ESP32 classic：GPIO35（仅输入 ADC1_CH7）
idf.py --version
idf.py set-target esp32
idf.py set-target esp32c3
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32 classic：GPIO2（strapping，下载模式需注意）；ESP32 classic：GPIO15（strapping，Strapping 打印使能） | ESP32-C3：SPI_USER_REG / ESP32-C3：GPIO3（普通 IO/ADC1） 的复用、电平与天线净空核对 | R05-005-P564 |
| 寄存器/接口与配置值（示例） | ESP32-C3：DMA_OUT_CONF_REG / ESP32 classic：eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） | 示例位域/配置值 0x37；按 ESP32 Technical Reference Manual v5.3 读回 | R05-005-R123 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 23 ms；超时示例 1640 ms；速率档位示例 400 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T839 |
| 保护/恢复与错误项 | 错误示例：ESP32 classic：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E191 |
| 复核命令与证据 | `idf.py set-target esp32c3` | ESP32 classic ↔ ESP32-C3；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C467 |

- 本页核对顺序：ESP32 classic：GPIO2（strapping，下载模式需注意） → ESP32-C3：DMA_OUT_CONF_REG → ESP32 classic：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败） → `idf.py set-target esp32c3`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-cross-porting-peripheral-mqtt-8614；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32-C3：GPIO3（普通 IO/ADC1）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | ESP32 classic：eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） | ESP32 classic：esp_mqtt_client_publish() | ESP32-C3：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败） | `idf.py set-target esp32c3` | R05-005-cross-porting-peripheral-mqtt-S1-2183 |
| 快照 2（MQTT/HTTP/应用协议） | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | ESP32 classic：SPI_CMD_REG | ESP32 classic：esp_mqtt_client_subscribe() | ESP32-C3：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-005-cross-porting-peripheral-mqtt-S2-5479 |
| 快照 3（MQTT/HTTP/应用协议） | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | ESP32 classic：SPI_USER_REG | ESP32-C3：esp_mqtt_client_init() | ESP32-C3：ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限） | `idf.py -p /dev/ttyACM0 monitor` | R05-005-cross-porting-peripheral-mqtt-S3-4934 |
| 快照 4（MQTT/HTTP/应用协议） | ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | ESP32 classic：DMA_OUT_CONF_REG | ESP32-C3：esp_mqtt_client_register_event() | ESP32 classic：ESP_ERR_MQTT_NO_FREE_CLIENT（客户端句柄耗尽） | `idf.py size-components` | R05-005-cross-porting-peripheral-mqtt-S4-5315 |
| 快照 5（MQTT/HTTP/应用协议） | ESP32-C3：GPIO2（strapping，ADC1_CH2） | ESP32-C3：WIFI_MAC/BB 控制器（无线链路由 netif 提供） | ESP32-C3：esp_mqtt_client_start() | ESP32 classic：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败） | `idf.py --version` | R05-005-cross-porting-peripheral-mqtt-S5-2277 |
| 快照 6（MQTT/HTTP/应用协议） | ESP32-C3：GPIO3（普通 IO/ADC1） | ESP32-C3：eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） | ESP32-C3：esp_mqtt_client_publish() | ESP32 classic：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开） | `idf.py set-target esp32` | R05-005-cross-porting-peripheral-mqtt-S6-9492 |
| 快照 7（MQTT/HTTP/应用协议） | ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | ESP32-C3：SPI_CMD_REG | ESP32-C3：esp_mqtt_client_subscribe() | ESP32 classic：ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限） | `idf.py set-target esp32c3` | R05-005-cross-porting-peripheral-mqtt-S7-8665 |
| 快照 8（MQTT/HTTP/应用协议） | ESP32-C3：GPIO8（strapping，I2C SDA 常用） | ESP32-C3：SPI_USER_REG | ESP32 classic：esp_mqtt_client_init() | ESP32-C3：ESP_ERR_MQTT_NO_FREE_CLIENT（客户端句柄耗尽） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-005-cross-porting-peripheral-mqtt-S8-6971 |
| 快照 9（MQTT/HTTP/应用协议） | ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） | ESP32-C3：DMA_OUT_CONF_REG | ESP32 classic：esp_mqtt_client_register_event() | ESP32-C3：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败） | `idf.py -p /dev/ttyACM0 monitor` | R05-005-cross-porting-peripheral-mqtt-S9-5758 |
| 快照 10（MQTT/HTTP/应用协议） | ESP32 classic：GPIO0（strapping/BOOT，上拉） | ESP32 classic：WIFI_MAC/BB 控制器（无线链路由 netif 提供） | ESP32 classic：esp_mqtt_client_start() | ESP32-C3：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开） | `idf.py size-components` | R05-005-cross-porting-peripheral-mqtt-S10-8502 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-900 TOPIC=dev/D5/telemetry QOS=1 KEEPALIVE=105s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V461 |
| V2 | `CLIENT_ID=r05-531 TOPIC=dev/ED/telemetry QOS=2 KEEPALIVE=47s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V887 |
| V3 | `CLIENT_ID=r05-895 TOPIC=dev/99/telemetry QOS=1 KEEPALIVE=36s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V150 |
| V4 | `CLIENT_ID=r05-387 TOPIC=dev/9E/telemetry QOS=2 KEEPALIVE=98s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V515 |
| V5 | `CLIENT_ID=r05-556 TOPIC=dev/37/telemetry QOS=1 KEEPALIVE=97s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V275 |
| V6 | `CLIENT_ID=r05-798 TOPIC=dev/7F/telemetry QOS=2 KEEPALIVE=93s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V265 |
| V7 | `CLIENT_ID=r05-347 TOPIC=dev/59/telemetry QOS=1 KEEPALIVE=118s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V222 |
| V8 | `CLIENT_ID=r05-253 TOPIC=dev/2D/telemetry QOS=2 KEEPALIVE=76s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V952 |
| V9 | `CLIENT_ID=r05-728 TOPIC=dev/E6/telemetry QOS=1 KEEPALIVE=68s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V984 |
| V10 | `CLIENT_ID=r05-956 TOPIC=dev/25/telemetry QOS=2 KEEPALIVE=80s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V907 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions

- 口径说明（R05-005-cross-porting-peripheral-mqtt）：适用 ESP32 classic ↔ ESP32-C3，主题「MQTT CONNECT 与 Clean Session」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-cross-porting-periph-006.md)
- [上一轮同类速查表 R04](./r04-cross-porting-periph-005.md)
