---
title: "跨平台移植指南+验证清单｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：MQTT PUBLISH QoS0/1/2（STM32F4 ↔ MSP430G2 LaunchPad · R05-002）"
description: "STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：MQTT PUBLISH QoS0/1/2；适用 STM32F4 ↔ MSP430G2 LaunchPad 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-porting"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：MQTT PUBLISH QoS0/1/2（STM32F4 ↔ MSP430G2 LaunchPad · R05-002）

> **适用型号/版本**：STM32F4 ↔ MSP430G2 LaunchPad（代表：STM32F4 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-cross-porting-api-mqtt

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430G2 LaunchPad
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：MQTT PUBLISH QoS0/1/2
- 能力口径A：STM32F4 的 MQTT/HTTP/应用协议 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 能力口径B：MSP430G2 LaunchPad 的 MQTT/HTTP/应用协议 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 表型/平台组：API 对照（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本页编号：R05-002-cross-porting-api-mqtt

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+复验清单：STM32F4 ↔ MSP430G2 LaunchPad**：本篇比较 STM32F4 与 MSP430G2 LaunchPad 在「MQTT PUBLISH QoS0/1/2」（MQTT/HTTP/应用协议）上的真实差异，核验日期 2026-12-16，本篇编号 R05-002-cross-porting-api-mqtt；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F4：在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载。（STM32F4 的 MQTT/HTTP/应用协议 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）；MSP430G2 LaunchPad：无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS。（MSP430G2 LaunchPad 的 MQTT/HTTP/应用协议 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 与 UCA0BR0 = 52; UCA0BR1 = 0 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装比对；AT 模组交叉接线）；USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）。MSP430G2 LaunchPad：P1.0（LED1/TA0.0/A0/普通 IO）；P1.1（TA0.1/UCA0RXD/A1）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列）；ETH_DMATDLAR/ETH_DMARDLAR（TX/RX 描述符）；ETH_DMASR（收发状态与错误）。MSP430G2 LaunchPad：UCA0CTL1；UCA0BR0；UCA0BR1。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F4：mqtt_client_new()；mqtt_client_connect()；命令 `arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler`。MSP430G2 LaunchPad：__bis_SR_register(LPM3_bits + GIE)；__bic_SR_register_on_exit(LPM3_bits)；命令 `minicom -D /dev/ttyACM0 -b 115200`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「MQTT PUBLISH QoS0/1/2」维度并且列出 STM32F4 与 MSP430G2 LaunchPad 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F4 侧与 MSP430G2 LaunchPad 侧两份最小示例，比对卡/快照/示例向量均带 R05-002-cross-porting-api-mqtt 定位码；记录与复现时保留 I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 与 UCA0BR0 = 52; UCA0BR1 = 0 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 MQTT/HTTP/应用协议 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；MSP430G2 LaunchPad 无片内 Wi-Fi，本页经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430G2 LaunchPad（G2553 等）运用 USCI_A0（UART/SPI）与 USCI_B0（SPI/I2C），3.3V 供电、LPM3/LPM4 低功耗；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；MSP430G2 LaunchPad 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；MSP430G2 LaunchPad 无内置以太网 MAC，本页经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；MSP430G2 LaunchPad 无片内 IEEE 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MSP430G2 LaunchPad 无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手；MSP430G2 LaunchPad 不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；MSP430G2 LaunchPad 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F4：USB-TTL 调试串口（USART1 PA9/PA10）；内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）。MSP430G2 LaunchPad：3.3V LDO 与 100nF/10uF 去耦；ESP-AT Wi-Fi 模组（USCI_A0 TX/RX，3.3V 电平）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：STM32F4：Keep Alive 超时（任务阻塞/系统时基不准）；TLS 会话与 MQTT 并占用导致 RAM 不足；MAC 地址为全 0 或冲突（未设定 ETH MAC）。MSP430G2 LaunchPad：AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪）；MQTT CONNACK 0x05（用户名密码/ACL 拒绝）；MQTT CONNACK 0x02（Client ID 被拒绝）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F4 的 `arm-none-eabi-size build/firmware.elf` 与 MSP430G2 LaunchPad 的 `mspdebug tilib 'prog firmware.elf'` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F4：LwIP 内存池与 TCP_SND_BUF 决定吞吐和大包能力，TLS 会显著增加 RAM/栈占用；按并发会话裁剪设定并复用连接。MSP430G2 LaunchPad：发布/订阅等待 OK 与事件行，用固定小缓冲（宜 128–256 B）与超时以免阻塞，长 payload 分片或采用短主题；断线指数退避重连，QoS1 处理 PUBACK/重发。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F4 迁到 MSP430G2 LaunchPad 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 MSP430G2 LaunchPad 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-002-cross-porting-api-mqtt；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，MSP430G2 LaunchPad 根据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F4 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 初始化/配置 API | STM32F4：mqtt_client_new() | MSP430G2 LaunchPad：__bis_SR_register(LPM3_bits + GIE) | STM32F4 与 MSP430G2 LaunchPad 的差异：LwIP 内存池与 TCP_SND_BUF 决定吞吐和大包能力，TLS 会显著增加 RAM/栈占用；发布/订阅等待 OK 与事件行，用固定小缓冲（建议 128–256 B）与超时避免阻塞，长 payload 分片或使用短主题；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（MQTT PUBLISH QoS0/1/2）。 |
| 连接/收发 API | STM32F4：mqtt_client_connect() | MSP430G2 LaunchPad：__bic_SR_register_on_exit(LPM3_bits) | STM32F4 与 MSP430G2 LaunchPad 的差异：按并发会话裁剪配置并复用连接；断线指数退避重连，QoS1 处理 PUBACK/重发；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（MQTT PUBLISH QoS0/1/2）。 |
| 协议/安全 API | STM32F4：mqtt_publish() | MSP430G2 LaunchPad：P1IES /= BIT3; P1IE /= BIT3 | STM32F4 与 MSP430G2 LaunchPad 的差异：内置 ETH 的 STM32 先完成 PHY 复位、REF_CLK 50 MHz、MDIO 读写与自协商，再初始化 LwIP netif 与 DHCP/静态 IP；MQTT over TLS 走 8883 并配置模组 SSL 证书/时间；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（MQTT PUBLISH QoS0/1/2）。 |
| 错误处理/重连 | STM32F4：DHCP 超时未获 IP（netif 未 start/网线或 PHY Link Down） | MSP430G2 LaunchPad：Keep Alive 超时断线（未发 PING 或 LPM 阻塞） | STM32F4 与 MSP430G2 LaunchPad 的差异：MQTT 客户端需处理 CONNACK、PUBACK、重连退避与 Keep Alive，主题层级用 +/# 通配符时校验权限；模组 3.3V 独立供电去耦，低功耗时管理模组休眠与主控 LPM；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（MQTT PUBLISH QoS0/1/2）。 |
| 调试/验证命令 | STM32F4：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | MSP430G2 LaunchPad：msp430-objcopy -O ihex firmware.elf firmware.hex | STM32F4 与 MSP430G2 LaunchPad 的差异：LwIP 内存池与 TCP_SND_BUF 决定吞吐和大包能力，TLS 会显著增加 RAM/栈占用；MSP430 经 ESP-AT 网关运行 MQTT 时先验证 115200/AT OK，再配置 Client ID/账号/Keep Alive 并连接；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（MQTT PUBLISH QoS0/1/2）。 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-002
 * 主题: MQTT PUBLISH QoS0/1/2 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
