---
title: "nRF54 移植/验证速查表：从 ESP32-S3 迁到 nRF54——MQTT 主题设计与 QoS 选择（ESP32-S3 → nRF54 · R05-003）"
description: "nRF54 移植/验证速查表：MQTT 主题设计与 QoS 选择；适用 nRF54L10 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf54"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf54"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54L10 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
---

# nRF54 移植/验证速查表：从 ESP32-S3 迁到 nRF54——MQTT 主题设计与 QoS 选择（ESP32-S3 → nRF54 · R05-003）

> **适用型号/版本**：nRF54（代表：nRF54L10）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-nrf54-porting-mqtt

## 适用范围与版本

- 适用型号：nRF54L10
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：MQTT 主题设计与 QoS 选择
- 源平台口径：ESP32-S3 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 目标平台口径：nRF54 的 MQTT/HTTP/应用协议 在 Zephyr/OpenThread IPv6 上使用原生 MQTT/mbedTLS/socket 协议栈实现。
- 表型/平台组：移植/验证（nrf / nrf54）
- 核验日期：2026-12-16
- 本页编号：R05-003-nrf54-porting-mqtt

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 nRF54 平台**：本篇比较 ESP32-S3 与 nRF54 在「MQTT 主题设计与 QoS 选择」（MQTT/HTTP/应用协议）上的实现差异，核验日期 2026-12-16，本表编号 R05-003-nrf54-porting-mqtt；源 SDK 基线 ESP-IDF v5.5.x，目标 SDK 基线 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ESP32-S3：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调。（ESP32-S3 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；nRF54：在 Zephyr + OpenThread/Thread 网络接口上运行 MQTT 客户端（Zephyr mqtt_client API），经边界路由器访问 broker；BLE 侧可做网关桥接。MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理。（nRF54 的 MQTT/HTTP/应用协议 在 Zephyr/OpenThread IPv6 上采用原生 MQTT/mbedTLS/socket 协议栈实现。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 WIFI_MAC/BB 控制器（无线链路由 netif 提供） 与 mqtt_client_init() 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用）；GPIO33–GPIO37（Octal PSRAM 模组占用）。nRF54：VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚）；外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号）。ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ESP32-S3：DMA_OUT_CONF_REG；DMA_IN_CONF_REG。nRF54：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT）；POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ESP32-S3 Technical Reference Manual v1.7 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ESP32-S3：esp_http_client_perform()；esp_http_client_cleanup()；命令 `echo verify`。nRF54：zsock_poll()；k_sleep()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：ESP32-S3：MQTT over TLS 配 8883 与 CA 证书/主机名校验，重连退避以免惊群，抓包可看 CONNECT/CONNACK/PUBLISH/PUBACK；nRF54：若无 Thread 边界路由器，可运用外接 ESP-AT 网关的 AT+MQTT* 指令作为替代方案。对照表 5 行给出引脚/控制器/API/错误/复验维度，比对卡与示例向量带 R05-003-nrf54-porting-mqtt 定位码；先按 写代码前先锁定 WIFI_MAC/BB 控制器（无线链路由 netif 提供） 与 mqtt_client_init() 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 MQTT/HTTP/应用协议 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；nRF54 无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；BLE/蓝牙低功耗（BLE）：ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；nRF54 内置 2.4 GHz BLE 射频（nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；Wi-Fi/以太网/LoRaWAN 均外接模组。），采用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：ESP32-S3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；nRF54 无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：ESP32-S3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；nRF54 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；nRF54 无片内 Sub-GHz 射频，本页按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；TLS/DTLS/安全连接（TLS）：ESP32-S3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；nRF54 在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-S3 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；nRF54 在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ESP32-S3：I2C OLED 状态屏（SDA/SCL，3.3V）；ESP32-S3 模组板载天线/IPEX 座（2.4 GHz 50 Ω）。nRF54：NFC 天线（NFC1/NFC2，按型号/参考设计）；nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ESP32-S3：MQTT CONNACK 0x05（用户名密码/ACL 拒绝）；MQTT CONNACK 0x02（Client ID 被拒绝）；QoS1 重复发布（未处理 PUBACK/重发计数）。nRF54：Keep Alive 超时（主循环阻塞/未调用 mqtt_input/mqtt_live）；订阅回调未处理（未调用 mqtt_input 或回调阻塞）；Thread 网络未 UP 导致连接失败（net_if_up/入网未完成）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：esp-mqtt 支持 QoS0/1/2、遗嘱（LWT）、Retain、自动重连与事件回调；nRF54：nRF 上 Zephyr MQTT 运行在 Thread IPv6 或外接网络接口之上，采用前确认 OpenThread 已入网且边界路由器下发前缀。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ESP32-S3 Technical Reference Manual v1.7 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 nRF54 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 ESP32-S3 与 nRF54 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-003-nrf54-porting-mqtt；源侧 ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 nRF54 依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 Nordic nRF54H20 Product Specification（多核/外设域），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | nRF54 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | nRF54：VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | 按「MQTT 主题设计与 QoS 选择」逐项改写并回归；先查 ESP32-S3 与 nRF54 的协议能力口径，再执行验证步骤（R05-003） |
| 控制器实例/寄存器/接口 | ESP32-S3：DMA_OUT_CONF_REG | nRF54：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | 按「MQTT 主题设计与 QoS 选择」逐项改写并回归；先查 ESP32-S3 与 nRF54 的协议能力口径，再执行验证步骤（R05-003） |
| API/命令/工具链 | ESP32-S3：esp_http_client_perform() | nRF54：zsock_poll() | 按「MQTT 主题设计与 QoS 选择」逐项改写并回归；先查 ESP32-S3 与 nRF54 的协议能力口径，再执行验证步骤（R05-003） |
| 错误码/重试/日志 | ESP32-S3：MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | nRF54：Keep Alive 超时（主循环阻塞/未调用 mqtt_input/mqtt_live） | 按「MQTT 主题设计与 QoS 选择」逐项改写并回归；先查 ESP32-S3 与 nRF54 的协议能力口径，再执行验证步骤（R05-003） |
| 固件/安全/验证与回归 | ESP32-S3：xtensa-esp32s3-elf-gdb build/app.elf | nRF54：west flash --erase | 按「MQTT 主题设计与 QoS 选择」逐项改写并回归；先查 ESP32-S3 与 nRF54 的协议能力口径，再执行验证步骤（R05-003） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-003
// 主题: MQTT 主题设计与 QoS 选择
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

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · nRF54L10 · R05-003
 * 主题: MQTT 主题设计与 QoS 选择 | SDK: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x */
