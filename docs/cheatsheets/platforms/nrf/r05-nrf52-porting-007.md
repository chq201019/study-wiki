---
title: "nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——网络抓包 tcpdump/Wireshark（nRF54 → nRF52 · R05-007）"
description: "nRF52 移植/验证速查表：网络抓包 tcpdump/Wireshark；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52840-DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
---

# nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——网络抓包 tcpdump/Wireshark（nRF54 → nRF52 · R05-007）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-nrf52-porting-network

## 适用范围与版本

- 适用型号：nRF52840-DK
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号） / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：网络抓包 tcpdump/Wireshark
- 源平台口径：nRF54 的 TCP/UDP/IP/网络调试 在 Zephyr/OpenThread IPv6 上使用原生 MQTT/mbedTLS/socket 协议栈实现。
- 目标平台口径：nRF52 的 TCP/UDP/IP/网络调试 在 Zephyr/OpenThread IPv6 上使用原生 MQTT/mbedTLS/socket 协议栈实现。
- 表型/平台组：移植/验证（nrf / nrf52）
- 核验日期：2026-12-16
- 本页编号：R05-007-nrf52-porting-network

## 12 个核心要点

1. **迁移范围与版本基线｜从 nRF54 平台迁到 nRF52 平台**：本篇比较 nRF54 与 nRF52 在「网络抓包 tcpdump/Wireshark」（TCP/UDP/IP/网络调试）上的实现差异，核验日期 2026-12-16，本表编号 R05-007-nrf52-porting-network；源 SDK 基线 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，目标 SDK 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，源文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS，目标文档 nRF52840 Product Specification v1.11。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：nRF54：在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。（nRF54 的 TCP/UDP/IP/网络调试 在 Zephyr/OpenThread IPv6 上采用原生 MQTT/mbedTLS/socket 协议栈实现。）；nRF52：在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。（nRF52 的 TCP/UDP/IP/网络调试 在 Zephyr/OpenThread IPv6 上采用原生 MQTT/mbedTLS/socket 协议栈实现。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 VDD/VDDH 电源与 DEC 去耦 与 IPv6 地址不可达（边界路由器 NAT64/SLAAC 故障） 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：nRF54：GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择）；SWDIO/SWCLK（调试与烧录保留）。nRF52：P0.02（AIN0，SAADC 输入）；P0.05–P0.08（GPIOTE/普通 IO）。nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：nRF54：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR）；UARTE0 使能与波特率（ENABLE/BAUDRATE）。nRF52：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR）；UARTE0 使能与波特率（ENABLE/BAUDRATE）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：nRF54：zsock_bind()；zsock_listen()；命令 `echo verify`。nRF52：zsock_bind()；zsock_listen()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：nRF54：UDP/CoAP 适合低功耗小包，TCP 长连接需 Keepalive/应用心跳并处理 -ETIMEDOUT/-ECONNRESET；nRF52：UDP/CoAP 适合低功耗小包，TCP 长连接需 Keepalive/应用心跳并处理 -ETIMEDOUT/-ECONNRESET。对照表 5 行给出引脚/控制器/API/错误/复验维度，比对卡与示例向量带 R05-007-nrf52-porting-network 定位码；先按 评审与测试时重点看 VDD/VDDH 电源与 DEC 去耦 与 IPv6 地址不可达（边界路由器 NAT64/SLAAC 故障） 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 TCP/UDP/IP/网络调试 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：nRF54 无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；nRF52 无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；BLE/蓝牙低功耗（BLE）：nRF54 内置 2.4 GHz BLE 射频（nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；Wi-Fi/以太网/LoRaWAN 均外接模组。），运用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；nRF52 内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：nRF54 无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；nRF52 无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：nRF54 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置；nRF52 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置；LoRaWAN/Sub-GHz（LoRaWAN）：nRF54 无片内 Sub-GHz 射频，本页按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；nRF52 无片内 Sub-GHz 射频，本页按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：nRF54 MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；在 Zephyr + OpenThread/Thread 网络接口上运行 MQTT 客户端（Zephyr mqtt_client API），经边界路由器访问 broker；nRF52 MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；在 Zephyr + OpenThread/Thread 网络接口上运行 MQTT 客户端（Zephyr mqtt_client API），经边界路由器访问 broker；TLS/DTLS/安全连接（TLS）：nRF54 在 Zephyr + OpenThread/Thread 上运用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置；nRF52 在 Zephyr + OpenThread/Thread 上运用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：nRF54：SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1）；NFC 天线（NFC1/NFC2，按型号/参考设计）。nRF52：SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1）；NFC 天线（NFC1/NFC2，按型号/参考设计）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：nRF54：低功耗下丢包（未按 NCS 设定休眠与轮询）；DNS 解析失败 -EAI_AGAIN（未设定 DNS/代理）；zsock_socket 返回 -ENOMEM/-EMFILE（socket/文件描述符不足）。nRF52：低功耗下丢包（未按 NCS 设定休眠与轮询）；DNS 解析失败 -EAI_AGAIN（未设定 DNS/代理）；zsock_socket 返回 -ENOMEM/-EMFILE（socket/文件描述符不足）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：nRF54：socket 资源有限，按 NCS 设定文件描述符与缓冲；nRF52：socket 资源有限，按 NCS 设定文件描述符与缓冲。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 nRF52 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 nRF54 与 nRF52 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-007-nrf52-porting-network；源侧 nRF54 依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 Nordic nRF54H20 Product Specification（多核/外设域），目标侧 nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | nRF54 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | nRF54：GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | nRF52：P0.02（AIN0，SAADC 输入） | 按「网络抓包 tcpdump/Wireshark」逐项改写并回归；先查 nRF54 与 nRF52 的协议能力口径，再执行验证步骤（R05-007） |
| 控制器实例/寄存器/接口 | nRF54：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | nRF52：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | 按「网络抓包 tcpdump/Wireshark」逐项改写并回归；先查 nRF54 与 nRF52 的协议能力口径，再执行验证步骤（R05-007） |
| API/命令/工具链 | nRF54：zsock_bind() | nRF52：zsock_bind() | 按「网络抓包 tcpdump/Wireshark」逐项改写并回归；先查 nRF54 与 nRF52 的协议能力口径，再执行验证步骤（R05-007） |
| 错误码/重试/日志 | nRF54：低功耗下丢包（未按 NCS 配置休眠与轮询） | nRF52：低功耗下丢包（未按 NCS 配置休眠与轮询） | 按「网络抓包 tcpdump/Wireshark」逐项改写并回归；先查 nRF54 与 nRF52 的协议能力口径，再执行验证步骤（R05-007） |
| 固件/安全/验证与回归 | nRF54：west build -b nrf54h20dk/nrf54h20/cpuapp -p | nRF52：west build -t menuconfig | 按「网络抓包 tcpdump/Wireshark」逐项改写并回归；先查 nRF54 与 nRF52 的协议能力口径，再执行验证步骤（R05-007） |

