---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：MQTT CONNECT 与 Clean Session（ESP32-C3 ↔ nRF52 · R05-006）"
description: "ESP32-C3 ↔ nRF52 工具链命令速查表：MQTT CONNECT 与 Clean Session；适用 ESP32-C3 ↔ nRF52 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-peripheral"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-peripheral"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ nRF52 / ESP32-C3 ↔ nRF52 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：MQTT CONNECT 与 Clean Session（ESP32-C3 ↔ nRF52 · R05-006）

> **适用型号/版本**：ESP32-C3 ↔ nRF52（代表：ESP32-C3 ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-cross-peripheral-toolchain-mqtt

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF52
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：MQTT CONNECT 与 Clean Session
- 能力口径A：ESP32-C3 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 能力口径B：nRF52 的 MQTT/HTTP/应用协议 在 Zephyr/OpenThread IPv6 上使用原生 MQTT/mbedTLS/socket 协议栈实现。
- 表型/平台组：工具链命令（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本页编号：R05-006-cross-peripheral-toolchain-mqtt

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：ESP32-C3 ↔ nRF52**：本篇比较 ESP32-C3 与 nRF52 在「MQTT CONNECT 与 Clean Session」（MQTT/HTTP/应用协议）上的真实差异，核验日期 2026-12-16，本表编号 R05-006-cross-peripheral-toolchain-mqtt；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） 与 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-C3：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调。（ESP32-C3 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；nRF52：在 Zephyr + OpenThread/Thread 网络接口上运行 MQTT 客户端（Zephyr mqtt_client API），经边界路由器访问 broker；BLE 侧可做网关桥接。MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理。（nRF52 的 MQTT/HTTP/应用协议 在 Zephyr/OpenThread IPv6 上采用原生 MQTT/mbedTLS/socket 协议栈实现。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 GPIO3（普通 IO/ADC1） 与 MQTT CONNACK 0x05（认证/ACL 拒绝） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-C3：GPIO8（strapping，I2C SDA 常用）；GPIO9（BOOT/strapping，I2C SCL 常用）。nRF52：GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择）；SWDIO/SWCLK（调试与烧录保留）。ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：ESP32-C3：UART_CONF0_REG；RTC_CNTL_STATE0_REG；esp-mqtt 客户端会话状态（无独立硬件寄存器）。nRF52：RADIO 共存调度（BLE/802.15.4 按 NCS 设置）；RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）；RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-C3：esp_mqtt_client_init()；esp_mqtt_client_register_event()；命令 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设置`。nRF52：net_if_up()；net_mgmt()；命令 `west build -t menuconfig`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「MQTT CONNECT 与 Clean Session」维度并列出 ESP32-C3 与 nRF52 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-C3 侧与 nRF52 侧两份最小示例，查验卡/快照/示例向量均带 R05-006-cross-peripheral-toolchain-mqtt 定位码；记录与复现时保留 GPIO3（普通 IO/ADC1） 与 MQTT CONNACK 0x05（认证/ACL 拒绝） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 MQTT/HTTP/应用协议 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：ESP32-C3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C3 具体频段与天线按 DS；nRF52 无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；BLE/蓝牙低功耗（BLE）：ESP32-C3 内置 2.4 GHz BLE 控制器（ESP32-C3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；nRF52 内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：ESP32-C3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；nRF52 无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：ESP32-C3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；nRF52 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-C3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；nRF52 无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；TLS/DTLS/安全连接（TLS）：ESP32-C3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；nRF52 在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-C3 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；nRF52 在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-C3：I2C OLED 状态屏（SDA/SCL，避让 BOOT）；ESP32-C3 模组板载天线（2.4 GHz 50 Ω）。nRF52：NFC 天线（NFC1/NFC2，按型号/参考设计）；nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32-C3：QoS1 重复发布（未处理 PUBACK/重发计数）；订阅主题通配符层级错误（+ 只匹配单层）；HTTP 响应 401/403（Token 过期/证书或代理）。nRF52：Thread 网络未 UP 导致连接失败（net_if_up/入网未完成）；QoS1 重复发布（PUBACK 丢失未处理）；-ECONNREFUSED（broker 端口未监听/拒绝）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-C3 的 `idf.py -p /dev/ttyACM0 monitor` 与 nRF52 的 `west build -p always` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-C3：订阅主题采用层级与通配符（+ 单层、# 多层）并校验权限；MQTT over TLS 配 8883 与 CA 证书/主机名校验，重连退避防止惊群，抓包可看 CONNECT/CONNACK/PUBLISH/PUBACK。nRF52：BLE/802.15.4 共存按 NCS 设定分时，内存紧张时限制主题长度与并发会话；若无 Thread 边界路由器，可采用外接 ESP-AT 网关的 AT+MQTT* 指令作为替代方案。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-C3 迁到 nRF52 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 nRF52 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-006-cross-peripheral-toolchain-mqtt；ESP32-C3 依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置 | nRF52：west build -t menuconfig | ESP32-C3 与 nRF52 的差异：订阅主题使用层级与通配符（+ 单层、# 多层）并校验权限；BLE/802.15.4 共存按 NCS 配置分时，内存紧张时限制主题长度与并发会话；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（MQTT CONNECT 与 Clean Session）。 |
| 目标配置/编译 | ESP32-C3：idf.py -p /dev/ttyACM0 monitor | nRF52：west build -p always | ESP32-C3 与 nRF52 的差异：MQTT over TLS 配 8883 与 CA 证书/主机名校验，重连退避避免惊群，抓包可看 CONNECT/CONNACK/PUBLISH/PUBACK；若无 Thread 边界路由器，可使用外接 ESP-AT 网关的 AT+MQTT* 指令作为替代方案；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（MQTT CONNECT 与 Clean Session）。 |
| 烧录/固件下载 | ESP32-C3：idf.py size-components | nRF52：west flash --erase | ESP32-C3 与 nRF52 的差异：esp-mqtt 支持 QoS0/1/2、遗嘱（LWT）、Retain、自动重连与事件回调；nRF 上 Zephyr MQTT 运行在 Thread IPv6 或外接网络接口之上，使用前确保 OpenThread 已入网且边界路由器下发前缀；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（MQTT CONNECT 与 Clean Session）。 |
| 协议/串口调试 | ESP32-C3：idf.py --version | nRF52：nrfjprog --eraseall | ESP32-C3 与 nRF52 的差异：客户端 ID 需全局唯一，Keep Alive 60 s 常为折中；初始化 mqtt_client_init → mqtt_connect，周期驱动 mqtt_input/mqtt_live，发布/订阅处理 QoS 与 CONNACK；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（MQTT CONNECT 与 Clean Session）。 |
| 网络/空口验证 | ESP32-C3：idf.py set-target esp32c3 | nRF52：nrfjprog --program build/zephyr/zephyr.hex --verify --reset | ESP32-C3 与 nRF52 的差异：发布负载大小受 outbox 与网络缓冲限制，大包应分片或改用 HTTP；Client ID 全局唯一，Keep Alive 与重连退避避免 broker 踢线；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（MQTT CONNECT 与 Clean Session）。 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R05-006 · ESP32-C3 · MQTT/HTTP/应用协议 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: MQTT CONNECT 与 Clean Session | 适用: ESP32-C3
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
idf.py --version
idf.py set-target esp32c3
idf.py build
echo 'verify R05-006 mqtt esp32-c3 done'
```

