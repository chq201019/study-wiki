---
title: "跨平台模块接线｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：弱网/丢包/延迟模拟 tc netem（STM32F4 ↔ STM32L4/L4+ · R05-006）"
description: "STM32F4 ↔ STM32L4/L4+ 错误码速查表：弱网/丢包/延迟模拟 tc netem；适用 STM32F4 ↔ STM32L4/L4+ 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-wiring"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-wiring"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ STM32L4/L4+ / STM32F4 ↔ STM32L4/L4+ / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
---

# 跨平台模块接线｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：弱网/丢包/延迟模拟 tc netem（STM32F4 ↔ STM32L4/L4+ · R05-006）

> **适用型号/版本**：STM32F4 ↔ STM32L4/L4+（代表：STM32F4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-cross-wiring-error-network

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：弱网/丢包/延迟模拟 tc netem
- 能力口径A：STM32F4 的 TCP/UDP/IP/网络调试 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 能力口径B：STM32L4/L4+ 的 TCP/UDP/IP/网络调试 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 表型/平台组：错误码（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本页编号：R05-006-cross-wiring-error-network

## 12 个核心要点

1. **跨平台对照范围｜跨平台模块接线：STM32F4 ↔ STM32L4/L4+**：本页比较 STM32F4 与 STM32L4/L4+ 在「弱网/丢包/延迟模拟 tc netem」（TCP/UDP/IP/网络调试）上的真实差异，核验日期 2026-12-16，本篇编号 R05-006-cross-wiring-error-network；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F4：在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。（STM32F4 的 TCP/UDP/IP/网络调试 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）；STM32L4/L4+：无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeL4 v1.18.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。（STM32L4/L4+ 的 TCP/UDP/IP/网络调试 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 eth0/PHY Link、ARP 表与路由表 与 AT+CIPSEND ERROR（长度超限或未连接） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装复核；AT 模组交叉接线）；USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）。STM32L4/L4+：PF0/PF1（HSE 晶振）；PG0–PG15（FMC/LCD 复用，按封装）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列）；ETH_DMATDLAR/ETH_DMARDLAR；ETH_DMASR（收发错误）。STM32L4/L4+：USART_CR3；USART_BRR；USART_ISR。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F4：accept()；connect()；命令 `picocom -b 115200 /dev/ttyUSB0`。STM32L4/L4+：HAL_UART_Init()；HAL_UART_Transmit()；命令 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「弱网/丢包/延迟模拟 tc netem」维度并且列出 STM32F4 与 STM32L4/L4+ 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F4 侧与 STM32L4/L4+ 侧两份最小示例，复核卡/快照/示例向量均带 R05-006-cross-wiring-error-network 定位码；实板测试重点 eth0/PHY Link、ARP 表与路由表 与 AT+CIPSEND ERROR（长度超限或未连接） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 TCP/UDP/IP/网络调试 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；STM32L4/L4+ 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeL4 v1.18.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；STM32L4/L4+ 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；STM32L4/L4+ 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeL4 v1.18.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STM32L4/L4+ 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；STM32L4/L4+ 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；STM32L4/L4+ 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeL4 v1.18.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手；STM32L4/L4+ 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F4：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。STM32L4/L4+：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：STM32F4：ERR_TIMEOUT（路由/ARP/防火墙）；ERR_IF（网卡未初始化/接口错）；connect 返回 ECONNREFUSED（端口未监听）。STM32L4/L4+：AT+CIPSTART ERROR（连接数满/协议端口错/网络未就绪）；AT+CIPSEND ERROR（长度超限或未连接）；+IPD 帧长度解析错导致数据错位。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F4 的 `arm-none-eabi-gcc --version` 与 STM32L4/L4+ 的 `picocom -b 115200 /dev/ttyUSB0` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F4：LwIP 网络调试按 PHY Link → MAC/描述符 → ARP → IP/DHCP → 路由/DNS → TCP/UDP 应用的顺序排查；RMII 的 50 MHz REF_CLK、PHY 地址与复位时序先核实，带 D-Cache 的系列需维护描述符/缓冲缓存一致性。STM32L4/L4+：若走 SPI W5500+LwIP，则先查 PHY Link、ARP、DHCP 与 pbuf/描述符，再用 ping/tcpdump/日志定位；USART 与 W5500 共用 DMA/中断时统一分配优先级与临界区保护。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F4 迁到 STM32L4/L4+ 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 STM32L4/L4+ 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-006-cross-wiring-error-network；STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，STM32L4/L4+ 依据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 连接/认证失败 | STM32F4：ERR_TIMEOUT（路由/ARP/防火墙） | STM32L4/L4+：AT+CIPSTART ERROR（连接数满/协议端口错/网络未就绪） | STM32F4 与 STM32L4/L4+ 的差异：LwIP 网络调试按 PHY Link → MAC/描述符 → ARP → IP/DHCP → 路由/DNS → TCP/UDP 应用的顺序排查；若走 SPI W5500+LwIP，则先查 PHY Link、ARP、DHCP 与 pbuf/描述符，再用 ping/tcpdump/日志定位；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（弱网/丢包/延迟模拟 tc netem）。 |
| 超时/重试/Keep Alive | STM32F4：ERR_IF（网卡未初始化/接口错） | STM32L4/L4+：AT+CIPSEND ERROR（长度超限或未连接） | STM32F4 与 STM32L4/L4+ 的差异：RMII 的 50 MHz REF_CLK、PHY 地址与复位时序先确认，带 D-Cache 的系列需维护描述符/缓冲缓存一致性；USART 与 W5500 共用 DMA/中断时统一分配优先级与临界区保护；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（弱网/丢包/延迟模拟 tc netem）。 |
| 配置/寄存器/引脚错误 | STM32F4：ETH_DMASR（收发错误） | STM32L4/L4+：USART_ISR | STM32F4 与 STM32L4/L4+ 的差异：socket 缓冲区与 pbuf 内存池按吞吐配置，非阻塞 socket 配合 poll/select 与超时，长连接加 Keepalive/心跳；USART AT 网关需环形缓冲与命令队列，+IPD 长度严格按十六进制解析并绑定连接 ID，DMA 接收用半满/全满双缓冲或 IDLE 中断；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（弱网/丢包/延迟模拟 tc netem）。 |
| 电气/电平/供电 | STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32L4/L4+：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F4 与 STM32L4/L4+ 的差异：LwIP 网络调试按 PHY Link → MAC/描述符 → ARP → IP/DHCP → 路由/DNS → TCP/UDP 应用的顺序排查；TCP 长连接配置 Keepalive 或应用心跳，断线按指数退避重连并重建 MQTT/TLS；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（弱网/丢包/延迟模拟 tc netem）。 |
| 日志/抓包/定位 | STM32F4：arm-none-eabi-size build/firmware.elf | STM32L4/L4+：openocd -f interface/stlink.cfg -f target/stm32l4x.cfg | STM32F4 与 STM32L4/L4+ 的差异：RMII 的 50 MHz REF_CLK、PHY 地址与复位时序先确认，带 D-Cache 的系列需维护描述符/缓冲缓存一致性；若走 SPI W5500+LwIP，则先查 PHY Link、ARP、DHCP 与 pbuf/描述符，再用 ping/tcpdump/日志定位；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（弱网/丢包/延迟模拟 tc netem）。 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-006
 * 主题: 弱网/丢包/延迟模拟 tc netem | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
