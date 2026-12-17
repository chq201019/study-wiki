---
title: "nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 模块接线速查表：BLE OTA/DFU（nRF5340 ↔ nRF54 · R05-002）"
description: "nRF5340 ↔ nRF54 模块接线速查表：BLE OTA/DFU；适用 nRF5340 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf-cross"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
series: "nrf-cross"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 ↔ nRF54 / nRF5340 ↔ nRF54 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
---

# nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 模块接线速查表：BLE OTA/DFU（nRF5340 ↔ nRF54 · R05-002）

> **适用型号/版本**：nRF5340 ↔ nRF54（代表：nRF5340 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-nrf-cross-wiring-ble

## 适用范围与版本

- 适用型号：nRF5340 ↔ nRF54
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE OTA/DFU
- 能力口径A：nRF5340 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 能力口径B：nRF54 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：模块接线（nrf / nrf-cross）
- 核验日期：2026-12-16
- 本页编号：R05-002-nrf-cross-wiring-ble

## 12 个核心要点

1. **跨平台对照范围｜nRF52/53/54 跨系列：nRF5340 ↔ nRF54**：本篇比较 nRF5340 与 nRF54 在「BLE OTA/DFU」（BLE/蓝牙低功耗）上的真实差异，核验日期 2026-12-16，本表编号 R05-002-nrf-cross-wiring-ble；两侧 SDK/文档基线分别为 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与 nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：nRF5340：内置 2.4 GHz BLE 射频（nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；Wi-Fi/以太网/LoRaWAN 均外接模组。），运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计。（nRF5340 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。）；nRF54：内置 2.4 GHz BLE 射频（nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；Wi-Fi/以太网/LoRaWAN 均外接模组。），运用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计。（nRF54 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） 与 bt_gatt_service_register() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：nRF5340：P0.18（RESET 复用）；P0.20–P0.23（DK 按键/LED，按板级）。nRF54：VDD/VDDH 电源与 DEC 去耦；射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池）。nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：nRF5340：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR）；UARTE0 使能与波特率（ENABLE/BAUDRATE）；SPIM0 设置与数据（CONFIG/ORC/ENABLE）。nRF54：UARTE0 使能与波特率（ENABLE/BAUDRATE）；SPIM0 设置与数据（CONFIG/ORC/ENABLE）；TWIM0 使能与地址（ENABLE/ADDRESS）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：nRF5340：bt_le_scan_start()；bt_conn_le_create()；命令 `minicom -D /dev/ttyACM0 -b 115200`。nRF54：bt_le_scan_start()；bt_conn_le_create()；命令 `west --version`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「BLE OTA/DFU」维度并列出 nRF5340 与 nRF54 的引脚/控制器/API/错误/命令事实，代码片段含 nRF5340 侧与 nRF54 侧两份最小示例，比对卡/快照/示例向量均带 R05-002-nrf-cross-wiring-ble 定位码；评审与测试时重点看 VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） 与 bt_gatt_service_register() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 BLE/蓝牙低功耗 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：nRF5340 无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；nRF54 无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；以太网/LwIP（以太网）：nRF5340 无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；nRF54 无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：nRF5340 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置；nRF54 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置；LoRaWAN/Sub-GHz（LoRaWAN）：nRF5340 无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；nRF54 无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：nRF5340 BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；nRF54 BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：nRF5340 在 Zephyr + OpenThread/Thread 上运用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置；nRF54 在 Zephyr + OpenThread/Thread 上运用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置；TCP/UDP/IP/网络调试（TCP/UDP）：nRF5340 在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置；nRF54 在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：nRF5340：ESP-AT Wi-Fi 模组（UARTE TX/RX）；SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1）。nRF54：ESP-AT Wi-Fi 模组（UARTE TX/RX）；SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：nRF5340：BT 连接失败 -EIO/-ETIMEDOUT（射频/对端/地址类型）；bt_enable 超时或 HCI 无响应（HFCLK/协议栈/固件）；-ENOMEM（连接对象/GATT 属性/缓冲区不足）。nRF54：BT 连接失败 -EIO/-ETIMEDOUT（射频/对端/地址类型）；bt_enable 超时或 HCI 无响应（HFCLK/协议栈/固件）；-ENOMEM（连接对象/GATT 属性/缓冲区不足）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 nRF5340 的 `west --version` 与 nRF54 的 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：nRF5340：GATT 服务用 bt_gatt_service_register 注册，Notify 需客户端订阅 CCCD 并可依据 MTU 分包；连接参数需满足对端规范并防止过度频繁更新。nRF54：GATT 服务用 bt_gatt_service_register 注册，Notify 需客户端订阅 CCCD 并可依据 MTU 分包；连接参数需满足对端规范并防止过度频繁更新。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 nRF5340 迁到 nRF54 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 nRF54 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-002-nrf-cross-wiring-ble；nRF5340 依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射），nRF54 依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 Nordic nRF54H20 Product Specification（多核/外设域）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | nRF5340 做法/事实 | nRF54 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 模块与天线 | nRF5340：P0.18（RESET 复用） | nRF54：VDD/VDDH 电源与 DEC 去耦 | nRF5340 与 nRF54 的差异：GATT 服务用 bt_gatt_service_register 注册，Notify 需客户端订阅 CCCD 并可根据 MTU 分包；GATT 服务用 bt_gatt_service_register 注册，Notify 需客户端订阅 CCCD 并可根据 MTU 分包；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（BLE OTA/DFU）。 |
| 总线接线 | nRF5340：P0.20–P0.23（DK 按键/LED，按板级） | nRF54：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | nRF5340 与 nRF54 的差异：连接参数需满足对端规范并避免过度频繁更新；连接参数需满足对端规范并避免过度频繁更新；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（BLE OTA/DFU）。 |
| 供电/电平/共地 | nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） | nRF54：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | nRF5340 与 nRF54 的差异：2.4 GHz 天线 50 Ω 匹配与净空按 Nordic 参考设计，HSE/HFCLK 与电源去耦按 DK 原理图；2.4 GHz 天线 50 Ω 匹配与净空按 Nordic 参考设计，HSE/HFCLK 与电源去耦按 DK 原理图；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（BLE OTA/DFU）。 |
| 保护/隔离/匹配 | nRF5340：P0.28/P0.29（DK 扩展 I2C/普通 IO） | nRF54：UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | nRF5340 与 nRF54 的差异：nRF53/54 的无线核资源由 NCS 配置，调试用协议栈日志/空口抓包；nRF53/54 的无线核资源由 NCS 配置，调试用协议栈日志/空口抓包；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（BLE OTA/DFU）。 |
| 测量/抓包/验证点 | nRF5340：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | nRF54：SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | nRF5340 与 nRF54 的差异：nRF 系列 BLE 通过 Zephyr Bluetooth 主机栈工作：先 bt_enable，再配置广播参数/启动广播；nRF 系列 BLE 通过 Zephyr Bluetooth 主机栈工作：先 bt_enable，再配置广播参数/启动广播；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（BLE OTA/DFU）。 |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · nRF5340 · R05-002
 * 主题: BLE OTA/DFU | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x */
