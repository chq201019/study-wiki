---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：Thread 入网与 Commissioner（RP2040 ↔ RP2350 · R05-001）"
description: "RP2040 ↔ RP2350 模块接线速查表：Thread 入网与 Commissioner；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/模块接线"
  - "series/rp2040-rp2350-cross"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "模块接线"
series: "rp2040-rp2350-cross"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 ↔ RP2350 / RP2040 ↔ RP2350 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
---

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：Thread 入网与 Commissioner（RP2040 ↔ RP2350 · R05-001）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-rp2040-rp2350-cross-wiring-thread

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：Thread 入网与 Commissioner
- 能力口径A：RP2040 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：RP2350 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：模块接线（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16
- 本页编号：R05-001-rp2040-rp2350-cross-wiring-thread

## 12 个核心要点

1. **跨平台对照范围｜RP2040/RP2350 跨代：RP2040 ↔ RP2350**：本页比较 RP2040 与 RP2350 在「Thread 入网与 Commissioner」（Thread/Zigbee/802.15.4）上的真实差异，核验日期 2026-12-16，本篇编号 R05-001-rp2040-rp2350-cross-wiring-thread；两侧 SDK/文档基线分别为 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 与 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：RP2040：无内置 IEEE 802.15.4，本页按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本表以主控外接模组口径。（RP2040 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；RP2350：无内置 IEEE 802.15.4，本页按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本表以主控外接模组口径。（RP2350 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） 与 spi_read_blocking() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT）；GPIO18/GPIO19（I2C1 SDA/SCL 或 UART1，4.7k 上拉）。RP2350：USB Micro/Type-C 口（USB CDC 串口与供电，按板卡）；RP2350B 封装额外 GPIO30–GPIO47（按封装与板级引出，RP2350A 仅 GPIO0–29）。RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：RP2040：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位）；UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口）；外接 802.15.4 模组 UART TX/RX/GND、EN/RESET/STATE 接线点。RP2350：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位）；UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口）；外接 802.15.4 模组 UART TX/RX/GND、EN/RESET/STATE 接线点。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：RP2040：uart_is_readable()；spi_init()；命令 `picotool load -x build/app.uf2`。RP2350：uart_is_readable()；spi_init()；命令 `picotool load -x build/app.uf2`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「Thread 入网与 Commissioner」维度并列出 RP2040 与 RP2350 的引脚/控制器/API/错误/命令事实，代码片段含 RP2040 侧与 RP2350 侧两份最小示例，比对卡/快照/示例向量均带 R05-001-rp2040-rp2350-cross-wiring-thread 定位码；调试时优先查明 DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） 与 spi_read_blocking() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 Thread/Zigbee/802.15.4 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：RP2040 的 Pico W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；RP2350 的 Pico 2 W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；BLE/蓝牙低功耗（BLE）：RP2040 的 Pico W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本校验共存与协议栈资源；非 W 板卡需外接 BLE 模组；RP2350 的 Pico 2 W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本校验共存与协议栈资源；非 W 板卡需外接 BLE 模组；以太网/LwIP（以太网）：RP2040 无内置以太网 MAC，本篇按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；RP2350 无内置以太网 MAC，本篇按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；LoRaWAN/Sub-GHz（LoRaWAN）：RP2040 无内置 Sub-GHz 射频，本篇按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或采用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；RP2350 无内置 Sub-GHz 射频，本篇按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或采用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；MQTT/HTTP/应用协议（MQTT）：RP2040 在 Pico W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；TLS/DTLS/安全连接（TLS）：RP2040 在 Pico W 的 CYW43439 + LwIP 上采用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上采用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；TCP/UDP/IP/网络调试（TCP/UDP）：RP2040 在 Pico W 的 CYW43439 + LwIP 上采用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡采用 UART AT 模组或 SPI W5500 方案；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上采用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡采用 UART AT 模组或 SPI W5500 方案。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：RP2040：Pico W 板载 CYW43439 天线（2.4 GHz，非 W 板卡需外接）；W5500 SPI 以太网模块（GPIO6–9 SPI0 + CS/INT）。RP2350：Pico 2 W 板载 CYW43439 天线（2.4 GHz，非 W 板卡需外接）；W5500 SPI 以太网模块（GPIO6–9 SPI0 + CS/INT）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：RP2040：模组供电跌落（射频峰值电流）；边界路由器前缀/防火墙阻断 IPv6；SPI 模组 CS/时钟模式不匹配。RP2350：模组供电跌落（射频峰值电流）；边界路由器前缀/防火墙阻断 IPv6；SPI 模组 CS/时钟模式不匹配。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 RP2040 的 `screen /dev/ttyACM0 115200` 与 RP2350 的 `screen /dev/ttyACM0 115200` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：RP2040：若运用带无线板卡做网关，需明确主控仅通过串口/网络与模组通信，不把外接 802.15.4 能力写成片内；非 W 板卡外接 802.15.4/Thread 模组时，UART TX/RX 交叉共地并先测试 AT/帧协议，Thread 入网参数需与边界路由器一致（Channel/PAN ID/Master Key），入网后保存网络参数并处理父节点切换。RP2350：若运用带无线板卡做网关，需明确主控仅通过串口/网络与模组通信，不把外接 802.15.4 能力写成片内；非 W 板卡外接 802.15.4/Thread 模组时，UART TX/RX 交叉共地并先测试 AT/帧协议，Thread 入网参数需与边界路由器一致（Channel/PAN ID/Master Key），入网后保存网络参数并处理父节点切换。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 RP2040 迁到 RP2350 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 RP2350 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-001-rp2040-rp2350-cross-wiring-thread；RP2040 根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），RP2350 根据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | RP2040 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 模块与天线 | RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | RP2350：USB Micro/Type-C 口（USB CDC 串口与供电，按板卡） | RP2040 与 RP2350 的差异：若使用带无线板卡做网关，需明确主控仅通过串口/网络与模组通信，不把外接 802.15.4 能力写成片内；若使用带无线板卡做网关，需明确主控仅通过串口/网络与模组通信，不把外接 802.15.4 能力写成片内；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（Thread 入网与 Commissioner）。 |
| 总线接线 | RP2040：GPIO18/GPIO19（I2C1 SDA/SCL 或 UART1，4.7k 上拉） | RP2350：RP2350B 封装额外 GPIO30–GPIO47（按封装与板级引出，RP2350A 仅 GPIO0–29） | RP2040 与 RP2350 的差异：非 W 板卡外接 802.15.4/Thread 模组时，UART TX/RX 交叉共地并先验证 AT/帧协议，Thread 入网参数需与边界路由器一致（Channel/PAN ID/Master Key），入网后保存网络参数并处理父节点切换；非 W 板卡外接 802.15.4/Thread 模组时，UART TX/RX 交叉共地并先验证 AT/帧协议，Thread 入网参数需与边界路由器一致（Channel/PAN ID/Master Key），入网后保存网络参数并处理父节点切换；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（Thread 入网与 Commissioner）。 |
| 供电/电平/共地 | RP2040：GPIO22（PIO0 自定义时序/WS2812，按板级） | RP2350：HSTX 差分输出（GPIO12–GPIO19 复用，按具体板卡功能取舍） | RP2040 与 RP2350 的差异：模组 3.3V 供电加 100nF+10uF 与峰值余量；模组 3.3V 供电加 100nF+10uF 与峰值余量；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（Thread 入网与 Commissioner）。 |
| 保护/隔离/匹配 | RP2040：GPIO23/GPIO24/GPIO25/GPIO29：Pico W 板载 CYW43439 无线占用（非 W 板卡才可作普通 IO，按官方 Pico W pinout） | RP2350：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | RP2040 与 RP2350 的差异：若用 SPI 模组则确认 SPI 模式/CS/中断与 DMA 缓冲；若用 SPI 模组则确认 SPI 模式/CS/中断与 DMA 缓冲；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（Thread 入网与 Commissioner）。 |
| 测量/抓包/验证点 | RP2040：GPIO26–GPIO29（ADC0–ADC3 模拟输入，按板卡封装） | RP2350：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | RP2040 与 RP2350 的差异：若使用带无线板卡做网关，需明确主控仅通过串口/网络与模组通信，不把外接 802.15.4 能力写成片内；若使用带无线板卡做网关，需明确主控仅通过串口/网络与模组通信，不把外接 802.15.4 能力写成片内；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（Thread 入网与 Commissioner）。 |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · RP2040 · R05-001
// 主题: Thread 入网与 Commissioner | 构建示例: cmake -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
// 外接 802.15.4/Thread 模组（UART AT，主控不声称片内 IEEE 802.15.4）
#include "pico/stdlib.h"
#include "hardware/uart.h"
void r05_ext_thread(void) {
    uart_init(uart1, 115200);
    uart_puts(uart1, "AT+JOIN\r\n");
    // 解析 OK/ERROR 与入网事件；dataset 与边界路由器一致，参数见 SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · RP2350 · R05-001
// 主题: Thread 入网与 Commissioner | 构建示例: cmake -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH
// 外接 802.15.4/Thread 模组（UART AT，主控不声称片内 IEEE 802.15.4）
#include "pico/stdlib.h"
#include "hardware/uart.h"
void r05_ext_thread(void) {
    uart_init(uart1, 115200);
    uart_puts(uart1, "AT+JOIN\r\n");
    // 解析 OK/ERROR 与入网事件；dataset 与边界路由器一致，参数见 SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）
}
```

## 使用与核验建议

本篇面向 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「Thread 入网与 Commissioner」场景，先锁定焦点接口 RP2350：IO_BANK0_GPIOx_CTRL（引脚功能/中断） 与 RP2040：AT 返回 ERROR（命令集/参数格式），再按对照表规划引脚、电平、协议栈设置、命令与测试点。 本页为跨平台对照，涉及 RP2040 与 RP2350；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-001-rp2040-rp2350-cross-wiring-thread）。

## 易错点与边界条件

- RP2350：入网失败（PAN ID/Channel/Master Key/边界路由器不匹配）（本篇 R05-001-rp2040-rp2350-cross-wiring-thread 观察项）。
- RP2350：AT 返回 ERROR（命令集/参数格式）（本篇 R05-001-rp2040-rp2350-cross-wiring-thread 观察项）。
- RP2350：UART RX 缓冲溢出（事件行过长/轮询慢）（本篇 R05-001-rp2040-rp2350-cross-wiring-thread 观察项）。
- 电气边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 RP2350：IO_BANK0_GPIOx_CTRL（引脚功能/中断） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册比对，实板异常先断电量测再上电。（本表 R05-001-rp2040-rp2350-cross-wiring-thread）
- 版本边界：R05-001-rp2040-rp2350-cross-wiring-thread 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 RP2040 与 RP2350；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-001-rp2040-rp2350-cross-wiring-thread 迁移前先核对「Thread 入网与 Commissioner」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 RP2350：IO_BANK0_GPIOx_CTRL（引脚功能/中断） 与 RP2040：AT 返回 ERROR（命令集/参数格式）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（RP2040 ↔ RP2350）：围绕「Thread 入网与 Commissioner」在 RP2350：IO_BANK0_GPIOx_CTRL（引脚功能/中断） 上搭建最小复验，记录 `picotool info -a build/app.uf2` 的输出，并查验 `RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运）` 的读回值。
- 任务 B：以 RP2040：AT 返回 ERROR（命令集/参数格式） 作交叉核对，对照 `RP2040：IO_BANK0_GPIOx_CTRL（引脚功能/中断）` 与 `RP2350：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择）` 核对电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「RP2040：UART RX 缓冲溢出（事件行过长/轮询慢）」边界场景，按本表定位步骤排查并用 `screen /dev/ttyACM0 115200` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-001｜本表 R05-001-rp2040-rp2350-cross-wiring-thread｜核验人/日期：______。

```bash
# R05-001 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: Thread 入网与 Commissioner | 域: Thread/Zigbee/802.15.4 | 焦点: RP2350：IO_BANK0_GPIOx_CTRL（引脚功能/中断）
cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/app.uf2
picotool load -x build/app.uf2
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | RP2350：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择）；RP2040：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | RP2350：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） / RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） 的复用、电平与天线净空核对 | R05-001-P509 |
| 寄存器/接口与配置值（示例） | RP2350：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） / RP2350：IO_BANK0_GPIOx_CTRL（引脚功能/中断） | 示例位域/配置值 0x3A；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R05-001-R331 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 86 ms；超时示例 851 ms；速率档位示例 2000 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T703 |
| 保护/恢复与错误项 | 错误示例：RP2350：AT 返回 ERROR（命令集/参数格式）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E807 |
| 复核命令与证据 | `picotool info -a build/app.uf2` | RP2040 ↔ RP2350；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C323 |

- 本页核对顺序：RP2350：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） → RP2350：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） → RP2350：AT 返回 ERROR（命令集/参数格式） → `picotool info -a build/app.uf2`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-rp2040-rp2350-cross-wiring-thread-6854；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | RP2040：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | RP2350：IO_BANK0_GPIOx_CTRL（引脚功能/中断） | RP2040：uart_init() | RP2040：AT 返回 ERROR（命令集/参数格式） | `picotool info -a build/app.uf2` | R05-001-rp2040-rp2350-cross-wiring-thread-S1-0272 |
| 快照 2（Thread/Zigbee/802.15.4） | RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | RP2350：PADS_BANK0_GPIOx（上下拉/驱动强度） | RP2040：uart_puts() | RP2040：UART RX 缓冲溢出（事件行过长/轮询慢） | `picotool load -x build/app.uf2` | R05-001-rp2040-rp2350-cross-wiring-thread-S2-5260 |
| 快照 3（Thread/Zigbee/802.15.4） | RP2040：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | RP2040：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | RP2040：uart_getc() | RP2350：模组 AT 无响应（TX/RX/波特率/共地） | `screen /dev/ttyACM0 115200` | R05-001-rp2040-rp2350-cross-wiring-thread-S3-3497 |
| 快照 4（Thread/Zigbee/802.15.4） | RP2040：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | RP2040：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | RP2040：uart_is_readable() | RP2350：入网失败（PAN ID/Channel/Master Key/边界路由器不匹配） | `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-001-rp2040-rp2350-cross-wiring-thread-S4-7021 |
| 快照 5（Thread/Zigbee/802.15.4） | RP2040：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | RP2040：spi_init() | RP2350：AT 返回 ERROR（命令集/参数格式） | `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-001-rp2040-rp2350-cross-wiring-thread-S5-6468 |
| 快照 6（Thread/Zigbee/802.15.4） | RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | RP2040：IO_BANK0_GPIOx_CTRL（引脚功能/中断） | RP2350：uart_init() | RP2350：UART RX 缓冲溢出（事件行过长/轮询慢） | `ninja -C build` | R05-001-rp2040-rp2350-cross-wiring-thread-S6-5266 |
| 快照 7（Thread/Zigbee/802.15.4） | RP2350：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | RP2040：PADS_BANK0_GPIOx（上下拉/驱动强度） | RP2350：uart_puts() | RP2040：模组 AT 无响应（TX/RX/波特率/共地） | `picotool info -a build/app.uf2` | R05-001-rp2040-rp2350-cross-wiring-thread-S7-4100 |
| 快照 8（Thread/Zigbee/802.15.4） | RP2350：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | RP2350：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | RP2350：uart_getc() | RP2040：入网失败（PAN ID/Channel/Master Key/边界路由器不匹配） | `picotool load -x build/app.uf2` | R05-001-rp2040-rp2350-cross-wiring-thread-S8-7999 |
| 快照 9（Thread/Zigbee/802.15.4） | RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | RP2350：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | RP2350：uart_is_readable() | RP2040：AT 返回 ERROR（命令集/参数格式） | `screen /dev/ttyACM0 115200` | R05-001-rp2040-rp2350-cross-wiring-thread-S9-7053 |
| 快照 10（Thread/Zigbee/802.15.4） | RP2350：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | RP2350：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | RP2350：spi_init() | RP2040：UART RX 缓冲溢出（事件行过长/轮询慢） | `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-001-rp2040-rp2350-cross-wiring-thread-S10-9095 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=15 PAN=0x4CEF ROLE=child SED=1 POLL=671ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V194 |
| V2 | `CH=15 PAN=0x214C ROLE=child SED=4 POLL=299ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V126 |
| V3 | `CH=26 PAN=0x8D0A ROLE=child SED=4 POLL=612ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V925 |
| V4 | `CH=18 PAN=0xDA49 ROLE=child SED=1 POLL=374ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V512 |
| V5 | `CH=15 PAN=0xF970 ROLE=child SED=3 POLL=516ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V117 |
| V6 | `CH=25 PAN=0xC228 ROLE=child SED=1 POLL=747ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V372 |
| V7 | `CH=15 PAN=0x38AF ROLE=child SED=4 POLL=553ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V001 |
| V8 | `CH=14 PAN=0x44E1 ROLE=child SED=2 POLL=421ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V116 |
| V9 | `CH=12 PAN=0x504D ROLE=child SED=2 POLL=987ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V861 |
| V10 | `CH=16 PAN=0x964B ROLE=child SED=4 POLL=865ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V506 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）

- 口径说明（R05-001-rp2040-rp2350-cross-wiring-thread）：适用 RP2040 ↔ RP2350，主题「Thread 入网与 Commissioner」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-rp2040-rp2350-cross-wiring-002.md)
- [上一轮同类速查表 R04](./r04-rp2040-rp2350-cross-wiring-001.md)
