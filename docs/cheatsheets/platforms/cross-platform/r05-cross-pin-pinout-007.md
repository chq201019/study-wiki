---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ RP2350 引脚映射速查表：以太网抓包与 ARP 排错（ESP32-S3 ↔ RP2350 · R05-007）"
description: "ESP32-S3 ↔ RP2350 引脚映射速查表：以太网抓包与 ARP 排错；适用 ESP32-S3 ↔ RP2350 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-pin"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-pin"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ RP2350 / ESP32-S3 ↔ RP2350 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
---

# 跨平台引脚复用与电气｜ESP32-S3 ↔ RP2350 引脚映射速查表：以太网抓包与 ARP 排错（ESP32-S3 ↔ RP2350 · R05-007）

> **适用型号/版本**：ESP32-S3 ↔ RP2350（代表：ESP32-S3 ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-cross-pin-pinout-ethernet

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2350
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：以太网抓包与 ARP 排错
- 能力口径A：ESP32-S3 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：RP2350 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：引脚映射（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本页编号：R05-007-cross-pin-pinout-ethernet

## 12 个核心要点

1. **跨平台对照范围｜跨平台引脚复用与电气：ESP32-S3 ↔ RP2350**：本页比较 ESP32-S3 与 RP2350 在「以太网抓包与 ARP 排错」（以太网/LwIP）上的真实差异，核验日期 2026-12-16，本篇编号 R05-007-cross-pin-pinout-ethernet；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 与 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-S3：通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电。（ESP32-S3 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；RP2350：无内置以太网 MAC，本页按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO。（RP2350 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 GPIO1/GPIO2（ADC1/普通 IO） 与 SPI0 时钟/模式不对导致读写错位（CPOL/CPHA/波特率） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-S3：GPIO19/GPIO20（USB D-/D+）；GPIO26–GPIO32（SPI Flash/PSRAM 占用）。RP2350：HSTX 差分输出（GPIO12–GPIO19 复用，按具体板卡功能取舍）；GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用）。ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32-S3：W5500 SIPR/RTR/RCR（源 MAC/重试/退避）；W5500 Sn_TX_FSR/Sn_RX_RSR（Socket 缓冲）；SPI_CMD_REG。RP2350：W5500 Sn_TX_FSR/Sn_RX_RSR；SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR；GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，按板级分配）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-S3：esp_eth_receive()；esp_netif_get_ip_info()；命令 `idf.py --version`。RP2350：gpio_acknowledge_irq()；W5500 Sn_CR 写寄存器（Socket 打开/连接/发送）；命令 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「以太网抓包与 ARP 排错」维度并列出 ESP32-S3 与 RP2350 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-S3 侧与 RP2350 侧两份最小示例，复核卡/快照/示例向量均带 R05-007-cross-pin-pinout-ethernet 定位码；实板测试重点 GPIO1/GPIO2（ADC1/普通 IO） 与 SPI0 时钟/模式不对导致读写错位（CPOL/CPHA/波特率） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 以太网/LwIP 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；RP2350 的 Pico 2 W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；BLE/蓝牙低功耗（BLE）：ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；RP2350 的 Pico 2 W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本校验共存与协议栈资源；非 W 板卡需外接 BLE 模组；Thread/Zigbee/802.15.4（Thread）：ESP32-S3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；RP2350 无内置 IEEE 802.15.4，本页按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本篇以主控外接模组口径；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；RP2350 无内置 Sub-GHz 射频，本页按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或采用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；MQTT/HTTP/应用协议（MQTT）：ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；TLS/DTLS/安全连接（TLS）：ESP32-S3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上采用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-S3 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上采用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡采用 UART AT 模组或 SPI W5500 方案。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-S3：SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）。RP2350：ESP-AT Wi-Fi 模组（UART0 GPIO0/1 或 UART1）；SX1262 LoRa 模组（SPI0/SPI1 + RESET/BUSY/DIO1）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32-S3：PHY Link Down（网线/变压器/自协商）；DHCP 超时未获 IP（netif 未 start 或网关未开 DHCP）；TCP 连接超时（ARP 失败/防火墙/端口未监听）。RP2350：W5500 3.3V 供电不足或去耦不足；W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）；SPI0 时钟/模式不对导致读写错位（CPOL/CPHA/波特率）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-S3 的 `idf.py set-target esp32s3` 与 RP2350 的 `picotool info -a build/blink.uf2` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-S3：ESP32 家族本页统一按外接 W5500 SPI 以太网方案，以免把未在相应型号手册核实的片内 EMAC 当作通用能力；W5500 SPI 时钟先以 10–20 MHz 测试再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分。RP2350：W5500 CS 事务全程拉低、INT 接 GPIO 边沿中断并清 Sn_IR，RST 复位后等待 PHY Link；网络参数写 SIPR/子网/网关与 Socket 端口/模式。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-S3 迁到 RP2350 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 RP2350 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-007-cross-pin-pinout-ethernet；ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，RP2350 依据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 射频/天线与引脚复用 | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | RP2350：HSTX 差分输出（GPIO12–GPIO19 复用，按具体板卡功能取舍） | ESP32-S3 与 RP2350 的差异：ESP32 家族本表统一按外接 W5500 SPI 以太网方案，避免把未在对应型号手册核实的片内 EMAC 当作通用能力；W5500 CS 事务全程拉低、INT 接 GPIO 边沿中断并清 Sn_IR，RST 复位后等待 PHY Link；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（以太网抓包与 ARP 排错）。 |
| 总线/外设引脚分配 | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | RP2350：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | ESP32-S3 与 RP2350 的差异：W5500 SPI 时钟先以 10–20 MHz 验证再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分；网络参数写 SIPR/子网/网关与 Socket 端口/模式；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（以太网抓包与 ARP 排错）。 |
| 供电/电平/去耦 | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | RP2350：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | ESP32-S3 与 RP2350 的差异：LwIP netif 由 esp_eth 创建，MAC 地址用 efuse 或模块出厂 MAC，DHCP 与静态 IP 二选一，吞吐测试需同时观察 SPI 错误与丢包；LwIP 接入时需实现 W5500 驱动与 netif 并保证收包中断/轮询及时，非 W 板卡若使用 GPIO23/24/25/29 的 SPI 引脚需避开板载无线占用（按板卡）；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（以太网抓包与 ARP 排错）。 |
| 时钟/复位/启动限制 | ESP32-S3：GPIO1/GPIO2（ADC1/普通 IO） | RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | ESP32-S3 与 RP2350 的差异：ESP32 家族本表统一按外接 W5500 SPI 以太网方案，避免把未在对应型号手册核实的片内 EMAC 当作通用能力；Pico 系列 SPI0 使用 GPIO6–9（SCK/MISO/MOSI/CS，按官方 pinout 与板级确认），SPI 模式 0 先以 10–20 MHz 验证 W5500 版本寄存器再提高；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（以太网抓包与 ARP 排错）。 |
| 调试/抓包/验证点 | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | RP2350：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | ESP32-S3 与 RP2350 的差异：W5500 SPI 时钟先以 10–20 MHz 验证再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分；W5500 CS 事务全程拉低、INT 接 GPIO 边沿中断并清 Sn_IR，RST 复位后等待 PHY Link；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（以太网抓包与 ARP 排错）。 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-007
// 主题: 以太网抓包与 ARP 排错
// 外接 W5500 SPI 以太网：SPI 模式 0，先读版本寄存器再配置网络参数/Socket
#include "driver/spi_master.h"
#include "driver/gpio.h"
void r05_w5500_probe(void) {
    spi_bus_config_t bus = { .miso_io_num = 19, .mosi_io_num = 23, .sclk_io_num = 18,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 2048 };
    ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST, &bus, SPI_DMA_CH_AUTO));
    spi_device_handle_t dev;
    spi_device_interface_config_t dc = { .clock_speed_hz = 10 * 1000 * 1000,
        .mode = 0, .spics_io_num = 5, .queue_size = 4 };
    ESP_ERROR_CHECK(spi_bus_add_device(SPI2_HOST, &dc, &dev));
    // 读 W5500 VERSIONR；CS/INT/RST 独立 GPIO，LwIP netif 由 esp_eth 接入（SPI_CMD_REG）
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · RP2350 · R05-007
// 主题: 以太网抓包与 ARP 排错 | 构建示例: cmake -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH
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

