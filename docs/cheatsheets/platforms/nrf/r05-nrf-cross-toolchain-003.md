---
title: "nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 工具链命令速查表：Thread 安全与密钥轮换（nRF5340 ↔ nRF54 · R05-003）"
description: "nRF5340 ↔ nRF54 工具链命令速查表：Thread 安全与密钥轮换；适用 nRF5340 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf-cross"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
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

# nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 工具链命令速查表：Thread 安全与密钥轮换（nRF5340 ↔ nRF54 · R05-003）

> **适用型号/版本**：nRF5340 ↔ nRF54（代表：nRF5340 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-nrf-cross-toolchain-thread

## 适用范围与版本

- 适用型号：nRF5340 ↔ nRF54
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：Thread 安全与密钥轮换
- 能力口径A：nRF5340 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。
- 能力口径B：nRF54 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：工具链命令（nrf / nrf-cross）
- 核验日期：2026-12-16
- 本页编号：R05-003-nrf-cross-toolchain-thread

## 12 个核心要点

1. **跨平台对照范围｜nRF52/53/54 跨系列：nRF5340 ↔ nRF54**：本篇比较 nRF5340 与 nRF54 在「Thread 安全与密钥轮换」（Thread/Zigbee/802.15.4）上的真实差异，核验日期 2026-12-16，本表编号 R05-003-nrf-cross-toolchain-thread；两侧 SDK/文档基线分别为 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与 nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：nRF5340：内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设定），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设定。（nRF5340 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。）；nRF54：内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设定），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设定。（nRF54 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） 与 otInstanceInitSingle() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：nRF5340：P0.04–P0.07（普通 IO/DK LED 按键）；P0.09/P0.10（NFC 复用）。nRF54：SWDIO/SWCLK 调试；VDD/VDDH 电源与 DEC 去耦。nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：nRF5340：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1）；RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS）；CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT）。nRF54：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS）；CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT）；POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：nRF5340：otIp6SetEnabled()；otThreadSetEnabled()；命令 `west flash --erase`。nRF54：otIp6SetEnabled()；otThreadSetEnabled()；命令 `nrfjprog --eraseall`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「Thread 安全与密钥轮换」维度并且列出 nRF5340 与 nRF54 的引脚/控制器/API/错误/命令事实，代码片段含 nRF5340 侧与 nRF54 侧两份最小示例，复核卡/快照/示例向量均带 R05-003-nrf-cross-toolchain-thread 定位码；设置前核对 TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） 与 otInstanceInitSingle() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 Thread/Zigbee/802.15.4 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：nRF5340 无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；nRF54 无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；BLE/蓝牙低功耗（BLE）：nRF5340 内置 2.4 GHz BLE 射频（nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；Wi-Fi/以太网/LoRaWAN 均外接模组。），运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；nRF54 内置 2.4 GHz BLE 射频（nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；Wi-Fi/以太网/LoRaWAN 均外接模组。），运用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：nRF5340 无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；nRF54 无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；LoRaWAN/Sub-GHz（LoRaWAN）：nRF5340 无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；nRF54 无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：nRF5340 BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；nRF54 BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：nRF5340 在 Zephyr + OpenThread/Thread 上运用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置；nRF54 在 Zephyr + OpenThread/Thread 上运用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置；TCP/UDP/IP/网络调试（TCP/UDP）：nRF5340 在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置；nRF54 在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：nRF5340：nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）；W5500 SPI 以太网模块（SPIM + CS/INT）。nRF54：nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）；W5500 SPI 以太网模块（SPIM + CS/INT）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：nRF5340：NRF_ERROR_NOT_SUPPORTED（型号不支持 802.15.4）；Thread 入网失败（Master Key/PAN ID/Channel/边界路由器不匹配）；IPv6 前缀未下发（OTBR NAT64/SLAAC 设定）。nRF54：NRF_ERROR_NOT_SUPPORTED（型号不支持 802.15.4）；Thread 入网失败（Master Key/PAN ID/Channel/边界路由器不匹配）；IPv6 前缀未下发（OTBR NAT64/SLAAC 设定）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 nRF5340 的 `nrfjprog --eraseall` 与 nRF54 的 `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：nRF5340：SED 通过父节点轮询与睡眠降低功耗，广播/组播需节流；BLE 与 802.15.4 共用 2.4 GHz 射频时由 NCS 的 Radio 共存调度分时，应用切勿直接抢占 RADIO 外设。nRF54：SED 通过父节点轮询与睡眠降低功耗，广播/组播需节流；BLE 与 802.15.4 共用 2.4 GHz 射频时由 NCS 的 Radio 共存调度分时，应用切勿直接抢占 RADIO 外设。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 nRF5340 迁到 nRF54 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 nRF54 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-003-nrf-cross-toolchain-thread；nRF5340 根据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射），nRF54 根据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 Nordic nRF54H20 Product Specification（多核/外设域）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | nRF5340 做法/事实 | nRF54 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | nRF5340：west flash --erase | nRF54：nrfjprog --eraseall | nRF5340 与 nRF54 的差异：SED 通过父节点轮询与睡眠降低功耗，广播/组播需节流；SED 通过父节点轮询与睡眠降低功耗，广播/组播需节流；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（Thread 安全与密钥轮换）。 |
| 目标配置/编译 | nRF5340：nrfjprog --eraseall | nRF54：nrfjprog --program build/zephyr/zephyr.hex --verify --reset | nRF5340 与 nRF54 的差异：BLE 与 802.15.4 共用 2.4 GHz 射频时由 NCS 的 Radio 共存调度分时，应用不要直接抢占 RADIO 外设；BLE 与 802.15.4 共用 2.4 GHz 射频时由 NCS 的 Radio 共存调度分时，应用不要直接抢占 RADIO 外设；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（Thread 安全与密钥轮换）。 |
| 烧录/固件下载 | nRF5340：nrfjprog --program build/zephyr/zephyr.hex --verify --reset | nRF54：minicom -D /dev/ttyACM0 -b 115200 | nRF5340 与 nRF54 的差异：天线 50 Ω 匹配、HSE/HFCLK 与电源去耦按 Nordic 参考设计，抓包核对信道与帧计数器；天线 50 Ω 匹配、HSE/HFCLK 与电源去耦按 Nordic 参考设计，抓包核对信道与帧计数器；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（Thread 安全与密钥轮换）。 |
| 协议/串口调试 | nRF5340：minicom -D /dev/ttyACM0 -b 115200 | nRF54：west --version | nRF5340 与 nRF54 的差异：nRF 系列运行 OpenThread 时需在 NCS/Zephyr 中启用 802.15.4 与 OpenThread，配置网络参数（Channel、PAN ID、Master Key）并对接边界路由器；nRF 系列运行 OpenThread 时需在 NCS/Zephyr 中启用 802.15.4 与 OpenThread，配置网络参数（Channel、PAN ID、Master Key）并对接边界路由器；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（Thread 安全与密钥轮换）。 |
| 网络/空口验证 | nRF5340：west --version | nRF54：west build -b nrf54l15dk/nrf54l15/cpuapp -p | nRF5340 与 nRF54 的差异：SED 通过父节点轮询与睡眠降低功耗，广播/组播需节流；SED 通过父节点轮询与睡眠降低功耗，广播/组播需节流；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（Thread 安全与密钥轮换）。 |

## 命令 / 代码片段

### nRF5340 侧片段

```bash
# R05-003 · nRF5340 · Thread/Zigbee/802.15.4 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
# 主题: Thread 安全与密钥轮换 | 适用: nRF5340
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
west flash --erase
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --verify --reset
minicom -D /dev/ttyACM0 -b 115200
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo 'verify R05-003 thread nrf53 done'
```

### nRF54 侧片段

```bash
# R05-003 · nRF54 · Thread/Zigbee/802.15.4 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
# 主题: Thread 安全与密钥轮换 | 适用: nRF54
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --verify --reset
minicom -D /dev/ttyACM0 -b 115200
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
echo 'verify R05-003 thread nrf54 done'
```

## 使用与核验建议

本表面向 nRF5340 ↔ nRF54（nRF5340 ↔ nRF54）的「Thread 安全与密钥轮换」场景，先锁定焦点接口 nRF54：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） 与 nRF5340：otThreadSetEnabled()，再按对照表规划引脚、电平、协议栈设定、命令与测试点。 本页为跨平台对照，涉及 nRF5340 与 nRF54；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-nrf-cross-toolchain-thread）。

## 易错点与边界条件

- nRF54：OT_ERROR_NO_BUFS（IPv6/UDP 缓冲不足）（本表 R05-003-nrf-cross-toolchain-thread 观察项）。
- nRF54：OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰）（本篇 R05-003-nrf-cross-toolchain-thread 观察项）。
- nRF54：OT_ERROR_FAILED（入网/父节点选择失败）（本篇 R05-003-nrf-cross-toolchain-thread 观察项）。
- 电气边界：nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 nRF54：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册查验，实板异常先断电量测再上电。（本篇 R05-003-nrf-cross-toolchain-thread）
- 版本边界：R05-003-nrf-cross-toolchain-thread 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 nRF5340 与 nRF54；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-003-nrf-cross-toolchain-thread 迁移前先核对「Thread 安全与密钥轮换」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 nRF54：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） 与 nRF5340：otThreadSetEnabled()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（nRF5340 ↔ nRF54）：围绕「Thread 安全与密钥轮换」在 nRF54：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） 上搭建最小复验，记录 `minicom -D /dev/ttyACM0 -b 115200` 的输出，并比对 `nRF5340：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS）` 的读回值。
- 任务 B：以 nRF5340：otThreadSetEnabled() 作交叉排查，对照 `nRF5340：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT）` 与 `nRF54：NFC 天线引脚（按型号是否支持）` 排查电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「nRF5340：OT_ERROR_FAILED（入网/父节点选择失败）」边界场景，按本表定位步骤排查并用 `west flash --erase` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 nRF5340 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-003｜本表 R05-003-nrf-cross-toolchain-thread｜核验人/日期：______。

```bash
# R05-003 复核命令单 | nRF5340 ↔ nRF54 | nRF5340 ↔ nRF54
# 主题: Thread 安全与密钥轮换 | 域: Thread/Zigbee/802.15.4 | 焦点: nRF54：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT）
nrfjprog --program build/zephyr/zephyr.hex --verify --reset
minicom -D /dev/ttyACM0 -b 115200
west build -p always
west flash --erase
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | nRF54：NFC 天线引脚（按型号是否支持）；nRF54：VDD/VDDH 电源与 DEC 去耦 | nRF54：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） / nRF5340：P0.04–P0.07（普通 IO/DK LED 按键） 的复用、电平与天线净空核对 | R05-003-P278 |
| 寄存器/接口与配置值（示例） | nRF54：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） / nRF54：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | 示例位域/配置值 0x54；按 nRF5340 Product Specification v1.8 读回 | R05-003-R390 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 78 ms；超时示例 1502 ms；速率档位示例 1500 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T819 |
| 保护/恢复与错误项 | 错误示例：nRF54：OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E494 |
| 复核命令与证据 | `nrfjprog --eraseall` | nRF5340 ↔ nRF54；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C502 |

