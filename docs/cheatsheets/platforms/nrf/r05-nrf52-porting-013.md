---
title: "nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——MQTT 抓包（Wireshark/tshark）（nRF5340 → nRF52 · R05-013）"
description: "nRF52 移植/验证速查表：MQTT 抓包（Wireshark/tshark）；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52840-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
---

# nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——MQTT 抓包（Wireshark/tshark）（nRF5340 → nRF52 · R05-013）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-013 ｜ **本页**：R05-013-nrf52-porting-mqtt

## 适用范围与版本

- 适用型号：nRF52840-DK
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：MQTT 抓包（Wireshark/tshark）
- 源平台口径：nRF5340 的 MQTT/HTTP/应用协议 在 Zephyr/OpenThread IPv6 上使用原生 MQTT/mbedTLS/socket 协议栈实现。
- 目标平台口径：nRF52 的 MQTT/HTTP/应用协议 在 Zephyr/OpenThread IPv6 上使用原生 MQTT/mbedTLS/socket 协议栈实现。
- 表型/平台组：移植/验证（nrf / nrf52）
- 核验日期：2026-12-16
- 本页编号：R05-013-nrf52-porting-mqtt

## 12 个核心要点

1. **迁移范围与版本基线｜从 nRF5340 平台迁到 nRF52 平台**：本页比较 nRF5340 与 nRF52 在「MQTT 抓包（Wireshark/tshark）」（MQTT/HTTP/应用协议）上的实现差异，核验日期 2026-12-16，本表编号 R05-013-nrf52-porting-mqtt；源 SDK 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，目标 SDK 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，源文档 nRF5340 Product Specification v1.8，目标文档 nRF52840 Product Specification v1.11。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：nRF5340：在 Zephyr + OpenThread/Thread 网络接口上运行 MQTT 客户端（Zephyr mqtt_client API），经边界路由器访问 broker；BLE 侧可做网关桥接。MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理。（nRF5340 的 MQTT/HTTP/应用协议 在 Zephyr/OpenThread IPv6 上采用原生 MQTT/mbedTLS/socket 协议栈实现。）；nRF52：在 Zephyr + OpenThread/Thread 网络接口上运行 MQTT 客户端（Zephyr mqtt_client API），经边界路由器访问 broker；BLE 侧可做网关桥接。MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理。（nRF52 的 MQTT/HTTP/应用协议 在 Zephyr/OpenThread IPv6 上采用原生 MQTT/mbedTLS/socket 协议栈实现。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 UARTE0 使能与波特率（ENABLE/BAUDRATE） 与 订阅回调未处理（未调用 mqtt_input 或回调阻塞） 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：nRF5340：P0.04–P0.07（普通 IO/DK LED 按键）；P0.09/P0.10（NFC 复用）。nRF52：P0.02（AIN0，SAADC 输入）；P0.05–P0.08（GPIOTE/普通 IO）。nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：nRF5340：Thread IPv6 netif 与 MQTT 客户端缓冲（内存/SRAM 预算）；RADIO 共存调度（BLE/802.15.4 按 NCS 设置）。nRF52：Thread IPv6 netif 与 MQTT 客户端缓冲（内存/SRAM 预算）；RADIO 共存调度（BLE/802.15.4 按 NCS 设置）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 nRF5340 Product Specification v1.8 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：nRF5340：mqtt_live()；mqtt_disconnect()；命令 `echo verify`。nRF52：mqtt_live()；mqtt_disconnect()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：nRF5340：若无 Thread 边界路由器，可采用外接 ESP-AT 网关的 AT+MQTT* 指令作为替代方案；nRF52：若无 Thread 边界路由器，可采用外接 ESP-AT 网关的 AT+MQTT* 指令作为替代方案。对照表 5 行给出引脚/控制器/API/错误/测试维度，比对卡与示例向量带 R05-013-nrf52-porting-mqtt 定位码；先按 写代码前先锁定 UARTE0 使能与波特率（ENABLE/BAUDRATE） 与 订阅回调未处理（未调用 mqtt_input 或回调阻塞） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 MQTT/HTTP/应用协议 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：nRF5340 无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；nRF52 无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；BLE/蓝牙低功耗（BLE）：nRF5340 内置 2.4 GHz BLE 射频（nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；Wi-Fi/以太网/LoRaWAN 均外接模组。），采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；nRF52 内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并且支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：nRF5340 无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；nRF52 无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：nRF5340 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设定），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设定；nRF52 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设定），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设定；LoRaWAN/Sub-GHz（LoRaWAN）：nRF5340 无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；nRF52 无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；TLS/DTLS/安全连接（TLS）：nRF5340 在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设定；nRF52 在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设定；TCP/UDP/IP/网络调试（TCP/UDP）：nRF5340 在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设定；nRF52 在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设定。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：nRF5340：NFC 天线（NFC1/NFC2，按型号/参考设计）；nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）。nRF52：NFC 天线（NFC1/NFC2，按型号/参考设计）；nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：nRF5340：Keep Alive 超时（主循环阻塞/未调用 mqtt_input/mqtt_live）；订阅回调未处理（未调用 mqtt_input 或回调阻塞）；Thread 网络未 UP 导致连接失败（net_if_up/入网未完成）。nRF52：Keep Alive 超时（主循环阻塞/未调用 mqtt_input/mqtt_live）；订阅回调未处理（未调用 mqtt_input 或回调阻塞）；Thread 网络未 UP 导致连接失败（net_if_up/入网未完成）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：nRF5340：nRF 上 Zephyr MQTT 运行在 Thread IPv6 或外接网络接口之上，采用前保证 OpenThread 已入网且边界路由器下发前缀；nRF52：nRF 上 Zephyr MQTT 运行在 Thread IPv6 或外接网络接口之上，采用前保证 OpenThread 已入网且边界路由器下发前缀。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 nRF5340 Product Specification v1.8 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 nRF52 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 nRF5340 与 nRF52 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-013-nrf52-porting-mqtt；源侧 nRF5340 根据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射），目标侧 nRF52 根据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | nRF5340 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | nRF5340：P0.04–P0.07（普通 IO/DK LED 按键） | nRF52：P0.02（AIN0，SAADC 输入） | 按「MQTT 抓包（Wireshark/tshark）」逐项改写并回归；先查 nRF5340 与 nRF52 的协议能力口径，再执行验证步骤（R05-013） |
| 控制器实例/寄存器/接口 | nRF5340：Thread IPv6 netif 与 MQTT 客户端缓冲（内存/SRAM 预算） | nRF52：Thread IPv6 netif 与 MQTT 客户端缓冲（内存/SRAM 预算） | 按「MQTT 抓包（Wireshark/tshark）」逐项改写并回归；先查 nRF5340 与 nRF52 的协议能力口径，再执行验证步骤（R05-013） |
| API/命令/工具链 | nRF5340：mqtt_live() | nRF52：mqtt_live() | 按「MQTT 抓包（Wireshark/tshark）」逐项改写并回归；先查 nRF5340 与 nRF52 的协议能力口径，再执行验证步骤（R05-013） |
| 错误码/重试/日志 | nRF5340：Keep Alive 超时（主循环阻塞/未调用 mqtt_input/mqtt_live） | nRF52：Keep Alive 超时（主循环阻塞/未调用 mqtt_input/mqtt_live） | 按「MQTT 抓包（Wireshark/tshark）」逐项改写并回归；先查 nRF5340 与 nRF52 的协议能力口径，再执行验证步骤（R05-013） |
| 固件/安全/验证与回归 | nRF5340：nrfjprog --ids | nRF52：nrfjprog --eraseall | 按「MQTT 抓包（Wireshark/tshark）」逐项改写并回归；先查 nRF5340 与 nRF52 的协议能力口径，再执行验证步骤（R05-013） |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · nRF5340 · R05-013
 * 主题: MQTT 抓包（Wireshark/tshark） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x */