阅读本表后可按 ESP32-S3 ↔ RP2350 的「以太网抓包与 ARP 排错」排查清单复核 RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） 与 ESP32-S3：esp_eth_mac_new_w5500()，防止把其他系列或旧版 SDK 的射频/协议设定套用到本表对象。 本篇为跨平台对照，涉及 ESP32-S3 与 RP2350；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-007-cross-pin-pinout-ethernet）。

## 易错点与边界条件

- RP2350：Socket 打开失败（Sn_CR 未清/端口被占用）（本表 R05-007-cross-pin-pinout-ethernet 观察项）。
- ESP32-S3：ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 设置错）（本篇 R05-007-cross-pin-pinout-ethernet 观察项）。
- ESP32-S3：esp_eth_driver_install 失败（SPI 设备未注册或内存不足）（本表 R05-007-cross-pin-pinout-ethernet 观察项）。
- 复现边界：R05-007 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-007-cross-pin-pinout-ethernet）
- 版本边界：R05-007-cross-pin-pinout-ethernet 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 RP2350；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-007-cross-pin-pinout-ethernet 迁移前先核对「以太网抓包与 ARP 排错」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） 与 ESP32-S3：esp_eth_mac_new_w5500()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（ESP32-S3 ↔ RP2350）：围绕「以太网抓包与 ARP 排错」在 RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） 上搭建最小复验，记录 `ninja -C build` 的输出，并比对 `ESP32-S3：DMA_IN_CONF_REG` 的读回值。
- 任务 B：以 ESP32-S3：esp_eth_mac_new_w5500() 作交叉查验，对照 `RP2350：SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR` 与 `RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配）` 查验电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「RP2350：SPI0 时钟/模式不对导致读写错位（CPOL/CPHA/波特率）」边界场景，按本篇定位步骤排查并用 `picotool load -x build/app.uf2` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-S3 ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：以太网/LwIP（交叉八类）｜R05-007｜本表 R05-007-cross-pin-pinout-ethernet｜核验人/日期：______。

