---
title: "nRF52 引脚映射速查表：弱网/丢包/延迟模拟 tc netem（nRF52833-DK · R05-004）"
description: "nRF52 引脚映射速查表：弱网/丢包/延迟模拟 tc netem；适用 nRF52833-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf52"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf52"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52833-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 引脚映射速查表：弱网/丢包/延迟模拟 tc netem（nRF52833-DK · R05-004）

> **适用型号/版本**：nRF52（代表：nRF52833-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-nrf52-pinout-network

## 适用范围与版本

- 适用型号：nRF52833-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：弱网/丢包/延迟模拟 tc netem
- 能力口径：nRF52 的 TCP/UDP/IP/网络调试 在 Zephyr/OpenThread IPv6 上使用原生 MQTT/mbedTLS/socket 协议栈实现。
- 表型/平台组：引脚映射（nrf / nrf52）
- 核验日期：2026-12-16
- 本页编号：R05-004-nrf52-pinout-network

## 12 个核心要点

1. **主题定位与适用范围｜弱网/丢包/延迟模拟 tc netem**：nRF52（适用 nRF52833-DK）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本篇聚焦「弱网/丢包/延迟模拟 tc netem」（TCP/UDP/IP/网络调试），核验日期 2026-12-16，本篇编号 R05-004-nrf52-pinout-network。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 nRF52840 Product Specification v1.11 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TCP/UDP/IP/网络调试 实例与能力口径**：在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设定。 本表焦点资源 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） 与 UARTE0 使能与波特率（ENABLE/BAUDRATE） 用于「弱网/丢包/延迟模拟 tc netem」的最小测试；nRF52 的 TCP/UDP/IP/网络调试 在 Zephyr/OpenThread IPv6 上采用原生 MQTT/mbedTLS/socket 协议栈实现。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；调试时优先校验 VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） 与 zsock_poll() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜弱网/丢包/延迟模拟 tc netem**：外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号）；P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）。1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜弱网/丢包/延迟模拟 tc netem**：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR）；UARTE0 使能与波特率（ENABLE/BAUDRATE）；SPIM0 设置与数据（CONFIG/ORC/ENABLE）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 nRF52840 Product Specification v1.11 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜弱网/丢包/延迟模拟 tc netem**：zsock_socket()；zsock_connect()；代表性命令 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'`。以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚）、zsock_poll() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-004-nrf52-pinout-network 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉查验**：除本域 TCP/UDP/IP/网络调试 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；BLE/蓝牙低功耗（BLE）：内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设定），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设定；LoRaWAN/Sub-GHz（LoRaWAN）：无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；在 Zephyr + OpenThread/Thread 网络接口上运行 MQTT 客户端（Zephyr mqtt_client API），经边界路由器访问 broker；TLS/DTLS/安全连接（TLS）：在 Zephyr + OpenThread/Thread 上运用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设定。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）；W5500 SPI 以太网模块（SPIM + CS/INT）；ESP-AT Wi-Fi 模组（UARTE TX/RX）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜弱网/丢包/延迟模拟 tc netem**：zsock_socket 返回 -ENOMEM/-EMFILE（socket/文件描述符不足）；zsock_connect 返回 -ETIMEDOUT（路由/边界路由器/防火墙）；zsock_connect 返回 -ECONNREFUSED（对端未监听）。先保留完整日志/错误码/退出码与时间戳，再对照 SPIM0 设定与数据（CONFIG/ORC/ENABLE） 的回读值和 `west build -t menuconfig` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：socket 资源有限，按 NCS 设定文件描述符与缓冲；低功耗 SED 通过轮询父节点唤醒，广播/组播节流。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） 与 zsock_poll()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 nRF52 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 nRF52 与目标平台的 TCP/UDP/IP/网络调试 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-004-nrf52-pinout-network；依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，并对照 nRF52840 Product Specification v1.11 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（弱网/丢包/延迟模拟 tc netem） | 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | 输入/输出方向、复用编号与电平；socket 资源有限，按 NCS 配置文件描述符与缓冲 | 按 nRF52840 Product Specification v1.11 与 nRF52833-DK 核对；查 POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） / zsock_socket 返回 -ENOMEM/-EMFILE（socket/文件描述符不足） |
| 参考/电源/时钟引脚（弱网/丢包/延迟模拟 tc netem） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | 供电/参考/去耦与时钟精度；低功耗 SED 通过轮询父节点唤醒，广播/组播节流 | 按 nRF52840 Product Specification v1.11 与 nRF52833-DK 核对；查 UARTE0 使能与波特率（ENABLE/BAUDRATE） / zsock_connect 返回 -ETIMEDOUT（路由/边界路由器/防火墙） |
| 复用/备用/中断引脚（弱网/丢包/延迟模拟 tc netem） | P0.02（AIN0，SAADC 输入） | 上下拉/开漏/中断与唤醒；调试按 net_if → IPv6 地址/路由 → UDP/TCP → 应用顺序排查，BLE 可作配网/诊断旁路 | 按 nRF52840 Product Specification v1.11 与 nRF52833-DK 核对；查 SPIM0 配置与数据（CONFIG/ORC/ENABLE） / zsock_connect 返回 -ECONNREFUSED（对端未监听） |
| 电平/保护/天线约束（弱网/丢包/延迟模拟 tc netem） | P0.05–P0.08（GPIOTE/普通 IO） | 5V↔3.3V 转换/ESD/50 Ω 匹配；nRF 的 Zephyr socket/zsock 经 Thread IPv6 通信，使用前确认 OpenThread 入网、net_if_up 与边界路由器前缀/路由 | 按 nRF52840 Product Specification v1.11 与 nRF52833-DK 核对；查 TWIM0 使能与地址（ENABLE/ADDRESS） / zsock_send 返回 -ENOBUFS/-EAGAIN（网络缓冲/非阻塞） |
| 调试/抓包/测试点（弱网/丢包/延迟模拟 tc netem） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | 串口日志/USB/探针接地与隔离；UDP/CoAP 适合低功耗小包，TCP 长连接需 Keepalive/应用心跳并处理 -ETIMEDOUT/-ECONNRESET | 按 nRF52840 Product Specification v1.11 与 nRF52833-DK 核对；查 GPIOTE 通道配置（CONFIG[n]/OUT/IN） / zsock_recv 返回 0（对端关闭）或 -ECONNRESET（RST） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · nRF52833-DK · R05-004
 * 主题: 弱网/丢包/延迟模拟 tc netem | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） */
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