#include <zephyr/kernel.h>
#include <zephyr/bluetooth/bluetooth.h>
#include <zephyr/bluetooth/gatt.h>
static const struct bt_data ad[] = { BT_DATA_BYTES(BT_DATA_FLAGS, (BT_LE_AD_GENERAL | BT_LE_AD_NO_BREDR)) };
void r05_ble_adv(void) {
    int err = bt_enable(NULL);
    if (err) return;
    bt_le_adv_start(BT_LE_ADV_CONN, ad, ARRAY_SIZE(ad), NULL, 0);
    // GATT 服务用 bt_gatt_service_register，通知用 bt_gatt_notify；射频/连接参数见 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）
}
```

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · nRF54 · R05-002
 * 主题: BLE OTA/DFU | SDK: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x */
#include <zephyr/kernel.h>
#include <zephyr/bluetooth/bluetooth.h>
#include <zephyr/bluetooth/gatt.h>
static const struct bt_data ad[] = { BT_DATA_BYTES(BT_DATA_FLAGS, (BT_LE_AD_GENERAL | BT_LE_AD_NO_BREDR)) };
void r05_ble_adv(void) {
    int err = bt_enable(NULL);
    if (err) return;
    bt_le_adv_start(BT_LE_ADV_CONN, ad, ARRAY_SIZE(ad), NULL, 0);
    // GATT 服务用 bt_gatt_service_register，通知用 bt_gatt_notify；射频/连接参数见 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）
}
```

## 使用与核验建议

阅读本表后可按 nRF5340 ↔ nRF54 的「BLE OTA/DFU」核对清单查验 nRF5340：P0.11–P0.16（GPIOTE/普通 IO） 与 nRF54：NRF_ERROR_NOT_SUPPORTED（具体型号不支持所选 BLE 特性），防止把其他系列或旧版 SDK 的射频/协议设定套用到本表对象。 本页为跨平台对照，涉及 nRF5340 与 nRF54；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-002-nrf-cross-wiring-ble）。

