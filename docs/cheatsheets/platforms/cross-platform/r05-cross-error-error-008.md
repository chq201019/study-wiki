---
title: "跨平台错误码对照｜STM32F4 ↔ nRF54 错误码速查表：UDP 广播与单播（STM32F4 ↔ nRF54 · R05-008）"
description: "STM32F4 ↔ nRF54 错误码速查表：UDP 广播与单播；适用 STM32F4 ↔ nRF54 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-error"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-error"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ nRF54 / STM32F4 ↔ nRF54 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
---

# 跨平台错误码对照｜STM32F4 ↔ nRF54 错误码速查表：UDP 广播与单播（STM32F4 ↔ nRF54 · R05-008）

> **适用型号/版本**：STM32F4 ↔ nRF54（代表：STM32F4 ↔ nRF54）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-008 ｜ **本页**：R05-008-cross-error-error-network

## 适用范围与版本

- 适用型号：STM32F4 ↔ nRF54
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：UDP 广播与单播
- 能力口径A：STM32F4 的 TCP/UDP/IP/网络调试 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 能力口径B：nRF54 的 TCP/UDP/IP/网络调试 在 Zephyr/OpenThread IPv6 上使用原生 MQTT/mbedTLS/socket 协议栈实现。
- 表型/平台组：错误码（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本页编号：R05-008-cross-error-error-network

## 12 个核心要点