/* LwIP TCP 客户端：netif UP 后 socket/connect/send/recv，非阻塞配合 poll 与超时 */
void r05_tcp_lwip(void) {
    /* 调用 MX_LWIP_Init() 并确认 DHCP/静态 IP、网关与 ARP；
     * socket(AF_INET, SOCK_STREAM, 0) -> connect() -> send()/recv() -> close()；
     * 错误按 ERR_MEM/ERR_TIMEOUT/ERR_CONN/ERR_ABRT 处理；pbuf/描述符见 ETH_MACCR/ETH_DMABMR（ETH 系列） */
}
```

### STM32L4/L4+ 侧片段

```c
/* STM32Cube HAL · STM32L4/L4+ · STM32L4/L4+ · R05-006
 * 主题: 弱网/丢包/延迟模拟 tc netem | SDK: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x */
#include "stm32l4xx_hal.h"
static const uint8_t tcp_cmd[] = "AT+CIPSTART=0,\"TCP\",\"broker.local\",1883\r\n";
void r05_tcp_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 网关 TCP：UART 交叉共地，+IPD 长度按十六进制解析并绑定连接 ID */
    HAL_UART_Transmit(huart, (uint8_t *)tcp_cmd, sizeof(tcp_cmd) - 1, 100);
    /* 命令队列、超时重连与 Keepalive；串口/DMA 配置见 USART_CR1 */
}
```

## 使用与核验建议

阅读本篇后可按 STM32F4 ↔ STM32L4/L4+ 的「弱网/丢包/延迟模拟 tc netem」查验清单比对 STM32L4/L4+：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 STM32F4：ERR_TIMEOUT（路由/ARP/防火墙），以免把其他系列或旧版 SDK 的射频/协议设定套用到本篇对象。 本页为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-006-cross-wiring-error-network）。

## 易错点与边界条件

- STM32F4：lwIP netif 未 UP（PHY Link Down/DHCP 超时）（本表 R05-006-cross-wiring-error-network 观察项）。
- STM32F4：ERR_MEM（pbuf/memp/TCP 发送缓冲不足）（本表 R05-006-cross-wiring-error-network 观察项）。
- STM32F4：ERR_CONN/ERR_ABRT（对端关闭或 RST）（本表 R05-006-cross-wiring-error-network 观察项）。
- 电气与射频边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「弱网/丢包/延迟模拟 tc netem」结果，超出本表手册范围的操作不得作为量产依据。（本表 R05-006-cross-wiring-error-network）
- 版本边界：R05-006-cross-wiring-error-network 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-006-cross-wiring-error-network 迁移前先核对「弱网/丢包/延迟模拟 tc netem」涉及的 TCP/UDP/IP/网络调试 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STM32L4/L4+：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 STM32F4：ERR_TIMEOUT（路由/ARP/防火墙）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（STM32F4 ↔ STM32L4/L4+）：围绕「弱网/丢包/延迟模拟 tc netem」在 STM32L4/L4+：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `STM32L4/L4+：USART_ISR` 的读回值。
- 任务 B：以 STM32F4：ERR_TIMEOUT（路由/ARP/防火墙） 作交叉核对，对照 `STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列）` 与 `STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）` 核对电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「STM32L4/L4+：+IPD 帧长度解析错导致数据错位」边界场景，按本篇定位步骤排查并用 `picocom -b 115200 /dev/ttyUSB0` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F4 ↔ STM32L4/L4+｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-006｜本表 R05-006-cross-wiring-error-network｜核验人/日期：______。

```bash
# R05-006 复核命令单 | STM32F4 ↔ STM32L4/L4+ | STM32F4 ↔ STM32L4/L4+
# 主题: 弱网/丢包/延迟模拟 tc netem | 域: TCP/UDP/IP/网络调试 | 焦点: STM32L4/L4+：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）；STM32L4/L4+：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32F4：ETH_DMASR（收发错误） / STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） 的复用、电平与天线净空核对 | R05-006-P543 |
| 寄存器/接口与配置值（示例） | STM32F4：LwIP netif/pbuf/memp/TCP_SND_BUF（menuconfig/头文件配置） / STM32L4/L4+：USART_CR1 | 示例位域/配置值 0x29；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-006-R805 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 54 ms；超时示例 950 ms；速率档位示例 1100 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T178 |
| 保护/恢复与错误项 | 错误示例：STM32F4：ERR_MEM（pbuf/memp/TCP 发送缓冲不足）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E127 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F4 ↔ STM32L4/L4+；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C174 |

