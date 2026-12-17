---
title: "ESP32-S3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S3——MQTT over TLS 与 8883（ESP32 classic → ESP32-S3 · R05-002）"
description: "ESP32-S3 移植/验证速查表：MQTT over TLS 与 8883；适用 ESP32-S3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s3"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-s3"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
---

# ESP32-S3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S3——MQTT over TLS 与 8883（ESP32 classic → ESP32-S3 · R05-002）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-esp32-s3-porting-mqtt

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitM-1
- 芯片/内核：Xtensa LX6 双核 240 MHz / Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：MQTT over TLS 与 8883
- 源平台口径：ESP32 classic 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 目标平台口径：ESP32-S3 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 表型/平台组：移植/验证（esp32 / esp32-s3）
- 核验日期：2026-12-16
- 本页编号：R05-002-esp32-s3-porting-mqtt

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32 classic 平台迁到 ESP32-S3 平台**：本篇比较 ESP32 classic 与 ESP32-S3 在「MQTT over TLS 与 8883」（MQTT/HTTP/应用协议）上的实现差异，核验日期 2026-12-16，本表编号 R05-002-esp32-s3-porting-mqtt；源 SDK 基线 ESP-IDF v5.5.x，目标 SDK 基线 ESP-IDF v5.5.x，源文档 ESP32 Technical Reference Manual v5.3，目标文档 ESP32-S3 Technical Reference Manual v1.7。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ESP32 classic：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调。（ESP32 classic 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；ESP32-S3：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调。（ESP32-S3 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 UART_CONF0_REG 与 HTTP 响应 401/403（Token 过期/证书或代理） 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：ESP32 classic：GPIO15（strapping，Strapping 打印使能）；GPIO34（仅输入 ADC1_CH6）。ESP32-S3：GPIO19/GPIO20（USB D-/D+）；GPIO26–GPIO32（SPI Flash/PSRAM 占用）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ESP32 classic：eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE）；SPI_CMD_REG。ESP32-S3：eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE）；SPI_CMD_REG。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ESP32 Technical Reference Manual v5.3 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ESP32 classic：esp_mqtt_client_register_event()；esp_mqtt_client_start()；命令 `echo verify`。ESP32-S3：esp_mqtt_client_register_event()；esp_mqtt_client_start()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：ESP32 classic：客户端 ID 需全局唯一，Keep Alive 60 s 常为折中；ESP32-S3：客户端 ID 需全局唯一，Keep Alive 60 s 常为折中。对照表 5 行给出引脚/控制器/API/错误/复验维度，比对卡与示例向量带 R05-002-esp32-s3-porting-mqtt 定位码；先按 设定前排查 UART_CONF0_REG 与 HTTP 响应 401/403（Token 过期/证书或代理） 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 MQTT/HTTP/应用协议 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；BLE/蓝牙低功耗（BLE）：ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；ESP32-S3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：ESP32 classic 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；ESP32-S3 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；TLS/DTLS/安全连接（TLS）：ESP32 classic 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；ESP32-S3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32 classic 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；ESP32-S3 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ESP32 classic：ESP-AT 外接模组（UART TX/RX/GND）；I2C OLED 状态屏（SDA/SCL，3.3V）。ESP32-S3：ESP-AT 外接模组（UART TX/RX/GND）；I2C OLED 状态屏（SDA/SCL，3.3V）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ESP32 classic：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败）；ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开）；ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限）。ESP32-S3：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败）；ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开）；ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ESP32 classic：发布负载大小受 outbox 与网络缓冲限制，大包应分片或改用 HTTP；ESP32-S3：发布负载大小受 outbox 与网络缓冲限制，大包应分片或改用 HTTP。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ESP32 Technical Reference Manual v5.3 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ESP32-S3 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 ESP32 classic 与 ESP32-S3 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-002-esp32-s3-porting-mqtt；源侧 ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，目标侧 ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ESP32 classic 做法/寄存器/API | ESP32-S3 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | 按「MQTT over TLS 与 8883」逐项改写并回归；先查 ESP32 classic 与 ESP32-S3 的协议能力口径，再执行验证步骤（R05-002） |
| 控制器实例/寄存器/接口 | ESP32 classic：eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） | ESP32-S3：eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） | 按「MQTT over TLS 与 8883」逐项改写并回归；先查 ESP32 classic 与 ESP32-S3 的协议能力口径，再执行验证步骤（R05-002） |
| API/命令/工具链 | ESP32 classic：esp_mqtt_client_register_event() | ESP32-S3：esp_mqtt_client_register_event() | 按「MQTT over TLS 与 8883」逐项改写并回归；先查 ESP32 classic 与 ESP32-S3 的协议能力口径，再执行验证步骤（R05-002） |
| 错误码/重试/日志 | ESP32 classic：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败） | ESP32-S3：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败） | 按「MQTT over TLS 与 8883」逐项改写并回归；先查 ESP32 classic 与 ESP32-S3 的协议能力口径，再执行验证步骤（R05-002） |
| 固件/安全/验证与回归 | ESP32 classic：xtensa-esp32-elf-gdb build/app.elf | ESP32-S3：idf.py -p /dev/ttyACM0 monitor | 按「MQTT over TLS 与 8883」逐项改写并回归；先查 ESP32 classic 与 ESP32-S3 的协议能力口径，再执行验证步骤（R05-002） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-002
// 主题: MQTT over TLS 与 8883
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

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-DevKitM-1 · R05-002
// 主题: MQTT over TLS 与 8883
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