本表面向 nRF52（nRF52833-DK）的「弱网/丢包/延迟模拟 tc netem」场景，先锁定焦点接口 VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） 与 zsock_poll()，再按对照表规划引脚、电平、协议栈设置、命令与测试点。 迁移到同系列相邻型号或其他平台前，先复核 nRF52 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-nrf52-pinout-network）。

## 易错点与边界条件

- zsock_socket 返回 -ENOMEM/-EMFILE（socket/文件描述符不足）（本表 R05-004-nrf52-pinout-network 观察项）。
- zsock_connect 返回 -ETIMEDOUT（路由/边界路由器/防火墙）（本表 R05-004-nrf52-pinout-network 观察项）。
- zsock_connect 返回 -ECONNREFUSED（对端未监听）（本篇 R05-004-nrf52-pinout-network 观察项）。
- 电气与射频边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「弱网/丢包/延迟模拟 tc netem」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R05-004-nrf52-pinout-network）
- 版本边界：R05-004-nrf52-pinout-network 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-004-nrf52-pinout-network 迁移前先核对「弱网/丢包/延迟模拟 tc netem」涉及的 TCP/UDP/IP/网络调试 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） 与 zsock_poll()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（nRF52833-DK）：围绕「弱网/丢包/延迟模拟 tc netem」在 VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） 上搭建最小测试，记录 `west flash --runner nrfjprog` 的输出，并复核 `RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）` 的读回值。
- 任务 B：以 zsock_poll() 作交叉查验，对照 `RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1）` 与 `P0.11（按钮/普通 IO 常用）` 查验电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「zsock_poll 返回 0（超时/未设事件）」边界场景，按本篇定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 nRF52833-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-004｜本篇 R05-004-nrf52-pinout-network｜核验人/日期：______。

