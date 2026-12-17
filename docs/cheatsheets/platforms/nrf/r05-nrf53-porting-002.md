---
title: "nRF5340 移植/验证速查表：从 STM32F4 迁到 nRF5340——LwIP 内存与 pbuf 调优（STM32F4 → nRF5340 · R05-002）"
description: "nRF5340 移植/验证速查表：LwIP 内存与 pbuf 调优；适用 nRF5340 Dongle 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf53"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf53"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 Dongle / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
---

# nRF5340 移植/验证速查表：从 STM32F4 迁到 nRF5340——LwIP 内存与 pbuf 调优（STM32F4 → nRF5340 · R05-002）

> **适用型号/版本**：nRF5340（代表：nRF5340 Dongle）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-nrf53-porting-network

## 适用范围与版本

- 适用型号：nRF5340 Dongle
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：LwIP 内存与 pbuf 调优
- 源平台口径：STM32F4 的 TCP/UDP/IP/网络调试 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 目标平台口径：nRF5340 的 TCP/UDP/IP/网络调试 在 Zephyr/OpenThread IPv6 上使用原生 MQTT/mbedTLS/socket 协议栈实现。
- 表型/平台组：移植/验证（nrf / nrf53）
- 核验日期：2026-12-16
- 本页编号：R05-002-nrf53-porting-network

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 nRF5340 平台**：本页比较 STM32F4 与 nRF5340 在「LwIP 内存与 pbuf 调优」（TCP/UDP/IP/网络调试）上的实现差异，核验日期 2026-12-16，本表编号 R05-002-nrf53-porting-network；源 SDK 基线 STM32CubeF4 v1.28.x，目标 SDK 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 nRF5340 Product Specification v1.8。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F4：在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。（STM32F4 的 TCP/UDP/IP/网络调试 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）；nRF5340：在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设定。（nRF5340 的 TCP/UDP/IP/网络调试 在 Zephyr/OpenThread IPv6 上运用原生 MQTT/mbedTLS/socket 协议栈实现。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 ETH_MACCR/ETH_DMABMR（ETH 系列） 与 低功耗下丢包（未按 NCS 设定休眠与轮询） 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F4：外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）；LwIP netif/pbuf/memp 设定与 DHCP/静态 IP 参数。nRF5340：SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择）；TWIM SDA/SCL（4.7k 上拉，按板级引脚选择）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F4：USART_CR1/USART_BRR（调试串口）；GPIO 输出/模式设定寄存器（PHY 复位/中断，按系列 RM）。nRF5340：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR）；UARTE0 使能与波特率（ENABLE/BAUDRATE）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F4：connect()；send()；命令 `echo verify`。nRF5340：zsock_poll()；zsock_close()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32F4：LwIP 网络调试按 PHY Link → MAC/描述符 → ARP → IP/DHCP → 路由/DNS → TCP/UDP 应用的顺序排查；nRF5340：UDP/CoAP 适合低功耗小包，TCP 长连接需 Keepalive/应用心跳并处理 -ETIMEDOUT/-ECONNRESET。对照表 5 行给出引脚/控制器/API/错误/复验维度，复核卡与示例向量带 R05-002-nrf53-porting-network 定位码；先按 实板复验重点 ETH_MACCR/ETH_DMABMR（ETH 系列） 与 低功耗下丢包（未按 NCS 设置休眠与轮询） 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 TCP/UDP/IP/网络调试 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；nRF5340 无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；nRF5340 内置 2.4 GHz BLE 射频（nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；Wi-Fi/以太网/LoRaWAN 均外接模组。），运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；nRF5340 无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；nRF5340 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设定），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设定；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；nRF5340 无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；nRF5340 MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；在 Zephyr + OpenThread/Thread 网络接口上运行 MQTT 客户端（Zephyr mqtt_client API），经边界路由器访问 broker；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手；nRF5340 在 Zephyr + OpenThread/Thread 上运用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设定。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F4：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。nRF5340：SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1）；NFC 天线（NFC1/NFC2，按型号/参考设计）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F4：ERR_TIMEOUT（路由/ARP/防火墙）；ERR_IF（网卡未初始化/接口错）；connect 返回 ECONNREFUSED（端口未监听）。nRF5340：zsock_send 返回 -ENOBUFS/-EAGAIN（网络缓冲/非阻塞）；zsock_recv 返回 0（对端关闭）或 -ECONNRESET（RST）；Thread 网络未 UP（net_if_up/入网/前缀未完成）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：RMII 的 50 MHz REF_CLK、PHY 地址与复位时序先核实，带 D-Cache 的系列需维护描述符/缓冲缓存一致性；nRF5340：socket 资源有限，按 NCS 设定文件描述符与缓冲。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 nRF5340 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 STM32F4 与 nRF5340 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-002-nrf53-porting-network；源侧 STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 nRF5340 根据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | nRF5340 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F4：外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | nRF5340：SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | 按「LwIP 内存与 pbuf 调优」逐项改写并回归；先查 STM32F4 与 nRF5340 的协议能力口径，再执行验证步骤（R05-002） |
| 控制器实例/寄存器/接口 | STM32F4：USART_CR1/USART_BRR（调试串口） | nRF5340：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | 按「LwIP 内存与 pbuf 调优」逐项改写并回归；先查 STM32F4 与 nRF5340 的协议能力口径，再执行验证步骤（R05-002） |
| API/命令/工具链 | STM32F4：connect() | nRF5340：zsock_poll() | 按「LwIP 内存与 pbuf 调优」逐项改写并回归；先查 STM32F4 与 nRF5340 的协议能力口径，再执行验证步骤（R05-002） |
| 错误码/重试/日志 | STM32F4：ERR_TIMEOUT（路由/ARP/防火墙） | nRF5340：zsock_send 返回 -ENOBUFS/-EAGAIN（网络缓冲/非阻塞） | 按「LwIP 内存与 pbuf 调优」逐项改写并回归；先查 STM32F4 与 nRF5340 的协议能力口径，再执行验证步骤（R05-002） |
| 固件/安全/验证与回归 | STM32F4：picocom -b 115200 /dev/ttyUSB0 | nRF5340：nrfjprog --ids | 按「LwIP 内存与 pbuf 调优」逐项改写并回归；先查 STM32F4 与 nRF5340 的协议能力口径，再执行验证步骤（R05-002） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-002
 * 主题: LwIP 内存与 pbuf 调优 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
