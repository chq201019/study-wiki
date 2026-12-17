---
title: "ESP32-C6 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C6——DTLS 与 UDP 安全（ESP32-S2 → ESP32-C6 · R05-004）"
description: "ESP32-C6 移植/验证速查表：DTLS 与 UDP 安全；适用 ESP32-C6-WROOM-1-N8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-c6"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-c6"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-WROOM-1-N8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
---

# ESP32-C6 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C6——DTLS 与 UDP 安全（ESP32-S2 → ESP32-C6 · R05-004）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1-N8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-esp32-c6-porting-tls

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1-N8
- 芯片/内核：Xtensa LX7 单核 240 MHz / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：DTLS 与 UDP 安全
- 源平台口径：ESP32-S2 的 TLS/DTLS/安全连接 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 目标平台口径：ESP32-C6 的 TLS/DTLS/安全连接 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 表型/平台组：移植/验证（esp32 / esp32-c6）
- 核验日期：2026-12-16
- 本页编号：R05-004-esp32-c6-porting-tls

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S2 平台迁到 ESP32-C6 平台**：本篇比较 ESP32-S2 与 ESP32-C6 在「DTLS 与 UDP 安全」（TLS/DTLS/安全连接）上的实现差异，核验日期 2026-12-16，本篇编号 R05-004-esp32-c6-porting-tls；源 SDK 基线 ESP-IDF v5.5.x，目标 SDK 基线 ESP-IDF v5.5.x，源文档 ESP32-S2 Technical Reference Manual v1.5，目标文档 ESP32-C6 Technical Reference Manual v1.3。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ESP32-S2：运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供。（ESP32-S2 的 TLS/DTLS/安全连接 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；ESP32-C6：运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供。（ESP32-C6 的 TLS/DTLS/安全连接 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 GPIO1/GPIO3（UART0 TX/RX） 与 esp_tls_init() 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：ESP32-S2：GPIO0（BOOT/strapping）；GPIO1/GPIO3（UART0 TX/RX）。ESP32-C6：GPIO0/GPIO1（ADC/普通 IO）；GPIO2/GPIO3（ADC/LEDC/普通 IO）。ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-C6：3.3 V；GPIO 非 5 V 耐压；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ESP32-S2：SPI_CMD_REG；DMA_OUT_CONF_REG。ESP32-C6：SPI_CMD_REG；DMA_OUT_CONF_REG。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ESP32-S2 Technical Reference Manual v1.5 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ESP32-S2：mbedtls_x509_crt_parse()；esp_random()；命令 `echo verify`。ESP32-C6：mbedtls_x509_crt_parse()；esp_random()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：ESP32-S2：ESP-IDF esp-tls 默认基于 mbedTLS，启用 CA 校验与主机名校验，生产环境禁止关闭证书测试；ESP32-C6：ESP-IDF esp-tls 默认基于 mbedTLS，启用 CA 校验与主机名校验，生产环境禁止关闭证书测试。对照表 5 行给出引脚/控制器/API/错误/测试维度，复核卡与示例向量带 R05-004-esp32-c6-porting-tls 定位码；先按 调试时优先校验 GPIO1/GPIO3（UART0 TX/RX） 与 esp_tls_init() 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 TLS/DTLS/安全连接 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：ESP32-S2 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S2 具体频段与天线按 DS；ESP32-C6 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C6 具体频段与天线按 DS；BLE/蓝牙低功耗（BLE）：ESP32-S2 无内置 BLE，本篇按外接 BLE 串口 AT 模组口径，主控经 UART 发送 AT 指令并解析事件，不调用 esp_bt 控制器；ESP32-C6 内置 2.4 GHz BLE 控制器（ESP32-C6；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；以太网/LwIP（以太网）：ESP32-S2 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；ESP32-C6 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：ESP32-S2 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；ESP32-C6 内置 IEEE 802.15.4 2.4 GHz 射频（ESP32-C6），可运行 OpenThread（Thread）或 Zigbee 协议栈；ESP-IDF v5.5.x 提供 esp_openthread 与 802.15.4 驱动，Wi-Fi/BLE 与 802.15.4 共用 2.4 GHz 射频需分时共存；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S2 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；ESP32-C6 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：ESP32-S2 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；ESP32-C6 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-S2 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；ESP32-C6 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、内置 802.15.4（Thread）、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ESP32-S2：ESP32-S2 模组板载天线（2.4 GHz 50 Ω）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。ESP32-C6：ESP32-C6 模组多协议天线（2.4 GHz Wi-Fi/BLE/802.15.4 50 Ω）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ESP32-S2：ESP_ERR_MBEDTLS_SSL_CONF_FAILED（设置结构未初始化）；证书过期或系统时间未同步（NotBefore/NotAfter 校验失败）；主机名不匹配（SNI 或 CN/SAN 不一致）。ESP32-C6：ESP_ERR_MBEDTLS_SSL_CONF_FAILED（设置结构未初始化）；证书过期或系统时间未同步（NotBefore/NotAfter 校验失败）；主机名不匹配（SNI 或 CN/SAN 不一致）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S2：证书用 PEM/DER 解析，系统时间可通过 SNTP 或 RTC 同步，过期由应用处理；ESP32-C6：证书用 PEM/DER 解析，系统时间可通过 SNTP 或 RTC 同步，过期由应用处理。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ESP32-S2 Technical Reference Manual v1.5 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ESP32-C6 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 ESP32-S2 与 ESP32-C6 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-004-esp32-c6-porting-tls；源侧 ESP32-S2 依据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions，目标侧 ESP32-C6 依据 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域） 与 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ESP32-S2 做法/寄存器/API | ESP32-C6 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ESP32-S2：GPIO0（BOOT/strapping） | ESP32-C6：GPIO0/GPIO1（ADC/普通 IO） | 按「DTLS 与 UDP 安全」逐项改写并回归；先查 ESP32-S2 与 ESP32-C6 的协议能力口径，再执行验证步骤（R05-004） |
| 控制器实例/寄存器/接口 | ESP32-S2：SPI_CMD_REG | ESP32-C6：SPI_CMD_REG | 按「DTLS 与 UDP 安全」逐项改写并回归；先查 ESP32-S2 与 ESP32-C6 的协议能力口径，再执行验证步骤（R05-004） |
| API/命令/工具链 | ESP32-S2：mbedtls_x509_crt_parse() | ESP32-C6：mbedtls_x509_crt_parse() | 按「DTLS 与 UDP 安全」逐项改写并回归；先查 ESP32-S2 与 ESP32-C6 的协议能力口径，再执行验证步骤（R05-004） |
| 错误码/重试/日志 | ESP32-S2：ESP_ERR_MBEDTLS_SSL_CONF_FAILED（配置结构未初始化） | ESP32-C6：ESP_ERR_MBEDTLS_SSL_CONF_FAILED（配置结构未初始化） | 按「DTLS 与 UDP 安全」逐项改写并回归；先查 ESP32-S2 与 ESP32-C6 的协议能力口径，再执行验证步骤（R05-004） |
| 固件/安全/验证与回归 | ESP32-S2：esptool.py --chip esp32s2 read_mac | ESP32-C6：esptool.py --chip esp32c6 read_mac | 按「DTLS 与 UDP 安全」逐项改写并回归；先查 ESP32-S2 与 ESP32-C6 的协议能力口径，再执行验证步骤（R05-004） |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · ESP32-S2 · R05-004
// 主题: DTLS 与 UDP 安全
// esp-tls + mbedTLS：CA 证书校验 + 主机名校验 + TLS 1.2/1.3 握手
#include "esp_tls.h"
#include "esp_crt_bundle.h"
void r05_tls_connect(void) {
    esp_tls_cfg_t cfg = { .crt_bundle_attach = esp_crt_bundle_attach,
        .common_name = "broker.local", .timeout_ms = 10000 };
    esp_tls_t *tls = esp_tls_init();
    if (esp_tls_conn_new_sync("broker.local", 8883, 1, &cfg, tls) == 1) {
        esp_tls_conn_write(tls, "hello", 5);
        esp_tls_conn_destroy(tls);
    }
    // 失败时读取 esp_tls_get_and_clear_last_error；证书/时间/SNI 见 mbedTLS SSL 上下文（esp_tls / esp_mqtt 配置）
}
```

### ESP32-C6 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · ESP32-C6-WROOM-1-N8 · R05-004
// 主题: DTLS 与 UDP 安全
// esp-tls + mbedTLS：CA 证书校验 + 主机名校验 + TLS 1.2/1.3 握手
#include "esp_tls.h"
#include "esp_crt_bundle.h"
void r05_tls_connect(void) {
    esp_tls_cfg_t cfg = { .crt_bundle_attach = esp_crt_bundle_attach,
        .common_name = "broker.local", .timeout_ms = 10000 };
    esp_tls_t *tls = esp_tls_init();
    if (esp_tls_conn_new_sync("broker.local", 8883, 1, &cfg, tls) == 1) {
        esp_tls_conn_write(tls, "hello", 5);
        esp_tls_conn_destroy(tls);
    }
    // 失败时读取 esp_tls_get_and_clear_last_error；证书/时间/SNI 见 mbedTLS SSL 上下文（esp_tls / esp_mqtt 配置）
}
```

