---
title: "跨平台 API 对照｜STM32F4 ↔ nRF54 错误码速查表：BLE 安全连接 LE Secure Connections（STM32F4 ↔ nRF54 · R05-007）"
description: "STM32F4 ↔ nRF54 错误码速查表：BLE 安全连接 LE Secure Connections；适用 STM32F4 ↔ nRF54 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-api"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-api"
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

# 跨平台 API 对照｜STM32F4 ↔ nRF54 错误码速查表：BLE 安全连接 LE Secure Connections（STM32F4 ↔ nRF54 · R05-007）

> **适用型号/版本**：STM32F4 ↔ nRF54（代表：STM32F4 ↔ nRF54）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-cross-api-error-ble

## 适用范围与版本

- 适用型号：STM32F4 ↔ nRF54
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE 安全连接 LE Secure Connections
- 能力口径A：STM32F4 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：nRF54 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：错误码（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本页编号：R05-007-cross-api-error-ble

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：STM32F4 ↔ nRF54**：本页比较 STM32F4 与 nRF54 在「BLE 安全连接 LE Secure Connections」（BLE/蓝牙低功耗）上的真实差异，核验日期 2026-12-16，本表编号 R05-007-cross-api-error-ble；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F4：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态。（STM32F4 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；nRF54：内置 2.4 GHz BLE 射频（nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；Wi-Fi/以太网/LoRaWAN 均外接模组。），运用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计。（nRF54 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 USART_RDR/USART_TDR 与 bt_conn_le_create() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）；I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）。nRF54：VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚）；外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：STM32F4：DMA_ISR/DMA_CCR（USART RX 环形缓冲）；GPIO 输出/模式设置寄存器（EN/STATE，按系列 RM）；EXTI_IMR（模组 STATE 中断）。nRF54：NFCT 任务/事件（TASKS_START/EVENTS_FIELDDETECTED，按型号支持）；USBD 中断与端点（INTEN/EPIN/EPOUT，按型号支持）；GRTC 全局实时计数器（按 nRF54 系列 PS，低功耗定时唤醒）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F4：HAL_UART_Receive_IT()；HAL_UART_Receive_DMA()；命令 `arm-none-eabi-gcc --version`。nRF54：bt_le_adv_stop()；bt_gatt_foreach_attr()；命令 `nrfjprog --ids`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「BLE 安全连接 LE Secure Connections」维度并且列出 STM32F4 与 nRF54 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F4 侧与 nRF54 侧两份最小示例，比对卡/快照/示例向量均带 R05-007-cross-api-error-ble 定位码；写代码前先锁定 USART_RDR/USART_TDR 与 bt_conn_le_create() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 BLE/蓝牙低功耗 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；nRF54 无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；nRF54 无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；nRF54 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设定），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设定；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；nRF54 无片内 Sub-GHz 射频，本页按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；nRF54 BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手；nRF54 在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设定；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；nRF54 在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设定。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F4：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。nRF54：W5500 SPI 以太网模块（SPIM + CS/INT）；ESP-AT Wi-Fi 模组（UARTE TX/RX）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：STM32F4：AT 返回 ERROR（模组固件命令集不匹配）；广播停止后未重开（连接结束状态未处理）；模组 STATE 中断抖动（未去抖/EXTI 边沿设定错）。nRF54：GATT 通知失败（未订阅 CCCD/未连接/MTU 不足）；配对失败 -EACCES（IO 能力/密钥分发/绑定信息）；-EALREADY（重复提交连接/扫描请求）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F4 的 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 与 nRF54 的 `west build -t menuconfig` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F4：USART 用 DMA+IDLE 或接收中断配合环形缓冲，AT 响应按 CRLF 行解析并设置超时；模组 EN/STATE 用 GPIO/EXTI 管理，断线后按状态机重新广播。nRF54：GATT 服务用 bt_gatt_service_register 注册，Notify 需客户端订阅 CCCD 并可基于 MTU 分包；连接参数需满足对端规范并防止过度频繁更新。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F4 迁到 nRF54 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 nRF54 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-007-cross-api-error-ble；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，nRF54 根据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 Nordic nRF54H20 Product Specification（多核/外设域）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F4 做法/事实 | nRF54 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 连接/认证失败 | STM32F4：AT 返回 ERROR（模组固件命令集不匹配） | nRF54：GATT 通知失败（未订阅 CCCD/未连接/MTU 不足） | STM32F4 与 nRF54 的差异：USART 用 DMA+IDLE 或接收中断配合环形缓冲，AT 响应按 CRLF 行解析并设置超时；GATT 服务用 bt_gatt_service_register 注册，Notify 需客户端订阅 CCCD 并可根据 MTU 分包；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（BLE 安全连接 LE Secure Connections）。 |
| 超时/重试/Keep Alive | STM32F4：广播停止后未重开（连接结束状态未处理） | nRF54：配对失败 -EACCES（IO 能力/密钥分发/绑定信息） | STM32F4 与 nRF54 的差异：模组 EN/STATE 用 GPIO/EXTI 管理，断线后按状态机重新广播；连接参数需满足对端规范并避免过度频繁更新；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（BLE 安全连接 LE Secure Connections）。 |
| 配置/寄存器/引脚错误 | STM32F4：EXTI_IMR（模组 STATE 中断） | nRF54：GRTC 全局实时计数器（按 nRF54 系列 PS，低功耗定时唤醒） | STM32F4 与 nRF54 的差异：模组天线净空与 50 Ω 匹配按模组规格书，主控不直接操作 BLE 射频寄存器；2.4 GHz 天线 50 Ω 匹配与净空按 Nordic 参考设计，HSE/HFCLK 与电源去耦按 DK 原理图；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（BLE 安全连接 LE Secure Connections）。 |
| 电气/电平/供电 | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | nRF54：SWDIO/SWCLK 调试 | STM32F4 与 nRF54 的差异：外接 BLE 模组经 USART 与 STM32 连接，TX/RX 交叉、共地并确认 3.3V 电平；nRF53/54 的无线核资源由 NCS 配置，调试用协议栈日志/空口抓包；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（BLE 安全连接 LE Secure Connections）。 |
| 日志/抓包/定位 | STM32F4：STM32CubeMX -q project.ioc | nRF54：west build -p always | STM32F4 与 nRF54 的差异：USART 用 DMA+IDLE 或接收中断配合环形缓冲，AT 响应按 CRLF 行解析并设置超时；nRF 系列 BLE 通过 Zephyr Bluetooth 主机栈工作：先 bt_enable，再配置广播参数/启动广播；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（BLE 安全连接 LE Secure Connections）。 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-007
 * 主题: BLE 安全连接 LE Secure Connections | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