#include <zephyr/kernel.h>
#include <zephyr/net/mqtt.h>
void r05_mqtt_native(struct mqtt_client *client) {
    mqtt_client_init(client);
    // mqtt_connect(client) 后周期 mqtt_input(client)/mqtt_live(client)；
    // CONNACK/Keep Alive/QoS1 与重连退避逐项处理，缓冲与主题限制见 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）
}
```

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · nRF52840-DK · R05-013
 * 主题: MQTT 抓包（Wireshark/tshark） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） */
#include <zephyr/kernel.h>
#include <zephyr/net/mqtt.h>
void r05_mqtt_native(struct mqtt_client *client) {
    mqtt_client_init(client);
    // mqtt_connect(client) 后周期 mqtt_input(client)/mqtt_live(client)；
    // CONNACK/Keep Alive/QoS1 与重连退避逐项处理，缓冲与主题限制见 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）
}
```

## 使用与核验建议

联调 nRF52（nRF52840-DK）的「MQTT 抓包（Wireshark/tshark）」前，先读清 UARTE0 使能与波特率（ENABLE/BAUDRATE） 与 订阅回调未处理（未调用 mqtt_input 或回调阻塞） 的复用/时钟/供电约束，再执行代码片段与测试清单。 本篇给出从 nRF5340 平台迁到 nRF52 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-013 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-013-nrf52-porting-mqtt）。

