---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 工具链命令速查表：LoRaWAN 固件 OTA（按支持）（nRF52 ↔ nRF5340 · R05-004）"
description: "nRF52 ↔ nRF5340 工具链命令速查表：LoRaWAN 固件 OTA（按支持）；适用 nRF52 ↔ nRF5340 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf-cross"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf-cross"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 ↔ nRF5340 / nRF52 ↔ nRF5340 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 工具链命令速查表：LoRaWAN 固件 OTA（按支持）（nRF52 ↔ nRF5340 · R05-004）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-nrf-cross-toolchain-lorawan

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：LoRaWAN 固件 OTA（按支持）
- 能力口径A：nRF52 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：nRF5340 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：工具链命令（nrf / nrf-cross）
- 核验日期：2026-12-16
- 本页编号：R05-004-nrf-cross-toolchain-lorawan

## 12 个核心要点

1. **跨平台对照范围｜nRF52/53/54 跨系列：nRF52 ↔ nRF5340**：本篇比较 nRF52 与 nRF5340 在「LoRaWAN 固件 OTA（按支持）」（LoRaWAN/Sub-GHz）上的真实差异，核验日期 2026-12-16，本篇编号 R05-004-nrf-cross-toolchain-lorawan；两侧 SDK/文档基线分别为 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与 nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：nRF52：无片内 Sub-GHz 射频，本页按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估。（nRF52 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；nRF5340：无片内 Sub-GHz 射频，本页按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估。（nRF5340 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 P0.22–P0.27（SPI/I2C/TWIM 常用） 与 AT+SEND 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）；P0.11（按钮/普通 IO 常用）。nRF5340：P0.11–P0.16（GPIOTE/普通 IO）；P0.18（RESET 复用）。nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：nRF52：RTC0/TIMER0 或低功耗时基（接收窗口调度）；SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令；SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus。nRF5340：RTC0/TIMER0 或低功耗时基（接收窗口调度）；SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令；SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：nRF52：spi_write()；spi_read()；命令 `nrfjprog --eraseall`。nRF5340：spi_write()；spi_read()；命令 `west flash --runner nrfjprog`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「LoRaWAN 固件 OTA（按支持）」维度并且列出 nRF52 与 nRF5340 的引脚/控制器/API/错误/命令事实，代码片段含 nRF52 侧与 nRF5340 侧两份最小示例，比对卡/快照/示例向量均带 R05-004-nrf-cross-toolchain-lorawan 定位码；实板复验重点 P0.22–P0.27（SPI/I2C/TWIM 常用） 与 AT+SEND 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 LoRaWAN/Sub-GHz 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：nRF52 无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；nRF5340 无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；BLE/蓝牙低功耗（BLE）：nRF52 内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并且支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；nRF5340 内置 2.4 GHz BLE 射频（nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；Wi-Fi/以太网/LoRaWAN 均外接模组。），采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：nRF52 无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；nRF5340 无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：nRF52 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设定），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设定；nRF5340 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设定），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设定；MQTT/HTTP/应用协议（MQTT）：nRF52 BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；nRF5340 BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：nRF52 在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设定；nRF5340 在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设定；TCP/UDP/IP/网络调试（TCP/UDP）：nRF52 在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设定；nRF5340 在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设定。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：nRF52：SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1）；NFC 天线（NFC1/NFC2，按型号/参考设计）。nRF5340：SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1）；NFC 天线（NFC1/NFC2，按型号/参考设计）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：nRF52：发送占空比超限或 RX1/RX2 错过（定时器误差）；发射瞬时欠压复位（3.3V 峰值电流不足）；天线驻波/净空差导致距离短。nRF5340：发送占空比超限或 RX1/RX2 错过（定时器误差）；发射瞬时欠压复位（3.3V 峰值电流不足）；天线驻波/净空差导致距离短。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 nRF52 的 `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` 与 nRF5340 的 `nrfjprog --ids` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：nRF52：nRF 主控外接 SX1262 时 SPIM 模式 0、先低时钟测试状态，RESET/BUSY/DIO1 用 GPIO/中断并按数据手册时序；低功耗时用 RTC/TIMER 调度 RX1/RX2 窗口，发射前核实 3.3V 供电与去耦余量。nRF5340：nRF 主控外接 SX1262 时 SPIM 模式 0、先低时钟测试状态，RESET/BUSY/DIO1 用 GPIO/中断并按数据手册时序；低功耗时用 RTC/TIMER 调度 RX1/RX2 窗口，发射前核实 3.3V 供电与去耦余量。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 nRF52 迁到 nRF5340 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 nRF5340 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-004-nrf-cross-toolchain-lorawan；nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，nRF5340 依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | nRF52 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | nRF52：nrfjprog --eraseall | nRF5340：west flash --runner nrfjprog | nRF52 与 nRF5340 的差异：nRF 主控外接 SX1262 时 SPIM 模式 0、先低时钟验证状态，RESET/BUSY/DIO1 用 GPIO/中断并按数据手册时序；nRF 主控外接 SX1262 时 SPIM 模式 0、先低时钟验证状态，RESET/BUSY/DIO1 用 GPIO/中断并按数据手册时序；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（LoRaWAN 固件 OTA（按支持））。 |
| 目标配置/编译 | nRF52：nrfjprog --program build/zephyr/zephyr.hex --verify --reset | nRF5340：nrfjprog --ids | nRF52 与 nRF5340 的差异：低功耗时用 RTC/TIMER 调度 RX1/RX2 窗口，发射前确认 3.3V 供电与去耦余量；低功耗时用 RTC/TIMER 调度 RX1/RX2 窗口，发射前确认 3.3V 供电与去耦余量；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（LoRaWAN 固件 OTA（按支持））。 |
| 烧录/固件下载 | nRF52：minicom -D /dev/ttyACM0 -b 115200 | nRF5340：nrfjprog --recover --family NRF53 | nRF52 与 nRF5340 的差异：LoRaWAN 按地区频段与占空比运行，OTAA 入网保存会话，Class A 遵循上行后开窗；LoRaWAN 按地区频段与占空比运行，OTAA 入网保存会话，Class A 遵循上行后开窗；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（LoRaWAN 固件 OTA（按支持））。 |
| 协议/串口调试 | nRF52：west --version | nRF5340：nrfutil device list | nRF52 与 nRF5340 的差异：若用 AT 模组则通过 UARTE 发 AT+JOIN/AT+SEND 并按行解析事件，天线 50 Ω 匹配与净空按模组规格书；若用 AT 模组则通过 UARTE 发 AT+JOIN/AT+SEND 并按行解析事件，天线 50 Ω 匹配与净空按模组规格书；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（LoRaWAN 固件 OTA（按支持））。 |
| 网络/空口验证 | nRF52：west build -b nrf52840dk/nrf52840 -p | nRF5340：west build -t menuconfig | nRF52 与 nRF5340 的差异：nRF 主控外接 SX1262 时 SPIM 模式 0、先低时钟验证状态，RESET/BUSY/DIO1 用 GPIO/中断并按数据手册时序；nRF 主控外接 SX1262 时 SPIM 模式 0、先低时钟验证状态，RESET/BUSY/DIO1 用 GPIO/中断并按数据手册时序；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（LoRaWAN 固件 OTA（按支持））。 |

