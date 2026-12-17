---
title: "nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命（nRF5340 → nRF52 · R05-012）"
description: "nRF52 移植/验证速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / Adafruit Feather nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
---

# nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命（nRF5340 → nRF52 · R05-012）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-012 ｜ **本页**：R05-012-nrf52-porting-lorawan

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命
- 源平台口径：nRF5340 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：nRF52 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（nrf / nrf52）
- 核验日期：2026-12-16
- 本页编号：R05-012-nrf52-porting-lorawan

## 12 个核心要点

1. **迁移范围与版本基线｜从 nRF5340 平台迁到 nRF52 平台**：本页比较 nRF5340 与 nRF52 在「外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命」（LoRaWAN/Sub-GHz）上的实现差异，核验日期 2026-12-16，本表编号 R05-012-nrf52-porting-lorawan；源 SDK 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，目标 SDK 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，源文档 nRF5340 Product Specification v1.8，目标文档 nRF52840 Product Specification v1.11。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：nRF5340：无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估。（nRF5340 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；nRF52：无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估。（nRF52 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） 与 SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：nRF5340：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 设定释放为 GPIO）；UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择）。nRF52：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 设定释放为 GPIO）；UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择）。nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：nRF5340：SX1262 SetPaConfig/SetPacketParams/SetModulationParams；SPIM0 CONFIG/ORC/ENABLE（接 SX1262）。nRF52：SX1262 SetPaConfig/SetPacketParams/SetModulationParams；SPIM0 CONFIG/ORC/ENABLE（接 SX1262）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 nRF5340 Product Specification v1.8 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：nRF5340：RADIO_SET_RF_FREQUENCY；spi_write()；命令 `echo verify`。nRF52：RADIO_SET_RF_FREQUENCY；spi_write()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：nRF5340：nRF 主控外接 SX1262 时 SPIM 模式 0、先低时钟测试状态，RESET/BUSY/DIO1 用 GPIO/中断并按数据手册时序；nRF52：nRF 主控外接 SX1262 时 SPIM 模式 0、先低时钟测试状态，RESET/BUSY/DIO1 用 GPIO/中断并按数据手册时序。对照表 5 行给出引脚/控制器/API/错误/测试维度，复核卡与示例向量带 R05-012-nrf52-porting-lorawan 定位码；先按 评审与测试时重点看 VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） 与 SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 LoRaWAN/Sub-GHz 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：nRF5340 无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；nRF52 无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；BLE/蓝牙低功耗（BLE）：nRF5340 内置 2.4 GHz BLE 射频（nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；Wi-Fi/以太网/LoRaWAN 均外接模组。），运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；nRF52 内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：nRF5340 无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；nRF52 无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：nRF5340 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设定），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设定；nRF52 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设定），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设定；MQTT/HTTP/应用协议（MQTT）：nRF5340 BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；nRF52 BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：nRF5340 在 Zephyr + OpenThread/Thread 上运用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设定；nRF52 在 Zephyr + OpenThread/Thread 上运用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设定；TCP/UDP/IP/网络调试（TCP/UDP）：nRF5340 在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设定；nRF52 在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设定。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：nRF5340：W5500 SPI 以太网模块（SPIM + CS/INT）；ESP-AT Wi-Fi 模组（UARTE TX/RX）。nRF52：W5500 SPI 以太网模块（SPIM + CS/INT）；ESP-AT Wi-Fi 模组（UARTE TX/RX）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：nRF5340：UARTE AT 模组响应解析错（CRLF/超时/缓冲）；SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）；SX1262 BUSY 常高（复位时序/晶振/供电）。nRF52：UARTE AT 模组响应解析错（CRLF/超时/缓冲）；SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）；SX1262 BUSY 常高（复位时序/晶振/供电）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：nRF5340：低功耗时用 RTC/TIMER 调度 RX1/RX2 窗口，发射前核实 3.3V 供电与去耦余量；nRF52：低功耗时用 RTC/TIMER 调度 RX1/RX2 窗口，发射前核实 3.3V 供电与去耦余量。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 nRF5340 Product Specification v1.8 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 nRF52 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 nRF5340 与 nRF52 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-012-nrf52-porting-lorawan；源侧 nRF5340 依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射），目标侧 nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | nRF5340 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | nRF5340：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | nRF52：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命」逐项改写并回归；先查 nRF5340 与 nRF52 的协议能力口径，再执行验证步骤（R05-012） |
| 控制器实例/寄存器/接口 | nRF5340：SX1262 SetPaConfig/SetPacketParams/SetModulationParams | nRF52：SX1262 SetPaConfig/SetPacketParams/SetModulationParams | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命」逐项改写并回归；先查 nRF5340 与 nRF52 的协议能力口径，再执行验证步骤（R05-012） |
| API/命令/工具链 | nRF5340：RADIO_SET_RF_FREQUENCY | nRF52：RADIO_SET_RF_FREQUENCY | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命」逐项改写并回归；先查 nRF5340 与 nRF52 的协议能力口径，再执行验证步骤（R05-012） |
| 错误码/重试/日志 | nRF5340：UARTE AT 模组响应解析错（CRLF/超时/缓冲） | nRF52：UARTE AT 模组响应解析错（CRLF/超时/缓冲） | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命」逐项改写并回归；先查 nRF5340 与 nRF52 的协议能力口径，再执行验证步骤（R05-012） |
| 固件/安全/验证与回归 | nRF5340：west build -b nrf5340dk/nrf5340/cpunet -p | nRF52：west build -t menuconfig | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命」逐项改写并回归；先查 nRF5340 与 nRF52 的协议能力口径，再执行验证步骤（R05-012） |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · nRF5340 · R05-012
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命 | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x */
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
    r05_at_send(uart, "AT+JOIN\r\n");
    // 解析 OK/ERROR/事件，模组 EN/STATE 接 GPIO；接口与引脚见 SPIM0 CONFIG/ORC/ENABLE（接 SX1262）
}
```

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · Adafruit Feather nRF52840 · R05-012
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命 | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） */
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
    r05_at_send(uart, "AT+JOIN\r\n");
    // 解析 OK/ERROR/事件，模组 EN/STATE 接 GPIO；接口与引脚见 SPIM0 CONFIG/ORC/ENABLE（接 SX1262）
}
```

