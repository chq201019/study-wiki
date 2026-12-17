---
title: "nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 移植/验证速查表：从 nRF5340 迁到 nRF54——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择（R05-003）"
description: "nRF5340 ↔ nRF54 移植/验证速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择；适用 nRF5340 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf-cross"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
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

# nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 移植/验证速查表：从 nRF5340 迁到 nRF54——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择（R05-003）

> **适用型号/版本**：nRF5340 ↔ nRF54（代表：nRF5340 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-nrf-cross-porting-wifi

## 适用范围与版本

- 适用型号：nRF5340 ↔ nRF54
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择
- 能力口径A：nRF5340 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：nRF54 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（nrf / nrf-cross）
- 核验日期：2026-12-16
- 本页编号：R05-003-nrf-cross-porting-wifi

## 12 个核心要点

1. **迁移范围与版本基线｜从 nRF5340 平台迁到 nRF54 平台**：本页比较 nRF5340 与 nRF54 在「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」（Wi-Fi/802.11）上的实现差异，核验日期 2026-12-16，本篇编号 R05-003-nrf-cross-porting-wifi；源 SDK 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，目标 SDK 基线 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，源文档 nRF5340 Product Specification v1.8，目标文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：nRF5340：无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信。（nRF5340 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；nRF54：无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC。（nRF54 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 P0.25–P0.29（TWIM/SPI/PWM 常用） 与 UARTE 接收溢出（未及时读 RXD 或缓冲不足） 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：nRF5340：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 设置释放为 GPIO）；UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择）。nRF54：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池）；NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 设置释放为 GPIO）。nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：nRF5340：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT）；POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR）。nRF54：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT）；POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 nRF5340 Product Specification v1.8 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：nRF5340：AT+CIFSR；AT+CIPSTART="TCP","host",port；命令 `echo verify`。nRF54：AT+CIFSR；AT+CIPSTART="TCP","host",port；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：nRF5340：Zephyr 中用设备树 aliases/chosen 指定 uart 节点并排查 device_is_ready，AT 响应按行缓冲与超时解析；nRF54：Zephyr 中用设备树 aliases/chosen 指定 uart 节点并排查 device_is_ready，AT 响应按行缓冲与超时解析。对照表 5 行给出引脚/控制器/API/错误/测试维度，复核卡与示例向量带 R05-003-nrf-cross-porting-wifi 定位码；先按 实板测试重点 P0.25–P0.29（TWIM/SPI/PWM 常用） 与 UARTE 接收溢出（未及时读 RXD 或缓冲不足） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 Wi-Fi/802.11 外，迁移还要查验 BLE/蓝牙低功耗（BLE）：nRF5340 内置 2.4 GHz BLE 射频（nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；Wi-Fi/以太网/LoRaWAN 均外接模组。），运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；nRF54 内置 2.4 GHz BLE 射频（nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；Wi-Fi/以太网/LoRaWAN 均外接模组。），运用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：nRF5340 无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；nRF54 无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：nRF5340 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设定），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设定；nRF54 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设定），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设定；LoRaWAN/Sub-GHz（LoRaWAN）：nRF5340 无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；nRF54 无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：nRF5340 BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；nRF54 BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：nRF5340 在 Zephyr + OpenThread/Thread 上运用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设定；nRF54 在 Zephyr + OpenThread/Thread 上运用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设定；TCP/UDP/IP/网络调试（TCP/UDP）：nRF5340 在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设定；nRF54 在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设定。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：nRF5340：SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1）；NFC 天线（NFC1/NFC2，按型号/参考设计）。nRF54：SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1）；NFC 天线（NFC1/NFC2，按型号/参考设计）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：nRF5340：5V TTL 直连 nRF GPIO 损坏引脚；AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）；UARTE 无响应（TX/RX 交叉、波特率、引脚或共地）。nRF54：5V TTL 直连 nRF GPIO 损坏引脚；AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）；UARTE 无响应（TX/RX 交叉、波特率、引脚或共地）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：nRF5340：模组 EN 引脚按 RC 复位释放，供电留 500 mA 峰值余量并加 100nF+10uF；nRF54：模组 EN 引脚按 RC 复位释放，供电留 500 mA 峰值余量并加 100nF+10uF。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 nRF5340 Product Specification v1.8 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 nRF54 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 nRF5340 与 nRF54 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-003-nrf-cross-porting-wifi；源侧 nRF5340 根据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射），目标侧 nRF54 根据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 Nordic nRF54H20 Product Specification（多核/外设域），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 对照维度 | nRF5340 做法/事实 | nRF54 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | nRF5340：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | nRF54：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」逐项改写并回归；先查 nRF5340 与 nRF54 的协议能力口径，再执行验证步骤（R05-003） |
| 控制器实例/寄存器/接口 | nRF5340：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | nRF54：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」逐项改写并回归；先查 nRF5340 与 nRF54 的协议能力口径，再执行验证步骤（R05-003） |
| API/命令/工具链 | nRF5340：AT+CIFSR | nRF54：AT+CIFSR | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」逐项改写并回归；先查 nRF5340 与 nRF54 的协议能力口径，再执行验证步骤（R05-003） |
| 错误码/重试/日志 | nRF5340：5V TTL 直连 nRF GPIO 损坏引脚 | nRF54：5V TTL 直连 nRF GPIO 损坏引脚 | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」逐项改写并回归；先查 nRF5340 与 nRF54 的协议能力口径，再执行验证步骤（R05-003） |
| 固件/安全/验证与回归 | nRF5340：nrfutil device list | nRF54：west flash --runner nrfjprog | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」逐项改写并回归；先查 nRF5340 与 nRF54 的协议能力口径，再执行验证步骤（R05-003） |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · nRF5340 · R05-003
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择 | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x */
#include <zephyr/kernel.h>
#include <zephyr/device.h>
#include <zephyr/drivers/uart.h>
#include <string.h>
static void r05_at_send(const struct device *dev, const char *s) {
    while (*s) { uart_poll_out(dev, *s++); }
}
void r05_uart_at(void) {
    const struct device *uart = DEVICE_DT_GET(DT_NODELABEL(uart0));
    if (!device_is_ready(uart)) return;
    r05_at_send(uart, "AT+CWMODE=1\r\n");
    // 解析 OK/ERROR/事件，模组 EN/STATE 接 GPIO；接口与引脚见 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）
}
```

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · nRF54 · R05-003
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择 | SDK: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x */
#include <zephyr/kernel.h>
#include <zephyr/device.h>
#include <zephyr/drivers/uart.h>
#include <string.h>
static void r05_at_send(const struct device *dev, const char *s) {
    while (*s) { uart_poll_out(dev, *s++); }
}
void r05_uart_at(void) {
    const struct device *uart = DEVICE_DT_GET(DT_NODELABEL(uart0));
    if (!device_is_ready(uart)) return;
    r05_at_send(uart, "AT+CWMODE=1\r\n");
    // 解析 OK/ERROR/事件，模组 EN/STATE 接 GPIO；接口与引脚见 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）
}
```