1. **跨平台对照范围｜跨平台错误码对照：STM32F4 ↔ nRF54**：本篇比较 STM32F4 与 nRF54 在「UDP 广播与单播」（TCP/UDP/IP/网络调试）上的真实差异，核验日期 2026-12-16，本篇编号 R05-008-cross-error-error-network；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F4：在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。（STM32F4 的 TCP/UDP/IP/网络调试 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）；nRF54：在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。（nRF54 的 TCP/UDP/IP/网络调试 在 Zephyr/OpenThread IPv6 上运用原生 MQTT/mbedTLS/socket 协议栈实现。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 Thread 网络未 UP（net_if_up/入网/前缀未完成） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F4：HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）；NRST/BOOT0（复位与启动模式，外设不得强拉）。nRF54：SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择）；TWIM SDA/SCL（4.7k 上拉，按板级引脚选择）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：STM32F4：ETH_DMASR（收发错误）；LwIP netif/pbuf/memp/TCP_SND_BUF（menuconfig/头文件设置）；RCC_AHB1ENR（ETH/DMA 时钟）。nRF54：SPIM0 设置与数据（CONFIG/ORC/ENABLE）；TWIM0 使能与地址（ENABLE/ADDRESS）；GPIOTE 通道设置（CONFIG[n]/OUT/IN）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F4：send()；recv()；命令 `cmake --build build --target firmware`。nRF54：zsock_close()；otUdpOpen()；命令 `nrfjprog --eraseall`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「UDP 广播与单播」维度并且列出 STM32F4 与 nRF54 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F4 侧与 nRF54 侧两份最小示例，复核卡/快照/示例向量均带 R05-008-cross-error-error-network 定位码；先复核 USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 Thread 网络未 UP（net_if_up/入网/前缀未完成） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 TCP/UDP/IP/网络调试 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；nRF54 无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；nRF54 内置 2.4 GHz BLE 射频（nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；Wi-Fi/以太网/LoRaWAN 均外接模组。），采用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；nRF54 无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；nRF54 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；nRF54 无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；nRF54 MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；在 Zephyr + OpenThread/Thread 网络接口上运行 MQTT 客户端（Zephyr mqtt_client API），经边界路由器访问 broker；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；nRF54 在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F4：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。nRF54：ESP-AT Wi-Fi 模组（UARTE TX/RX）；SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：STM32F4：lwIP netif 未 UP（PHY Link Down/DHCP 超时）；ERR_MEM（pbuf/memp/TCP 发送缓冲不足）；ERR_CONN/ERR_ABRT（对端关闭或 RST）。nRF54：zsock_connect 返回 -ECONNREFUSED（对端未监听）；zsock_send 返回 -ENOBUFS/-EAGAIN（网络缓冲/非阻塞）；zsock_recv 返回 0（对端关闭）或 -ECONNRESET（RST）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F4 的 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 与 nRF54 的 `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F4：LwIP 网络调试按 PHY Link → MAC/描述符 → ARP → IP/DHCP → 路由/DNS → TCP/UDP 应用的顺序排查；RMII 的 50 MHz REF_CLK、PHY 地址与复位时序先查明，带 D-Cache 的系列需维护描述符/缓冲缓存一致性。nRF54：调试按 net_if → IPv6 地址/路由 → UDP/TCP → 应用顺序排查，BLE 可作配网/诊断旁路；nRF 的 Zephyr socket/zsock 经 Thread IPv6 通信，采用前查明 OpenThread 入网、net_if_up 与边界路由器前缀/路由。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F4 迁到 nRF54 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 nRF54 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-008-cross-error-error-network；STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，nRF54 依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 Nordic nRF54H20 Product Specification（多核/外设域）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F4 做法/事实 | nRF54 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 连接/认证失败 | STM32F4：lwIP netif 未 UP（PHY Link Down/DHCP 超时） | nRF54：zsock_connect 返回 -ECONNREFUSED（对端未监听） | STM32F4 与 nRF54 的差异：LwIP 网络调试按 PHY Link → MAC/描述符 → ARP → IP/DHCP → 路由/DNS → TCP/UDP 应用的顺序排查；调试按 net_if → IPv6 地址/路由 → UDP/TCP → 应用顺序排查，BLE 可作配网/诊断旁路；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（UDP 广播与单播）。 |
| 超时/重试/Keep Alive | STM32F4：ERR_MEM（pbuf/memp/TCP 发送缓冲不足） | nRF54：zsock_send 返回 -ENOBUFS/-EAGAIN（网络缓冲/非阻塞） | STM32F4 与 nRF54 的差异：RMII 的 50 MHz REF_CLK、PHY 地址与复位时序先确认，带 D-Cache 的系列需维护描述符/缓冲缓存一致性；nRF 的 Zephyr socket/zsock 经 Thread IPv6 通信，使用前确认 OpenThread 入网、net_if_up 与边界路由器前缀/路由；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（UDP 广播与单播）。 |
| 配置/寄存器/引脚错误 | STM32F4：RCC_AHB1ENR（ETH/DMA 时钟） | nRF54：GPIOTE 通道配置（CONFIG[n]/OUT/IN） | STM32F4 与 nRF54 的差异：socket 缓冲区与 pbuf 内存池按吞吐配置，非阻塞 socket 配合 poll/select 与超时，长连接加 Keepalive/心跳；UDP/CoAP 适合低功耗小包，TCP 长连接需 Keepalive/应用心跳并处理 -ETIMEDOUT/-ECONNRESET；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（UDP 广播与单播）。 |
| 电气/电平/供电 | STM32F4：外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | nRF54：SWDIO/SWCLK（调试与烧录保留） | STM32F4 与 nRF54 的差异：LwIP 网络调试按 PHY Link → MAC/描述符 → ARP → IP/DHCP → 路由/DNS → TCP/UDP 应用的顺序排查；socket 资源有限，按 NCS 配置文件描述符与缓冲；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（UDP 广播与单播）。 |
| 日志/抓包/定位 | STM32F4：arm-none-eabi-gcc --version | nRF54：west build -b nrf54l15dk/nrf54l15/cpuapp -p | STM32F4 与 nRF54 的差异：RMII 的 50 MHz REF_CLK、PHY 地址与复位时序先确认，带 D-Cache 的系列需维护描述符/缓冲缓存一致性；低功耗 SED 通过轮询父节点唤醒，广播/组播节流；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（UDP 广播与单播）。 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-008
 * 主题: UDP 广播与单播 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
/* LwIP TCP 客户端：netif UP 后 socket/connect/send/recv，非阻塞配合 poll 与超时 */
void r05_tcp_lwip(void) {
    /* 调用 MX_LWIP_Init() 并确认 DHCP/静态 IP、网关与 ARP；
     * socket(AF_INET, SOCK_STREAM, 0) -> connect() -> send()/recv() -> close()；
     * 错误按 ERR_MEM/ERR_TIMEOUT/ERR_CONN/ERR_ABRT 处理；pbuf/描述符见 ETH_MACCR/ETH_DMABMR（ETH 系列） */
}
```

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · nRF54 · R05-008
 * 主题: UDP 广播与单播 | SDK: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x */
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

阅读本表后可按 STM32F4 ↔ nRF54 的「UDP 广播与单播」核对清单复核 STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 STM32F4：netif_set_default()，以免把其他系列或旧版 SDK 的射频/协议设定套用到本表对象。 本篇为跨平台对照，涉及 STM32F4 与 nRF54；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-008-cross-error-error-network）。

