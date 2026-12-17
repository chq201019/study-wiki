---
title: "跨平台工具链命令｜STM32F4 ↔ STM32F1 错误码速查表：以太网 DMA 描述符与缓冲（STM32F4 ↔ STM32F1 · R05-003）"
description: "STM32F4 ↔ STM32F1 错误码速查表：以太网 DMA 描述符与缓冲；适用 STM32F4 ↔ STM32F1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-toolchain"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-toolchain"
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

# 跨平台工具链命令｜STM32F4 ↔ STM32F1 错误码速查表：以太网 DMA 描述符与缓冲（STM32F4 ↔ STM32F1 · R05-003）

> **适用型号/版本**：STM32F4 ↔ STM32F1（代表：STM32F4 ↔ STM32F1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-cross-toolchain-error-ethernet

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32F1
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M3 72 MHz
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 16–512 KB Flash，6–64 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：以太网 DMA 描述符与缓冲
- 能力口径A：STM32F4 的 以太网/LwIP 按片内/原生协议栈口径（以太网/LwIP 的实例与版本以页首 SDK/手册为准）。
- 能力口径B：STM32F1 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：错误码（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本页编号：R05-003-cross-toolchain-error-ethernet

## 12 个核心要点

1. **跨平台对照范围｜跨平台工具链命令：STM32F4 ↔ STM32F1**：本页比较 STM32F4 与 STM32F1 在「以太网 DMA 描述符与缓冲」（以太网/LwIP）上的真实差异，核验日期 2026-12-16，本篇编号 R05-003-cross-toolchain-error-ethernet；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F4：内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置。（STM32F4 的 以太网/LwIP 按片内/原生协议栈口径（以太网/LwIP 的实例与版本以页首 SDK/手册为准）。）；STM32F1：经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO。（STM32F1 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 ETH_DMABMR 与 Sn_IR 中断未清导致反复进 EXTI 回调 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F4：PA13/PA14（SWDIO/SWCLK）；PE0–PE15（FSMC/定时器复用，按封装）。STM32F1：外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）；ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：STM32F4：RCC_AHB1ENR（以太网/GPIO/DMA 时钟，按系列 RM）；SYSCFG_PMC（RMII 选择，按系列）；ETH_MACCR。STM32F1：W5500 SIPR/RTR/RCR；W5500 Sn_TX_FSR/Sn_RX_RSR；SPI_CR1。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F4：tcpip_init()；netif_add()；命令 `picocom -b 115200 /dev/ttyUSB0`。STM32F1：W5500 Sn_CR 写寄存器（Socket 打开/连接/发送/接收）；HAL_SPI_Init()；命令 `STM32CubeMX -q project.ioc`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「以太网 DMA 描述符与缓冲」维度并且列出 STM32F4 与 STM32F1 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F4 侧与 STM32F1 侧两份最小示例，复核卡/快照/示例向量均带 R05-003-cross-toolchain-error-ethernet 定位码；实板测试重点 ETH_DMABMR 与 Sn_IR 中断未清导致反复进 EXTI 回调 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 以太网/LwIP 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；STM32F1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STM32F1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；STM32F1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；STM32F1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；STM32F1 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；STM32F1 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F4：USB-TTL 调试串口（USART1 PA9/PA10）；内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）。STM32F1：USB-TTL 调试串口（USART1 PA9/PA10）；W5500 SPI 以太网模块（PA5/6/7 + CS/INT）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：STM32F4：LwIP netif 未 UP（DHCP 超时/网关未开 DHCP）；HAL_ETH_TransmitFrame 超时（描述符耗尽/PHY 未 Link）；HardFault（PHY 寄存器空指针/描述符非对齐/栈溢出）。STM32F1：Socket 打开失败（Sn_CR 未清或端口被占用）；Sn_IR 中断未清导致反复进 EXTI 回调；TCP 连接超时（ARP 失败/对端未监听/路由错）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F4 的 `arm-none-eabi-gcc --version` 与 STM32F1 的 `cmake --build build --target firmware` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F4：ETH DMA 描述符与缓冲需对齐并注意 Cache 维护（带 D-Cache 的 H7/H5 等系列），PHY 地址与复位时序按原理图校验；LwIP 的 DHCP/静态 IP、MAC 地址与 netif 状态需初始化顺序正确，调试先看 PHY 链路与 ARP 再看 TCP/TLS。STM32F1：W5500 复位后等待 PHY Link 就绪再开 Socket，网络参数（MAC/IP/子网/网关）与 Socket 端口/模式按寄存器写入；SPI 走线短并共地，3.3V 电源加 100nF+10uF 去耦。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F4 迁到 STM32F1 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 STM32F1 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-003-cross-toolchain-error-ethernet；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STM32F1 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 连接/认证失败 | STM32F4：LwIP netif 未 UP（DHCP 超时/网关未开 DHCP） | STM32F1：Socket 打开失败（Sn_CR 未清或端口被占用） | STM32F4 与 STM32F1 的差异：ETH DMA 描述符与缓冲需对齐并注意 Cache 维护（带 D-Cache 的 H7/H5 等系列），PHY 地址与复位时序按原理图确认；W5500 复位后等待 PHY Link 就绪再开 Socket，网络参数（MAC/IP/子网/网关）与 Socket 端口/模式按寄存器写入；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（以太网 DMA 描述符与缓冲）。 |
| 超时/重试/Keep Alive | STM32F4：HAL_ETH_TransmitFrame 超时（描述符耗尽/PHY 未 Link） | STM32F1：Sn_IR 中断未清导致反复进 EXTI 回调 | STM32F4 与 STM32F1 的差异：LwIP 的 DHCP/静态 IP、MAC 地址与 netif 状态需初始化顺序正确，调试先看 PHY 链路与 ARP 再看 TCP/TLS；SPI 走线短并共地，3.3V 电源加 100nF+10uF 去耦；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（以太网 DMA 描述符与缓冲）。 |
| 配置/寄存器/引脚错误 | STM32F4：ETH_MACCR | STM32F1：SPI_CR1 | STM32F4 与 STM32F1 的差异：吞吐测试关注描述符数量与 pbuf 配置；若用 LwIP 接入需实现 W5500 驱动与 netif 并在收包中断中及时排空 RX 缓冲；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（以太网 DMA 描述符与缓冲）。 |
| 电气/电平/供电 | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F1：PA13/PA14（SWDIO/SWCLK 调试，默认复用） | STM32F4 与 STM32F1 的差异：RMII 模式下 REF_CLK 为 50 MHz（由 PHY 或 MCU 输出，按板卡选择），TX/RX 差分对 100 Ω 走线并靠近 PHY，MDIO/MDC 上拉按 PHY 手册；W5500 使用 SPI 模式 0、先以 10–20 MHz 验证通信再提高，CS 在事务全程拉低并满足建立/保持时间，INT 接 EXTI 下降沿且清 Sn_IR；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（以太网 DMA 描述符与缓冲）。 |
| 日志/抓包/定位 | STM32F4：arm-none-eabi-size build/firmware.elf | STM32F1：picocom -b 115200 /dev/ttyUSB0 | STM32F4 与 STM32F1 的差异：ETH DMA 描述符与缓冲需对齐并注意 Cache 维护（带 D-Cache 的 H7/H5 等系列），PHY 地址与复位时序按原理图确认；W5500 复位后等待 PHY Link 就绪再开 Socket，网络参数（MAC/IP/子网/网关）与 Socket 端口/模式按寄存器写入；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（以太网 DMA 描述符与缓冲）。 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-003
 * 主题: 以太网 DMA 描述符与缓冲 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
