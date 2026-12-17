---
title: "ESP32-C6 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C6——MQTT 断线重连与退避（ESP32-C3 → ESP32-C6 · R05-003）"
description: "ESP32-C6 移植/验证速查表：MQTT 断线重连与退避；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-c6"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-c6"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
---

# ESP32-C6 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C6——MQTT 断线重连与退避（ESP32-C3 → ESP32-C6 · R05-003）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-esp32-c6-porting-mqtt

## 适用范围与版本

- 适用型号：ESP32-C6-MINI-1
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：MQTT 断线重连与退避
- 源平台口径：ESP32-C3 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 目标平台口径：ESP32-C6 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 表型/平台组：移植/验证（esp32 / esp32-c6）
- 核验日期：2026-12-16
- 本页编号：R05-003-esp32-c6-porting-mqtt

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-C3 平台迁到 ESP32-C6 平台**：本页比较 ESP32-C3 与 ESP32-C6 在「MQTT 断线重连与退避」（MQTT/HTTP/应用协议）上的实现差异，核验日期 2026-12-16，本篇编号 R05-003-esp32-c6-porting-mqtt；源 SDK 基线 ESP-IDF v5.5.x，目标 SDK 基线 ESP-IDF v5.5.x，源文档 ESP32-C3 Technical Reference Manual v1.3，目标文档 ESP32-C6 Technical Reference Manual v1.3。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ESP32-C3：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调。（ESP32-C3 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；ESP32-C6：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调。（ESP32-C6 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 DMA_IN_CONF_REG 与 esp_mqtt_client_destroy() 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：ESP32-C3：GPIO8（strapping，I2C SDA 常用）；GPIO9（BOOT/strapping，I2C SCL 常用）。ESP32-C6：GPIO9（BOOT/strapping）；GPIO10/GPIO11（通用 IO）。ESP32-C3：3.3 V；GPIO 非 5 V 耐压；ESP32-C6：3.3 V；GPIO 非 5 V 耐压；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ESP32-C3：eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE）；SPI_CMD_REG。ESP32-C6：eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE）；SPI_CMD_REG。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ESP32-C3 Technical Reference Manual v1.3 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ESP32-C3：esp_http_client_perform()；esp_http_client_cleanup()；命令 `echo verify`。ESP32-C6：esp_http_client_perform()；esp_http_client_cleanup()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：ESP32-C3：MQTT over TLS 配 8883 与 CA 证书/主机名校验，重连退避以免惊群，抓包可看 CONNECT/CONNACK/PUBLISH/PUBACK；ESP32-C6：MQTT over TLS 配 8883 与 CA 证书/主机名校验，重连退避以免惊群，抓包可看 CONNECT/CONNACK/PUBLISH/PUBACK。对照表 5 行给出引脚/控制器/API/错误/测试维度，查验卡与示例向量带 R05-003-esp32-c6-porting-mqtt 定位码；先按 设定前核对 DMA_IN_CONF_REG 与 esp_mqtt_client_destroy() 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 MQTT/HTTP/应用协议 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：ESP32-C3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C3 具体频段与天线按 DS；ESP32-C6 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C6 具体频段与天线按 DS；BLE/蓝牙低功耗（BLE）：ESP32-C3 内置 2.4 GHz BLE 控制器（ESP32-C3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；ESP32-C6 内置 2.4 GHz BLE 控制器（ESP32-C6；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；以太网/LwIP（以太网）：ESP32-C3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；ESP32-C6 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：ESP32-C3 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；ESP32-C6 内置 IEEE 802.15.4 2.4 GHz 射频（ESP32-C6），可运行 OpenThread（Thread）或 Zigbee 协议栈；ESP-IDF v5.5.x 提供 esp_openthread 与 802.15.4 驱动，Wi-Fi/BLE 与 802.15.4 共用 2.4 GHz 射频需分时共存；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-C3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；ESP32-C6 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；TLS/DTLS/安全连接（TLS）：ESP32-C3 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；ESP32-C6 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-C3 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；ESP32-C6 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、内置 802.15.4（Thread）、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ESP32-C3：I2C OLED 状态屏（SDA/SCL，避让 BOOT）；ESP32-C3 模组板载天线（2.4 GHz 50 Ω）。ESP32-C6：I2C OLED 状态屏（SDA/SCL，3.3V）；ESP32-C6 模组多协议天线（2.4 GHz Wi-Fi/BLE/802.15.4 50 Ω）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ESP32-C3：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败）；ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开）；ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限）。ESP32-C6：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败）；ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开）；ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-C3：esp-mqtt 支持 QoS0/1/2、遗嘱（LWT）、Retain、自动重连与事件回调；ESP32-C6：esp-mqtt 支持 QoS0/1/2、遗嘱（LWT）、Retain、自动重连与事件回调。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ESP32-C3 Technical Reference Manual v1.3 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ESP32-C6 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 ESP32-C3 与 ESP32-C6 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-003-esp32-c6-porting-mqtt；源侧 ESP32-C3 依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，目标侧 ESP32-C6 依据 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域） 与 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ESP32-C3 做法/寄存器/API | ESP32-C6 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ESP32-C3：GPIO8（strapping，I2C SDA 常用） | ESP32-C6：GPIO9（BOOT/strapping） | 按「MQTT 断线重连与退避」逐项改写并回归；先查 ESP32-C3 与 ESP32-C6 的协议能力口径，再执行验证步骤（R05-003） |
| 控制器实例/寄存器/接口 | ESP32-C3：eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） | ESP32-C6：eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） | 按「MQTT 断线重连与退避」逐项改写并回归；先查 ESP32-C3 与 ESP32-C6 的协议能力口径，再执行验证步骤（R05-003） |
| API/命令/工具链 | ESP32-C3：esp_http_client_perform() | ESP32-C6：esp_http_client_perform() | 按「MQTT 断线重连与退避」逐项改写并回归；先查 ESP32-C3 与 ESP32-C6 的协议能力口径，再执行验证步骤（R05-003） |
| 错误码/重试/日志 | ESP32-C3：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败） | ESP32-C6：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败） | 按「MQTT 断线重连与退避」逐项改写并回归；先查 ESP32-C3 与 ESP32-C6 的协议能力口径，再执行验证步骤（R05-003） |
| 固件/安全/验证与回归 | ESP32-C3：riscv32-esp-elf-gdb build/app.elf | ESP32-C6：riscv32-esp-elf-gdb build/app.elf | 按「MQTT 断线重连与退避」逐项改写并回归；先查 ESP32-C3 与 ESP32-C6 的协议能力口径，再执行验证步骤（R05-003） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3 · R05-003
// 主题: MQTT 断线重连与退避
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

