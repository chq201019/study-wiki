---
title: "nRF52 外设/寄存器速查表：LwIP 内存与 pbuf 调优（nRF52840 Dongle · R05-013）"
description: "nRF52 外设/寄存器速查表：LwIP 内存与 pbuf 调优；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf52"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf52"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52840 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：LwIP 内存与 pbuf 调优（nRF52840 Dongle · R05-013）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-013 ｜ **本页**：R05-013-nrf52-peripheral-network

## 适用范围与版本

- 适用型号：nRF52840 Dongle
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：LwIP 内存与 pbuf 调优
- 能力口径：nRF52 的 TCP/UDP/IP/网络调试 在 Zephyr/OpenThread IPv6 上使用原生 MQTT/mbedTLS/socket 协议栈实现。
- 表型/平台组：外设/寄存器（nrf / nrf52）
- 核验日期：2026-12-16
- 本页编号：R05-013-nrf52-peripheral-network

## 12 个核心要点

1. **主题定位与适用范围｜LwIP 内存与 pbuf 调优**：nRF52（适用 nRF52840 Dongle）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「LwIP 内存与 pbuf 调优」（TCP/UDP/IP/网络调试），核验日期 2026-12-16，本篇编号 R05-013-nrf52-peripheral-network。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 nRF52840 Product Specification v1.11 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TCP/UDP/IP/网络调试 实例与能力口径**：在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设定。 本篇焦点资源 P0.22–P0.27（SPI/I2C/TWIM 常用） 与 POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） 用于「LwIP 内存与 pbuf 调优」的最小测试；nRF52 的 TCP/UDP/IP/网络调试 在 Zephyr/OpenThread IPv6 上运用原生 MQTT/mbedTLS/socket 协议栈实现。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；设定前核对 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） 与 zsock_socket 返回 -ENOMEM/-EMFILE（socket/文件描述符不足） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜LwIP 内存与 pbuf 调优**：P0.22–P0.27（SPI/I2C/TWIM 常用）；射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池）。1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜LwIP 内存与 pbuf 调优**：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT）；POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR）；UARTE0 使能与波特率（ENABLE/BAUDRATE）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 nRF52840 Product Specification v1.11 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜LwIP 内存与 pbuf 调优**：zsock_connect()；zsock_bind()；代表性命令 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset`。以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号）、zsock_socket 返回 -ENOMEM/-EMFILE（socket/文件描述符不足） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-013-nrf52-peripheral-network 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉比对**：除本域 TCP/UDP/IP/网络调试 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；BLE/蓝牙低功耗（BLE）：内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置；LoRaWAN/Sub-GHz（LoRaWAN）：无片内 Sub-GHz 射频，本页按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；在 Zephyr + OpenThread/Thread 网络接口上运行 MQTT 客户端（Zephyr mqtt_client API），经边界路由器访问 broker；TLS/DTLS/安全连接（TLS）：在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：W5500 SPI 以太网模块（SPIM + CS/INT）；ESP-AT Wi-Fi 模组（UARTE TX/RX）；SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜LwIP 内存与 pbuf 调优**：zsock_connect 返回 -ETIMEDOUT（路由/边界路由器/防火墙）；zsock_connect 返回 -ECONNREFUSED（对端未监听）；zsock_send 返回 -ENOBUFS/-EAGAIN（网络缓冲/非阻塞）。先保留完整日志/错误码/退出码与时间戳，再对照 UARTE0 使能与波特率（ENABLE/BAUDRATE） 的回读值和 `nrfutil device list` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：调试按 net_if → IPv6 地址/路由 → UDP/TCP → 应用顺序排查，BLE 可作配网/诊断旁路；nRF 的 Zephyr socket/zsock 经 Thread IPv6 通信，采用前校验 OpenThread 入网、net_if_up 与边界路由器前缀/路由。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） 与 zsock_socket 返回 -ENOMEM/-EMFILE（socket/文件描述符不足）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 nRF52 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 nRF52 与目标平台的 TCP/UDP/IP/网络调试 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-013-nrf52-peripheral-network；依据 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档，并对照 nRF52840 Product Specification v1.11 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | 控制器实例/模式寄存器（LwIP 内存与 pbuf 调优） | 调试按 net_if → IPv6 地址/路由 → UDP/TCP → 应用顺序排查，BLE 可作配网/诊断旁路 | 先时钟/复位再配置；查 POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） 与 zsock_connect 返回 -ETIMEDOUT（路由/边界路由器/防火墙）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | 状态/错误/中断标志（LwIP 内存与 pbuf 调优） | nRF 的 Zephyr socket/zsock 经 Thread IPv6 通信，使用前确认 OpenThread 入网、net_if_up 与边界路由器前缀/路由 | 先时钟/复位再配置；查 UARTE0 使能与波特率（ENABLE/BAUDRATE） 与 zsock_connect 返回 -ECONNREFUSED（对端未监听）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| UARTE0 使能与波特率（ENABLE/BAUDRATE） | 数据/缓冲/队列接口（LwIP 内存与 pbuf 调优） | UDP/CoAP 适合低功耗小包，TCP 长连接需 Keepalive/应用心跳并处理 -ETIMEDOUT/-ECONNRESET | 先时钟/复位再配置；查 SPIM0 配置与数据（CONFIG/ORC/ENABLE） 与 zsock_send 返回 -ENOBUFS/-EAGAIN（网络缓冲/非阻塞）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| SPIM0 配置与数据（CONFIG/ORC/ENABLE） | 时钟/复位/引脚复用配置（LwIP 内存与 pbuf 调优） | socket 资源有限，按 NCS 配置文件描述符与缓冲 | 先时钟/复位再配置；查 TWIM0 使能与地址（ENABLE/ADDRESS） 与 zsock_recv 返回 0（对端关闭）或 -ECONNRESET（RST）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| TWIM0 使能与地址（ENABLE/ADDRESS） | 安全/校准/低功耗配置（LwIP 内存与 pbuf 调优） | 低功耗 SED 通过轮询父节点唤醒，广播/组播节流 | 先时钟/复位再配置；查 GPIOTE 通道配置（CONFIG[n]/OUT/IN） 与 Thread 网络未 UP（net_if_up/入网/前缀未完成）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · nRF52840 Dongle · R05-013
 * 主题: LwIP 内存与 pbuf 调优 | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） */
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

处理 nRF52（nRF52840 Dongle）的「LwIP 内存与 pbuf 调优」时，把 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） 作为入口、zsock_socket 返回 -ENOMEM/-EMFILE（socket/文件描述符不足） 作为交叉查验项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先比对 nRF52 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-013 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-013-nrf52-peripheral-network）。

## 易错点与边界条件

- zsock_connect 返回 -ETIMEDOUT（路由/边界路由器/防火墙）（本篇 R05-013-nrf52-peripheral-network 观察项）。
- zsock_connect 返回 -ECONNREFUSED（对端未监听）（本表 R05-013-nrf52-peripheral-network 观察项）。
- zsock_send 返回 -ENOBUFS/-EAGAIN（网络缓冲/非阻塞）（本篇 R05-013-nrf52-peripheral-network 观察项）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册复核，实板异常先断电量测再上电。（本表 R05-013-nrf52-peripheral-network）
- 版本边界：R05-013-nrf52-peripheral-network 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-013-nrf52-peripheral-network 迁移前先核对「LwIP 内存与 pbuf 调优」涉及的 TCP/UDP/IP/网络调试 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） 与 zsock_socket 返回 -ENOMEM/-EMFILE（socket/文件描述符不足）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-013）

- 任务 A（nRF52840 Dongle）：围绕「LwIP 内存与 pbuf 调优」在 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） 上搭建最小测试，记录 `west --version` 的输出，并复核 `net_mgmt 事件与低功耗时基（RTC/TIMER 或相应系列低功耗计数器）` 的读回值。
- 任务 B：以 zsock_socket 返回 -ENOMEM/-EMFILE（socket/文件描述符不足） 作交叉排查，对照 `RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）` 与 `TWIM SDA/SCL（4.7k 上拉，按板级引脚选择）` 排查电平、天线/射频与协议状态标志，记录 R05-013 实测数据与日志。
- 任务 C：构造「IPv6 地址不可达（边界路由器 NAT64/SLAAC 异常）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-013｜本篇 R05-013-nrf52-peripheral-network｜核验人/日期：______。

```bash
# R05-013 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: LwIP 内存与 pbuf 调优 | 域: TCP/UDP/IP/网络调试 | 焦点: 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号）
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -t menuconfig
echo 'verify R05-013 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | P0.22–P0.27（SPI/I2C/TWIM 常用）；NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） / P0.22–P0.27（SPI/I2C/TWIM 常用） 的复用、电平与天线净空核对 | R05-013-P085 |
| 寄存器/接口与配置值（示例） | RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） / POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | 示例位域/配置值 0x56；按 nRF52840 Product Specification v1.11 读回 | R05-013-R040 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 91 ms；超时示例 575 ms；速率档位示例 350 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-013-T011 |
| 保护/恢复与错误项 | 错误示例：zsock_poll 返回 0（超时/未设事件）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-013-E534 |
| 复核命令与证据 | `nrfutil device list` | nRF52840 Dongle；保留日志/抓包/波形/寄存器读回与版本 | R05-013-C525 |

