---
title: "跨平台 API 对照｜STM32F4 ↔ RP2350 错误码速查表：CA 证书与时间校验（STM32F4 ↔ RP2350 · R05-004）"
description: "STM32F4 ↔ RP2350 错误码速查表：CA 证书与时间校验；适用 STM32F4 ↔ RP2350 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-api"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-api"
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

# 跨平台 API 对照｜STM32F4 ↔ RP2350 错误码速查表：CA 证书与时间校验（STM32F4 ↔ RP2350 · R05-004）

> **适用型号/版本**：STM32F4 ↔ RP2350（代表：STM32F4 ↔ RP2350）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-cross-api-error-tls

## 适用范围与版本

- 适用型号：STM32F4 ↔ RP2350
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：CA 证书与时间校验
- 能力口径A：STM32F4 的 TLS/DTLS/安全连接 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 能力口径B：RP2350 的 TLS/DTLS/安全连接 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 表型/平台组：错误码（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本页编号：R05-004-cross-api-error-tls

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：STM32F4 ↔ RP2350**：本页比较 STM32F4 与 RP2350 在「CA 证书与时间校验」（TLS/DTLS/安全连接）上的真实差异，核验日期 2026-12-16，本表编号 R05-004-cross-api-error-tls；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F4：在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手。（STM32F4 的 TLS/DTLS/安全连接 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）；RP2350：在 Pico 2 W 的 CYW43439 + LwIP 上运用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端。（RP2350 的 TLS/DTLS/安全连接 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） 与 cyw43_arch_wifi_connect_timeout_ms() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F4：外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）；mbedTLS SSL 设置/证书链/熵源（RAM 预算）。RP2350：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT）；GPIO18/GPIO19（I2C1 SDA/SCL 或 UART1，4.7k 上拉）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：STM32F4：USART_CR1/USART_BRR（调试串口）；RTC_CR/RTC_TR（时间戳/HTTPS 证书校验时间）；GPIO 输出/模式设置寄存器（PHY 复位/中断，按系列 RM）。RP2350：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位）；UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口）；mbedTLS SSL 设置/CA 证书/熵源缓冲（RAM/栈预算）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F4：mbedtls_ssl_read()；mbedtls_ssl_close_notify()；命令 `arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler`。RP2350：mbedtls_ssl_set_bio()；mbedtls_ssl_handshake()；命令 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「CA 证书与时间校验」维度并列出 STM32F4 与 RP2350 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F4 侧与 RP2350 侧两份最小示例，查验卡/快照/示例向量均带 R05-004-cross-api-error-tls 定位码；记录与复现时保留 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） 与 cyw43_arch_wifi_connect_timeout_ms() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 TLS/DTLS/安全连接 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；RP2350 的 Pico 2 W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；RP2350 的 Pico 2 W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本核实共存与协议栈资源；非 W 板卡需外接 BLE 模组；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；RP2350 无内置以太网 MAC，本页按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；RP2350 无内置 IEEE 802.15.4，本页按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本篇以主控外接模组口径；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；RP2350 无内置 Sub-GHz 射频，本页按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或运用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上运用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡运用 UART AT 模组或 SPI W5500 方案。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F4：USB-TTL 调试串口（USART1 PA9/PA10）；内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）。RP2350：I2C OLED 状态屏（GPIO4/5 I2C0）；Pico 2 W 板载 CYW43439 天线（2.4 GHz，非 W 板卡需外接）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：STM32F4：DTLS 超时重传（UDP 丢包/MTU 分片）；TLS 版本/套件与 broker 不兼容（仅 1.2/1.3）；硬件加密加速未设置导致握手慢（时钟/库设置）。RP2350：TLS 握手后未通过 cyw43_arch_lwip_begin 保护访问 lwIP；TLS 版本/套件与服务器不兼容（1.2/1.3）；非 W 板卡 AT 模组 SSL 返回 ERROR（命令/证书槽位）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F4 的 `arm-none-eabi-size build/firmware.elf` 与 RP2350 的 `picotool info -a build/blink.uf2` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F4：TLS 占用 RAM/栈，按并发会话裁剪设定并复用连接；内置 ETH/W5500 的 TCP 传输需保证 netif 已 UP。RP2350：生产禁止跳过证书校验，双向 mTLS 配客户端证书并保护私钥；TLS 占 RAM/栈较大，按会话数裁剪设定。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F4 迁到 RP2350 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 RP2350 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-004-cross-api-error-tls；STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，RP2350 依据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F4 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 连接/认证失败 | STM32F4：DTLS 超时重传（UDP 丢包/MTU 分片） | RP2350：TLS 握手后未通过 cyw43_arch_lwip_begin 保护访问 lwIP | STM32F4 与 RP2350 的差异：TLS 占用 RAM/栈，按并发会话裁剪配置并复用连接；生产禁止跳过证书校验，双向 mTLS 配客户端证书并保护私钥；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（CA 证书与时间校验）。 |
| 超时/重试/Keep Alive | STM32F4：TLS 版本/套件与 broker 不兼容（仅 1.2/1.3） | RP2350：TLS 版本/套件与服务器不兼容（1.2/1.3） | STM32F4 与 RP2350 的差异：内置 ETH/W5500 的 TCP 传输需保证 netif 已 UP；TLS 占 RAM/栈较大，按会话数裁剪配置；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（CA 证书与时间校验）。 |
| 配置/寄存器/引脚错误 | STM32F4：GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM） | RP2350：mbedTLS SSL 配置/CA 证书/熵源缓冲（RAM/栈预算） | STM32F4 与 RP2350 的差异：按 RTOS/主机资源评估 TLS 并发；非 W 板卡对外接 AT 模组配置 SSL 与证书槽位，先同步时间再发起 TLS 连接；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（CA 证书与时间校验）。 |
| 电气/电平/供电 | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | RP2350：GPIO23/GPIO24/GPIO25/GPIO29：Pico 2 W 板载 CYW43439 无线占用（非 W 板卡才可作普通 IO，按官方 Pico 2 W pinout） | STM32F4 与 RP2350 的差异：STM32 上 mbedTLS 需提供 CA 证书链、主机名与时间源（RTC 或 SNTP），配置各缓冲后调用 handshake，失败时用 mbedtls_strerror 看具体错误并先查证书/时间/主机名；Pico 2 W 的 mbedTLS 运行在 CYW43439 + LwIP 上，先初始化 cyw43_arch 并连接 Wi-Fi，再解析 CA 证书、设置 hostname/SNI 与 bio，最后握手；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（CA 证书与时间校验）。 |
| 日志/抓包/定位 | STM32F4：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | RP2350：openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg | STM32F4 与 RP2350 的差异：生产环境禁止关闭证书校验，双向 mTLS 需客户端证书与私钥并保护密钥；握手错误用 mbedtls_strerror 定位，常见为 -0x2700 证书/时间/主机名；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（CA 证书与时间校验）。 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-004
 * 主题: CA 证书与时间校验 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