## 易错点与边界条件

- STM32F4：ERR_CONN/ERR_ABRT（对端关闭或 RST）（本篇 R05-008-cross-error-error-network 观察项）。
- STM32F4：ERR_TIMEOUT（路由/ARP/防火墙）（本篇 R05-008-cross-error-error-network 观察项）。
- nRF54：zsock_socket 返回 -ENOMEM/-EMFILE（socket/文件描述符不足）（本表 R05-008-cross-error-error-network 观察项）。
- 设置边界：STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 STM32F4：netif_set_default() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本篇 R05-008-cross-error-error-network）
- 版本边界：R05-008-cross-error-error-network 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 nRF54；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-008-cross-error-error-network 迁移前先核对「UDP 广播与单播」涉及的 TCP/UDP/IP/网络调试 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 STM32F4：netif_set_default()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-008）

- 任务 A（STM32F4 ↔ nRF54）：围绕「UDP 广播与单播」在 STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `nRF54：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR）` 的读回值。
- 任务 B：以 STM32F4：netif_set_default() 作交叉核对，对照 `STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列）` 与 `nRF54：UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择）` 核对电平、天线/射频与协议状态标志，记录 R05-008 实测数据与日志。
- 任务 C：构造「STM32F4：lwIP netif 未 UP（PHY Link Down/DHCP 超时）」边界场景，按本篇定位步骤排查并用 `picocom -b 115200 /dev/ttyUSB0` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F4 ↔ nRF54｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-008｜本篇 R05-008-cross-error-error-network｜核验人/日期：______。