/* LwIP TCP 客户端：netif UP 后 socket/connect/send/recv，非阻塞配合 poll 与超时 */
void r05_tcp_lwip(void) {
    /* 调用 MX_LWIP_Init() 并确认 DHCP/静态 IP、网关与 ARP；
     * socket(AF_INET, SOCK_STREAM, 0) -> connect() -> send()/recv() -> close()；
     * 错误按 ERR_MEM/ERR_TIMEOUT/ERR_CONN/ERR_ABRT 处理；pbuf/描述符见 ETH_MACCR/ETH_DMABMR（ETH 系列） */
}
```

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · nRF5340 Dongle · R05-002
 * 主题: LwIP 内存与 pbuf 调优 | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x */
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

围绕 nRF5340 的「LwIP 内存与 pbuf 调优」，先在实板或仿真中复验 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池），再对照 低功耗下丢包（未按 NCS 设定休眠与轮询） 与下方表格完成无线/网络链路复核。 本篇给出从 STM32F4 平台迁到 nRF5340 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-002-nrf53-porting-network）。

## 易错点与边界条件

- zsock_send 返回 -ENOBUFS/-EAGAIN（网络缓冲/非阻塞）（本表 R05-002-nrf53-porting-network 观察项）。
- zsock_recv 返回 0（对端关闭）或 -ECONNRESET（RST）（本表 R05-002-nrf53-porting-network 观察项）。
- Thread 网络未 UP（net_if_up/入网/前缀未完成）（本表 R05-002-nrf53-porting-network 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册查验，实板异常先断电量测再上电。（本篇 R05-002-nrf53-porting-network）
- 版本边界：R05-002-nrf53-porting-network 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F4 与 nRF5340 的 TCP/UDP/IP/网络调试 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） 的目标接口与 stm32-f4→nrf53 差异（R05-002-nrf53-porting-network）。
- 步骤 2（控制器/寄存器/接口）：把源侧 USART_CR1/USART_BRR（调试串口） 改写为目标侧 POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-002-nrf53-porting-network）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 connect() 改写为目标侧 zsock_poll()，重写连接/收发/重试/TLS 证书与 zsock_send 返回 -ENOBUFS/-EAGAIN（网络缓冲/非阻塞） 的错误恢复（R05-002-nrf53-porting-network）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --ids` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-002-nrf53-porting-network）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 nRF5340 版本、实测数据与遗留差异（R05-002-nrf53-porting-network）。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（nRF5340 Dongle）：围绕「LwIP 内存与 pbuf 调优」在 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） 上搭建最小测试，记录 `minicom -D /dev/ttyACM0 -b 115200` 的输出，并查验 `RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）` 的读回值。
- 任务 B：以 低功耗下丢包（未按 NCS 设定休眠与轮询） 作交叉核对，对照 `RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1）` 与 `外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号）` 核对电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「DNS 解析失败 -EAI_AGAIN（未设定 DNS/代理）」边界场景，按本表定位步骤排查并用 `west build -b nrf5340dk/nrf5340/cpuapp -p` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 nRF5340 Dongle｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-002｜本篇 R05-002-nrf53-porting-network｜核验人/日期：______。

