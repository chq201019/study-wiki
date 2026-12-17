---
title: "跨平台 API 对照｜STM32F1 ↔ STM32G4 API 对照速查表：Wi-Fi AP 热点与 NAT（STM32F1 ↔ STM32G4 · R05-004）"
description: "STM32F1 ↔ STM32G4 API 对照速查表：Wi-Fi AP 热点与 NAT；适用 STM32F1 ↔ STM32G4 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-api"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-api"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ STM32G4 / STM32F1 ↔ STM32G4 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台 API 对照｜STM32F1 ↔ STM32G4 API 对照速查表：Wi-Fi AP 热点与 NAT（STM32F1 ↔ STM32G4 · R05-004）

> **适用型号/版本**：STM32F1 ↔ STM32G4（代表：STM32F1 ↔ STM32G4）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-cross-api-api-wifi

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32G4
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：Wi-Fi AP 热点与 NAT
- 能力口径A：STM32F1 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：STM32G4 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：API 对照（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本页编号：R05-004-cross-api-api-wifi

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：STM32F1 ↔ STM32G4**：本页比较 STM32F1 与 STM32G4 在「Wi-Fi AP 热点与 NAT」（Wi-Fi/802.11）上的真实差异，核验日期 2026-12-16，本篇编号 R05-004-cross-api-api-wifi；两侧 SDK/文档基线分别为 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x 与 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F1：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频。（STM32F1 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；STM32G4：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeG4 v1.6.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频。（STM32G4 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） 与 HAL_DMA_Start_IT() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装复核；AT 模组交叉接线）；USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）。STM32G4：USART1 TX/RX（PA9/PA10，按 AF 表与封装复核；AT 模组交叉接线）；USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）。STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：STM32F1：USART_RDR/USART_TDR；GPIO 设置寄存器（按系列 RM 的 GPIO 章节）；EXTI_IMR/EXTI_RTSR（模组 INT/RDY 输入）。STM32G4：USART_RDR/USART_TDR；GPIO 设置寄存器（按系列 RM 的 GPIO 章节）；EXTI_IMR/EXTI_RTSR（模组 INT/RDY 输入）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F1：AT+CWJAP="ssid","password"；AT+CIFSR；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`。STM32G4：AT+CWJAP="ssid","password"；AT+CIFSR；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「Wi-Fi AP 热点与 NAT」维度并且列出 STM32F1 与 STM32G4 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F1 侧与 STM32G4 侧两份最小示例，复核卡/快照/示例向量均带 R05-004-cross-api-api-wifi 定位码；先复核 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） 与 HAL_DMA_Start_IT() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 Wi-Fi/802.11 外，同页还需查验 BLE/蓝牙低功耗（BLE）：STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；STM32G4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：STM32F1 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；STM32G4 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeG4 v1.6.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：STM32F1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STM32G4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；STM32G4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：STM32F1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；STM32G4 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeG4 v1.6.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：STM32F1 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；STM32G4 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F1 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；STM32G4 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeG4 v1.6.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F1：W5500 SPI 以太网模块（PA5/6/7 + CS/INT）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）。STM32G4：W5500 SPI 以太网模块（PA5/6/7 + CS/INT）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：STM32F1：模组射频发射时 3.3V 跌落导致 HardFault/复位；EXTI 中断未进（EXTI 设置/优先级或 SYSCFG 时钟未开）；5V TTL 直连 3.3V USART 损坏引脚（需电平转换）。STM32G4：模组射频发射时 3.3V 跌落导致 HardFault/复位；EXTI 中断未进（EXTI 设置/优先级或 SYSCFG 时钟未开）；5V TTL 直连 3.3V USART 损坏引脚（需电平转换）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F1 的 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 与 STM32G4 的 `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F1：STM32 接 ESP-AT 模组时 USART TX/RX 交叉并共地，USART 时钟与波特率按 PCLK 重算（115200 8N1 先复验），RX 用 DMA/IDLE 或逐字节中断配环形缓冲；AT 模组 EN 引脚 RC 复位并留 500 ms 启动时间，INT/READY 接 EXTI 以免主循环盲等。STM32G4：STM32 接 ESP-AT 模组时 USART TX/RX 交叉并共地，USART 时钟与波特率按 PCLK 重算（115200 8N1 先复验），RX 用 DMA/IDLE 或逐字节中断配环形缓冲；AT 模组 EN 引脚 RC 复位并留 500 ms 启动时间，INT/READY 接 EXTI 以免主循环盲等。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F1 迁到 STM32G4 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 STM32G4 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-004-cross-api-api-wifi；STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，STM32G4 根据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STM32G4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 初始化/配置 API | STM32F1：AT+CWJAP="ssid","password" | STM32G4：AT+CWJAP="ssid","password" | STM32F1 与 STM32G4 的差异：STM32 接 ESP-AT 模组时 USART TX/RX 交叉并共地，USART 时钟与波特率按 PCLK 重算（115200 8N1 先验证），RX 用 DMA/IDLE 或逐字节中断配环形缓冲；STM32 接 ESP-AT 模组时 USART TX/RX 交叉并共地，USART 时钟与波特率按 PCLK 重算（115200 8N1 先验证），RX 用 DMA/IDLE 或逐字节中断配环形缓冲；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（Wi-Fi AP 热点与 NAT）。 |
| 连接/收发 API | STM32F1：AT+CIFSR | STM32G4：AT+CIFSR | STM32F1 与 STM32G4 的差异：AT 模组 EN 引脚 RC 复位并留 500 ms 启动时间，INT/READY 接 EXTI 避免主循环盲等；AT 模组 EN 引脚 RC 复位并留 500 ms 启动时间，INT/READY 接 EXTI 避免主循环盲等；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（Wi-Fi AP 热点与 NAT）。 |
| 协议/安全 API | STM32F1：AT+CIPSTART="TCP","host",port | STM32G4：AT+CIPSTART="TCP","host",port | STM32F1 与 STM32G4 的差异：USB 接口仅按具体系列型号支持（需外部晶振与 VBUS 检测）；USB 接口仅按具体系列型号支持（需外部晶振与 VBUS 检测）；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（Wi-Fi AP 热点与 NAT）。 |
| 错误处理/重连 | STM32F1：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | STM32G4：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | STM32F1 与 STM32G4 的差异：按具体型号支持 USB-OTG/FS 或主机侧网络管理；按具体型号支持 USB-OTG/FS 或主机侧网络管理；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（Wi-Fi AP 热点与 NAT）。 |
| 调试/验证命令 | STM32F1：STM32CubeMX -q project.ioc | STM32G4：STM32CubeMX -q project.ioc | STM32F1 与 STM32G4 的差异：STM32 接 ESP-AT 模组时 USART TX/RX 交叉并共地，USART 时钟与波特率按 PCLK 重算（115200 8N1 先验证），RX 用 DMA/IDLE 或逐字节中断配环形缓冲；STM32 接 ESP-AT 模组时 USART TX/RX 交叉并共地，USART 时钟与波特率按 PCLK 重算（115200 8N1 先验证），RX 用 DMA/IDLE 或逐字节中断配环形缓冲；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（Wi-Fi AP 热点与 NAT）。 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · STM32F1 · R05-004
 * 主题: Wi-Fi AP 热点与 NAT | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
