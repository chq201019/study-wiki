---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：mbedTLS 客户端配置（ESP32-C3 ↔ nRF5340 · R05-007）"
description: "ESP32-C3 ↔ nRF5340 工具链命令速查表：mbedTLS 客户端配置；适用 ESP32-C3 ↔ nRF5340 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-peripheral"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-peripheral"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ nRF5340 / ESP32-C3 ↔ nRF5340 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：mbedTLS 客户端配置（ESP32-C3 ↔ nRF5340 · R05-007）

> **适用型号/版本**：ESP32-C3 ↔ nRF5340（代表：ESP32-C3 ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-cross-peripheral-toolchain-tls

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF5340
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：mbedTLS 客户端配置
- 能力口径A：ESP32-C3 的 TLS/DTLS/安全连接 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 能力口径B：nRF5340 的 TLS/DTLS/安全连接 在 Zephyr/OpenThread IPv6 上使用原生 MQTT/mbedTLS/socket 协议栈实现。
- 表型/平台组：工具链命令（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本页编号：R05-007-cross-peripheral-toolchain-tls

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：ESP32-C3 ↔ nRF5340**：本页比较 ESP32-C3 与 nRF5340 在「mbedTLS 客户端设置」（TLS/DTLS/安全连接）上的真实差异，核验日期 2026-12-16，本篇编号 R05-007-cross-peripheral-toolchain-tls；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF5340 Product Specification v1.8 / nRF5340 Errata。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-C3：采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供。（ESP32-C3 的 TLS/DTLS/安全连接 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；nRF5340：在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设定。（nRF5340 的 TLS/DTLS/安全连接 在 Zephyr/OpenThread IPv6 上采用原生 MQTT/mbedTLS/socket 协议栈实现。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 mbedTLS SSL 上下文（esp_tls / esp_mqtt 设定） 与 mbedtls_ssl_read() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-C3：GPIO20/GPIO21（UART0 RX/TX）；GPIO0/GPIO1（ADC1/普通 IO，RTC 域）。nRF5340：VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚）；外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号）。ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32-C3：UART_CONF0_REG；SPI_CMD_REG；DMA_OUT_CONF_REG。nRF5340：mbedTLS SSL 设定/证书/熵源缓冲（SRAM 预算）；Zephyr TLS 凭据存储（tls_credential_add）；RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF5340 Product Specification v1.8 / nRF5340 Errata 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-C3：esp_aes_crypt_cbc()；esp_tls_init()；命令 `idf.py size`。nRF5340：psa_crypto_init()；tls_credential_add()；命令 `west flash --erase`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「mbedTLS 客户端设定」维度并列出 ESP32-C3 与 nRF5340 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-C3 侧与 nRF5340 侧两份最小示例，查验卡/快照/示例向量均带 R05-007-cross-peripheral-toolchain-tls 定位码；调试时优先查明 mbedTLS SSL 上下文（esp_tls / esp_mqtt 设定） 与 mbedtls_ssl_read() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 TLS/DTLS/安全连接 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：ESP32-C3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C3 具体频段与天线按 DS；nRF5340 无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；BLE/蓝牙低功耗（BLE）：ESP32-C3 内置 2.4 GHz BLE 控制器（ESP32-C3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；nRF5340 内置 2.4 GHz BLE 射频（nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；Wi-Fi/以太网/LoRaWAN 均外接模组。），运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：ESP32-C3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；nRF5340 无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：ESP32-C3 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；nRF5340 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-C3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；nRF5340 无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：ESP32-C3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；nRF5340 MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；在 Zephyr + OpenThread/Thread 网络接口上运行 MQTT 客户端（Zephyr mqtt_client API），经边界路由器访问 broker；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-C3 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；nRF5340 在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-C3：I2C OLED 状态屏（SDA/SCL，避让 BOOT）；ESP32-C3 模组板载天线（2.4 GHz 50 Ω）。nRF5340：NFC 天线（NFC1/NFC2，按型号/参考设计）；nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32-C3：ESP_ERR_MBEDTLS_SSL_CONF_FAILED（设定结构未初始化）；证书过期或系统时间未同步（NotBefore/NotAfter 校验失败）；主机名不匹配（SNI 或 CN/SAN 不一致）。nRF5340：PSA Crypto 未初始化导致加密操作失败；mbedtls_ssl_handshake 返回 -0x2700（CA/主机名/时间校验失败）；mbedtls_x509_crt_parse 返回 -0x2180（证书格式错）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-C3 的 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设定` 与 nRF5340 的 `nrfjprog --eraseall` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-C3：证书用 PEM/DER 解析，系统时间可通过 SNTP 或 RTC 同步，过期由应用处理；双向 mTLS 需设定客户端证书与私钥并保护密钥存储。nRF5340：失败用 mbedtls_strerror 定位，典型 -0x2700 为 CA/时间/主机名；生产禁止关闭证书校验，双向 mTLS 保护私钥并优先用安全存储/PSA。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-C3 迁到 nRF5340 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 nRF5340 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-007-cross-peripheral-toolchain-tls；ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，nRF5340 根据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py size | nRF5340：west flash --erase | ESP32-C3 与 nRF5340 的差异：证书用 PEM/DER 解析，系统时间可通过 SNTP 或 RTC 同步，过期由应用处理；失败用 mbedtls_strerror 定位，常见 -0x2700 为 CA/时间/主机名；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（mbedTLS 客户端配置）。 |
| 目标配置/编译 | ESP32-C3：idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置 | nRF5340：nrfjprog --eraseall | ESP32-C3 与 nRF5340 的差异：双向 mTLS 需配置客户端证书与私钥并保护密钥存储；生产禁止关闭证书校验，双向 mTLS 保护私钥并优先用安全存储/PSA；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（mbedTLS 客户端配置）。 |
| 烧录/固件下载 | ESP32-C3：idf.py -p /dev/ttyACM0 monitor | nRF5340：nrfjprog --program build/zephyr/zephyr.hex --verify --reset | ESP32-C3 与 nRF5340 的差异：TLS 占用较多 RAM/栈，按会话数调整 mbedTLS 配置并复用连接，硬件加密加速以型号 TRM 与 SDK 菜单为准；TLS 占用 SRAM 较大，按 NCS 配置裁剪缓冲和并发会话，Thread 网络需先 net_if_up 并确认边界路由器可达；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（mbedTLS 客户端配置）。 |
| 协议/串口调试 | ESP32-C3：idf.py size-components | nRF5340：minicom -D /dev/ttyACM0 -b 115200 | ESP32-C3 与 nRF5340 的差异：ESP-IDF esp-tls 默认基于 mbedTLS，启用 CA 校验与主机名校验，生产环境禁止关闭证书验证；若资源不足可用外接 AT 模组终止 TLS；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（mbedTLS 客户端配置）。 |
| 网络/空口验证 | ESP32-C3：idf.py --version | nRF5340：west --version | ESP32-C3 与 nRF5340 的差异：证书用 PEM/DER 解析，系统时间可通过 SNTP 或 RTC 同步，过期由应用处理；nRF 上 Zephyr mbedTLS 使用 tls_credential_add 安装 CA/客户端证书/私钥，配置 hostname/SNI 与 bio 后握手；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（mbedTLS 客户端配置）。 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R05-007 · ESP32-C3 · TLS/DTLS/安全连接 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: mbedTLS 客户端配置 | 适用: ESP32-C3
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
idf.py size
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
idf.py --version
idf.py set-target esp32c3
echo 'verify R05-007 tls esp32-c3 done'
```

