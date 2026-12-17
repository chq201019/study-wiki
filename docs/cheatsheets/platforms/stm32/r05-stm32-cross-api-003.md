---
title: "STM32 跨系列｜STM32H7 ↔ STM32L4/L4+ API 对照速查表：网络抓包 tcpdump/Wireshark（STM32H7 ↔ STM32L4/L4+ · R05-003）"
description: "STM32H7 ↔ STM32L4/L4+ API 对照速查表：网络抓包 tcpdump/Wireshark；适用 STM32H7 ↔ STM32L4/L4+ 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
  - "series/stm32-cross"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "API 对照"
series: "stm32-cross"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 ↔ STM32L4/L4+ / STM32H7 ↔ STM32L4/L4+ / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
---

# STM32 跨系列｜STM32H7 ↔ STM32L4/L4+ API 对照速查表：网络抓包 tcpdump/Wireshark（STM32H7 ↔ STM32L4/L4+ · R05-003）

> **适用型号/版本**：STM32H7 ↔ STM32L4/L4+（代表：STM32H7 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-stm32-cross-api-network

## 适用范围与版本

- 适用型号：STM32H7 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：网络抓包 tcpdump/Wireshark
- 能力口径A：STM32H7 的 TCP/UDP/IP/网络调试 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 能力口径B：STM32L4/L4+ 的 TCP/UDP/IP/网络调试 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 表型/平台组：API 对照（stm32 / stm32-cross）
- 核验日期：2026-12-16
- 本页编号：R05-003-stm32-cross-api-network

## 12 个核心要点

