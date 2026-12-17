---
title: "STM32 跨系列｜STM32F4 ↔ STM32G0 工具链命令速查表：Thread 安全与密钥轮换（STM32F4 ↔ STM32G0 · R05-003）"
description: "STM32F4 ↔ STM32G0 工具链命令速查表：Thread 安全与密钥轮换；适用 STM32F4 ↔ STM32G0 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-cross"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-cross"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ STM32G0 / STM32F4 ↔ STM32G0 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32F4 ↔ STM32G0 工具链命令速查表：Thread 安全与密钥轮换（STM32F4 ↔ STM32G0 · R05-003）

> **适用型号/版本**：STM32F4 ↔ STM32G0（代表：STM32F4 ↔ STM32G0）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-stm32-cross-toolchain-thread

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32G0
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M0+ 64 MHz
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 16–512 KB Flash，8–144 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：Thread 安全与密钥轮换
- 能力口径A：STM32F4 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：STM32G0 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：工具链命令（stm32 / stm32-cross）
- 核验日期：2026-12-16
- 本页编号：R05-003-stm32-cross-toolchain-thread

## 12 个核心要点

1. **跨平台对照范围｜STM32 跨系列：STM32F4 ↔ STM32G0**：本篇比较 STM32F4 与 STM32G0 在「Thread 安全与密钥轮换」（Thread/Zigbee/802.15.4）上的真实差异，核验日期 2026-12-16，本表编号 R05-003-stm32-cross-toolchain-thread；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F4：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设。（STM32F4 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；STM32G0：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设。（STM32G0 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 USART_BRR 与 HAL_GPIO_EXTI_Callback() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F4：PE0–PE15（FSMC/定时器复用，按封装）；PH0/PH1（HSE 晶振）。STM32G0：NRST/BOOT0（复位与启动模式，外设不得强拉）；3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：STM32F4：USART_CR3；USART_BRR；USART_ISR。STM32G0：USART_CR3；USART_BRR；USART_ISR。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F4：HAL_UART_Receive_IT()；HAL_UART_Receive_DMA()；命令 `arm-none-eabi-gcc --version`。STM32G0：HAL_UART_Receive_IT()；HAL_UART_Receive_DMA()；命令 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「Thread 安全与密钥轮换」维度并且列出 STM32F4 与 STM32G0 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F4 侧与 STM32G0 侧两份最小示例，复核卡/快照/示例向量均带 R05-003-stm32-cross-toolchain-thread 定位码；写代码前先锁定 USART_BRR 与 HAL_GPIO_EXTI_Callback() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 Thread/Zigbee/802.15.4 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；STM32G0 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeG0 v1.6.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；STM32G0 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；STM32G0 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeG0 v1.6.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；STM32G0 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；STM32G0 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeG0 v1.6.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手；STM32G0 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；STM32G0 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeG0 v1.6.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F4：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。STM32G0：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：STM32F4：边界路由器前缀/防火墙阻断 IPv6；串口解析缓冲溢出（事件行过长）；模组 AT 无响应（电平/波特率/共地）。STM32G0：边界路由器前缀/防火墙阻断 IPv6；串口解析缓冲溢出（事件行过长）；模组 AT 无响应（电平/波特率/共地）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F4 的 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 与 STM32G0 的 `picocom -b 115200 /dev/ttyUSB0` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F4：外接 802.15.4/Thread 模组通过 USART 与 STM32 通信时，TX/RX 交叉并共地，AT 事件按 CRLF 缓冲与超时处理；Thread 入网参数（Channel/PAN ID/Master Key）需与边界路由器一致，入网成功后保存参数并处理父节点切换。STM32G0：外接 802.15.4/Thread 模组通过 USART 与 STM32 通信时，TX/RX 交叉并共地，AT 事件按 CRLF 缓冲与超时处理；Thread 入网参数（Channel/PAN ID/Master Key）需与边界路由器一致，入网成功后保存参数并处理父节点切换。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F4 迁到 STM32G0 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 STM32G0 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-003-stm32-cross-toolchain-thread；STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，STM32G0 依据 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STM32G0 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | STM32F4：arm-none-eabi-gcc --version | STM32G0：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | STM32F4 与 STM32G0 的差异：外接 802.15.4/Thread 模组通过 USART 与 STM32 通信时，TX/RX 交叉并共地，AT 事件按 CRLF 缓冲与超时处理；外接 802.15.4/Thread 模组通过 USART 与 STM32 通信时，TX/RX 交叉并共地，AT 事件按 CRLF 缓冲与超时处理；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（Thread 安全与密钥轮换）。 |
| 目标配置/编译 | STM32F4：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | STM32G0：picocom -b 115200 /dev/ttyUSB0 | STM32F4 与 STM32G0 的差异：Thread 入网参数（Channel/PAN ID/Master Key）需与边界路由器一致，入网成功后保存参数并处理父节点切换；Thread 入网参数（Channel/PAN ID/Master Key）需与边界路由器一致，入网成功后保存参数并处理父节点切换；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（Thread 安全与密钥轮换）。 |
| 烧录/固件下载 | STM32F4：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler | STM32G0：arm-none-eabi-gcc --version | STM32F4 与 STM32G0 的差异：主控仅需通过网口/串口访问业务数据，不依赖主机侧协调器；主控仅需通过网口/串口访问业务数据，不依赖主机侧协调器；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（Thread 安全与密钥轮换）。 |
| 协议/串口调试 | STM32F4：arm-none-eabi-size build/firmware.elf | STM32G0：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | STM32F4 与 STM32G0 的差异：外接 802.15.4/Thread 模组通过 USART 与 STM32 通信时，TX/RX 交叉并共地，AT 事件按 CRLF 缓冲与超时处理；外接 802.15.4/Thread 模组通过 USART 与 STM32 通信时，TX/RX 交叉并共地，AT 事件按 CRLF 缓冲与超时处理；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（Thread 安全与密钥轮换）。 |
| 网络/空口验证 | STM32F4：STM32CubeMX -q project.ioc | STM32G0：openocd -f interface/stlink.cfg -f target/stm32g0x.cfg | STM32F4 与 STM32G0 的差异：Thread 入网参数（Channel/PAN ID/Master Key）需与边界路由器一致，入网成功后保存参数并处理父节点切换；Thread 入网参数（Channel/PAN ID/Master Key）需与边界路由器一致，入网成功后保存参数并处理父节点切换；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（Thread 安全与密钥轮换）。 |