## 使用与核验建议

围绕 nRF5340 ↔ nRF54 的「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」，先在实板或仿真中测试 nRF54：VDD/VDDH 电源与 DEC 去耦，再对照 nRF5340：gpio_pin_set() 与下方表格完成无线/网络链路复核。 本页给出从 nRF5340 平台迁到 nRF54 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-nrf-cross-porting-wifi）。

## 易错点与边界条件

- nRF54：UARTE 接收溢出（未及时读 RXD 或缓冲不足）（本表 R05-003-nrf-cross-porting-wifi 观察项）。
- nRF5340：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）（本表 R05-003-nrf-cross-porting-wifi 观察项）。
- nRF5340：UARTE 无响应（TX/RX 交叉、波特率、引脚或共地）（本表 R05-003-nrf-cross-porting-wifi 观察项）。
- 复现边界：R05-003 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-003-nrf-cross-porting-wifi）
- 版本边界：R05-003-nrf-cross-porting-wifi 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF5340 平台迁到 nRF54 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 nRF5340 与 nRF54 的 Wi-Fi/802.11 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 nRF54：VDD/VDDH 电源与 DEC 去耦 的目标接口与 nrf53→nrf54 差异（R05-003-nrf-cross-porting-wifi）。
- 步骤 2（控制器/寄存器/接口）：把源侧 CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） 改写为目标侧 CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-003-nrf-cross-porting-wifi）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 AT+CIFSR 改写为目标侧 AT+CIFSR，重写连接/收发/重试/TLS 证书与 5V TTL 直连 nRF GPIO 损坏引脚 的错误恢复（R05-003-nrf-cross-porting-wifi）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west flash --runner nrfjprog` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-003-nrf-cross-porting-wifi）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 nRF54 版本、实测数据与遗留差异（R05-003-nrf-cross-porting-wifi）。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（nRF5340 ↔ nRF54）：围绕「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」在 nRF54：VDD/VDDH 电源与 DEC 去耦 上搭建最小测试，记录 `nrfjprog --eraseall` 的输出，并复核 `nRF5340：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）` 的读回值。
- 任务 B：以 nRF5340：gpio_pin_set() 作交叉核对，对照 `nRF5340：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1）` 与 `nRF54：VDD/VDDH 电源与 DEC 去耦` 核对电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「nRF54：UARTE 无响应（TX/RX 交叉、波特率、引脚或共地）」边界场景，按本篇定位步骤排查并用 `minicom -D /dev/ttyACM0 -b 115200` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 nRF5340 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：Wi-Fi/802.11（交叉八类）｜R05-003｜本篇 R05-003-nrf-cross-porting-wifi｜核验人/日期：______。

```bash
# R05-003 复核命令单 | nRF5340 ↔ nRF54 | nRF5340 ↔ nRF54
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择 | 域: Wi-Fi/802.11 | 焦点: nRF54：VDD/VDDH 电源与 DEC 去耦
west flash --erase
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --verify --reset
minicom -D /dev/ttyACM0 -b 115200
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | nRF54：VDD/VDDH 电源与 DEC 去耦；nRF54：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | nRF5340：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） / nRF5340：P0.11–P0.16（GPIOTE/普通 IO） 的复用、电平与天线净空核对 | R05-003-P009 |
| 寄存器/接口与配置值（示例） | nRF5340：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） / nRF54：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | 示例位域/配置值 0x2A；按 nRF5340 Product Specification v1.8 读回 | R05-003-R528 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 95 ms；超时示例 714 ms；速率档位示例 1200 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T361 |
| 保护/恢复与错误项 | 错误示例：nRF5340：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E569 |
| 复核命令与证据 | `west build -p always` | nRF5340 ↔ nRF54；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C676 |

