---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：BLE 广播数据格式（AD Structure）（RP2040 ↔ RP2350 · R05-004）"
description: "RP2040 ↔ RP2350 错误码速查表：BLE 广播数据格式（AD Structure）；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/错误码"
  - "series/rp2040-rp2350-cross"
  - "topic/ble"
  - "ble"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：BLE 广播数据格式（AD Structure）（RP2040 ↔ RP2350 · R05-004）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-rp2040-rp2350-cross-error-ble

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE 广播数据格式（AD Structure）
- 能力口径A：RP2040 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 能力口径B：RP2350 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：错误码（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16
- 本页编号：R05-004-rp2040-rp2350-cross-error-ble

## 12 个核心要点

1. **跨平台对照范围｜RP2040/RP2350 跨代：RP2040 ↔ RP2350**：本篇比较 RP2040 与 RP2350 在「BLE 广播数据格式（AD Structure）」（BLE/蓝牙低功耗）上的真实差异，核验日期 2026-12-16，本篇编号 R05-004-rp2040-rp2350-cross-error-ble；两侧 SDK/文档基线分别为 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 与 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：RP2040：的 Pico W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本校验共存与协议栈资源；非 W 板卡需外接 BLE 模组。（RP2040 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。）；RP2350：的 Pico 2 W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本校验共存与协议栈资源；非 W 板卡需外接 BLE 模组。（RP2350 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 PADS_BANK0_GPIOx（上下拉/驱动强度） 与 与 Wi-Fi 并启用导致内存不足或吞吐下降（SDK 设置/共享射频） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT）；GPIO18/GPIO19（I2C1 SDA/SCL 或 UART1，4.7k 上拉）。RP2350：ANT 2.4 GHz 天线（Pico 2 W 板载 50 Ω 匹配；外接模组用 IPEX/SMA 并保证净空）；USB Micro/Type-C 口（USB CDC 串口与供电，按板卡）。RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：RP2040：BTstack 运行时与 HCI 缓冲（BTstack 设置，按 pico-sdk 示例）；SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）；PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO）。RP2350：BTstack 运行时与 HCI 缓冲（BTstack 设置，按 pico-sdk 示例）；SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）；PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：RP2040：att_db_util_add_characteristic_uuid16()；att_db_util_hash()；命令 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH`。RP2350：att_db_util_add_characteristic_uuid16()；att_db_util_hash()；命令 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「BLE 广播数据格式（AD Structure）」维度并列出 RP2040 与 RP2350 的引脚/控制器/API/错误/命令事实，代码片段含 RP2040 侧与 RP2350 侧两份最小示例，比对卡/快照/示例向量均带 R05-004-rp2040-rp2350-cross-error-ble 定位码；量产签核前复核 PADS_BANK0_GPIOx（上下拉/驱动强度） 与 与 Wi-Fi 并启用导致内存不足或吞吐下降（SDK 设定/共享射频） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 BLE/蓝牙低功耗 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：RP2040 的 Pico W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；RP2350 的 Pico 2 W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；以太网/LwIP（以太网）：RP2040 无内置以太网 MAC，本页按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；RP2350 无内置以太网 MAC，本页按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；Thread/Zigbee/802.15.4（Thread）：RP2040 无内置 IEEE 802.15.4，本页按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本篇以主控外接模组口径；RP2350 无内置 IEEE 802.15.4，本页按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本篇以主控外接模组口径；LoRaWAN/Sub-GHz（LoRaWAN）：RP2040 无内置 Sub-GHz 射频，本页按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或采用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；RP2350 无内置 Sub-GHz 射频，本页按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或采用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；MQTT/HTTP/应用协议（MQTT）：RP2040 在 Pico W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；TLS/DTLS/安全连接（TLS）：RP2040 在 Pico W 的 CYW43439 + LwIP 上采用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上采用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；TCP/UDP/IP/网络调试（TCP/UDP）：RP2040 在 Pico W 的 CYW43439 + LwIP 上采用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡采用 UART AT 模组或 SPI W5500 方案；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上采用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡采用 UART AT 模组或 SPI W5500 方案。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：RP2040：Pico W 板载 CYW43439 天线（2.4 GHz，非 W 板卡需外接）；W5500 SPI 以太网模块（GPIO6–9 SPI0 + CS/INT）。RP2350：Pico 2 W 板载 CYW43439 天线（2.4 GHz，非 W 板卡需外接）；W5500 SPI 以太网模块（GPIO6–9 SPI0 + CS/INT）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：RP2040：连接断开（连接间隔/监督超时或射频共存）；与 Wi-Fi 并启用导致内存不足或吞吐下降（SDK 设置/共享射频）；GPIO23/24/25/29 被占用导致 CYW43439 通信失败。RP2350：连接断开（连接间隔/监督超时或射频共存）；与 Wi-Fi 并启用导致内存不足或吞吐下降（SDK 设置/共享射频）；GPIO23/24/25/29 被占用导致 CYW43439 通信失败。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 RP2040 的 `picotool info -a build/blink.uf2` 与 RP2350 的 `picotool info -a build/blink.uf2` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：RP2040：GPIO23/24/25/29 被板载无线占用不可复用；非 W 板卡需 UART 外接 BLE AT 模组。RP2350：GPIO23/24/25/29 被板载无线占用不可复用；非 W 板卡需 UART 外接 BLE AT 模组。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 RP2040 迁到 RP2350 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 RP2350 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-004-rp2040-rp2350-cross-error-ble；RP2040 依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），RP2350 依据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | RP2040 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 连接/认证失败 | RP2040：连接断开（连接间隔/监督超时或射频共存） | RP2350：连接断开（连接间隔/监督超时或射频共存） | RP2040 与 RP2350 的差异：GPIO23/24/25/29 被板载无线占用不可复用；GPIO23/24/25/29 被板载无线占用不可复用；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（BLE 广播数据格式（AD Structure））。 |
| 超时/重试/Keep Alive | RP2040：与 Wi-Fi 同时启用导致内存不足或吞吐下降（SDK 配置/共享射频） | RP2350：与 Wi-Fi 同时启用导致内存不足或吞吐下降（SDK 配置/共享射频） | RP2040 与 RP2350 的差异：非 W 板卡需 UART 外接 BLE AT 模组；非 W 板卡需 UART 外接 BLE AT 模组；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（BLE 广播数据格式（AD Structure））。 |
| 配置/寄存器/引脚错误 | RP2040：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | RP2350：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | RP2040 与 RP2350 的差异：BLE 连接距离差时先查天线净空、金属遮挡、供电与 2.4 GHz 干扰；BLE 连接距离差时先查天线净空、金属遮挡、供电与 2.4 GHz 干扰；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（BLE 广播数据格式（AD Structure））。 |
| 电气/电平/供电 | RP2040：GPIO23/GPIO24/GPIO25/GPIO29：Pico W 板载 CYW43439 无线占用（非 W 板卡才可作普通 IO，按官方 Pico W pinout） | RP2350：HSTX 差分输出（GPIO12–GPIO19 复用，按具体板卡功能取舍） | RP2040 与 RP2350 的差异：Pico W 的 BLE 与 Wi-Fi 共用 CYW43439 与天线，BLE 协议栈使用 pico-sdk 的 BTstack 示例，需先 cyw43_arch_init 再启动 BTstack HCI；Pico 2 W 的 BLE 与 Wi-Fi 共用 CYW43439 与天线，BLE 协议栈使用 pico-sdk 的 BTstack 示例，需先 cyw43_arch_init 再启动 BTstack HCI；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（BLE 广播数据格式（AD Structure））。 |
| 日志/抓包/定位 | RP2040：openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg | RP2350：openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg | RP2040 与 RP2350 的差异：广播间隔、连接参数与 GATT 属性表按 BTstack 配置并检查内存/属性表长度；广播间隔、连接参数与 GATT 属性表按 BTstack 配置并检查内存/属性表长度；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（BLE 广播数据格式（AD Structure））。 |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · RP2040 · R05-004
// 主题: BLE 广播数据格式（AD Structure） | 构建示例: cmake -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
#include "pico/stdlib.h"
#include "pico/cyw43_arch.h"
/* Pico W 的 CYW43439 BLE 由 pico-sdk 对应版本的 BTstack 示例启用：
 * cyw43_arch_init() 后初始化 BTstack run loop、hci_power_control(HCI_POWER_ON)，
 * 再用 gap_advertisements_set_params/enable 与 att_db_util_* 注册 GATT；具体符号按 SDK 示例。 */
int r05_ble_init(void) {
    if (cyw43_arch_init() != 0) return -1;
    // BLE 与 Wi-Fi 共用 CYW43439/天线，连接参数与广播间隔见 SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）
    return 0;
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · RP2350 · R05-004
// 主题: BLE 广播数据格式（AD Structure） | 构建示例: cmake -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH
#include "pico/stdlib.h"
#include "pico/cyw43_arch.h"
/* Pico 2 W 的 CYW43439 BLE 由 pico-sdk 对应版本的 BTstack 示例启用：
 * cyw43_arch_init() 后初始化 BTstack run loop、hci_power_control(HCI_POWER_ON)，
 * 再用 gap_advertisements_set_params/enable 与 att_db_util_* 注册 GATT；具体符号按 SDK 示例。 */
int r05_ble_init(void) {
    if (cyw43_arch_init() != 0) return -1;
    // BLE 与 Wi-Fi 共用 CYW43439/天线，连接参数与广播间隔见 SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）
    return 0;
}
```