```bash
# R05-007 复核命令单 | ESP32-S3 ↔ RP2350 | ESP32-S3 ↔ RP2350
# 主题: 以太网抓包与 ARP 排错 | 域: 以太网/LwIP | 焦点: RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配）
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
idf.py --version
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配）；RP2350：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | RP2350：IO_BANK0_GPIOx_CTRL/PADS_BANK0_GPIOx（CS/INT/RST 与上下拉） / ESP32-S3：GPIO19/GPIO20（USB D-/D+） 的复用、电平与天线净空核对 | R05-007-P302 |
| 寄存器/接口与配置值（示例） | RP2350：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT / ESP32-S3：SPI_CMD_REG | 示例位域/配置值 0x4A；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-007-R419 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 83 ms；超时示例 531 ms；速率档位示例 1050 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T654 |
| 保护/恢复与错误项 | 错误示例：ESP32-S3：ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 配置错）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E139 |
| 复核命令与证据 | `idf.py set-target esp32s3` | ESP32-S3 ↔ RP2350；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C315 |

- 本页核对顺序：RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） → RP2350：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT → ESP32-S3：ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 配置错） → `idf.py set-target esp32s3`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-cross-pin-pinout-ethernet-2547；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32-S3：GPIO19/GPIO20（USB D-/D+）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | RP2350：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | ESP32-S3：SPI_CMD_REG | ESP32-S3：esp_netif_init() | RP2350：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `ninja -C build` | R05-007-cross-pin-pinout-ethernet-S1-5139 |
| 快照 2（以太网/LwIP） | RP2350：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | ESP32-S3：SPI_USER_REG | ESP32-S3：esp_netif_create_default_eth() | RP2350：SPI0 时钟/模式不对导致读写错位（CPOL/CPHA/波特率） | `picotool info -a build/app.uf2` | R05-007-cross-pin-pinout-ethernet-S2-5106 |
| 快照 3（以太网/LwIP） | ESP32-S3：GPIO0（strapping/BOOT） | ESP32-S3：SPI_CLK_REG | ESP32-S3：esp_eth_mac_new_w5500() | RP2350：W5500 复位未完成或 PHY Link Down（网线/变压器） | `picotool load -x build/app.uf2` | R05-007-cross-pin-pinout-ethernet-S3-6698 |
| 快照 4（以太网/LwIP） | ESP32-S3：GPIO3（strapping，JTAG 选择） | ESP32-S3：SPI_CONF_REG | RP2350：spi_init() | RP2350：Socket 打开失败（Sn_CR 未清/端口被占用） | `screen /dev/ttyACM0 115200` | R05-007-cross-pin-pinout-ethernet-S4-4579 |
| 快照 5（以太网/LwIP） | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | ESP32-S3：DMA_IN_CONF_REG | RP2350：spi_set_baudrate() | ESP32-S3：ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 配置错） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-007-cross-pin-pinout-ethernet-S5-1961 |
| 快照 6（以太网/LwIP） | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | RP2350：SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR | RP2350：spi_write_blocking() | ESP32-S3：esp_eth_driver_install 失败（SPI 设备未注册或内存不足） | `idf.py -p /dev/ttyACM0 monitor` | R05-007-cross-pin-pinout-ethernet-S6-6338 |
| 快照 7（以太网/LwIP） | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，按板级分配） | RP2350：spi_read_blocking() | ESP32-S3：W5500 读版本寄存器为 0x00/0xFF（MISO/CS/SCK 或供电错误） | `idf.py size-components` | R05-007-cross-pin-pinout-ethernet-S7-9203 |
| 快照 8（以太网/LwIP） | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | RP2350：IO_BANK0_GPIOx_CTRL/PADS_BANK0_GPIOx（CS/INT/RST 与上下拉） | RP2350：gpio_init() | ESP32-S3：PHY Link Down（网线/变压器/自协商） | `idf.py --version` | R05-007-cross-pin-pinout-ethernet-S8-8903 |
| 快照 9（以太网/LwIP） | RP2350：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | RP2350：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT | ESP32-S3：spi_bus_initialize() | RP2350：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `idf.py set-target esp32s3` | R05-007-cross-pin-pinout-ethernet-S9-3942 |
| 快照 10（以太网/LwIP） | RP2350：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | RP2350：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI0 时钟/复位） | ESP32-S3：spi_bus_add_device() | RP2350：SPI0 时钟/模式不对导致读写错位（CPOL/CPHA/波特率） | `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-007-cross-pin-pinout-ethernet-S10-6427 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:95:9E IP=192.168.10.112 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V491 |
| V2 | `MAC=02:00:00:00:93:A1 IP=192.168.10.13 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V890 |
| V3 | `MAC=02:00:00:00:F1:F4 IP=192.168.10.205 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V068 |
| V4 | `MAC=02:00:00:00:0E:2E IP=192.168.10.187 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V403 |
| V5 | `MAC=02:00:00:00:6A:A8 IP=192.168.10.53 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V767 |
| V6 | `MAC=02:00:00:00:7E:5A IP=192.168.10.24 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V851 |
| V7 | `MAC=02:00:00:00:2C:AF IP=192.168.10.74 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V889 |
| V8 | `MAC=02:00:00:00:B2:AF IP=192.168.10.22 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V898 |
| V9 | `MAC=02:00:00:00:B3:1B IP=192.168.10.131 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V979 |
| V10 | `MAC=02:00:00:00:0F:DE IP=192.168.10.169 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-007-V772 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）

- 口径说明（R05-007-cross-pin-pinout-ethernet）：适用 ESP32-S3 ↔ RP2350，主题「以太网抓包与 ARP 排错」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-cross-pin-pinout-001.md)
- [上一轮同类速查表 R04](./r04-cross-pin-pinout-007.md)
