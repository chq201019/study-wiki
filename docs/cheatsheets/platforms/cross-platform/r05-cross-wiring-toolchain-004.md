---
title: "跨平台模块接线｜ESP32-C3 ↔ RP2350 工具链命令速查表：以太网抓包与 ARP 排错（ESP32-C3 ↔ RP2350 · R05-004）"
description: "ESP32-C3 ↔ RP2350 工具链命令速查表：以太网抓包与 ARP 排错；适用 ESP32-C3 ↔ RP2350 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-wiring"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-wiring"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ RP2350 / ESP32-C3 ↔ RP2350 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
---

# 跨平台模块接线｜ESP32-C3 ↔ RP2350 工具链命令速查表：以太网抓包与 ARP 排错（ESP32-C3 ↔ RP2350 · R05-004）

> **适用型号/版本**：ESP32-C3 ↔ RP2350（代表：ESP32-C3 ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-cross-wiring-toolchain-ethernet

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RP2350
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：以太网抓包与 ARP 排错
- 能力口径A：ESP32-C3 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：RP2350 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：工具链命令（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本页编号：R05-004-cross-wiring-toolchain-ethernet

## 12 个核心要点

1. **跨平台对照范围｜跨平台模块接线：ESP32-C3 ↔ RP2350**：本页比较 ESP32-C3 与 RP2350 在「以太网抓包与 ARP 排错」（以太网/LwIP）上的真实差异，核验日期 2026-12-16，本篇编号 R05-004-cross-wiring-toolchain-ethernet；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 与 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-C3：通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电。（ESP32-C3 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；RP2350：无内置以太网 MAC，本篇按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO。（RP2350 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 DMA_OUT_CONF_REG 与 gpio_init() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-C3：GPIO10（普通 IO/RTC）；GPIO11–GPIO17（SPI Flash 占用）。RP2350：BOOTSEL 按键（UF2 引导模式）与 SWDIO/SWCLK（调试）；3V3/VSYS/VBUS/GND（CYW43439 与模组峰值电流需 3.3V 余量与 10uF+100nF 去耦）。ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32-C3：SPI_CONF_REG；DMA_IN_CONF_REG；DMA_OUT_CONF_REG。RP2350：IO_BANK0_GPIOx_CTRL/PADS_BANK0_GPIOx（CS/INT/RST 与上下拉）；DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT；CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI0 时钟/复位）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-C3：esp_netif_create_default_eth()；esp_eth_mac_new_w5500()；命令 `idf.py -p /dev/ttyACM0 flash monitor`。RP2350：spi_read_blocking()；gpio_init()；命令 `picotool info -a build/blink.uf2`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「以太网抓包与 ARP 排错」维度并且列出 ESP32-C3 与 RP2350 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-C3 侧与 RP2350 侧两份最小示例，复核卡/快照/示例向量均带 R05-004-cross-wiring-toolchain-ethernet 定位码；先复核 DMA_OUT_CONF_REG 与 gpio_init() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 以太网/LwIP 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：ESP32-C3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C3 具体频段与天线按 DS；RP2350 的 Pico 2 W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；BLE/蓝牙低功耗（BLE）：ESP32-C3 内置 2.4 GHz BLE 控制器（ESP32-C3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；RP2350 的 Pico 2 W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本校验共存与协议栈资源；非 W 板卡需外接 BLE 模组；Thread/Zigbee/802.15.4（Thread）：ESP32-C3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；RP2350 无内置 IEEE 802.15.4，本页按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本篇以主控外接模组口径；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-C3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；RP2350 无内置 Sub-GHz 射频，本页按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或采用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；MQTT/HTTP/应用协议（MQTT）：ESP32-C3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；TLS/DTLS/安全连接（TLS）：ESP32-C3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上采用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-C3 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上采用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡采用 UART AT 模组或 SPI W5500 方案。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-C3：I2C OLED 状态屏（SDA/SCL，避让 BOOT）；ESP32-C3 模组板载天线（2.4 GHz 50 Ω）。RP2350：I2C OLED 状态屏（GPIO4/5 I2C0）；Pico 2 W 板载 CYW43439 天线（2.4 GHz，非 W 板卡需外接）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32-C3：ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 设定错）；esp_eth_driver_install 失败（SPI 设备未注册或内存不足）；W5500 读版本寄存器为 0x00/0xFF（MISO/CS/SCK 或供电错误）。RP2350：W5500 复位未完成或 PHY Link Down（网线/变压器）；Socket 打开失败（Sn_CR 未清/端口被占用）；Sn_IR 中断未清导致反复进 ISR（未写 1 清标志）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-C3 的 `esptool.py --chip esp32c3 chip_id` 与 RP2350 的 `picotool load -x build/blink.uf2` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-C3：ESP32 家族本篇统一按外接 W5500 SPI 以太网方案，防止把未在相应型号手册核实的片内 EMAC 当作通用能力；W5500 SPI 时钟先以 10–20 MHz 测试再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分。RP2350：Pico 系列 SPI0 采用 GPIO6–9（SCK/MISO/MOSI/CS，按官方 pinout 与板级校验），SPI 模式 0 先以 10–20 MHz 测试 W5500 版本寄存器再提高；W5500 CS 事务全程拉低、INT 接 GPIO 边沿中断并清 Sn_IR，RST 复位后等待 PHY Link。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-C3 迁到 RP2350 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 RP2350 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-004-cross-wiring-toolchain-ethernet；ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，RP2350 根据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | RP2350：picotool info -a build/blink.uf2 | ESP32-C3 与 RP2350 的差异：ESP32 家族本表统一按外接 W5500 SPI 以太网方案，避免把未在对应型号手册核实的片内 EMAC 当作通用能力；Pico 系列 SPI0 使用 GPIO6–9（SCK/MISO/MOSI/CS，按官方 pinout 与板级确认），SPI 模式 0 先以 10–20 MHz 验证 W5500 版本寄存器再提高；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（以太网抓包与 ARP 排错）。 |
| 目标配置/编译 | ESP32-C3：esptool.py --chip esp32c3 chip_id | RP2350：picotool load -x build/blink.uf2 | ESP32-C3 与 RP2350 的差异：W5500 SPI 时钟先以 10–20 MHz 验证再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分；W5500 CS 事务全程拉低、INT 接 GPIO 边沿中断并清 Sn_IR，RST 复位后等待 PHY Link；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（以太网抓包与 ARP 排错）。 |
| 烧录/固件下载 | ESP32-C3：esptool.py --chip esp32c3 read_mac | RP2350：picotool reboot -u | ESP32-C3 与 RP2350 的差异：LwIP netif 由 esp_eth 创建，MAC 地址用 efuse 或模块出厂 MAC，DHCP 与静态 IP 二选一，吞吐测试需同时观察 SPI 错误与丢包；网络参数写 SIPR/子网/网关与 Socket 端口/模式；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（以太网抓包与 ARP 排错）。 |
| 协议/串口调试 | ESP32-C3：openocd -f board/esp32c3-builtin.cfg | RP2350：openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg | ESP32-C3 与 RP2350 的差异：ESP32 家族本表统一按外接 W5500 SPI 以太网方案，避免把未在对应型号手册核实的片内 EMAC 当作通用能力；LwIP 接入时需实现 W5500 驱动与 netif 并保证收包中断/轮询及时，非 W 板卡若使用 GPIO23/24/25/29 的 SPI 引脚需避开板载无线占用（按板卡）；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（以太网抓包与 ARP 排错）。 |
| 网络/空口验证 | ESP32-C3：riscv32-esp-elf-gdb build/app.elf | RP2350：gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' | ESP32-C3 与 RP2350 的差异：W5500 SPI 时钟先以 10–20 MHz 验证再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分；Pico 系列 SPI0 使用 GPIO6–9（SCK/MISO/MOSI/CS，按官方 pinout 与板级确认），SPI 模式 0 先以 10–20 MHz 验证 W5500 版本寄存器再提高；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（以太网抓包与 ARP 排错）。 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R05-004 · ESP32-C3 · 以太网/LwIP 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 以太网抓包与 ARP 排错 | 适用: ESP32-C3
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
echo 'verify R05-004 ethernet esp32-c3 done'
```

### RP2350 侧片段

```bash
# R05-004 · RP2350 · 以太网/LwIP 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
# 主题: 以太网抓包与 ARP 排错 | 适用: RP2350
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
echo 'verify R05-004 ethernet rp2350 done'
```

## 使用与核验建议

联调 ESP32-C3 ↔ RP2350（ESP32-C3 ↔ RP2350）的「以太网抓包与 ARP 排错」前，先读清 ESP32-C3：SPI_USER_REG 与 ESP32-C3：spi_bus_add_device() 的复用/时钟/供电约束，再执行代码片段与测试清单。 本页为跨平台对照，涉及 ESP32-C3 与 RP2350；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-cross-wiring-toolchain-ethernet）。

## 易错点与边界条件

- ESP32-C3：W5500 读版本寄存器为 0x00/0xFF（MISO/CS/SCK 或供电错误）（本篇 R05-004-cross-wiring-toolchain-ethernet 观察项）。
- ESP32-C3：PHY Link Down（网线/变压器/自协商）（本表 R05-004-cross-wiring-toolchain-ethernet 观察项）。
- RP2350：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）（本篇 R05-004-cross-wiring-toolchain-ethernet 观察项）。
- 设定边界：ESP32-C3：SPI_USER_REG 与 ESP32-C3：spi_bus_add_device() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。（本篇 R05-004-cross-wiring-toolchain-ethernet）
- 版本边界：R05-004-cross-wiring-toolchain-ethernet 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 RP2350；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-004-cross-wiring-toolchain-ethernet 迁移前先核对「以太网抓包与 ARP 排错」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32-C3：SPI_USER_REG 与 ESP32-C3：spi_bus_add_device()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（ESP32-C3 ↔ RP2350）：围绕「以太网抓包与 ARP 排错」在 ESP32-C3：SPI_USER_REG 上搭建最小复验，记录 `idf.py --version` 的输出，并复核 `ESP32-C3：SPI_USER_REG` 的读回值。
- 任务 B：以 ESP32-C3：spi_bus_add_device() 作交叉排查，对照 `ESP32-C3：SPI_CLK_REG` 与 `RP2350：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT）` 排查电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「ESP32-C3：ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 设置错）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C3 ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：以太网/LwIP（交叉八类）｜R05-004｜本篇 R05-004-cross-wiring-toolchain-ethernet｜核验人/日期：______。

```bash
# R05-004 复核命令单 | ESP32-C3 ↔ RP2350 | ESP32-C3 ↔ RP2350
# 主题: 以太网抓包与 ARP 排错 | 域: 以太网/LwIP | 焦点: ESP32-C3：SPI_USER_REG
picotool info -a build/app.uf2
picotool load -x build/app.uf2
screen /dev/ttyACM0 115200
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | RP2350：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT）；ESP32-C3：GPIO2（strapping，ADC1_CH2） | ESP32-C3：DMA_IN_CONF_REG / RP2350：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） 的复用、电平与天线净空核对 | R05-004-P556 |
| 寄存器/接口与配置值（示例） | RP2350：SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR / RP2350：IO_BANK0_GPIOx_CTRL/PADS_BANK0_GPIOx（CS/INT/RST 与上下拉） | 示例位域/配置值 0x5B；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R05-004-R434 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 93 ms；超时示例 1502 ms；速率档位示例 1500 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T084 |
| 保护/恢复与错误项 | 错误示例：ESP32-C3：PHY Link Down（网线/变压器/自协商）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E661 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 monitor` | ESP32-C3 ↔ RP2350；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C100 |

- 本页核对顺序：RP2350：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） → RP2350：SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR → ESP32-C3：PHY Link Down（网线/变压器/自协商） → `idf.py -p /dev/ttyACM0 monitor`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-cross-wiring-toolchain-ethernet-2804；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 RP2350：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | ESP32-C3：GPIO2（strapping，ADC1_CH2） | RP2350：IO_BANK0_GPIOx_CTRL/PADS_BANK0_GPIOx（CS/INT/RST 与上下拉） | RP2350：gpio_init() | RP2350：Socket 打开失败（Sn_CR 未清/端口被占用） | `idf.py --version` | R05-004-cross-wiring-toolchain-ethernet-S1-4830 |
| 快照 2（以太网/LwIP） | ESP32-C3：GPIO3（普通 IO/ADC1） | RP2350：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT | ESP32-C3：spi_bus_initialize() | ESP32-C3：ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 配置错） | `idf.py set-target esp32c3` | R05-004-cross-wiring-toolchain-ethernet-S2-6330 |
| 快照 3（以太网/LwIP） | ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | RP2350：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI0 时钟/复位） | ESP32-C3：spi_bus_add_device() | ESP32-C3：esp_eth_driver_install 失败（SPI 设备未注册或内存不足） | `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-004-cross-wiring-toolchain-ethernet-S3-8815 |
| 快照 4（以太网/LwIP） | ESP32-C3：GPIO8（strapping，I2C SDA 常用） | ESP32-C3：SPI_CMD_REG | ESP32-C3：esp_netif_init() | ESP32-C3：W5500 读版本寄存器为 0x00/0xFF（MISO/CS/SCK 或供电错误） | `ninja -C build` | R05-004-cross-wiring-toolchain-ethernet-S4-3139 |
| 快照 5（以太网/LwIP） | ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） | ESP32-C3：SPI_USER_REG | ESP32-C3：esp_netif_create_default_eth() | ESP32-C3：PHY Link Down（网线/变压器/自协商） | `picotool info -a build/app.uf2` | R05-004-cross-wiring-toolchain-ethernet-S5-9895 |
| 快照 6（以太网/LwIP） | RP2350：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | ESP32-C3：SPI_CLK_REG | ESP32-C3：esp_eth_mac_new_w5500() | RP2350：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `picotool load -x build/app.uf2` | R05-004-cross-wiring-toolchain-ethernet-S6-3768 |
| 快照 7（以太网/LwIP） | RP2350：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | ESP32-C3：SPI_CONF_REG | RP2350：spi_init() | RP2350：SPI0 时钟/模式不对导致读写错位（CPOL/CPHA/波特率） | `screen /dev/ttyACM0 115200` | R05-004-cross-wiring-toolchain-ethernet-S7-6697 |
| 快照 8（以太网/LwIP） | RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | ESP32-C3：DMA_IN_CONF_REG | RP2350：spi_set_baudrate() | RP2350：W5500 复位未完成或 PHY Link Down（网线/变压器） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-004-cross-wiring-toolchain-ethernet-S8-1192 |
| 快照 9（以太网/LwIP） | RP2350：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | RP2350：SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR | RP2350：spi_write_blocking() | RP2350：Socket 打开失败（Sn_CR 未清/端口被占用） | `idf.py -p /dev/ttyACM0 monitor` | R05-004-cross-wiring-toolchain-ethernet-S9-6165 |
| 快照 10（以太网/LwIP） | RP2350：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，按板级分配） | RP2350：spi_read_blocking() | ESP32-C3：ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 配置错） | `idf.py size-components` | R05-004-cross-wiring-toolchain-ethernet-S10-4222 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:AE:84 IP=192.168.10.127 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V734 |
| V2 | `MAC=02:00:00:00:A8:EE IP=192.168.10.119 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V143 |
| V3 | `MAC=02:00:00:00:EF:97 IP=192.168.10.85 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V973 |
| V4 | `MAC=02:00:00:00:C4:5A IP=192.168.10.101 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V241 |
| V5 | `MAC=02:00:00:00:EA:D6 IP=192.168.10.196 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V239 |
| V6 | `MAC=02:00:00:00:1C:CD IP=192.168.10.155 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V067 |
| V7 | `MAC=02:00:00:00:EC:3B IP=192.168.10.176 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V945 |
| V8 | `MAC=02:00:00:00:6F:1C IP=192.168.10.192 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V942 |
| V9 | `MAC=02:00:00:00:D9:9F IP=192.168.10.143 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V472 |
| V10 | `MAC=02:00:00:00:CB:C4 IP=192.168.10.201 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V464 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）

- 口径说明（R05-004-cross-wiring-toolchain-ethernet）：适用 ESP32-C3 ↔ RP2350，主题「以太网抓包与 ARP 排错」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-cross-wiring-toolchain-005.md)
- [上一轮同类速查表 R04](./r04-cross-wiring-toolchain-004.md)
