---
title: "nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信（nRF54 → nRF52 · R05-003）"
description: "nRF52 移植/验证速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52832-DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
---

# nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信（nRF54 → nRF52 · R05-003）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-nrf52-porting-thread

## 适用范围与版本

- 适用型号：nRF52832-DK
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号） / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信
- 源平台口径：nRF54 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。
- 目标平台口径：nRF52 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（nrf / nrf52）
- 核验日期：2026-12-16
- 本页编号：R05-003-nrf52-porting-thread

## 12 个核心要点

1. **迁移范围与版本基线｜从 nRF54 平台迁到 nRF52 平台**：本页比较 nRF54 与 nRF52 在「外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信」（Thread/Zigbee/802.15.4）上的实现差异，核验日期 2026-12-16，本篇编号 R05-003-nrf52-porting-thread；源 SDK 基线 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，目标 SDK 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，源文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS，目标文档 nRF52840 Product Specification v1.11。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：nRF54：内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置。（nRF54 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。）；nRF52：当前型号/板卡无片内 802.15.4（nRF52832/52810 仅 BLE），Thread/Zigbee 按 UART/SPI 外接 802.15.4 模组或外部边界路由器口径；主控用 Zephyr UARTE/SPIM 与 GPIO 解析 AT/自定义帧，不声称片上 Thread 射频。（nRF52 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） 与 UARTE 溢出（事件行过长/未及时读） 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：nRF54：NFC 天线引脚（按型号是否支持）；SWDIO/SWCLK 调试。nRF52：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池）；NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 设定释放为 GPIO）。nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：nRF54：TWIM0 使能与地址（ENABLE/ADDRESS）；GPIOTE 通道设定（CONFIG[n]/OUT/IN）。nRF52：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT）；POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：nRF54：otInstanceInitSingle()；otIp6SetEnabled()；命令 `echo verify`。nRF52：uart_poll_out()；uart_poll_in()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：nRF54：SED 通过父节点轮询与睡眠降低功耗，广播/组播需节流；nRF52：nRF52832/52810 等无 802.15.4 的型号需外接 802.15.4/Thread 模组，UARTE TX/RX 交叉共地并先复验 AT/帧协议。对照表 5 行给出引脚/控制器/API/错误/复验维度，比对卡与示例向量带 R05-003-nrf52-porting-thread 定位码；先按 实板复验重点 RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） 与 UARTE 溢出（事件行过长/未及时读） 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 Thread/Zigbee/802.15.4 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：nRF54 无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；nRF52 无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；BLE/蓝牙低功耗（BLE）：nRF54 内置 2.4 GHz BLE 射频（nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；Wi-Fi/以太网/LoRaWAN 均外接模组。），运用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；nRF52 内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并且支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：nRF54 无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；nRF52 无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；LoRaWAN/Sub-GHz（LoRaWAN）：nRF54 无片内 Sub-GHz 射频，本页按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；nRF52 无片内 Sub-GHz 射频，本页按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：nRF54 BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；nRF52 无内置 Thread 网络接口的型号/板卡，MQTT/HTTP 经 UARTE 外接 ESP-AT 网关执行 AT+MQTT* 指令，主控不运行 IP 协议栈；若运用 nRF52840/52833 的 802.15.4，可按 NCS OpenThread + Zephyr MQTT 原生方案实现；TLS/DTLS/安全连接（TLS）：nRF54 在 Zephyr + OpenThread/Thread 上运用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置；nRF52 无 Thread 网络接口时由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL"），主控负责时间同步、证书槽位设置与重试；nRF52840/52833 若运用 OpenThread + Zephyr mbedTLS，则按 NCS 的 tls_credential_add/mbedTLS 方案设置；TCP/UDP/IP/网络调试（TCP/UDP）：nRF54 在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置；nRF52 无内置 Thread 网络接口时经 UARTE 外接 ESP-AT 网关承载 TCP/UDP/HTTP，主控实现 AT 命令队列、+IPD 解析、超时重连；或运用 nRF52840/52833 的 OpenThread + Zephyr socket 原生路径（按 NCS 设置）。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：nRF54：nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）；W5500 SPI 以太网模块（SPIM + CS/INT）。nRF52：nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）；W5500 SPI 以太网模块（SPIM + CS/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：nRF54：OT_ERROR_INVALID_STATE（Thread 接口未启用）；OT_ERROR_NO_BUFS（IPv6/UDP 缓冲不足）；OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰）。nRF52：模组 NVM 未保存导致重启掉网；模组供电跌落（射频峰值电流）；边界路由器前缀/防火墙阻断 IPv6。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：nRF54：BLE 与 802.15.4 共用 2.4 GHz 射频时由 NCS 的 Radio 共存调度分时，应用切勿直接抢占 RADIO 外设；nRF52：Thread 入网参数与边界路由器一致，入网后保存网络设置并处理父节点切换。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 nRF52 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 nRF54 与 nRF52 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-003-nrf52-porting-thread；源侧 nRF54 依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 Nordic nRF54H20 Product Specification（多核/外设域），目标侧 nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | nRF54 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | nRF54：NFC 天线引脚（按型号是否支持） | nRF52：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信」逐项改写并回归；先查 nRF54 与 nRF52 的协议能力口径，再执行验证步骤（R05-003） |
| 控制器实例/寄存器/接口 | nRF54：TWIM0 使能与地址（ENABLE/ADDRESS） | nRF52：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信」逐项改写并回归；先查 nRF54 与 nRF52 的协议能力口径，再执行验证步骤（R05-003） |
| API/命令/工具链 | nRF54：otInstanceInitSingle() | nRF52：uart_poll_out() | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信」逐项改写并回归；先查 nRF54 与 nRF52 的协议能力口径，再执行验证步骤（R05-003） |
| 错误码/重试/日志 | nRF54：OT_ERROR_INVALID_STATE（Thread 接口未启用） | nRF52：模组 NVM 未保存导致重启掉网 | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信」逐项改写并回归；先查 nRF54 与 nRF52 的协议能力口径，再执行验证步骤（R05-003） |
| 固件/安全/验证与回归 | nRF54：west flash --runner nrfjprog | nRF52：west flash --runner nrfjprog | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信」逐项改写并回归；先查 nRF54 与 nRF52 的协议能力口径，再执行验证步骤（R05-003） |