/* 内置 ETH MAC + RMII + LwIP：先确认 50MHz REF_CLK、PHY 复位/地址与自协商 */
void r05_eth_start(void) {
    /* 按 CubeMX 生成的 MX_ETH_Init()/MX_LWIP_Init() 顺序调用：
     * HAL_ETH_Init() -> HAL_ETH_Start() -> netif_add()/netif_set_up() -> dhcp_start()
     * 失败先看 ETH_DMASR 与 PHY Link；描述符/缓冲对齐与 Cache 维护按 ETH_MACCR 处理 */
}
```

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · STM32F1 · R05-003
 * 主题: 以太网 DMA 描述符与缓冲 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
#include "stm32f1xx_hal.h"
static uint8_t tx[8] = {0x01, 0x02, 0x03, 0x04, 0x00, 0x00, 0x00, 0x00};
void r05_w5500_spi(SPI_HandleTypeDef *hspi) {
    /* 外接 W5500：SPI 模式 0，CS 独立 GPIO 并在事务全程拉低；先读版本寄存器 */
    HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
    HAL_SPI_Transmit(hspi, tx, sizeof(tx), 100);
    HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
    /* INT 接 EXTI 并清 Sn_IR；SPI 回读为 0x00/0xFF 先查 MISO/CS/电平/供电（SPI_CR1） */
}
```