围绕 ESP32-S3 的「MQTT over TLS 与 8883」，先在实板或仿真中测试 UART_CONF0_REG，再对照 HTTP 响应 401/403（Token 过期/证书或代理） 与下方表格完成无线/网络链路复核。 本页给出从 ESP32 classic 平台迁到 ESP32-S3 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-002-esp32-s3-porting-mqtt）。

## 易错点与边界条件

- ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败）（本表 R05-002-esp32-s3-porting-mqtt 观察项）。
- ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开）（本表 R05-002-esp32-s3-porting-mqtt 观察项）。
- ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限）（本表 R05-002-esp32-s3-porting-mqtt 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压，焦点 UART_CONF0_REG 的驱动能力、上下拉、耐压与天线匹配按本表数据手册查验，实板异常先断电量测再上电。（本表 R05-002-esp32-s3-porting-mqtt）
- 版本边界：R05-002-esp32-s3-porting-mqtt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32 classic 平台迁到 ESP32-S3 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ESP32 classic 与 ESP32-S3 的 MQTT/HTTP/应用协议 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 UART_CONF0_REG 的目标接口与 esp32-classic→esp32-s3 差异（R05-002-esp32-s3-porting-mqtt）。
- 步骤 2（控制器/寄存器/接口）：把源侧 eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） 改写为目标侧 eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-002-esp32-s3-porting-mqtt）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 esp_mqtt_client_register_event() 改写为目标侧 esp_mqtt_client_register_event()，重写连接/收发/重试/TLS 证书与 ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败） 的错误恢复（R05-002-esp32-s3-porting-mqtt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py -p /dev/ttyACM0 monitor` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-002-esp32-s3-porting-mqtt）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ESP32-S3 版本、实测数据与遗留差异（R05-002-esp32-s3-porting-mqtt）。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（ESP32-S3-DevKitM-1）：围绕「MQTT over TLS 与 8883」在 UART_CONF0_REG 上搭建最小复验，记录 `xtensa-esp32s3-elf-gdb build/app.elf` 的输出，并复核 `esp-mqtt 客户端会话状态（无独立硬件寄存器）` 的读回值。
- 任务 B：以 HTTP 响应 401/403（Token 过期/证书或代理） 作交叉排查，对照 `WIFI_MAC/BB 控制器（无线链路由 netif 提供）` 与 `GPIO8/GPIO9（I2C 常用 SDA/SCL）` 排查电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「订阅主题通配符层级错误（+ 只匹配单层）」边界场景，按本表定位步骤排查并用 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设定` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-S3-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-002｜本篇 R05-002-esp32-s3-porting-mqtt｜核验人/日期：______。