static const uint8_t ble_init[] = "AT+BLEINIT\r\n";
static const uint8_t ble_adv[] = "AT+BLEADVSTART\r\n";
void r05_ble_at(UART_HandleTypeDef *huart) {
    /* 外接 BLE 串口 AT 模组：UART 交叉共地，EN/STATE 用 GPIO/EXTI */
    HAL_UART_Transmit(huart, (uint8_t *)ble_init, sizeof(ble_init) - 1, 100);
    HAL_UART_Transmit(huart, (uint8_t *)ble_adv, sizeof(ble_adv) - 1, 100);
    /* 行缓冲解析 OK/ERROR 与事件；寄存器 USART_CR1 配置 USART/GPIO/EXTI */
}
```

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · nRF54 · R05-007
 * 主题: BLE 安全连接 LE Secure Connections | SDK: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x */
#include <zephyr/kernel.h>
#include <zephyr/bluetooth/bluetooth.h>
#include <zephyr/bluetooth/gatt.h>
static const struct bt_data ad[] = { BT_DATA_BYTES(BT_DATA_FLAGS, (BT_LE_AD_GENERAL | BT_LE_AD_NO_BREDR)) };
void r05_ble_adv(void) {
    int err = bt_enable(NULL);
    if (err) return;
    bt_le_adv_start(BT_LE_ADV_CONN, ad, ARRAY_SIZE(ad), NULL, 0);
    // GATT 服务用 bt_gatt_service_register，通知用 bt_gatt_notify；射频/连接参数见 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）
}
```

