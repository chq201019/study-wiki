---
title: "跨平台工具链命令｜ESP32 classic ↔ nRF54 模块接线速查表：MQTT 断线重连与退避（ESP32 classic ↔ nRF54 · R05-001）"
description: "ESP32 classic ↔ nRF54 模块接线速查表：MQTT 断线重连与退避；适用 ESP32 classic ↔ nRF54 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-toolchain"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-toolchain"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ nRF54 / ESP32 classic ↔ nRF54 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
---

# 跨平台工具链命令｜ESP32 classic ↔ nRF54 模块接线速查表：MQTT 断线重连与退避（ESP32 classic ↔ nRF54 · R05-001）

> **适用型号/版本**：ESP32 classic ↔ nRF54（代表：ESP32 classic ↔ nRF54）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-cross-toolchain-wiring-mqtt

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF54
- 芯片/内核：Xtensa LX6 双核 240 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：MQTT 断线重连与退避
- 能力口径A：ESP32 classic 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 能力口径B：nRF54 的 MQTT/HTTP/应用协议 在 Zephyr/OpenThread IPv6 上使用原生 MQTT/mbedTLS/socket 协议栈实现。
- 表型/平台组：模块接线（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本页编号：R05-001-cross-toolchain-wiring-mqtt

## 12 个核心要点