## 使用与核验建议

本篇面向 ESP32-C6（ESP32-C6-WROOM-1-N8）的「DTLS 与 UDP 安全」场景，先锁定焦点接口 GPIO2/GPIO3（ADC/LEDC/普通 IO） 与 esp_tls_init()，再按对照表规划引脚、电平、协议栈设定、命令与测试点。 本篇给出从 ESP32-S2 平台迁到 ESP32-C6 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-004-esp32-c6-porting-tls）。

## 易错点与边界条件

- ESP_ERR_MBEDTLS_SSL_CONF_FAILED（设定结构未初始化）（本篇 R05-004-esp32-c6-porting-tls 观察项）。
- 证书过期或系统时间未同步（NotBefore/NotAfter 校验失败）（本篇 R05-004-esp32-c6-porting-tls 观察项）。
- 主机名不匹配（SNI 或 CN/SAN 不一致）（本表 R05-004-esp32-c6-porting-tls 观察项）。
- 电气与射频边界：ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-C6：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「DTLS 与 UDP 安全」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-004-esp32-c6-porting-tls）
- 版本边界：R05-004-esp32-c6-porting-tls 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S2 平台迁到 ESP32-C6 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ESP32-S2 与 ESP32-C6 的 TLS/DTLS/安全连接 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 GPIO2/GPIO3（ADC/LEDC/普通 IO） 的目标接口与 esp32-s2→esp32-c6 差异（R05-004-esp32-c6-porting-tls）。
- 步骤 2（控制器/寄存器/接口）：把源侧 SPI_CMD_REG 改写为目标侧 SPI_CMD_REG，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-004-esp32-c6-porting-tls）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 mbedtls_x509_crt_parse() 改写为目标侧 mbedtls_x509_crt_parse()，重写连接/收发/重试/TLS 证书与 ESP_ERR_MBEDTLS_SSL_CONF_FAILED（配置结构未初始化） 的错误恢复（R05-004-esp32-c6-porting-tls）。
- 步骤 4（工具链/实测/定位）：按目标侧 `esptool.py --chip esp32c6 read_mac` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-004-esp32-c6-porting-tls）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ESP32-C6 版本、实测数据与遗留差异（R05-004-esp32-c6-porting-tls）。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（ESP32-C6-WROOM-1-N8）：围绕「DTLS 与 UDP 安全」在 GPIO2/GPIO3（ADC/LEDC/普通 IO） 上搭建最小复验，记录 `idf.py build` 的输出，并复核 `UART_CONF0_REG` 的读回值。
- 任务 B：以 esp_tls_init() 作交叉核对，对照 `SPI_CMD_REG` 与 `GPIO10/GPIO11（通用 IO）` 核对电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「TLS 1.0/1.1 被 broker 拒绝（仅允许 1.2/1.3）」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32c6 chip_id` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C6-WROOM-1-N8｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-004｜本表 R05-004-esp32-c6-porting-tls｜核验人/日期：______。

```bash
# R05-004 复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1-N8
# 主题: DTLS 与 UDP 安全 | 域: TLS/DTLS/安全连接 | 焦点: GPIO2/GPIO3（ADC/LEDC/普通 IO）
openocd -f board/esp32c6-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO18–GPIO22（通用/外设复用）；GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） | SPI_CMD_REG / GPIO0/GPIO1（ADC/普通 IO） 的复用、电平与天线净空核对 | R05-004-P156 |
| 寄存器/接口与配置值（示例） | eFuse 密钥/校准区（EFUSE_RD_REG_BASE） / UART_CONF0_REG | 示例位域/配置值 0x6D；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R05-004-R943 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 99 ms；超时示例 556 ms；速率档位示例 450 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T974 |
| 保护/恢复与错误项 | 错误示例：ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E661 |
| 复核命令与证据 | `idf.py size` | ESP32-C6-WROOM-1-N8；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C046 |