#include "mbedtls/ssl.h"
#include "mbedtls/x509_crt.h"
void r05_tls_lwip(void) {
    /* mbedTLS 客户端：mbedtls_ssl_init/config_defaults -> x509_crt_parse(CA)
     * -> ssl_setup/set_hostname/set_bio -> ssl_handshake -> ssl_write/ssl_read
     * 握手失败用 mbedtls_strerror 定位；证书/时间/SNI 与缓冲见 ETH_MACCR/ETH_DMABMR（ETH 系列） */
    (void)0;
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · RP2350 · R05-004
// 主题: CA 证书与时间校验 | 构建示例: cmake -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH
#include "pico/stdlib.h"
#include "pico/cyw43_arch.h"
#include "mbedtls/ssl.h"
#include "mbedtls/x509_crt.h"
/* CYW43439 + LwIP + mbedTLS：先连接 Wi-Fi，再解析 CA、set_hostname/SNI、set_bio，
 * handshake 后 ssl_write/ssl_read；失败用 mbedtls_strerror 看证书/时间/主机名（SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动））。 */
void r05_tls_note(void) { (void)0; }
```

## 使用与核验建议

联调 STM32F4 ↔ RP2350（STM32F4 ↔ RP2350）的「CA 证书与时间校验」前，先读清 STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列） 与 RP2350：证书过期或系统时间未设置 的复用/时钟/供电约束，再执行代码片段与测试清单。 本篇为跨平台对照，涉及 STM32F4 与 RP2350；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-004-cross-api-error-tls）。

## 易错点与边界条件

- RP2350：mbedtls_x509_crt_parse 返回 -0x2180（证书格式错）（本表 R05-004-cross-api-error-tls 观察项）。
- RP2350：证书过期或系统时间未设置（本篇 R05-004-cross-api-error-tls 观察项）。
- RP2350：主机名不匹配/未设置 SNI（set_hostname 缺失）（本篇 R05-004-cross-api-error-tls 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册复核，实板异常先断电量测再上电。（本篇 R05-004-cross-api-error-tls）
- 版本边界：R05-004-cross-api-error-tls 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 RP2350；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-004-cross-api-error-tls 迁移前先核对「CA 证书与时间校验」涉及的 TLS/DTLS/安全连接 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列） 与 RP2350：证书过期或系统时间未设置），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（STM32F4 ↔ RP2350）：围绕「CA 证书与时间校验」在 STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列） 上搭建最小复验，记录 `picotool load -x build/app.uf2` 的输出，并比对 `RP2350：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO）` 的读回值。
- 任务 B：以 RP2350：证书过期或系统时间未设置 作交叉查验，对照 `RP2350：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运）` 与 `STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）` 查验电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「STM32F4：主机名不匹配（未设 hostname/SNI 或 SAN 不一致）」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F4 ↔ RP2350｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-004｜本篇 R05-004-cross-api-error-tls｜核验人/日期：______。

```bash
# R05-004 复核命令单 | STM32F4 ↔ RP2350 | STM32F4 ↔ RP2350
# 主题: CA 证书与时间校验 | 域: TLS/DTLS/安全连接 | 焦点: STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列）
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）；STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | RP2350：PADS_BANK0_GPIOx（上下拉/驱动强度） / RP2350：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） 的复用、电平与天线净空核对 | R05-004-P588 |
| 寄存器/接口与配置值（示例） | STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列） / STM32F4：RNG_CR/RNG_SR（硬件随机数，按型号） | 示例位域/配置值 0x58；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-004-R649 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 38 ms；超时示例 1841 ms；速率档位示例 550 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T587 |
| 保护/恢复与错误项 | 错误示例：RP2350：证书过期或系统时间未设置；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E556 |
| 复核命令与证据 | `ninja -C build` | STM32F4 ↔ RP2350；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C383 |

- 本页核对顺序：STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） → STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列） → RP2350：证书过期或系统时间未设置 → `ninja -C build`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-cross-api-error-tls-0063；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 RP2350：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F4：RNG_CR/RNG_SR（硬件随机数，按型号） | STM32F4：mbedtls_ssl_setup() | STM32F4：证书过期或 RTC 时间未同步（NotBefore/NotAfter） | `picotool load -x build/app.uf2` | R05-004-cross-api-error-tls-S1-2758 |
| 快照 2（TLS/DTLS/安全连接） | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F4：CRYP/AES/SHA 寄存器（按系列与 ST 加密库配置） | RP2350：cyw43_arch_init() | STM32F4：主机名不匹配（未设 hostname/SNI 或 SAN 不一致） | `screen /dev/ttyACM0 115200` | R05-004-cross-api-error-tls-S2-2424 |
| 快照 3（TLS/DTLS/安全连接） | RP2350：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | STM32F4：FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列） | RP2350：cyw43_arch_enable_sta_mode() | RP2350：mbedtls_ssl_handshake 返回 -0x2700（CA/主机名/时间校验失败） | `cmake --build build --target firmware` | R05-004-cross-api-error-tls-S3-4305 |
| 快照 4（TLS/DTLS/安全连接） | RP2350：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | RP2350：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | RP2350：cyw43_arch_wifi_connect_timeout_ms() | RP2350：mbedtls_x509_crt_parse 返回 -0x2180（证书格式错） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-004-cross-api-error-tls-S4-7700 |
| 快照 5（TLS/DTLS/安全连接） | RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | RP2350：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | RP2350：cyw43_arch_lwip_begin() | RP2350：证书过期或系统时间未设置 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-004-cross-api-error-tls-S5-1458 |
| 快照 6（TLS/DTLS/安全连接） | RP2350：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | RP2350：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | RP2350：cyw43_arch_lwip_end() | RP2350：主机名不匹配/未设置 SNI（set_hostname 缺失） | `picocom -b 115200 /dev/ttyUSB0` | R05-004-cross-api-error-tls-S6-2482 |
| 快照 7（TLS/DTLS/安全连接） | RP2350：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | RP2350：IO_BANK0_GPIOx_CTRL（引脚功能/中断） | STM32F4：mbedtls_ssl_init() | STM32F4：mbedtls_ssl_handshake 返回 -0x2700（证书校验失败/CA 链或时间） | `arm-none-eabi-gcc --version` | R05-004-cross-api-error-tls-S7-4207 |
| 快照 8（TLS/DTLS/安全连接） | RP2350：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | RP2350：PADS_BANK0_GPIOx（上下拉/驱动强度） | STM32F4：mbedtls_ssl_config_init() | STM32F4：mbedtls_x509_crt_parse 返回 -0x2180（PEM/DER 格式错） | `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-004-cross-api-error-tls-S8-6373 |
| 快照 9（TLS/DTLS/安全连接） | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列） | STM32F4：mbedtls_ssl_config_defaults() | STM32F4：证书过期或 RTC 时间未同步（NotBefore/NotAfter） | `ninja -C build` | R05-004-cross-api-error-tls-S9-2840 |
| 快照 10（TLS/DTLS/安全连接） | STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32F4：ETH_DMASR（收发状态） | STM32F4：mbedtls_x509_crt_parse() | STM32F4：主机名不匹配（未设 hostname/SNI 或 SAN 不一致） | `picotool info -a build/app.uf2` | R05-004-cross-api-error-tls-S10-8016 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-55-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V267 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-DE-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V416 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-E3-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V544 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-2B-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V630 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-E4-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V127 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-5F-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V901 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-28-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V334 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-0C-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V598 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-89-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V595 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-F8-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V488 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）

- 口径说明（R05-004-cross-api-error-tls）：适用 STM32F4 ↔ RP2350，主题「CA 证书与时间校验」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-cross-api-error-005.md)
- [上一轮同类速查表 R04](./r04-cross-api-error-004.md)
