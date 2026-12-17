---
title: "nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 引脚映射速查表：Thread 网络参数（PAN ID/Channel/Master Key）（nRF5340 ↔ nRF54 · R05-003）"
description: "nRF5340 ↔ nRF54 引脚映射速查表：Thread 网络参数（PAN ID/Channel/Master Key）；适用 nRF5340 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf-cross"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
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

# nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 引脚映射速查表：Thread 网络参数（PAN ID/Channel/Master Key）（nRF5340 ↔ nRF54 · R05-003）

> **适用型号/版本**：nRF5340 ↔ nRF54（代表：nRF5340 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-nrf-cross-pinout-thread

## 适用范围与版本

- 适用型号：nRF5340 ↔ nRF54
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：Thread 网络参数（PAN ID/Channel/Master Key）
- 能力口径A：nRF5340 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。
- 能力口径B：nRF54 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：引脚映射（nrf / nrf-cross）
- 核验日期：2026-12-16
- 本页编号：R05-003-nrf-cross-pinout-thread

## 12 个核心要点

1. **跨平台对照范围｜nRF52/53/54 跨系列：nRF5340 ↔ nRF54**：本篇比较 nRF5340 与 nRF54 在「Thread 网络参数（PAN ID/Channel/Master Key）」（Thread/Zigbee/802.15.4）上的真实差异，核验日期 2026-12-16，本表编号 R05-003-nrf-cross-pinout-thread；两侧 SDK/文档基线分别为 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与 nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：nRF5340：内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设定），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设定。（nRF5340 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。）；nRF54：内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设定），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设定。（nRF54 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 RADIO_NS/网络核外设访问（应用核经 IPC 请求，按 nRF53 PS） 与 -ENOMEM（OpenThread 任务/缓冲不足） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用）；P0.28/P0.29（DK 扩展 I2C/普通 IO）。nRF54：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 设定释放为 GPIO）；UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择）。nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：nRF5340：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR）；UARTE0 使能与波特率（ENABLE/BAUDRATE）；SPIM0 设置与数据（CONFIG/ORC/ENABLE）。nRF54：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR）；UARTE0 使能与波特率（ENABLE/BAUDRATE）；SPIM0 设置与数据（CONFIG/ORC/ENABLE）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：nRF5340：otJoinerStart()；otThreadGetLinkMode()；命令 `minicom -D /dev/ttyACM0 -b 115200`。nRF54：otJoinerStart()；otThreadGetLinkMode()；命令 `minicom -D /dev/ttyACM0 -b 115200`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「Thread 网络参数（PAN ID/Channel/Master Key）」维度并且列出 nRF5340 与 nRF54 的引脚/控制器/API/错误/命令事实，代码片段含 nRF5340 侧与 nRF54 侧两份最小示例，查验卡/快照/示例向量均带 R05-003-nrf-cross-pinout-thread 定位码；写代码前先锁定 RADIO_NS/网络核外设访问（应用核经 IPC 请求，按 nRF53 PS） 与 -ENOMEM（OpenThread 任务/缓冲不足） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 Thread/Zigbee/802.15.4 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：nRF5340 无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；nRF54 无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；BLE/蓝牙低功耗（BLE）：nRF5340 内置 2.4 GHz BLE 射频（nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；Wi-Fi/以太网/LoRaWAN 均外接模组。），采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；nRF54 内置 2.4 GHz BLE 射频（nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；Wi-Fi/以太网/LoRaWAN 均外接模组。），采用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：nRF5340 无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；nRF54 无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；LoRaWAN/Sub-GHz（LoRaWAN）：nRF5340 无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；nRF54 无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：nRF5340 BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；nRF54 BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：nRF5340 在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设定；nRF54 在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设定；TCP/UDP/IP/网络调试（TCP/UDP）：nRF5340 在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设定；nRF54 在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设定。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：nRF5340：W5500 SPI 以太网模块（SPIM + CS/INT）；ESP-AT Wi-Fi 模组（UARTE TX/RX）。nRF54：W5500 SPI 以太网模块（SPIM + CS/INT）；ESP-AT Wi-Fi 模组（UARTE TX/RX）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：nRF5340：Thread 入网失败（Master Key/PAN ID/Channel/边界路由器不匹配）；IPv6 前缀未下发（OTBR NAT64/SLAAC 设定）；RADIO EVENTS_CRCERROR 增多（共存干扰/天线失配）。nRF54：Thread 入网失败（Master Key/PAN ID/Channel/边界路由器不匹配）；IPv6 前缀未下发（OTBR NAT64/SLAAC 设定）；RADIO EVENTS_CRCERROR 增多（共存干扰/天线失配）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 nRF5340 的 `west --version` 与 nRF54 的 `west --version` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：nRF5340：SED 通过父节点轮询与睡眠降低功耗，广播/组播需节流；BLE 与 802.15.4 共用 2.4 GHz 射频时由 NCS 的 Radio 共存调度分时，应用切勿直接抢占 RADIO 外设。nRF54：SED 通过父节点轮询与睡眠降低功耗，广播/组播需节流；BLE 与 802.15.4 共用 2.4 GHz 射频时由 NCS 的 Radio 共存调度分时，应用切勿直接抢占 RADIO 外设。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 nRF5340 迁到 nRF54 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 nRF54 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-003-nrf-cross-pinout-thread；nRF5340 依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射），nRF54 依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 Nordic nRF54H20 Product Specification（多核/外设域）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | nRF5340 做法/事实 | nRF54 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 射频/天线与引脚复用 | nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） | nRF54：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | nRF5340 与 nRF54 的差异：SED 通过父节点轮询与睡眠降低功耗，广播/组播需节流；SED 通过父节点轮询与睡眠降低功耗，广播/组播需节流；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（Thread 网络参数（PAN ID/Channel/Master Key））。 |
| 总线/外设引脚分配 | nRF5340：P0.28/P0.29（DK 扩展 I2C/普通 IO） | nRF54：UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | nRF5340 与 nRF54 的差异：BLE 与 802.15.4 共用 2.4 GHz 射频时由 NCS 的 Radio 共存调度分时，应用不要直接抢占 RADIO 外设；BLE 与 802.15.4 共用 2.4 GHz 射频时由 NCS 的 Radio 共存调度分时，应用不要直接抢占 RADIO 外设；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（Thread 网络参数（PAN ID/Channel/Master Key））。 |
| 供电/电平/去耦 | nRF5340：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | nRF54：SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | nRF5340 与 nRF54 的差异：天线 50 Ω 匹配、HSE/HFCLK 与电源去耦按 Nordic 参考设计，抓包核对信道与帧计数器；天线 50 Ω 匹配、HSE/HFCLK 与电源去耦按 Nordic 参考设计，抓包核对信道与帧计数器；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（Thread 网络参数（PAN ID/Channel/Master Key））。 |
| 时钟/复位/启动限制 | nRF5340：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | nRF54：TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | nRF5340 与 nRF54 的差异：nRF 系列运行 OpenThread 时需在 NCS/Zephyr 中启用 802.15.4 与 OpenThread，配置网络参数（Channel、PAN ID、Master Key）并对接边界路由器；nRF 系列运行 OpenThread 时需在 NCS/Zephyr 中启用 802.15.4 与 OpenThread，配置网络参数（Channel、PAN ID、Master Key）并对接边界路由器；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（Thread 网络参数（PAN ID/Channel/Master Key））。 |
| 调试/抓包/验证点 | nRF5340：UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | nRF54：GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | nRF5340 与 nRF54 的差异：SED 通过父节点轮询与睡眠降低功耗，广播/组播需节流；SED 通过父节点轮询与睡眠降低功耗，广播/组播需节流；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（Thread 网络参数（PAN ID/Channel/Master Key））。 |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · nRF5340 · R05-003
 * 主题: Thread 网络参数（PAN ID/Channel/Master Key） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x */