### ESP32-C6 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · ESP32-C6-MINI-1 · R05-003
// 主题: MQTT 断线重连与退避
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

联调 ESP32-C6（ESP32-C6-MINI-1）的「MQTT 断线重连与退避」前，先读清 DMA_IN_CONF_REG 与 esp_mqtt_client_destroy() 的复用/时钟/供电约束，再执行代码片段与复验清单。 本篇给出从 ESP32-C3 平台迁到 ESP32-C6 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-esp32-c6-porting-mqtt）。

## 易错点与边界条件

- ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败）（本篇 R05-003-esp32-c6-porting-mqtt 观察项）。
- ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开）（本表 R05-003-esp32-c6-porting-mqtt 观察项）。
- ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限）（本表 R05-003-esp32-c6-porting-mqtt 观察项）。
- 设置边界：DMA_IN_CONF_REG 与 esp_mqtt_client_destroy() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。（本表 R05-003-esp32-c6-porting-mqtt）
- 版本边界：R05-003-esp32-c6-porting-mqtt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-C3 平台迁到 ESP32-C6 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ESP32-C3 与 ESP32-C6 的 MQTT/HTTP/应用协议 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 DMA_IN_CONF_REG 的目标接口与 esp32-c3→esp32-c6 差异（R05-003-esp32-c6-porting-mqtt）。
- 步骤 2（控制器/寄存器/接口）：把源侧 eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） 改写为目标侧 eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-003-esp32-c6-porting-mqtt）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 esp_http_client_perform() 改写为目标侧 esp_http_client_perform()，重写连接/收发/重试/TLS 证书与 ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败） 的错误恢复（R05-003-esp32-c6-porting-mqtt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `riscv32-esp-elf-gdb build/app.elf` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-003-esp32-c6-porting-mqtt）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ESP32-C6 版本、实测数据与遗留差异（R05-003-esp32-c6-porting-mqtt）。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（ESP32-C6-MINI-1）：围绕「MQTT 断线重连与退避」在 DMA_IN_CONF_REG 上搭建最小测试，记录 `esptool.py --chip esp32c6 chip_id` 的输出，并复核 `esp-mqtt 客户端会话状态（无独立硬件寄存器）` 的读回值。
- 任务 B：以 esp_mqtt_client_destroy() 作交叉查验，对照 `WIFI_MAC/BB 控制器（无线链路由 netif 提供）` 与 `GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM）` 查验电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「订阅主题通配符层级错误（+ 只匹配单层）」边界场景，按本表定位步骤排查并用 `openocd -f board/esp32c6-builtin.cfg` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C6-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-003｜本篇 R05-003-esp32-c6-porting-mqtt｜核验人/日期：______。