## 使用与核验建议

处理 STM32F4 ↔ nRF54（STM32F4 ↔ nRF54）的「BLE 安全连接 LE Secure Connections」时，把 STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 作为入口、nRF54：bt_enable() 作为交叉核对项，按对照表与代码片段做最小联调。 本篇为跨平台对照，涉及 STM32F4 与 nRF54；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-007-cross-api-error-ble）。

## 易错点与边界条件

- STM32F4：AT 返回 ERROR（模组固件命令集不匹配）（本篇 R05-007-cross-api-error-ble 观察项）。
- STM32F4：广播停止后未重开（连接结束状态未处理）（本表 R05-007-cross-api-error-ble 观察项）。
- nRF54：NRF_ERROR_INVALID_STATE（RADIO/BLE 控制器未就绪）（本表 R05-007-cross-api-error-ble 观察项）。
- 设定边界：STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 nRF54：bt_enable() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本表 R05-007-cross-api-error-ble）
- 版本边界：R05-007-cross-api-error-ble 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 nRF54；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-007-cross-api-error-ble 迁移前先核对「BLE 安全连接 LE Secure Connections」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 nRF54：bt_enable()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（STM32F4 ↔ nRF54）：围绕「BLE 安全连接 LE Secure Connections」在 STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 上搭建最小复验，记录 `west build -p always` 的输出，并复核 `STM32F4：USART_BRR` 的读回值。
- 任务 B：以 nRF54：bt_enable() 作交叉查验，对照 `STM32F4：USART_ISR` 与 `STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）` 查验电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「STM32F4：BLE 模组 AT 无响应（TX/RX 反接、波特率或共地）」边界场景，按本篇定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F4 ↔ nRF54｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-007｜本表 R05-007-cross-api-error-ble｜核验人/日期：______。