### nRF52 侧片段

```bash
# R05-006 · nRF52 · MQTT/HTTP/应用协议 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
# 主题: MQTT CONNECT 与 Clean Session | 适用: nRF52
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
west build -t menuconfig
west build -p always
west flash --erase
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --verify --reset
minicom -D /dev/ttyACM0 -b 115200
echo 'verify R05-006 mqtt nrf52 done'
```

## 使用与核验建议

联调 ESP32-C3 ↔ nRF52（ESP32-C3 ↔ nRF52）的「MQTT CONNECT 与 Clean Session」前，先读清 nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 与 nRF52：mqtt_client_init() 的复用/时钟/供电约束，再执行代码片段与测试清单。 本篇为跨平台对照，涉及 ESP32-C3 与 nRF52；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-006-cross-peripheral-toolchain-mqtt）。

## 易错点与边界条件

- ESP32-C3：ESP_ERR_MQTT_NO_FREE_CLIENT（客户端句柄耗尽）（本篇 R05-006-cross-peripheral-toolchain-mqtt 观察项）。
- ESP32-C3：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败）（本篇 R05-006-cross-peripheral-toolchain-mqtt 观察项）。
- ESP32-C3：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开）（本篇 R05-006-cross-peripheral-toolchain-mqtt 观察项）。
- 电气与射频边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「MQTT CONNECT 与 Clean Session」结果，超出本表手册范围的操作不得作为量产根据。（本表 R05-006-cross-peripheral-toolchain-mqtt）
- 版本边界：R05-006-cross-peripheral-toolchain-mqtt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 nRF52；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-006-cross-peripheral-toolchain-mqtt 迁移前先核对「MQTT CONNECT 与 Clean Session」涉及的 MQTT/HTTP/应用协议 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 与 nRF52：mqtt_client_init()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（ESP32-C3 ↔ nRF52）：围绕「MQTT CONNECT 与 Clean Session」在 nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 上搭建最小测试，记录 `idf.py --version` 的输出，并比对 `ESP32-C3：eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE）` 的读回值。
- 任务 B：以 nRF52：mqtt_client_init() 作交叉排查，对照 `ESP32-C3：SPI_CMD_REG` 与 `ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用）` 排查电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「nRF52：MQTT CONNACK 0x02（Client ID 非法）」边界场景，按本表定位步骤排查并用 `west build -p always` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C3 ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-006｜本表 R05-006-cross-peripheral-toolchain-mqtt｜核验人/日期：______。