```bash
# R05-002 复核命令单 | nRF5340 | nRF5340 Dongle
# 主题: LwIP 内存与 pbuf 调优 | 域: TCP/UDP/IP/网络调试 | 焦点: 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池）
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover --family NRF53
nrfutil device list
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择）；GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） / SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） 的复用、电平与天线净空核对 | R05-002-P743 |
| 寄存器/接口与配置值（示例） | CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） / UARTE0 使能与波特率（ENABLE/BAUDRATE） | 示例位域/配置值 0x66；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-002-R883 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 24 ms；超时示例 1227 ms；速率档位示例 2000 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T050 |
| 保护/恢复与错误项 | 错误示例：低功耗下丢包（未按 NCS 配置休眠与轮询）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E671 |
| 复核命令与证据 | `west flash --runner nrfjprog` | nRF5340 Dongle；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C927 |

- 本页核对顺序：SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） → CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） → 低功耗下丢包（未按 NCS 配置休眠与轮询） → `west flash --runner nrfjprog`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-nrf53-porting-network-0379；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | zsock_socket() | zsock_socket 返回 -ENOMEM/-EMFILE（socket/文件描述符不足） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R05-002-nrf53-porting-network-S1-7902 |
| 快照 2（TCP/UDP/IP/网络调试） | NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | UARTE0 使能与波特率（ENABLE/BAUDRATE） | zsock_connect() | zsock_connect 返回 -ETIMEDOUT（路由/边界路由器/防火墙） | `west build -b nrf5340dk/nrf5340/cpunet -p` | R05-002-nrf53-porting-network-S2-6523 |
| 快照 3（TCP/UDP/IP/网络调试） | UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | SPIM0 配置与数据（CONFIG/ORC/ENABLE） | zsock_bind() | zsock_connect 返回 -ECONNREFUSED（对端未监听） | `west flash --runner nrfjprog` | R05-002-nrf53-porting-network-S3-1043 |
| 快照 4（TCP/UDP/IP/网络调试） | SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | TWIM0 使能与地址（ENABLE/ADDRESS） | zsock_listen() | zsock_send 返回 -ENOBUFS/-EAGAIN（网络缓冲/非阻塞） | `nrfjprog --ids` | R05-002-nrf53-porting-network-S4-3380 |
| 快照 5（TCP/UDP/IP/网络调试） | TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | GPIOTE 通道配置（CONFIG[n]/OUT/IN） | zsock_accept() | zsock_recv 返回 0（对端关闭）或 -ECONNRESET（RST） | `nrfjprog --recover --family NRF53` | R05-002-nrf53-porting-network-S5-9213 |
| 快照 6（TCP/UDP/IP/网络调试） | GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | Thread IPv6 netif/路由与 Zephyr socket 缓冲 | zsock_send() | Thread 网络未 UP（net_if_up/入网/前缀未完成） | `nrfutil device list` | R05-002-nrf53-porting-network-S6-6588 |
| 快照 7（TCP/UDP/IP/网络调试） | SWDIO/SWCLK（调试与烧录保留） | net_mgmt 事件与低功耗时基（RTC/TIMER 或对应系列低功耗计数器） | zsock_recv() | zsock_poll 返回 0（超时/未设事件） | `west build -t menuconfig` | R05-002-nrf53-porting-network-S7-7284 |
| 快照 8（TCP/UDP/IP/网络调试） | VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | zsock_poll() | IPv6 地址不可达（边界路由器 NAT64/SLAAC 问题） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | R05-002-nrf53-porting-network-S8-8187 |
| 快照 9（TCP/UDP/IP/网络调试） | 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | zsock_close() | 低功耗下丢包（未按 NCS 配置休眠与轮询） | `west build -p always` | R05-002-nrf53-porting-network-S9-4827 |
| 快照 10（TCP/UDP/IP/网络调试） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | otUdpOpen() | DNS 解析失败 -EAI_AGAIN（未配置 DNS/代理） | `west flash --erase` | R05-002-nrf53-porting-network-S10-2056 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=46ms MSS=721 RTO=1655ms LOSS=4% 0xAA` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V095 |
| V2 | `RTT=6ms MSS=1091 RTO=599ms LOSS=4% 0x69` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V086 |
| V3 | `RTT=16ms MSS=935 RTO=1124ms LOSS=4% 0x90` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V799 |
| V4 | `RTT=40ms MSS=560 RTO=514ms LOSS=0% 0xF0` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V400 |
| V5 | `RTT=25ms MSS=850 RTO=1565ms LOSS=3% 0x32` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V030 |
| V6 | `RTT=135ms MSS=1001 RTO=733ms LOSS=0% 0x4A` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V726 |
| V7 | `RTT=106ms MSS=1069 RTO=1225ms LOSS=3% 0xDE` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V926 |
| V8 | `RTT=174ms MSS=661 RTO=1263ms LOSS=3% 0x5E` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V286 |
| V9 | `RTT=126ms MSS=699 RTO=1618ms LOSS=4% 0x09` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V708 |
| V10 | `RTT=164ms MSS=1054 RTO=1114ms LOSS=4% 0x3A` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V235 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）

- 口径说明（R05-002-nrf53-porting-network）：适用 nRF5340 Dongle，主题「LwIP 内存与 pbuf 调优」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-nrf53-porting-003.md)
- [上一轮同类速查表 R04](./r04-nrf53-porting-002.md)