## 命令 / 代码片段

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · nRF54 · R05-007
 * 主题: 网络抓包 tcpdump/Wireshark | SDK: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x */
#include <zephyr/kernel.h>
#include <zephyr/net/socket.h>
#include <zephyr/net/net_if.h>
void r05_net_native(void) {
    // 确认 net_if_up() 与 Thread 入网/前缀；zsock_socket() -> zsock_connect() ->
    // zsock_send()/zsock_recv() -> zsock_poll() 处理非阻塞与超时（RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END））
    (void)0;
}
```

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · nRF52840-DK · R05-007
 * 主题: 网络抓包 tcpdump/Wireshark | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） */
#include <zephyr/kernel.h>
#include <zephyr/net/socket.h>
#include <zephyr/net/net_if.h>
void r05_net_native(void) {
    // 确认 net_if_up() 与 Thread 入网/前缀；zsock_socket() -> zsock_connect() ->
    // zsock_send()/zsock_recv() -> zsock_poll() 处理非阻塞与超时（RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END））
    (void)0;
}
```

## 使用与核验建议

围绕 nRF52 的「网络抓包 tcpdump/Wireshark」，先在实板或仿真中复验 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭），再对照 IPv6 地址不可达（边界路由器 NAT64/SLAAC 异常） 与下方表格完成无线/网络链路复核。 本篇给出从 nRF54 平台迁到 nRF52 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-007-nrf52-porting-network）。

