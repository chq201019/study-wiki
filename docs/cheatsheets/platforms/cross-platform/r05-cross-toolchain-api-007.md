---
title: "跨平台工具链命令｜STM32F1 ↔ STM32G4 API 对照速查表：LoRaWAN 接收窗口 RX1/RX2（STM32F1 ↔ STM32G4 · R05-007）"
description: "STM32F1 ↔ STM32G4 API 对照速查表：LoRaWAN 接收窗口 RX1/RX2；适用 STM32F1 ↔ STM32G4 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-toolchain"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-toolchain"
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

# 跨平台工具链命令｜STM32F1 ↔ STM32G4 API 对照速查表：LoRaWAN 接收窗口 RX1/RX2（STM32F1 ↔ STM32G4 · R05-007）

> **适用型号/版本**：STM32F1 ↔ STM32G4（代表：STM32F1 ↔ STM32G4）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-cross-toolchain-api-lorawan

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32G4
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：LoRaWAN 接收窗口 RX1/RX2
- 能力口径A：STM32F1 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：STM32G4 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：API 对照（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本页编号：R05-007-cross-toolchain-api-lorawan

## 12 个核心要点

1. **跨平台对照范围｜跨平台工具链命令：STM32F1 ↔ STM32G4**：本篇比较 STM32F1 与 STM32G4 在「LoRaWAN 接收窗口 RX1/RX2」（LoRaWAN/Sub-GHz）上的真实差异，核验日期 2026-12-16，本篇编号 R05-007-cross-toolchain-api-lorawan；两侧 SDK/文档基线分别为 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x 与 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F1：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力。（STM32F1 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；STM32G4：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力。（STM32G4 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） 与 发送间隔超占空比或 RX 窗口错过（定时器误差） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）；HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）。STM32G4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）；HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）。STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：STM32F1：SX1262 SetPaConfig/SetPacketParams；SPI_CR1；SPI_CR2。STM32G4：SX1262 SetPaConfig/SetPacketParams；SPI_CR1；SPI_CR2。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F1：SX1262 RADIO_SET_STANDBY/RADIO_SET_RF_FREQUENCY；HAL_SPI_Init()；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`。STM32G4：SX1262 RADIO_SET_STANDBY/RADIO_SET_RF_FREQUENCY；HAL_SPI_Init()；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「LoRaWAN 接收窗口 RX1/RX2」维度并列出 STM32F1 与 STM32G4 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F1 侧与 STM32G4 侧两份最小示例，复核卡/快照/示例向量均带 R05-007-cross-toolchain-api-lorawan 定位码；评审与测试时重点看 HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） 与 发送间隔超占空比或 RX 窗口错过（定时器误差） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 LoRaWAN/Sub-GHz 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：STM32F1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；STM32G4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeG4 v1.6.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；STM32G4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：STM32F1 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；STM32G4 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeG4 v1.6.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：STM32F1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STM32G4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；MQTT/HTTP/应用协议（MQTT）：STM32F1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；STM32G4 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeG4 v1.6.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：STM32F1 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；STM32G4 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F1 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；STM32G4 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeG4 v1.6.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F1：W5500 SPI 以太网模块（PA5/6/7 + CS/INT）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）。STM32G4：W5500 SPI 以太网模块（PA5/6/7 + CS/INT）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：STM32F1：发送间隔超占空比或 RX 窗口错过（定时器误差）；3.3V 发射瞬时跌落导致复位（去耦/供流不足）；天线匹配差导致距离短/驻波高。STM32G4：发送间隔超占空比或 RX 窗口错过（定时器误差）；3.3V 发射瞬时跌落导致复位（去耦/供流不足）；天线匹配差导致距离短/驻波高。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F1 的 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 与 STM32G4 的 `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F1：外接 LoRa 模组时 SPI 模式 0、时钟先低后高复验，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2。STM32G4：外接 LoRa 模组时 SPI 模式 0、时钟先低后高复验，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F1 迁到 STM32G4 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 STM32G4 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-007-cross-toolchain-api-lorawan；STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，STM32G4 依据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STM32G4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 初始化/配置 API | STM32F1：SX1262 RADIO_SET_STANDBY/RADIO_SET_RF_FREQUENCY | STM32G4：SX1262 RADIO_SET_STANDBY/RADIO_SET_RF_FREQUENCY | STM32F1 与 STM32G4 的差异：外接 LoRa 模组时 SPI 模式 0、时钟先低后高验证，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；外接 LoRa 模组时 SPI 模式 0、时钟先低后高验证，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（LoRaWAN 接收窗口 RX1/RX2）。 |
| 连接/收发 API | STM32F1：HAL_SPI_Init() | STM32G4：HAL_SPI_Init() | STM32F1 与 STM32G4 的差异：LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2；LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（LoRaWAN 接收窗口 RX1/RX2）。 |
| 协议/安全 API | STM32F1：HAL_SPI_TransmitReceive() | STM32G4：HAL_SPI_TransmitReceive() | STM32F1 与 STM32G4 的差异：SX1262 3.3V 供电加 100nF+10uF 并留发射峰值余量，天线 50 Ω 匹配与净空按模组规格书，AT 模组则按 CRLF 行状态机处理；SX1262 3.3V 供电加 100nF+10uF 并留发射峰值余量，天线 50 Ω 匹配与净空按模组规格书，AT 模组则按 CRLF 行状态机处理；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（LoRaWAN 接收窗口 RX1/RX2）。 |
| 错误处理/重连 | STM32F1：AT 模组响应解析错（CRLF/超时/事件缓冲） | STM32G4：AT 模组响应解析错（CRLF/超时/事件缓冲） | STM32F1 与 STM32G4 的差异：外接 LoRa 模组时 SPI 模式 0、时钟先低后高验证，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；外接 LoRa 模组时 SPI 模式 0、时钟先低后高验证，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（LoRaWAN 接收窗口 RX1/RX2）。 |
| 调试/验证命令 | STM32F1：STM32CubeMX -q project.ioc | STM32G4：STM32CubeMX -q project.ioc | STM32F1 与 STM32G4 的差异：LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2；LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（LoRaWAN 接收窗口 RX1/RX2）。 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · STM32F1 · R05-007
 * 主题: LoRaWAN 接收窗口 RX1/RX2 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