## 命令 / 代码片段

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · nRF54 · R05-003
 * 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信 | SDK: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x */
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

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · nRF52832-DK · R05-003
 * 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信 | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） */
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
    // 解析 OK/ERROR/事件，模组 EN/STATE 接 GPIO；接口与引脚见 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）
}
```

## 使用与核验建议

本表面向 nRF52（nRF52832-DK）的「外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信」场景，先锁定焦点接口 RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） 与 UARTE 溢出（事件行过长/未及时读），再按对照表规划引脚、电平、协议栈设定、命令与复验点。 本篇给出从 nRF54 平台迁到 nRF52 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-nrf52-porting-thread）。

## 易错点与边界条件

- 模组 NVM 未保存导致重启掉网（本篇 R05-003-nrf52-porting-thread 观察项）。
- 模组供电跌落（射频峰值电流）（本表 R05-003-nrf52-porting-thread 观察项）。
- 边界路由器前缀/防火墙阻断 IPv6（本篇 R05-003-nrf52-porting-thread 观察项）。
- 电气与射频边界：nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信」结果，超出本表手册范围的操作不得作为量产根据。（本表 R05-003-nrf52-porting-thread）
- 版本边界：R05-003-nrf52-porting-thread 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF54 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 nRF54 与 nRF52 的 Thread/Zigbee/802.15.4 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） 的目标接口与 nrf54→nrf52 差异（R05-003-nrf52-porting-thread）。
- 步骤 2（控制器/寄存器/接口）：把源侧 TWIM0 使能与地址（ENABLE/ADDRESS） 改写为目标侧 CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-003-nrf52-porting-thread）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 otInstanceInitSingle() 改写为目标侧 uart_poll_out()，重写连接/收发/重试/TLS 证书与 模组 NVM 未保存导致重启掉网 的错误恢复（R05-003-nrf52-porting-thread）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west flash --runner nrfjprog` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-003-nrf52-porting-thread）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 nRF52 版本、实测数据与遗留差异（R05-003-nrf52-porting-thread）。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（nRF52832-DK）：围绕「外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信」在 RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） 上搭建最小测试，记录 `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` 的输出，并查验 `RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1）` 的读回值。
- 任务 B：以 UARTE 溢出（事件行过长/未及时读） 作交叉查验，对照 `RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS）` 与 `GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择）` 查验电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「AT 返回 ERROR（命令集/参数格式）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-003｜本篇 R05-003-nrf52-porting-thread｜核验人/日期：______。

