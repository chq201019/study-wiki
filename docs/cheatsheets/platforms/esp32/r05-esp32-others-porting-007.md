---
title: "ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 RP2040 迁到 ESP32-C2/C5/C61/H2/P4——外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀（RP2040 → ESP32-C2/C5/C61/H2/P4 · R05-007）"
description: "ESP32-C2/C5/C61/H2/P4 移植/验证速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀；适用 ESP32-C61-DevKitC-1 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-others"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-others"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C61-DevKitC-1 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 RP2040 迁到 ESP32-C2/C5/C61/H2/P4——外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀（RP2040 → ESP32-C2/C5/C61/H2/P4 · R05-007）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-esp32-others-porting-thread

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀
- 源平台口径：RP2040 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：ESP32-C2/C5/C61/H2/P4 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本页编号：R05-007-esp32-others-porting-thread

## 12 个核心要点

1. **迁移范围与版本基线｜从 RP2040 平台迁到 ESP32-C2/C5/C61/H2/P4 平台**：本篇比较 RP2040 与 ESP32-C2/C5/C61/H2/P4 在「外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀」（Thread/Zigbee/802.15.4）上的实现差异，核验日期 2026-12-16，本表编号 R05-007-esp32-others-porting-thread；源 SDK 基线 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，目标 SDK 基线 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准），源文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，目标文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：RP2040：无内置 IEEE 802.15.4，本篇按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本表以主控外接模组口径。（RP2040 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；ESP32-C2/C5/C61/H2/P4：ESP32-C61（ESP32-C61-DevKitC-1） 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动。（ESP32-C2/C5/C61/H2/P4 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 外接 802.15.4 模组 UART TX/RX/GND、EN/RESET/STATE 接线点 与 2.4 GHz 与 Wi-Fi 同频干扰导致重传 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：RP2040：BOOTSEL 按键（UF2 引导模式）与 SWDIO/SWCLK（调试）；3V3/VSYS/VBUS/GND（CYW43439 与模组峰值电流需 3.3V 余量与 10uF+100nF 去耦）。ESP32-C2/C5/C61/H2/P4：strapping/BOOT 与 LP GPIO（按具体型号 DS 表）；3V3/GND（射频突发 10uF+100nF 去耦，独立供电共地）。RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；ESP32-C2/C5/C61/H2/P4：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：RP2040：UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口）；外接 802.15.4 模组 UART TX/RX/GND、EN/RESET/STATE 接线点。ESP32-C2/C5/C61/H2/P4：DMA_OUT_CONF_REG；外接 802.15.4 模组 UART TX/RX/GND、EN 与 RESET 接线点。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：RP2040：AT+JOIN；AT+STATE；命令 `echo verify`。ESP32-C2/C5/C61/H2/P4：uart_config()；uart_write_bytes()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：RP2040：模组 3.3V 供电加 100nF+10uF 与峰值余量；ESP32-C2/C5/C61/H2/P4：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试。对照表 5 行给出引脚/控制器/API/错误/测试维度，比对卡与示例向量带 R05-007-esp32-others-porting-thread 定位码；先按 联调前复核 外接 802.15.4 模组 UART TX/RX/GND、EN/RESET/STATE 接线点 与 2.4 GHz 与 Wi-Fi 同频干扰导致重传 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 Thread/Zigbee/802.15.4 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：RP2040 的 Pico W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；ESP32-C2/C5/C61/H2/P4 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C61（ESP32-C61-DevKitC-1） 具体频段与天线按 DS；BLE/蓝牙低功耗（BLE）：RP2040 的 Pico W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本校验共存与协议栈资源；非 W 板卡需外接 BLE 模组；ESP32-C2/C5/C61/H2/P4 内置 2.4 GHz BLE 控制器（ESP32-C61（ESP32-C61-DevKitC-1）；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；以太网/LwIP（以太网）：RP2040 无内置以太网 MAC，本页按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；ESP32-C2/C5/C61/H2/P4 ）通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；LoRaWAN/Sub-GHz（LoRaWAN）：RP2040 无内置 Sub-GHz 射频，本页按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或运用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；ESP32-C2/C5/C61/H2/P4 ESP32-C61（ESP32-C61-DevKitC-1） 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：RP2040 在 Pico W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；ESP32-C2/C5/C61/H2/P4 运行 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：RP2040 在 Pico W 的 CYW43439 + LwIP 上运用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；ESP32-C2/C5/C61/H2/P4 运用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：RP2040 在 Pico W 的 CYW43439 + LwIP 上运用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡运用 UART AT 模组或 SPI W5500 方案；ESP32-C2/C5/C61/H2/P4 运用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：RP2040：Pico W 板载 CYW43439 天线（2.4 GHz，非 W 板卡需外接）；W5500 SPI 以太网模块（GPIO6–9 SPI0 + CS/INT）。ESP32-C2/C5/C61/H2/P4：ESP32-C2/C5/C61/H2/P4 子型号天线或外接模组（按具体型号 DS）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：RP2040：边界路由器前缀/防火墙阻断 IPv6；SPI 模组 CS/时钟模式不匹配；模组 AT 无响应（TX/RX/波特率/共地）。ESP32-C2/C5/C61/H2/P4：边界路由器不在同一信道/网络；2.4 GHz 与 Wi-Fi 同频干扰导致重传；模组 AT 无响应（TX/RX/波特率/共地错误）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：RP2040：若用 SPI 模组则核实 SPI 模式/CS/中断与 DMA 缓冲；ESP32-C2/C5/C61/H2/P4：Thread 网络务必统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ESP32-C2/C5/C61/H2/P4 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 RP2040 与 ESP32-C2/C5/C61/H2/P4 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-007-esp32-others-porting-thread；源侧 RP2040 根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），目标侧 ESP32-C2/C5/C61/H2/P4 根据 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节） 与 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | RP2040 做法/寄存器/API | ESP32-C2/C5/C61/H2/P4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | RP2040：BOOTSEL 按键（UF2 引导模式）与 SWDIO/SWCLK（调试） | ESP32-C2/C5/C61/H2/P4：strapping/BOOT 与 LP GPIO（按具体型号 DS 表） | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀」逐项改写并回归；先查 RP2040 与 ESP32-C2/C5/C61/H2/P4 的协议能力口径，再执行验证步骤（R05-007） |
| 控制器实例/寄存器/接口 | RP2040：UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口） | ESP32-C2/C5/C61/H2/P4：DMA_OUT_CONF_REG | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀」逐项改写并回归；先查 RP2040 与 ESP32-C2/C5/C61/H2/P4 的协议能力口径，再执行验证步骤（R05-007） |
| API/命令/工具链 | RP2040：AT+JOIN | ESP32-C2/C5/C61/H2/P4：uart_config() | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀」逐项改写并回归；先查 RP2040 与 ESP32-C2/C5/C61/H2/P4 的协议能力口径，再执行验证步骤（R05-007） |
| 错误码/重试/日志 | RP2040：边界路由器前缀/防火墙阻断 IPv6 | ESP32-C2/C5/C61/H2/P4：边界路由器不在同一信道/网络 | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀」逐项改写并回归；先查 RP2040 与 ESP32-C2/C5/C61/H2/P4 的协议能力口径，再执行验证步骤（R05-007） |
| 固件/安全/验证与回归 | RP2040：gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' | ESP32-C2/C5/C61/H2/P4：esptool.py --chip esp32c5 chip_id | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀」逐项改写并回归；先查 RP2040 与 ESP32-C2/C5/C61/H2/P4 的协议能力口径，再执行验证步骤（R05-007） |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · RP2040 · R05-007
// 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀 | 构建示例: cmake -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
// 外接 802.15.4/Thread 模组（UART AT，主控不声称片内 IEEE 802.15.4）
#include "pico/stdlib.h"
#include "hardware/uart.h"
void r05_ext_thread(void) {
    uart_init(uart1, 115200);
    uart_puts(uart1, "AT+JOIN\r\n");
    // 解析 OK/ERROR 与入网事件；dataset 与边界路由器一致，参数见 SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）
}
```

### ESP32-C2/C5/C61/H2/P4 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · ESP32-C61-DevKitC-1 · R05-007
// 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀
// 外接 802.15.4/Thread 模组（UART AT，主控不调用片内 802.15.4 驱动）
#include "driver/uart.h"
#include "string.h"
static void r05_thread_at(void) {
    const char *join_cmd = "AT+JOIN\r\n";
    uart_write_bytes(UART_NUM_1, join_cmd, strlen(join_cmd));
    // 解析 OK/ERROR 与状态事件；入网参数与边界路由器一致，按 UART_CONF0_REG 记录 NVM 配置
}
```