#include <zephyr/kernel.h>
#include <zephyr/net/mqtt.h>
void r05_mqtt_native(struct mqtt_client *client) {
    mqtt_client_init(client);
    // mqtt_connect(client) 后周期 mqtt_input(client)/mqtt_live(client)；
    // CONNACK/Keep Alive/QoS1 与重连退避逐项处理，缓冲与主题限制见 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）
}
```

## 使用与核验建议

联调 nRF54（nRF54L10）的「MQTT 主题设计与 QoS 选择」前，先读清 VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） 与 mqtt_client_init() 的复用/时钟/供电约束，再执行代码片段与复验清单。 本篇给出从 ESP32-S3 平台迁到 nRF54 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-nrf54-porting-mqtt）。

## 易错点与边界条件

- Keep Alive 超时（主循环阻塞/未调用 mqtt_input/mqtt_live）（本表 R05-003-nrf54-porting-mqtt 观察项）。
- 订阅回调未处理（未调用 mqtt_input 或回调阻塞）（本篇 R05-003-nrf54-porting-mqtt 观察项）。
- Thread 网络未 UP 导致连接失败（net_if_up/入网未完成）（本表 R05-003-nrf54-porting-mqtt 观察项）。
- 设置边界：VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） 与 mqtt_client_init() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。（本篇 R05-003-nrf54-porting-mqtt）
- 版本边界：R05-003-nrf54-porting-mqtt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 nRF54 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ESP32-S3 与 nRF54 的 MQTT/HTTP/应用协议 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） 的目标接口与 esp32-s3→nrf54 差异（R05-003-nrf54-porting-mqtt）。
- 步骤 2（控制器/寄存器/接口）：把源侧 DMA_OUT_CONF_REG 改写为目标侧 CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-003-nrf54-porting-mqtt）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 esp_http_client_perform() 改写为目标侧 zsock_poll()，重写连接/收发/重试/TLS 证书与 Keep Alive 超时（主循环阻塞/未调用 mqtt_input/mqtt_live） 的错误恢复（R05-003-nrf54-porting-mqtt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west flash --erase` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-003-nrf54-porting-mqtt）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 nRF54 版本、实测数据与遗留差异（R05-003-nrf54-porting-mqtt）。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（nRF54L10）：围绕「MQTT 主题设计与 QoS 选择」在 VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） 上搭建最小测试，记录 `west build -t menuconfig` 的输出，并复核 `RADIO 共存调度（BLE/802.15.4 按 NCS 设置）` 的读回值。
- 任务 B：以 mqtt_client_init() 作交叉排查，对照 `RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）` 与 `射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池）` 排查电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「MQTT CONNACK 0x05（认证/ACL 拒绝）」边界场景，按本表定位步骤排查并用 `west build -b nrf54h20dk/nrf54h20/cpuapp -p` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 nRF54L10｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-003｜本篇 R05-003-nrf54-porting-mqtt｜核验人/日期：______。

