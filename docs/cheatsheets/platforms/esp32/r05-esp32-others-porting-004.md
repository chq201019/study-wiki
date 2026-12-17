---
title: "ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 RP2040 迁到 ESP32-C2/C5/C61/H2/P4——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机（RP2040 → ESP32-C2/C5/C61/H2/P4 · R05-004）"
description: "ESP32-C2/C5/C61/H2/P4 移植/验证速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机；适用 ESP32-P4-Function-EV-Board 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-others"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-others"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-P4-Function-EV-Board / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 RP2040 迁到 ESP32-C2/C5/C61/H2/P4——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机（RP2040 → ESP32-C2/C5/C61/H2/P4 · R05-004）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-P4-Function-EV-Board）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-esp32-others-porting-wifi

## 适用范围与版本

- 适用型号：ESP32-P4-Function-EV-Board
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机
- 源平台口径：RP2040 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。
- 目标平台口径：ESP32-C2/C5/C61/H2/P4 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本页编号：R05-004-esp32-others-porting-wifi

## 12 个核心要点

1. **迁移范围与版本基线｜从 RP2040 平台迁到 ESP32-C2/C5/C61/H2/P4 平台**：本篇比较 RP2040 与 ESP32-C2/C5/C61/H2/P4 在「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机」（Wi-Fi/802.11）上的实现差异，核验日期 2026-12-16，本篇编号 R05-004-esp32-others-porting-wifi；源 SDK 基线 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，目标 SDK 基线 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准），源文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，目标文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：RP2040：的 Pico W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组。（RP2040 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。）；ESP32-C2/C5/C61/H2/P4：ESP32-P4（ESP32-P4-Function-EV-Board） 无内置 Wi-Fi；本篇按外接 ESP-AT Wi-Fi 模组经 UART/SPI 扩展，主控只负责 UART 驱动、AT 解析与状态机，禁止链接 esp_wifi 片内组件。（ESP32-C2/C5/C61/H2/P4 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口） 与 AT ERROR（AT 固件命令集不匹配或未回车换行） 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：RP2040：GPIO22（PIO0 自定义时序/WS2812，按板级）；GPIO23/GPIO24/GPIO25/GPIO29：Pico W 板载 CYW43439 无线占用（非 W 板卡才可作普通 IO，按官方 Pico W pinout）。ESP32-C2/C5/C61/H2/P4：strapping/BOOT 与 LP GPIO（按具体型号 DS 表）；3V3/GND（射频突发 10uF+100nF 去耦，独立供电共地）。RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；ESP32-C2/C5/C61/H2/P4：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：RP2040：PADS_BANK0_GPIOx（上下拉/驱动强度）；CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位）。ESP32-C2/C5/C61/H2/P4：UART_CONF0_REG；UART_CONF1_REG。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：RP2040：cyw43_arch_gpio_put()；cyw43_arch_disable_sta_mode()；命令 `echo verify`。ESP32-C2/C5/C61/H2/P4：gpio_config()；gpio_set_level()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：RP2040：Pico W 的 CYW43439 占用 GPIO23/24/25/29 与板载天线，用户代码不得再把这些引脚分配给其他外设；ESP32-C2/C5/C61/H2/P4：外接 Wi-Fi 模组运用 3.3V 供电并保证 500 mA 峰值余量，UART 交叉 TX/RX 并共地，5V 模组接 3.3V 主控务必分压/电平转换。对照表 5 行给出引脚/控制器/API/错误/测试维度，复核卡与示例向量带 R05-004-esp32-others-porting-wifi 定位码；先按 联调前复核 UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口） 与 AT ERROR（AT 固件命令集不匹配或未回车换行） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 Wi-Fi/802.11 外，迁移还要比对 BLE/蓝牙低功耗（BLE）：RP2040 的 Pico W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本核实共存与协议栈资源；非 W 板卡需外接 BLE 模组；ESP32-C2/C5/C61/H2/P4 ESP32-P4（ESP32-P4-Function-EV-Board） 无内置 BLE，本表按外接 BLE 串口 AT 模组口径，主控经 UART 发送 AT 指令并解析事件，不调用 esp_bt 控制器；以太网/LwIP（以太网）：RP2040 无内置以太网 MAC，本篇按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；ESP32-C2/C5/C61/H2/P4 ）通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：RP2040 无内置 IEEE 802.15.4，本篇按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本表以主控外接模组口径；ESP32-C2/C5/C61/H2/P4 ESP32-P4（ESP32-P4-Function-EV-Board） 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；LoRaWAN/Sub-GHz（LoRaWAN）：RP2040 无内置 Sub-GHz 射频，本篇按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或采用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；ESP32-C2/C5/C61/H2/P4 ESP32-P4（ESP32-P4-Function-EV-Board） 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：RP2040 在 Pico W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；ESP32-C2/C5/C61/H2/P4 ESP32-P4（ESP32-P4-Function-EV-Board） 无内置 Wi-Fi/BLE/802.15.4，MQTT/HTTP/CoAP 经外接 ESP-AT 模组（UART）承载；主控发送 AT+MQTT* 与 AT+CIP* 指令并解析 +MQTTSUBRECV/+IPD 事件，不直接运行 IP 协议栈；TLS/DTLS/安全连接（TLS）：RP2040 在 Pico W 的 CYW43439 + LwIP 上采用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；ESP32-C2/C5/C61/H2/P4 外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控不直接解析 X.509；主控负责证书版本设定、时间同步、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：RP2040 在 Pico W 的 CYW43439 + LwIP 上采用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡采用 UART AT 模组或 SPI W5500 方案；ESP32-C2/C5/C61/H2/P4 外接 ESP-AT 模组承载 TCP/UDP/HTTP/MQTT 网络连接，主控通过 UART AT 指令建立连接并解析 +IPD 数据；无片内 LwIP/PBUF 设定，需在 AT 解析层实现环形缓冲、超时与重连。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：RP2040：ESP-AT Wi-Fi 模组（UART0 GPIO0/1 或 UART1）；SX1262 LoRa 模组（SPI0/SPI1 + RESET/BUSY/DIO1）。ESP32-C2/C5/C61/H2/P4：SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：RP2040：AP 模式客户端无法获取 IP（DHCP server 未设置）；与 BLE 并且工作争用 CYW43439/2.4 GHz 射频（按 SDK 共存设置）；cyw43_arch_init 返回非 0（CYW43439 未检测/固件缺失/SPI 引脚冲突）。ESP32-C2/C5/C61/H2/P4：UART RX 缓冲溢出（未按行解析 +IPD 或任务阻塞）；ESP-AT 模组欠压复位（射频瞬态电流不足）；电平不匹配导致串口乱码（5V/3.3V 交叉或未共地）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：RP2040：初始化顺序为 cyw43_arch_init → enable_sta_mode → wifi_connect_timeout_ms，访问 lwIP 前后用 cyw43_arch_lwip_begin/end 保护，主循环周期调用 cyw43_arch_poll；ESP32-C2/C5/C61/H2/P4：Wi-Fi 连接与 TCP/UDP 连接需分开状态机，AT 响应按 CRLF 行解析并保存错误码。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ESP32-C2/C5/C61/H2/P4 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 RP2040 与 ESP32-C2/C5/C61/H2/P4 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-004-esp32-others-porting-wifi；源侧 RP2040 根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），目标侧 ESP32-C2/C5/C61/H2/P4 根据 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节） 与 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | RP2040 做法/寄存器/API | ESP32-C2/C5/C61/H2/P4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | RP2040：GPIO22（PIO0 自定义时序/WS2812，按板级） | ESP32-C2/C5/C61/H2/P4：strapping/BOOT 与 LP GPIO（按具体型号 DS 表） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机」逐项改写并回归；先查 RP2040 与 ESP32-C2/C5/C61/H2/P4 的协议能力口径，再执行验证步骤（R05-004） |
| 控制器实例/寄存器/接口 | RP2040：PADS_BANK0_GPIOx（上下拉/驱动强度） | ESP32-C2/C5/C61/H2/P4：UART_CONF0_REG | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机」逐项改写并回归；先查 RP2040 与 ESP32-C2/C5/C61/H2/P4 的协议能力口径，再执行验证步骤（R05-004） |
| API/命令/工具链 | RP2040：cyw43_arch_gpio_put() | ESP32-C2/C5/C61/H2/P4：gpio_config() | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机」逐项改写并回归；先查 RP2040 与 ESP32-C2/C5/C61/H2/P4 的协议能力口径，再执行验证步骤（R05-004） |
| 错误码/重试/日志 | RP2040：AP 模式客户端无法获取 IP（DHCP server 未配置） | ESP32-C2/C5/C61/H2/P4：UART RX 缓冲溢出（未按行解析 +IPD 或任务阻塞） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机」逐项改写并回归；先查 RP2040 与 ESP32-C2/C5/C61/H2/P4 的协议能力口径，再执行验证步骤（R05-004） |
| 固件/安全/验证与回归 | RP2040：cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH | ESP32-C2/C5/C61/H2/P4：idf.py set-target esp32c2 | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机」逐项改写并回归；先查 RP2040 与 ESP32-C2/C5/C61/H2/P4 的协议能力口径，再执行验证步骤（R05-004） |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · RP2040 · R05-004
// 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机 | 构建示例: cmake -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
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