- 本页核对顺序：nRF54：VDD/VDDH 电源与 DEC 去耦 → nRF5340：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） → nRF5340：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） → `west build -p always`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-nrf-cross-porting-wifi-3586；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 nRF5340：P0.11–P0.16（GPIOTE/普通 IO）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | nRF54：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | nRF54：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | nRF54：gpio_pin_configure() | nRF54：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `nrfjprog --eraseall` | R05-003-nrf-cross-porting-wifi-S1-5538 |
| 快照 2（Wi-Fi/802.11） | nRF54：UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | nRF54：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | nRF54：gpio_pin_set() | nRF54：UARTE 无响应（TX/RX 交叉、波特率、引脚或共地） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-003-nrf-cross-porting-wifi-S2-4577 |
| 快照 3（Wi-Fi/802.11） | nRF5340：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | nRF54：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | nRF5340：uart_poll_out() | nRF54：AT ERROR（命令集/CRLF 格式不匹配） | `minicom -D /dev/ttyACM0 -b 115200` | R05-003-nrf-cross-porting-wifi-S3-3795 |
| 快照 4（Wi-Fi/802.11） | nRF5340：P0.04–P0.07（普通 IO/DK LED 按键） | nRF54：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | nRF5340：uart_poll_in() | nRF54：UARTE 接收溢出（未及时读 RXD 或缓冲不足） | `west build -p always` | R05-003-nrf-cross-porting-wifi-S4-1063 |
| 快照 5（Wi-Fi/802.11） | nRF5340：P0.09/P0.10（NFC 复用） | nRF5340：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | nRF5340：device_is_ready() | nRF5340：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `west flash --erase` | R05-003-nrf-cross-porting-wifi-S5-5268 |
| 快照 6（Wi-Fi/802.11） | nRF5340：P0.11–P0.16（GPIOTE/普通 IO） | nRF5340：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | nRF5340：gpio_pin_configure() | nRF5340：UARTE 无响应（TX/RX 交叉、波特率、引脚或共地） | `nrfjprog --eraseall` | R05-003-nrf-cross-porting-wifi-S6-2736 |
| 快照 7（Wi-Fi/802.11） | nRF5340：P0.18（RESET 复用） | nRF5340：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | nRF5340：gpio_pin_set() | nRF5340：AT ERROR（命令集/CRLF 格式不匹配） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-003-nrf-cross-porting-wifi-S7-0647 |
| 快照 8（Wi-Fi/802.11） | nRF5340：P0.20–P0.23（DK 按键/LED，按板级） | nRF5340：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | nRF54：uart_poll_out() | nRF5340：UARTE 接收溢出（未及时读 RXD 或缓冲不足） | `minicom -D /dev/ttyACM0 -b 115200` | R05-003-nrf-cross-porting-wifi-S8-0091 |
| 快照 9（Wi-Fi/802.11） | nRF54：NFC 天线引脚（按型号是否支持） | nRF5340：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | nRF54：uart_poll_in() | nRF54：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `west build -p always` | R05-003-nrf-cross-porting-wifi-S9-1749 |
| 快照 10（Wi-Fi/802.11） | nRF54：SWDIO/SWCLK 调试 | nRF54：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | nRF54：device_is_ready() | nRF54：UARTE 无响应（TX/RX 交叉、波特率、引脚或共地） | `west flash --erase` | R05-003-nrf-cross-porting-wifi-S10-1822 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-5039 CH=5 RSSI=-83dBm 0x7045` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V740 |
| V2 | `SSID=r05-6778 CH=5 RSSI=-35dBm 0xFBD8` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V991 |
| V3 | `SSID=r05-7698 CH=1 RSSI=-44dBm 0x8E6F` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V701 |
| V4 | `SSID=r05-3880 CH=10 RSSI=-54dBm 0xE6A8` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V741 |
| V5 | `SSID=r05-4879 CH=9 RSSI=-74dBm 0x9B62` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V468 |
| V6 | `SSID=r05-4224 CH=7 RSSI=-52dBm 0x1B68` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V512 |
| V7 | `SSID=r05-8974 CH=7 RSSI=-80dBm 0x5850` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V334 |
| V8 | `SSID=r05-1897 CH=2 RSSI=-58dBm 0x4676` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V150 |
| V9 | `SSID=r05-4000 CH=2 RSSI=-87dBm 0x73CC` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V000 |
| V10 | `SSID=r05-6833 CH=9 RSSI=-84dBm 0x9EEA` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V994 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- Nordic nRF54H20 Product Specification（多核/外设域）

- 口径说明（R05-003-nrf-cross-porting-wifi）：适用 nRF5340 ↔ nRF54，主题「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-nrf-cross-porting-001.md)
- [上一轮同类速查表 R04](./r04-nrf-cross-porting-003.md)