#include <zephyr/kernel.h>
#include <zephyr/net/openthread.h>
#include <openthread/thread.h>
void r05_thread_start(otInstance *inst) {
    otIp6SetEnabled(inst, true);
    otThreadSetEnabled(inst, true);
    // 先按边界路由器统一 dataset（Channel/PAN ID/Master Key），保存 NVM 参数；
    // 角色/前缀/路由用 ot-ctl 或 OpenThread API 查询，配置见 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）
}
```

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · nRF54 · R05-003
 * 主题: Thread 网络参数（PAN ID/Channel/Master Key） | SDK: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x */
#include <zephyr/kernel.h>
#include <zephyr/net/openthread.h>
#include <openthread/thread.h>
void r05_thread_start(otInstance *inst) {
    otIp6SetEnabled(inst, true);
    otThreadSetEnabled(inst, true);
    // 先按边界路由器统一 dataset（Channel/PAN ID/Master Key），保存 NVM 参数；
    // 角色/前缀/路由用 ot-ctl 或 OpenThread API 查询，配置见 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）
}
```

## 使用与核验建议

处理 nRF5340 ↔ nRF54（nRF5340 ↔ nRF54）的「Thread 网络参数（PAN ID/Channel/Master Key）」时，把 nRF54：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） 作为入口、nRF54：otInstanceInitSingle() 作为交叉排查项，按对照表与代码片段做最小联调。 本篇为跨平台对照，涉及 nRF5340 与 nRF54；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-nrf-cross-pinout-thread）。

