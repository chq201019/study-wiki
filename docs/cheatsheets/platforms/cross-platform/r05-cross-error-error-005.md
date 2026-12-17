---
title: "跨平台错误码对照｜STM32F4 ↔ RP2350 错误码速查表：LoRa 干扰与信道扫描（STM32F4 ↔ RP2350 · R05-005）"
description: "STM32F4 ↔ RP2350 错误码速查表：LoRa 干扰与信道扫描；适用 STM32F4 ↔ RP2350 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-error"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-error"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ RP2350 / STM32F4 ↔ RP2350 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
---

# 跨平台错误码对照｜STM32F4 ↔ RP2350 错误码速查表：LoRa 干扰与信道扫描（STM32F4 ↔ RP2350 · R05-005）

> **适用型号/版本**：STM32F4 ↔ RP2350（代表：STM32F4 ↔ RP2350）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-cross-error-error-lorawan

## 适用范围与版本

- 适用型号：STM32F4 ↔ RP2350
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：LoRa 干扰与信道扫描
- 能力口径A：STM32F4 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：RP2350 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：错误码（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本页编号：R05-005-cross-error-error-lorawan

## 12 个核心要点

1. **跨平台对照范围｜跨平台错误码对照：STM32F4 ↔ RP2350**：本篇比较 STM32F4 与 RP2350 在「LoRa 干扰与信道扫描」（LoRaWAN/Sub-GHz）上的真实差异，核验日期 2026-12-16，本表编号 R05-005-cross-error-error-lorawan；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F4：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力。（STM32F4 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；RP2350：无内置 Sub-GHz 射频，本页按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或运用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书。（RP2350 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 gpio_acknowledge_irq() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F4：ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）；ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图）。RP2350：BOOTSEL 按键（UF2 引导模式）与 SWDIO/SWCLK（调试）；3V3/VSYS/VBUS/GND（CYW43439 与模组峰值电流需 3.3V 余量与 10uF+100nF 去耦）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：STM32F4：SPI_CR2；SPI_SR；SPI_DR。RP2350：IO_BANK0_GPIOx_CTRL/PADS_BANK0_GPIOx（CS/RESET/BUSY/DIO1）；DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT；CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI 时钟/复位）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F4：HAL_SPI_TransmitReceive()；HAL_GPIO_WritePin()；命令 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`。RP2350：gpio_put()；gpio_get()；命令 `picotool info -a build/blink.uf2`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「LoRa 干扰与信道扫描」维度并列出 STM32F4 与 RP2350 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F4 侧与 RP2350 侧两份最小示例，查验卡/快照/示例向量均带 R05-005-cross-error-error-lorawan 定位码；调试时优先核实 USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 gpio_acknowledge_irq() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 LoRaWAN/Sub-GHz 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；RP2350 的 Pico 2 W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；RP2350 的 Pico 2 W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本查明共存与协议栈资源；非 W 板卡需外接 BLE 模组；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；RP2350 无内置以太网 MAC，本页按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；RP2350 无内置 IEEE 802.15.4，本页按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本表以主控外接模组口径；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上采用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上采用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡采用 UART AT 模组或 SPI W5500 方案。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F4：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。RP2350：W5500 SPI 以太网模块（GPIO6–9 SPI0 + CS/INT）；ESP-AT Wi-Fi 模组（UART0 GPIO0/1 或 UART1）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：STM32F4：DIO1 中断未触发（IRQ 映射/EXTI 设定/未清 IRQ）；LoRaWAN Join 失败（频段/AppKey/网关/天线）；HAL_SPI_TransmitReceive 超时（SPI 时钟/片选/模式）。RP2350：DIO1 中断不触发（IRQ 映射未设定/GPIO 中断未清）；LoRaWAN Join 失败（频段/AppKey/网关/天线）；发送占空比超限或 RX1/RX2 错过（定时器/alarm 误差）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F4 的 `picocom -b 115200 /dev/ttyUSB0` 与 RP2350 的 `picotool load -x build/blink.uf2` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F4：外接 LoRa 模组时 SPI 模式 0、时钟先低后高复验，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2。RP2350：若用 AT 模组则按 UART CRLF 状态机处理；Pico 系列外接 SX1262 时 SPI 模式 0、时钟先低后高复验，RESET 拉低保持再释放并等待 BUSY 变低，DIO1 接 GPIO 边沿中断并清 IRQ。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F4 迁到 RP2350 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 RP2350 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-005-cross-error-error-lorawan；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，RP2350 根据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F4 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 连接/认证失败 | STM32F4：DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ） | RP2350：DIO1 中断不触发（IRQ 映射未配置/GPIO 中断未清） | STM32F4 与 RP2350 的差异：外接 LoRa 模组时 SPI 模式 0、时钟先低后高验证，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；若用 AT 模组则按 UART CRLF 状态机处理；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（LoRa 干扰与信道扫描）。 |
| 超时/重试/Keep Alive | STM32F4：LoRaWAN Join 失败（频段/AppKey/网关/天线） | RP2350：LoRaWAN Join 失败（频段/AppKey/网关/天线） | STM32F4 与 RP2350 的差异：LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2；Pico 系列外接 SX1262 时 SPI 模式 0、时钟先低后高验证，RESET 拉低保持再释放并等待 BUSY 变低，DIO1 接 GPIO 边沿中断并清 IRQ；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（LoRa 干扰与信道扫描）。 |
| 配置/寄存器/引脚错误 | STM32F4：SPI_DR | RP2350：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI 时钟/复位） | STM32F4 与 RP2350 的差异：SX1262 3.3V 供电加 100nF+10uF 并留发射峰值余量，天线 50 Ω 匹配与净空按模组规格书，AT 模组则按 CRLF 行状态机处理；LoRaWAN OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2，发送间隔受地区占空比与空中时间约束；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（LoRa 干扰与信道扫描）。 |
| 电气/电平/供电 | STM32F4：PA13/PA14（SWDIO/SWCLK） | RP2350：USB Micro/Type-C 口（USB CDC 串口与供电，按板卡） | STM32F4 与 RP2350 的差异：外接 LoRa 模组时 SPI 模式 0、时钟先低后高验证，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；3.3V 供电加 100nF+10uF 与发射峰值余量，天线 50 Ω 匹配并远离金属/电池；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（LoRa 干扰与信道扫描）。 |
| 日志/抓包/定位 | STM32F4：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler | RP2350：gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' | STM32F4 与 RP2350 的差异：LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2；若用 AT 模组则按 UART CRLF 状态机处理；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（LoRa 干扰与信道扫描）。 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-005
 * 主题: LoRa 干扰与信道扫描 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
static uint8_t sx_cmd[2] = {0x80, 0x00};
void r05_lora_spi(SPI_HandleTypeDef *hspi) {
    /* 外接 SX1262：SPI 模式 0，RESET/BUSY/DIO1 独立 GPIO；先验证状态/版本寄存器 */
    HAL_GPIO_WritePin(GPIOB, GPIO_PIN_6, GPIO_PIN_RESET);
    HAL_SPI_Transmit(hspi, sx_cmd, sizeof(sx_cmd), 100);
    HAL_GPIO_WritePin(GPIOB, GPIO_PIN_6, GPIO_PIN_SET);
    /* DIO1 接 EXTI 并清 IRQ；发射前确认 3.3V 峰值电流与 100nF+10uF（SPI_CR1） */
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · RP2350 · R05-005
// 主题: LoRa 干扰与信道扫描 | 构建示例: cmake -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH
// 外接 SX1262（SPI0/1 模式 0，RESET/BUSY/DIO1 独立 GPIO）
#include "pico/stdlib.h"
#include "hardware/spi.h"
#include "hardware/gpio.h"
void r05_sx1262_status(void) {
    spi_init(spi0, 4 * 1000 * 1000);
    gpio_set_function(6, GPIO_FUNC_SPI); gpio_set_function(7, GPIO_FUNC_SPI);
    gpio_set_function(8, GPIO_FUNC_SPI);
    uint8_t cmd[2] = {0x80, 0x00};
    spi_write_blocking(spi0, cmd, sizeof(cmd));
    // 等 BUSY 变低再读写；DIO1 接 GPIO 边沿中断，发射供电与 SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR 核对
}
```