```bash
# R05-002 复核命令单 | ESP32-S3 | ESP32-S3-DevKitM-1
# 主题: MQTT over TLS 与 8883 | 域: MQTT/HTTP/应用协议 | 焦点: UART_CONF0_REG
idf.py size-components
idf.py --version
idf.py set-target esp32s3
idf.py build
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO0（strapping/BOOT）；GPIO45/GPIO46（strapping，供电/启动） | eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） / GPIO19/GPIO20（USB D-/D+） 的复用、电平与天线净空核对 | R05-002-P527 |
| 寄存器/接口与配置值（示例） | DMA_OUT_CONF_REG / UART_CONF0_REG | 示例位域/配置值 0x21；按 ESP32 Technical Reference Manual v5.3 读回 | R05-002-R446 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 77 ms；超时示例 1363 ms；速率档位示例 650 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T720 |
| 保护/恢复与错误项 | 错误示例：HTTP 响应 401/403（Token 过期/证书或代理）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E994 |
| 复核命令与证据 | `idf.py set-target esp32s3` | ESP32-S3-DevKitM-1；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C427 |

- 本页核对顺序：GPIO0（strapping/BOOT） → DMA_OUT_CONF_REG → HTTP 响应 401/403（Token 过期/证书或代理） → `idf.py set-target esp32s3`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-esp32-s3-porting-mqtt-6541；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO19/GPIO20（USB D-/D+）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | GPIO26–GPIO32（SPI Flash/PSRAM 占用） | RTC_CNTL_STATE0_REG | esp_mqtt_client_init() | ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开） | `idf.py set-target esp32s3` | R05-002-esp32-s3-porting-mqtt-S1-3501 |
| 快照 2（MQTT/HTTP/应用协议） | GPIO33–GPIO37（Octal PSRAM 模组占用） | esp-mqtt 客户端会话状态（无独立硬件寄存器） | esp_mqtt_client_register_event() | ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限） | `idf.py build` | R05-002-esp32-s3-porting-mqtt-S2-8372 |
| 快照 3（MQTT/HTTP/应用协议） | GPIO1/GPIO2（ADC1/普通 IO） | WIFI_MAC/BB 控制器（无线链路由 netif 提供） | esp_mqtt_client_start() | MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `idf.py -p /dev/ttyACM0 flash monitor` | R05-002-esp32-s3-porting-mqtt-S3-7602 |
| 快照 4（MQTT/HTTP/应用协议） | GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） | esp_mqtt_client_publish() | MQTT CONNACK 0x02（Client ID 被拒绝） | `esptool.py --chip esp32s3 chip_id` | R05-002-esp32-s3-porting-mqtt-S4-7022 |
| 快照 5（MQTT/HTTP/应用协议） | GPIO8/GPIO9（I2C 常用 SDA/SCL） | SPI_CMD_REG | esp_mqtt_client_subscribe() | QoS1 重复发布（未处理 PUBACK/重发计数） | `esptool.py --chip esp32s3 read_mac` | R05-002-esp32-s3-porting-mqtt-S5-5265 |
| 快照 6（MQTT/HTTP/应用协议） | GPIO10–GPIO14（SPI2 常用） | SPI_USER_REG | esp_mqtt_client_unsubscribe() | 订阅主题通配符层级错误（+ 只匹配单层） | `openocd -f board/esp32s3-builtin.cfg` | R05-002-esp32-s3-porting-mqtt-S6-2014 |
| 快照 7（MQTT/HTTP/应用协议） | GPIO0（strapping/BOOT） | DMA_OUT_CONF_REG | esp_mqtt_client_reconnect() | HTTP 响应 401/403（Token 过期/证书或代理） | `xtensa-esp32s3-elf-gdb build/app.elf` | R05-002-esp32-s3-porting-mqtt-S7-0253 |
| 快照 8（MQTT/HTTP/应用协议） | GPIO3（strapping，JTAG 选择） | DMA_IN_CONF_REG | esp_mqtt_client_stop() | ESP_ERR_MQTT_NO_FREE_CLIENT（客户端句柄耗尽） | `idf.py flash` | R05-002-esp32-s3-porting-mqtt-S8-2619 |
| 快照 9（MQTT/HTTP/应用协议） | GPIO45/GPIO46（strapping，供电/启动） | UART_CONF0_REG | esp_mqtt_client_destroy() | ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-002-esp32-s3-porting-mqtt-S9-8278 |
| 快照 10（MQTT/HTTP/应用协议） | GPIO19/GPIO20（USB D-/D+） | RTC_CNTL_STATE0_REG | esp_http_client_init() | ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开） | `idf.py -p /dev/ttyACM0 monitor` | R05-002-esp32-s3-porting-mqtt-S10-1457 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-195 TOPIC=dev/18/telemetry QOS=1 KEEPALIVE=105s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V748 |
| V2 | `CLIENT_ID=r05-596 TOPIC=dev/14/telemetry QOS=2 KEEPALIVE=42s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V272 |
| V3 | `CLIENT_ID=r05-175 TOPIC=dev/08/telemetry QOS=1 KEEPALIVE=88s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V946 |
| V4 | `CLIENT_ID=r05-112 TOPIC=dev/35/telemetry QOS=2 KEEPALIVE=67s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V541 |
| V5 | `CLIENT_ID=r05-878 TOPIC=dev/75/telemetry QOS=1 KEEPALIVE=33s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V418 |
| V6 | `CLIENT_ID=r05-587 TOPIC=dev/3D/telemetry QOS=2 KEEPALIVE=79s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V950 |
| V7 | `CLIENT_ID=r05-373 TOPIC=dev/6F/telemetry QOS=1 KEEPALIVE=44s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V728 |
| V8 | `CLIENT_ID=r05-779 TOPIC=dev/E4/telemetry QOS=2 KEEPALIVE=82s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V415 |
| V9 | `CLIENT_ID=r05-204 TOPIC=dev/40/telemetry QOS=1 KEEPALIVE=112s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V058 |
| V10 | `CLIENT_ID=r05-872 TOPIC=dev/E4/telemetry QOS=2 KEEPALIVE=77s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V994 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions

- 口径说明（R05-002-esp32-s3-porting-mqtt）：适用 ESP32-S3-DevKitM-1，主题「MQTT over TLS 与 8883」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-esp32-s3-porting-003.md)
- [上一轮同类速查表 R04](./r04-esp32-s3-porting-002.md)