## 易错点与边界条件

- nRF5340：BT 连接失败 -EIO/-ETIMEDOUT（射频/对端/地址类型）（本篇 R05-002-nrf-cross-wiring-ble 观察项）。
- nRF5340：bt_enable 超时或 HCI 无响应（HFCLK/协议栈/固件）（本表 R05-002-nrf-cross-wiring-ble 观察项）。
- nRF54：NRF_ERROR_INVALID_STATE（RADIO/BLE 控制器未就绪）（本表 R05-002-nrf-cross-wiring-ble 观察项）。
- 设定边界：nRF5340：P0.11–P0.16（GPIOTE/普通 IO） 与 nRF54：NRF_ERROR_NOT_SUPPORTED（具体型号不支持所选 BLE 特性） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 nRF5340 Product Specification v1.8 对照复位值与保留位。（本表 R05-002-nrf-cross-wiring-ble）
- 版本边界：R05-002-nrf-cross-wiring-ble 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 nRF5340 与 nRF54；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-002-nrf-cross-wiring-ble 迁移前先核对「BLE OTA/DFU」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 nRF5340：P0.11–P0.16（GPIOTE/普通 IO） 与 nRF54：NRF_ERROR_NOT_SUPPORTED（具体型号不支持所选 BLE 特性）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（nRF5340 ↔ nRF54）：围绕「BLE OTA/DFU」在 nRF5340：P0.11–P0.16（GPIOTE/普通 IO） 上搭建最小测试，记录 `west flash --erase` 的输出，并复核 `nRF54：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR）` 的读回值。
- 任务 B：以 nRF54：NRF_ERROR_NOT_SUPPORTED（具体型号不支持所选 BLE 特性） 作交叉查验，对照 `nRF5340：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）` 与 `nRF54：SWDIO/SWCLK 调试` 查验电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「nRF5340：NRF_ERROR_INVALID_STATE（RADIO/BLE 控制器未就绪）」边界场景，按本表定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 nRF5340 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-002｜本表 R05-002-nrf-cross-wiring-ble｜核验人/日期：______。