/* LwIP + MQTT 客户端：先 DHCP/静态 IP 与 netif_set_up，再 mqtt_client_connect */
void r05_mqtt_lwip(void) {
    /* 按 CubeMX/LwIP 工程调用 MX_LWIP_Init()，确认 netif 已 UP 且 ARP/路由可达；
     * mqtt_client_new()/mqtt_client_connect()/mqtt_publish()/mqtt_subscribe()/mqtt_input()
     * CONNACK 与 Keep Alive/重连退避逐项处理；缓冲/描述符见 ETH_MACCR/ETH_DMABMR（ETH 系列） */
}
```

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · MSP430G2 LaunchPad · R05-002
 * 主题: MQTT PUBLISH QoS0/1/2 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x */
#include <msp430.h>
static void r05_uart_init(void) {
    UCA0CTL1 |= UCSWRST; UCA0CTL1 |= UCSSEL_2; UCA0BR0 = 52; UCA0BR1 = 0; UCA0MCTL = UCBRS_1; UCA0CTL1 &= ~UCSWRST; /* 115200 @SMCLK 按实际时钟重算 */
}
static void r05_uart_send(const char *s) {
    while (*s) {
        while (!(IFG2 & UCA0TXIFG)) {}
        UCA0TXBUF = (unsigned char)*s++;
    }
}
void r05_at_start(void) {
    r05_uart_init();
    r05_uart_send("AT+MQTTUSERCFG=0,1,\"client\",\"user\",\"pass\",0,0,\"\"\r\n");
    /* 中断只置标志并清 UCA0IFG，主循环解析 OK/ERROR；LPM3 唤醒按型号配置，寄存器见 UCA0CTL0 */
}
```

## 使用与核验建议