1. **跨平台对照范围｜STM32 跨系列：STM32H7 ↔ STM32L4/L4+**：本篇比较 STM32H7 与 STM32L4/L4+ 在「网络抓包 tcpdump/Wireshark」（TCP/UDP/IP/网络调试）上的真实差异，核验日期 2026-12-16，本表编号 R05-003-stm32-cross-api-network；两侧 SDK/文档基线分别为 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x 与 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32H7：在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeH7 v1.11.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。（STM32H7 的 TCP/UDP/IP/网络调试 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）；STM32L4/L4+：无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeL4 v1.18.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。（STM32L4/L4+ 的 TCP/UDP/IP/网络调试 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 USART_CR1/USART_BRR（调试串口） 与 USART 噪声导致 OE/FE 错误（地线/电平） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32H7：HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）；NRST/BOOT0（复位与启动模式，外设不得强拉）。STM32L4/L4+：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）；USB DM/DP（PA11/PA12，按型号/封装比对，USB-OTG/FS 按系列支持）。STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：STM32H7：GPIO 输出/模式设置寄存器（PHY 复位/中断，按系列 RM）；SYSCFG_PMC（RMII 选择，按系列）；ETH_MACCR/ETH_DMABMR（ETH 系列）。STM32L4/L4+：EXTI_IMR（模组事件/INT 输入）；SPI_CR1/SPI_SR/SPI_DR（W5500 备选路径）；USART_CR1。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32H7：netif_set_up()；dhcp_start()；命令 `arm-none-eabi-size build/firmware.elf`。STM32L4/L4+：HAL_GetTick()；AT+CIPMUX=1；命令 `arm-none-eabi-size build/firmware.elf`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「网络抓包 tcpdump/Wireshark」维度并且列出 STM32H7 与 STM32L4/L4+ 的引脚/控制器/API/错误/命令事实，代码片段含 STM32H7 侧与 STM32L4/L4+ 侧两份最小示例，查验卡/快照/示例向量均带 R05-003-stm32-cross-api-network 定位码；先查验 USART_CR1/USART_BRR（调试串口） 与 USART 噪声导致 OE/FE 错误（地线/电平） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 TCP/UDP/IP/网络调试 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：STM32H7 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeH7 v1.11.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；STM32L4/L4+ 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeL4 v1.18.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32H7 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；STM32L4/L4+ 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：STM32H7 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeH7 v1.11.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；STM32L4/L4+ 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeL4 v1.18.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：STM32H7 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STM32L4/L4+ 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：STM32H7 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；STM32L4/L4+ 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：STM32H7 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeH7 v1.11.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；STM32L4/L4+ 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeL4 v1.18.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：STM32H7 在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeH7 v1.11.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；STM32L4/L4+ 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32H7：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。STM32L4/L4+：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：STM32H7：lwIP netif 未 UP（PHY Link Down/DHCP 超时）；ERR_MEM（pbuf/memp/TCP 发送缓冲不足）；ERR_CONN/ERR_ABRT（对端关闭或 RST）。STM32L4/L4+：DMA 环形缓冲溢出/覆盖（未双缓冲或未更新 tail）；USART 噪声导致 OE/FE 错误（地线/电平）；AT+CIPSTART ERROR（连接数满/协议端口错/网络未就绪）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32H7 的 `STM32CubeMX -q project.ioc` 与 STM32L4/L4+ 的 `STM32CubeMX -q project.ioc` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32H7：LwIP 网络调试按 PHY Link → MAC/描述符 → ARP → IP/DHCP → 路由/DNS → TCP/UDP 应用的顺序排查；RMII 的 50 MHz REF_CLK、PHY 地址与复位时序先核实，带 D-Cache 的系列需维护描述符/缓冲缓存一致性。STM32L4/L4+：TCP 长连接设定 Keepalive 或应用心跳，断线按指数退避重连并重建 MQTT/TLS；若走 SPI W5500+LwIP，则先查 PHY Link、ARP、DHCP 与 pbuf/描述符，再用 ping/tcpdump/日志定位。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32H7 迁到 STM32L4/L4+ 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 STM32L4/L4+ 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-003-stm32-cross-api-network；STM32H7 依据 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配），STM32L4/L4+ 依据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32H7 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 初始化/配置 API | STM32H7：netif_set_up() | STM32L4/L4+：HAL_GetTick() | STM32H7 与 STM32L4/L4+ 的差异：LwIP 网络调试按 PHY Link → MAC/描述符 → ARP → IP/DHCP → 路由/DNS → TCP/UDP 应用的顺序排查；TCP 长连接配置 Keepalive 或应用心跳，断线按指数退避重连并重建 MQTT/TLS；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（网络抓包 tcpdump/Wireshark）。 |
| 连接/收发 API | STM32H7：dhcp_start() | STM32L4/L4+：AT+CIPMUX=1 | STM32H7 与 STM32L4/L4+ 的差异：RMII 的 50 MHz REF_CLK、PHY 地址与复位时序先确认，带 D-Cache 的系列需维护描述符/缓冲缓存一致性；若走 SPI W5500+LwIP，则先查 PHY Link、ARP、DHCP 与 pbuf/描述符，再用 ping/tcpdump/日志定位；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（网络抓包 tcpdump/Wireshark）。 |
| 协议/安全 API | STM32H7：tcpip_init() | STM32L4/L4+：AT+CIPSTART=0,"TCP","host",port | STM32H7 与 STM32L4/L4+ 的差异：socket 缓冲区与 pbuf 内存池按吞吐配置，非阻塞 socket 配合 poll/select 与超时，长连接加 Keepalive/心跳；USART 与 W5500 共用 DMA/中断时统一分配优先级与临界区保护；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（网络抓包 tcpdump/Wireshark）。 |
| 错误处理/重连 | STM32H7：ERR_TIMEOUT（路由/ARP/防火墙） | STM32L4/L4+：AT+CIPSEND ERROR（长度超限或未连接） | STM32H7 与 STM32L4/L4+ 的差异：LwIP 网络调试按 PHY Link → MAC/描述符 → ARP → IP/DHCP → 路由/DNS → TCP/UDP 应用的顺序排查；USART AT 网关需环形缓冲与命令队列，+IPD 长度严格按十六进制解析并绑定连接 ID，DMA 接收用半满/全满双缓冲或 IDLE 中断；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（网络抓包 tcpdump/Wireshark）。 |
| 调试/验证命令 | STM32H7：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | STM32L4/L4+：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | STM32H7 与 STM32L4/L4+ 的差异：RMII 的 50 MHz REF_CLK、PHY 地址与复位时序先确认，带 D-Cache 的系列需维护描述符/缓冲缓存一致性；TCP 长连接配置 Keepalive 或应用心跳，断线按指数退避重连并重建 MQTT/TLS；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（网络抓包 tcpdump/Wireshark）。 |

## 命令 / 代码片段

### STM32H7 侧片段

```c
/* STM32Cube HAL · STM32H7 · STM32H7 · R05-003
 * 主题: 网络抓包 tcpdump/Wireshark | SDK: STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x */
#include "stm32h7xx_hal.h"
/* LwIP TCP 客户端：netif UP 后 socket/connect/send/recv，非阻塞配合 poll 与超时 */
void r05_tcp_lwip(void) {
    /* 调用 MX_LWIP_Init() 并确认 DHCP/静态 IP、网关与 ARP；
     * socket(AF_INET, SOCK_STREAM, 0) -> connect() -> send()/recv() -> close()；
     * 错误按 ERR_MEM/ERR_TIMEOUT/ERR_CONN/ERR_ABRT 处理；pbuf/描述符见 ETH_MACCR/ETH_DMABMR（ETH 系列） */
}
```

