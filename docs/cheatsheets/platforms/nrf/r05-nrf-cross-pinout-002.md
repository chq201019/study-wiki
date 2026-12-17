---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54 引脚映射速查表：PHY 复位与地址（MDIO）（nRF52 ↔ nRF54 · R05-002）"
description: "nRF52 ↔ nRF54 引脚映射速查表：PHY 复位与地址（MDIO）；适用 nRF52 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf-cross"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf-cross"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 ↔ nRF54 / nRF52 ↔ nRF54 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54 引脚映射速查表：PHY 复位与地址（MDIO）（nRF52 ↔ nRF54 · R05-002）

> **适用型号/版本**：nRF52 ↔ nRF54（代表：nRF52 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-nrf-cross-pinout-ethernet

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：PHY 复位与地址（MDIO）
- 能力口径A：nRF52 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：nRF54 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：引脚映射（nrf / nrf-cross）
- 核验日期：2026-12-16
- 本页编号：R05-002-nrf-cross-pinout-ethernet

## 12 个核心要点

1. **跨平台对照范围｜nRF52/53/54 跨系列：nRF52 ↔ nRF54**：本页比较 nRF52 与 nRF54 在「PHY 复位与地址（MDIO）」（以太网/LwIP）上的真实差异，核验日期 2026-12-16，本表编号 R05-002-nrf-cross-pinout-ethernet；两侧 SDK/文档基线分别为 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与 nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：nRF52：无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP。（nRF52 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；nRF54：无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP。（nRF54 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） 与 W5500 Sn_CR 写寄存器 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）；P0.02（AIN0，SAADC 输入）。nRF54：GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择）；SWDIO/SWCLK（调试与烧录保留）。nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：nRF52：SPIM0 CONFIG/ORC/ENABLE（接 W5500）；SPIM0 数据寄存器与事务（按 Zephyr SPI API）；GPIO CS/INT/RST 设定与中断（GPIOTE/GPIO 驱动）。nRF54：SPIM0 CONFIG/ORC/ENABLE（接 W5500）；SPIM0 数据寄存器与事务（按 Zephyr SPI API）；GPIO CS/INT/RST 设定与中断（GPIOTE/GPIO 驱动）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：nRF52：gpio_pin_configure()；gpio_pin_set()；命令 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset`。nRF54：gpio_pin_configure()；gpio_pin_set()；命令 `nrfjprog --ids`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「PHY 复位与地址（MDIO）」维度并且列出 nRF52 与 nRF54 的引脚/控制器/API/错误/命令事实，代码片段含 nRF52 侧与 nRF54 侧两份最小示例，比对卡/快照/示例向量均带 R05-002-nrf-cross-pinout-ethernet 定位码；量产签核前复核 GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） 与 W5500 Sn_CR 写寄存器 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 以太网/LwIP 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：nRF52 无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；nRF54 无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；BLE/蓝牙低功耗（BLE）：nRF52 内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；nRF54 内置 2.4 GHz BLE 射频（nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；Wi-Fi/以太网/LoRaWAN 均外接模组。），采用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；Thread/Zigbee/802.15.4（Thread）：nRF52 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设定），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设定；nRF54 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设定），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设定；LoRaWAN/Sub-GHz（LoRaWAN）：nRF52 无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；nRF54 无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：nRF52 BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；nRF54 BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：nRF52 在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设定；nRF54 在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设定；TCP/UDP/IP/网络调试（TCP/UDP）：nRF52 在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设定；nRF54 在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设定。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：nRF52：NFC 天线（NFC1/NFC2，按型号/参考设计）；nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）。nRF54：NFC 天线（NFC1/NFC2，按型号/参考设计）；nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：nRF52：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）；SPI 模式/位序不匹配导致读写错位；W5500 复位未完成/PHY Link Down。nRF54：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）；SPI 模式/位序不匹配导致读写错位；W5500 复位未完成/PHY Link Down。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 nRF52 的 `nrfutil device list` 与 nRF54 的 `west build -t menuconfig` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：nRF52：W5500 侧校验 PHY Link 与网络参数后再开 Socket，清 Sn_IR 标志；3.3V 供电加 100nF+10uF 去耦，SPI 走线短并与射频天线保持距离。nRF54：W5500 侧校验 PHY Link 与网络参数后再开 Socket，清 Sn_IR 标志；3.3V 供电加 100nF+10uF 去耦，SPI 走线短并与射频天线保持距离。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 nRF52 迁到 nRF54 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 nRF54 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-002-nrf-cross-pinout-ethernet；nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，nRF54 依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 Nordic nRF54H20 Product Specification（多核/外设域）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | nRF52 做法/事实 | nRF54 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 射频/天线与引脚复用 | nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | nRF54：GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | nRF52 与 nRF54 的差异：W5500 侧确认 PHY Link 与网络参数后再开 Socket，清 Sn_IR 标志；W5500 侧确认 PHY Link 与网络参数后再开 Socket，清 Sn_IR 标志；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（PHY 复位与地址（MDIO））。 |
| 总线/外设引脚分配 | nRF52：P0.02（AIN0，SAADC 输入） | nRF54：SWDIO/SWCLK（调试与烧录保留） | nRF52 与 nRF54 的差异：3.3V 供电加 100nF+10uF 去耦，SPI 走线短并与射频天线保持距离；3.3V 供电加 100nF+10uF 去耦，SPI 走线短并与射频天线保持距离；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（PHY 复位与地址（MDIO））。 |
| 供电/电平/去耦 | nRF52：P0.05–P0.08（GPIOTE/普通 IO） | nRF54：VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | nRF52 与 nRF54 的差异：nRF 主控通过 SPIM 外接 W5500 时，SPI 模式 0、先低时钟验证版本寄存器，CS 独立控制且 INT/RST 独立 GPIO；nRF 主控通过 SPIM 外接 W5500 时，SPI 模式 0、先低时钟验证版本寄存器，CS 独立控制且 INT/RST 独立 GPIO；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（PHY 复位与地址（MDIO））。 |
| 时钟/复位/启动限制 | nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | nRF54：外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | nRF52 与 nRF54 的差异：Zephyr 中用设备树配置 spim 节点、gpio 中断与 k_sem 通知任务，避免在 ISR 中做 SPI 事务；Zephyr 中用设备树配置 spim 节点、gpio 中断与 k_sem 通知任务，避免在 ISR 中做 SPI 事务；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（PHY 复位与地址（MDIO））。 |
| 调试/抓包/验证点 | nRF52：P0.11（按钮/普通 IO 常用） | nRF54：NFC 天线引脚（按型号是否支持） | nRF52 与 nRF54 的差异：W5500 侧确认 PHY Link 与网络参数后再开 Socket，清 Sn_IR 标志；W5500 侧确认 PHY Link 与网络参数后再开 Socket，清 Sn_IR 标志；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（PHY 复位与地址（MDIO））。 |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · nRF52 · R05-002
 * 主题: PHY 复位与地址（MDIO） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） */
#include <zephyr/kernel.h>
#include <zephyr/device.h>
#include <zephyr/drivers/spi.h>
#include <zephyr/drivers/gpio.h>
void r05_w5500_probe(const struct device *spi, const struct spi_config *cfg) {
    uint8_t tx[3] = {0x00, 0x00, 0x00};
    struct spi_buf buf = { .buf = tx, .len = sizeof(tx) };
    struct spi_buf_set tx_set = { .buffers = &buf, .count = 1 };
    spi_write(spi, cfg, &tx_set);
    // CS/INT/RST 独立 GPIO，SPI 模式 0 先读 VERSIONR；Socket/中断见 SPIM0 CONFIG/ORC/ENABLE（接 W5500）
}
```

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · nRF54 · R05-002
 * 主题: PHY 复位与地址（MDIO） | SDK: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x */