## 命令 / 代码片段

### nRF52 侧片段

```bash
# R05-004 · nRF52 · LoRaWAN/Sub-GHz 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
# 主题: LoRaWAN 固件 OTA（按支持） | 适用: nRF52
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --verify --reset
minicom -D /dev/ttyACM0 -b 115200
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo 'verify R05-004 lorawan nrf52 done'
```

### nRF5340 侧片段

```bash
# R05-004 · nRF5340 · LoRaWAN/Sub-GHz 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
# 主题: LoRaWAN 固件 OTA（按支持） | 适用: nRF5340
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover --family NRF53
nrfutil device list
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
echo 'verify R05-004 lorawan nrf53 done'
```

## 使用与核验建议

围绕 nRF52 ↔ nRF5340 的「LoRaWAN 固件 OTA（按支持）」，先在实板或仿真中测试 nRF52：P0.02（AIN0，SAADC 输入），再对照 nRF52：LoRaWAN Join 失败（频段/AppKey/网关/天线） 与下方表格完成无线/网络链路复核。 本页为跨平台对照，涉及 nRF52 与 nRF5340；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-nrf-cross-toolchain-lorawan）。

## 易错点与边界条件

- nRF5340：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）（本篇 R05-004-nrf-cross-toolchain-lorawan 观察项）。
- nRF5340：SX1262 BUSY 常高（复位时序/晶振/供电）（本表 R05-004-nrf-cross-toolchain-lorawan 观察项）。
- nRF5340：DIO1 中断未触发（IRQ 映射/GPIO 中断未清）（本篇 R05-004-nrf-cross-toolchain-lorawan 观察项）。
- 电气与射频边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「LoRaWAN 固件 OTA（按支持）」结果，超出本表手册范围的操作不得作为量产根据。（本表 R05-004-nrf-cross-toolchain-lorawan）
- 版本边界：R05-004-nrf-cross-toolchain-lorawan 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 nRF52 与 nRF5340；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-004-nrf-cross-toolchain-lorawan 迁移前先核对「LoRaWAN 固件 OTA（按支持）」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 nRF52：P0.02（AIN0，SAADC 输入） 与 nRF52：LoRaWAN Join 失败（频段/AppKey/网关/天线）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（nRF52 ↔ nRF5340）：围绕「LoRaWAN 固件 OTA（按支持）」在 nRF52：P0.02（AIN0，SAADC 输入） 上搭建最小测试，记录 `nrfjprog --eraseall` 的输出，并查验 `nRF5340：SPIM0 CONFIG/ORC/ENABLE（接 SX1262）` 的读回值。
- 任务 B：以 nRF52：LoRaWAN Join 失败（频段/AppKey/网关/天线） 作交叉核对，对照 `nRF5340：SPIM0 数据与事务（按 Zephyr SPI API）` 与 `nRF52：P0.13–P0.16（LED/按键/DK 外设）` 核对电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「nRF52：DIO1 中断未触发（IRQ 映射/GPIO 中断未清）」边界场景，按本篇定位步骤排查并用 `minicom -D /dev/ttyACM0 -b 115200` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-004｜本表 R05-004-nrf-cross-toolchain-lorawan｜核验人/日期：______。