### STM32L4/L4+ 侧片段

```c
/* STM32Cube HAL · STM32L4/L4+ · STM32L4/L4+ · R05-003
 * 主题: 网络抓包 tcpdump/Wireshark | SDK: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x */
#include "stm32l4xx_hal.h"
static const uint8_t tcp_cmd[] = "AT+CIPSTART=0,\"TCP\",\"broker.local\",1883\r\n";
void r05_tcp_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 网关 TCP：UART 交叉共地，+IPD 长度按十六进制解析并绑定连接 ID */
    HAL_UART_Transmit(huart, (uint8_t *)tcp_cmd, sizeof(tcp_cmd) - 1, 100);
    /* 命令队列、超时重连与 Keepalive；串口/DMA 配置见 USART_CR1 */
}
```

## 使用与核验建议

围绕 STM32H7 ↔ STM32L4/L4+ 的「网络抓包 tcpdump/Wireshark」，先在实板或仿真中测试 STM32H7：ETH_DMATDLAR/ETH_DMARDLAR，再对照 STM32H7：netif_set_default() 与下方表格完成无线/网络链路复核。 本页为跨平台对照，涉及 STM32H7 与 STM32L4/L4+；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-stm32-cross-api-network）。

## 易错点与边界条件

- STM32L4/L4+：+IPD 帧长度解析错导致数据错位（本表 R05-003-stm32-cross-api-network 观察项）。
- STM32L4/L4+：多连接 ID 混用（CIPMUX/连接号未相应）（本表 R05-003-stm32-cross-api-network 观察项）。
- STM32H7：lwIP netif 未 UP（PHY Link Down/DHCP 超时）（本篇 R05-003-stm32-cross-api-network 观察项）。
- 设定边界：STM32H7：ETH_DMATDLAR/ETH_DMARDLAR 与 STM32H7：netif_set_default() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 对照复位值与保留位。（本表 R05-003-stm32-cross-api-network）
- 版本边界：R05-003-stm32-cross-api-network 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32H7 与 STM32L4/L4+；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-003-stm32-cross-api-network 迁移前先核对「网络抓包 tcpdump/Wireshark」涉及的 TCP/UDP/IP/网络调试 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STM32H7：ETH_DMATDLAR/ETH_DMARDLAR 与 STM32H7：netif_set_default()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（STM32H7 ↔ STM32L4/L4+）：围绕「网络抓包 tcpdump/Wireshark」在 STM32H7：ETH_DMATDLAR/ETH_DMARDLAR 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 的输出，并比对 `STM32L4/L4+：USART_CR1` 的读回值。
- 任务 B：以 STM32H7：netif_set_default() 作交叉查验，对照 `STM32L4/L4+：USART_CR2` 与 `STM32L4/L4+：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）` 查验电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「STM32L4/L4+：AT+CIPSTART ERROR（连接数满/协议端口错/网络未就绪）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32H7 ↔ STM32L4/L4+｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-003｜本表 R05-003-stm32-cross-api-network｜核验人/日期：______。