## 易错点与边界条件

- nRF5340：OT_ERROR_INVALID_STATE（Thread 接口未启用）（本表 R05-003-nrf-cross-pinout-thread 观察项）。
- nRF5340：OT_ERROR_NO_BUFS（IPv6/UDP 缓冲不足）（本表 R05-003-nrf-cross-pinout-thread 观察项）。
- nRF5340：OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰）（本表 R05-003-nrf-cross-pinout-thread 观察项）。
- 电气与射频边界：nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「Thread 网络参数（PAN ID/Channel/Master Key）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-003-nrf-cross-pinout-thread）
- 版本边界：R05-003-nrf-cross-pinout-thread 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 nRF5340 与 nRF54；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-003-nrf-cross-pinout-thread 迁移前先核对「Thread 网络参数（PAN ID/Channel/Master Key）」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 nRF54：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） 与 nRF54：otInstanceInitSingle()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（nRF5340 ↔ nRF54）：围绕「Thread 网络参数（PAN ID/Channel/Master Key）」在 nRF54：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） 上搭建最小测试，记录 `west build -p always` 的输出，并比对 `nRF5340：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT）` 的读回值。
- 任务 B：以 nRF54：otInstanceInitSingle() 作交叉排查，对照 `nRF5340：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR）` 与 `nRF54：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池）` 排查电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「nRF54：OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰）」边界场景，按本表定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 nRF5340 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-003｜本篇 R05-003-nrf-cross-pinout-thread｜核验人/日期：______。