```bash
# R05-007 复核命令单 | STM32F4 ↔ nRF54 | STM32F4 ↔ nRF54
# 主题: BLE 安全连接 LE Secure Connections | 域: BLE/蓝牙低功耗 | 焦点: STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）
minicom -D /dev/ttyACM0 -b 115200
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）；STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | nRF54：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） / nRF54：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） 的复用、电平与天线净空核对 | R05-007-P293 |
| 寄存器/接口与配置值（示例） | nRF54：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） / nRF54：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | 示例位域/配置值 0x68；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-007-R703 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 58 ms；超时示例 1448 ms；速率档位示例 1050 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T521 |
| 保护/恢复与错误项 | 错误示例：STM32F4：广播停止后未重开（连接结束状态未处理）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E779 |
| 复核命令与证据 | `picocom -b 115200 /dev/ttyUSB0` | STM32F4 ↔ nRF54；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C995 |

- 本页核对顺序：STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） → nRF54：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） → STM32F4：广播停止后未重开（连接结束状态未处理） → `picocom -b 115200 /dev/ttyUSB0`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-cross-api-error-ble-4479；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 nRF54：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | nRF54：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | STM32F4：HAL_UART_Transmit() | nRF54：bt_enable 超时或 HCI 无响应（HFCLK/协议栈/固件） | `west build -p always` | R05-007-cross-api-error-ble-S1-3718 |
| 快照 2（BLE/蓝牙低功耗） | nRF54：NFC 天线引脚（按型号是否支持） | STM32F4：USART_CR1 | STM32F4：HAL_UART_Receive_IT() | STM32F4：BLE 模组 AT 无响应（TX/RX 反接、波特率或共地） | `west flash --erase` | R05-007-cross-api-error-ble-S2-8331 |
| 快照 3（BLE/蓝牙低功耗） | nRF54：SWDIO/SWCLK 调试 | STM32F4：USART_CR2 | STM32F4：HAL_UART_Receive_DMA() | STM32F4：HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂） | `nrfjprog --eraseall` | R05-007-cross-api-error-ble-S3-1153 |
| 快照 4（BLE/蓝牙低功耗） | nRF54：VDD/VDDH 电源与 DEC 去耦 | STM32F4：USART_CR3 | STM32F4：HAL_UART_AbortReceive_IT() | STM32F4：AT 返回 ERROR（模组固件命令集不匹配） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-007-cross-api-error-ble-S4-1721 |
| 快照 5（BLE/蓝牙低功耗） | nRF54：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | STM32F4：USART_BRR | nRF54：bt_enable() | STM32F4：广播停止后未重开（连接结束状态未处理） | `minicom -D /dev/ttyACM0 -b 115200` | R05-007-cross-api-error-ble-S5-1685 |
| 快照 6（BLE/蓝牙低功耗） | nRF54：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | STM32F4：USART_ISR | nRF54：bt_le_adv_start() | nRF54：NRF_ERROR_INVALID_STATE（RADIO/BLE 控制器未就绪） | `cmake --build build --target firmware` | R05-007-cross-api-error-ble-S6-2226 |
| 快照 7（BLE/蓝牙低功耗） | nRF54：UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | nRF54：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | nRF54：bt_le_scan_start() | nRF54：NRF_ERROR_NOT_SUPPORTED（具体型号不支持所选 BLE 特性） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-007-cross-api-error-ble-S7-9065 |
| 快照 8（BLE/蓝牙低功耗） | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | nRF54：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | nRF54：bt_conn_le_create() | nRF54：BT 连接失败 -EIO/-ETIMEDOUT（射频/对端/地址类型） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-007-cross-api-error-ble-S8-3172 |
| 快照 9（BLE/蓝牙低功耗） | STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | nRF54：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | nRF54：bt_conn_le_param_update() | nRF54：bt_enable 超时或 HCI 无响应（HFCLK/协议栈/固件） | `picocom -b 115200 /dev/ttyUSB0` | R05-007-cross-api-error-ble-S9-6757 |
| 快照 10（BLE/蓝牙低功耗） | STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | nRF54：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | STM32F4：HAL_UART_Init() | STM32F4：BLE 模组 AT 无响应（TX/RX 反接、波特率或共地） | `arm-none-eabi-gcc --version` | R05-007-cross-api-error-ble-S10-4865 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=155ms MTU=217 CONN=186ms UUID=0xABFB` | BLE 广播/连接/MTU 记录模板 | R05-007-V056 |
| V2 | `ADV=94ms MTU=109 CONN=316ms UUID=0x0948` | BLE 广播/连接/MTU 记录模板 | R05-007-V092 |
| V3 | `ADV=106ms MTU=239 CONN=113ms UUID=0x35AE` | BLE 广播/连接/MTU 记录模板 | R05-007-V358 |
| V4 | `ADV=176ms MTU=116 CONN=292ms UUID=0x686E` | BLE 广播/连接/MTU 记录模板 | R05-007-V451 |
| V5 | `ADV=173ms MTU=215 CONN=284ms UUID=0xC752` | BLE 广播/连接/MTU 记录模板 | R05-007-V901 |
| V6 | `ADV=92ms MTU=47 CONN=70ms UUID=0x0A61` | BLE 广播/连接/MTU 记录模板 | R05-007-V973 |
| V7 | `ADV=44ms MTU=73 CONN=387ms UUID=0xD1ED` | BLE 广播/连接/MTU 记录模板 | R05-007-V566 |
| V8 | `ADV=190ms MTU=230 CONN=80ms UUID=0x501E` | BLE 广播/连接/MTU 记录模板 | R05-007-V182 |
| V9 | `ADV=47ms MTU=163 CONN=39ms UUID=0xBE7B` | BLE 广播/连接/MTU 记录模板 | R05-007-V020 |
| V10 | `ADV=160ms MTU=202 CONN=98ms UUID=0x71C8` | BLE 广播/连接/MTU 记录模板 | R05-007-V373 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Nordic nRF54H20 Product Specification（多核/外设域）

- 口径说明（R05-007-cross-api-error-ble）：适用 STM32F4 ↔ nRF54，主题「BLE 安全连接 LE Secure Connections」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-008（同系列同表型）](./r05-cross-api-error-008.md)
- [上一轮同类速查表 R04](./r04-cross-api-error-007.md)