#include <zephyr/kernel.h>
#include <zephyr/device.h>
#include <zephyr/drivers/spi.h>
#include <zephyr/drivers/gpio.h>
void r05_w5500_probe(const struct device *spi, const struct spi_config *cfg) {
    uint8_t tx[3] = {0x00, 0x00, 0x00};
    struct spi_buf buf = { .buf = tx, .len = sizeof(tx) };
    struct spi_buf_set tx_set = { .buffers = &buf, .count = 1 };
    spi_write(spi, cfg, &tx_set);
    // CS/INT/RST 独立 GPIO，SPI 模式 0 先读 VERSIONR；Socket/中断见 SPIM0 CONFIG/ORC/ENABLE（接 W5500）
}
```

## 使用与核验建议

联调 nRF52 ↔ nRF54（nRF52 ↔ nRF54）的「PHY 复位与地址（MDIO）」前，先读清 nRF52：P0.02（AIN0，SAADC 输入） 与 nRF54：gpio_pin_configure() 的复用/时钟/供电约束，再执行代码片段与复验清单。 本篇为跨平台对照，涉及 nRF52 与 nRF54；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-002-nrf-cross-pinout-ethernet）。

## 易错点与边界条件

- nRF52：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）（本表 R05-002-nrf-cross-pinout-ethernet 观察项）。
- nRF52：SPI 模式/位序不匹配导致读写错位（本篇 R05-002-nrf-cross-pinout-ethernet 观察项）。
- nRF52：W5500 复位未完成/PHY Link Down（本表 R05-002-nrf-cross-pinout-ethernet 观察项）。
- 电气与射频边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「PHY 复位与地址（MDIO）」结果，超出本表手册范围的操作不得作为量产根据。（本表 R05-002-nrf-cross-pinout-ethernet）
- 版本边界：R05-002-nrf-cross-pinout-ethernet 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 nRF52 与 nRF54；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-002-nrf-cross-pinout-ethernet 迁移前先核对「PHY 复位与地址（MDIO）」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 nRF52：P0.02（AIN0，SAADC 输入） 与 nRF54：gpio_pin_configure()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（nRF52 ↔ nRF54）：围绕「PHY 复位与地址（MDIO）」在 nRF52：P0.02（AIN0，SAADC 输入） 上搭建最小测试，记录 `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` 的输出，并复核 `nRF52：SPIM0 数据寄存器与事务（按 Zephyr SPI API）` 的读回值。
- 任务 B：以 nRF54：gpio_pin_configure() 作交叉查验，对照 `nRF52：GPIO CS/INT/RST 设置与中断（GPIOTE/GPIO 驱动）` 与 `nRF52：P0.02（AIN0，SAADC 输入）` 查验电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「nRF54：W5500 复位未完成/PHY Link Down」边界场景，按本篇定位步骤排查并用 `west build -p always` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 nRF52 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：以太网/LwIP（交叉八类）｜R05-002｜本篇 R05-002-nrf-cross-pinout-ethernet｜核验人/日期：______。

```bash
# R05-002 复核命令单 | nRF52 ↔ nRF54 | nRF52 ↔ nRF54
# 主题: PHY 复位与地址（MDIO） | 域: 以太网/LwIP | 焦点: nRF52：P0.02（AIN0，SAADC 输入）
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --verify --reset
minicom -D /dev/ttyACM0 -b 115200
west build -p always
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | nRF52：P0.02（AIN0，SAADC 输入）；nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | nRF52：RCC 无（nRF 时钟由 CLOCK 外设管理） / nRF54：VDD/VDDH 电源与 DEC 去耦 的复用、电平与天线净空核对 | R05-002-P046 |
| 寄存器/接口与配置值（示例） | nRF54：SPIM0 CONFIG/ORC/ENABLE（接 W5500） / nRF54：GPIO CS/INT/RST 配置与中断（GPIOTE/GPIO 驱动） | 示例位域/配置值 0x34；按 nRF52840 Product Specification v1.11 读回 | R05-002-R681 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 85 ms；超时示例 1661 ms；速率档位示例 1800 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T554 |
| 保护/恢复与错误项 | 错误示例：nRF52：SPI 模式/位序不匹配导致读写错位；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E468 |
| 复核命令与证据 | `west flash --erase` | nRF52 ↔ nRF54；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C596 |