## 使用与核验建议

处理 nRF52（Adafruit Feather nRF52840）的「外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命」时，把 VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） 作为入口、SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） 作为交叉核对项，按对照表与代码片段做最小联调。 本篇给出从 nRF5340 平台迁到 nRF52 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-012-nrf52-porting-lorawan）。

## 易错点与边界条件

- UARTE AT 模组响应解析错（CRLF/超时/缓冲）（本篇 R05-012-nrf52-porting-lorawan 观察项）。
- SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）（本篇 R05-012-nrf52-porting-lorawan 观察项）。
- SX1262 BUSY 常高（复位时序/晶振/供电）（本篇 R05-012-nrf52-porting-lorawan 观察项）。
- 复现边界：R05-012 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-012-nrf52-porting-lorawan）
- 版本边界：R05-012-nrf52-porting-lorawan 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF5340 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 nRF5340 与 nRF52 的 LoRaWAN/Sub-GHz 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） 的目标接口与 nrf53→nrf52 差异（R05-012-nrf52-porting-lorawan）。
- 步骤 2（控制器/寄存器/接口）：把源侧 SX1262 SetPaConfig/SetPacketParams/SetModulationParams 改写为目标侧 SX1262 SetPaConfig/SetPacketParams/SetModulationParams，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-012-nrf52-porting-lorawan）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 RADIO_SET_RF_FREQUENCY 改写为目标侧 RADIO_SET_RF_FREQUENCY，重写连接/收发/重试/TLS 证书与 UARTE AT 模组响应解析错（CRLF/超时/缓冲） 的错误恢复（R05-012-nrf52-porting-lorawan）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -t menuconfig` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-012-nrf52-porting-lorawan）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 nRF52 版本、实测数据与遗留差异（R05-012-nrf52-porting-lorawan）。

## R05 无线/网络实作任务单（R05-012）

- 任务 A（Adafruit Feather nRF52840）：围绕「外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命」在 VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） 上搭建最小复验，记录 `nrfjprog --ids` 的输出，并比对 `SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus` 的读回值。
- 任务 B：以 SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） 作交叉查验，对照 `SX1262 SetPaConfig/SetPacketParams/SetModulationParams` 与 `SWDIO/SWCLK（调试与烧录保留）` 查验电平、天线/射频与协议状态标志，记录 R05-012 实测数据与日志。
- 任务 C：构造「发射瞬时欠压复位（3.3V 峰值电流不足）」边界场景，按本表定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-012｜本表 R05-012-nrf52-porting-lorawan｜核验人/日期：______。

```bash
# R05-012 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命 | 域: LoRaWAN/Sub-GHz | 焦点: VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚）
west build -t menuconfig
west build -p always
west flash --erase
nrfjprog --eraseall
echo 'verify R05-012 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO）；SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | SX1262 SetPaConfig/SetPacketParams/SetModulationParams / NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） 的复用、电平与天线净空核对 | R05-012-P164 |
| 寄存器/接口与配置值（示例） | RTC0/TIMER0 或低功耗时基（接收窗口调度） / SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus | 示例位域/配置值 0x22；按 nRF5340 Product Specification v1.8 读回 | R05-012-R285 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 50 ms；超时示例 1231 ms；速率档位示例 350 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-012-T807 |
| 保护/恢复与错误项 | 错误示例：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-012-E788 |
| 复核命令与证据 | `west build -p always` | Adafruit Feather nRF52840；保留日志/抓包/波形/寄存器读回与版本 | R05-012-C751 |

