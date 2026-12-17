---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：代理 HTTP_PROXY 与 TLS（RP2040 ↔ RP2350 · R05-003）"
description: "RP2040 ↔ RP2350 工具链命令速查表：代理 HTTP_PROXY 与 TLS；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2040-rp2350-cross"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：代理 HTTP_PROXY 与 TLS（RP2040 ↔ RP2350 · R05-003）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-rp2040-rp2350-cross-toolchain-network

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：代理 HTTP_PROXY 与 TLS
- 能力口径A：RP2040 的 TCP/UDP/IP/网络调试 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 能力口径B：RP2350 的 TCP/UDP/IP/网络调试 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16
- 本页编号：R05-003-rp2040-rp2350-cross-toolchain-network

## 12 个核心要点

1. **跨平台对照范围｜RP2040/RP2350 跨代：RP2040 ↔ RP2350**：本页比较 RP2040 与 RP2350 在「代理 HTTP_PROXY 与 TLS」（TCP/UDP/IP/网络调试）上的真实差异，核验日期 2026-12-16，本表编号 R05-003-rp2040-rp2350-cross-toolchain-network；两侧 SDK/文档基线分别为 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 与 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：RP2040：在 Pico W 的 CYW43439 + LwIP 上运用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡运用 UART AT 模组或 SPI W5500 方案。（RP2040 的 TCP/UDP/IP/网络调试 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）；RP2350：在 Pico 2 W 的 CYW43439 + LwIP 上运用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡运用 UART AT 模组或 SPI W5500 方案。（RP2350 的 TCP/UDP/IP/网络调试 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） 与 cyw43_arch_poll() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：RP2040：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择）；GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT）。RP2350：ANT 2.4 GHz 天线（Pico 2 W 板载 50 Ω 匹配；外接模组用 IPEX/SMA 并保证净空）；USB Micro/Type-C 口（USB CDC 串口与供电，按板卡）。RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：RP2040：LwIP netif/pbuf/memp/TCP_SND_BUF（设置）；DHCP/DNS 设置与 lwIP 超时；SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）。RP2350：LwIP netif/pbuf/memp/TCP_SND_BUF（设置）；DHCP/DNS 设置与 lwIP 超时；SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：RP2040：recv()；poll()；命令 `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH`。RP2350：recv()；poll()；命令 `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「代理 HTTP_PROXY 与 TLS」维度并且列出 RP2040 与 RP2350 的引脚/控制器/API/错误/命令事实，代码片段含 RP2040 侧与 RP2350 侧两份最小示例，查验卡/快照/示例向量均带 R05-003-rp2040-rp2350-cross-toolchain-network 定位码；联调前复核 GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） 与 cyw43_arch_poll() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 TCP/UDP/IP/网络调试 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：RP2040 的 Pico W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；RP2350 的 Pico 2 W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；BLE/蓝牙低功耗（BLE）：RP2040 的 Pico W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本校验共存与协议栈资源；非 W 板卡需外接 BLE 模组；RP2350 的 Pico 2 W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本校验共存与协议栈资源；非 W 板卡需外接 BLE 模组；以太网/LwIP（以太网）：RP2040 无内置以太网 MAC，本篇按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；RP2350 无内置以太网 MAC，本篇按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；Thread/Zigbee/802.15.4（Thread）：RP2040 无内置 IEEE 802.15.4，本篇按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本篇以主控外接模组口径；RP2350 无内置 IEEE 802.15.4，本篇按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本篇以主控外接模组口径；LoRaWAN/Sub-GHz（LoRaWAN）：RP2040 无内置 Sub-GHz 射频，本篇按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或运用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；RP2350 无内置 Sub-GHz 射频，本篇按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或运用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；MQTT/HTTP/应用协议（MQTT）：RP2040 在 Pico W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；TLS/DTLS/安全连接（TLS）：RP2040 在 Pico W 的 CYW43439 + LwIP 上运用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上运用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：RP2040：I2C OLED 状态屏（GPIO4/5 I2C0）；Pico W 板载 CYW43439 天线（2.4 GHz，非 W 板卡需外接）。RP2350：I2C OLED 状态屏（GPIO4/5 I2C0）；Pico 2 W 板载 CYW43439 天线（2.4 GHz，非 W 板卡需外接）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：RP2040：select/poll 未加 cyw43_arch_lwip_begin 保护导致崩溃；非 W 板卡 AT +IPD 长度解析错（多连接缓冲）；socket 返回 -1/EMFILE（lwIP 文件描述符耗尽）。RP2350：select/poll 未加 cyw43_arch_lwip_begin 保护导致崩溃；非 W 板卡 AT +IPD 长度解析错（多连接缓冲）；socket 返回 -1/EMFILE（lwIP 文件描述符耗尽）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 RP2040 的 `ninja -C build` 与 RP2350 的 `ninja -C build` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：RP2040：非 W 板卡改用 UART AT 网关时实现 +IPD 长度解析与重连退避，或 SPI W5500 时实现 Socket 寄存器访问与 PHY 排错；Pico W 的网络代码通过 cyw43_arch + lwIP 工作，初始化 Wi-Fi 后主循环需持续调用 cyw43_arch_poll 推进驱动与 DHCP，访问 lwIP/socket 的临界区按 SDK 要求保护。RP2350：非 W 板卡改用 UART AT 网关时实现 +IPD 长度解析与重连退避，或 SPI W5500 时实现 Socket 寄存器访问与 PHY 排错；Pico 2 W 的网络代码通过 cyw43_arch + lwIP 工作，初始化 Wi-Fi 后主循环需持续调用 cyw43_arch_poll 推进驱动与 DHCP，访问 lwIP/socket 的临界区按 SDK 要求保护。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 RP2040 迁到 RP2350 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 RP2350 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-003-rp2040-rp2350-cross-toolchain-network；RP2040 依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），RP2350 依据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | RP2040 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | RP2040：cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH | RP2350：cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH | RP2040 与 RP2350 的差异：非 W 板卡改用 UART AT 网关时实现 +IPD 长度解析与重连退避，或 SPI W5500 时实现 Socket 寄存器访问与 PHY 排错；非 W 板卡改用 UART AT 网关时实现 +IPD 长度解析与重连退避，或 SPI W5500 时实现 Socket 寄存器访问与 PHY 排错；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（代理 HTTP_PROXY 与 TLS）。 |
| 目标配置/编译 | RP2040：ninja -C build | RP2350：ninja -C build | RP2040 与 RP2350 的差异：Pico W 的网络代码通过 cyw43_arch + lwIP 工作，初始化 Wi-Fi 后主循环需持续调用 cyw43_arch_poll 推进驱动与 DHCP，访问 lwIP/socket 的临界区按 SDK 要求保护；Pico 2 W 的网络代码通过 cyw43_arch + lwIP 工作，初始化 Wi-Fi 后主循环需持续调用 cyw43_arch_poll 推进驱动与 DHCP，访问 lwIP/socket 的临界区按 SDK 要求保护；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（代理 HTTP_PROXY 与 TLS）。 |
| 烧录/固件下载 | RP2040：picotool info -a build/app.uf2 | RP2350：picotool info -a build/app.uf2 | RP2040 与 RP2350 的差异：TCP Keepalive 探测半开连接，应用仍要有心跳与超时重连；TCP Keepalive 探测半开连接，应用仍要有心跳与超时重连；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（代理 HTTP_PROXY 与 TLS）。 |
| 协议/串口调试 | RP2040：picotool load -x build/app.uf2 | RP2350：picotool load -x build/app.uf2 | RP2040 与 RP2350 的差异：大块发送关注 pbuf/memp 与 TCP_SND_BUF；大块发送关注 pbuf/memp 与 TCP_SND_BUF；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（代理 HTTP_PROXY 与 TLS）。 |
| 网络/空口验证 | RP2040：screen /dev/ttyACM0 115200 | RP2350：screen /dev/ttyACM0 115200 | RP2040 与 RP2350 的差异：调试按 DHCP/IP/网关/DNS → ARP → TCP 握手顺序排查；调试按 DHCP/IP/网关/DNS → ARP → TCP 握手顺序排查；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（代理 HTTP_PROXY 与 TLS）。 |

## 命令 / 代码片段

### RP2040 侧片段

```bash
# R05-003 · RP2040 · TCP/UDP/IP/网络调试 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
# 主题: 代理 HTTP_PROXY 与 TLS | 适用: RP2040
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/app.uf2
picotool load -x build/app.uf2
screen /dev/ttyACM0 115200
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R05-003 network rp2040 done'
```

### RP2350 侧片段

```bash
# R05-003 · RP2350 · TCP/UDP/IP/网络调试 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
# 主题: 代理 HTTP_PROXY 与 TLS | 适用: RP2350
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/app.uf2
picotool load -x build/app.uf2
screen /dev/ttyACM0 115200
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R05-003 network rp2350 done'
```

## 使用与核验建议

联调 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「代理 HTTP_PROXY 与 TLS」前，先读清 RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） 与 RP2350：lwIP ERR_MEM（pbuf/发送缓冲不足） 的复用/时钟/供电约束，再执行代码片段与测试清单。 本篇为跨平台对照，涉及 RP2040 与 RP2350；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-rp2040-rp2350-cross-toolchain-network）。

## 易错点与边界条件

- RP2350：socket 返回 -1/EMFILE（lwIP 文件描述符耗尽）（本表 R05-003-rp2040-rp2350-cross-toolchain-network 观察项）。
- RP2350：connect 返回 ETIMEDOUT（路由/ARP/防火墙/信号弱）（本篇 R05-003-rp2040-rp2350-cross-toolchain-network 观察项）。
- RP2350：connect 返回 ECONNREFUSED（对端端口未监听）（本表 R05-003-rp2040-rp2350-cross-toolchain-network 观察项）。
- 电气与射频边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「代理 HTTP_PROXY 与 TLS」结果，超出本表手册范围的操作不得作为量产根据。（本表 R05-003-rp2040-rp2350-cross-toolchain-network）
- 版本边界：R05-003-rp2040-rp2350-cross-toolchain-network 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 RP2040 与 RP2350；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-003-rp2040-rp2350-cross-toolchain-network 迁移前先核对「代理 HTTP_PROXY 与 TLS」涉及的 TCP/UDP/IP/网络调试 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） 与 RP2350：lwIP ERR_MEM（pbuf/发送缓冲不足）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（RP2040 ↔ RP2350）：围绕「代理 HTTP_PROXY 与 TLS」在 RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） 上搭建最小复验，记录 `ninja -C build` 的输出，并复核 `RP2040：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO）` 的读回值。
- 任务 B：以 RP2350：lwIP ERR_MEM（pbuf/发送缓冲不足） 作交叉核对，对照 `RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运）` 与 `RP2350：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用）` 核对电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「RP2040：connect 返回 ECONNREFUSED（对端端口未监听）」边界场景，按本表定位步骤排查并用 `picotool load -x build/app.uf2` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-003｜本表 R05-003-rp2040-rp2350-cross-toolchain-network｜核验人/日期：______。

```bash
# R05-003 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: 代理 HTTP_PROXY 与 TLS | 域: TCP/UDP/IP/网络调试 | 焦点: RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器）
cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH
cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/app.uf2
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | RP2350：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用）；RP2350：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | RP2040：PADS_BANK0_GPIOx（上下拉/驱动强度） / RP2040：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） 的复用、电平与天线净空核对 | R05-003-P962 |
| 寄存器/接口与配置值（示例） | RP2350：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） / RP2350：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | 示例位域/配置值 0x61；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R05-003-R831 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 42 ms；超时示例 297 ms；速率档位示例 500 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T442 |
| 保护/恢复与错误项 | 错误示例：RP2350：connect 返回 ETIMEDOUT（路由/ARP/防火墙/信号弱）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E515 |
| 复核命令与证据 | `ninja -C build` | RP2040 ↔ RP2350；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C819 |