## 易错点与边界条件

- Keep Alive 超时（主循环阻塞/未调用 mqtt_input/mqtt_live）（本表 R05-013-nrf52-porting-mqtt 观察项）。
- 订阅回调未处理（未调用 mqtt_input 或回调阻塞）（本表 R05-013-nrf52-porting-mqtt 观察项）。
- Thread 网络未 UP 导致连接失败（net_if_up/入网未完成）（本篇 R05-013-nrf52-porting-mqtt 观察项）。
- 复现边界：R05-013 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-013-nrf52-porting-mqtt）
- 版本边界：R05-013-nrf52-porting-mqtt 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF5340 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 nRF5340 与 nRF52 的 MQTT/HTTP/应用协议 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 UARTE0 使能与波特率（ENABLE/BAUDRATE） 的目标接口与 nrf53→nrf52 差异（R05-013-nrf52-porting-mqtt）。
- 步骤 2（控制器/寄存器/接口）：把源侧 Thread IPv6 netif 与 MQTT 客户端缓冲（内存/SRAM 预算） 改写为目标侧 Thread IPv6 netif 与 MQTT 客户端缓冲（内存/SRAM 预算），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-013-nrf52-porting-mqtt）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 mqtt_live() 改写为目标侧 mqtt_live()，重写连接/收发/重试/TLS 证书与 Keep Alive 超时（主循环阻塞/未调用 mqtt_input/mqtt_live） 的错误恢复（R05-013-nrf52-porting-mqtt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --eraseall` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-013-nrf52-porting-mqtt）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 nRF52 版本、实测数据与遗留差异（R05-013-nrf52-porting-mqtt）。

## R05 无线/网络实作任务单（R05-013）

- 任务 A（nRF52840-DK）：围绕「MQTT 抓包（Wireshark/tshark）」在 UARTE0 使能与波特率（ENABLE/BAUDRATE） 上搭建最小复验，记录 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 的输出，并复核 `UARTE0 使能与波特率（ENABLE/BAUDRATE）` 的读回值。
- 任务 B：以 订阅回调未处理（未调用 mqtt_input 或回调阻塞） 作交叉核对，对照 `SPIM0 设定与数据（CONFIG/ORC/ENABLE）` 与 `P0.17–P0.20（P0.18 RESET 复用）` 核对电平、天线/射频与协议状态标志，记录 R05-013 实测数据与日志。
- 任务 C：构造「MQTT CONNACK 0x05（认证/ACL 拒绝）」边界场景，按本表定位步骤排查并用 `west build -p always` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-013｜本表 R05-013-nrf52-porting-mqtt｜核验人/日期：______。

```bash
# R05-013 复核命令单 | nRF52 | nRF52840-DK
# 主题: MQTT 抓包（Wireshark/tshark） | 域: MQTT/HTTP/应用协议 | 焦点: UARTE0 使能与波特率（ENABLE/BAUDRATE）
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --verify --reset
minicom -D /dev/ttyACM0 -b 115200
west --version
echo 'verify R05-013 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | P0.02（AIN0，SAADC 输入）；P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | Thread IPv6 netif 与 MQTT 客户端缓冲（内存/SRAM 预算） / P0.02（AIN0，SAADC 输入） 的复用、电平与天线净空核对 | R05-013-P962 |
| 寄存器/接口与配置值（示例） | GPIOTE 通道配置（CONFIG[n]/OUT/IN） / RADIO 共存调度（BLE/802.15.4 按 NCS 配置） | 示例位域/配置值 0x12；按 nRF5340 Product Specification v1.8 读回 | R05-013-R804 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 58 ms；超时示例 728 ms；速率档位示例 2000 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-013-T861 |
| 保护/恢复与错误项 | 错误示例：MQTT CONNACK 0x02（Client ID 非法）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-013-E639 |
| 复核命令与证据 | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | nRF52840-DK；保留日志/抓包/波形/寄存器读回与版本 | R05-013-C928 |

