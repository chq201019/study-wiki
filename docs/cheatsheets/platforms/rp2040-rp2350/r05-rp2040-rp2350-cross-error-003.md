---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：Wi-Fi 漫游与 RSSI 门限（RP2040 ↔ RP2350 · R05-003）"
description: "RP2040 ↔ RP2350 错误码速查表：Wi-Fi 漫游与 RSSI 门限；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/错误码"
  - "series/rp2040-rp2350-cross"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "错误码"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：Wi-Fi 漫游与 RSSI 门限（RP2040 ↔ RP2350 · R05-003）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-rp2040-rp2350-cross-error-wifi

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：Wi-Fi 漫游与 RSSI 门限
- 能力口径A：RP2040 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。
- 能力口径B：RP2350 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：错误码（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16
- 本页编号：R05-003-rp2040-rp2350-cross-error-wifi

## 12 个核心要点

1. **跨平台对照范围｜RP2040/RP2350 跨代：RP2040 ↔ RP2350**：本篇比较 RP2040 与 RP2350 在「Wi-Fi 漫游与 RSSI 门限」（Wi-Fi/802.11）上的真实差异，核验日期 2026-12-16，本篇编号 R05-003-rp2040-rp2350-cross-error-wifi；两侧 SDK/文档基线分别为 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 与 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：RP2040：的 Pico W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组。（RP2040 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。）；RP2350：的 Pico 2 W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组。（RP2350 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 USB Micro/Type-C 口（USB CDC 串口与供电，按板卡） 与 DHCP 未获取地址（未在 cyw43_arch_lwip_begin 保护下访问 lwIP 或热点无 DHCP） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：RP2040：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配）；GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用）。RP2350：GPIO23/GPIO24/GPIO25/GPIO29：Pico 2 W 板载 CYW43439 无线占用（非 W 板卡才可作普通 IO，按官方 Pico 2 W pinout）；GPIO26–GPIO29（ADC0–ADC3 模拟输入，按板卡封装）。RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：RP2040：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）；PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO）；DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运）。RP2350：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）；PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO）；DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：RP2040：cyw43_arch_wifi_connect_timeout_ms()；cyw43_arch_lwip_begin()；命令 `screen /dev/ttyACM0 115200`。RP2350：cyw43_arch_wifi_connect_timeout_ms()；cyw43_arch_lwip_begin()；命令 `screen /dev/ttyACM0 115200`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「Wi-Fi 漫游与 RSSI 门限」维度并且列出 RP2040 与 RP2350 的引脚/控制器/API/错误/命令事实，代码片段含 RP2040 侧与 RP2350 侧两份最小示例，比对卡/快照/示例向量均带 R05-003-rp2040-rp2350-cross-error-wifi 定位码；评审与测试时重点看 USB Micro/Type-C 口（USB CDC 串口与供电，按板卡） 与 DHCP 未获取地址（未在 cyw43_arch_lwip_begin 保护下访问 lwIP 或热点无 DHCP） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 Wi-Fi/802.11 外，同页还需复核 BLE/蓝牙低功耗（BLE）：RP2040 的 Pico W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本校验共存与协议栈资源；非 W 板卡需外接 BLE 模组；RP2350 的 Pico 2 W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本校验共存与协议栈资源；非 W 板卡需外接 BLE 模组；以太网/LwIP（以太网）：RP2040 无内置以太网 MAC，本页按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；RP2350 无内置以太网 MAC，本页按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；Thread/Zigbee/802.15.4（Thread）：RP2040 无内置 IEEE 802.15.4，本页按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本篇以主控外接模组口径；RP2350 无内置 IEEE 802.15.4，本页按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本篇以主控外接模组口径；LoRaWAN/Sub-GHz（LoRaWAN）：RP2040 无内置 Sub-GHz 射频，本页按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或运用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；RP2350 无内置 Sub-GHz 射频，本页按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或运用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；MQTT/HTTP/应用协议（MQTT）：RP2040 在 Pico W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；TLS/DTLS/安全连接（TLS）：RP2040 在 Pico W 的 CYW43439 + LwIP 上运用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上运用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；TCP/UDP/IP/网络调试（TCP/UDP）：RP2040 在 Pico W 的 CYW43439 + LwIP 上运用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡运用 UART AT 模组或 SPI W5500 方案；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上运用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡运用 UART AT 模组或 SPI W5500 方案。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：RP2040：ESP-AT Wi-Fi 模组（UART0 GPIO0/1 或 UART1）；SX1262 LoRa 模组（SPI0/SPI1 + RESET/BUSY/DIO1）。RP2350：ESP-AT Wi-Fi 模组（UART0 GPIO0/1 或 UART1）；SX1262 LoRa 模组（SPI0/SPI1 + RESET/BUSY/DIO1）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：RP2040：吞吐低（未调用 cyw43_arch_poll 或主循环阻塞）；Pico W 板载 LED 运用 WL_GPIO0 而非普通 GPIO，控制方式错误；AP 模式客户端无法获取 IP（DHCP server 未设置）。RP2350：吞吐低（未调用 cyw43_arch_poll 或主循环阻塞）；Pico 2 W 板载 LED 运用 WL_GPIO0 而非普通 GPIO，控制方式错误；AP 模式客户端无法获取 IP（DHCP server 未设置）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 RP2040 的 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 与 RP2350 的 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：RP2040：初始化顺序为 cyw43_arch_init → enable_sta_mode → wifi_connect_timeout_ms，访问 lwIP 前后用 cyw43_arch_lwip_begin/end 保护，主循环周期调用 cyw43_arch_poll；非 W 板卡没有 CYW43439，需用 UART AT 或 SPI W5500 方案。RP2350：初始化顺序为 cyw43_arch_init → enable_sta_mode → wifi_connect_timeout_ms，访问 lwIP 前后用 cyw43_arch_lwip_begin/end 保护，主循环周期调用 cyw43_arch_poll；非 W 板卡没有 CYW43439，需用 UART AT 或 SPI W5500 方案。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 RP2040 迁到 RP2350 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 RP2350 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-003-rp2040-rp2350-cross-error-wifi；RP2040 根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），RP2350 根据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | RP2040 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 连接/认证失败 | RP2040：吞吐低（未调用 cyw43_arch_poll 或主循环阻塞） | RP2350：吞吐低（未调用 cyw43_arch_poll 或主循环阻塞） | RP2040 与 RP2350 的差异：初始化顺序为 cyw43_arch_init → enable_sta_mode → wifi_connect_timeout_ms，访问 lwIP 前后用 cyw43_arch_lwip_begin/end 保护，主循环周期调用 cyw43_arch_poll；初始化顺序为 cyw43_arch_init → enable_sta_mode → wifi_connect_timeout_ms，访问 lwIP 前后用 cyw43_arch_lwip_begin/end 保护，主循环周期调用 cyw43_arch_poll；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（Wi-Fi 漫游与 RSSI 门限）。 |
| 超时/重试/Keep Alive | RP2040：Pico W 板载 LED 使用 WL_GPIO0 而非普通 GPIO，控制方式错误 | RP2350：Pico 2 W 板载 LED 使用 WL_GPIO0 而非普通 GPIO，控制方式错误 | RP2040 与 RP2350 的差异：非 W 板卡没有 CYW43439，需用 UART AT 或 SPI W5500 方案；非 W 板卡没有 CYW43439，需用 UART AT 或 SPI W5500 方案；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（Wi-Fi 漫游与 RSSI 门限）。 |
| 配置/寄存器/引脚错误 | RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | RP2350：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | RP2040 与 RP2350 的差异：Wi-Fi 连接失败先查天线净空、3.3V 供电、AP 2.4 GHz 兼容与密码/信号；Wi-Fi 连接失败先查天线净空、3.3V 供电、AP 2.4 GHz 兼容与密码/信号；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（Wi-Fi 漫游与 RSSI 门限）。 |
| 电气/电平/供电 | RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | RP2350：3V3/VSYS/VBUS/GND（CYW43439 与模组峰值电流需 3.3V 余量与 10uF+100nF 去耦） | RP2040 与 RP2350 的差异：Pico W 的 CYW43439 占用 GPIO23/24/25/29 与板载天线，用户代码不得再把这些引脚分配给其他外设；Pico 2 W 的 CYW43439 占用 GPIO23/24/25/29 与板载天线，用户代码不得再把这些引脚分配给其他外设；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（Wi-Fi 漫游与 RSSI 门限）。 |
| 日志/抓包/定位 | RP2040：picotool reboot -u | RP2350：picotool reboot -u | RP2040 与 RP2350 的差异：初始化顺序为 cyw43_arch_init → enable_sta_mode → wifi_connect_timeout_ms，访问 lwIP 前后用 cyw43_arch_lwip_begin/end 保护，主循环周期调用 cyw43_arch_poll；初始化顺序为 cyw43_arch_init → enable_sta_mode → wifi_connect_timeout_ms，访问 lwIP 前后用 cyw43_arch_lwip_begin/end 保护，主循环周期调用 cyw43_arch_poll；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（Wi-Fi 漫游与 RSSI 门限）。 |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · RP2040 · R05-003
// 主题: Wi-Fi 漫游与 RSSI 门限 | 构建示例: cmake -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
#include "pico/stdlib.h"
#include "pico/cyw43_arch.h"
#include "lwip/dhcp.h"
int r05_wifi_join(void) {
    if (cyw43_arch_init() != 0) return -1;
    cyw43_arch_enable_sta_mode();
    if (cyw43_arch_wifi_connect_timeout_ms("r05-ssid", "r05-pass", CYW43_AUTH_WPA2_AES_PSK, 15000) != 0) return -2;
    // 主循环需调用 cyw43_arch_poll()；lwIP 访问用 cyw43_arch_lwip_begin/end 保护（SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动））
    return 0;
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · RP2350 · R05-003
// 主题: Wi-Fi 漫游与 RSSI 门限 | 构建示例: cmake -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH
#include "pico/stdlib.h"
#include "pico/cyw43_arch.h"
#include "lwip/dhcp.h"
int r05_wifi_join(void) {
    if (cyw43_arch_init() != 0) return -1;
    cyw43_arch_enable_sta_mode();
    if (cyw43_arch_wifi_connect_timeout_ms("r05-ssid", "r05-pass", CYW43_AUTH_WPA2_AES_PSK, 15000) != 0) return -2;
    // 主循环需调用 cyw43_arch_poll()；lwIP 访问用 cyw43_arch_lwip_begin/end 保护（SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动））
    return 0;
}
```

## 使用与核验建议

阅读本表后可按 RP2040 ↔ RP2350 的「Wi-Fi 漫游与 RSSI 门限」核对清单复核 RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） 与 RP2350：cyw43_arch_wifi_connect_timeout_ms 返回非 0（连接超时/密码/信号），防止把其他系列或旧版 SDK 的射频/协议设定套用到本表对象。 本页为跨平台对照，涉及 RP2040 与 RP2350；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-rp2040-rp2350-cross-error-wifi）。

## 易错点与边界条件

- RP2040：cyw43_arch_init 返回非 0（CYW43439 未检测/固件缺失/SPI 引脚冲突）（本篇 R05-003-rp2040-rp2350-cross-error-wifi 观察项）。
- RP2040：cyw43_arch_wifi_connect_timeout_ms 返回非 0（连接超时/密码/信号）（本表 R05-003-rp2040-rp2350-cross-error-wifi 观察项）。
- RP2040：DHCP 未获取地址（未在 cyw43_arch_lwip_begin 保护下访问 lwIP 或热点无 DHCP）（本篇 R05-003-rp2040-rp2350-cross-error-wifi 观察项）。
- 电气与射频边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「Wi-Fi 漫游与 RSSI 门限」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-003-rp2040-rp2350-cross-error-wifi）
- 版本边界：R05-003-rp2040-rp2350-cross-error-wifi 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 RP2040 与 RP2350；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-003-rp2040-rp2350-cross-error-wifi 迁移前先核对「Wi-Fi 漫游与 RSSI 门限」涉及的 Wi-Fi/802.11 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） 与 RP2350：cyw43_arch_wifi_connect_timeout_ms 返回非 0（连接超时/密码/信号）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（RP2040 ↔ RP2350）：围绕「Wi-Fi 漫游与 RSSI 门限」在 RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） 上搭建最小测试，记录 `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，并查验 `RP2350：PADS_BANK0_GPIOx（上下拉/驱动强度）` 的读回值。
- 任务 B：以 RP2350：cyw43_arch_wifi_connect_timeout_ms 返回非 0（连接超时/密码/信号） 作交叉核对，对照 `RP2040：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）` 与 `RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器）` 核对电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「RP2350：DHCP 未获取地址（未在 cyw43_arch_lwip_begin 保护下访问 lwIP 或热点无 DHCP）」边界场景，按本表定位步骤排查并用 `ninja -C build` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：Wi-Fi/802.11（交叉八类）｜R05-003｜本篇 R05-003-rp2040-rp2350-cross-error-wifi｜核验人/日期：______。

```bash
# R05-003 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: Wi-Fi 漫游与 RSSI 门限 | 域: Wi-Fi/802.11 | 焦点: RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器）
picotool load -x build/app.uf2
screen /dev/ttyACM0 115200
cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH
cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器）；RP2040：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） / RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） 的复用、电平与天线净空核对 | R05-003-P756 |
| 寄存器/接口与配置值（示例） | RP2040：IO_BANK0_GPIOx_CTRL（引脚功能/中断） / RP2350：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | 示例位域/配置值 0x2B；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R05-003-R268 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 22 ms；超时示例 942 ms；速率档位示例 750 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T679 |
| 保护/恢复与错误项 | 错误示例：RP2040：cyw43_arch_wifi_connect_timeout_ms 返回非 0（连接超时/密码/信号）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E058 |
| 复核命令与证据 | `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | RP2040 ↔ RP2350；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C928 |

- 本页核对顺序：RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） → RP2040：IO_BANK0_GPIOx_CTRL（引脚功能/中断） → RP2040：cyw43_arch_wifi_connect_timeout_ms 返回非 0（连接超时/密码/信号） → `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-rp2040-rp2350-cross-error-wifi-8899；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | RP2040：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | RP2350：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | RP2350：cyw43_arch_wifi_connect_timeout_ms() | RP2350：cyw43_arch_wifi_connect_timeout_ms 返回非 0（连接超时/密码/信号） | `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-003-rp2040-rp2350-cross-error-wifi-S1-8312 |
| 快照 2（Wi-Fi/802.11） | RP2040：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | RP2350：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | RP2350：cyw43_arch_lwip_begin() | RP2350：DHCP 未获取地址（未在 cyw43_arch_lwip_begin 保护下访问 lwIP 或热点无 DHCP） | `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-003-rp2040-rp2350-cross-error-wifi-S2-9171 |
| 快照 3（Wi-Fi/802.11） | RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | RP2350：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | RP2350：cyw43_arch_lwip_end() | RP2350：Wi-Fi 频繁断线（供电跌落/天线净空/AP 漫游） | `ninja -C build` | R05-003-rp2040-rp2350-cross-error-wifi-S3-8680 |
| 快照 4（Wi-Fi/802.11） | RP2350：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | RP2350：IO_BANK0_GPIOx_CTRL（引脚功能/中断） | RP2040：cyw43_arch_init() | RP2040：cyw43_arch_init 返回非 0（CYW43439 未检测/固件缺失/SPI 引脚冲突） | `picotool info -a build/app.uf2` | R05-003-rp2040-rp2350-cross-error-wifi-S4-3224 |
| 快照 5（Wi-Fi/802.11） | RP2350：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | RP2350：PADS_BANK0_GPIOx（上下拉/驱动强度） | RP2040：cyw43_arch_enable_sta_mode() | RP2040：cyw43_arch_wifi_connect_timeout_ms 返回非 0（连接超时/密码/信号） | `picotool load -x build/app.uf2` | R05-003-rp2040-rp2350-cross-error-wifi-S5-1861 |
| 快照 6（Wi-Fi/802.11） | RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | RP2040：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | RP2040：cyw43_arch_wifi_connect_timeout_ms() | RP2040：DHCP 未获取地址（未在 cyw43_arch_lwip_begin 保护下访问 lwIP 或热点无 DHCP） | `screen /dev/ttyACM0 115200` | R05-003-rp2040-rp2350-cross-error-wifi-S6-3012 |
| 快照 7（Wi-Fi/802.11） | RP2350：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | RP2040：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | RP2040：cyw43_arch_lwip_begin() | RP2040：Wi-Fi 频繁断线（供电跌落/天线净空/AP 漫游） | `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-003-rp2040-rp2350-cross-error-wifi-S7-7870 |
| 快照 8（Wi-Fi/802.11） | RP2350：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | RP2040：cyw43_arch_lwip_end() | RP2350：cyw43_arch_init 返回非 0（CYW43439 未检测/固件缺失/SPI 引脚冲突） | `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-003-rp2040-rp2350-cross-error-wifi-S8-3051 |
| 快照 9（Wi-Fi/802.11） | RP2350：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | RP2040：IO_BANK0_GPIOx_CTRL（引脚功能/中断） | RP2350：cyw43_arch_init() | RP2350：cyw43_arch_wifi_connect_timeout_ms 返回非 0（连接超时/密码/信号） | `ninja -C build` | R05-003-rp2040-rp2350-cross-error-wifi-S9-8372 |
| 快照 10（Wi-Fi/802.11） | RP2040：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | RP2040：PADS_BANK0_GPIOx（上下拉/驱动强度） | RP2350：cyw43_arch_enable_sta_mode() | RP2350：DHCP 未获取地址（未在 cyw43_arch_lwip_begin 保护下访问 lwIP 或热点无 DHCP） | `picotool info -a build/app.uf2` | R05-003-rp2040-rp2350-cross-error-wifi-S10-6741 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-4500 CH=11 RSSI=-41dBm 0x0400` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V188 |
| V2 | `SSID=r05-4608 CH=7 RSSI=-40dBm 0xFB9A` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V323 |
| V3 | `SSID=r05-5801 CH=6 RSSI=-48dBm 0x12CB` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V741 |
| V4 | `SSID=r05-4620 CH=3 RSSI=-63dBm 0xDD9B` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V426 |
| V5 | `SSID=r05-3343 CH=7 RSSI=-51dBm 0x2FE1` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V776 |
| V6 | `SSID=r05-5783 CH=6 RSSI=-41dBm 0xC04C` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V042 |
| V7 | `SSID=r05-2671 CH=7 RSSI=-62dBm 0xF212` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V702 |
| V8 | `SSID=r05-6801 CH=6 RSSI=-38dBm 0x3434` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V462 |
| V9 | `SSID=r05-9202 CH=4 RSSI=-40dBm 0x42F4` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V669 |
| V10 | `SSID=r05-2838 CH=6 RSSI=-44dBm 0x5362` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V297 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）

- 口径说明（R05-003-rp2040-rp2350-cross-error-wifi）：适用 RP2040 ↔ RP2350，主题「Wi-Fi 漫游与 RSSI 门限」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-rp2040-rp2350-cross-error-004.md)
- [上一轮同类速查表 R04](./r04-rp2040-rp2350-cross-error-003.md)