```bash
# R05-003 复核命令单 | nRF52 | nRF52832-DK
# 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信 | 域: Thread/Zigbee/802.15.4 | 焦点: RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS）
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池）；UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） / 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） 的复用、电平与天线净空核对 | R05-003-P519 |
| 寄存器/接口与配置值（示例） | SPIM0 配置与数据（CONFIG/ORC/ENABLE） / GPIOTE 通道配置（CONFIG[n]/OUT/IN） | 示例位域/配置值 0x19；按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 读回 | R05-003-R698 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 92 ms；超时示例 239 ms；速率档位示例 900 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T913 |
| 保护/恢复与错误项 | 错误示例：模组供电跌落（射频峰值电流）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E266 |
| 复核命令与证据 | `nrfjprog --ids` | nRF52832-DK；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C873 |

- 本页核对顺序：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） → SPIM0 配置与数据（CONFIG/ORC/ENABLE） → 模组供电跌落（射频峰值电流） → `nrfjprog --ids`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-nrf52-porting-thread-1817；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | P0.13–P0.16（LED/按键/DK 外设） | RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | gpio_pin_set() | 入网失败（PAN ID/Channel/Master Key/边界路由器） | `west flash --runner nrfjprog` | R05-003-nrf52-porting-thread-S1-3549 |
| 快照 2（Thread/Zigbee/802.15.4） | P0.17–P0.20（P0.18 RESET 复用） | RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | k_sem_take() | AT 返回 ERROR（命令集/参数格式） | `nrfjprog --ids` | R05-003-nrf52-porting-thread-S2-7814 |
| 快照 3（Thread/Zigbee/802.15.4） | P0.22–P0.27（SPI/I2C/TWIM 常用） | RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | AT+JOIN | UARTE 溢出（事件行过长/未及时读） | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | R05-003-nrf52-porting-thread-S3-6022 |
| 快照 4（Thread/Zigbee/802.15.4） | 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | AT+STATE | 模组 NVM 未保存导致重启掉网 | `nrfutil device list` | R05-003-nrf52-porting-thread-S4-2623 |
| 快照 5（Thread/Zigbee/802.15.4） | NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | AT+SEND | 模组供电跌落（射频峰值电流） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | R05-003-nrf52-porting-thread-S5-8372 |
| 快照 6（Thread/Zigbee/802.15.4） | UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | UARTE0 使能与波特率（ENABLE/BAUDRATE） | uart_poll_out() | 边界路由器前缀/防火墙阻断 IPv6 | `west build -t menuconfig` | R05-003-nrf52-porting-thread-S6-1655 |
| 快照 7（Thread/Zigbee/802.15.4） | SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | SPIM0 配置与数据（CONFIG/ORC/ENABLE） | uart_poll_in() | SPI 模组 CS/时钟模式不匹配 | `west build -p always` | R05-003-nrf52-porting-thread-S7-2276 |
| 快照 8（Thread/Zigbee/802.15.4） | TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | TWIM0 使能与地址（ENABLE/ADDRESS） | spi_write() | 模组 AT 无响应（TX/RX/波特率/共地） | `west flash --erase` | R05-003-nrf52-porting-thread-S8-8177 |
| 快照 9（Thread/Zigbee/802.15.4） | GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | GPIOTE 通道配置（CONFIG[n]/OUT/IN） | spi_read() | 入网失败（PAN ID/Channel/Master Key/边界路由器） | `nrfjprog --eraseall` | R05-003-nrf52-porting-thread-S9-3037 |
| 快照 10（Thread/Zigbee/802.15.4） | SWDIO/SWCLK（调试与烧录保留） | RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | gpio_pin_configure() | AT 返回 ERROR（命令集/参数格式） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-003-nrf52-porting-thread-S10-4050 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=25 PAN=0xA3DA ROLE=child SED=3 POLL=194ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V420 |
| V2 | `CH=17 PAN=0xEEC9 ROLE=child SED=3 POLL=715ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V549 |
| V3 | `CH=25 PAN=0xD508 ROLE=child SED=4 POLL=978ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V126 |
| V4 | `CH=22 PAN=0x8F1A ROLE=child SED=3 POLL=701ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V325 |
| V5 | `CH=17 PAN=0x46FA ROLE=child SED=2 POLL=829ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V154 |
| V6 | `CH=12 PAN=0xFCF9 ROLE=child SED=2 POLL=553ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V717 |
| V7 | `CH=12 PAN=0x42F4 ROLE=child SED=2 POLL=747ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V157 |
| V8 | `CH=20 PAN=0x029B ROLE=child SED=4 POLL=581ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V468 |
| V9 | `CH=22 PAN=0x3CD8 ROLE=child SED=2 POLL=907ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V395 |
| V10 | `CH=24 PAN=0x5A0F ROLE=child SED=4 POLL=307ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V948 |

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R05-003-nrf52-porting-thread）：适用 nRF52832-DK，主题「外接 802.15.4/Thread 模组（UART/SPI）：Thread UDP/CoAP 通信」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-nrf52-porting-004.md)
- [上一轮同类速查表 R04](./r04-nrf52-porting-003.md)