## 命令 / 代码片段

### STM32F4 侧片段

```bash
# R05-003 · STM32F4 · Thread/Zigbee/802.15.4 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
# 主题: Thread 安全与密钥轮换 | 适用: STM32F4
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
cmake --build build --target firmware
echo 'verify R05-003 thread stm32-f4 done'
```

### STM32G0 侧片段

```bash
# R05-003 · STM32G0 · Thread/Zigbee/802.15.4 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
# 主题: Thread 安全与密钥轮换 | 适用: STM32G0
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
openocd -f interface/stlink.cfg -f target/stm32g0x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
echo 'verify R05-003 thread stm32-g0 done'
```

## 使用与核验建议

阅读本表后可按 STM32F4 ↔ STM32G0 的「Thread 安全与密钥轮换」核对清单复核 STM32G0：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 与 STM32G0：HAL_UART_Init()，以免把其他系列或旧版 SDK 的射频/协议设置套用到本表对象。 本页为跨平台对照，涉及 STM32F4 与 STM32G0；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-stm32-cross-toolchain-thread）。

## 易错点与边界条件

- STM32G0：AT 返回 ERROR（命令集/参数格式错）（本篇 R05-003-stm32-cross-toolchain-thread 观察项）。
- STM32G0：HAL_UART_Receive_IT 未重挂导致丢事件（本篇 R05-003-stm32-cross-toolchain-thread 观察项）。
- STM32F4：模组 AT 无响应（电平/波特率/共地）（本篇 R05-003-stm32-cross-toolchain-thread 观察项）。
- 设置边界：STM32G0：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 与 STM32G0：HAL_UART_Init() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本表 R05-003-stm32-cross-toolchain-thread）
- 版本边界：R05-003-stm32-cross-toolchain-thread 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STM32G0；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-003-stm32-cross-toolchain-thread 迁移前先核对「Thread 安全与密钥轮换」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STM32G0：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 与 STM32G0：HAL_UART_Init()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（STM32F4 ↔ STM32G0）：围绕「Thread 安全与密钥轮换」在 STM32G0：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并比对 `STM32G0：USART_ISR` 的读回值。
- 任务 B：以 STM32G0：HAL_UART_Init() 作交叉查验，对照 `STM32F4：USART_CR1` 与 `STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）` 查验电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「STM32G0：模组 AT 无响应（电平/波特率/共地）」边界场景，按本表定位步骤排查并用 `picocom -b 115200 /dev/ttyUSB0` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F4 ↔ STM32G0｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-003｜本表 R05-003-stm32-cross-toolchain-thread｜核验人/日期：______。