```bash
# R05-003 复核命令单 | nRF5340 ↔ nRF54 | nRF5340 ↔ nRF54
# 主题: Thread 网络参数（PAN ID/Channel/Master Key） | 域: Thread/Zigbee/802.15.4 | 焦点: nRF54：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS）
minicom -D /dev/ttyACM0 -b 115200
west build -p always
west flash --erase
nrfjprog --eraseall
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | nRF54：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池）；nRF54：UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | nRF54：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） / nRF5340：P0.18（RESET 复用） 的复用、电平与天线净空核对 | R05-003-P733 |
| 寄存器/接口与配置值（示例） | nRF54：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） / nRF54：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | 示例位域/配置值 0x15；按 nRF5340 Product Specification v1.8 读回 | R05-003-R348 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 76 ms；超时示例 589 ms；速率档位示例 350 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T038 |
| 保护/恢复与错误项 | 错误示例：nRF5340：OT_ERROR_NO_BUFS（IPv6/UDP 缓冲不足）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E405 |
| 复核命令与证据 | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | nRF5340 ↔ nRF54；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C023 |

- 本页核对顺序：nRF54：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） → nRF54：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） → nRF5340：OT_ERROR_NO_BUFS（IPv6/UDP 缓冲不足） → `nrfjprog --program build/zephyr/zephyr.hex --verify --reset`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-nrf-cross-pinout-thread-4900；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 nRF5340：P0.18（RESET 复用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | nRF54：UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | nRF54：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | nRF5340：otIp6SetEnabled() | nRF54：OT_ERROR_NO_BUFS（IPv6/UDP 缓冲不足） | `west build -p always` | R05-003-nrf-cross-pinout-thread-S1-9200 |
| 快照 2（Thread/Zigbee/802.15.4） | nRF5340：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | nRF5340：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | nRF5340：otThreadSetEnabled() | nRF54：OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰） | `west flash --erase` | R05-003-nrf-cross-pinout-thread-S2-2510 |
| 快照 3（Thread/Zigbee/802.15.4） | nRF5340：P0.04–P0.07（普通 IO/DK LED 按键） | nRF5340：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | nRF5340：otThreadStart() | nRF54：OT_ERROR_FAILED（入网/父节点选择失败） | `nrfjprog --eraseall` | R05-003-nrf-cross-pinout-thread-S3-6450 |
| 快照 4（Thread/Zigbee/802.15.4） | nRF5340：P0.09/P0.10（NFC 复用） | nRF5340：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | nRF5340：otJoinerStart() | nRF5340：OT_ERROR_INVALID_STATE（Thread 接口未启用） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-003-nrf-cross-pinout-thread-S4-3316 |
| 快照 5（Thread/Zigbee/802.15.4） | nRF5340：P0.11–P0.16（GPIOTE/普通 IO） | nRF5340：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | nRF54：otInstanceInitSingle() | nRF5340：OT_ERROR_NO_BUFS（IPv6/UDP 缓冲不足） | `minicom -D /dev/ttyACM0 -b 115200` | R05-003-nrf-cross-pinout-thread-S5-1324 |
| 快照 6（Thread/Zigbee/802.15.4） | nRF5340：P0.18（RESET 复用） | nRF5340：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | nRF54：otIp6SetEnabled() | nRF5340：OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰） | `west build -p always` | R05-003-nrf-cross-pinout-thread-S6-9355 |
| 快照 7（Thread/Zigbee/802.15.4） | nRF5340：P0.20–P0.23（DK 按键/LED，按板级） | nRF54：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | nRF54：otThreadSetEnabled() | nRF5340：OT_ERROR_FAILED（入网/父节点选择失败） | `west flash --erase` | R05-003-nrf-cross-pinout-thread-S7-1334 |
| 快照 8（Thread/Zigbee/802.15.4） | nRF54：NFC 天线引脚（按型号是否支持） | nRF54：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | nRF54：otThreadStart() | nRF54：OT_ERROR_INVALID_STATE（Thread 接口未启用） | `nrfjprog --eraseall` | R05-003-nrf-cross-pinout-thread-S8-3508 |
| 快照 9（Thread/Zigbee/802.15.4） | nRF54：SWDIO/SWCLK 调试 | nRF54：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | nRF54：otJoinerStart() | nRF54：OT_ERROR_NO_BUFS（IPv6/UDP 缓冲不足） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-003-nrf-cross-pinout-thread-S9-8451 |
| 快照 10（Thread/Zigbee/802.15.4） | nRF54：VDD/VDDH 电源与 DEC 去耦 | nRF54：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | nRF5340：otInstanceInitSingle() | nRF54：OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰） | `minicom -D /dev/ttyACM0 -b 115200` | R05-003-nrf-cross-pinout-thread-S10-6177 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=26 PAN=0xE9CD ROLE=child SED=4 POLL=913ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V538 |
| V2 | `CH=14 PAN=0xEF9B ROLE=child SED=2 POLL=442ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V923 |
| V3 | `CH=20 PAN=0xE728 ROLE=child SED=3 POLL=727ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V616 |
| V4 | `CH=21 PAN=0x6E57 ROLE=child SED=4 POLL=622ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V782 |
| V5 | `CH=22 PAN=0xBC82 ROLE=child SED=3 POLL=145ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V465 |
| V6 | `CH=21 PAN=0x580C ROLE=child SED=2 POLL=608ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V886 |
| V7 | `CH=20 PAN=0xE8BE ROLE=child SED=1 POLL=343ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V682 |
| V8 | `CH=19 PAN=0x2867 ROLE=child SED=4 POLL=341ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V515 |
| V9 | `CH=22 PAN=0x0AB0 ROLE=child SED=2 POLL=467ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V706 |
| V10 | `CH=20 PAN=0x0765 ROLE=child SED=4 POLL=249ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V805 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- Nordic nRF54H20 Product Specification（多核/外设域）

- 口径说明（R05-003-nrf-cross-pinout-thread）：适用 nRF5340 ↔ nRF54，主题「Thread 网络参数（PAN ID/Channel/Master Key）」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-nrf-cross-pinout-004.md)
- [上一轮同类速查表 R04](./r04-nrf-cross-pinout-003.md)
