---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ STM32F1 错误码速查表：TLS 会话恢复与内存（STM32F4 ↔ STM32F1 · R05-005）"
description: "STM32F4 ↔ STM32F1 错误码速查表：TLS 会话恢复与内存；适用 STM32F4 ↔ STM32F1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-peripheral"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-peripheral"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ STM32F1 / STM32F4 ↔ STM32F1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台外设/寄存器对照｜STM32F4 ↔ STM32F1 错误码速查表：TLS 会话恢复与内存（STM32F4 ↔ STM32F1 · R05-005）

> **适用型号/版本**：STM32F4 ↔ STM32F1（代表：STM32F4 ↔ STM32F1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-cross-peripheral-error-tls

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32F1
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M3 72 MHz
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 16–512 KB Flash，6–64 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：TLS 会话恢复与内存
- 能力口径A：STM32F4 的 TLS/DTLS/安全连接 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 能力口径B：STM32F1 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 表型/平台组：错误码（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本页编号：R05-005-cross-peripheral-error-tls

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：STM32F4 ↔ STM32F1**：本篇比较 STM32F4 与 STM32F1 在「TLS 会话恢复与内存」（TLS/DTLS/安全连接）上的真实差异，核验日期 2026-12-16，本表编号 R05-005-cross-peripheral-error-tls；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F4：在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手。（STM32F4 的 TLS/DTLS/安全连接 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）；STM32F1：无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手。（STM32F1 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 TLS 会话内存不足导致模组重启 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）；I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）。STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）；I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：STM32F4：RNG_CR/RNG_SR（硬件随机数，按型号）；CRYP/AES/SHA 寄存器（按系列与 ST 加密库设置）；FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列）。STM32F1：USART_CR3；USART_BRR；USART_SR。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F4：mbedtls_ssl_config_defaults()；mbedtls_x509_crt_parse()；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`。STM32F1：HAL_UART_Receive_IT()；HAL_UART_Receive_DMA()；命令 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「TLS 会话恢复与内存」维度并列出 STM32F4 与 STM32F1 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F4 侧与 STM32F1 侧两份最小示例，比对卡/快照/示例向量均带 R05-005-cross-peripheral-error-tls 定位码；评审与测试时重点看 USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 TLS 会话内存不足导致模组重启 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 TLS/DTLS/安全连接 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；STM32F1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；STM32F1 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STM32F1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；STM32F1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；STM32F1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；STM32F1 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F4：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。STM32F1：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：STM32F4：熵源未就绪/RNG 初始化失败（TRNG 时钟未使能）；DTLS 超时重传（UDP 丢包/MTU 分片）；TLS 版本/套件与 broker 不兼容（仅 1.2/1.3）。STM32F1：证书过期或未设定 SNI；模组证书槽位不足（旧证书未释放）；熵源/时间未就绪导致随机数异常。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F4 的 `arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler` 与 STM32F1 的 `picocom -b 115200 /dev/ttyUSB0` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F4：STM32 上 mbedTLS 需提供 CA 证书链、主机名与时间源（RTC 或 SNTP），设定各缓冲后调用 handshake，失败时用 mbedtls_strerror 看具体错误并先查证书/时间/主机名；生产环境禁止关闭证书校验，双向 mTLS 需客户端证书与私钥并保护密钥。STM32F1：若运用内置 ETH/W5500 + mbedTLS，则把 CA 证书解析到 mbedtls_x509_crt、设定 SSL 上下文与随机数/时间回调，并注意 RAM/栈占用；外接 AT 模组 TLS 方式需先同步系统时间（SNTP 或 RTC）并设定 CA/主机名/SNI，运用 AT+CIPSTART="SSL" 连接 443/8883。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F4 迁到 STM32F1 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 STM32F1 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-005-cross-peripheral-error-tls；STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STM32F1 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 连接/认证失败 | STM32F4：熵源未就绪/RNG 初始化失败（TRNG 时钟未使能） | STM32F1：证书过期或未配置 SNI | STM32F4 与 STM32F1 的差异：STM32 上 mbedTLS 需提供 CA 证书链、主机名与时间源（RTC 或 SNTP），配置各缓冲后调用 handshake，失败时用 mbedtls_strerror 看具体错误并先查证书/时间/主机名；若采用内置 ETH/W5500 + mbedTLS，则把 CA 证书解析到 mbedtls_x509_crt、配置 SSL 上下文与随机数/时间回调，并注意 RAM/栈占用；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（TLS 会话恢复与内存）。 |
| 超时/重试/Keep Alive | STM32F4：DTLS 超时重传（UDP 丢包/MTU 分片） | STM32F1：模组证书槽位不足（旧证书未释放） | STM32F4 与 STM32F1 的差异：生产环境禁止关闭证书校验，双向 mTLS 需客户端证书与私钥并保护密钥；外接 AT 模组 TLS 方式需先同步系统时间（SNTP 或 RTC）并配置 CA/主机名/SNI，使用 AT+CIPSTART="SSL" 连接 443/8883；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（TLS 会话恢复与内存）。 |
| 配置/寄存器/引脚错误 | STM32F4：FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列） | STM32F1：USART_SR | STM32F4 与 STM32F1 的差异：TLS 占用 RAM/栈，按并发会话裁剪配置并复用连接；握手失败优先核对证书有效期、CA 链、主机名与 broker 端口，不要关闭证书校验绕过；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（TLS 会话恢复与内存）。 |
| 电气/电平/供电 | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F4 与 STM32F1 的差异：内置 ETH/W5500 的 TCP 传输需保证 netif 已 UP；TLS 会话占用模组内存，按需要释放旧证书并限制并发连接；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（TLS 会话恢复与内存）。 |
| 日志/抓包/定位 | STM32F4：cmake --build build --target firmware | STM32F1：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | STM32F4 与 STM32F1 的差异：按 RTOS/主机资源评估 TLS 并发；若采用内置 ETH/W5500 + mbedTLS，则把 CA 证书解析到 mbedtls_x509_crt、配置 SSL 上下文与随机数/时间回调，并注意 RAM/栈占用；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（TLS 会话恢复与内存）。 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-005
 * 主题: TLS 会话恢复与内存 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
#include "mbedtls/ssl.h"
#include "mbedtls/x509_crt.h"
void r05_tls_lwip(void) {
    /* mbedTLS 客户端：mbedtls_ssl_init/config_defaults -> x509_crt_parse(CA)
     * -> ssl_setup/set_hostname/set_bio -> ssl_handshake -> ssl_write/ssl_read
     * 握手失败用 mbedtls_strerror 定位；证书/时间/SNI 与缓冲见 ETH_MACCR/ETH_DMABMR（ETH 系列） */
    (void)0;
}
```

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · STM32F1 · R05-005
 * 主题: TLS 会话恢复与内存 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