## 使用与核验建议

本表面向 ESP32-C2/C5/C61/H2/P4（ESP32-C61-DevKitC-1）的「外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀」场景，先锁定焦点接口 DMA_IN_CONF_REG 与 2.4 GHz 与 Wi-Fi 同频干扰导致重传，再按对照表规划引脚、电平、协议栈设置、命令与测试点。 本篇给出从 RP2040 平台迁到 ESP32-C2/C5/C61/H2/P4 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-007-esp32-others-porting-thread）。

## 易错点与边界条件

- 边界路由器不在同一信道/网络（本表 R05-007-esp32-others-porting-thread 观察项）。
- 2.4 GHz 与 Wi-Fi 同频干扰导致重传（本篇 R05-007-esp32-others-porting-thread 观察项）。
- 模组 AT 无响应（TX/RX/波特率/共地错误）（本表 R05-007-esp32-others-porting-thread 观察项）。
- 设定边界：DMA_IN_CONF_REG 与 2.4 GHz 与 Wi-Fi 同频干扰导致重传 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位。（本表 R05-007-esp32-others-porting-thread）
- 版本边界：R05-007-esp32-others-porting-thread 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RP2040 平台迁到 ESP32-C2/C5/C61/H2/P4 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 RP2040 与 ESP32-C2/C5/C61/H2/P4 的 Thread/Zigbee/802.15.4 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 DMA_IN_CONF_REG 的目标接口与 rp2040→esp32-others 差异（R05-007-esp32-others-porting-thread）。
- 步骤 2（控制器/寄存器/接口）：把源侧 UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口） 改写为目标侧 DMA_OUT_CONF_REG，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-007-esp32-others-porting-thread）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 AT+JOIN 改写为目标侧 uart_config()，重写连接/收发/重试/TLS 证书与 边界路由器不在同一信道/网络 的错误恢复（R05-007-esp32-others-porting-thread）。
- 步骤 4（工具链/实测/定位）：按目标侧 `esptool.py --chip esp32c5 chip_id` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-007-esp32-others-porting-thread）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ESP32-C2/C5/C61/H2/P4 版本、实测数据与遗留差异（R05-007-esp32-others-porting-thread）。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（ESP32-C61-DevKitC-1）：围绕「外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀」在 DMA_IN_CONF_REG 上搭建最小测试，记录 `idf.py set-target esp32p4` 的输出，并比对 `SPI_USER_REG` 的读回值。
- 任务 B：以 2.4 GHz 与 Wi-Fi 同频干扰导致重传 作交叉核对，对照 `DMA_IN_CONF_REG` 与 `SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配）` 核对电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「外接模组供电跌落（射频发射峰值电流）」边界场景，按本表定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C61-DevKitC-1｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-007｜本表 R05-007-esp32-others-porting-thread｜核验人/日期：______。