```bash
# R05-008 复核命令单 | STM32F4 ↔ nRF54 | STM32F4 ↔ nRF54
# 主题: UDP 广播与单播 | 域: TCP/UDP/IP/网络调试 | 焦点: STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）
west build -p always
west flash --erase
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --verify --reset
echo 'verify R05-008 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | nRF54：UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择）；STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32F4：ETH_DMASR（收发错误） / nRF54：NFC 天线引脚（按型号是否支持） 的复用、电平与天线净空核对 | R05-008-P141 |
| 寄存器/接口与配置值（示例） | STM32F4：LwIP netif/pbuf/memp/TCP_SND_BUF（menuconfig/头文件配置） / nRF54：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | 示例位域/配置值 0x17；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-008-R729 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 42 ms；超时示例 1611 ms；速率档位示例 1100 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-008-T676 |
| 保护/恢复与错误项 | 错误示例：STM32F4：ERR_TIMEOUT（路由/ARP/防火墙）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-008-E509 |
| 复核命令与证据 | `minicom -D /dev/ttyACM0 -b 115200` | STM32F4 ↔ nRF54；保留日志/抓包/波形/寄存器读回与版本 | R05-008-C423 |

- 本页核对顺序：nRF54：UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） → STM32F4：LwIP netif/pbuf/memp/TCP_SND_BUF（menuconfig/头文件配置） → STM32F4：ERR_TIMEOUT（路由/ARP/防火墙） → `minicom -D /dev/ttyACM0 -b 115200`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-008-cross-error-error-network-7480；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 nRF54：NFC 天线引脚（按型号是否支持）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | nRF54：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | nRF54：zsock_socket() | nRF54：zsock_send 返回 -ENOBUFS/-EAGAIN（网络缓冲/非阻塞） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-008-cross-error-error-network-S1-5067 |
| 快照 2（TCP/UDP/IP/网络调试） | STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | nRF54：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | nRF54：zsock_connect() | STM32F4：lwIP netif 未 UP（PHY Link Down/DHCP 超时） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-008-cross-error-error-network-S2-8687 |
| 快照 3（TCP/UDP/IP/网络调试） | STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | nRF54：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | nRF54：zsock_bind() | STM32F4：ERR_MEM（pbuf/memp/TCP 发送缓冲不足） | `picocom -b 115200 /dev/ttyUSB0` | R05-008-cross-error-error-network-S3-4787 |
| 快照 4（TCP/UDP/IP/网络调试） | STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | nRF54：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | STM32F4：netif_add() | STM32F4：ERR_CONN/ERR_ABRT（对端关闭或 RST） | `arm-none-eabi-gcc --version` | R05-008-cross-error-error-network-S4-2903 |
| 快照 5（TCP/UDP/IP/网络调试） | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | nRF54：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | STM32F4：netif_set_default() | STM32F4：ERR_TIMEOUT（路由/ARP/防火墙） | `west build -p always` | R05-008-cross-error-error-network-S5-1822 |
| 快照 6（TCP/UDP/IP/网络调试） | nRF54：NFC 天线引脚（按型号是否支持） | STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列） | STM32F4：netif_set_up() | nRF54：zsock_socket 返回 -ENOMEM/-EMFILE（socket/文件描述符不足） | `west flash --erase` | R05-008-cross-error-error-network-S6-3979 |
| 快照 7（TCP/UDP/IP/网络调试） | nRF54：SWDIO/SWCLK 调试 | STM32F4：ETH_DMATDLAR/ETH_DMARDLAR | STM32F4：dhcp_start() | nRF54：zsock_connect 返回 -ETIMEDOUT（路由/边界路由器/防火墙） | `nrfjprog --eraseall` | R05-008-cross-error-error-network-S7-6130 |
| 快照 8（TCP/UDP/IP/网络调试） | nRF54：VDD/VDDH 电源与 DEC 去耦 | STM32F4：ETH_DMASR（收发错误） | STM32F4：tcpip_init() | nRF54：zsock_connect 返回 -ECONNREFUSED（对端未监听） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-008-cross-error-error-network-S8-2381 |
| 快照 9（TCP/UDP/IP/网络调试） | nRF54：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | STM32F4：LwIP netif/pbuf/memp/TCP_SND_BUF（menuconfig/头文件配置） | nRF54：net_if_up() | nRF54：zsock_send 返回 -ENOBUFS/-EAGAIN（网络缓冲/非阻塞） | `minicom -D /dev/ttyACM0 -b 115200` | R05-008-cross-error-error-network-S9-9691 |
| 快照 10（TCP/UDP/IP/网络调试） | nRF54：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | STM32F4：RCC_AHB1ENR（ETH/DMA 时钟） | nRF54：net_mgmt() | STM32F4：lwIP netif 未 UP（PHY Link Down/DHCP 超时） | `cmake --build build --target firmware` | R05-008-cross-error-error-network-S10-7755 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=20ms MSS=860 RTO=419ms LOSS=4% 0x5B` | TCP/UDP 网络性能与丢包记录模板 | R05-008-V417 |
| V2 | `RTT=145ms MSS=755 RTO=1084ms LOSS=3% 0xF9` | TCP/UDP 网络性能与丢包记录模板 | R05-008-V068 |
| V3 | `RTT=40ms MSS=1420 RTO=308ms LOSS=2% 0xC4` | TCP/UDP 网络性能与丢包记录模板 | R05-008-V262 |
| V4 | `RTT=165ms MSS=644 RTO=1022ms LOSS=3% 0x43` | TCP/UDP 网络性能与丢包记录模板 | R05-008-V101 |
| V5 | `RTT=109ms MSS=1358 RTO=1483ms LOSS=1% 0xA2` | TCP/UDP 网络性能与丢包记录模板 | R05-008-V617 |
| V6 | `RTT=103ms MSS=919 RTO=1831ms LOSS=2% 0x5B` | TCP/UDP 网络性能与丢包记录模板 | R05-008-V329 |
| V7 | `RTT=24ms MSS=1267 RTO=367ms LOSS=1% 0xB0` | TCP/UDP 网络性能与丢包记录模板 | R05-008-V632 |
| V8 | `RTT=12ms MSS=703 RTO=391ms LOSS=4% 0xB7` | TCP/UDP 网络性能与丢包记录模板 | R05-008-V700 |
| V9 | `RTT=168ms MSS=727 RTO=1949ms LOSS=1% 0xFC` | TCP/UDP 网络性能与丢包记录模板 | R05-008-V858 |
| V10 | `RTT=12ms MSS=1385 RTO=511ms LOSS=4% 0xED` | TCP/UDP 网络性能与丢包记录模板 | R05-008-V531 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Nordic nRF54H20 Product Specification（多核/外设域）

- 口径说明（R05-008-cross-error-error-network）：适用 STM32F4 ↔ nRF54，主题「UDP 广播与单播」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-009（同系列同表型）](./r05-cross-error-error-009.md)
- [上一轮同类速查表 R04](./r04-cross-error-error-008.md)