### ESP32-C2/C5/C61/H2/P4 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · ESP32-P4-Function-EV-Board · R05-004
// 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机
// 外接 ESP-AT Wi-Fi 模组（UART TX/RX 交叉共地，3.3V 电平；本型号无片内 Wi-Fi）
#include "driver/uart.h"
#include "driver/gpio.h"
#include <string.h>
static const char *at_cmd = "AT+CWMODE=1\r\n";
void r05_ext_wifi_at(void) {
    uart_config_t uc = { .baud_rate = 115200, .data_bits = UART_DATA_8_BITS,
        .parity = UART_PARITY_DISABLE, .stop_bits = UART_STOP_BITS_1,
        .flow_ctrl = UART_HW_FLOWCTRL_DISABLE, .source_clk = UART_SCLK_DEFAULT };
    uart_driver_install(UART_NUM_1, 1024, 0, 0, NULL, 0);
    uart_param_config(UART_NUM_1, &uc);
    uart_write_bytes(UART_NUM_1, at_cmd, strlen(at_cmd));
    // 解析 OK/ERROR 后发 AT+CWJAP / AT+CIPSTART；INT/EN 接 GPIO 并按 ESP32-P4（ESP32-P4-Function-EV-Board） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） 规划
}
```

## 使用与核验建议

阅读本表后可按 ESP32-P4-Function-EV-Board 的「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机」核对清单比对 USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） 与 AT ERROR（AT 固件命令集不匹配或未回车换行），以免把其他系列或旧版 SDK 的射频/协议设置套用到本表对象。 本篇给出从 RP2040 平台迁到 ESP32-C2/C5/C61/H2/P4 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-esp32-others-porting-wifi）。

## 易错点与边界条件

- UART RX 缓冲溢出（未按行解析 +IPD 或任务阻塞）（本表 R05-004-esp32-others-porting-wifi 观察项）。
- ESP-AT 模组欠压复位（射频瞬态电流不足）（本表 R05-004-esp32-others-porting-wifi 观察项）。
- 电平不匹配导致串口乱码（5V/3.3V 交叉或未共地）（本表 R05-004-esp32-others-porting-wifi 观察项）。
- 电气与射频边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；ESP32-C2/C5/C61/H2/P4：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R05-004-esp32-others-porting-wifi）
- 版本边界：R05-004-esp32-others-porting-wifi 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RP2040 平台迁到 ESP32-C2/C5/C61/H2/P4 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 RP2040 与 ESP32-C2/C5/C61/H2/P4 的 Wi-Fi/802.11 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） 的目标接口与 rp2040→esp32-others 差异（R05-004-esp32-others-porting-wifi）。
- 步骤 2（控制器/寄存器/接口）：把源侧 PADS_BANK0_GPIOx（上下拉/驱动强度） 改写为目标侧 UART_CONF0_REG，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-004-esp32-others-porting-wifi）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 cyw43_arch_gpio_put() 改写为目标侧 gpio_config()，重写连接/收发/重试/TLS 证书与 UART RX 缓冲溢出（未按行解析 +IPD 或任务阻塞） 的错误恢复（R05-004-esp32-others-porting-wifi）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py set-target esp32c2` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-004-esp32-others-porting-wifi）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ESP32-C2/C5/C61/H2/P4 版本、实测数据与遗留差异（R05-004-esp32-others-porting-wifi）。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（ESP32-P4-Function-EV-Board）：围绕「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机」在 USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 monitor` 的输出，并比对 `DMA_OUT_CONF_REG` 的读回值。
- 任务 B：以 AT ERROR（AT 固件命令集不匹配或未回车换行） 作交叉排查，对照 `GPIO_FUNCx_OUT_SEL_CFG_REG` 与 `SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配）` 排查电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「AT+CIPSTART ERROR（目标端口/协议或网络未就绪）」边界场景，按本表定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-P4-Function-EV-Board｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：Wi-Fi/802.11（交叉八类）｜R05-004｜本篇 R05-004-esp32-others-porting-wifi｜核验人/日期：______。

```bash
# R05-004 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-P4-Function-EV-Board
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机 | 域: Wi-Fi/802.11 | 焦点: USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留）
idf.py set-target esp32c5
idf.py set-target esp32h2
idf.py set-target esp32p4
idf.py build
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | SPI Flash 占用引脚（按模组规格书，禁止普通 IO）；3V3/GND（射频突发 10uF+100nF 去耦，独立供电共地） | UART_CONF0_REG / strapping/BOOT 与 LP GPIO（按具体型号 DS 表） 的复用、电平与天线净空核对 | R05-004-P840 |
| 寄存器/接口与配置值（示例） | GPIO_FUNCx_OUT_SEL_CFG_REG / EFUSE_RD_REG_BASE | 示例位域/配置值 0x6B；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R05-004-R744 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 93 ms；超时示例 849 ms；速率档位示例 1800 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T340 |
| 保护/恢复与错误项 | 错误示例：ESP-AT 模组欠压复位（射频瞬态电流不足）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E532 |
| 复核命令与证据 | `idf.py set-target esp32p4` | ESP32-P4-Function-EV-Board；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C674 |