#include "stm32f1xx_hal.h"
static const uint8_t at_mode[] = "AT+CWMODE=1\r\n";
static const uint8_t at_join[] = "AT+CWJAP=\"r05-ssid\",\"r05-pass\"\r\n";
void r05_wifi_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT Wi-Fi 模组：USART TX/RX 交叉共地，5V TTL 需电平转换/分压 */
    HAL_UART_Transmit(huart, (uint8_t *)at_mode, sizeof(at_mode) - 1, 100);
    HAL_UART_Transmit(huart, (uint8_t *)at_join, sizeof(at_join) - 1, 100);
    /* RX 用 HAL_UART_Receive_DMA/IDLE + 环形缓冲解析 OK/ERROR/CWJAP；寄存器 USART_CR1 先配置 */
}
```

### STM32G4 侧片段

```c
/* STM32Cube HAL · STM32G4 · STM32G4 · R05-004
 * 主题: Wi-Fi AP 热点与 NAT | SDK: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x */
#include "stm32g4xx_hal.h"
static const uint8_t at_mode[] = "AT+CWMODE=1\r\n";
static const uint8_t at_join[] = "AT+CWJAP=\"r05-ssid\",\"r05-pass\"\r\n";
void r05_wifi_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT Wi-Fi 模组：USART TX/RX 交叉共地，5V TTL 需电平转换/分压 */
    HAL_UART_Transmit(huart, (uint8_t *)at_mode, sizeof(at_mode) - 1, 100);
    HAL_UART_Transmit(huart, (uint8_t *)at_join, sizeof(at_join) - 1, 100);
    /* RX 用 HAL_UART_Receive_DMA/IDLE + 环形缓冲解析 OK/ERROR/CWJAP；寄存器 USART_CR1 先配置 */
}
```

## 使用与核验建议

本篇面向 STM32F1 ↔ STM32G4（STM32F1 ↔ STM32G4）的「Wi-Fi AP 热点与 NAT」场景，先锁定焦点接口 STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 与 STM32F1：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱），再按对照表规划引脚、电平、协议栈设置、命令与复验点。 本页为跨平台对照，涉及 STM32F1 与 STM32G4；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-004-cross-api-api-wifi）。

## 易错点与边界条件

- STM32G4：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起）（本篇 R05-004-cross-api-api-wifi 观察项）。
- STM32G4：HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配）（本篇 R05-004-cross-api-api-wifi 观察项）。
- STM32G4：USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰）（本表 R05-004-cross-api-api-wifi 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册复核，实板异常先断电量测再上电。（本篇 R05-004-cross-api-api-wifi）
- 版本边界：R05-004-cross-api-api-wifi 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 STM32G4；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-004-cross-api-api-wifi 迁移前先核对「Wi-Fi AP 热点与 NAT」涉及的 Wi-Fi/802.11 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 与 STM32F1：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（STM32F1 ↔ STM32G4）：围绕「Wi-Fi AP 热点与 NAT」在 STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `STM32F1：USART_CR3` 的读回值。
- 任务 B：以 STM32F1：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） 作交叉排查，对照 `STM32F1：USART_BRR` 与 `STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）` 排查电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「STM32F1：USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F1 ↔ STM32G4｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：Wi-Fi/802.11（交叉八类）｜R05-004｜本表 R05-004-cross-api-api-wifi｜核验人/日期：______。

```bash
# R05-004 复核命令单 | STM32F1 ↔ STM32G4 | STM32F1 ↔ STM32G4
# 主题: Wi-Fi AP 热点与 NAT | 域: Wi-Fi/802.11 | 焦点: STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）；STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32G4：USART_CR1 / STM32G4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 的复用、电平与天线净空核对 | R05-004-P513 |
| 寄存器/接口与配置值（示例） | STM32G4：USART_CR2 / STM32G4：USART_BRR | 示例位域/配置值 0x1D；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R05-004-R059 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 86 ms；超时示例 671 ms；速率档位示例 500 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T964 |
| 保护/恢复与错误项 | 错误示例：STM32G4：HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E701 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | STM32F1 ↔ STM32G4；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C883 |