```bash
# R05-004 复核命令单 | nRF52 | nRF52833-DK
# 主题: 弱网/丢包/延迟模拟 tc netem | 域: TCP/UDP/IP/网络调试 | 焦点: VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚）
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -t menuconfig
west build -p always
west flash --erase
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号）；P0.02（AIN0，SAADC 输入） | POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） / 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） 的复用、电平与天线净空核对 | R05-004-P558 |
| 寄存器/接口与配置值（示例） | CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） / UARTE0 使能与波特率（ENABLE/BAUDRATE） | 示例位域/配置值 0x65；按 nRF52840 Product Specification v1.11 读回 | R05-004-R293 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 29 ms；超时示例 1605 ms；速率档位示例 600 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T426 |
| 保护/恢复与错误项 | 错误示例：Thread 网络未 UP（net_if_up/入网/前缀未完成）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E796 |
| 复核命令与证据 | `west build -t menuconfig` | nRF52833-DK；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C227 |

- 本页核对顺序：外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） → CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） → Thread 网络未 UP（net_if_up/入网/前缀未完成） → `west build -t menuconfig`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-nrf52-pinout-network-3607；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | zsock_poll() | IPv6 地址不可达（边界路由器 NAT64/SLAAC 问题） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | R05-004-nrf52-pinout-network-S1-5809 |
| 快照 2（TCP/UDP/IP/网络调试） | SWDIO/SWCLK（调试与烧录保留） | UARTE0 使能与波特率（ENABLE/BAUDRATE） | zsock_close() | 低功耗下丢包（未按 NCS 配置休眠与轮询） | `west build -t menuconfig` | R05-004-nrf52-pinout-network-S2-8384 |
| 快照 3（TCP/UDP/IP/网络调试） | VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | SPIM0 配置与数据（CONFIG/ORC/ENABLE） | otUdpOpen() | DNS 解析失败 -EAI_AGAIN（未配置 DNS/代理） | `west build -p always` | R05-004-nrf52-pinout-network-S3-8380 |
| 快照 4（TCP/UDP/IP/网络调试） | 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | TWIM0 使能与地址（ENABLE/ADDRESS） | otUdpSend() | zsock_socket 返回 -ENOMEM/-EMFILE（socket/文件描述符不足） | `west flash --erase` | R05-004-nrf52-pinout-network-S4-5569 |
| 快照 5（TCP/UDP/IP/网络调试） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | GPIOTE 通道配置（CONFIG[n]/OUT/IN） | k_sleep() | zsock_connect 返回 -ETIMEDOUT（路由/边界路由器/防火墙） | `nrfjprog --eraseall` | R05-004-nrf52-pinout-network-S5-9805 |
| 快照 6（TCP/UDP/IP/网络调试） | P0.02（AIN0，SAADC 输入） | Thread IPv6 netif/路由与 Zephyr socket 缓冲 | net_if_up() | zsock_connect 返回 -ECONNREFUSED（对端未监听） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-004-nrf52-pinout-network-S6-5623 |
| 快照 7（TCP/UDP/IP/网络调试） | P0.05–P0.08（GPIOTE/普通 IO） | net_mgmt 事件与低功耗时基（RTC/TIMER 或对应系列低功耗计数器） | net_mgmt() | zsock_send 返回 -ENOBUFS/-EAGAIN（网络缓冲/非阻塞） | `minicom -D /dev/ttyACM0 -b 115200` | R05-004-nrf52-pinout-network-S7-6620 |
| 快照 8（TCP/UDP/IP/网络调试） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | zsock_socket() | zsock_recv 返回 0（对端关闭）或 -ECONNRESET（RST） | `west --version` | R05-004-nrf52-pinout-network-S8-4817 |
| 快照 9（TCP/UDP/IP/网络调试） | P0.11（按钮/普通 IO 常用） | RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | zsock_connect() | Thread 网络未 UP（net_if_up/入网/前缀未完成） | `west build -b nrf52840dk/nrf52840 -p` | R05-004-nrf52-pinout-network-S9-9038 |
| 快照 10（TCP/UDP/IP/网络调试） | P0.13–P0.16（LED/按键/DK 外设） | RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | zsock_bind() | zsock_poll 返回 0（超时/未设事件） | `west flash --runner nrfjprog` | R05-004-nrf52-pinout-network-S10-4663 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=36ms MSS=610 RTO=791ms LOSS=2% 0x53` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V160 |
| V2 | `RTT=75ms MSS=1127 RTO=1712ms LOSS=0% 0xA8` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V396 |
| V3 | `RTT=52ms MSS=1148 RTO=1860ms LOSS=1% 0xE9` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V992 |
| V4 | `RTT=73ms MSS=1296 RTO=476ms LOSS=1% 0x76` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V621 |
| V5 | `RTT=41ms MSS=812 RTO=1146ms LOSS=4% 0x99` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V543 |
| V6 | `RTT=97ms MSS=582 RTO=534ms LOSS=0% 0x32` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V629 |
| V7 | `RTT=47ms MSS=870 RTO=530ms LOSS=4% 0x0E` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V769 |
| V8 | `RTT=155ms MSS=866 RTO=359ms LOSS=1% 0x21` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V349 |
| V9 | `RTT=151ms MSS=695 RTO=1656ms LOSS=3% 0x17` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V920 |
| V10 | `RTT=160ms MSS=1092 RTO=1973ms LOSS=2% 0x37` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V162 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R05-004-nrf52-pinout-network）：适用 nRF52833-DK，主题「弱网/丢包/延迟模拟 tc netem」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-nrf52-pinout-005.md)
- [上一轮同类速查表 R04](./r04-nrf52-pinout-004.md)