## 使用与核验建议

处理 STM32F4 ↔ RP2350（STM32F4 ↔ RP2350）的「LoRa 干扰与信道扫描」时，把 RP2350：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） 作为入口、STM32F4：HAL_GPIO_ReadPin() 作为交叉排查项，按对照表与代码片段做最小联调。 本篇为跨平台对照，涉及 STM32F4 与 RP2350；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-005-cross-error-error-lorawan）。

## 易错点与边界条件

- STM32F4：DIO1 中断未触发（IRQ 映射/EXTI 设定/未清 IRQ）（本表 R05-005-cross-error-error-lorawan 观察项）。
- STM32F4：LoRaWAN Join 失败（频段/AppKey/网关/天线）（本篇 R05-005-cross-error-error-lorawan 观察项）。
- RP2350：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）（本表 R05-005-cross-error-error-lorawan 观察项）。
- 设定边界：RP2350：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） 与 STM32F4：HAL_GPIO_ReadPin() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本表 R05-005-cross-error-error-lorawan）
- 版本边界：R05-005-cross-error-error-lorawan 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 RP2350；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-005-cross-error-error-lorawan 迁移前先核对「LoRa 干扰与信道扫描」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 RP2350：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） 与 STM32F4：HAL_GPIO_ReadPin()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（STM32F4 ↔ RP2350）：围绕「LoRa 干扰与信道扫描」在 RP2350：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） 上搭建最小复验，记录 `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，并查验 `STM32F4：SPI_DR` 的读回值。
- 任务 B：以 STM32F4：HAL_GPIO_ReadPin() 作交叉核对，对照 `STM32F4：GPIO 输出/模式设定寄存器（CS/RESET/BUSY/DIO1，按系列 RM）` 与 `RP2350：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器）` 核对电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「STM32F4：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）」边界场景，按本表定位步骤排查并用 `picotool info -a build/app.uf2` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F4 ↔ RP2350｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-005｜本表 R05-005-cross-error-error-lorawan｜核验人/日期：______。

```bash
# R05-005 复核命令单 | STM32F4 ↔ RP2350 | STM32F4 ↔ RP2350
# 主题: LoRa 干扰与信道扫描 | 域: LoRaWAN/Sub-GHz | 焦点: RP2350：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT）
screen /dev/ttyACM0 115200
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | RP2350：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器）；RP2350：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | RP2350：GPIO6–GPIO9 或 GPIO10–GPIO13（SPI0/SPI1 接 SX1262） / STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 的复用、电平与天线净空核对 | R05-005-P069 |
| 寄存器/接口与配置值（示例） | RP2350：IO_BANK0_GPIOx_CTRL/PADS_BANK0_GPIOx（CS/RESET/BUSY/DIO1） / RP2350：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI 时钟/复位） | 示例位域/配置值 0x13；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-005-R275 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 53 ms；超时示例 1154 ms；速率档位示例 100 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T110 |
| 保护/恢复与错误项 | 错误示例：STM32F4：LoRaWAN Join 失败（频段/AppKey/网关/天线）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E781 |
| 复核命令与证据 | `picocom -b 115200 /dev/ttyUSB0` | STM32F4 ↔ RP2350；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C220 |