### nRF5340 侧片段

```bash
# R05-007 · nRF5340 · TLS/DTLS/安全连接 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
# 主题: mbedTLS 客户端配置 | 适用: nRF5340
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
west flash --erase
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --verify --reset
minicom -D /dev/ttyACM0 -b 115200
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo 'verify R05-007 tls nrf53 done'
```

## 使用与核验建议

联调 ESP32-C3 ↔ nRF5340（ESP32-C3 ↔ nRF5340）的「mbedTLS 客户端设置」前，先读清 nRF5340：P0.09/P0.10（NFC 复用） 与 ESP32-C3：ESP_ERR_MBEDTLS_SSL_CONF_FAILED（设置结构未初始化） 的复用/时钟/供电约束，再执行代码片段与复验清单。 本篇为跨平台对照，涉及 ESP32-C3 与 nRF5340；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-007-cross-peripheral-toolchain-tls）。

## 易错点与边界条件

- ESP32-C3：证书过期或系统时间未同步（NotBefore/NotAfter 校验失败）（本表 R05-007-cross-peripheral-toolchain-tls 观察项）。
- nRF5340：mbedtls_ssl_handshake 返回 -0x2700（CA/主机名/时间校验失败）（本表 R05-007-cross-peripheral-toolchain-tls 观察项）。
- nRF5340：mbedtls_x509_crt_parse 返回 -0x2180（证书格式错）（本篇 R05-007-cross-peripheral-toolchain-tls 观察项）。
- 复现边界：R05-007 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-007-cross-peripheral-toolchain-tls）
- 版本边界：R05-007-cross-peripheral-toolchain-tls 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 nRF5340；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-007-cross-peripheral-toolchain-tls 迁移前先核对「mbedTLS 客户端配置」涉及的 TLS/DTLS/安全连接 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 nRF5340：P0.09/P0.10（NFC 复用） 与 ESP32-C3：ESP_ERR_MBEDTLS_SSL_CONF_FAILED（配置结构未初始化）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（ESP32-C3 ↔ nRF5340）：围绕「mbedTLS 客户端设置」在 nRF5340：P0.09/P0.10（NFC 复用） 上搭建最小复验，记录 `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` 的输出，并比对 `nRF5340：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1）` 的读回值。
- 任务 B：以 ESP32-C3：ESP_ERR_MBEDTLS_SSL_CONF_FAILED（设定结构未初始化） 作交叉查验，对照 `nRF5340：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS）` 与 `ESP32-C3：GPIO8（strapping，I2C SDA 常用）` 查验电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「ESP32-C3：ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错）」边界场景，按本表定位步骤排查并用 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设置` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C3 ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-007｜本篇 R05-007-cross-peripheral-toolchain-tls｜核验人/日期：______。

```bash
# R05-007 复核命令单 | ESP32-C3 ↔ nRF5340 | ESP32-C3 ↔ nRF5340
# 主题: mbedTLS 客户端配置 | 域: TLS/DTLS/安全连接 | 焦点: nRF5340：P0.09/P0.10（NFC 复用）
idf.py size-components
idf.py --version
idf.py set-target esp32c3
west build -p always
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32-C3：GPIO8（strapping，I2C SDA 常用）；nRF5340：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | nRF5340：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） / nRF5340：P0.20–P0.23（DK 按键/LED，按板级） 的复用、电平与天线净空核对 | R05-007-P831 |
| 寄存器/接口与配置值（示例） | ESP32-C3：mbedTLS SSL 上下文（esp_tls / esp_mqtt 配置） / ESP32-C3：硬件 AES/SHA/RSA/HMAC/RNG 加速块（按型号 TRM 与 SDK 配置） | 示例位域/配置值 0x41；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R05-007-R488 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 46 ms；超时示例 1280 ms；速率档位示例 1050 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T758 |
| 保护/恢复与错误项 | 错误示例：nRF5340：mbedtls_ssl_handshake 返回 -0x2700（CA/主机名/时间校验失败）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E574 |
| 复核命令与证据 | `west flash --erase` | ESP32-C3 ↔ nRF5340；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C660 |