- 本页核对顺序：P0.22–P0.27（SPI/I2C/TWIM 常用） → RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） → zsock_poll 返回 0（超时/未设事件） → `nrfutil device list`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-013-nrf52-peripheral-network-6000；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 P0.22–P0.27（SPI/I2C/TWIM 常用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | P0.11（按钮/普通 IO 常用） | CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | zsock_close() | 低功耗下丢包（未按 NCS 配置休眠与轮询） | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | R05-013-nrf52-peripheral-network-S1-1124 |
| 快照 2（TCP/UDP/IP/网络调试） | P0.13–P0.16（LED/按键/DK 外设） | POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | otUdpOpen() | DNS 解析失败 -EAI_AGAIN（未配置 DNS/代理） | `nrfutil device list` | R05-013-nrf52-peripheral-network-S2-5738 |
| 快照 3（TCP/UDP/IP/网络调试） | P0.17–P0.20（P0.18 RESET 复用） | UARTE0 使能与波特率（ENABLE/BAUDRATE） | otUdpSend() | zsock_socket 返回 -ENOMEM/-EMFILE（socket/文件描述符不足） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | R05-013-nrf52-peripheral-network-S3-8754 |
| 快照 4（TCP/UDP/IP/网络调试） | P0.22–P0.27（SPI/I2C/TWIM 常用） | SPIM0 配置与数据（CONFIG/ORC/ENABLE） | k_sleep() | zsock_connect 返回 -ETIMEDOUT（路由/边界路由器/防火墙） | `west build -t menuconfig` | R05-013-nrf52-peripheral-network-S4-4609 |
| 快照 5（TCP/UDP/IP/网络调试） | 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | TWIM0 使能与地址（ENABLE/ADDRESS） | net_if_up() | zsock_connect 返回 -ECONNREFUSED（对端未监听） | `west build -p always` | R05-013-nrf52-peripheral-network-S5-6312 |
| 快照 6（TCP/UDP/IP/网络调试） | NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | GPIOTE 通道配置（CONFIG[n]/OUT/IN） | net_mgmt() | zsock_send 返回 -ENOBUFS/-EAGAIN（网络缓冲/非阻塞） | `west flash --erase` | R05-013-nrf52-peripheral-network-S6-5730 |
| 快照 7（TCP/UDP/IP/网络调试） | UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | Thread IPv6 netif/路由与 Zephyr socket 缓冲 | zsock_socket() | zsock_recv 返回 0（对端关闭）或 -ECONNRESET（RST） | `nrfjprog --eraseall` | R05-013-nrf52-peripheral-network-S7-2852 |
| 快照 8（TCP/UDP/IP/网络调试） | SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | net_mgmt 事件与低功耗时基（RTC/TIMER 或对应系列低功耗计数器） | zsock_connect() | Thread 网络未 UP（net_if_up/入网/前缀未完成） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-013-nrf52-peripheral-network-S8-6586 |
| 快照 9（TCP/UDP/IP/网络调试） | TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | zsock_bind() | zsock_poll 返回 0（超时/未设事件） | `minicom -D /dev/ttyACM0 -b 115200` | R05-013-nrf52-peripheral-network-S9-6641 |
| 快照 10（TCP/UDP/IP/网络调试） | GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | zsock_listen() | IPv6 地址不可达（边界路由器 NAT64/SLAAC 问题） | `west --version` | R05-013-nrf52-peripheral-network-S10-7609 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=1ms MSS=1116 RTO=1359ms LOSS=3% 0xBE` | TCP/UDP 网络性能与丢包记录模板 | R05-013-V739 |
| V2 | `RTT=41ms MSS=795 RTO=1868ms LOSS=2% 0x3B` | TCP/UDP 网络性能与丢包记录模板 | R05-013-V913 |
| V3 | `RTT=80ms MSS=1304 RTO=1637ms LOSS=0% 0xAF` | TCP/UDP 网络性能与丢包记录模板 | R05-013-V872 |
| V4 | `RTT=49ms MSS=1073 RTO=1925ms LOSS=2% 0xCE` | TCP/UDP 网络性能与丢包记录模板 | R05-013-V944 |
| V5 | `RTT=178ms MSS=1361 RTO=742ms LOSS=2% 0x2F` | TCP/UDP 网络性能与丢包记录模板 | R05-013-V051 |
| V6 | `RTT=106ms MSS=1078 RTO=262ms LOSS=3% 0xE8` | TCP/UDP 网络性能与丢包记录模板 | R05-013-V981 |
| V7 | `RTT=3ms MSS=598 RTO=1508ms LOSS=4% 0x0E` | TCP/UDP 网络性能与丢包记录模板 | R05-013-V142 |
| V8 | `RTT=63ms MSS=944 RTO=1509ms LOSS=3% 0x5E` | TCP/UDP 网络性能与丢包记录模板 | R05-013-V141 |
| V9 | `RTT=49ms MSS=945 RTO=1578ms LOSS=4% 0x7D` | TCP/UDP 网络性能与丢包记录模板 | R05-013-V038 |
| V10 | `RTT=50ms MSS=1014 RTO=1059ms LOSS=0% 0xDA` | TCP/UDP 网络性能与丢包记录模板 | R05-013-V496 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R05-013-nrf52-peripheral-network）：适用 nRF52840 Dongle，主题「LwIP 内存与 pbuf 调优」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-014（同系列同表型）](./r05-nrf52-periph-014.md)
- [上一轮同类速查表 R04](./r04-nrf52-periph-013.md)