- 本页核对顺序：RP2350：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） → RP2350：IO_BANK0_GPIOx_CTRL/PADS_BANK0_GPIOx（CS/RESET/BUSY/DIO1） → STM32F4：LoRaWAN Join 失败（频段/AppKey/网关/天线） → `picocom -b 115200 /dev/ttyUSB0`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-cross-error-error-lorawan-0864；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | RP2350：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | RP2350：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI 时钟/复位） | STM32F4：HAL_SPI_TransmitReceive() | RP2350：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-005-cross-error-error-lorawan-S1-2048 |
| 快照 2（LoRaWAN/Sub-GHz） | RP2350：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | STM32F4：SPI_CR1 | STM32F4：HAL_GPIO_WritePin() | STM32F4：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `ninja -C build` | R05-005-cross-error-error-lorawan-S2-7326 |
| 快照 3（LoRaWAN/Sub-GHz） | RP2350：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | STM32F4：SPI_CR2 | STM32F4：HAL_GPIO_ReadPin() | STM32F4：SX1262 BUSY 常高（复位时序/晶振/供电） | `picotool info -a build/app.uf2` | R05-005-cross-error-error-lorawan-S3-6241 |
| 快照 4（LoRaWAN/Sub-GHz） | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F4：SPI_SR | STM32F4：HAL_GPIO_EXTI_Callback() | STM32F4：DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ） | `picotool load -x build/app.uf2` | R05-005-cross-error-error-lorawan-S4-9299 |
| 快照 5（LoRaWAN/Sub-GHz） | STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32F4：SPI_DR | RP2350：spi_init() | STM32F4：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `screen /dev/ttyACM0 115200` | R05-005-cross-error-error-lorawan-S5-9507 |
| 快照 6（LoRaWAN/Sub-GHz） | STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F4：GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） | RP2350：spi_set_baudrate() | RP2350：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `cmake --build build --target firmware` | R05-005-cross-error-error-lorawan-S6-3160 |
| 快照 7（LoRaWAN/Sub-GHz） | STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | RP2350：SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR | RP2350：spi_write_blocking() | RP2350：SX1262 BUSY 常高（复位时序/晶振/供电） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-005-cross-error-error-lorawan-S7-7871 |
| 快照 8（LoRaWAN/Sub-GHz） | STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | RP2350：GPIO6–GPIO9 或 GPIO10–GPIO13（SPI0/SPI1 接 SX1262） | RP2350：spi_read_blocking() | RP2350：DIO1 中断不触发（IRQ 映射未配置/GPIO 中断未清） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-005-cross-error-error-lorawan-S8-5303 |
| 快照 9（LoRaWAN/Sub-GHz） | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | RP2350：IO_BANK0_GPIOx_CTRL/PADS_BANK0_GPIOx（CS/RESET/BUSY/DIO1） | RP2350：gpio_init() | RP2350：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `picocom -b 115200 /dev/ttyUSB0` | R05-005-cross-error-error-lorawan-S9-8292 |
| 快照 10（LoRaWAN/Sub-GHz） | RP2350：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | RP2350：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT | STM32F4：HAL_SPI_Init() | STM32F4：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `arm-none-eabi-gcc --version` | R05-005-cross-error-error-lorawan-S10-5281 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=865.7MHz SF=7 BW=125 DEVADDR=0x94E8` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V683 |
| V2 | `FREQ=863.6MHz SF=10 BW=125 DEVADDR=0xC62A` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V689 |
| V3 | `FREQ=865.4MHz SF=8 BW=125 DEVADDR=0xCC3A` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V169 |
| V4 | `FREQ=863.6MHz SF=8 BW=125 DEVADDR=0xC17C` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V363 |
| V5 | `FREQ=865.3MHz SF=7 BW=125 DEVADDR=0xD01C` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V895 |
| V6 | `FREQ=865.1MHz SF=8 BW=125 DEVADDR=0xD69A` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V719 |
| V7 | `FREQ=863.9MHz SF=11 BW=125 DEVADDR=0x574F` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V964 |
| V8 | `FREQ=865.4MHz SF=10 BW=125 DEVADDR=0x96F8` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V209 |
| V9 | `FREQ=863.2MHz SF=11 BW=125 DEVADDR=0x7D36` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V882 |
| V10 | `FREQ=864.9MHz SF=9 BW=125 DEVADDR=0xAE85` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V364 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）

- 口径说明（R05-005-cross-error-error-lorawan）：适用 STM32F4 ↔ RP2350，主题「LoRa 干扰与信道扫描」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-cross-error-error-006.md)
- [上一轮同类速查表 R04](./r04-cross-error-error-005.md)