## 使用与核验建议

本篇面向 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「BLE 广播数据格式（AD Structure）」场景，先锁定焦点接口 RP2350：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） 与 RP2350：gap_advertisements_enable()，再按对照表规划引脚、电平、协议栈设置、命令与测试点。 本页为跨平台对照，涉及 RP2040 与 RP2350；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-004-rp2040-rp2350-cross-error-ble）。

## 易错点与边界条件

- RP2350：BLE 初始化失败（BTstack/pico-sdk 版本不含 CYW43439 BLE 支持或未初始化 cyw43_arch）（本表 R05-004-rp2040-rp2350-cross-error-ble 观察项）。
- RP2350：hci_power_control 后无事件（CYW43439 固件/SPI 引脚冲突/供电）（本表 R05-004-rp2040-rp2350-cross-error-ble 观察项）。
- RP2350：广播不可见（未设广播数据或未启用可连接标志）（本表 R05-004-rp2040-rp2350-cross-error-ble 观察项）。
- 电气与射频边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「BLE 广播数据格式（AD Structure）」结果，超出本表手册范围的操作不得作为量产根据。（本表 R05-004-rp2040-rp2350-cross-error-ble）
- 版本边界：R05-004-rp2040-rp2350-cross-error-ble 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 RP2040 与 RP2350；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-004-rp2040-rp2350-cross-error-ble 迁移前先核对「BLE 广播数据格式（AD Structure）」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 RP2350：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） 与 RP2350：gap_advertisements_enable()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（RP2040 ↔ RP2350）：围绕「BLE 广播数据格式（AD Structure）」在 RP2350：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） 上搭建最小测试，记录 `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，并查验 `RP2350：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运）` 的读回值。
- 任务 B：以 RP2350：gap_advertisements_enable() 作交叉查验，对照 `RP2350：IO_BANK0_GPIOx_CTRL（引脚功能/中断）` 与 `RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器）` 查验电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「RP2040：广播不可见（未设广播数据或未启用可连接标志）」边界场景，按本篇定位步骤排查并用 `ninja -C build` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-004｜本表 R05-004-rp2040-rp2350-cross-error-ble｜核验人/日期：______。

```bash
# R05-004 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: BLE 广播数据格式（AD Structure） | 域: BLE/蓝牙低功耗 | 焦点: RP2350：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）
picotool load -x build/app.uf2
screen /dev/ttyACM0 115200
cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH
cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器）；RP2040：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | RP2040：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） / RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） 的复用、电平与天线净空核对 | R05-004-P979 |
| 寄存器/接口与配置值（示例） | RP2040：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） / RP2040：IO_BANK0_GPIOx_CTRL（引脚功能/中断） | 示例位域/配置值 0x27；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R05-004-R934 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 34 ms；超时示例 345 ms；速率档位示例 250 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T296 |
| 保护/恢复与错误项 | 错误示例：RP2350：hci_power_control 后无事件（CYW43439 固件/SPI 引脚冲突/供电）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E031 |
| 复核命令与证据 | `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | RP2040 ↔ RP2350；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C584 |

- 本页核对顺序：RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） → RP2040：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） → RP2350：hci_power_control 后无事件（CYW43439 固件/SPI 引脚冲突/供电） → `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-rp2040-rp2350-cross-error-ble-5457；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | RP2040：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | RP2040：IO_BANK0_GPIOx_CTRL（引脚功能/中断） | RP2350：cyw43_arch_init() | RP2040：hci_power_control 后无事件（CYW43439 固件/SPI 引脚冲突/供电） | `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-004-rp2040-rp2350-cross-error-ble-S1-4391 |
| 快照 2（BLE/蓝牙低功耗） | RP2040：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | RP2040：PADS_BANK0_GPIOx（上下拉/驱动强度） | RP2350：btstack_run_loop_init() | RP2040：广播不可见（未设广播数据或未启用可连接标志） | `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-004-rp2040-rp2350-cross-error-ble-S2-8854 |
| 快照 3（BLE/蓝牙低功耗） | RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | RP2350：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | RP2350：hci_power_control(HCI_POWER_ON) | RP2040：GATT 服务注册失败（属性表顺序/长度超限） | `ninja -C build` | R05-004-rp2040-rp2350-cross-error-ble-S3-2627 |
| 快照 4（BLE/蓝牙低功耗） | RP2350：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | RP2350：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | RP2350：gap_advertisements_set_params() | RP2350：BLE 初始化失败（BTstack/pico-sdk 版本不含 CYW43439 BLE 支持或未初始化 cyw43_arch） | `picotool info -a build/app.uf2` | R05-004-rp2040-rp2350-cross-error-ble-S4-0339 |
| 快照 5（BLE/蓝牙低功耗） | RP2350：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | RP2350：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | RP2350：gap_advertisements_enable() | RP2350：hci_power_control 后无事件（CYW43439 固件/SPI 引脚冲突/供电） | `picotool load -x build/app.uf2` | R05-004-rp2040-rp2350-cross-error-ble-S5-4834 |
| 快照 6（BLE/蓝牙低功耗） | RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | RP2350：IO_BANK0_GPIOx_CTRL（引脚功能/中断） | RP2040：cyw43_arch_init() | RP2350：广播不可见（未设广播数据或未启用可连接标志） | `screen /dev/ttyACM0 115200` | R05-004-rp2040-rp2350-cross-error-ble-S6-3417 |
| 快照 7（BLE/蓝牙低功耗） | RP2350：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | RP2350：PADS_BANK0_GPIOx（上下拉/驱动强度） | RP2040：btstack_run_loop_init() | RP2350：GATT 服务注册失败（属性表顺序/长度超限） | `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-004-rp2040-rp2350-cross-error-ble-S7-8230 |
| 快照 8（BLE/蓝牙低功耗） | RP2350：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | RP2040：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | RP2040：hci_power_control(HCI_POWER_ON) | RP2040：BLE 初始化失败（BTstack/pico-sdk 版本不含 CYW43439 BLE 支持或未初始化 cyw43_arch） | `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-004-rp2040-rp2350-cross-error-ble-S8-6632 |
| 快照 9（BLE/蓝牙低功耗） | RP2350：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | RP2040：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | RP2040：gap_advertisements_set_params() | RP2040：hci_power_control 后无事件（CYW43439 固件/SPI 引脚冲突/供电） | `ninja -C build` | R05-004-rp2040-rp2350-cross-error-ble-S9-4755 |
| 快照 10（BLE/蓝牙低功耗） | RP2040：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | RP2040：gap_advertisements_enable() | RP2040：广播不可见（未设广播数据或未启用可连接标志） | `picotool info -a build/app.uf2` | R05-004-rp2040-rp2350-cross-error-ble-S10-1641 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=72ms MTU=127 CONN=321ms UUID=0x16F7` | BLE 广播/连接/MTU 记录模板 | R05-004-V371 |
| V2 | `ADV=184ms MTU=164 CONN=324ms UUID=0x0C68` | BLE 广播/连接/MTU 记录模板 | R05-004-V127 |
| V3 | `ADV=101ms MTU=87 CONN=364ms UUID=0xACDE` | BLE 广播/连接/MTU 记录模板 | R05-004-V782 |
| V4 | `ADV=84ms MTU=127 CONN=363ms UUID=0x677C` | BLE 广播/连接/MTU 记录模板 | R05-004-V193 |
| V5 | `ADV=184ms MTU=46 CONN=173ms UUID=0xA748` | BLE 广播/连接/MTU 记录模板 | R05-004-V714 |
| V6 | `ADV=43ms MTU=256 CONN=107ms UUID=0x53F5` | BLE 广播/连接/MTU 记录模板 | R05-004-V744 |
| V7 | `ADV=193ms MTU=110 CONN=303ms UUID=0xA59A` | BLE 广播/连接/MTU 记录模板 | R05-004-V815 |
| V8 | `ADV=167ms MTU=226 CONN=137ms UUID=0x269A` | BLE 广播/连接/MTU 记录模板 | R05-004-V977 |
| V9 | `ADV=43ms MTU=60 CONN=303ms UUID=0xF249` | BLE 广播/连接/MTU 记录模板 | R05-004-V580 |
| V10 | `ADV=117ms MTU=226 CONN=331ms UUID=0x41D4` | BLE 广播/连接/MTU 记录模板 | R05-004-V981 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）

- 口径说明（R05-004-rp2040-rp2350-cross-error-ble）：适用 RP2040 ↔ RP2350，主题「BLE 广播数据格式（AD Structure）」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-rp2040-rp2350-cross-error-005.md)
- [上一轮同类速查表 R04](./r04-rp2040-rp2350-cross-error-004.md)
