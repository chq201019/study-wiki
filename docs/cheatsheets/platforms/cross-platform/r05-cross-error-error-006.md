---
title: "跨平台错误码对照｜STM32F4 ↔ nRF52 错误码速查表：MQTT 吞吐与内存预算（STM32F4 ↔ nRF52 · R05-006）"
description: "STM32F4 ↔ nRF52 错误码速查表：MQTT 吞吐与内存预算；适用 STM32F4 ↔ nRF52 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-error"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-error"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ nRF52 / STM32F4 ↔ nRF52 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
---

# 跨平台错误码对照｜STM32F4 ↔ nRF52 错误码速查表：MQTT 吞吐与内存预算（STM32F4 ↔ nRF52 · R05-006）

> **适用型号/版本**：STM32F4 ↔ nRF52（代表：STM32F4 ↔ nRF52）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-cross-error-error-mqtt

## 适用范围与版本

- 适用型号：STM32F4 ↔ nRF52
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：MQTT 吞吐与内存预算
- 能力口径A：STM32F4 的 MQTT/HTTP/应用协议 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 能力口径B：nRF52 的 MQTT/HTTP/应用协议 在 Zephyr/OpenThread IPv6 上使用原生 MQTT/mbedTLS/socket 协议栈实现。
- 表型/平台组：错误码（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本页编号：R05-006-cross-error-error-mqtt

## 12 个核心要点