- 本页核对顺序：nRF54：NFC 天线引脚（按型号是否支持） → nRF54：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） → nRF54：OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰） → `nrfjprog --eraseall`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-nrf-cross-toolchain-thread-8287；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 nRF5340：P0.04–P0.07（普通 IO/DK LED 按键）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | nRF54：VDD/VDDH 电源与 DEC 去耦 | nRF54：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | nRF5340：otInstanceInitSingle() | nRF5340：OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰） | `minicom -D /dev/ttyACM0 -b 115200` | R05-003-nrf-cross-toolchain-thread-S1-8309 |
| 快照 2（Thread/Zigbee/802.15.4） | nRF54：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | nRF54：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | nRF5340：otIp6SetEnabled() | nRF5340：OT_ERROR_FAILED（入网/父节点选择失败） | `west build -p always` | R05-003-nrf-cross-toolchain-thread-S2-4810 |
| 快照 3（Thread/Zigbee/802.15.4） | nRF54：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | nRF5340：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | nRF5340：otThreadSetEnabled() | nRF54：OT_ERROR_INVALID_STATE（Thread 接口未启用） | `west flash --erase` | R05-003-nrf-cross-toolchain-thread-S3-6138 |
| 快照 4（Thread/Zigbee/802.15.4） | nRF54：UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | nRF5340：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | nRF5340：otThreadStart() | nRF54：OT_ERROR_NO_BUFS（IPv6/UDP 缓冲不足） | `nrfjprog --eraseall` | R05-003-nrf-cross-toolchain-thread-S4-0238 |
| 快照 5（Thread/Zigbee/802.15.4） | nRF5340：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | nRF5340：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | nRF5340：otJoinerStart() | nRF54：OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-003-nrf-cross-toolchain-thread-S5-9184 |
| 快照 6（Thread/Zigbee/802.15.4） | nRF5340：P0.04–P0.07（普通 IO/DK LED 按键） | nRF5340：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | nRF54：otInstanceInitSingle() | nRF54：OT_ERROR_FAILED（入网/父节点选择失败） | `minicom -D /dev/ttyACM0 -b 115200` | R05-003-nrf-cross-toolchain-thread-S6-4982 |
| 快照 7（Thread/Zigbee/802.15.4） | nRF5340：P0.09/P0.10（NFC 复用） | nRF5340：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | nRF54：otIp6SetEnabled() | nRF5340：OT_ERROR_INVALID_STATE（Thread 接口未启用） | `west build -p always` | R05-003-nrf-cross-toolchain-thread-S7-7098 |
| 快照 8（Thread/Zigbee/802.15.4） | nRF5340：P0.11–P0.16（GPIOTE/普通 IO） | nRF54：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | nRF54：otThreadSetEnabled() | nRF5340：OT_ERROR_NO_BUFS（IPv6/UDP 缓冲不足） | `west flash --erase` | R05-003-nrf-cross-toolchain-thread-S8-1250 |
| 快照 9（Thread/Zigbee/802.15.4） | nRF5340：P0.18（RESET 复用） | nRF54：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | nRF54：otThreadStart() | nRF5340：OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰） | `nrfjprog --eraseall` | R05-003-nrf-cross-toolchain-thread-S9-8877 |
| 快照 10（Thread/Zigbee/802.15.4） | nRF5340：P0.20–P0.23（DK 按键/LED，按板级） | nRF54：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | nRF54：otJoinerStart() | nRF5340：OT_ERROR_FAILED（入网/父节点选择失败） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-003-nrf-cross-toolchain-thread-S10-0154 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=24 PAN=0xE508 ROLE=child SED=2 POLL=988ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V385 |
| V2 | `CH=20 PAN=0x1871 ROLE=child SED=1 POLL=368ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V807 |
| V3 | `CH=23 PAN=0xE4A1 ROLE=child SED=1 POLL=156ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V856 |
| V4 | `CH=15 PAN=0xCFF6 ROLE=child SED=1 POLL=271ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V994 |
| V5 | `CH=19 PAN=0x5C06 ROLE=child SED=4 POLL=130ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V805 |
| V6 | `CH=22 PAN=0x71FA ROLE=child SED=3 POLL=340ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V821 |
| V7 | `CH=21 PAN=0xCC1F ROLE=child SED=1 POLL=976ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V539 |
| V8 | `CH=19 PAN=0xC257 ROLE=child SED=1 POLL=937ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V106 |
| V9 | `CH=15 PAN=0x4361 ROLE=child SED=2 POLL=458ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V073 |
| V10 | `CH=24 PAN=0xF0F7 ROLE=child SED=3 POLL=457ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V820 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- Nordic nRF54H20 Product Specification（多核/外设域）

- 口径说明（R05-003-nrf-cross-toolchain-thread）：适用 nRF5340 ↔ nRF54，主题「Thread 安全与密钥轮换」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-nrf-cross-toolchain-004.md)
- [上一轮同类速查表 R04](./r04-nrf-cross-toolchain-003.md)