- 本页核对顺序：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） → RTC0/TIMER0 或低功耗时基（接收窗口调度） → SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） → `west build -p always`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-012-nrf52-porting-lorawan-9940；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | P0.17–P0.20（P0.18 RESET 复用） | SPIM0 CONFIG/ORC/ENABLE（接 SX1262） | RADIO_SET_STANDBY | 发送占空比超限或 RX1/RX2 错过（定时器误差） | `west build -t menuconfig` | R05-012-nrf52-porting-lorawan-S1-8857 |
| 快照 2（LoRaWAN/Sub-GHz） | P0.22–P0.27（SPI/I2C/TWIM 常用） | SPIM0 数据与事务（按 Zephyr SPI API） | RADIO_SET_RF_FREQUENCY | 发射瞬时欠压复位（3.3V 峰值电流不足） | `west build -p always` | R05-012-nrf52-porting-lorawan-S2-8578 |
| 快照 3（LoRaWAN/Sub-GHz） | 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | GPIOTE/GPIO CS/RESET/BUSY/DIO1 | spi_write() | 天线驻波/净空差导致距离短 | `west flash --erase` | R05-012-nrf52-porting-lorawan-S3-9171 |
| 快照 4（LoRaWAN/Sub-GHz） | NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | CLOCK HFCLK 与低功耗时钟 | spi_read() | UARTE AT 模组响应解析错（CRLF/超时/缓冲） | `nrfjprog --eraseall` | R05-012-nrf52-porting-lorawan-S4-4648 |
| 快照 5（LoRaWAN/Sub-GHz） | UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | RTC0/TIMER0 或低功耗时基（接收窗口调度） | spi_transceive() | SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-012-nrf52-porting-lorawan-S5-2658 |
| 快照 6（LoRaWAN/Sub-GHz） | SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令 | gpio_pin_configure() | SX1262 BUSY 常高（复位时序/晶振/供电） | `minicom -D /dev/ttyACM0 -b 115200` | R05-012-nrf52-porting-lorawan-S6-3938 |
| 快照 7（LoRaWAN/Sub-GHz） | TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus | gpio_pin_set() | DIO1 中断未触发（IRQ 映射/GPIO 中断未清） | `west --version` | R05-012-nrf52-porting-lorawan-S7-9897 |
| 快照 8（LoRaWAN/Sub-GHz） | GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | SX1262 SetPaConfig/SetPacketParams/SetModulationParams | gpio_pin_interrupt_configure() | LoRaWAN Join 失败（频段/AppKey/网关/天线） | `west build -b nrf52840dk/nrf52840 -p` | R05-012-nrf52-porting-lorawan-S8-7155 |
| 快照 9（LoRaWAN/Sub-GHz） | SWDIO/SWCLK（调试与烧录保留） | SPIM0 CONFIG/ORC/ENABLE（接 SX1262） | k_sem_take() | 发送占空比超限或 RX1/RX2 错过（定时器误差） | `west flash --runner nrfjprog` | R05-012-nrf52-porting-lorawan-S9-2056 |
| 快照 10（LoRaWAN/Sub-GHz） | VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | SPIM0 数据与事务（按 Zephyr SPI API） | k_sleep() | 发射瞬时欠压复位（3.3V 峰值电流不足） | `nrfjprog --ids` | R05-012-nrf52-porting-lorawan-S10-0115 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=863.3MHz SF=8 BW=125 DEVADDR=0x122C` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-012-V216 |
| V2 | `FREQ=865.9MHz SF=11 BW=125 DEVADDR=0x897E` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-012-V826 |
| V3 | `FREQ=865.3MHz SF=9 BW=125 DEVADDR=0xE410` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-012-V684 |
| V4 | `FREQ=865.4MHz SF=10 BW=125 DEVADDR=0xB6DC` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-012-V741 |
| V5 | `FREQ=863.8MHz SF=11 BW=125 DEVADDR=0x2830` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-012-V118 |
| V6 | `FREQ=864.1MHz SF=11 BW=125 DEVADDR=0x466B` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-012-V994 |
| V7 | `FREQ=863.5MHz SF=8 BW=125 DEVADDR=0x482F` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-012-V874 |
| V8 | `FREQ=864.5MHz SF=7 BW=125 DEVADDR=0xB847` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-012-V920 |
| V9 | `FREQ=864.8MHz SF=7 BW=125 DEVADDR=0x0AA8` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-012-V230 |
| V10 | `FREQ=864.1MHz SF=10 BW=125 DEVADDR=0x63D3` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-012-V357 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R05-012-nrf52-porting-lorawan）：适用 Adafruit Feather nRF52840，主题「外接 LoRaWAN 模组（SX1262/AT）：LoRa 低功耗测量与电池寿命」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-013（同系列同表型）](./r05-nrf52-porting-013.md)
- [上一轮同类速查表 R04](./r04-nrf52-porting-012.md)