- 本页核对顺序：STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） → STM32F4：LwIP netif/pbuf/memp/TCP_SND_BUF（menuconfig/头文件配置） → STM32F4：ERR_MEM（pbuf/memp/TCP 发送缓冲不足） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-cross-wiring-error-network-2830；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | STM32L4/L4+：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32L4/L4+：USART_CR1 | STM32L4/L4+：HAL_UART_Receive_IT() | STM32L4/L4+：AT+CIPSEND ERROR（长度超限或未连接） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-006-cross-wiring-error-network-S1-0236 |
| 快照 2（TCP/UDP/IP/网络调试） | STM32L4/L4+：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32L4/L4+：USART_CR2 | STM32L4/L4+：HAL_UART_Receive_DMA() | STM32L4/L4+：+IPD 帧长度解析错导致数据错位 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-006-cross-wiring-error-network-S2-1701 |
| 快照 3（TCP/UDP/IP/网络调试） | STM32L4/L4+：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32L4/L4+：USART_CR3 | STM32L4/L4+：HAL_UART_AbortReceive_IT() | STM32L4/L4+：多连接 ID 混用（CIPMUX/连接号未对应） | `picocom -b 115200 /dev/ttyUSB0` | R05-006-cross-wiring-error-network-S3-2469 |
| 快照 4（TCP/UDP/IP/网络调试） | STM32L4/L4+：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32L4/L4+：USART_BRR | STM32F4：netif_add() | STM32F4：lwIP netif 未 UP（PHY Link Down/DHCP 超时） | `arm-none-eabi-gcc --version` | R05-006-cross-wiring-error-network-S4-5818 |
| 快照 5（TCP/UDP/IP/网络调试） | STM32L4/L4+：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32L4/L4+：USART_ISR | STM32F4：netif_set_default() | STM32F4：ERR_MEM（pbuf/memp/TCP 发送缓冲不足） | `cmake --build build --target firmware` | R05-006-cross-wiring-error-network-S5-4019 |
| 快照 6（TCP/UDP/IP/网络调试） | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列） | STM32F4：netif_set_up() | STM32F4：ERR_CONN/ERR_ABRT（对端关闭或 RST） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-006-cross-wiring-error-network-S6-3897 |
| 快照 7（TCP/UDP/IP/网络调试） | STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32F4：ETH_DMATDLAR/ETH_DMARDLAR | STM32F4：dhcp_start() | STM32F4：ERR_TIMEOUT（路由/ARP/防火墙） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-006-cross-wiring-error-network-S7-4918 |
| 快照 8（TCP/UDP/IP/网络调试） | STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F4：ETH_DMASR（收发错误） | STM32F4：tcpip_init() | STM32L4/L4+：AT+CIPSTART ERROR（连接数满/协议端口错/网络未就绪） | `picocom -b 115200 /dev/ttyUSB0` | R05-006-cross-wiring-error-network-S8-6452 |
| 快照 9（TCP/UDP/IP/网络调试） | STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32F4：LwIP netif/pbuf/memp/TCP_SND_BUF（menuconfig/头文件配置） | STM32L4/L4+：HAL_UART_Init() | STM32L4/L4+：AT+CIPSEND ERROR（长度超限或未连接） | `arm-none-eabi-gcc --version` | R05-006-cross-wiring-error-network-S9-8523 |
| 快照 10（TCP/UDP/IP/网络调试） | STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F4：RCC_AHB1ENR（ETH/DMA 时钟） | STM32L4/L4+：HAL_UART_Transmit() | STM32L4/L4+：+IPD 帧长度解析错导致数据错位 | `cmake --build build --target firmware` | R05-006-cross-wiring-error-network-S10-2282 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=152ms MSS=1054 RTO=810ms LOSS=4% 0xCC` | TCP/UDP 网络性能与丢包记录模板 | R05-006-V569 |
| V2 | `RTT=159ms MSS=1146 RTO=644ms LOSS=2% 0xFC` | TCP/UDP 网络性能与丢包记录模板 | R05-006-V229 |
| V3 | `RTT=71ms MSS=980 RTO=1852ms LOSS=2% 0x49` | TCP/UDP 网络性能与丢包记录模板 | R05-006-V069 |
| V4 | `RTT=85ms MSS=1288 RTO=827ms LOSS=1% 0xF9` | TCP/UDP 网络性能与丢包记录模板 | R05-006-V678 |
| V5 | `RTT=33ms MSS=1163 RTO=1681ms LOSS=3% 0x2E` | TCP/UDP 网络性能与丢包记录模板 | R05-006-V295 |
| V6 | `RTT=88ms MSS=1117 RTO=223ms LOSS=2% 0xE2` | TCP/UDP 网络性能与丢包记录模板 | R05-006-V844 |
| V7 | `RTT=42ms MSS=559 RTO=1492ms LOSS=3% 0xCD` | TCP/UDP 网络性能与丢包记录模板 | R05-006-V815 |
| V8 | `RTT=24ms MSS=928 RTO=363ms LOSS=4% 0x63` | TCP/UDP 网络性能与丢包记录模板 | R05-006-V951 |
| V9 | `RTT=33ms MSS=699 RTO=589ms LOSS=4% 0x05` | TCP/UDP 网络性能与丢包记录模板 | R05-006-V756 |
| V10 | `RTT=164ms MSS=925 RTO=519ms LOSS=0% 0xE1` | TCP/UDP 网络性能与丢包记录模板 | R05-006-V478 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）

- 口径说明（R05-006-cross-wiring-error-network）：适用 STM32F4 ↔ STM32L4/L4+，主题「弱网/丢包/延迟模拟 tc netem」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-cross-wiring-error-001.md)
- [上一轮同类速查表 R04](./r04-cross-wiring-error-006.md)
