---
title: "跨平台移植指南+验证清单｜STM32F4 ↔ RP2350 错误码速查表：PoE 供电与隔离（STM32F4 ↔ RP2350 · R05-007）"
description: "STM32F4 ↔ RP2350 错误码速查表：PoE 供电与隔离；适用 STM32F4 ↔ RP2350 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-porting"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜STM32F4 ↔ RP2350 错误码速查表：PoE 供电与隔离（STM32F4 ↔ RP2350 · R05-007）

> **适用型号/版本**：STM32F4 ↔ RP2350（代表：STM32F4 ↔ RP2350）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-cross-porting-error-ethernet

## 适用范围与版本

- 适用型号：STM32F4 ↔ RP2350
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：PoE 供电与隔离
- 能力口径A：STM32F4 的 以太网/LwIP 按片内/原生协议栈口径（以太网/LwIP 的实例与版本以页首 SDK/手册为准）。
- 能力口径B：RP2350 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：错误码（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本页编号：R05-007-cross-porting-error-ethernet

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+测试清单：STM32F4 ↔ RP2350**：本页比较 STM32F4 与 RP2350 在「PoE 供电与隔离」（以太网/LwIP）上的真实差异，核验日期 2026-12-16，本篇编号 R05-007-cross-porting-error-ethernet；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F4：内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置。（STM32F4 的 以太网/LwIP 按片内/原生协议栈口径（以太网/LwIP 的实例与版本以页首 SDK/手册为准）。）；RP2350：无内置以太网 MAC，本页按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO。（RP2350 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 PA13/PA14（SWDIO/SWCLK） 与 gpio_set_irq_enabled_with_callback() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F4：3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）；外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）。RP2350：GPIO23/GPIO24/GPIO25/GPIO29：Pico 2 W 板载 CYW43439 无线占用（非 W 板卡才可作普通 IO，按官方 Pico 2 W pinout）；GPIO26–GPIO29（ADC0–ADC3 模拟输入，按板卡封装）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：STM32F4：ETH_MACMDIODR；ETH_DMABMR；ETH_DMATDLAR。RP2350：SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR；GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，按板级分配）；IO_BANK0_GPIOx_CTRL/PADS_BANK0_GPIOx（CS/INT/RST 与上下拉）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F4：MX_LWIP_Init()；tcpip_init()；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`。RP2350：spi_read_blocking()；gpio_init()；命令 `picotool reboot -u`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「PoE 供电与隔离」维度并列出 STM32F4 与 RP2350 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F4 侧与 RP2350 侧两份最小示例，复核卡/快照/示例向量均带 R05-007-cross-porting-error-ethernet 定位码；评审与测试时重点看 PA13/PA14（SWDIO/SWCLK） 与 gpio_set_irq_enabled_with_callback() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 以太网/LwIP 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；RP2350 的 Pico 2 W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；RP2350 的 Pico 2 W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本查明共存与协议栈资源；非 W 板卡需外接 BLE 模组；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；RP2350 无内置 IEEE 802.15.4，本篇按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本篇以主控外接模组口径；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；RP2350 无内置 Sub-GHz 射频，本篇按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或采用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上采用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上采用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡采用 UART AT 模组或 SPI W5500 方案。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F4：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。RP2350：SX1262 LoRa 模组（SPI0/SPI1 + RESET/BUSY/DIO1）；I2C OLED 状态屏（GPIO4/5 I2C0）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：STM32F4：HardFault（PHY 寄存器空指针/描述符非对齐/栈溢出）；TCP 连接超时（ARP 失败/防火墙/端口未监听）；LwIP ERR_MEM（pbuf/memp 堆不足）。RP2350：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）；SPI0 时钟/模式不对导致读写错位（CPOL/CPHA/波特率）；W5500 复位未完成或 PHY Link Down（网线/变压器）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F4 的 `arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler` 与 RP2350 的 `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F4：ETH DMA 描述符与缓冲需对齐并注意 Cache 维护（带 D-Cache 的 H7/H5 等系列），PHY 地址与复位时序按原理图查明；LwIP 的 DHCP/静态 IP、MAC 地址与 netif 状态需初始化顺序正确，调试先看 PHY 链路与 ARP 再看 TCP/TLS。RP2350：W5500 CS 事务全程拉低、INT 接 GPIO 边沿中断并清 Sn_IR，RST 复位后等待 PHY Link；网络参数写 SIPR/子网/网关与 Socket 端口/模式。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F4 迁到 RP2350 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 RP2350 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-007-cross-porting-error-ethernet；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，RP2350 根据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F4 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 连接/认证失败 | STM32F4：HardFault（PHY 寄存器空指针/描述符非对齐/栈溢出） | RP2350：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | STM32F4 与 RP2350 的差异：ETH DMA 描述符与缓冲需对齐并注意 Cache 维护（带 D-Cache 的 H7/H5 等系列），PHY 地址与复位时序按原理图确认；W5500 CS 事务全程拉低、INT 接 GPIO 边沿中断并清 Sn_IR，RST 复位后等待 PHY Link；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（PoE 供电与隔离）。 |
| 超时/重试/Keep Alive | STM32F4：TCP 连接超时（ARP 失败/防火墙/端口未监听） | RP2350：SPI0 时钟/模式不对导致读写错位（CPOL/CPHA/波特率） | STM32F4 与 RP2350 的差异：LwIP 的 DHCP/静态 IP、MAC 地址与 netif 状态需初始化顺序正确，调试先看 PHY 链路与 ARP 再看 TCP/TLS；网络参数写 SIPR/子网/网关与 Socket 端口/模式；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（PoE 供电与隔离）。 |
| 配置/寄存器/引脚错误 | STM32F4：ETH_DMATDLAR | RP2350：IO_BANK0_GPIOx_CTRL/PADS_BANK0_GPIOx（CS/INT/RST 与上下拉） | STM32F4 与 RP2350 的差异：吞吐测试关注描述符数量与 pbuf 配置；LwIP 接入时需实现 W5500 驱动与 netif 并保证收包中断/轮询及时，非 W 板卡若使用 GPIO23/24/25/29 的 SPI 引脚需避开板载无线占用（按板卡）；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（PoE 供电与隔离）。 |
| 电气/电平/供电 | STM32F4：ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） | RP2350：3V3/VSYS/VBUS/GND（CYW43439 与模组峰值电流需 3.3V 余量与 10uF+100nF 去耦） | STM32F4 与 RP2350 的差异：RMII 模式下 REF_CLK 为 50 MHz（由 PHY 或 MCU 输出，按板卡选择），TX/RX 差分对 100 Ω 走线并靠近 PHY，MDIO/MDC 上拉按 PHY 手册；Pico 系列 SPI0 使用 GPIO6–9（SCK/MISO/MOSI/CS，按官方 pinout 与板级确认），SPI 模式 0 先以 10–20 MHz 验证 W5500 版本寄存器再提高；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（PoE 供电与隔离）。 |
| 日志/抓包/定位 | STM32F4：cmake --build build --target firmware | RP2350：minicom -D /dev/ttyACM0 -b 115200 | STM32F4 与 RP2350 的差异：ETH DMA 描述符与缓冲需对齐并注意 Cache 维护（带 D-Cache 的 H7/H5 等系列），PHY 地址与复位时序按原理图确认；W5500 CS 事务全程拉低、INT 接 GPIO 边沿中断并清 Sn_IR，RST 复位后等待 PHY Link；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（PoE 供电与隔离）。 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-007
 * 主题: PoE 供电与隔离 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