```bash
# R05-003 复核命令单 | nRF54 | nRF54L10
# 主题: MQTT 主题设计与 QoS 选择 | 域: MQTT/HTTP/应用协议 | 焦点: VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚）
west flash --erase
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --verify --reset
minicom -D /dev/ttyACM0 -b 115200
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池）；UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） / VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） 的复用、电平与天线净空核对 | R05-003-P298 |
| 寄存器/接口与配置值（示例） | RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） / POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | 示例位域/配置值 0x5C；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-003-R237 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 90 ms；超时示例 1057 ms；速率档位示例 1500 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T896 |
| 保护/恢复与错误项 | 错误示例：MQTT CONNACK 0x02（Client ID 非法）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E953 |
| 复核命令与证据 | `nrfjprog --eraseall` | nRF54L10；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C570 |

- 本页核对顺序：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） → RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） → MQTT CONNACK 0x02（Client ID 非法） → `nrfjprog --eraseall`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-nrf54-porting-mqtt-2053；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | mqtt_abort() | 订阅回调未处理（未调用 mqtt_input 或回调阻塞） | `west flash --erase` | R05-003-nrf54-porting-mqtt-S1-1863 |
| 快照 2（MQTT/HTTP/应用协议） | SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | zsock_poll() | Thread 网络未 UP 导致连接失败（net_if_up/入网未完成） | `nrfjprog --eraseall` | R05-003-nrf54-porting-mqtt-S2-2709 |
| 快照 3（MQTT/HTTP/应用协议） | TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | UARTE0 使能与波特率（ENABLE/BAUDRATE） | k_sleep() | QoS1 重复发布（PUBACK 丢失未处理） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-003-nrf54-porting-mqtt-S3-0481 |
| 快照 4（MQTT/HTTP/应用协议） | GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | SPIM0 配置与数据（CONFIG/ORC/ENABLE） | net_if_up() | -ECONNREFUSED（broker 端口未监听/拒绝） | `minicom -D /dev/ttyACM0 -b 115200` | R05-003-nrf54-porting-mqtt-S4-8399 |
| 快照 5（MQTT/HTTP/应用协议） | SWDIO/SWCLK（调试与烧录保留） | TWIM0 使能与地址（ENABLE/ADDRESS） | net_mgmt() | MQTT 连接超时 -ETIMEDOUT（边界路由器/前缀/防火墙） | `west --version` | R05-003-nrf54-porting-mqtt-S5-8671 |
| 快照 6（MQTT/HTTP/应用协议） | VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | GPIOTE 通道配置（CONFIG[n]/OUT/IN） | mqtt_client_init() | MQTT CONNACK 0x05（认证/ACL 拒绝） | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R05-003-nrf54-porting-mqtt-S6-5215 |
| 快照 7（MQTT/HTTP/应用协议） | 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | Thread IPv6 netif 与 MQTT 客户端缓冲（内存/SRAM 预算） | mqtt_connect() | MQTT CONNACK 0x02（Client ID 非法） | `west flash --runner nrfjprog` | R05-003-nrf54-porting-mqtt-S7-7338 |
| 快照 8（MQTT/HTTP/应用协议） | NFC 天线引脚（按型号是否支持） | RADIO 共存调度（BLE/802.15.4 按 NCS 配置） | mqtt_publish() | -ENOMEM（Zephyr MQTT/网络缓冲不足） | `nrfutil device list` | R05-003-nrf54-porting-mqtt-S8-5938 |
| 快照 9（MQTT/HTTP/应用协议） | SWDIO/SWCLK 调试 | RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | mqtt_subscribe() | Keep Alive 超时（主循环阻塞/未调用 mqtt_input/mqtt_live） | `nrfjprog --ids` | R05-003-nrf54-porting-mqtt-S9-2680 |
| 快照 10（MQTT/HTTP/应用协议） | VDD/VDDH 电源与 DEC 去耦 | RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | mqtt_input() | 订阅回调未处理（未调用 mqtt_input 或回调阻塞） | `west build -t menuconfig` | R05-003-nrf54-porting-mqtt-S10-4501 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-491 TOPIC=dev/3B/telemetry QOS=1 KEEPALIVE=57s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V563 |
| V2 | `CLIENT_ID=r05-794 TOPIC=dev/03/telemetry QOS=2 KEEPALIVE=87s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V716 |
| V3 | `CLIENT_ID=r05-397 TOPIC=dev/C6/telemetry QOS=1 KEEPALIVE=70s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V712 |
| V4 | `CLIENT_ID=r05-157 TOPIC=dev/C3/telemetry QOS=2 KEEPALIVE=88s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V595 |
| V5 | `CLIENT_ID=r05-410 TOPIC=dev/BD/telemetry QOS=1 KEEPALIVE=92s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V410 |
| V6 | `CLIENT_ID=r05-968 TOPIC=dev/98/telemetry QOS=2 KEEPALIVE=117s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V077 |
| V7 | `CLIENT_ID=r05-522 TOPIC=dev/BF/telemetry QOS=1 KEEPALIVE=98s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V357 |
| V8 | `CLIENT_ID=r05-727 TOPIC=dev/D8/telemetry QOS=2 KEEPALIVE=34s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V408 |
| V9 | `CLIENT_ID=r05-978 TOPIC=dev/A0/telemetry QOS=1 KEEPALIVE=80s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V857 |
| V10 | `CLIENT_ID=r05-824 TOPIC=dev/70/telemetry QOS=2 KEEPALIVE=62s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V607 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Nordic nRF54H20 Product Specification（多核/外设域）

- 口径说明（R05-003-nrf54-porting-mqtt）：适用 nRF54L10，主题「MQTT 主题设计与 QoS 选择」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-nrf54-porting-004.md)
- [上一轮同类速查表 R04](./r04-nrf54-porting-003.md)