```bash
# R05-002 复核命令单 | nRF5340 ↔ nRF54 | nRF5340 ↔ nRF54
# 主题: BLE OTA/DFU | 域: BLE/蓝牙低功耗 | 焦点: nRF5340：P0.11–P0.16（GPIOTE/普通 IO）
west build -p always
west flash --erase
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --verify --reset
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | nRF54：SWDIO/SWCLK 调试；nRF54：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | nRF5340：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） / nRF5340：P0.09/P0.10（NFC 复用） 的复用、电平与天线净空核对 | R05-002-P435 |
| 寄存器/接口与配置值（示例） | nRF5340：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） / nRF54：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | 示例位域/配置值 0x1F；按 nRF5340 Product Specification v1.8 读回 | R05-002-R092 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 73 ms；超时示例 1264 ms；速率档位示例 1500 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T627 |
| 保护/恢复与错误项 | 错误示例：nRF5340：bt_enable 超时或 HCI 无响应（HFCLK/协议栈/固件）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E033 |
| 复核命令与证据 | `minicom -D /dev/ttyACM0 -b 115200` | nRF5340 ↔ nRF54；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C563 |

- 本页核对顺序：nRF54：SWDIO/SWCLK 调试 → nRF5340：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） → nRF5340：bt_enable 超时或 HCI 无响应（HFCLK/协议栈/固件） → `minicom -D /dev/ttyACM0 -b 115200`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-nrf-cross-wiring-ble-0301；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 nRF5340：P0.09/P0.10（NFC 复用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | nRF54：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | nRF54：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | nRF54：bt_le_scan_start() | nRF54：bt_enable 超时或 HCI 无响应（HFCLK/协议栈/固件） | `west flash --erase` | R05-002-nrf-cross-wiring-ble-S1-6727 |
| 快照 2（BLE/蓝牙低功耗） | nRF54：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | nRF54：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | nRF54：bt_conn_le_create() | nRF5340：NRF_ERROR_INVALID_STATE（RADIO/BLE 控制器未就绪） | `nrfjprog --eraseall` | R05-002-nrf-cross-wiring-ble-S2-7572 |
| 快照 3（BLE/蓝牙低功耗） | nRF54：UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | nRF54：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | nRF54：bt_conn_le_param_update() | nRF5340：NRF_ERROR_NOT_SUPPORTED（具体型号不支持所选 BLE 特性） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-002-nrf-cross-wiring-ble-S3-9415 |
| 快照 4（BLE/蓝牙低功耗） | nRF5340：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | nRF54：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | nRF5340：bt_enable() | nRF5340：BT 连接失败 -EIO/-ETIMEDOUT（射频/对端/地址类型） | `minicom -D /dev/ttyACM0 -b 115200` | R05-002-nrf-cross-wiring-ble-S4-9849 |
| 快照 5（BLE/蓝牙低功耗） | nRF5340：P0.04–P0.07（普通 IO/DK LED 按键） | nRF54：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | nRF5340：bt_le_adv_start() | nRF5340：bt_enable 超时或 HCI 无响应（HFCLK/协议栈/固件） | `west build -p always` | R05-002-nrf-cross-wiring-ble-S5-7693 |
| 快照 6（BLE/蓝牙低功耗） | nRF5340：P0.09/P0.10（NFC 复用） | nRF5340：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | nRF5340：bt_le_scan_start() | nRF54：NRF_ERROR_INVALID_STATE（RADIO/BLE 控制器未就绪） | `west flash --erase` | R05-002-nrf-cross-wiring-ble-S6-8214 |
| 快照 7（BLE/蓝牙低功耗） | nRF5340：P0.11–P0.16（GPIOTE/普通 IO） | nRF5340：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | nRF5340：bt_conn_le_create() | nRF54：NRF_ERROR_NOT_SUPPORTED（具体型号不支持所选 BLE 特性） | `nrfjprog --eraseall` | R05-002-nrf-cross-wiring-ble-S7-0940 |
| 快照 8（BLE/蓝牙低功耗） | nRF5340：P0.18（RESET 复用） | nRF5340：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | nRF5340：bt_conn_le_param_update() | nRF54：BT 连接失败 -EIO/-ETIMEDOUT（射频/对端/地址类型） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-002-nrf-cross-wiring-ble-S8-9050 |
| 快照 9（BLE/蓝牙低功耗） | nRF5340：P0.20–P0.23（DK 按键/LED，按板级） | nRF5340：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | nRF54：bt_enable() | nRF54：bt_enable 超时或 HCI 无响应（HFCLK/协议栈/固件） | `minicom -D /dev/ttyACM0 -b 115200` | R05-002-nrf-cross-wiring-ble-S9-8055 |
| 快照 10（BLE/蓝牙低功耗） | nRF54：NFC 天线引脚（按型号是否支持） | nRF5340：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | nRF54：bt_le_adv_start() | nRF5340：NRF_ERROR_INVALID_STATE（RADIO/BLE 控制器未就绪） | `west build -p always` | R05-002-nrf-cross-wiring-ble-S10-9860 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=199ms MTU=59 CONN=174ms UUID=0x0377` | BLE 广播/连接/MTU 记录模板 | R05-002-V777 |
| V2 | `ADV=56ms MTU=177 CONN=353ms UUID=0xE833` | BLE 广播/连接/MTU 记录模板 | R05-002-V331 |
| V3 | `ADV=54ms MTU=116 CONN=66ms UUID=0x5F30` | BLE 广播/连接/MTU 记录模板 | R05-002-V410 |
| V4 | `ADV=173ms MTU=69 CONN=414ms UUID=0xD208` | BLE 广播/连接/MTU 记录模板 | R05-002-V245 |
| V5 | `ADV=186ms MTU=97 CONN=275ms UUID=0xF8C4` | BLE 广播/连接/MTU 记录模板 | R05-002-V876 |
| V6 | `ADV=154ms MTU=198 CONN=29ms UUID=0x0946` | BLE 广播/连接/MTU 记录模板 | R05-002-V500 |
| V7 | `ADV=195ms MTU=192 CONN=107ms UUID=0x212E` | BLE 广播/连接/MTU 记录模板 | R05-002-V819 |
| V8 | `ADV=129ms MTU=110 CONN=122ms UUID=0x514A` | BLE 广播/连接/MTU 记录模板 | R05-002-V659 |
| V9 | `ADV=107ms MTU=125 CONN=120ms UUID=0x9781` | BLE 广播/连接/MTU 记录模板 | R05-002-V342 |
| V10 | `ADV=182ms MTU=203 CONN=149ms UUID=0xF635` | BLE 广播/连接/MTU 记录模板 | R05-002-V254 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- Nordic nRF54H20 Product Specification（多核/外设域）

- 口径说明（R05-002-nrf-cross-wiring-ble）：适用 nRF5340 ↔ nRF54，主题「BLE OTA/DFU」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-nrf-cross-wiring-003.md)
- [上一轮同类速查表 R04](./r04-nrf-cross-wiring-002.md)