1. **跨平台对照范围｜跨平台工具链命令：ESP32 classic ↔ nRF54**：本页比较 ESP32 classic 与 nRF54 在「MQTT 断线重连与退避」（MQTT/HTTP/应用协议）上的真实差异，核验日期 2026-12-16，本篇编号 R05-001-cross-toolchain-wiring-mqtt；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32 classic：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调。（ESP32 classic 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；nRF54：在 Zephyr + OpenThread/Thread 网络接口上运行 MQTT 客户端（Zephyr mqtt_client API），经边界路由器访问 broker；BLE 侧可做网关桥接。MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理。（nRF54 的 MQTT/HTTP/应用协议 在 Zephyr/OpenThread IPv6 上采用原生 MQTT/mbedTLS/socket 协议栈实现。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） 与 Keep Alive 超时（主循环阻塞/未调用 mqtt_input/mqtt_live） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32 classic：GPIO2（strapping，下载模式需注意）；GPIO12（strapping，Flash 电压选择，上电勿拉高）。nRF54：SWDIO/SWCLK（调试与烧录保留）；VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：ESP32 classic：SPI_USER_REG；DMA_OUT_CONF_REG；DMA_IN_CONF_REG。nRF54：TWIM0 使能与地址（ENABLE/ADDRESS）；GPIOTE 通道设置（CONFIG[n]/OUT/IN）；Thread IPv6 netif 与 MQTT 客户端缓冲（内存/SRAM 预算）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32 classic：esp_http_client_init()；esp_http_client_perform()；命令 `esptool.py --chip esp32 chip_id`。nRF54：mqtt_abort()；zsock_poll()；命令 `nrfjprog --ids`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「MQTT 断线重连与退避」维度并列出 ESP32 classic 与 nRF54 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32 classic 侧与 nRF54 侧两份最小示例，查验卡/快照/示例向量均带 R05-001-cross-toolchain-wiring-mqtt 定位码；实板测试重点 eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） 与 Keep Alive 超时（主循环阻塞/未调用 mqtt_input/mqtt_live） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 MQTT/HTTP/应用协议 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；nRF54 无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；BLE/蓝牙低功耗（BLE）：ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；nRF54 内置 2.4 GHz BLE 射频（nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；Wi-Fi/以太网/LoRaWAN 均外接模组。），采用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；nRF54 无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：ESP32 classic 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；nRF54 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；nRF54 无片内 Sub-GHz 射频，本页按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；TLS/DTLS/安全连接（TLS）：ESP32 classic 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；nRF54 在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32 classic 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；nRF54 在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32 classic：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）。nRF54：W5500 SPI 以太网模块（SPIM + CS/INT）；ESP-AT Wi-Fi 模组（UARTE TX/RX）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32 classic：ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限）；MQTT CONNACK 0x05（用户名密码/ACL 拒绝）；MQTT CONNACK 0x02（Client ID 被拒绝）。nRF54：-ENOMEM（Zephyr MQTT/网络缓冲不足）；Keep Alive 超时（主循环阻塞/未调用 mqtt_input/mqtt_live）；订阅回调未处理（未调用 mqtt_input 或回调阻塞）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32 classic 的 `esptool.py --chip esp32 read_mac` 与 nRF54 的 `west build -t menuconfig` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32 classic：订阅主题运用层级与通配符（+ 单层、# 多层）并校验权限；MQTT over TLS 配 8883 与 CA 证书/主机名校验，重连退避防止惊群，抓包可看 CONNECT/CONNACK/PUBLISH/PUBACK。nRF54：BLE/802.15.4 共存按 NCS 设定分时，内存紧张时限制主题长度与并发会话；若无 Thread 边界路由器，可运用外接 ESP-AT 网关的 AT+MQTT* 指令作为替代方案。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32 classic 迁到 nRF54 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 nRF54 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-001-cross-toolchain-wiring-mqtt；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，nRF54 根据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 Nordic nRF54H20 Product Specification（多核/外设域）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF54 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 模块与天线 | ESP32 classic：GPIO2（strapping，下载模式需注意） | nRF54：SWDIO/SWCLK（调试与烧录保留） | ESP32 classic 与 nRF54 的差异：订阅主题使用层级与通配符（+ 单层、# 多层）并校验权限；BLE/802.15.4 共存按 NCS 配置分时，内存紧张时限制主题长度与并发会话；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（MQTT 断线重连与退避）。 |
| 总线接线 | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | nRF54：VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | ESP32 classic 与 nRF54 的差异：MQTT over TLS 配 8883 与 CA 证书/主机名校验，重连退避避免惊群，抓包可看 CONNECT/CONNACK/PUBLISH/PUBACK；若无 Thread 边界路由器，可使用外接 ESP-AT 网关的 AT+MQTT* 指令作为替代方案；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（MQTT 断线重连与退避）。 |
| 供电/电平/共地 | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | nRF54：外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | ESP32 classic 与 nRF54 的差异：esp-mqtt 支持 QoS0/1/2、遗嘱（LWT）、Retain、自动重连与事件回调；nRF 上 Zephyr MQTT 运行在 Thread IPv6 或外接网络接口之上，使用前确保 OpenThread 已入网且边界路由器下发前缀；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（MQTT 断线重连与退避）。 |
| 保护/隔离/匹配 | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | nRF54：NFC 天线引脚（按型号是否支持） | ESP32 classic 与 nRF54 的差异：客户端 ID 需全局唯一，Keep Alive 60 s 常为折中；初始化 mqtt_client_init → mqtt_connect，周期驱动 mqtt_input/mqtt_live，发布/订阅处理 QoS 与 CONNACK；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（MQTT 断线重连与退避）。 |
| 测量/抓包/验证点 | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | nRF54：SWDIO/SWCLK 调试 | ESP32 classic 与 nRF54 的差异：发布负载大小受 outbox 与网络缓冲限制，大包应分片或改用 HTTP；Client ID 全局唯一，Keep Alive 与重连退避避免 broker 踢线；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（MQTT 断线重连与退避）。 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-001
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

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · nRF54 · R05-001
 * 主题: MQTT 断线重连与退避 | SDK: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x */