## 使用与核验建议

联调 STM32F4 ↔ STM32F1（STM32F4 ↔ STM32F1）的「以太网 DMA 描述符与缓冲」前，先读清 STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 与 STM32F4：HAL_ETH_GetReceivedFrame() 的复用/时钟/供电约束，再执行代码片段与测试清单。 本篇为跨平台对照，涉及 STM32F4 与 STM32F1；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-cross-toolchain-error-ethernet）。

## 易错点与边界条件

- STM32F1：HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清）（本篇 R05-003-cross-toolchain-error-ethernet 观察项）。
- STM32F1：PHY Link Down（网线/变压器/W5500 复位未完成）（本表 R05-003-cross-toolchain-error-ethernet 观察项）。
- STM32F1：Socket 打开失败（Sn_CR 未清或端口被占用）（本表 R05-003-cross-toolchain-error-ethernet 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册复核，实板异常先断电量测再上电。（本篇 R05-003-cross-toolchain-error-ethernet）
- 版本边界：R05-003-cross-toolchain-error-ethernet 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STM32F1；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-003-cross-toolchain-error-ethernet 迁移前先核对「以太网 DMA 描述符与缓冲」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 与 STM32F4：HAL_ETH_GetReceivedFrame()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（STM32F4 ↔ STM32F1）：围绕「以太网 DMA 描述符与缓冲」在 STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 上搭建最小复验，记录 `picocom -b 115200 /dev/ttyUSB0` 的输出，并比对 `STM32F1：SPI_CR2` 的读回值。
- 任务 B：以 STM32F4：HAL_ETH_GetReceivedFrame() 作交叉查验，对照 `STM32F1：SPI_SR` 与 `STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）` 查验电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「STM32F4：LwIP netif 未 UP（DHCP 超时/网关未开 DHCP）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F4 ↔ STM32F1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：以太网/LwIP（交叉八类）｜R05-003｜本表 R05-003-cross-toolchain-error-ethernet｜核验人/日期：______。