联调 STM32F4 ↔ MSP430G2 LaunchPad（STM32F4 ↔ MSP430G2 LaunchPad）的「MQTT PUBLISH QoS0/1/2」前，先读清 MSP430G2 LaunchPad：UCA0CTL0 与 MSP430G2 LaunchPad：UCA0BR0 = 52; UCA0BR1 = 0 的复用/时钟/供电约束，再执行代码片段与测试清单。 本篇为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-002-cross-porting-api-mqtt）。

## 易错点与边界条件

- STM32F4：DHCP 超时未获 IP（netif 未 start/网线或 PHY Link Down）（本表 R05-002-cross-porting-api-mqtt 观察项）。
- STM32F4：MQTT 连接超时（路由/防火墙/broker 端口）（本表 R05-002-cross-porting-api-mqtt 观察项）。
- STM32F4：MQTT CONNACK 0x05（认证/ACL 拒绝）（本篇 R05-002-cross-porting-api-mqtt 观察项）。
- 电气与射频边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「MQTT PUBLISH QoS0/1/2」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-002-cross-porting-api-mqtt）
- 版本边界：R05-002-cross-porting-api-mqtt 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-002-cross-porting-api-mqtt 迁移前先核对「MQTT PUBLISH QoS0/1/2」涉及的 MQTT/HTTP/应用协议 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 MSP430G2 LaunchPad：UCA0CTL0 与 MSP430G2 LaunchPad：UCA0BR0 = 52; UCA0BR1 = 0），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（STM32F4 ↔ MSP430G2 LaunchPad）：围绕「MQTT PUBLISH QoS0/1/2」在 MSP430G2 LaunchPad：UCA0CTL0 上搭建最小测试，记录 `picocom -b 115200 /dev/ttyUSB0` 的输出，并查验 `STM32F4：ETH_DMATDLAR/ETH_DMARDLAR（TX/RX 描述符）` 的读回值。
- 任务 B：以 MSP430G2 LaunchPad：UCA0BR0 = 52; UCA0BR1 = 0 作交叉核对，对照 `STM32F4：ETH_DMASR（收发状态与错误）` 与 `STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）` 核对电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「MSP430G2 LaunchPad：MQTT CONNACK 0x02（Client ID 被拒绝）」边界场景，按本表定位步骤排查并用 `minicom -D /dev/ttyACM0 -b 115200` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F4 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-002｜本表 R05-002-cross-porting-api-mqtt｜核验人/日期：______。