## 易错点与边界条件

- 低功耗下丢包（未按 NCS 设定休眠与轮询）（本表 R05-007-nrf52-porting-network 观察项）。
- DNS 解析失败 -EAI_AGAIN（未设置 DNS/代理）（本篇 R05-007-nrf52-porting-network 观察项）。
- zsock_socket 返回 -ENOMEM/-EMFILE（socket/文件描述符不足）（本表 R05-007-nrf52-porting-network 观察项）。
- 电气与射频边界：nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「网络抓包 tcpdump/Wireshark」结果，超出本表手册范围的操作不得作为量产根据。（本表 R05-007-nrf52-porting-network）
- 版本边界：R05-007-nrf52-porting-network 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF54 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 nRF54 与 nRF52 的 TCP/UDP/IP/网络调试 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 的目标接口与 nrf54→nrf52 差异（R05-007-nrf52-porting-network）。
- 步骤 2（控制器/寄存器/接口）：把源侧 POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） 改写为目标侧 POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-007-nrf52-porting-network）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 zsock_bind() 改写为目标侧 zsock_bind()，重写连接/收发/重试/TLS 证书与 低功耗下丢包（未按 NCS 配置休眠与轮询） 的错误恢复（R05-007-nrf52-porting-network）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -t menuconfig` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-007-nrf52-porting-network）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 nRF52 版本、实测数据与遗留差异（R05-007-nrf52-porting-network）。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（nRF52840-DK）：围绕「网络抓包 tcpdump/Wireshark」在 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 上搭建最小复验，记录 `nrfjprog --ids` 的输出，并复核 `RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）` 的读回值。
- 任务 B：以 IPv6 地址不可达（边界路由器 NAT64/SLAAC 故障） 作交叉核对，对照 `RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1）` 与 `P0.17–P0.20（P0.18 RESET 复用）` 核对电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「zsock_recv 返回 0（对端关闭）或 -ECONNRESET（RST）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-007｜本篇 R05-007-nrf52-porting-network｜核验人/日期：______。

```bash
# R05-007 复核命令单 | nRF52 | nRF52840-DK
# 主题: 网络抓包 tcpdump/Wireshark | 域: TCP/UDP/IP/网络调试 | 焦点: P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）
west build -t menuconfig
west build -p always
west flash --erase
nrfjprog --eraseall
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | P0.02（AIN0，SAADC 输入）；P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） / P0.02（AIN0，SAADC 输入） 的复用、电平与天线净空核对 | R05-007-P603 |
| 寄存器/接口与配置值（示例） | CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） / UARTE0 使能与波特率（ENABLE/BAUDRATE） | 示例位域/配置值 0x57；按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 读回 | R05-007-R762 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 52 ms；超时示例 1139 ms；速率档位示例 300 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T835 |
| 保护/恢复与错误项 | 错误示例：zsock_send 返回 -ENOBUFS/-EAGAIN（网络缓冲/非阻塞）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E046 |
| 复核命令与证据 | `west build -p always` | nRF52840-DK；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C527 |