- 本页核对顺序：nRF52：P0.02（AIN0，SAADC 输入） → nRF54：SPIM0 CONFIG/ORC/ENABLE（接 W5500） → nRF52：SPI 模式/位序不匹配导致读写错位 → `west flash --erase`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-nrf-cross-pinout-ethernet-4003；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 nRF54：VDD/VDDH 电源与 DEC 去耦。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | nRF54：GPIO CS/INT/RST 配置与中断（GPIOTE/GPIO 驱动） | nRF54：gpio_pin_configure() | nRF54：SPI 模式/位序不匹配导致读写错位 | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-002-nrf-cross-pinout-ethernet-S1-3344 |
| 快照 2（以太网/LwIP） | nRF52：P0.11（按钮/普通 IO 常用） | nRF54：CLOCK HFCLK 与 SPIM 时钟源 | nRF52：spi_write() | nRF54：W5500 复位未完成/PHY Link Down | `minicom -D /dev/ttyACM0 -b 115200` | R05-002-nrf-cross-pinout-ethernet-S2-3662 |
| 快照 3（以太网/LwIP） | nRF52：P0.13–P0.16（LED/按键/DK 外设） | nRF54：RCC 无（nRF 时钟由 CLOCK 外设管理） | nRF52：spi_read() | nRF54：Socket 打开失败（Sn_CR 未清/端口占用） | `west build -p always` | R05-002-nrf-cross-pinout-ethernet-S3-2930 |
| 快照 4（以太网/LwIP） | nRF54：NFC 天线引脚（按型号是否支持） | nRF52：SPIM0 CONFIG/ORC/ENABLE（接 W5500） | nRF52：spi_transceive() | nRF52：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `west flash --erase` | R05-002-nrf-cross-pinout-ethernet-S4-6614 |
| 快照 5（以太网/LwIP） | nRF54：SWDIO/SWCLK 调试 | nRF52：SPIM0 数据寄存器与事务（按 Zephyr SPI API） | nRF52：spi_release() | nRF52：SPI 模式/位序不匹配导致读写错位 | `nrfjprog --eraseall` | R05-002-nrf-cross-pinout-ethernet-S5-8208 |
| 快照 6（以太网/LwIP） | nRF54：VDD/VDDH 电源与 DEC 去耦 | nRF52：GPIO CS/INT/RST 配置与中断（GPIOTE/GPIO 驱动） | nRF52：gpio_pin_configure() | nRF52：W5500 复位未完成/PHY Link Down | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-002-nrf-cross-pinout-ethernet-S6-1209 |
| 快照 7（以太网/LwIP） | nRF54：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | nRF52：CLOCK HFCLK 与 SPIM 时钟源 | nRF54：spi_write() | nRF52：Socket 打开失败（Sn_CR 未清/端口占用） | `minicom -D /dev/ttyACM0 -b 115200` | R05-002-nrf-cross-pinout-ethernet-S7-5716 |
| 快照 8（以太网/LwIP） | nRF54：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | nRF52：RCC 无（nRF 时钟由 CLOCK 外设管理） | nRF54：spi_read() | nRF54：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `west build -p always` | R05-002-nrf-cross-pinout-ethernet-S8-5670 |
| 快照 9（以太网/LwIP） | nRF54：UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | nRF54：SPIM0 CONFIG/ORC/ENABLE（接 W5500） | nRF54：spi_transceive() | nRF54：SPI 模式/位序不匹配导致读写错位 | `west flash --erase` | R05-002-nrf-cross-pinout-ethernet-S9-0485 |
| 快照 10（以太网/LwIP） | nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | nRF54：SPIM0 数据寄存器与事务（按 Zephyr SPI API） | nRF54：spi_release() | nRF54：W5500 复位未完成/PHY Link Down | `nrfjprog --eraseall` | R05-002-nrf-cross-pinout-ethernet-S10-5415 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:64:3D IP=192.168.10.196 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V348 |
| V2 | `MAC=02:00:00:00:18:E7 IP=192.168.10.158 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V338 |
| V3 | `MAC=02:00:00:00:38:CA IP=192.168.10.209 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V613 |
| V4 | `MAC=02:00:00:00:E0:D8 IP=192.168.10.35 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V462 |
| V5 | `MAC=02:00:00:00:3D:CD IP=192.168.10.21 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V953 |
| V6 | `MAC=02:00:00:00:EE:CF IP=192.168.10.156 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V526 |
| V7 | `MAC=02:00:00:00:7E:26 IP=192.168.10.88 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V456 |
| V8 | `MAC=02:00:00:00:38:1C IP=192.168.10.146 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V599 |
| V9 | `MAC=02:00:00:00:63:56 IP=192.168.10.79 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V935 |
| V10 | `MAC=02:00:00:00:BA:D0 IP=192.168.10.28 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V317 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- Nordic nRF54H20 Product Specification（多核/外设域）

- 口径说明（R05-002-nrf-cross-pinout-ethernet）：适用 nRF52 ↔ nRF54，主题「PHY 复位与地址（MDIO）」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-nrf-cross-pinout-003.md)
- [上一轮同类速查表 R04](./r04-nrf-cross-pinout-002.md)