#include <zephyr/kernel.h>
#include <zephyr/net/mqtt.h>
void r05_mqtt_native(struct mqtt_client *client) {
    mqtt_client_init(client);
    // mqtt_connect(client) 后周期 mqtt_input(client)/mqtt_live(client)；
    // CONNACK/Keep Alive/QoS1 与重连退避逐项处理，缓冲与主题限制见 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）
}
```

## 使用与核验建议

处理 ESP32 classic ↔ nRF54（ESP32 classic ↔ nRF54）的「MQTT 断线重连与退避」时，把 nRF54：NFC 天线引脚（按型号是否支持） 作为入口、ESP32 classic：esp_mqtt_client_subscribe() 作为交叉排查项，按对照表与代码片段做最小联调。 本页为跨平台对照，涉及 ESP32 classic 与 nRF54；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-001-cross-toolchain-wiring-mqtt）。

## 易错点与边界条件

- nRF54：MQTT CONNACK 0x05（认证/ACL 拒绝）（本表 R05-001-cross-toolchain-wiring-mqtt 观察项）。
- nRF54：MQTT CONNACK 0x02（Client ID 非法）（本篇 R05-001-cross-toolchain-wiring-mqtt 观察项）。
- nRF54：-ENOMEM（Zephyr MQTT/网络缓冲不足）（本篇 R05-001-cross-toolchain-wiring-mqtt 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 nRF54：NFC 天线引脚（按型号是否支持） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册查验，实板异常先断电量测再上电。（本篇 R05-001-cross-toolchain-wiring-mqtt）
- 版本边界：R05-001-cross-toolchain-wiring-mqtt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF54；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-001-cross-toolchain-wiring-mqtt 迁移前先核对「MQTT 断线重连与退避」涉及的 MQTT/HTTP/应用协议 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 nRF54：NFC 天线引脚（按型号是否支持） 与 ESP32 classic：esp_mqtt_client_subscribe()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（ESP32 classic ↔ nRF54）：围绕「MQTT 断线重连与退避」在 nRF54：NFC 天线引脚（按型号是否支持） 上搭建最小复验，记录 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设置` 的输出，并复核 `nRF54：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT）` 的读回值。
- 任务 B：以 ESP32 classic：esp_mqtt_client_subscribe() 作交叉查验，对照 `nRF54：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR）` 与 `ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高）` 查验电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「ESP32 classic：ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限）」边界场景，按本表定位步骤排查并用 `idf.py size-components` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32 classic ↔ nRF54｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-001｜本篇 R05-001-cross-toolchain-wiring-mqtt｜核验人/日期：______。