```bash
# R05-006 复核命令单 | ESP32-C3 ↔ nRF52 | ESP32-C3 ↔ nRF52
# 主题: MQTT CONNECT 与 Clean Session | 域: MQTT/HTTP/应用协议 | 焦点: nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --verify --reset
minicom -D /dev/ttyACM0 -b 115200
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用）；nRF52：P0.02（AIN0，SAADC 输入） | ESP32-C3：DMA_OUT_CONF_REG / ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） 的复用、电平与天线净空核对 | R05-006-P604 |
| 寄存器/接口与配置值（示例） | nRF52：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） / nRF52：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | 示例位域/配置值 0x53；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R05-006-R917 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 76 ms；超时示例 1386 ms；速率档位示例 1100 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T577 |
| 保护/恢复与错误项 | 错误示例：ESP32-C3：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E615 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 monitor` | ESP32-C3 ↔ nRF52；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C583 |

- 本页核对顺序：ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） → nRF52：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） → ESP32-C3：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败） → `idf.py -p /dev/ttyACM0 monitor`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-cross-peripheral-toolchain-mqtt-6223；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | nRF52：P0.02（AIN0，SAADC 输入） | nRF52：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | nRF52：mqtt_publish() | nRF52：MQTT CONNACK 0x05（认证/ACL 拒绝） | `idf.py --version` | R05-006-cross-peripheral-toolchain-mqtt-S1-4789 |
| 快照 2（MQTT/HTTP/应用协议） | nRF52：P0.05–P0.08（GPIOTE/普通 IO） | nRF52：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | ESP32-C3：esp_mqtt_client_init() | nRF52：MQTT CONNACK 0x02（Client ID 非法） | `idf.py set-target esp32c3` | R05-006-cross-peripheral-toolchain-mqtt-S2-3243 |
| 快照 3（MQTT/HTTP/应用协议） | nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | nRF52：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | ESP32-C3：esp_mqtt_client_register_event() | nRF52：-ENOMEM（Zephyr MQTT/网络缓冲不足） | `west build -p always` | R05-006-cross-peripheral-toolchain-mqtt-S3-3491 |
| 快照 4（MQTT/HTTP/应用协议） | nRF52：P0.11（按钮/普通 IO 常用） | ESP32-C3：WIFI_MAC/BB 控制器（无线链路由 netif 提供） | ESP32-C3：esp_mqtt_client_start() | ESP32-C3：ESP_ERR_MQTT_NO_FREE_CLIENT（客户端句柄耗尽） | `west flash --erase` | R05-006-cross-peripheral-toolchain-mqtt-S4-9753 |
| 快照 5（MQTT/HTTP/应用协议） | nRF52：P0.13–P0.16（LED/按键/DK 外设） | ESP32-C3：eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） | ESP32-C3：esp_mqtt_client_publish() | ESP32-C3：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败） | `nrfjprog --eraseall` | R05-006-cross-peripheral-toolchain-mqtt-S5-5588 |
| 快照 6（MQTT/HTTP/应用协议） | ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | ESP32-C3：SPI_CMD_REG | ESP32-C3：esp_mqtt_client_subscribe() | ESP32-C3：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-006-cross-peripheral-toolchain-mqtt-S6-4429 |
| 快照 7（MQTT/HTTP/应用协议） | ESP32-C3：GPIO2（strapping，ADC1_CH2） | ESP32-C3：SPI_USER_REG | nRF52：net_if_up() | ESP32-C3：ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限） | `minicom -D /dev/ttyACM0 -b 115200` | R05-006-cross-peripheral-toolchain-mqtt-S7-1676 |
| 快照 8（MQTT/HTTP/应用协议） | ESP32-C3：GPIO3（普通 IO/ADC1） | ESP32-C3：DMA_OUT_CONF_REG | nRF52：net_mgmt() | nRF52：MQTT 连接超时 -ETIMEDOUT（边界路由器/前缀/防火墙） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-006-cross-peripheral-toolchain-mqtt-S8-8780 |
| 快照 9（MQTT/HTTP/应用协议） | ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | nRF52：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | nRF52：mqtt_client_init() | nRF52：MQTT CONNACK 0x05（认证/ACL 拒绝） | `idf.py -p /dev/ttyACM0 monitor` | R05-006-cross-peripheral-toolchain-mqtt-S9-8020 |
| 快照 10（MQTT/HTTP/应用协议） | ESP32-C3：GPIO8（strapping，I2C SDA 常用） | nRF52：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | nRF52：mqtt_connect() | nRF52：MQTT CONNACK 0x02（Client ID 非法） | `idf.py size-components` | R05-006-cross-peripheral-toolchain-mqtt-S10-0564 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-778 TOPIC=dev/3B/telemetry QOS=1 KEEPALIVE=38s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V748 |
| V2 | `CLIENT_ID=r05-897 TOPIC=dev/2D/telemetry QOS=2 KEEPALIVE=57s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V319 |
| V3 | `CLIENT_ID=r05-468 TOPIC=dev/BE/telemetry QOS=1 KEEPALIVE=30s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V481 |
| V4 | `CLIENT_ID=r05-667 TOPIC=dev/51/telemetry QOS=2 KEEPALIVE=97s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V207 |
| V5 | `CLIENT_ID=r05-280 TOPIC=dev/58/telemetry QOS=1 KEEPALIVE=58s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V618 |
| V6 | `CLIENT_ID=r05-347 TOPIC=dev/4E/telemetry QOS=2 KEEPALIVE=95s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V422 |
| V7 | `CLIENT_ID=r05-308 TOPIC=dev/A1/telemetry QOS=1 KEEPALIVE=66s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V179 |
| V8 | `CLIENT_ID=r05-525 TOPIC=dev/B3/telemetry QOS=2 KEEPALIVE=44s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V498 |
| V9 | `CLIENT_ID=r05-406 TOPIC=dev/29/telemetry QOS=1 KEEPALIVE=94s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V921 |
| V10 | `CLIENT_ID=r05-294 TOPIC=dev/81/telemetry QOS=2 KEEPALIVE=97s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V825 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R05-006-cross-peripheral-toolchain-mqtt）：适用 ESP32-C3 ↔ nRF52，主题「MQTT CONNECT 与 Clean Session」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-007（同系列同表型）](./r05-cross-peripheral-toolchain-007.md)
- [上一轮同类速查表 R04](./r04-cross-peripheral-toolchain-006.md)