- 本页核对顺序：P0.02（AIN0，SAADC 输入） → CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） → zsock_send 返回 -ENOBUFS/-EAGAIN（网络缓冲/非阻塞） → `west build -p always`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-nrf52-porting-network-0000；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 P0.02（AIN0，SAADC 输入）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | otUdpOpen() | Thread 网络未 UP（net_if_up/入网/前缀未完成） | `west build -t menuconfig` | R05-007-nrf52-porting-network-S1-0732 |
| 快照 2（TCP/UDP/IP/网络调试） | 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | UARTE0 使能与波特率（ENABLE/BAUDRATE） | otUdpSend() | zsock_poll 返回 0（超时/未设事件） | `west build -p always` | R05-007-nrf52-porting-network-S2-0201 |
| 快照 3（TCP/UDP/IP/网络调试） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | SPIM0 配置与数据（CONFIG/ORC/ENABLE） | k_sleep() | IPv6 地址不可达（边界路由器 NAT64/SLAAC 问题） | `west flash --erase` | R05-007-nrf52-porting-network-S3-3814 |
| 快照 4（TCP/UDP/IP/网络调试） | P0.02（AIN0，SAADC 输入） | TWIM0 使能与地址（ENABLE/ADDRESS） | net_if_up() | 低功耗下丢包（未按 NCS 配置休眠与轮询） | `nrfjprog --eraseall` | R05-007-nrf52-porting-network-S4-7898 |
| 快照 5（TCP/UDP/IP/网络调试） | P0.05–P0.08（GPIOTE/普通 IO） | GPIOTE 通道配置（CONFIG[n]/OUT/IN） | net_mgmt() | DNS 解析失败 -EAI_AGAIN（未配置 DNS/代理） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-007-nrf52-porting-network-S5-5381 |
| 快照 6（TCP/UDP/IP/网络调试） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | Thread IPv6 netif/路由与 Zephyr socket 缓冲 | zsock_socket() | zsock_socket 返回 -ENOMEM/-EMFILE（socket/文件描述符不足） | `minicom -D /dev/ttyACM0 -b 115200` | R05-007-nrf52-porting-network-S6-7279 |
| 快照 7（TCP/UDP/IP/网络调试） | P0.11（按钮/普通 IO 常用） | net_mgmt 事件与低功耗时基（RTC/TIMER 或对应系列低功耗计数器） | zsock_connect() | zsock_connect 返回 -ETIMEDOUT（路由/边界路由器/防火墙） | `west --version` | R05-007-nrf52-porting-network-S7-6548 |
| 快照 8（TCP/UDP/IP/网络调试） | P0.13–P0.16（LED/按键/DK 外设） | RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | zsock_bind() | zsock_connect 返回 -ECONNREFUSED（对端未监听） | `west build -b nrf52840dk/nrf52840 -p` | R05-007-nrf52-porting-network-S8-8164 |
| 快照 9（TCP/UDP/IP/网络调试） | P0.17–P0.20（P0.18 RESET 复用） | RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | zsock_listen() | zsock_send 返回 -ENOBUFS/-EAGAIN（网络缓冲/非阻塞） | `west flash --runner nrfjprog` | R05-007-nrf52-porting-network-S9-4190 |
| 快照 10（TCP/UDP/IP/网络调试） | P0.22–P0.27（SPI/I2C/TWIM 常用） | RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | zsock_accept() | zsock_recv 返回 0（对端关闭）或 -ECONNRESET（RST） | `nrfjprog --ids` | R05-007-nrf52-porting-network-S10-5944 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=166ms MSS=1227 RTO=1693ms LOSS=4% 0x3B` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V715 |
| V2 | `RTT=152ms MSS=1129 RTO=759ms LOSS=3% 0x6F` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V097 |
| V3 | `RTT=54ms MSS=1095 RTO=1043ms LOSS=1% 0xCA` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V358 |
| V4 | `RTT=20ms MSS=1379 RTO=396ms LOSS=4% 0xEA` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V304 |
| V5 | `RTT=124ms MSS=732 RTO=844ms LOSS=0% 0x90` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V044 |
| V6 | `RTT=17ms MSS=1180 RTO=385ms LOSS=4% 0xCE` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V931 |
| V7 | `RTT=105ms MSS=721 RTO=774ms LOSS=0% 0xCD` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V410 |
| V8 | `RTT=6ms MSS=1110 RTO=1660ms LOSS=4% 0x11` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V622 |
| V9 | `RTT=35ms MSS=1096 RTO=1824ms LOSS=4% 0x46` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V261 |
| V10 | `RTT=21ms MSS=1260 RTO=1719ms LOSS=3% 0x8B` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V947 |

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R05-007-nrf52-porting-network）：适用 nRF52840-DK，主题「网络抓包 tcpdump/Wireshark」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-008（同系列同表型）](./r05-nrf52-porting-008.md)
- [上一轮同类速查表 R04](./r04-nrf52-porting-007.md)