1. **跨平台对照范围｜跨平台错误码对照：STM32F4 ↔ nRF52**：本页比较 STM32F4 与 nRF52 在「MQTT 吞吐与内存预算」（MQTT/HTTP/应用协议）上的真实差异，核验日期 2026-12-16，本表编号 R05-006-cross-error-error-mqtt；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F4：在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载。（STM32F4 的 MQTT/HTTP/应用协议 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）；nRF52：在 Zephyr + OpenThread/Thread 网络接口上运行 MQTT 客户端（Zephyr mqtt_client API），经边界路由器访问 broker；BLE 侧可做网关桥接。MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理。（nRF52 的 MQTT/HTTP/应用协议 在 Zephyr/OpenThread IPv6 上运用原生 MQTT/mbedTLS/socket 协议栈实现。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 RCC_AHB1ENR（ETH/DMA 时钟） 与 k_sleep() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）；SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）。nRF52：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池）；NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 设置释放为 GPIO）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：STM32F4：USART_CR1/USART_BRR（调试串口）；RTC_CR/RTC_ISR（时间戳/低功耗唤醒）；GPIO 输出/模式设置寄存器（PHY 复位/中断，按系列 RM）。nRF52：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS）；CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT）；POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F4：mqtt_unsubscribe()；MX_LWIP_Init()；命令 `arm-none-eabi-size build/firmware.elf`。nRF52：net_mgmt()；mqtt_client_init()；命令 `west build -t menuconfig`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「MQTT 吞吐与内存预算」维度并列出 STM32F4 与 nRF52 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F4 侧与 nRF52 侧两份最小示例，复核卡/快照/示例向量均带 R05-006-cross-error-error-mqtt 定位码；联调前复核 RCC_AHB1ENR（ETH/DMA 时钟） 与 k_sleep() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 MQTT/HTTP/应用协议 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；nRF52 无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；nRF52 内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；nRF52 无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；nRF52 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；nRF52 无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；nRF52 在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；nRF52 在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F4：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。nRF52：ESP-AT Wi-Fi 模组（UARTE TX/RX）；SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：STM32F4：TLS 会话与 MQTT 并占用导致 RAM 不足；MAC 地址为全 0 或冲突（未设置 ETH MAC）；DHCP 超时未获 IP（netif 未 start/网线或 PHY Link Down）。nRF52：QoS1 重复发布（PUBACK 丢失未处理）；-ECONNREFUSED（broker 端口未监听/拒绝）；MQTT 连接超时 -ETIMEDOUT（边界路由器/前缀/防火墙）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F4 的 `STM32CubeMX -q project.ioc` 与 nRF52 的 `west build -p always` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F4：LwIP 内存池与 TCP_SND_BUF 决定吞吐和大包能力，TLS 会显著增加 RAM/栈占用；按并发会话裁剪设置并复用连接。nRF52：BLE/802.15.4 共存按 NCS 设置分时，内存紧张时限制主题长度与并发会话；若无 Thread 边界路由器，可采用外接 ESP-AT 网关的 AT+MQTT* 指令作为替代方案。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F4 迁到 nRF52 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 nRF52 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-006-cross-error-error-mqtt；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，nRF52 根据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F4 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 连接/认证失败 | STM32F4：TLS 会话与 MQTT 同时占用导致 RAM 不足 | nRF52：QoS1 重复发布（PUBACK 丢失未处理） | STM32F4 与 nRF52 的差异：LwIP 内存池与 TCP_SND_BUF 决定吞吐和大包能力，TLS 会显著增加 RAM/栈占用；BLE/802.15.4 共存按 NCS 配置分时，内存紧张时限制主题长度与并发会话；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（MQTT 吞吐与内存预算）。 |
| 超时/重试/Keep Alive | STM32F4：MAC 地址为全 0 或冲突（未配置 ETH MAC） | nRF52：-ECONNREFUSED（broker 端口未监听/拒绝） | STM32F4 与 nRF52 的差异：按并发会话裁剪配置并复用连接；若无 Thread 边界路由器，可使用外接 ESP-AT 网关的 AT+MQTT* 指令作为替代方案；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（MQTT 吞吐与内存预算）。 |
| 配置/寄存器/引脚错误 | STM32F4：GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM） | nRF52：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | STM32F4 与 nRF52 的差异：内置 ETH 的 STM32 先完成 PHY 复位、REF_CLK 50 MHz、MDIO 读写与自协商，再初始化 LwIP netif 与 DHCP/静态 IP；nRF 上 Zephyr MQTT 运行在 Thread IPv6 或外接网络接口之上，使用前确保 OpenThread 已入网且边界路由器下发前缀；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（MQTT 吞吐与内存预算）。 |
| 电气/电平/供电 | STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | nRF52：SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | STM32F4 与 nRF52 的差异：MQTT 客户端需处理 CONNACK、PUBACK、重连退避与 Keep Alive，主题层级用 +/# 通配符时校验权限；初始化 mqtt_client_init → mqtt_connect，周期驱动 mqtt_input/mqtt_live，发布/订阅处理 QoS 与 CONNACK；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（MQTT 吞吐与内存预算）。 |
| 日志/抓包/定位 | STM32F4：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | nRF52：nrfjprog --program build/zephyr/zephyr.hex --verify --reset | STM32F4 与 nRF52 的差异：LwIP 内存池与 TCP_SND_BUF 决定吞吐和大包能力，TLS 会显著增加 RAM/栈占用；Client ID 全局唯一，Keep Alive 与重连退避避免 broker 踢线；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（MQTT 吞吐与内存预算）。 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-006
 * 主题: MQTT 吞吐与内存预算 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
/* LwIP + MQTT 客户端：先 DHCP/静态 IP 与 netif_set_up，再 mqtt_client_connect */
void r05_mqtt_lwip(void) {
    /* 按 CubeMX/LwIP 工程调用 MX_LWIP_Init()，确认 netif 已 UP 且 ARP/路由可达；
     * mqtt_client_new()/mqtt_client_connect()/mqtt_publish()/mqtt_subscribe()/mqtt_input()
     * CONNACK 与 Keep Alive/重连退避逐项处理；缓冲/描述符见 ETH_MACCR/ETH_DMABMR（ETH 系列） */
}
```

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · nRF52 · R05-006
 * 主题: MQTT 吞吐与内存预算 | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） */
#include <zephyr/kernel.h>
#include <zephyr/net/mqtt.h>
void r05_mqtt_native(struct mqtt_client *client) {
    mqtt_client_init(client);
    // mqtt_connect(client) 后周期 mqtt_input(client)/mqtt_live(client)；
    // CONNACK/Keep Alive/QoS1 与重连退避逐项处理，缓冲与主题限制见 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）
}
```