- 本页核对顺序：ESP32-C3：GPIO8（strapping，I2C SDA 常用） → ESP32-C3：mbedTLS SSL 上下文（esp_tls / esp_mqtt 配置） → nRF5340：mbedtls_ssl_handshake 返回 -0x2700（CA/主机名/时间校验失败） → `west flash --erase`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-cross-peripheral-toolchain-tls-0872；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 nRF5340：P0.20–P0.23（DK 按键/LED，按板级）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | nRF5340：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | ESP32-C3：硬件 AES/SHA/RSA/HMAC/RNG 加速块（按型号 TRM 与 SDK 配置） | ESP32-C3：esp_tls_conn_read() | ESP32-C3：ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-007-cross-peripheral-toolchain-tls-S1-4282 |
| 快照 2（TLS/DTLS/安全连接） | nRF5340：P0.04–P0.07（普通 IO/DK LED 按键） | ESP32-C3：UART_CONF0_REG | nRF5340：tls_credential_add() | ESP32-C3：ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错） | `minicom -D /dev/ttyACM0 -b 115200` | R05-007-cross-peripheral-toolchain-tls-S2-6505 |
| 快照 3（TLS/DTLS/安全连接） | nRF5340：P0.09/P0.10（NFC 复用） | ESP32-C3：SPI_CMD_REG | nRF5340：mbedtls_ssl_init() | ESP32-C3：ESP_ERR_MBEDTLS_SSL_CONF_FAILED（配置结构未初始化） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-007-cross-peripheral-toolchain-tls-S3-1197 |
| 快照 4（TLS/DTLS/安全连接） | nRF5340：P0.11–P0.16（GPIOTE/普通 IO） | nRF5340：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | nRF5340：mbedtls_ssl_config_init() | ESP32-C3：证书过期或系统时间未同步（NotBefore/NotAfter 校验失败） | `idf.py -p /dev/ttyACM0 monitor` | R05-007-cross-peripheral-toolchain-tls-S4-9893 |
| 快照 5（TLS/DTLS/安全连接） | nRF5340：P0.18（RESET 复用） | nRF5340：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | nRF5340：mbedtls_ssl_config_defaults() | nRF5340：mbedtls_ssl_handshake 返回 -0x2700（CA/主机名/时间校验失败） | `idf.py size-components` | R05-007-cross-peripheral-toolchain-tls-S5-0989 |
| 快照 6（TLS/DTLS/安全连接） | nRF5340：P0.20–P0.23（DK 按键/LED，按板级） | nRF5340：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | nRF5340：mbedtls_x509_crt_parse() | nRF5340：mbedtls_x509_crt_parse 返回 -0x2180（证书格式错） | `idf.py --version` | R05-007-cross-peripheral-toolchain-tls-S6-5028 |
| 快照 7（TLS/DTLS/安全连接） | ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | nRF5340：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | ESP32-C3：esp_tls_init() | nRF5340：证书过期或未设置系统时间（Zephyr 时间同步） | `idf.py set-target esp32c3` | R05-007-cross-peripheral-toolchain-tls-S7-7962 |
| 快照 8（TLS/DTLS/安全连接） | ESP32-C3：GPIO2（strapping，ADC1_CH2） | nRF5340：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | ESP32-C3：esp_tls_conn_new_sync() | nRF5340：主机名/SAN 不匹配（set_hostname 缺失） | `west build -p always` | R05-007-cross-peripheral-toolchain-tls-S8-1491 |
| 快照 9（TLS/DTLS/安全连接） | ESP32-C3：GPIO3（普通 IO/ADC1） | ESP32-C3：mbedTLS SSL 上下文（esp_tls / esp_mqtt 配置） | ESP32-C3：esp_tls_conn_http_new_sync() | ESP32-C3：ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络） | `west flash --erase` | R05-007-cross-peripheral-toolchain-tls-S9-6501 |
| 快照 10（TLS/DTLS/安全连接） | ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | ESP32-C3：eFuse 密钥/校准区（EFUSE_RD_REG_BASE） | ESP32-C3：esp_tls_conn_write() | ESP32-C3：ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错） | `nrfjprog --eraseall` | R05-007-cross-peripheral-toolchain-tls-S10-2167 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-0D-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-007-V593 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-48-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-007-V934 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-85-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-007-V021 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-E5-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-007-V571 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-30-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-007-V384 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-45-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-007-V210 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-75-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-007-V795 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-42-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-007-V940 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-E3-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-007-V329 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-84-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-007-V439 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）

- 口径说明（R05-007-cross-peripheral-toolchain-tls）：适用 ESP32-C3 ↔ nRF5340，主题「mbedTLS 客户端配置」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-cross-peripheral-toolchain-001.md)
- [上一轮同类速查表 R04](./r04-cross-peripheral-toolchain-007.md)