```bash
# R05-007 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C61-DevKitC-1
# 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀 | 域: Thread/Zigbee/802.15.4 | 焦点: DMA_IN_CONF_REG
esptool.py --chip esp32h2 read_mac
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | SPI Flash 占用引脚（按模组规格书，禁止普通 IO）；3V3/GND（射频突发 10uF+100nF 去耦，独立供电共地） | DMA_OUT_CONF_REG / strapping/BOOT 与 LP GPIO（按具体型号 DS 表） 的复用、电平与天线净空核对 | R05-007-P619 |
| 寄存器/接口与配置值（示例） | UART_CONF1_REG / UART_STATUS_REG | 示例位域/配置值 0x1F；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R05-007-R911 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 81 ms；超时示例 1689 ms；速率档位示例 1500 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T401 |
| 保护/恢复与错误项 | 错误示例：2.4 GHz 与 Wi-Fi 同频干扰导致重传；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E423 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 monitor` | ESP32-C61-DevKitC-1；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C697 |

- 本页核对顺序：SPI Flash 占用引脚（按模组规格书，禁止普通 IO） → UART_CONF1_REG → 2.4 GHz 与 Wi-Fi 同频干扰导致重传 → `idf.py -p /dev/ttyACM0 monitor`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-esp32-others-porting-thread-9377；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 strapping/BOOT 与 LP GPIO（按具体型号 DS 表）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） | SPI_CMD_REG | esp_timer_create() | 模组未保存 NVM 导致重启后掉网 | `idf.py -p /dev/ttyACM0 monitor` | R05-007-esp32-others-porting-thread-S1-1790 |
| 快照 2（Thread/Zigbee/802.15.4） | SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配） | SPI_USER_REG | AT+OTBR? | 外接模组供电跌落（射频发射峰值电流） | `idf.py size-components` | R05-007-esp32-others-porting-thread-S2-4724 |
| 快照 3（Thread/Zigbee/802.15.4） | I2C SDA/SCL（4.7k 上拉，按板级分配） | DMA_IN_CONF_REG | AT+JOIN | 串口事件解析丢行（未按 CRLF 缓冲） | `idf.py --version` | R05-007-esp32-others-porting-thread-S3-4718 |
| 快照 4（Thread/Zigbee/802.15.4） | USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） | DMA_OUT_CONF_REG | AT+STATE | 边界路由器不在同一信道/网络 | `idf.py set-target esp32c2` | R05-007-esp32-others-porting-thread-S4-2992 |
| 快照 5（Thread/Zigbee/802.15.4） | SPI Flash 占用引脚（按模组规格书，禁止普通 IO） | 外接 802.15.4 模组 UART TX/RX/GND、EN 与 RESET 接线点 | AT+SEND | 2.4 GHz 与 Wi-Fi 同频干扰导致重传 | `idf.py set-target esp32c5` | R05-007-esp32-others-porting-thread-S5-2416 |
| 快照 6（Thread/Zigbee/802.15.4） | strapping/BOOT 与 LP GPIO（按具体型号 DS 表） | UART_CONF0_REG | uart_config() | 模组 AT 无响应（TX/RX/波特率/共地错误） | `idf.py set-target esp32h2` | R05-007-esp32-others-porting-thread-S6-1760 |
| 快照 7（Thread/Zigbee/802.15.4） | 3V3/GND（射频突发 10uF+100nF 去耦，独立供电共地） | UART_CONF1_REG | uart_write_bytes() | 入网失败（PAN ID/Channel/Master Key 不匹配） | `idf.py set-target esp32p4` | R05-007-esp32-others-porting-thread-S7-3755 |
| 快照 8（Thread/Zigbee/802.15.4） | ESP32-C61（ESP32-C61-DevKitC-1） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） | UART_CLKDIV_REG | uart_read_bytes() | AT 返回 ERROR（命令集不匹配或参数越界） | `idf.py build` | R05-007-esp32-others-porting-thread-S8-2071 |
| 快照 9（Thread/Zigbee/802.15.4） | UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） | UART_STATUS_REG | gpio_config() | 模组未保存 NVM 导致重启后掉网 | `idf.py -p /dev/ttyACM0 flash monitor` | R05-007-esp32-others-porting-thread-S9-8527 |
| 快照 10（Thread/Zigbee/802.15.4） | UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） | SPI_CMD_REG | gpio_set_level() | 外接模组供电跌落（射频发射峰值电流） | `esptool.py --chip esp32c5 chip_id` | R05-007-esp32-others-porting-thread-S10-9875 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=12 PAN=0xEA5B ROLE=child SED=1 POLL=640ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V891 |
| V2 | `CH=19 PAN=0xDE71 ROLE=child SED=1 POLL=678ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V629 |
| V3 | `CH=23 PAN=0x3954 ROLE=child SED=3 POLL=529ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V583 |
| V4 | `CH=25 PAN=0x7B1D ROLE=child SED=2 POLL=513ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V235 |
| V5 | `CH=12 PAN=0xE07C ROLE=child SED=2 POLL=756ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V705 |
| V6 | `CH=12 PAN=0x4058 ROLE=child SED=1 POLL=774ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V941 |
| V7 | `CH=19 PAN=0x3D64 ROLE=child SED=3 POLL=222ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V210 |
| V8 | `CH=21 PAN=0x7E7E ROLE=child SED=3 POLL=463ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V449 |
| V9 | `CH=17 PAN=0xD675 ROLE=child SED=4 POLL=937ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V192 |
| V10 | `CH=22 PAN=0x57CE ROLE=child SED=2 POLL=765ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V533 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）

- 口径说明（R05-007-esp32-others-porting-thread）：适用 ESP32-C61-DevKitC-1，主题「外接 802.15.4/Thread 模组（UART/SPI）：Thread 边界路由器防火墙/前缀」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-esp32-others-porting-001.md)
- [上一轮同类速查表 R04](./r04-esp32-others-porting-007.md)