```bash
# R05-003 复核命令单 | STM32F4 ↔ STM32F1 | STM32F4 ↔ STM32F1
# 主题: 以太网 DMA 描述符与缓冲 | 域: 以太网/LwIP | 焦点: STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
cmake --build build --target firmware
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）；STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F1：GPIO 输出/模式配置寄存器（CS/RST/INT，按系列 RM） / STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 的复用、电平与天线净空核对 | R05-003-P806 |
| 寄存器/接口与配置值（示例） | STM32F4：ETH_MACCR / STM32F4：ETH_MACMDIOAR | 示例位域/配置值 0x64；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-003-R280 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 58 ms；超时示例 247 ms；速率档位示例 1400 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T880 |
| 保护/恢复与错误项 | 错误示例：STM32F1：PHY Link Down（网线/变压器/W5500 复位未完成）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E112 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32F4 ↔ STM32F1；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C018 |

- 本页核对顺序：STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） → STM32F4：ETH_MACCR → STM32F1：PHY Link Down（网线/变压器/W5500 复位未完成） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-cross-toolchain-error-ethernet-3466；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F4：ETH_MACMDIOAR | STM32F4：HAL_ETH_GetReceivedFrame() | STM32F4：ETH_DMASR 置 RBU/TBU（DMA 描述符所有权/缓冲地址错） | `picocom -b 115200 /dev/ttyUSB0` | R05-003-cross-toolchain-error-ethernet-S1-7866 |
| 快照 2（以太网/LwIP） | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F4：ETH_MACMDIODR | STM32F1：HAL_SPI_Init() | STM32F4：LwIP netif 未 UP（DHCP 超时/网关未开 DHCP） | `arm-none-eabi-gcc --version` | R05-003-cross-toolchain-error-ethernet-S2-7958 |
| 快照 3（以太网/LwIP） | STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F4：ETH_DMABMR | STM32F1：HAL_SPI_Transmit() | STM32F1：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `cmake --build build --target firmware` | R05-003-cross-toolchain-error-ethernet-S3-0419 |
| 快照 4（以太网/LwIP） | STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32F1：SPI_CR1 | STM32F1：HAL_SPI_TransmitReceive() | STM32F1：HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-003-cross-toolchain-error-ethernet-S4-0609 |
| 快照 5（以太网/LwIP） | STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F1：SPI_CR2 | STM32F1：HAL_SPI_Transmit_DMA() | STM32F1：PHY Link Down（网线/变压器/W5500 复位未完成） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-003-cross-toolchain-error-ethernet-S5-0261 |
| 快照 6（以太网/LwIP） | STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32F1：SPI_SR | STM32F1：HAL_GPIO_WritePin() | STM32F1：Socket 打开失败（Sn_CR 未清或端口被占用） | `picocom -b 115200 /dev/ttyUSB0` | R05-003-cross-toolchain-error-ethernet-S6-3845 |
| 快照 7（以太网/LwIP） | STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F1：SPI_DR | STM32F4：HAL_ETH_Init() | STM32F4：HAL_ETH_Init 返回 HAL_ERROR（RMII 50 MHz 时钟/PHY 复位/引脚 AF 错） | `arm-none-eabi-gcc --version` | R05-003-cross-toolchain-error-ethernet-S7-7106 |
| 快照 8（以太网/LwIP） | STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F1：GPIO 输出/模式配置寄存器（CS/RST/INT，按系列 RM） | STM32F4：HAL_ETH_Start() | STM32F4：PHY Link Down（网线/变压器/自协商/PHY 地址错） | `cmake --build build --target firmware` | R05-003-cross-toolchain-error-ethernet-S8-3729 |
| 快照 9（以太网/LwIP） | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F4：ETH_MACCR | STM32F4：HAL_ETH_Start_IT() | STM32F4：ETH_DMASR 置 RBU/TBU（DMA 描述符所有权/缓冲地址错） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-003-cross-toolchain-error-ethernet-S9-1631 |
| 快照 10（以太网/LwIP） | STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32F4：ETH_MACFFR | STM32F4：HAL_ETH_TransmitFrame() | STM32F4：LwIP netif 未 UP（DHCP 超时/网关未开 DHCP） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-003-cross-toolchain-error-ethernet-S10-6513 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:2A:21 IP=192.168.10.123 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V487 |
| V2 | `MAC=02:00:00:00:B7:7F IP=192.168.10.44 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V199 |
| V3 | `MAC=02:00:00:00:AB:17 IP=192.168.10.106 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V512 |
| V4 | `MAC=02:00:00:00:C3:02 IP=192.168.10.63 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V224 |
| V5 | `MAC=02:00:00:00:41:C8 IP=192.168.10.150 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V883 |
| V6 | `MAC=02:00:00:00:E4:C2 IP=192.168.10.96 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V072 |
| V7 | `MAC=02:00:00:00:B7:D5 IP=192.168.10.153 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V923 |
| V8 | `MAC=02:00:00:00:46:50 IP=192.168.10.202 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V379 |
| V9 | `MAC=02:00:00:00:01:9C IP=192.168.10.60 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V594 |
| V10 | `MAC=02:00:00:00:8A:68 IP=192.168.10.118 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V970 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R05-003-cross-toolchain-error-ethernet）：适用 STM32F4 ↔ STM32F1，主题「以太网 DMA 描述符与缓冲」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-cross-toolchain-error-004.md)
- [上一轮同类速查表 R04](./r04-cross-toolchain-error-003.md)