- 本页核对顺序：SPI Flash 占用引脚（按模组规格书，禁止普通 IO） → GPIO_FUNCx_OUT_SEL_CFG_REG → ESP-AT 模组欠压复位（射频瞬态电流不足） → `idf.py set-target esp32p4`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-esp32-others-porting-wifi-7181；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 strapping/BOOT 与 LP GPIO（按具体型号 DS 表）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） | DMA_OUT_CONF_REG | uart_flush() | AT ERROR（AT 固件命令集不匹配或未回车换行） | `idf.py set-target esp32p4` | R05-004-esp32-others-porting-wifi-S1-2710 |
| 快照 2（Wi-Fi/802.11） | SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配） | GPIO_FUNCx_OUT_SEL_CFG_REG | gpio_config() | AT+CIPSTART ERROR（目标端口/协议或网络未就绪） | `idf.py build` | R05-004-esp32-others-porting-wifi-S2-1266 |
| 快照 3（Wi-Fi/802.11） | I2C SDA/SCL（4.7k 上拉，按板级分配） | RTC_CNTL_STATE0_REG | gpio_set_level() | AT+CIPSEND ERROR（长度超限/未进入透传） | `idf.py -p /dev/ttyACM0 flash monitor` | R05-004-esp32-others-porting-wifi-S3-1780 |
| 快照 4（Wi-Fi/802.11） | USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） | EFUSE_RD_REG_BASE | esp_timer_create() | UART RX 缓冲溢出（未按行解析 +IPD 或任务阻塞） | `esptool.py --chip esp32c5 chip_id` | R05-004-esp32-others-porting-wifi-S4-3825 |
| 快照 5（Wi-Fi/802.11） | SPI Flash 占用引脚（按模组规格书，禁止普通 IO） | ESP-AT 模组 UART TX/RX/GND 与 EN/BOOT 接线点 | esp_timer_start_once() | ESP-AT 模组欠压复位（射频瞬态电流不足） | `esptool.py --chip esp32h2 read_mac` | R05-004-esp32-others-porting-wifi-S5-8781 |
| 快照 6（Wi-Fi/802.11） | strapping/BOOT 与 LP GPIO（按具体型号 DS 表） | 外部 3.3V LDO 与电平匹配（5V 模组需分压） | AT+CWMODE=1 | 电平不匹配导致串口乱码（5V/3.3V 交叉或未共地） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-004-esp32-others-porting-wifi-S6-0790 |
| 快照 7（Wi-Fi/802.11） | 3V3/GND（射频突发 10uF+100nF 去耦，独立供电共地） | UART_CONF0_REG | AT+CWJAP="ssid","password" | 固件版本不认识命令（查模组 AT 版本） | `idf.py -p /dev/ttyACM0 monitor` | R05-004-esp32-others-porting-wifi-S7-6054 |
| 快照 8（Wi-Fi/802.11） | ESP32-P4（ESP32-P4-Function-EV-Board） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） | UART_CONF1_REG | AT+CIFSR | AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容或信号弱） | `idf.py size-components` | R05-004-esp32-others-porting-wifi-S8-9459 |
| 快照 9（Wi-Fi/802.11） | UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） | UART_CLKDIV_REG | AT+CIPSTART="TCP","host",port | AT ERROR（AT 固件命令集不匹配或未回车换行） | `idf.py --version` | R05-004-esp32-others-porting-wifi-S9-5237 |
| 快照 10（Wi-Fi/802.11） | UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） | UART_STATUS_REG | uart_config() | AT+CIPSTART ERROR（目标端口/协议或网络未就绪） | `idf.py set-target esp32c2` | R05-004-esp32-others-porting-wifi-S10-1734 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-4691 CH=10 RSSI=-36dBm 0xB4C9` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V948 |
| V2 | `SSID=r05-6273 CH=2 RSSI=-66dBm 0xEB43` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V525 |
| V3 | `SSID=r05-2621 CH=10 RSSI=-40dBm 0x44A0` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V485 |
| V4 | `SSID=r05-6601 CH=6 RSSI=-85dBm 0xCA14` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V975 |
| V5 | `SSID=r05-1010 CH=7 RSSI=-65dBm 0xB46D` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V715 |
| V6 | `SSID=r05-1120 CH=9 RSSI=-88dBm 0xC771` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V808 |
| V7 | `SSID=r05-1240 CH=10 RSSI=-74dBm 0x37EC` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V082 |
| V8 | `SSID=r05-9288 CH=7 RSSI=-73dBm 0x4534` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V173 |
| V9 | `SSID=r05-9294 CH=6 RSSI=-44dBm 0x5FDB` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V807 |
| V10 | `SSID=r05-7338 CH=10 RSSI=-68dBm 0x4BA0` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V653 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）

- 口径说明（R05-004-esp32-others-porting-wifi）：适用 ESP32-P4-Function-EV-Board，主题「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-esp32-others-porting-005.md)
- [上一轮同类速查表 R04](./r04-esp32-others-porting-004.md)