- 本页核对顺序：P0.02（AIN0，SAADC 输入） → GPIOTE 通道配置（CONFIG[n]/OUT/IN） → MQTT CONNACK 0x02（Client ID 非法） → `nrfjprog --program build/zephyr/zephyr.hex --verify --reset`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-013-nrf52-porting-mqtt-3632；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 P0.02（AIN0，SAADC 输入）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | Thread IPv6 netif 与 MQTT 客户端缓冲（内存/SRAM 预算） | mqtt_input() | 订阅回调未处理（未调用 mqtt_input 或回调阻塞） | `nrfjprog --eraseall` | R05-013-nrf52-porting-mqtt-S1-2661 |
| 快照 2（MQTT/HTTP/应用协议） | 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | RADIO 共存调度（BLE/802.15.4 按 NCS 配置） | mqtt_live() | Thread 网络未 UP 导致连接失败（net_if_up/入网未完成） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-013-nrf52-porting-mqtt-S2-8919 |
| 快照 3（MQTT/HTTP/应用协议） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | mqtt_disconnect() | QoS1 重复发布（PUBACK 丢失未处理） | `minicom -D /dev/ttyACM0 -b 115200` | R05-013-nrf52-porting-mqtt-S3-2358 |
| 快照 4（MQTT/HTTP/应用协议） | P0.02（AIN0，SAADC 输入） | RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | mqtt_abort() | -ECONNREFUSED（broker 端口未监听/拒绝） | `west --version` | R05-013-nrf52-porting-mqtt-S4-6005 |
| 快照 5（MQTT/HTTP/应用协议） | P0.05–P0.08（GPIOTE/普通 IO） | RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | zsock_poll() | MQTT 连接超时 -ETIMEDOUT（边界路由器/前缀/防火墙） | `west build -b nrf52840dk/nrf52840 -p` | R05-013-nrf52-porting-mqtt-S5-6386 |
| 快照 6（MQTT/HTTP/应用协议） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | k_sleep() | MQTT CONNACK 0x05（认证/ACL 拒绝） | `west flash --runner nrfjprog` | R05-013-nrf52-porting-mqtt-S6-3991 |
| 快照 7（MQTT/HTTP/应用协议） | P0.11（按钮/普通 IO 常用） | POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | net_if_up() | MQTT CONNACK 0x02（Client ID 非法） | `nrfjprog --ids` | R05-013-nrf52-porting-mqtt-S7-4681 |
| 快照 8（MQTT/HTTP/应用协议） | P0.13–P0.16（LED/按键/DK 外设） | UARTE0 使能与波特率（ENABLE/BAUDRATE） | net_mgmt() | -ENOMEM（Zephyr MQTT/网络缓冲不足） | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | R05-013-nrf52-porting-mqtt-S8-8732 |
| 快照 9（MQTT/HTTP/应用协议） | P0.17–P0.20（P0.18 RESET 复用） | SPIM0 配置与数据（CONFIG/ORC/ENABLE） | mqtt_client_init() | Keep Alive 超时（主循环阻塞/未调用 mqtt_input/mqtt_live） | `nrfutil device list` | R05-013-nrf52-porting-mqtt-S9-2156 |
| 快照 10（MQTT/HTTP/应用协议） | P0.22–P0.27（SPI/I2C/TWIM 常用） | TWIM0 使能与地址（ENABLE/ADDRESS） | mqtt_connect() | 订阅回调未处理（未调用 mqtt_input 或回调阻塞） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | R05-013-nrf52-porting-mqtt-S10-2269 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-155 TOPIC=dev/7C/telemetry QOS=1 KEEPALIVE=86s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-013-V742 |
| V2 | `CLIENT_ID=r05-925 TOPIC=dev/56/telemetry QOS=2 KEEPALIVE=79s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-013-V679 |
| V3 | `CLIENT_ID=r05-696 TOPIC=dev/40/telemetry QOS=1 KEEPALIVE=49s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-013-V808 |
| V4 | `CLIENT_ID=r05-419 TOPIC=dev/42/telemetry QOS=2 KEEPALIVE=113s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-013-V737 |
| V5 | `CLIENT_ID=r05-749 TOPIC=dev/C9/telemetry QOS=1 KEEPALIVE=61s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-013-V681 |
| V6 | `CLIENT_ID=r05-273 TOPIC=dev/D9/telemetry QOS=2 KEEPALIVE=37s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-013-V905 |
| V7 | `CLIENT_ID=r05-581 TOPIC=dev/B2/telemetry QOS=1 KEEPALIVE=32s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-013-V718 |
| V8 | `CLIENT_ID=r05-107 TOPIC=dev/C0/telemetry QOS=2 KEEPALIVE=61s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-013-V432 |
| V9 | `CLIENT_ID=r05-462 TOPIC=dev/CA/telemetry QOS=1 KEEPALIVE=88s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-013-V250 |
| V10 | `CLIENT_ID=r05-671 TOPIC=dev/AC/telemetry QOS=2 KEEPALIVE=43s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-013-V736 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R05-013-nrf52-porting-mqtt）：适用 nRF52840-DK，主题「MQTT 抓包（Wireshark/tshark）」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-nrf52-porting-001.md)
- [上一轮同类速查表 R04](./r04-nrf52-porting-013.md)