```bash
# R05-003 复核命令单 | STM32H7 ↔ STM32L4/L4+ | STM32H7 ↔ STM32L4/L4+
# 主题: 网络抓包 tcpdump/Wireshark | 域: TCP/UDP/IP/网络调试 | 焦点: STM32H7：ETH_DMATDLAR/ETH_DMARDLAR
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32L4/L4+：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）；STM32H7：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32L4/L4+：USART_BRR / STM32L4/L4+：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） 的复用、电平与天线净空核对 | R05-003-P617 |
| 寄存器/接口与配置值（示例） | STM32L4/L4+：USART_ISR / STM32H7：ETH_DMATDLAR/ETH_DMARDLAR | 示例位域/配置值 0x49；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R05-003-R303 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 94 ms；超时示例 673 ms；速率档位示例 1850 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T967 |
| 保护/恢复与错误项 | 错误示例：STM32L4/L4+：多连接 ID 混用（CIPMUX/连接号未对应）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E726 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32H7 ↔ STM32L4/L4+；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C454 |

- 本页核对顺序：STM32L4/L4+：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） → STM32L4/L4+：USART_ISR → STM32L4/L4+：多连接 ID 混用（CIPMUX/连接号未对应） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-stm32-cross-api-network-7086；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32L4/L4+：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | STM32H7：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32H7：ETH_DMATDLAR/ETH_DMARDLAR | STM32H7：dhcp_start() | STM32H7：ERR_TIMEOUT（路由/ARP/防火墙） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-003-stm32-cross-api-network-S1-4483 |
| 快照 2（TCP/UDP/IP/网络调试） | STM32H7：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32H7：ETH_DMASR（收发错误） | STM32H7：tcpip_init() | STM32L4/L4+：AT+CIPSTART ERROR（连接数满/协议端口错/网络未就绪） | `picocom -b 115200 /dev/ttyUSB0` | R05-003-stm32-cross-api-network-S2-9863 |
| 快照 3（TCP/UDP/IP/网络调试） | STM32H7：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32H7：LwIP netif/pbuf/memp/TCP_SND_BUF（menuconfig/头文件配置） | STM32L4/L4+：HAL_UART_Init() | STM32L4/L4+：AT+CIPSEND ERROR（长度超限或未连接） | `arm-none-eabi-gcc --version` | R05-003-stm32-cross-api-network-S3-9831 |
| 快照 4（TCP/UDP/IP/网络调试） | STM32H7：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32H7：RCC_AHB1ENR（ETH/DMA 时钟） | STM32L4/L4+：HAL_UART_Transmit() | STM32L4/L4+：+IPD 帧长度解析错导致数据错位 | `cmake --build build --target firmware` | R05-003-stm32-cross-api-network-S4-8017 |
| 快照 5（TCP/UDP/IP/网络调试） | STM32H7：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32L4/L4+：USART_CR1 | STM32L4/L4+：HAL_UART_Receive_IT() | STM32L4/L4+：多连接 ID 混用（CIPMUX/连接号未对应） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-003-stm32-cross-api-network-S5-7189 |
| 快照 6（TCP/UDP/IP/网络调试） | STM32L4/L4+：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32L4/L4+：USART_CR2 | STM32L4/L4+：HAL_UART_Receive_DMA() | STM32H7：lwIP netif 未 UP（PHY Link Down/DHCP 超时） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-003-stm32-cross-api-network-S6-8166 |
| 快照 7（TCP/UDP/IP/网络调试） | STM32L4/L4+：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32L4/L4+：USART_CR3 | STM32L4/L4+：HAL_UART_AbortReceive_IT() | STM32H7：ERR_MEM（pbuf/memp/TCP 发送缓冲不足） | `picocom -b 115200 /dev/ttyUSB0` | R05-003-stm32-cross-api-network-S7-8172 |
| 快照 8（TCP/UDP/IP/网络调试） | STM32L4/L4+：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32L4/L4+：USART_BRR | STM32H7：netif_add() | STM32H7：ERR_CONN/ERR_ABRT（对端关闭或 RST） | `arm-none-eabi-gcc --version` | R05-003-stm32-cross-api-network-S8-9375 |
| 快照 9（TCP/UDP/IP/网络调试） | STM32L4/L4+：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32L4/L4+：USART_ISR | STM32H7：netif_set_default() | STM32H7：ERR_TIMEOUT（路由/ARP/防火墙） | `cmake --build build --target firmware` | R05-003-stm32-cross-api-network-S9-6188 |
| 快照 10（TCP/UDP/IP/网络调试） | STM32L4/L4+：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32H7：ETH_MACCR/ETH_DMABMR（ETH 系列） | STM32H7：netif_set_up() | STM32L4/L4+：AT+CIPSTART ERROR（连接数满/协议端口错/网络未就绪） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-003-stm32-cross-api-network-S10-5498 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=40ms MSS=1116 RTO=1548ms LOSS=4% 0xE1` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V930 |
| V2 | `RTT=41ms MSS=984 RTO=914ms LOSS=0% 0xE2` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V648 |
| V3 | `RTT=89ms MSS=1250 RTO=485ms LOSS=1% 0x82` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V251 |
| V4 | `RTT=175ms MSS=821 RTO=811ms LOSS=4% 0x30` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V469 |
| V5 | `RTT=106ms MSS=1147 RTO=1889ms LOSS=4% 0xAD` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V802 |
| V6 | `RTT=72ms MSS=1325 RTO=859ms LOSS=0% 0x46` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V853 |
| V7 | `RTT=70ms MSS=1195 RTO=325ms LOSS=1% 0x79` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V127 |
| V8 | `RTT=120ms MSS=661 RTO=561ms LOSS=3% 0xD9` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V726 |
| V9 | `RTT=126ms MSS=897 RTO=563ms LOSS=4% 0xED` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V662 |
| V10 | `RTT=2ms MSS=899 RTO=1199ms LOSS=3% 0x51` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V177 |

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）

- 口径说明（R05-003-stm32-cross-api-network）：适用 STM32H7 ↔ STM32L4/L4+，主题「网络抓包 tcpdump/Wireshark」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-stm32-cross-api-004.md)
- [上一轮同类速查表 R04](./r04-stm32-cross-api-003.md)