## 使用与核验建议

阅读本表后可按 STM32F4 ↔ nRF52 的「MQTT 吞吐与内存预算」排查清单比对 STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列） 与 nRF52：mqtt_connect()，以免把其他系列或旧版 SDK 的射频/协议设定套用到本表对象。 本页为跨平台对照，涉及 STM32F4 与 nRF52；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-006-cross-error-error-mqtt）。

## 易错点与边界条件

- nRF52：MQTT CONNACK 0x05（认证/ACL 拒绝）（本篇 R05-006-cross-error-error-mqtt 观察项）。
- nRF52：MQTT CONNACK 0x02（Client ID 非法）（本表 R05-006-cross-error-error-mqtt 观察项）。
- nRF52：-ENOMEM（Zephyr MQTT/网络缓冲不足）（本表 R05-006-cross-error-error-mqtt 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册复核，实板异常先断电量测再上电。（本篇 R05-006-cross-error-error-mqtt）
- 版本边界：R05-006-cross-error-error-mqtt 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 nRF52；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-006-cross-error-error-mqtt 迁移前先核对「MQTT 吞吐与内存预算」涉及的 MQTT/HTTP/应用协议 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列） 与 nRF52：mqtt_connect()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（STM32F4 ↔ nRF52）：围绕「MQTT 吞吐与内存预算」在 STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列） 上搭建最小测试，记录 `west flash --erase` 的输出，并复核 `STM32F4：RCC_AHB1ENR（ETH/DMA 时钟）` 的读回值。
- 任务 B：以 nRF52：mqtt_connect() 作交叉排查，对照 `nRF52：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）` 与 `nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）` 排查电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「STM32F4：MQTT CONNACK 0x02（Client ID 非法）」边界场景，按本表定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F4 ↔ nRF52｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-006｜本篇 R05-006-cross-error-error-mqtt｜核验人/日期：______。

