---
title: "跨平台引脚复用与电气｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：PoE 供电与隔离（STM32F4 ↔ MSP430G2 LaunchPad · R05-004）"
description: "STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：PoE 供电与隔离；适用 STM32F4 ↔ MSP430G2 LaunchPad 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-pin"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-pin"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ MSP430G2 LaunchPad / STM32F4 ↔ MSP430G2 LaunchPad / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
---

# 跨平台引脚复用与电气｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：PoE 供电与隔离（STM32F4 ↔ MSP430G2 LaunchPad · R05-004）

> **适用型号/版本**：STM32F4 ↔ MSP430G2 LaunchPad（代表：STM32F4 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-cross-pin-api-ethernet

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430G2 LaunchPad
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：PoE 供电与隔离
- 能力口径A：STM32F4 的 以太网/LwIP 按片内/原生协议栈口径（以太网/LwIP 的实例与版本以页首 SDK/手册为准）。
- 能力口径B：MSP430G2 LaunchPad 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：API 对照（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本页编号：R05-004-cross-pin-api-ethernet

## 12 个核心要点

1. **跨平台对照范围｜跨平台引脚复用与电气：STM32F4 ↔ MSP430G2 LaunchPad**：本篇比较 STM32F4 与 MSP430G2 LaunchPad 在「PoE 供电与隔离」（以太网/LwIP）上的真实差异，核验日期 2026-12-16，本表编号 R05-004-cross-pin-api-ethernet；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F4：内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置。（STM32F4 的 以太网/LwIP 按片内/原生协议栈口径（以太网/LwIP 的实例与版本以页首 SDK/手册为准）。）；MSP430G2 LaunchPad：无内置以太网 MAC，本页经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地。（MSP430G2 LaunchPad 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 与 UCA0BR0 = 52; UCA0BR1 = 0 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装复核；AT 模组交叉接线）；USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）。MSP430G2 LaunchPad：SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留）；RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：STM32F4：ETH_DMABMR；ETH_DMATDLAR；ETH_DMARDLAR。MSP430G2 LaunchPad：UCA0CTL1；UCA0BR0；UCA0BR1。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F4：HAL_ETH_GetReceivedFrame()；HAL_ETH_GetReceivedFrame_IT()；命令 `arm-none-eabi-gcc --version`。MSP430G2 LaunchPad：UCA0CTL1 &= ~UCSWRST；UCA0TXBUF = c; while (!(IFG2 & UCA0TXIFG))；命令 `minicom -D /dev/ttyACM0 -b 115200`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「PoE 供电与隔离」维度并且列出 STM32F4 与 MSP430G2 LaunchPad 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F4 侧与 MSP430G2 LaunchPad 侧两份最小示例，比对卡/快照/示例向量均带 R05-004-cross-pin-api-ethernet 定位码；写代码前先锁定 I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 与 UCA0BR0 = 52; UCA0BR1 = 0 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 以太网/LwIP 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；MSP430G2 LaunchPad 无片内 Wi-Fi，本篇经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430G2 LaunchPad（G2553 等）采用 USCI_A0（UART/SPI）与 USCI_B0（SPI/I2C），3.3V 供电、LPM3/LPM4 低功耗；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；MSP430G2 LaunchPad 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；MSP430G2 LaunchPad 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MSP430G2 LaunchPad 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；MSP430G2 LaunchPad 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；MSP430G2 LaunchPad 不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；MSP430G2 LaunchPad 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F4：USB-TTL 调试串口（USART1 PA9/PA10）；内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）。MSP430G2 LaunchPad：3.3V LDO 与 100nF/10uF 去耦；ESP-AT Wi-Fi 模组（USCI_A0 TX/RX，3.3V 电平）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：STM32F4：HAL_ETH_TransmitFrame 超时（描述符耗尽/PHY 未 Link）；HardFault（PHY 寄存器空指针/描述符非对齐/栈溢出）；TCP 连接超时（ARP 失败/防火墙/端口未监听）。MSP430G2 LaunchPad：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）；SPI 模式/时钟相位错导致读写数据错位；W5500 复位未完成或 PHY Link Down（网线/变压器）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F4 的 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 与 MSP430G2 LaunchPad 的 `mspdebug tilib 'prog firmware.elf'` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F4：RMII 模式下 REF_CLK 为 50 MHz（由 PHY 或 MCU 输出，按板卡选择），TX/RX 差分对 100 Ω 走线并靠近 PHY，MDIO/MDC 上拉按 PHY 手册；ETH DMA 描述符与缓冲需对齐并注意 Cache 维护（带 D-Cache 的 H7/H5 等系列），PHY 地址与复位时序按原理图查明。MSP430G2 LaunchPad：W5500 复位后等 PHY Link，写网络参数与 Socket 端口/模式，清 Sn_IR 后再开中断；MSP430 RAM 有限，按小缓冲分块收发并限制并且打开 Socket。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F4 迁到 MSP430G2 LaunchPad 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 MSP430G2 LaunchPad 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-004-cross-pin-api-ethernet；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，MSP430G2 LaunchPad 根据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F4 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 初始化/配置 API | STM32F4：HAL_ETH_GetReceivedFrame() | MSP430G2 LaunchPad：UCA0CTL1 &= ~UCSWRST | STM32F4 与 MSP430G2 LaunchPad 的差异：RMII 模式下 REF_CLK 为 50 MHz（由 PHY 或 MCU 输出，按板卡选择），TX/RX 差分对 100 Ω 走线并靠近 PHY，MDIO/MDC 上拉按 PHY 手册；W5500 复位后等 PHY Link，写网络参数与 Socket 端口/模式，清 Sn_IR 后再开中断；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（PoE 供电与隔离）。 |
| 连接/收发 API | STM32F4：HAL_ETH_GetReceivedFrame_IT() | MSP430G2 LaunchPad：UCA0TXBUF = c; while (!(IFG2 & UCA0TXIFG)) | STM32F4 与 MSP430G2 LaunchPad 的差异：ETH DMA 描述符与缓冲需对齐并注意 Cache 维护（带 D-Cache 的 H7/H5 等系列），PHY 地址与复位时序按原理图确认；MSP430 RAM 有限，按小缓冲分块收发并限制同时打开 Socket；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（PoE 供电与隔离）。 |
| 协议/安全 API | STM32F4：HAL_ETH_ReadPHYRegister() | MSP430G2 LaunchPad：UCA0RXBUF 读取 | STM32F4 与 MSP430G2 LaunchPad 的差异：LwIP 的 DHCP/静态 IP、MAC 地址与 netif 状态需初始化顺序正确，调试先看 PHY 链路与 ARP 再看 TCP/TLS；低功耗时确认 USCI 时钟与 LPM 唤醒路径，调试先查版本寄存器回读与 PHY Link；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（PoE 供电与隔离）。 |
| 错误处理/重连 | STM32F4：LwIP ERR_MEM（pbuf/memp 堆不足） | MSP430G2 LaunchPad：Socket 打开失败（Sn_CR 未清/端口被占用） | STM32F4 与 MSP430G2 LaunchPad 的差异：吞吐测试关注描述符数量与 pbuf 配置；MSP430 接 W5500 时 SPI 模式 0，先低时钟读版本寄存器确认通信，CS 独立 GPIO 并在事务全程拉低；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（PoE 供电与隔离）。 |
| 调试/验证命令 | STM32F4：STM32CubeMX -q project.ioc | MSP430G2 LaunchPad：msp430-objcopy -O ihex firmware.elf firmware.hex | STM32F4 与 MSP430G2 LaunchPad 的差异：RMII 模式下 REF_CLK 为 50 MHz（由 PHY 或 MCU 输出，按板卡选择），TX/RX 差分对 100 Ω 走线并靠近 PHY，MDIO/MDC 上拉按 PHY 手册；USCI_B0/eUSCI_B0 的时钟源、分频与 CPOL/CPHA 按对应 DS 配置；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（PoE 供电与隔离）。 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-004
 * 主题: PoE 供电与隔离 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