```bash
# R05-001 复核命令单 | ESP32 classic ↔ nRF54 | ESP32 classic ↔ nRF54
# 主题: MQTT 断线重连与退避 | 域: MQTT/HTTP/应用协议 | 焦点: nRF54：NFC 天线引脚（按型号是否支持）
idf.py set-target esp32
west build -p always
west flash --erase
nrfjprog --eraseall
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高）；ESP32 classic：GPIO34（仅输入 ADC1_CH6） | ESP32 classic：eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） / nRF54：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） 的复用、电平与天线净空核对 | R05-001-P101 |
| 寄存器/接口与配置值（示例） | ESP32 classic：SPI_CMD_REG / ESP32 classic：DMA_OUT_CONF_REG | 示例位域/配置值 0x43；按 ESP32 Technical Reference Manual v5.3 读回 | R05-001-R412 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 78 ms；超时示例 899 ms；速率档位示例 2000 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T871 |
| 保护/恢复与错误项 | 错误示例：nRF54：MQTT CONNACK 0x02（Client ID 非法）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E149 |
| 复核命令与证据 | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | ESP32 classic ↔ nRF54；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C601 |

- 本页核对顺序：ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） → ESP32 classic：SPI_CMD_REG → nRF54：MQTT CONNACK 0x02（Client ID 非法） → `nrfjprog --program build/zephyr/zephyr.hex --verify --reset`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-cross-toolchain-wiring-mqtt-6520；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 nRF54：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | ESP32 classic：DMA_OUT_CONF_REG | nRF54：net_mgmt() | ESP32 classic：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-001-cross-toolchain-wiring-mqtt-S1-6381 |
| 快照 2（MQTT/HTTP/应用协议） | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | nRF54：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | nRF54：mqtt_client_init() | ESP32 classic：ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限） | `idf.py -p /dev/ttyACM0 monitor` | R05-001-cross-toolchain-wiring-mqtt-S2-5449 |
| 快照 3（MQTT/HTTP/应用协议） | nRF54：NFC 天线引脚（按型号是否支持） | nRF54：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | nRF54：mqtt_connect() | nRF54：MQTT 连接超时 -ETIMEDOUT（边界路由器/前缀/防火墙） | `idf.py size-components` | R05-001-cross-toolchain-wiring-mqtt-S3-7973 |
| 快照 4（MQTT/HTTP/应用协议） | nRF54：SWDIO/SWCLK 调试 | nRF54：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | nRF54：mqtt_publish() | nRF54：MQTT CONNACK 0x05（认证/ACL 拒绝） | `idf.py --version` | R05-001-cross-toolchain-wiring-mqtt-S4-4929 |
| 快照 5（MQTT/HTTP/应用协议） | nRF54：VDD/VDDH 电源与 DEC 去耦 | nRF54：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | ESP32 classic：esp_mqtt_client_init() | nRF54：MQTT CONNACK 0x02（Client ID 非法） | `idf.py set-target esp32` | R05-001-cross-toolchain-wiring-mqtt-S5-5209 |
| 快照 6（MQTT/HTTP/应用协议） | nRF54：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | nRF54：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | ESP32 classic：esp_mqtt_client_register_event() | nRF54：-ENOMEM（Zephyr MQTT/网络缓冲不足） | `west build -p always` | R05-001-cross-toolchain-wiring-mqtt-S6-9329 |
| 快照 7（MQTT/HTTP/应用协议） | nRF54：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | ESP32 classic：WIFI_MAC/BB 控制器（无线链路由 netif 提供） | ESP32 classic：esp_mqtt_client_start() | ESP32 classic：ESP_ERR_MQTT_NO_FREE_CLIENT（客户端句柄耗尽） | `west flash --erase` | R05-001-cross-toolchain-wiring-mqtt-S7-1783 |
| 快照 8（MQTT/HTTP/应用协议） | nRF54：UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | ESP32 classic：eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） | ESP32 classic：esp_mqtt_client_publish() | ESP32 classic：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败） | `nrfjprog --eraseall` | R05-001-cross-toolchain-wiring-mqtt-S8-1816 |
| 快照 9（MQTT/HTTP/应用协议） | ESP32 classic：GPIO0（strapping/BOOT，上拉） | ESP32 classic：SPI_CMD_REG | ESP32 classic：esp_mqtt_client_subscribe() | ESP32 classic：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-001-cross-toolchain-wiring-mqtt-S9-6462 |
| 快照 10（MQTT/HTTP/应用协议） | ESP32 classic：GPIO2（strapping，下载模式需注意） | ESP32 classic：SPI_USER_REG | nRF54：net_if_up() | ESP32 classic：ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限） | `minicom -D /dev/ttyACM0 -b 115200` | R05-001-cross-toolchain-wiring-mqtt-S10-7776 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-264 TOPIC=dev/9F/telemetry QOS=1 KEEPALIVE=63s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V858 |
| V2 | `CLIENT_ID=r05-277 TOPIC=dev/20/telemetry QOS=2 KEEPALIVE=59s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V205 |
| V3 | `CLIENT_ID=r05-583 TOPIC=dev/12/telemetry QOS=1 KEEPALIVE=79s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V859 |
| V4 | `CLIENT_ID=r05-489 TOPIC=dev/7A/telemetry QOS=2 KEEPALIVE=49s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V035 |
| V5 | `CLIENT_ID=r05-419 TOPIC=dev/64/telemetry QOS=1 KEEPALIVE=82s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V131 |
| V6 | `CLIENT_ID=r05-299 TOPIC=dev/9A/telemetry QOS=2 KEEPALIVE=119s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V735 |
| V7 | `CLIENT_ID=r05-782 TOPIC=dev/94/telemetry QOS=1 KEEPALIVE=101s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V767 |
| V8 | `CLIENT_ID=r05-639 TOPIC=dev/66/telemetry QOS=2 KEEPALIVE=42s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V098 |
| V9 | `CLIENT_ID=r05-711 TOPIC=dev/2E/telemetry QOS=1 KEEPALIVE=60s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V053 |
| V10 | `CLIENT_ID=r05-742 TOPIC=dev/21/telemetry QOS=2 KEEPALIVE=37s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V708 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Nordic nRF54H20 Product Specification（多核/外设域）

- 口径说明（R05-001-cross-toolchain-wiring-mqtt）：适用 ESP32 classic ↔ nRF54，主题「MQTT 断线重连与退避」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-cross-toolchain-wiring-002.md)
- [上一轮同类速查表 R04](./r04-cross-toolchain-wiring-001.md)