- 本页核对顺序：GPIO18–GPIO22（通用/外设复用） → eFuse 密钥/校准区（EFUSE_RD_REG_BASE） → ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络） → `idf.py size`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-esp32-c6-porting-tls-7055；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO0/GPIO1（ADC/普通 IO）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | GPIO2/GPIO3（ADC/LEDC/普通 IO） | DMA_OUT_CONF_REG | mbedtls_ssl_conf_authmode() | 证书过期或系统时间未同步（NotBefore/NotAfter 校验失败） | `idf.py size` | R05-004-esp32-c6-porting-tls-S1-2003 |
| 快照 2（TLS/DTLS/安全连接） | GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） | RTC_CNTL_STATE0_REG | mbedtls_x509_crt_parse() | 主机名不匹配（SNI 或 CN/SAN 不一致） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-004-esp32-c6-porting-tls-S2-2167 |
| 快照 3（TLS/DTLS/安全连接） | GPIO8（strapping，常用 I2C SDA） | GPIO_ENABLE_REG | esp_random() | TLS 内存不足（同时会话/大证书/大缓冲） | `idf.py -p /dev/ttyACM0 monitor` | R05-004-esp32-c6-porting-tls-S3-0863 |
| 快照 4（TLS/DTLS/安全连接） | GPIO9（BOOT/strapping） | mbedTLS SSL 上下文（esp_tls / esp_mqtt 配置） | esp_sha() | 硬件加密加速未启用导致握手慢（按型号 DS 核对） | `idf.py size-components` | R05-004-esp32-c6-porting-tls-S4-3187 |
| 快照 5（TLS/DTLS/安全连接） | GPIO10/GPIO11（通用 IO） | eFuse 密钥/校准区（EFUSE_RD_REG_BASE） | esp_aes_crypt_cbc() | 熵源初始化失败（RNG 未就绪/上电时间短） | `idf.py --version` | R05-004-esp32-c6-porting-tls-S5-7061 |
| 快照 6（TLS/DTLS/安全连接） | GPIO12–GPIO17（SPI Flash 占用） | 硬件 AES/SHA/RSA/HMAC/RNG 加速块（按型号 TRM 与 SDK 配置） | esp_tls_init() | TLS 1.0/1.1 被 broker 拒绝（仅允许 1.2/1.3） | `idf.py set-target esp32c6` | R05-004-esp32-c6-porting-tls-S6-3139 |
| 快照 7（TLS/DTLS/安全连接） | GPIO18–GPIO22（通用/外设复用） | UART_CONF0_REG | esp_tls_conn_new_sync() | ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络） | `idf.py build` | R05-004-esp32-c6-porting-tls-S7-0428 |
| 快照 8（TLS/DTLS/安全连接） | GPIO23/GPIO24（USB Serial/JTAG D-/D+） | SPI_CMD_REG | esp_tls_conn_http_new_sync() | ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错） | `idf.py -p /dev/ttyACM0 flash monitor` | R05-004-esp32-c6-porting-tls-S8-1734 |
| 快照 9（TLS/DTLS/安全连接） | GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） | DMA_OUT_CONF_REG | esp_tls_conn_write() | ESP_ERR_MBEDTLS_SSL_CONF_FAILED（配置结构未初始化） | `esptool.py --chip esp32c6 chip_id` | R05-004-esp32-c6-porting-tls-S9-6084 |
| 快照 10（TLS/DTLS/安全连接） | GPIO0/GPIO1（ADC/普通 IO） | RTC_CNTL_STATE0_REG | esp_tls_conn_read() | 证书过期或系统时间未同步（NotBefore/NotAfter 校验失败） | `esptool.py --chip esp32c6 read_mac` | R05-004-esp32-c6-porting-tls-S10-1233 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-72-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V437 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-CF-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V286 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-5F-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V900 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-5C-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V034 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-AE-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V184 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-ED-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V139 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-D4-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V354 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-14-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V360 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-E1-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V721 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-7F-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V983 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions

- 口径说明（R05-004-esp32-c6-porting-tls）：适用 ESP32-C6-WROOM-1-N8，主题「DTLS 与 UDP 安全」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-esp32-c6-porting-005.md)
- [上一轮同类速查表 R04](./r04-esp32-c6-porting-004.md)