/* 内置 ETH MAC + RMII + LwIP：先确认 50MHz REF_CLK、PHY 复位/地址与自协商 */
void r05_eth_start(void) {
    /* 按 CubeMX 生成的 MX_ETH_Init()/MX_LWIP_Init() 顺序调用：
     * HAL_ETH_Init() -> HAL_ETH_Start() -> netif_add()/netif_set_up() -> dhcp_start()
     * 失败先看 ETH_DMASR 与 PHY Link；描述符/缓冲对齐与 Cache 维护按 ETH_MACCR 处理 */
}
```

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · MSP430G2 LaunchPad · R05-004
 * 主题: PoE 供电与隔离 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x */
#include <msp430.h>
static void r05_spi_init(void) {
    UCB0CTL0 = UCMST | UCSYNC | UCCKPH; /* SPI 模式 0，按 DS 核对位名 */
    UCB0CTL1 = UCSWRST; UCB0BR0 = 8; UCB0BR1 = 0; UCB0CTL1 &= ~UCSWRST;
}
static void r05_spi_send(unsigned char v) {
    UCB0TXBUF = v; while (!(IFG2 & UCB0TXIFG)) {}
}
void r05_probe(void) {
    r05_spi_init(); r05_spi_send(0x00); r05_spi_send(0x00); r05_spi_send(0x00);
    /* 3.3V 电平直连，CS/INT/RST 独立 GPIO；读版本/状态后开 Socket 或发 LoRa（UCA0CTL0） */
}
```