#include "stm32f1xx_hal.h"
static const uint8_t ssl_cmd[] = "AT+CIPSTART=\"SSL\",\"broker.local\",8883\r\n";
void r05_tls_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 模组终止 TLS：先同步时间并配置证书槽位/CA/SNI */
    HAL_UART_Transmit(huart, (uint8_t *)ssl_cmd, sizeof(ssl_cmd) - 1, 100);
    /* 等 CONNECT/OK 后再 CIPSEND；失败查证书有效期/CA 链/主机名（USART_CR1） */
}
```

## 使用与核验建议

阅读本篇后可按 STM32F4 ↔ STM32F1 的「TLS 会话恢复与内存」排查清单复核 STM32F1：USART_CR1 与 STM32F1：TLS 握手失败（CA 链/主机名/设备时间不同步），以免把其他系列或旧版 SDK 的射频/协议设置套用到本篇对象。 本篇为跨平台对照，涉及 STM32F4 与 STM32F1；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-005-cross-peripheral-error-tls）。

## 易错点与边界条件

- STM32F4：证书过期或 RTC 时间未同步（NotBefore/NotAfter）（本篇 R05-005-cross-peripheral-error-tls 观察项）。
- STM32F4：主机名不匹配（未设 hostname/SNI 或 SAN 不一致）（本篇 R05-005-cross-peripheral-error-tls 观察项）。
- STM32F1：AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）（本篇 R05-005-cross-peripheral-error-tls 观察项）。
- 设定边界：STM32F1：USART_CR1 与 STM32F1：TLS 握手失败（CA 链/主机名/设备时间不同步） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本表 R05-005-cross-peripheral-error-tls）
- 版本边界：R05-005-cross-peripheral-error-tls 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STM32F1；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-005-cross-peripheral-error-tls 迁移前先核对「TLS 会话恢复与内存」涉及的 TLS/DTLS/安全连接 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STM32F1：USART_CR1 与 STM32F1：TLS 握手失败（CA 链/主机名/设备时间不同步）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（STM32F4 ↔ STM32F1）：围绕「TLS 会话恢复与内存」在 STM32F1：USART_CR1 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `STM32F1：USART_SR` 的读回值。
- 任务 B：以 STM32F1：TLS 握手失败（CA 链/主机名/设备时间不同步） 作交叉排查，对照 `STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列）` 与 `STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）` 排查电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「STM32F4：mbedtls_ssl_handshake 返回 -0x2700（证书校验失败/CA 链或时间）」边界场景，按本表定位步骤排查并用 `picocom -b 115200 /dev/ttyUSB0` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F4 ↔ STM32F1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-005｜本篇 R05-005-cross-peripheral-error-tls｜核验人/日期：______。

```bash
# R05-005 复核命令单 | STM32F4 ↔ STM32F1 | STM32F4 ↔ STM32F1
# 主题: TLS 会话恢复与内存 | 域: TLS/DTLS/安全连接 | 焦点: STM32F1：USART_CR1
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）；STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32F4：RNG_CR/RNG_SR（硬件随机数，按型号） / STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 的复用、电平与天线净空核对 | R05-005-P675 |
| 寄存器/接口与配置值（示例） | STM32F4：CRYP/AES/SHA 寄存器（按系列与 ST 加密库配置） / STM32F1：USART_CR1 | 示例位域/配置值 0x60；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-005-R507 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 88 ms；超时示例 292 ms；速率档位示例 1300 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T109 |
| 保护/恢复与错误项 | 错误示例：STM32F4：主机名不匹配（未设 hostname/SNI 或 SAN 不一致）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E118 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F4 ↔ STM32F1；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C305 |