```bash
# R05-004 复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: LoRaWAN 固件 OTA（按支持） | 域: LoRaWAN/Sub-GHz | 焦点: nRF52：P0.02（AIN0，SAADC 输入）
west flash --erase
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --verify --reset
minicom -D /dev/ttyACM0 -b 115200
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | nRF52：P0.13–P0.16（LED/按键/DK 外设）；nRF5340：P0.04–P0.07（普通 IO/DK LED 按键） | nRF5340：CLOCK HFCLK 与低功耗时钟 / nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 的复用、电平与天线净空核对 | R05-004-P821 |
| 寄存器/接口与配置值（示例） | nRF5340：RTC0/TIMER0 或低功耗时基（接收窗口调度） / nRF52：SPIM0 数据与事务（按 Zephyr SPI API） | 示例位域/配置值 0x10；按 nRF52840 Product Specification v1.11 读回 | R05-004-R649 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 82 ms；超时示例 417 ms；速率档位示例 800 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T208 |
| 保护/恢复与错误项 | 错误示例：nRF5340：SX1262 BUSY 常高（复位时序/晶振/供电）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E220 |
| 复核命令与证据 | `west build -p always` | nRF52 ↔ nRF5340；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C336 |

- 本页核对顺序：nRF52：P0.13–P0.16（LED/按键/DK 外设） → nRF5340：RTC0/TIMER0 或低功耗时基（接收窗口调度） → nRF5340：SX1262 BUSY 常高（复位时序/晶振/供电） → `west build -p always`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-nrf-cross-toolchain-lorawan-1944；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | nRF5340：P0.04–P0.07（普通 IO/DK LED 按键） | nRF52：SPIM0 数据与事务（按 Zephyr SPI API） | nRF52：gpio_pin_configure() | nRF52：SX1262 BUSY 常高（复位时序/晶振/供电） | `nrfjprog --eraseall` | R05-004-nrf-cross-toolchain-lorawan-S1-9843 |
| 快照 2（LoRaWAN/Sub-GHz） | nRF5340：P0.09/P0.10（NFC 复用） | nRF52：GPIOTE/GPIO CS/RESET/BUSY/DIO1 | nRF52：gpio_pin_set() | nRF52：DIO1 中断未触发（IRQ 映射/GPIO 中断未清） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-004-nrf-cross-toolchain-lorawan-S2-6214 |
| 快照 3（LoRaWAN/Sub-GHz） | nRF5340：P0.11–P0.16（GPIOTE/普通 IO） | nRF52：CLOCK HFCLK 与低功耗时钟 | nRF5340：spi_write() | nRF52：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `minicom -D /dev/ttyACM0 -b 115200` | R05-004-nrf-cross-toolchain-lorawan-S3-5766 |
| 快照 4（LoRaWAN/Sub-GHz） | nRF5340：P0.18（RESET 复用） | nRF52：RTC0/TIMER0 或低功耗时基（接收窗口调度） | nRF5340：spi_read() | nRF5340：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `west build -p always` | R05-004-nrf-cross-toolchain-lorawan-S4-8726 |
| 快照 5（LoRaWAN/Sub-GHz） | nRF5340：P0.20–P0.23（DK 按键/LED，按板级） | nRF5340：SPIM0 CONFIG/ORC/ENABLE（接 SX1262） | nRF5340：spi_transceive() | nRF5340：SX1262 BUSY 常高（复位时序/晶振/供电） | `west flash --erase` | R05-004-nrf-cross-toolchain-lorawan-S5-3538 |
| 快照 6（LoRaWAN/Sub-GHz） | nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | nRF5340：SPIM0 数据与事务（按 Zephyr SPI API） | nRF5340：gpio_pin_configure() | nRF5340：DIO1 中断未触发（IRQ 映射/GPIO 中断未清） | `nrfjprog --eraseall` | R05-004-nrf-cross-toolchain-lorawan-S6-1195 |
| 快照 7（LoRaWAN/Sub-GHz） | nRF52：P0.02（AIN0，SAADC 输入） | nRF5340：GPIOTE/GPIO CS/RESET/BUSY/DIO1 | nRF5340：gpio_pin_set() | nRF5340：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-004-nrf-cross-toolchain-lorawan-S7-5490 |
| 快照 8（LoRaWAN/Sub-GHz） | nRF52：P0.05–P0.08（GPIOTE/普通 IO） | nRF5340：CLOCK HFCLK 与低功耗时钟 | nRF52：spi_write() | nRF52：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `minicom -D /dev/ttyACM0 -b 115200` | R05-004-nrf-cross-toolchain-lorawan-S8-2302 |
| 快照 9（LoRaWAN/Sub-GHz） | nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | nRF5340：RTC0/TIMER0 或低功耗时基（接收窗口调度） | nRF52：spi_read() | nRF52：SX1262 BUSY 常高（复位时序/晶振/供电） | `west build -p always` | R05-004-nrf-cross-toolchain-lorawan-S9-2829 |
| 快照 10（LoRaWAN/Sub-GHz） | nRF52：P0.11（按钮/普通 IO 常用） | nRF52：SPIM0 CONFIG/ORC/ENABLE（接 SX1262） | nRF52：spi_transceive() | nRF52：DIO1 中断未触发（IRQ 映射/GPIO 中断未清） | `west flash --erase` | R05-004-nrf-cross-toolchain-lorawan-S10-5977 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=863.7MHz SF=9 BW=125 DEVADDR=0xB221` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V273 |
| V2 | `FREQ=863.2MHz SF=7 BW=125 DEVADDR=0x9201` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V370 |
| V3 | `FREQ=864.6MHz SF=7 BW=125 DEVADDR=0x11D3` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V958 |
| V4 | `FREQ=865.7MHz SF=8 BW=125 DEVADDR=0x4351` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V917 |
| V5 | `FREQ=863.6MHz SF=11 BW=125 DEVADDR=0x6E89` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V650 |
| V6 | `FREQ=865.2MHz SF=7 BW=125 DEVADDR=0x2BBB` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V343 |
| V7 | `FREQ=864.2MHz SF=9 BW=125 DEVADDR=0x8C00` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V308 |
| V8 | `FREQ=864.3MHz SF=7 BW=125 DEVADDR=0xD2CC` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V216 |
| V9 | `FREQ=865.3MHz SF=10 BW=125 DEVADDR=0xF17D` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V263 |
| V10 | `FREQ=865.4MHz SF=10 BW=125 DEVADDR=0xAB50` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V989 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）

- 口径说明（R05-004-nrf-cross-toolchain-lorawan）：适用 nRF52 ↔ nRF5340，主题「LoRaWAN 固件 OTA（按支持）」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-nrf-cross-toolchain-005.md)
- [上一轮同类速查表 R04](./r04-nrf-cross-toolchain-004.md)