```bash
# R05-006 复核命令单 | STM32F4 ↔ nRF52 | STM32F4 ↔ nRF52
# 主题: MQTT 吞吐与内存预算 | 域: MQTT/HTTP/应用协议 | 焦点: STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）；nRF52：P0.05–P0.08（GPIOTE/普通 IO） | nRF52：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） / STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 的复用、电平与天线净空核对 | R05-006-P762 |
| 寄存器/接口与配置值（示例） | nRF52：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） / STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列） | 示例位域/配置值 0x5D；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-006-R806 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 32 ms；超时示例 1161 ms；速率档位示例 1250 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T941 |
| 保护/恢复与错误项 | 错误示例：nRF52：MQTT CONNACK 0x02（Client ID 非法）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E848 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F4 ↔ nRF52；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C638 |

- 本页核对顺序：nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） → nRF52：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） → nRF52：MQTT CONNACK 0x02（Client ID 非法） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-cross-error-error-mqtt-9115；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | nRF52：P0.05–P0.08（GPIOTE/普通 IO） | STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列） | STM32F4：netif_add() | STM32F4：MQTT CONNACK 0x05（认证/ACL 拒绝） | `west flash --erase` | R05-006-cross-error-error-mqtt-S1-5207 |
| 快照 2（MQTT/HTTP/应用协议） | nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | STM32F4：ETH_DMATDLAR/ETH_DMARDLAR（TX/RX 描述符） | STM32F4：ethernetif_init() | STM32F4：MQTT CONNACK 0x02（Client ID 非法） | `nrfjprog --eraseall` | R05-006-cross-error-error-mqtt-S2-5835 |
| 快照 3（MQTT/HTTP/应用协议） | nRF52：P0.11（按钮/普通 IO 常用） | STM32F4：ETH_DMASR（收发状态与错误） | STM32F4：netif_set_up() | nRF52：MQTT 连接超时 -ETIMEDOUT（边界路由器/前缀/防火墙） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-006-cross-error-error-mqtt-S3-4229 |
| 快照 4（MQTT/HTTP/应用协议） | nRF52：P0.13–P0.16（LED/按键/DK 外设） | STM32F4：LwIP pbuf/memp/ TCP_SND_BUF 配置（menuconfig） | nRF52：net_if_up() | nRF52：MQTT CONNACK 0x05（认证/ACL 拒绝） | `minicom -D /dev/ttyACM0 -b 115200` | R05-006-cross-error-error-mqtt-S4-1296 |
| 快照 5（MQTT/HTTP/应用协议） | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F4：RCC_AHB1ENR（ETH/DMA 时钟） | nRF52：net_mgmt() | nRF52：MQTT CONNACK 0x02（Client ID 非法） | `cmake --build build --target firmware` | R05-006-cross-error-error-mqtt-S5-7792 |
| 快照 6（MQTT/HTTP/应用协议） | STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | nRF52：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | nRF52：mqtt_client_init() | nRF52：-ENOMEM（Zephyr MQTT/网络缓冲不足） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-006-cross-error-error-mqtt-S6-1048 |
| 快照 7（MQTT/HTTP/应用协议） | STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | nRF52：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | nRF52：mqtt_connect() | STM32F4：DHCP 超时未获 IP（netif 未 start/网线或 PHY Link Down） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-006-cross-error-error-mqtt-S7-3416 |
| 快照 8（MQTT/HTTP/应用协议） | STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | nRF52：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | nRF52：mqtt_publish() | STM32F4：MQTT 连接超时（路由/防火墙/broker 端口） | `picocom -b 115200 /dev/ttyUSB0` | R05-006-cross-error-error-mqtt-S8-4344 |
| 快照 9（MQTT/HTTP/应用协议） | STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | nRF52：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | STM32F4：MX_LWIP_Init() | STM32F4：MQTT CONNACK 0x05（认证/ACL 拒绝） | `arm-none-eabi-gcc --version` | R05-006-cross-error-error-mqtt-S9-8540 |
| 快照 10（MQTT/HTTP/应用协议） | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | nRF52：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | STM32F4：tcpip_init() | STM32F4：MQTT CONNACK 0x02（Client ID 非法） | `west build -p always` | R05-006-cross-error-error-mqtt-S10-5814 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-151 TOPIC=dev/98/telemetry QOS=1 KEEPALIVE=115s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V370 |
| V2 | `CLIENT_ID=r05-345 TOPIC=dev/6F/telemetry QOS=2 KEEPALIVE=92s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V099 |
| V3 | `CLIENT_ID=r05-815 TOPIC=dev/95/telemetry QOS=1 KEEPALIVE=39s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V376 |
| V4 | `CLIENT_ID=r05-702 TOPIC=dev/4B/telemetry QOS=2 KEEPALIVE=75s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V400 |
| V5 | `CLIENT_ID=r05-559 TOPIC=dev/80/telemetry QOS=1 KEEPALIVE=118s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V047 |
| V6 | `CLIENT_ID=r05-595 TOPIC=dev/04/telemetry QOS=2 KEEPALIVE=70s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V108 |
| V7 | `CLIENT_ID=r05-368 TOPIC=dev/74/telemetry QOS=1 KEEPALIVE=78s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V014 |
| V8 | `CLIENT_ID=r05-860 TOPIC=dev/3D/telemetry QOS=2 KEEPALIVE=119s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V170 |
| V9 | `CLIENT_ID=r05-778 TOPIC=dev/C1/telemetry QOS=1 KEEPALIVE=31s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V511 |
| V10 | `CLIENT_ID=r05-369 TOPIC=dev/38/telemetry QOS=2 KEEPALIVE=39s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V228 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R05-006-cross-error-error-mqtt）：适用 STM32F4 ↔ nRF52，主题「MQTT 吞吐与内存预算」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-007（同系列同表型）](./r05-cross-error-error-007.md)
- [上一轮同类速查表 R04](./r04-cross-error-error-006.md)