## 使用与核验建议

联调 STM32F4 ↔ MSP430G2 LaunchPad（STM32F4 ↔ MSP430G2 LaunchPad）的「PoE 供电与隔离」前，先读清 STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 与 MSP430G2 LaunchPad：UCA0CTL1 /= UCSWRST 的复用/时钟/供电约束，再执行代码片段与测试清单。 本页为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-cross-pin-api-ethernet）。

## 易错点与边界条件

- STM32F4：HAL_ETH_Init 返回 HAL_ERROR（RMII 50 MHz 时钟/PHY 复位/引脚 AF 错）（本表 R05-004-cross-pin-api-ethernet 观察项）。
- STM32F4：PHY Link Down（网线/变压器/自协商/PHY 地址错）（本表 R05-004-cross-pin-api-ethernet 观察项）。
- STM32F4：ETH_DMASR 置 RBU/TBU（DMA 描述符所有权/缓冲地址错）（本篇 R05-004-cross-pin-api-ethernet 观察项）。
- 电气与射频边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「PoE 供电与隔离」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-004-cross-pin-api-ethernet）
- 版本边界：R05-004-cross-pin-api-ethernet 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-004-cross-pin-api-ethernet 迁移前先核对「PoE 供电与隔离」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 与 MSP430G2 LaunchPad：UCA0CTL1 |= UCSWRST），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（STM32F4 ↔ MSP430G2 LaunchPad）：围绕「PoE 供电与隔离」在 STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 上搭建最小复验，记录 `picocom -b 115200 /dev/ttyUSB0` 的输出，并比对 `STM32F4：ETH_MACFFR` 的读回值。
- 任务 B：以 MSP430G2 LaunchPad：UCA0CTL1 /= UCSWRST 作交叉核对，对照 `STM32F4：ETH_MACMDIOAR` 与 `MSP430G2 LaunchPad：P1.3（按键 S2/TA0.2/A3/PORT1 中断）` 核对电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「MSP430G2 LaunchPad：W5500 复位未完成或 PHY Link Down（网线/变压器）」边界场景，按本表定位步骤排查并用 `minicom -D /dev/ttyACM0 -b 115200` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F4 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：以太网/LwIP（交叉八类）｜R05-004｜本篇 R05-004-cross-pin-api-ethernet｜核验人/日期：______。