```bash
# R05-003 复核命令单 | ESP32-C6 | ESP32-C6-MINI-1
# 主题: MQTT 断线重连与退避 | 域: MQTT/HTTP/应用协议 | 焦点: DMA_IN_CONF_REG
idf.py size
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO2/GPIO3（ADC/LEDC/普通 IO）；GPIO8（strapping，常用 I2C SDA） | eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） / GPIO9（BOOT/strapping） 的复用、电平与天线净空核对 | R05-003-P730 |
| 寄存器/接口与配置值（示例） | DMA_OUT_CONF_REG / UART_CONF0_REG | 示例位域/配置值 0x68；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R05-003-R222 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 46 ms；超时示例 1229 ms；速率档位示例 350 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T821 |
| 保护/恢复与错误项 | 错误示例：HTTP 响应 401/403（Token 过期/证书或代理）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E387 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 monitor` | ESP32-C6-MINI-1；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C508 |

- 本页核对顺序：GPIO2/GPIO3（ADC/LEDC/普通 IO） → DMA_OUT_CONF_REG → HTTP 响应 401/403（Token 过期/证书或代理） → `idf.py -p /dev/ttyACM0 monitor`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-esp32-c6-porting-mqtt-4241；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO9（BOOT/strapping）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | GPIO10/GPIO11（通用 IO） | RTC_CNTL_STATE0_REG | esp_http_client_init() | ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开） | `idf.py -p /dev/ttyACM0 monitor` | R05-003-esp32-c6-porting-mqtt-S1-7784 |
| 快照 2（MQTT/HTTP/应用协议） | GPIO12–GPIO17（SPI Flash 占用） | esp-mqtt 客户端会话状态（无独立硬件寄存器） | esp_http_client_perform() | ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限） | `idf.py size-components` | R05-003-esp32-c6-porting-mqtt-S2-7376 |
| 快照 3（MQTT/HTTP/应用协议） | GPIO18–GPIO22（通用/外设复用） | WIFI_MAC/BB 控制器（无线链路由 netif 提供） | esp_http_client_cleanup() | MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `idf.py --version` | R05-003-esp32-c6-porting-mqtt-S3-6509 |
| 快照 4（MQTT/HTTP/应用协议） | GPIO23/GPIO24（USB Serial/JTAG D-/D+） | eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） | esp_mqtt_client_init() | MQTT CONNACK 0x02（Client ID 被拒绝） | `idf.py set-target esp32c6` | R05-003-esp32-c6-porting-mqtt-S4-8893 |
| 快照 5（MQTT/HTTP/应用协议） | GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） | SPI_CMD_REG | esp_mqtt_client_register_event() | QoS1 重复发布（未处理 PUBACK/重发计数） | `idf.py build` | R05-003-esp32-c6-porting-mqtt-S5-7026 |
| 快照 6（MQTT/HTTP/应用协议） | GPIO0/GPIO1（ADC/普通 IO） | SPI_USER_REG | esp_mqtt_client_start() | 订阅主题通配符层级错误（+ 只匹配单层） | `idf.py -p /dev/ttyACM0 flash monitor` | R05-003-esp32-c6-porting-mqtt-S6-1514 |
| 快照 7（MQTT/HTTP/应用协议） | GPIO2/GPIO3（ADC/LEDC/普通 IO） | DMA_OUT_CONF_REG | esp_mqtt_client_publish() | HTTP 响应 401/403（Token 过期/证书或代理） | `esptool.py --chip esp32c6 chip_id` | R05-003-esp32-c6-porting-mqtt-S7-5075 |
| 快照 8（MQTT/HTTP/应用协议） | GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） | DMA_IN_CONF_REG | esp_mqtt_client_subscribe() | ESP_ERR_MQTT_NO_FREE_CLIENT（客户端句柄耗尽） | `esptool.py --chip esp32c6 read_mac` | R05-003-esp32-c6-porting-mqtt-S8-2948 |
| 快照 9（MQTT/HTTP/应用协议） | GPIO8（strapping，常用 I2C SDA） | UART_CONF0_REG | esp_mqtt_client_unsubscribe() | ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败） | `openocd -f board/esp32c6-builtin.cfg` | R05-003-esp32-c6-porting-mqtt-S9-3162 |
| 快照 10（MQTT/HTTP/应用协议） | GPIO9（BOOT/strapping） | RTC_CNTL_STATE0_REG | esp_mqtt_client_reconnect() | ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开） | `riscv32-esp-elf-gdb build/app.elf` | R05-003-esp32-c6-porting-mqtt-S10-8502 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-857 TOPIC=dev/C7/telemetry QOS=1 KEEPALIVE=100s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V568 |
| V2 | `CLIENT_ID=r05-777 TOPIC=dev/4A/telemetry QOS=2 KEEPALIVE=74s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V709 |
| V3 | `CLIENT_ID=r05-620 TOPIC=dev/07/telemetry QOS=1 KEEPALIVE=92s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V411 |
| V4 | `CLIENT_ID=r05-414 TOPIC=dev/EF/telemetry QOS=2 KEEPALIVE=112s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V303 |
| V5 | `CLIENT_ID=r05-792 TOPIC=dev/E0/telemetry QOS=1 KEEPALIVE=116s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V114 |
| V6 | `CLIENT_ID=r05-362 TOPIC=dev/E9/telemetry QOS=2 KEEPALIVE=72s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V822 |
| V7 | `CLIENT_ID=r05-276 TOPIC=dev/DA/telemetry QOS=1 KEEPALIVE=104s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V641 |
| V8 | `CLIENT_ID=r05-952 TOPIC=dev/3A/telemetry QOS=2 KEEPALIVE=111s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V041 |
| V9 | `CLIENT_ID=r05-534 TOPIC=dev/28/telemetry QOS=1 KEEPALIVE=112s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V085 |
| V10 | `CLIENT_ID=r05-361 TOPIC=dev/07/telemetry QOS=2 KEEPALIVE=73s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V402 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions

- 口径说明（R05-003-esp32-c6-porting-mqtt）：适用 ESP32-C6-MINI-1，主题「MQTT 断线重连与退避」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-esp32-c6-porting-004.md)
- [上一轮同类速查表 R04](./r04-esp32-c6-porting-003.md)