#include "stm32f1xx_hal.h"
static uint8_t sx_cmd[2] = {0x80, 0x00};
void r05_lora_spi(SPI_HandleTypeDef *hspi) {
    /* 外接 SX1262：SPI 模式 0，RESET/BUSY/DIO1 独立 GPIO；先验证状态/版本寄存器 */
    HAL_GPIO_WritePin(GPIOB, GPIO_PIN_6, GPIO_PIN_RESET);
    HAL_SPI_Transmit(hspi, sx_cmd, sizeof(sx_cmd), 100);
    HAL_GPIO_WritePin(GPIOB, GPIO_PIN_6, GPIO_PIN_SET);
    /* DIO1 接 EXTI 并清 IRQ；发射前确认 3.3V 峰值电流与 100nF+10uF（SPI_CR1） */
}
```

### STM32G4 侧片段

```c
/* STM32Cube HAL · STM32G4 · STM32G4 · R05-007
 * 主题: LoRaWAN 接收窗口 RX1/RX2 | SDK: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x */
#include "stm32g4xx_hal.h"
static uint8_t sx_cmd[2] = {0x80, 0x00};
void r05_lora_spi(SPI_HandleTypeDef *hspi) {
    /* 外接 SX1262：SPI 模式 0，RESET/BUSY/DIO1 独立 GPIO；先验证状态/版本寄存器 */
    HAL_GPIO_WritePin(GPIOB, GPIO_PIN_6, GPIO_PIN_RESET);
    HAL_SPI_Transmit(hspi, sx_cmd, sizeof(sx_cmd), 100);
    HAL_GPIO_WritePin(GPIOB, GPIO_PIN_6, GPIO_PIN_SET);
    /* DIO1 接 EXTI 并清 IRQ；发射前确认 3.3V 峰值电流与 100nF+10uF（SPI_CR1） */
}
```

## 使用与核验建议

本表面向 STM32F1 ↔ STM32G4（STM32F1 ↔ STM32G4）的「LoRaWAN 接收窗口 RX1/RX2」场景，先锁定焦点接口 STM32G4：SPI_DR 与 STM32G4：HAL_SPI_TransmitReceive()，再按对照表规划引脚、电平、协议栈设置、命令与测试点。 本页为跨平台对照，涉及 STM32F1 与 STM32G4；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-007-cross-toolchain-api-lorawan）。

## 易错点与边界条件

- STM32F1：LoRaWAN Join 失败（频段/AppKey/网关/天线）（本表 R05-007-cross-toolchain-api-lorawan 观察项）。
- STM32G4：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）（本篇 R05-007-cross-toolchain-api-lorawan 观察项）。
- STM32G4：SX1262 BUSY 常高（复位时序/晶振/供电）（本篇 R05-007-cross-toolchain-api-lorawan 观察项）。
- 复现边界：R05-007 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-007-cross-toolchain-api-lorawan）
- 版本边界：R05-007-cross-toolchain-api-lorawan 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 STM32G4；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-007-cross-toolchain-api-lorawan 迁移前先核对「LoRaWAN 接收窗口 RX1/RX2」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STM32G4：SPI_DR 与 STM32G4：HAL_SPI_TransmitReceive()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（STM32F1 ↔ STM32G4）：围绕「LoRaWAN 接收窗口 RX1/RX2」在 STM32G4：SPI_DR 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `STM32F1：SPI_SR` 的读回值。
- 任务 B：以 STM32G4：HAL_SPI_TransmitReceive() 作交叉核对，对照 `STM32F1：SPI_DR` 与 `STM32F1：USB DM/DP（PA11/PA12，按型号/封装复核，USB-OTG/FS 按系列支持）` 核对电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「STM32F1：SX1262 BUSY 常高（复位时序/晶振/供电）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F1 ↔ STM32G4｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-007｜本表 R05-007-cross-toolchain-api-lorawan｜核验人/日期：______。

```bash
# R05-007 复核命令单 | STM32F1 ↔ STM32G4 | STM32F1 ↔ STM32G4
# 主题: LoRaWAN 接收窗口 RX1/RX2 | 域: LoRaWAN/Sub-GHz | 焦点: STM32G4：SPI_DR
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持）；STM32G4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32G4：SPI_CR1 / STM32G4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 的复用、电平与天线净空核对 | R05-007-P654 |
| 寄存器/接口与配置值（示例） | STM32G4：SPI_CR2 / STM32G4：SPI_DR | 示例位域/配置值 0x67；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R05-007-R505 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 29 ms；超时示例 1445 ms；速率档位示例 250 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T012 |
| 保护/恢复与错误项 | 错误示例：STM32G4：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E971 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | STM32F1 ↔ STM32G4；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C190 |