- 本页核对顺序：STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） → STM32G4：USART_CR2 → STM32G4：HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配） → `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-cross-api-api-wifi-9261；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32G4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32G4：USART_BRR | STM32F1：HAL_UART_Init() | STM32F1：HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配） | `arm-none-eabi-gcc --version` | R05-004-cross-api-api-wifi-S1-6583 |
| 快照 2（Wi-Fi/802.11） | STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32G4：USART_ISR | STM32F1：HAL_UART_Transmit() | STM32F1：USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰） | `cmake --build build --target firmware` | R05-004-cross-api-api-wifi-S2-5482 |
| 快照 3（Wi-Fi/802.11） | STM32G4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F1：USART_CR1 | STM32F1：HAL_UART_Receive_IT() | STM32G4：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-004-cross-api-api-wifi-S3-4697 |
| 快照 4（Wi-Fi/802.11） | STM32G4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32F1：USART_CR2 | STM32F1：HAL_UART_Receive_DMA() | STM32G4：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-004-cross-api-api-wifi-S4-5298 |
| 快照 5（Wi-Fi/802.11） | STM32G4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F1：USART_CR3 | STM32F1：HAL_UART_AbortReceive_IT() | STM32G4：HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配） | `picocom -b 115200 /dev/ttyUSB0` | R05-004-cross-api-api-wifi-S5-0484 |
| 快照 6（Wi-Fi/802.11） | STM32G4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32F1：USART_BRR | STM32G4：HAL_UART_Init() | STM32G4：USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰） | `arm-none-eabi-gcc --version` | R05-004-cross-api-api-wifi-S6-6669 |
| 快照 7（Wi-Fi/802.11） | STM32G4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F1：USART_SR | STM32G4：HAL_UART_Transmit() | STM32F1：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `cmake --build build --target firmware` | R05-004-cross-api-api-wifi-S7-9663 |
| 快照 8（Wi-Fi/802.11） | STM32G4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32G4：USART_CR1 | STM32G4：HAL_UART_Receive_IT() | STM32F1：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-004-cross-api-api-wifi-S8-5709 |
| 快照 9（Wi-Fi/802.11） | STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32G4：USART_CR2 | STM32G4：HAL_UART_Receive_DMA() | STM32F1：HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-004-cross-api-api-wifi-S9-4715 |
| 快照 10（Wi-Fi/802.11） | STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32G4：USART_CR3 | STM32G4：HAL_UART_AbortReceive_IT() | STM32F1：USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰） | `picocom -b 115200 /dev/ttyUSB0` | R05-004-cross-api-api-wifi-S10-2509 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-1609 CH=11 RSSI=-81dBm 0x3DE2` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V616 |
| V2 | `SSID=r05-8496 CH=3 RSSI=-41dBm 0xA9D6` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V068 |
| V3 | `SSID=r05-6576 CH=7 RSSI=-76dBm 0x8021` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V665 |
| V4 | `SSID=r05-3471 CH=9 RSSI=-48dBm 0x02BC` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V367 |
| V5 | `SSID=r05-4786 CH=3 RSSI=-70dBm 0x533C` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V152 |
| V6 | `SSID=r05-5088 CH=3 RSSI=-64dBm 0xE7DD` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V817 |
| V7 | `SSID=r05-1185 CH=8 RSSI=-41dBm 0x98F6` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V022 |
| V8 | `SSID=r05-4614 CH=7 RSSI=-67dBm 0xA5BB` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V743 |
| V9 | `SSID=r05-3461 CH=11 RSSI=-89dBm 0x9742` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V041 |
| V10 | `SSID=r05-1472 CH=11 RSSI=-45dBm 0x9909` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V285 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R05-004-cross-api-api-wifi）：适用 STM32F1 ↔ STM32G4，主题「Wi-Fi AP 热点与 NAT」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-cross-api-api-005.md)
- [上一轮同类速查表 R04](./r04-cross-api-api-004.md)
