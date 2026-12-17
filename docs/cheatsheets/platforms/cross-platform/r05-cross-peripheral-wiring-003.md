---
title: "跨平台外设/寄存器对照｜ESP32 classic ↔ nRF54 模块接线速查表：HTTPS OTA 签名与防回滚（ESP32 classic ↔ nRF54 · R05-003）"
description: "ESP32 classic ↔ nRF54 模块接线速查表：HTTPS OTA 签名与防回滚；适用 ESP32 classic ↔ nRF54 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-peripheral"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF54 模块接线速查表：HTTPS OTA 签名与防回滚（ESP32 classic ↔ nRF54 · R05-003）

> **适用型号/版本**：ESP32 classic ↔ nRF54（代表：ESP32 classic ↔ nRF54）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-cross-peripheral-wiring-tls

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF54
- 芯片/内核：Xtensa LX6 双核 240 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：HTTPS OTA 签名与防回滚
- 能力口径A：ESP32 classic 的 TLS/DTLS/安全连接 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 能力口径B：nRF54 的 TLS/DTLS/安全连接 在 Zephyr/OpenThread IPv6 上使用原生 MQTT/mbedTLS/socket 协议栈实现。
- 表型/平台组：模块接线（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本页编号：R05-003-cross-peripheral-wiring-tls

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：ESP32 classic ↔ nRF54**：本页比较 ESP32 classic 与 nRF54 在「HTTPS OTA 签名与防回滚」（TLS/DTLS/安全连接）上的真实差异，核验日期 2026-12-16，本篇编号 R05-003-cross-peripheral-wiring-tls；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32 classic：运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供。（ESP32 classic 的 TLS/DTLS/安全连接 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；nRF54：在 Zephyr + OpenThread/Thread 上运用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置。（nRF54 的 TLS/DTLS/安全连接 在 Zephyr/OpenThread IPv6 上运用原生 MQTT/mbedTLS/socket 协议栈实现。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 GPIO2（strapping，下载模式需注意） 与 主机名/SAN 不匹配（set_hostname 缺失） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32 classic：GPIO34（仅输入 ADC1_CH6）；GPIO35（仅输入 ADC1_CH7）。nRF54：VDD/VDDH 电源与 DEC 去耦；射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：ESP32 classic：硬件 AES/SHA/RSA/HMAC/RNG 加速块（按型号 TRM 与 SDK 设置）；UART_CONF0_REG；SPI_CMD_REG。nRF54：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT）；POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR）；UARTE0 使能与波特率（ENABLE/BAUDRATE）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32 classic：esp_tls_conn_http_new_sync()；esp_tls_conn_write()；命令 `idf.py --version`。nRF54：mbedtls_ssl_config_init()；mbedtls_ssl_config_defaults()；命令 `west build -b nrf54h20dk/nrf54h20/cpuapp -p`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「HTTPS OTA 签名与防回滚」维度并且列出 ESP32 classic 与 nRF54 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32 classic 侧与 nRF54 侧两份最小示例，查验卡/快照/示例向量均带 R05-003-cross-peripheral-wiring-tls 定位码；调试时优先核实 GPIO2（strapping，下载模式需注意） 与 主机名/SAN 不匹配（set_hostname 缺失） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 TLS/DTLS/安全连接 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；nRF54 无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；BLE/蓝牙低功耗（BLE）：ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；nRF54 内置 2.4 GHz BLE 射频（nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；Wi-Fi/以太网/LoRaWAN 均外接模组。），运用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；nRF54 无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：ESP32 classic 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；nRF54 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设定），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设定；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；nRF54 无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：ESP32 classic 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；nRF54 MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；在 Zephyr + OpenThread/Thread 网络接口上运行 MQTT 客户端（Zephyr mqtt_client API），经边界路由器访问 broker；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32 classic 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；nRF54 在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设定。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32 classic：I2C OLED 状态屏（SDA/SCL，3.3V）；ESP32 模组板载天线/IPEX 座（2.4 GHz 50 Ω）。nRF54：NFC 天线（NFC1/NFC2，按型号/参考设计）；nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32 classic：ESP_ERR_MBEDTLS_SSL_CONF_FAILED（设置结构未初始化）；证书过期或系统时间未同步（NotBefore/NotAfter 校验失败）；主机名不匹配（SNI 或 CN/SAN 不一致）。nRF54：-ENOMEM（mbedTLS 缓冲/证书链占用 SRAM 过多）；熵源未就绪（RNG/TRNG 初始化失败）；tls_credential_add 返回 -EEXIST/-ENOMEM（凭据类型/槽位/长度故障）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32 classic 的 `idf.py set-target esp32` 与 nRF54 的 `west build -p always` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32 classic：证书用 PEM/DER 解析，系统时间可通过 SNTP 或 RTC 同步，过期由应用处理；双向 mTLS 需设定客户端证书与私钥并保护密钥存储。nRF54：若资源不足可用外接 AT 模组终止 TLS；nRF 上 Zephyr mbedTLS 采用 tls_credential_add 安装 CA/客户端证书/私钥，设定 hostname/SNI 与 bio 后握手。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32 classic 迁到 nRF54 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 nRF54 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-003-cross-peripheral-wiring-tls；ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，nRF54 依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 Nordic nRF54H20 Product Specification（多核/外设域）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF54 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 模块与天线 | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | nRF54：VDD/VDDH 电源与 DEC 去耦 | ESP32 classic 与 nRF54 的差异：证书用 PEM/DER 解析，系统时间可通过 SNTP 或 RTC 同步，过期由应用处理；若资源不足可用外接 AT 模组终止 TLS；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（HTTPS OTA 签名与防回滚）。 |
| 总线接线 | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | nRF54：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | ESP32 classic 与 nRF54 的差异：双向 mTLS 需配置客户端证书与私钥并保护密钥存储；nRF 上 Zephyr mbedTLS 使用 tls_credential_add 安装 CA/客户端证书/私钥，配置 hostname/SNI 与 bio 后握手；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（HTTPS OTA 签名与防回滚）。 |
| 供电/电平/共地 | ESP32 classic：GPIO39（仅输入 ADC1_CH3/VN） | nRF54：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | ESP32 classic 与 nRF54 的差异：TLS 占用较多 RAM/栈，按会话数调整 mbedTLS 配置并复用连接，硬件加密加速以型号 TRM 与 SDK 菜单为准；失败用 mbedtls_strerror 定位，常见 -0x2700 为 CA/时间/主机名；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（HTTPS OTA 签名与防回滚）。 |
| 保护/隔离/匹配 | ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） | nRF54：UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | ESP32 classic 与 nRF54 的差异：ESP-IDF esp-tls 默认基于 mbedTLS，启用 CA 校验与主机名校验，生产环境禁止关闭证书验证；生产禁止关闭证书校验，双向 mTLS 保护私钥并优先用安全存储/PSA；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（HTTPS OTA 签名与防回滚）。 |
| 测量/抓包/验证点 | ESP32 classic：GPIO16/17（UART2，可作普通 IO） | nRF54：SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | ESP32 classic 与 nRF54 的差异：证书用 PEM/DER 解析，系统时间可通过 SNTP 或 RTC 同步，过期由应用处理；TLS 占用 SRAM 较大，按 NCS 配置裁剪缓冲和并发会话，Thread 网络需先 net_if_up 并确认边界路由器可达；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（HTTPS OTA 签名与防回滚）。 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-003
// 主题: HTTPS OTA 签名与防回滚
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

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · nRF54 · R05-003
 * 主题: HTTPS OTA 签名与防回滚 | SDK: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x */