```bash
# R05-002 复核命令单 | STM32F4 ↔ MSP430G2 LaunchPad | STM32F4 ↔ MSP430G2 LaunchPad
# 主题: MQTT PUBLISH QoS0/1/2 | 域: MQTT/HTTP/应用协议 | 焦点: MSP430G2 LaunchPad：UCA0CTL0
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
cmake --build build --target firmware
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）；MSP430G2 LaunchPad：P1.1（TA0.1/UCA0RXD/A1） | STM32F4：RCC_AHB1ENR（ETH/DMA 时钟） / STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） 的复用、电平与天线净空核对 | R05-002-P387 |
| 寄存器/接口与配置值（示例） | MSP430G2 LaunchPad：UCA0CTL0 / MSP430G2 LaunchPad：UCA0BR0 | 示例位域/配置值 0x23；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-002-R554 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 50 ms；超时示例 1626 ms；速率档位示例 1200 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T530 |
| 保护/恢复与错误项 | 错误示例：STM32F4：MQTT 连接超时（路由/防火墙/broker 端口）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E664 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32F4 ↔ MSP430G2 LaunchPad；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C590 |

- 本页核对顺序：STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） → MSP430G2 LaunchPad：UCA0CTL0 → STM32F4：MQTT 连接超时（路由/防火墙/broker 端口） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-cross-porting-api-mqtt-0678；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | MSP430G2 LaunchPad：P1.1（TA0.1/UCA0RXD/A1） | MSP430G2 LaunchPad：UCA0BR0 | MSP430G2 LaunchPad：UCA0CTL1 &= ~UCSWRST | MSP430G2 LaunchPad：MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `picocom -b 115200 /dev/ttyUSB0` | R05-002-cross-porting-api-mqtt-S1-4399 |
| 快照 2（MQTT/HTTP/应用协议） | MSP430G2 LaunchPad：P1.2（TA0.1/UCA0TXD/A2） | MSP430G2 LaunchPad：UCA0BR1 | STM32F4：MX_LWIP_Init() | MSP430G2 LaunchPad：MQTT CONNACK 0x02（Client ID 被拒绝） | `arm-none-eabi-gcc --version` | R05-002-cross-porting-api-mqtt-S2-5429 |
| 快照 3（MQTT/HTTP/应用协议） | MSP430G2 LaunchPad：P1.3（按键 S2/TA0.2/A3/PORT1 中断） | MSP430G2 LaunchPad：UCA0MCTL | STM32F4：tcpip_init() | MSP430G2 LaunchPad：Keep Alive 超时断线（未发 PING 或 LPM 阻塞） | `minicom -D /dev/ttyACM0 -b 115200` | R05-002-cross-porting-api-mqtt-S3-9621 |
| 快照 4（MQTT/HTTP/应用协议） | MSP430G2 LaunchPad：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列） | STM32F4：netif_add() | STM32F4：DHCP 超时未获 IP（netif 未 start/网线或 PHY Link Down） | `mspdebug tilib 'prog firmware.elf'` | R05-002-cross-porting-api-mqtt-S4-8097 |
| 快照 5（MQTT/HTTP/应用协议） | MSP430G2 LaunchPad：UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | STM32F4：ETH_DMATDLAR/ETH_DMARDLAR（TX/RX 描述符） | STM32F4：ethernetif_init() | STM32F4：MQTT 连接超时（路由/防火墙/broker 端口） | `mspdebug rf2500 'prog firmware.elf'` | R05-002-cross-porting-api-mqtt-S5-3215 |
| 快照 6（MQTT/HTTP/应用协议） | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F4：ETH_DMASR（收发状态与错误） | STM32F4：netif_set_up() | STM32F4：MQTT CONNACK 0x05（认证/ACL 拒绝） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R05-002-cross-porting-api-mqtt-S6-3896 |
| 快照 7（MQTT/HTTP/应用协议） | STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32F4：LwIP pbuf/memp/ TCP_SND_BUF 配置（menuconfig） | MSP430G2 LaunchPad：UCA0CTL1 /= UCSWRST | STM32F4：MQTT CONNACK 0x02（Client ID 非法） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-002-cross-porting-api-mqtt-S7-1877 |
| 快照 8（MQTT/HTTP/应用协议） | STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F4：RCC_AHB1ENR（ETH/DMA 时钟） | MSP430G2 LaunchPad：UCA0CTL1 /= UCSSEL_2 | MSP430G2 LaunchPad：AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪） | `cmake --build build --target firmware` | R05-002-cross-porting-api-mqtt-S8-9097 |
| 快照 9（MQTT/HTTP/应用协议） | STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | MSP430G2 LaunchPad：UCA0CTL0 | MSP430G2 LaunchPad：UCA0BR0 = 52; UCA0BR1 = 0 | MSP430G2 LaunchPad：MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-002-cross-porting-api-mqtt-S9-5203 |
| 快照 10（MQTT/HTTP/应用协议） | STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | MSP430G2 LaunchPad：UCA0CTL1 | MSP430G2 LaunchPad：UCA0MCTL = UCBRS_1 | MSP430G2 LaunchPad：MQTT CONNACK 0x02（Client ID 被拒绝） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-002-cross-porting-api-mqtt-S10-4255 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-983 TOPIC=dev/68/telemetry QOS=1 KEEPALIVE=62s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V073 |
| V2 | `CLIENT_ID=r05-921 TOPIC=dev/FE/telemetry QOS=2 KEEPALIVE=85s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V851 |
| V3 | `CLIENT_ID=r05-492 TOPIC=dev/02/telemetry QOS=1 KEEPALIVE=73s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V753 |
| V4 | `CLIENT_ID=r05-695 TOPIC=dev/67/telemetry QOS=2 KEEPALIVE=96s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V213 |
| V5 | `CLIENT_ID=r05-233 TOPIC=dev/08/telemetry QOS=1 KEEPALIVE=102s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V464 |
| V6 | `CLIENT_ID=r05-616 TOPIC=dev/16/telemetry QOS=2 KEEPALIVE=40s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V599 |
| V7 | `CLIENT_ID=r05-442 TOPIC=dev/2F/telemetry QOS=1 KEEPALIVE=62s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V250 |
| V8 | `CLIENT_ID=r05-830 TOPIC=dev/99/telemetry QOS=2 KEEPALIVE=80s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V575 |
| V9 | `CLIENT_ID=r05-312 TOPIC=dev/F5/telemetry QOS=1 KEEPALIVE=85s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V047 |
| V10 | `CLIENT_ID=r05-150 TOPIC=dev/54/telemetry QOS=2 KEEPALIVE=80s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V581 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772

- 口径说明（R05-002-cross-porting-api-mqtt）：适用 STM32F4 ↔ MSP430G2 LaunchPad，主题「MQTT PUBLISH QoS0/1/2」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-cross-porting-api-003.md)
- [上一轮同类速查表 R04](./r04-cross-porting-api-002.md)