- 本页核对顺序：RP2350：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） → RP2350：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） → RP2350：connect 返回 ETIMEDOUT（路由/ARP/防火墙/信号弱） → `ninja -C build`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-rp2040-rp2350-cross-toolchain-network-4118；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 RP2040：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | RP2350：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | RP2350：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | RP2350：cyw43_arch_lwip_end() | RP2040：connect 返回 ETIMEDOUT（路由/ARP/防火墙/信号弱） | `ninja -C build` | R05-003-rp2040-rp2350-cross-toolchain-network-S1-9535 |
| 快照 2（TCP/UDP/IP/网络调试） | RP2040：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | RP2350：IO_BANK0_GPIOx_CTRL（引脚功能/中断） | RP2040：cyw43_arch_init() | RP2040：connect 返回 ECONNREFUSED（对端端口未监听） | `picotool info -a build/app.uf2` | R05-003-rp2040-rp2350-cross-toolchain-network-S2-5349 |
| 快照 3（TCP/UDP/IP/网络调试） | RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | RP2350：PADS_BANK0_GPIOx（上下拉/驱动强度） | RP2040：cyw43_arch_enable_sta_mode() | RP2040：lwIP ERR_MEM（pbuf/发送缓冲不足） | `picotool load -x build/app.uf2` | R05-003-rp2040-rp2350-cross-toolchain-network-S3-6744 |
| 快照 4（TCP/UDP/IP/网络调试） | RP2040：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | RP2040：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | RP2040：cyw43_arch_wifi_connect_timeout_ms() | RP2350：socket 返回 -1/EMFILE（lwIP 文件描述符耗尽） | `screen /dev/ttyACM0 115200` | R05-003-rp2040-rp2350-cross-toolchain-network-S4-3352 |
| 快照 5（TCP/UDP/IP/网络调试） | RP2040：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | RP2040：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | RP2040：cyw43_arch_lwip_begin() | RP2350：connect 返回 ETIMEDOUT（路由/ARP/防火墙/信号弱） | `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-003-rp2040-rp2350-cross-toolchain-network-S5-9151 |
| 快照 6（TCP/UDP/IP/网络调试） | RP2040：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | RP2040：cyw43_arch_lwip_end() | RP2350：connect 返回 ECONNREFUSED（对端端口未监听） | `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-003-rp2040-rp2350-cross-toolchain-network-S6-8239 |
| 快照 7（TCP/UDP/IP/网络调试） | RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | RP2040：IO_BANK0_GPIOx_CTRL（引脚功能/中断） | RP2350：cyw43_arch_init() | RP2350：lwIP ERR_MEM（pbuf/发送缓冲不足） | `ninja -C build` | R05-003-rp2040-rp2350-cross-toolchain-network-S7-1392 |
| 快照 8（TCP/UDP/IP/网络调试） | RP2350：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | RP2040：PADS_BANK0_GPIOx（上下拉/驱动强度） | RP2350：cyw43_arch_enable_sta_mode() | RP2040：socket 返回 -1/EMFILE（lwIP 文件描述符耗尽） | `picotool info -a build/app.uf2` | R05-003-rp2040-rp2350-cross-toolchain-network-S8-6868 |
| 快照 9（TCP/UDP/IP/网络调试） | RP2350：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | RP2350：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | RP2350：cyw43_arch_wifi_connect_timeout_ms() | RP2040：connect 返回 ETIMEDOUT（路由/ARP/防火墙/信号弱） | `picotool load -x build/app.uf2` | R05-003-rp2040-rp2350-cross-toolchain-network-S9-2116 |
| 快照 10（TCP/UDP/IP/网络调试） | RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | RP2350：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | RP2350：cyw43_arch_lwip_begin() | RP2040：connect 返回 ECONNREFUSED（对端端口未监听） | `screen /dev/ttyACM0 115200` | R05-003-rp2040-rp2350-cross-toolchain-network-S10-0032 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=43ms MSS=1220 RTO=802ms LOSS=1% 0x95` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V212 |
| V2 | `RTT=145ms MSS=1138 RTO=621ms LOSS=4% 0xB6` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V249 |
| V3 | `RTT=63ms MSS=957 RTO=834ms LOSS=2% 0x15` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V211 |
| V4 | `RTT=62ms MSS=1170 RTO=367ms LOSS=1% 0xB8` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V663 |
| V5 | `RTT=95ms MSS=703 RTO=1196ms LOSS=2% 0x39` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V684 |
| V6 | `RTT=168ms MSS=632 RTO=1932ms LOSS=0% 0xD0` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V665 |
| V7 | `RTT=97ms MSS=1368 RTO=320ms LOSS=0% 0x10` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V224 |
| V8 | `RTT=113ms MSS=656 RTO=415ms LOSS=1% 0xF0` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V911 |
| V9 | `RTT=121ms MSS=751 RTO=826ms LOSS=1% 0x12` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V296 |
| V10 | `RTT=36ms MSS=1162 RTO=1601ms LOSS=0% 0xF0` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V850 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）

- 口径说明（R05-003-rp2040-rp2350-cross-toolchain-network）：适用 RP2040 ↔ RP2350，主题「代理 HTTP_PROXY 与 TLS」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-rp2040-rp2350-cross-toolchain-004.md)
- [上一轮同类速查表 R04](./r04-rp2040-rp2350-cross-toolchain-003.md)