/* 内置 ETH MAC + RMII + LwIP：先确认 50MHz REF_CLK、PHY 复位/地址与自协商 */
void r05_eth_start(void) {
    /* 按 CubeMX 生成的 MX_ETH_Init()/MX_LWIP_Init() 顺序调用：
     * HAL_ETH_Init() -> HAL_ETH_Start() -> netif_add()/netif_set_up() -> dhcp_start()
     * 失败先看 ETH_DMASR 与 PHY Link；描述符/缓冲对齐与 Cache 维护按 ETH_MACCR 处理 */
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · RP2350 · R05-007
// 主题: PoE 供电与隔离 | 构建示例: cmake -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH
// 外接 W5500（SPI0 GPIO6–9；CS/INT/RST 独立 GPIO，SPI 模式 0）
#include "pico/stdlib.h"
#include "hardware/spi.h"
#include "hardware/gpio.h"
void r05_w5500_probe(void) {
    spi_init(spi0, 10 * 1000 * 1000);
    gpio_set_function(6, GPIO_FUNC_SPI); gpio_set_function(7, GPIO_FUNC_SPI);
    gpio_set_function(8, GPIO_FUNC_SPI); gpio_init(9); gpio_set_dir(9, GPIO_OUT);
    uint8_t cmd[3] = {0x00, 0x00, 0x00};
    spi_write_blocking(spi0, cmd, sizeof(cmd));
    // 读 VERSIONR 应为 0x04；失败查 MISO/CS/供电/电平，Socket 流程见 SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR
}
```

## 使用与核验建议

围绕 STM32F4 ↔ RP2350 的「PoE 供电与隔离」，先在实板或仿真中测试 STM32F4：ETH_MACFFR，再对照 RP2350：SPI0 时钟/模式不对导致读写错位（CPOL/CPHA/波特率） 与下方表格完成无线/网络链路复核。 本篇为跨平台对照，涉及 STM32F4 与 RP2350；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-007-cross-porting-error-ethernet）。

## 易错点与边界条件

- STM32F4：HAL_ETH_Init 返回 HAL_ERROR（RMII 50 MHz 时钟/PHY 复位/引脚 AF 错）（本篇 R05-007-cross-porting-error-ethernet 观察项）。
- STM32F4：PHY Link Down（网线/变压器/自协商/PHY 地址错）（本表 R05-007-cross-porting-error-ethernet 观察项）。
- STM32F4：ETH_DMASR 置 RBU/TBU（DMA 描述符所有权/缓冲地址错）（本篇 R05-007-cross-porting-error-ethernet 观察项）。
- 电气与射频边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「PoE 供电与隔离」结果，超出本表手册范围的操作不得作为量产根据。（本表 R05-007-cross-porting-error-ethernet）
- 版本边界：R05-007-cross-porting-error-ethernet 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 RP2350；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-007-cross-porting-error-ethernet 迁移前先核对「PoE 供电与隔离」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STM32F4：ETH_MACFFR 与 RP2350：SPI0 时钟/模式不对导致读写错位（CPOL/CPHA/波特率）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（STM32F4 ↔ RP2350）：围绕「PoE 供电与隔离」在 STM32F4：ETH_MACFFR 上搭建最小复验，记录 `picotool info -a build/app.uf2` 的输出，并复核 `RP2350：SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR` 的读回值。
- 任务 B：以 RP2350：SPI0 时钟/模式不对导致读写错位（CPOL/CPHA/波特率） 作交叉核对，对照 `RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，按板级分配）` 与 `STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）` 核对电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「RP2350：W5500 复位未完成或 PHY Link Down（网线/变压器）」边界场景，按本篇定位步骤排查并用 `screen /dev/ttyACM0 115200` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F4 ↔ RP2350｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：以太网/LwIP（交叉八类）｜R05-007｜本篇 R05-007-cross-porting-error-ethernet｜核验人/日期：______。

```bash
# R05-007 复核命令单 | STM32F4 ↔ RP2350 | STM32F4 ↔ RP2350
# 主题: PoE 供电与隔离 | 域: 以太网/LwIP | 焦点: STM32F4：ETH_MACFFR
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）；STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | RP2350：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT / RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） 的复用、电平与天线净空核对 | R05-007-P930 |
| 寄存器/接口与配置值（示例） | RP2350：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI0 时钟/复位） / STM32F4：ETH_MACFFR | 示例位域/配置值 0x1B；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-007-R064 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 57 ms；超时示例 1823 ms；速率档位示例 350 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T259 |
| 保护/恢复与错误项 | 错误示例：STM32F4：PHY Link Down（网线/变压器/自协商/PHY 地址错）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E654 |
| 复核命令与证据 | `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | STM32F4 ↔ RP2350；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C095 |

- 本页核对顺序：STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） → RP2350：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI0 时钟/复位） → STM32F4：PHY Link Down（网线/变压器/自协商/PHY 地址错） → `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-cross-porting-error-ethernet-7173；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32F4：ETH_MACFFR | STM32F4：HAL_ETH_TransmitFrame() | RP2350：SPI0 时钟/模式不对导致读写错位（CPOL/CPHA/波特率） | `picotool info -a build/app.uf2` | R05-007-cross-porting-error-ethernet-S1-5586 |
| 快照 2（以太网/LwIP） | STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F4：ETH_MACMDIOAR | STM32F4：HAL_ETH_GetReceivedFrame() | RP2350：W5500 复位未完成或 PHY Link Down（网线/变压器） | `picotool load -x build/app.uf2` | R05-007-cross-porting-error-ethernet-S2-8132 |
| 快照 3（以太网/LwIP） | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F4：ETH_MACMDIODR | RP2350：spi_init() | RP2350：Socket 打开失败（Sn_CR 未清/端口被占用） | `screen /dev/ttyACM0 115200` | R05-007-cross-porting-error-ethernet-S3-5970 |
| 快照 4（以太网/LwIP） | RP2350：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | STM32F4：ETH_DMABMR | RP2350：spi_set_baudrate() | STM32F4：HAL_ETH_Init 返回 HAL_ERROR（RMII 50 MHz 时钟/PHY 复位/引脚 AF 错） | `cmake --build build --target firmware` | R05-007-cross-porting-error-ethernet-S4-8209 |
| 快照 5（以太网/LwIP） | RP2350：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | RP2350：SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR | RP2350：spi_write_blocking() | STM32F4：PHY Link Down（网线/变压器/自协商/PHY 地址错） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-007-cross-porting-error-ethernet-S5-8775 |
| 快照 6（以太网/LwIP） | RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，按板级分配） | RP2350：spi_read_blocking() | STM32F4：ETH_DMASR 置 RBU/TBU（DMA 描述符所有权/缓冲地址错） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-007-cross-porting-error-ethernet-S6-3250 |
| 快照 7（以太网/LwIP） | RP2350：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | RP2350：IO_BANK0_GPIOx_CTRL/PADS_BANK0_GPIOx（CS/INT/RST 与上下拉） | RP2350：gpio_init() | STM32F4：LwIP netif 未 UP（DHCP 超时/网关未开 DHCP） | `picocom -b 115200 /dev/ttyUSB0` | R05-007-cross-porting-error-ethernet-S7-5557 |
| 快照 8（以太网/LwIP） | RP2350：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | RP2350：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT | STM32F4：HAL_ETH_Init() | RP2350：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `arm-none-eabi-gcc --version` | R05-007-cross-porting-error-ethernet-S8-3425 |
| 快照 9（以太网/LwIP） | RP2350：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | RP2350：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI0 时钟/复位） | STM32F4：HAL_ETH_Start() | RP2350：SPI0 时钟/模式不对导致读写错位（CPOL/CPHA/波特率） | `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-007-cross-porting-error-ethernet-S9-7210 |
| 快照 10（以太网/LwIP） | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F4：ETH_MACCR | STM32F4：HAL_ETH_Start_IT() | RP2350：W5500 复位未完成或 PHY Link Down（网线/变压器） | `ninja -C build` | R05-007-cross-porting-error-ethernet-S10-8441 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:85:3E IP=192.168.10.181 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V971 |
| V2 | `MAC=02:00:00:00:93:34 IP=192.168.10.98 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V875 |
| V3 | `MAC=02:00:00:00:35:A5 IP=192.168.10.179 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V710 |
| V4 | `MAC=02:00:00:00:04:90 IP=192.168.10.40 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V915 |
| V5 | `MAC=02:00:00:00:F3:54 IP=192.168.10.203 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V512 |
| V6 | `MAC=02:00:00:00:06:BA IP=192.168.10.112 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V640 |
| V7 | `MAC=02:00:00:00:20:10 IP=192.168.10.198 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V703 |
| V8 | `MAC=02:00:00:00:C8:16 IP=192.168.10.122 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V293 |
| V9 | `MAC=02:00:00:00:98:74 IP=192.168.10.73 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V297 |
| V10 | `MAC=02:00:00:00:F7:34 IP=192.168.10.142 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V822 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）

- 口径说明（R05-007-cross-porting-error-ethernet）：适用 STM32F4 ↔ RP2350，主题「PoE 供电与隔离」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-008（同系列同表型）](./r05-cross-porting-error-008.md)
- [上一轮同类速查表 R04](./r04-cross-porting-error-007.md)