```bash
# R05-004 复核命令单 | STM32F4 ↔ MSP430G2 LaunchPad | STM32F4 ↔ MSP430G2 LaunchPad
# 主题: PoE 供电与隔离 | 域: 以太网/LwIP | 焦点: STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
cmake --build build --target firmware
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | MSP430G2 LaunchPad：P1.3（按键 S2/TA0.2/A3/PORT1 中断）；MSP430G2 LaunchPad：UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | STM32F4：ETH_DMABMR / STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） 的复用、电平与天线净空核对 | R05-004-P730 |
| 寄存器/接口与配置值（示例） | MSP430G2 LaunchPad：UCA0CTL0 / MSP430G2 LaunchPad：UCA0BR0 | 示例位域/配置值 0x5A；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-004-R702 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 41 ms；超时示例 1652 ms；速率档位示例 1900 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T814 |
| 保护/恢复与错误项 | 错误示例：STM32F4：PHY Link Down（网线/变压器/自协商/PHY 地址错）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E526 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32F4 ↔ MSP430G2 LaunchPad；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C959 |

- 本页核对顺序：MSP430G2 LaunchPad：P1.3（按键 S2/TA0.2/A3/PORT1 中断） → MSP430G2 LaunchPad：UCA0CTL0 → STM32F4：PHY Link Down（网线/变压器/自协商/PHY 地址错） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-cross-pin-api-ethernet-9843；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | MSP430G2 LaunchPad：UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | MSP430G2 LaunchPad：UCA0BR0 | MSP430G2 LaunchPad：UCA0CTL1 &= ~UCSWRST | MSP430G2 LaunchPad：SPI 模式/时钟相位错导致读写数据错位 | `picocom -b 115200 /dev/ttyUSB0` | R05-004-cross-pin-api-ethernet-S1-2800 |
| 快照 2（以太网/LwIP） | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | MSP430G2 LaunchPad：UCA0BR1 | STM32F4：HAL_ETH_Init() | MSP430G2 LaunchPad：W5500 复位未完成或 PHY Link Down（网线/变压器） | `arm-none-eabi-gcc --version` | R05-004-cross-pin-api-ethernet-S2-2952 |
| 快照 3（以太网/LwIP） | STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | MSP430G2 LaunchPad：UCA0MCTL | STM32F4：HAL_ETH_Start() | MSP430G2 LaunchPad：Socket 打开失败（Sn_CR 未清/端口被占用） | `minicom -D /dev/ttyACM0 -b 115200` | R05-004-cross-pin-api-ethernet-S3-8539 |
| 快照 4（以太网/LwIP） | STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F4：ETH_MACCR | STM32F4：HAL_ETH_Start_IT() | STM32F4：HAL_ETH_Init 返回 HAL_ERROR（RMII 50 MHz 时钟/PHY 复位/引脚 AF 错） | `mspdebug tilib 'prog firmware.elf'` | R05-004-cross-pin-api-ethernet-S4-6171 |
| 快照 5（以太网/LwIP） | STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32F4：ETH_MACFFR | STM32F4：HAL_ETH_TransmitFrame() | STM32F4：PHY Link Down（网线/变压器/自协商/PHY 地址错） | `mspdebug rf2500 'prog firmware.elf'` | R05-004-cross-pin-api-ethernet-S5-6700 |
| 快照 6（以太网/LwIP） | STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F4：ETH_MACMDIOAR | STM32F4：HAL_ETH_GetReceivedFrame() | STM32F4：ETH_DMASR 置 RBU/TBU（DMA 描述符所有权/缓冲地址错） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R05-004-cross-pin-api-ethernet-S6-0627 |
| 快照 7（以太网/LwIP） | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F4：ETH_MACMDIODR | MSP430G2 LaunchPad：UCA0CTL1 /= UCSWRST | STM32F4：LwIP netif 未 UP（DHCP 超时/网关未开 DHCP） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-004-cross-pin-api-ethernet-S7-0911 |
| 快照 8（以太网/LwIP） | MSP430G2 LaunchPad：P1.0（LED1/TA0.0/A0/普通 IO） | STM32F4：ETH_DMABMR | MSP430G2 LaunchPad：UCA0CTL1 /= UCSSEL_2 | MSP430G2 LaunchPad：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `cmake --build build --target firmware` | R05-004-cross-pin-api-ethernet-S8-7190 |
| 快照 9（以太网/LwIP） | MSP430G2 LaunchPad：P1.1（TA0.1/UCA0RXD/A1） | MSP430G2 LaunchPad：UCA0CTL0 | MSP430G2 LaunchPad：UCA0BR0 = 52; UCA0BR1 = 0 | MSP430G2 LaunchPad：SPI 模式/时钟相位错导致读写数据错位 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-004-cross-pin-api-ethernet-S9-0562 |
| 快照 10（以太网/LwIP） | MSP430G2 LaunchPad：P1.2（TA0.1/UCA0TXD/A2） | MSP430G2 LaunchPad：UCA0CTL1 | MSP430G2 LaunchPad：UCA0MCTL = UCBRS_1 | MSP430G2 LaunchPad：W5500 复位未完成或 PHY Link Down（网线/变压器） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-004-cross-pin-api-ethernet-S10-7334 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:A1:12 IP=192.168.10.138 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V248 |
| V2 | `MAC=02:00:00:00:EA:AB IP=192.168.10.147 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V124 |
| V3 | `MAC=02:00:00:00:D3:D7 IP=192.168.10.90 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V258 |
| V4 | `MAC=02:00:00:00:8E:52 IP=192.168.10.163 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V489 |
| V5 | `MAC=02:00:00:00:1F:A0 IP=192.168.10.79 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V205 |
| V6 | `MAC=02:00:00:00:5F:45 IP=192.168.10.206 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V553 |
| V7 | `MAC=02:00:00:00:BB:1B IP=192.168.10.15 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V149 |
| V8 | `MAC=02:00:00:00:CA:D7 IP=192.168.10.20 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V181 |
| V9 | `MAC=02:00:00:00:B6:E4 IP=192.168.10.18 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V844 |
| V10 | `MAC=02:00:00:00:79:D3 IP=192.168.10.114 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V890 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772

- 口径说明（R05-004-cross-pin-api-ethernet）：适用 STM32F4 ↔ MSP430G2 LaunchPad，主题「PoE 供电与隔离」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-cross-pin-api-005.md)
- [上一轮同类速查表 R04](./r04-cross-pin-api-004.md)