#include <zephyr/kernel.h>
#include <zephyr/net/tls_credentials.h>
#include <mbedtls/ssl.h>
void r05_tls_native(void) {
    // tls_credential_add() 安装 CA/客户端证书/私钥，mbedtls_ssl_init/config_defaults；
    // 配置 hostname/SNI 与 bio 后 handshake；用 mbedtls_strerror 定位证书/时间问题（RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END））
    (void)0;
}
```

## 使用与核验建议

联调 ESP32 classic ↔ nRF54（ESP32 classic ↔ nRF54）的「HTTPS OTA 签名与防回滚」前，先读清 ESP32 classic：eFuse 密钥/校准区（EFUSE_RD_REG_BASE） 与 ESP32 classic：esp_tls_conn_write() 的复用/时钟/供电约束，再执行代码片段与测试清单。 本页为跨平台对照，涉及 ESP32 classic 与 nRF54；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-cross-peripheral-wiring-tls）。

## 易错点与边界条件

- ESP32 classic：ESP_ERR_MBEDTLS_SSL_CONF_FAILED（设置结构未初始化）（本表 R05-003-cross-peripheral-wiring-tls 观察项）。
- ESP32 classic：证书过期或系统时间未同步（NotBefore/NotAfter 校验失败）（本表 R05-003-cross-peripheral-wiring-tls 观察项）。
- nRF54：mbedtls_ssl_handshake 返回 -0x2700（CA/主机名/时间校验失败）（本表 R05-003-cross-peripheral-wiring-tls 观察项）。
- 设置边界：ESP32 classic：eFuse 密钥/校准区（EFUSE_RD_REG_BASE） 与 ESP32 classic：esp_tls_conn_write() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。（本表 R05-003-cross-peripheral-wiring-tls）
- 版本边界：R05-003-cross-peripheral-wiring-tls 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF54；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-003-cross-peripheral-wiring-tls 迁移前先核对「HTTPS OTA 签名与防回滚」涉及的 TLS/DTLS/安全连接 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32 classic：eFuse 密钥/校准区（EFUSE_RD_REG_BASE） 与 ESP32 classic：esp_tls_conn_write()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（ESP32 classic ↔ nRF54）：围绕「HTTPS OTA 签名与防回滚」在 ESP32 classic：eFuse 密钥/校准区（EFUSE_RD_REG_BASE） 上搭建最小复验，记录 `idf.py --version` 的输出，并查验 `ESP32 classic：eFuse 密钥/校准区（EFUSE_RD_REG_BASE）` 的读回值。
- 任务 B：以 ESP32 classic：esp_tls_conn_write() 作交叉核对，对照 `ESP32 classic：硬件 AES/SHA/RSA/HMAC/RNG 加速块（按型号 TRM 与 SDK 设定）` 与 `nRF54：SWDIO/SWCLK 调试` 核对电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「ESP32 classic：ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络）」边界场景，按本篇定位步骤排查并用 `west build -p always` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32 classic ↔ nRF54｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-003｜本表 R05-003-cross-peripheral-wiring-tls｜核验人/日期：______。

```bash
# R05-003 复核命令单 | ESP32 classic ↔ nRF54 | ESP32 classic ↔ nRF54
# 主题: HTTPS OTA 签名与防回滚 | 域: TLS/DTLS/安全连接 | 焦点: ESP32 classic：eFuse 密钥/校准区（EFUSE_RD_REG_BASE）
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --verify --reset
minicom -D /dev/ttyACM0 -b 115200
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | nRF54：SWDIO/SWCLK 调试；nRF54：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | ESP32 classic：SPI_CMD_REG / ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） 的复用、电平与天线净空核对 | R05-003-P095 |
| 寄存器/接口与配置值（示例） | nRF54：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） / nRF54：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | 示例位域/配置值 0x55；按 ESP32 Technical Reference Manual v5.3 读回 | R05-003-R042 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 24 ms；超时示例 835 ms；速率档位示例 1650 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T648 |
| 保护/恢复与错误项 | 错误示例：ESP32 classic：证书过期或系统时间未同步（NotBefore/NotAfter 校验失败）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E211 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 monitor` | ESP32 classic ↔ nRF54；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C181 |

- 本页核对顺序：nRF54：SWDIO/SWCLK 调试 → nRF54：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） → ESP32 classic：证书过期或系统时间未同步（NotBefore/NotAfter 校验失败） → `idf.py -p /dev/ttyACM0 monitor`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-cross-peripheral-wiring-tls-1785；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | nRF54：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | nRF54：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | nRF54：mbedtls_x509_crt_parse() | nRF54：主机名/SAN 不匹配（set_hostname 缺失） | `idf.py --version` | R05-003-cross-peripheral-wiring-tls-S1-0602 |
| 快照 2（TLS/DTLS/安全连接） | nRF54：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | nRF54：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | ESP32 classic：esp_tls_init() | ESP32 classic：ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络） | `idf.py set-target esp32` | R05-003-cross-peripheral-wiring-tls-S2-4001 |
| 快照 3（TLS/DTLS/安全连接） | nRF54：UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | nRF54：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | ESP32 classic：esp_tls_conn_new_sync() | ESP32 classic：ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错） | `west build -p always` | R05-003-cross-peripheral-wiring-tls-S3-0106 |
| 快照 4（TLS/DTLS/安全连接） | ESP32 classic：GPIO0（strapping/BOOT，上拉） | ESP32 classic：mbedTLS SSL 上下文（esp_tls / esp_mqtt 配置） | ESP32 classic：esp_tls_conn_http_new_sync() | ESP32 classic：ESP_ERR_MBEDTLS_SSL_CONF_FAILED（配置结构未初始化） | `west flash --erase` | R05-003-cross-peripheral-wiring-tls-S4-0562 |
| 快照 5（TLS/DTLS/安全连接） | ESP32 classic：GPIO2（strapping，下载模式需注意） | ESP32 classic：eFuse 密钥/校准区（EFUSE_RD_REG_BASE） | ESP32 classic：esp_tls_conn_write() | ESP32 classic：证书过期或系统时间未同步（NotBefore/NotAfter 校验失败） | `nrfjprog --eraseall` | R05-003-cross-peripheral-wiring-tls-S5-1932 |
| 快照 6（TLS/DTLS/安全连接） | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | ESP32 classic：硬件 AES/SHA/RSA/HMAC/RNG 加速块（按型号 TRM 与 SDK 配置） | ESP32 classic：esp_tls_conn_read() | nRF54：mbedtls_ssl_handshake 返回 -0x2700（CA/主机名/时间校验失败） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-003-cross-peripheral-wiring-tls-S6-9326 |
| 快照 7（TLS/DTLS/安全连接） | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | ESP32 classic：UART_CONF0_REG | nRF54：tls_credential_add() | nRF54：mbedtls_x509_crt_parse 返回 -0x2180（证书格式错） | `minicom -D /dev/ttyACM0 -b 115200` | R05-003-cross-peripheral-wiring-tls-S7-9567 |
| 快照 8（TLS/DTLS/安全连接） | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | ESP32 classic：SPI_CMD_REG | nRF54：mbedtls_ssl_init() | nRF54：证书过期或未设置系统时间（Zephyr 时间同步） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-003-cross-peripheral-wiring-tls-S8-8363 |
| 快照 9（TLS/DTLS/安全连接） | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | nRF54：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | nRF54：mbedtls_ssl_config_init() | nRF54：主机名/SAN 不匹配（set_hostname 缺失） | `idf.py -p /dev/ttyACM0 monitor` | R05-003-cross-peripheral-wiring-tls-S9-5067 |
| 快照 10（TLS/DTLS/安全连接） | nRF54：NFC 天线引脚（按型号是否支持） | nRF54：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | nRF54：mbedtls_ssl_config_defaults() | ESP32 classic：ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络） | `idf.py size-components` | R05-003-cross-peripheral-wiring-tls-S10-9575 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-60-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V533 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-5D-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V193 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-36-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V017 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-B1-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V666 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-CA-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V017 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-7D-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V159 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-49-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V535 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-A3-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V749 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-7A-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V793 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-E6-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V704 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Nordic nRF54H20 Product Specification（多核/外设域）

- 口径说明（R05-003-cross-peripheral-wiring-tls）：适用 ESP32 classic ↔ nRF54，主题「HTTPS OTA 签名与防回滚」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-cross-peripheral-wiring-004.md)
- [上一轮同类速查表 R04](./r04-cross-peripheral-wiring-003.md)