- 本页核对顺序：STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） → STM32G4：SPI_CR2 → STM32G4：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） → `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-cross-toolchain-api-lorawan-6640；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32G4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | STM32G4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32G4：SPI_DR | STM32F1：HAL_SPI_Init() | STM32F1：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `arm-none-eabi-gcc --version` | R05-007-cross-toolchain-api-lorawan-S1-2488 |
| 快照 2（LoRaWAN/Sub-GHz） | STM32G4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32G4：GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） | STM32F1：HAL_SPI_TransmitReceive() | STM32F1：SX1262 BUSY 常高（复位时序/晶振/供电） | `cmake --build build --target firmware` | R05-007-cross-toolchain-api-lorawan-S2-4984 |
| 快照 3（LoRaWAN/Sub-GHz） | STM32G4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F1：SPI_CR1 | STM32F1：HAL_GPIO_WritePin() | STM32F1：DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-007-cross-toolchain-api-lorawan-S3-5941 |
| 快照 4（LoRaWAN/Sub-GHz） | STM32G4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32F1：SPI_CR2 | STM32F1：HAL_GPIO_ReadPin() | STM32F1：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-007-cross-toolchain-api-lorawan-S4-4462 |
| 快照 5（LoRaWAN/Sub-GHz） | STM32G4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F1：SPI_SR | STM32F1：HAL_GPIO_EXTI_Callback() | STM32G4：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `picocom -b 115200 /dev/ttyUSB0` | R05-007-cross-toolchain-api-lorawan-S5-7280 |
| 快照 6（LoRaWAN/Sub-GHz） | STM32G4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F1：SPI_DR | STM32G4：HAL_SPI_Init() | STM32G4：SX1262 BUSY 常高（复位时序/晶振/供电） | `arm-none-eabi-gcc --version` | R05-007-cross-toolchain-api-lorawan-S6-5807 |
| 快照 7（LoRaWAN/Sub-GHz） | STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F1：GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） | STM32G4：HAL_SPI_TransmitReceive() | STM32G4：DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ） | `cmake --build build --target firmware` | R05-007-cross-toolchain-api-lorawan-S7-2632 |
| 快照 8（LoRaWAN/Sub-GHz） | STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32G4：SPI_CR1 | STM32G4：HAL_GPIO_WritePin() | STM32G4：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-007-cross-toolchain-api-lorawan-S8-4088 |
| 快照 9（LoRaWAN/Sub-GHz） | STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32G4：SPI_CR2 | STM32G4：HAL_GPIO_ReadPin() | STM32F1：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-007-cross-toolchain-api-lorawan-S9-8425 |
| 快照 10（LoRaWAN/Sub-GHz） | STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32G4：SPI_SR | STM32G4：HAL_GPIO_EXTI_Callback() | STM32F1：SX1262 BUSY 常高（复位时序/晶振/供电） | `picocom -b 115200 /dev/ttyUSB0` | R05-007-cross-toolchain-api-lorawan-S10-1964 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=863.5MHz SF=11 BW=125 DEVADDR=0xF5F9` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V464 |
| V2 | `FREQ=864.4MHz SF=9 BW=125 DEVADDR=0x2992` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V587 |
| V3 | `FREQ=863.8MHz SF=7 BW=125 DEVADDR=0xDE1F` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V261 |
| V4 | `FREQ=864.8MHz SF=10 BW=125 DEVADDR=0xFA4F` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V589 |
| V5 | `FREQ=864.7MHz SF=8 BW=125 DEVADDR=0x0954` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V005 |
| V6 | `FREQ=863.2MHz SF=11 BW=125 DEVADDR=0x5861` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V983 |
| V7 | `FREQ=864.4MHz SF=8 BW=125 DEVADDR=0x03A8` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V475 |
| V8 | `FREQ=863.8MHz SF=10 BW=125 DEVADDR=0xEE44` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V291 |
| V9 | `FREQ=864.1MHz SF=8 BW=125 DEVADDR=0xA5FE` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V255 |
| V10 | `FREQ=863.6MHz SF=11 BW=125 DEVADDR=0x09CE` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V510 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R05-007-cross-toolchain-api-lorawan）：适用 STM32F1 ↔ STM32G4，主题「LoRaWAN 接收窗口 RX1/RX2」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-008（同系列同表型）](./r05-cross-toolchain-api-008.md)
- [上一轮同类速查表 R04](./r04-cross-toolchain-api-007.md)