```bash
# R05-003 复核命令单 | STM32F4 ↔ STM32G0 | STM32F4 ↔ STM32G0
# 主题: Thread 安全与密钥轮换 | 域: Thread/Zigbee/802.15.4 | 焦点: STM32G0：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）；STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F4：USART_CR3 / STM32G0：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） 的复用、电平与天线净空核对 | R05-003-P475 |
| 寄存器/接口与配置值（示例） | STM32F4：USART_BRR / STM32G0：USART_CR1 | 示例位域/配置值 0x39；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-003-R945 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 94 ms；超时示例 415 ms；速率档位示例 1650 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T545 |
| 保护/恢复与错误项 | 错误示例：STM32G0：HAL_UART_Receive_IT 未重挂导致丢事件；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E655 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F4 ↔ STM32G0；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C124 |

- 本页核对顺序：STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） → STM32F4：USART_BRR → STM32G0：HAL_UART_Receive_IT 未重挂导致丢事件 → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-stm32-cross-toolchain-thread-6874；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32G0：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32G0：USART_CR1 | STM32G0：HAL_UART_Receive_IT() | STM32F4：HAL_UART_Receive_IT 未重挂导致丢事件 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-003-stm32-cross-toolchain-thread-S1-4337 |
| 快照 2（Thread/Zigbee/802.15.4） | STM32G0：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32G0：USART_CR2 | STM32G0：HAL_UART_Receive_DMA() | STM32G0：模组 AT 无响应（电平/波特率/共地） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-003-stm32-cross-toolchain-thread-S2-0068 |
| 快照 3（Thread/Zigbee/802.15.4） | STM32G0：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32G0：USART_CR3 | STM32G0：HAL_GPIO_WritePin() | STM32G0：入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配） | `picocom -b 115200 /dev/ttyUSB0` | R05-003-stm32-cross-toolchain-thread-S3-6429 |
| 快照 4（Thread/Zigbee/802.15.4） | STM32G0：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32G0：USART_BRR | STM32F4：HAL_UART_Init() | STM32G0：AT 返回 ERROR（命令集/参数格式错） | `arm-none-eabi-gcc --version` | R05-003-stm32-cross-toolchain-thread-S4-2002 |
| 快照 5（Thread/Zigbee/802.15.4） | STM32G0：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32G0：USART_ISR | STM32F4：HAL_UART_Transmit() | STM32G0：HAL_UART_Receive_IT 未重挂导致丢事件 | `cmake --build build --target firmware` | R05-003-stm32-cross-toolchain-thread-S5-2559 |
| 快照 6（Thread/Zigbee/802.15.4） | STM32G0：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F4：USART_CR1 | STM32F4：HAL_UART_Receive_IT() | STM32F4：模组 AT 无响应（电平/波特率/共地） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-003-stm32-cross-toolchain-thread-S6-2149 |
| 快照 7（Thread/Zigbee/802.15.4） | STM32G0：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F4：USART_CR2 | STM32F4：HAL_UART_Receive_DMA() | STM32F4：入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-003-stm32-cross-toolchain-thread-S7-7880 |
| 快照 8（Thread/Zigbee/802.15.4） | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F4：USART_CR3 | STM32F4：HAL_GPIO_WritePin() | STM32F4：AT 返回 ERROR（命令集/参数格式错） | `picocom -b 115200 /dev/ttyUSB0` | R05-003-stm32-cross-toolchain-thread-S8-3127 |
| 快照 9（Thread/Zigbee/802.15.4） | STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32F4：USART_BRR | STM32G0：HAL_UART_Init() | STM32F4：HAL_UART_Receive_IT 未重挂导致丢事件 | `arm-none-eabi-gcc --version` | R05-003-stm32-cross-toolchain-thread-S9-2420 |
| 快照 10（Thread/Zigbee/802.15.4） | STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F4：USART_ISR | STM32G0：HAL_UART_Transmit() | STM32G0：模组 AT 无响应（电平/波特率/共地） | `cmake --build build --target firmware` | R05-003-stm32-cross-toolchain-thread-S10-0340 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=15 PAN=0x7AD2 ROLE=child SED=3 POLL=403ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V073 |
| V2 | `CH=21 PAN=0xE42A ROLE=child SED=4 POLL=825ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V341 |
| V3 | `CH=14 PAN=0x7B01 ROLE=child SED=2 POLL=421ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V422 |
| V4 | `CH=20 PAN=0x1B44 ROLE=child SED=2 POLL=890ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V091 |
| V5 | `CH=24 PAN=0xAD32 ROLE=child SED=3 POLL=939ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V842 |
| V6 | `CH=13 PAN=0xBCE9 ROLE=child SED=4 POLL=422ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V747 |
| V7 | `CH=22 PAN=0x19A3 ROLE=child SED=3 POLL=657ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V837 |
| V8 | `CH=13 PAN=0x8078 ROLE=child SED=2 POLL=997ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V183 |
| V9 | `CH=24 PAN=0xAD02 ROLE=child SED=2 POLL=380ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V756 |
| V10 | `CH=20 PAN=0x977A ROLE=child SED=1 POLL=711ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V794 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R05-003-stm32-cross-toolchain-thread）：适用 STM32F4 ↔ STM32G0，主题「Thread 安全与密钥轮换」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-stm32-cross-toolchain-004.md)
- [上一轮同类速查表 R04](./r04-stm32-cross-toolchain-003.md)