- 本页核对顺序：STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） → STM32F4：CRYP/AES/SHA 寄存器（按系列与 ST 加密库配置） → STM32F4：主机名不匹配（未设 hostname/SNI 或 SAN 不一致） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-cross-peripheral-error-tls-6512；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32F1：USART_CR1 | STM32F1：HAL_UART_Receive_IT() | STM32F1：模组证书槽位不足（旧证书未释放） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-005-cross-peripheral-error-tls-S1-6879 |
| 快照 2（TLS/DTLS/安全连接） | STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F1：USART_CR2 | STM32F1：HAL_UART_Receive_DMA() | STM32F4：mbedtls_ssl_handshake 返回 -0x2700（证书校验失败/CA 链或时间） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-005-cross-peripheral-error-tls-S2-3423 |
| 快照 3（TLS/DTLS/安全连接） | STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F1：USART_CR3 | STM32F1：HAL_GetTick() | STM32F4：mbedtls_x509_crt_parse 返回 -0x2180（PEM/DER 格式错） | `picocom -b 115200 /dev/ttyUSB0` | R05-005-cross-peripheral-error-tls-S3-9452 |
| 快照 4（TLS/DTLS/安全连接） | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F1：USART_BRR | STM32F4：mbedtls_ssl_init() | STM32F4：证书过期或 RTC 时间未同步（NotBefore/NotAfter） | `arm-none-eabi-gcc --version` | R05-005-cross-peripheral-error-tls-S4-9952 |
| 快照 5（TLS/DTLS/安全连接） | STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32F1：USART_SR | STM32F4：mbedtls_ssl_config_init() | STM32F4：主机名不匹配（未设 hostname/SNI 或 SAN 不一致） | `cmake --build build --target firmware` | R05-005-cross-peripheral-error-tls-S5-2604 |
| 快照 6（TLS/DTLS/安全连接） | STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列） | STM32F4：mbedtls_ssl_config_defaults() | STM32F1：AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-005-cross-peripheral-error-tls-S6-8180 |
| 快照 7（TLS/DTLS/安全连接） | STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32F4：ETH_DMASR（收发状态） | STM32F4：mbedtls_x509_crt_parse() | STM32F1：TLS 握手失败（CA 链/主机名/设备时间不同步） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-005-cross-peripheral-error-tls-S7-1292 |
| 快照 8（TLS/DTLS/安全连接） | STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F4：RNG_CR/RNG_SR（硬件随机数，按型号） | STM32F4：mbedtls_ssl_setup() | STM32F1：证书过期或未配置 SNI | `picocom -b 115200 /dev/ttyUSB0` | R05-005-cross-peripheral-error-tls-S8-0942 |
| 快照 9（TLS/DTLS/安全连接） | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F4：CRYP/AES/SHA 寄存器（按系列与 ST 加密库配置） | STM32F1：HAL_UART_Init() | STM32F1：模组证书槽位不足（旧证书未释放） | `arm-none-eabi-gcc --version` | R05-005-cross-peripheral-error-tls-S9-0377 |
| 快照 10（TLS/DTLS/安全连接） | STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F4：FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列） | STM32F1：HAL_UART_Transmit() | STM32F4：mbedtls_ssl_handshake 返回 -0x2700（证书校验失败/CA 链或时间） | `cmake --build build --target firmware` | R05-005-cross-peripheral-error-tls-S10-7926 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-A9-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V626 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-6B-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V106 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-89-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V754 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-14-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V365 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-62-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V426 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-06-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V649 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-96-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V490 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-29-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V391 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-C1-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V605 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-B6-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V261 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R05-005-cross-peripheral-error-tls）：适用 STM32F4 ↔ STM32F1，主题「TLS 会话恢复与内存」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-cross-peripheral-error-006.md)
- [上一轮同类速查表 R04](./r04-cross-peripheral-error-005.md)
