---
title: "跨平台移植指南+验证清单｜ESP32-C3 ↔ RP2350 工具链命令速查表：Wi-Fi 2.4 GHz 频段选择（ESP32-C3 ↔ RP2350 · R05-003）"
description: "ESP32-C3 ↔ RP2350 工具链命令速查表：Wi-Fi 2.4 GHz 频段选择；适用 ESP32-C3 ↔ RP2350 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-porting"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜ESP32-C3 ↔ RP2350 工具链命令速查表：Wi-Fi 2.4 GHz 频段选择（ESP32-C3 ↔ RP2350 · R05-003）

> **适用型号/版本**：ESP32-C3 ↔ RP2350（代表：ESP32-C3 ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-cross-porting-toolchain-wifi

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RP2350
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：Wi-Fi 2.4 GHz 频段选择
- 能力口径A：ESP32-C3 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。
- 能力口径B：RP2350 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：工具链命令（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本页编号：R05-003-cross-porting-toolchain-wifi

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+测试清单：ESP32-C3 ↔ RP2350**：本页比较 ESP32-C3 与 RP2350 在「Wi-Fi 2.4 GHz 频段选择」（Wi-Fi/802.11）上的真实差异，核验日期 2026-12-16，本篇编号 R05-003-cross-porting-toolchain-wifi；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 与 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-C3：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C3 具体频段与天线按 DS。（ESP32-C3 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。）；RP2350：的 Pico 2 W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组。（RP2350 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 GPIO2（strapping，ADC1_CH2） 与 DHCP 未获取地址（未在 cyw43_arch_lwip_begin 保护下访问 lwIP 或热点无 DHCP） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-C3：GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG）；GPIO20/GPIO21（UART0 RX/TX）。RP2350：GPIO23/GPIO24/GPIO25/GPIO29：Pico 2 W 板载 CYW43439 无线占用（非 W 板卡才可作普通 IO，按官方 Pico 2 W pinout）；GPIO26–GPIO29（ADC0–ADC3 模拟输入，按板卡封装）。ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32-C3：RTC_CNTL_STATE0_REG；EFUSE_RD_REG_BASE；WIFI_MAC/BB 控制器（esp_wifi 组件设定 STA/AP 模式）。RP2350：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）；PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO）；DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-C3：esp_wifi_scan_start()；esp_wifi_set_ps()；命令 `esptool.py --chip esp32c3 read_mac`。RP2350：cyw43_arch_gpio_put()；cyw43_arch_disable_sta_mode()；命令 `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「Wi-Fi 2.4 GHz 频段选择」维度并且列出 ESP32-C3 与 RP2350 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-C3 侧与 RP2350 侧两份最小示例，比对卡/快照/示例向量均带 R05-003-cross-porting-toolchain-wifi 定位码；调试时优先核实 GPIO2（strapping，ADC1_CH2） 与 DHCP 未获取地址（未在 cyw43_arch_lwip_begin 保护下访问 lwIP 或热点无 DHCP） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 Wi-Fi/802.11 外，同页还需比对 BLE/蓝牙低功耗（BLE）：ESP32-C3 内置 2.4 GHz BLE 控制器（ESP32-C3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；RP2350 的 Pico 2 W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本核实共存与协议栈资源；非 W 板卡需外接 BLE 模组；以太网/LwIP（以太网）：ESP32-C3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；RP2350 无内置以太网 MAC，本页按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；Thread/Zigbee/802.15.4（Thread）：ESP32-C3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；RP2350 无内置 IEEE 802.15.4，本页按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本篇以主控外接模组口径；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-C3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；RP2350 无内置 Sub-GHz 射频，本页按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或采用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；MQTT/HTTP/应用协议（MQTT）：ESP32-C3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；TLS/DTLS/安全连接（TLS）：ESP32-C3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上采用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-C3 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上采用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡采用 UART AT 模组或 SPI W5500 方案。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-C3：SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）。RP2350：ESP-AT Wi-Fi 模组（UART0 GPIO0/1 或 UART1）；SX1262 LoRa 模组（SPI0/SPI1 + RESET/BUSY/DIO1）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32-C3：ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配）；ESP_ERR_WIFI_SSID（SSID 为空或长度越界）；ESP_ERR_WIFI_PASSWORD（密码格式/WPA 模式不匹配）。RP2350：DHCP 未获取地址（未在 cyw43_arch_lwip_begin 保护下访问 lwIP 或热点无 DHCP）；Wi-Fi 频繁断线（供电跌落/天线净空/AP 漫游）；GPIO23/24/25/29 被用户程序占用导致 CYW43439 SPI 通信失败。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-C3 的 `openocd -f board/esp32c3-builtin.cfg` 与 RP2350 的 `ninja -C build` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-C3：STA 连接前设定 SSID/密码与 WPA2/WPA3 模式，DHCP 由 esp_netif 提供；开启 Modem-sleep 时广播/组播丢包与延迟需用 DTIM 与 wake window 权衡。RP2350：初始化顺序为 cyw43_arch_init → enable_sta_mode → wifi_connect_timeout_ms，访问 lwIP 前后用 cyw43_arch_lwip_begin/end 保护，主循环周期调用 cyw43_arch_poll；非 W 板卡没有 CYW43439，需用 UART AT 或 SPI W5500 方案。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-C3 迁到 RP2350 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 RP2350 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-003-cross-porting-toolchain-wifi；ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，RP2350 根据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：esptool.py --chip esp32c3 read_mac | RP2350：cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH | ESP32-C3 与 RP2350 的差异：STA 连接前配置 SSID/密码与 WPA2/WPA3 模式，DHCP 由 esp_netif 提供；初始化顺序为 cyw43_arch_init → enable_sta_mode → wifi_connect_timeout_ms，访问 lwIP 前后用 cyw43_arch_lwip_begin/end 保护，主循环周期调用 cyw43_arch_poll；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（Wi-Fi 2.4 GHz 频段选择）。 |
| 目标配置/编译 | ESP32-C3：openocd -f board/esp32c3-builtin.cfg | RP2350：ninja -C build | ESP32-C3 与 RP2350 的差异：开启 Modem-sleep 时广播/组播丢包与延迟需用 DTIM 与 wake window 权衡；非 W 板卡没有 CYW43439，需用 UART AT 或 SPI W5500 方案；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（Wi-Fi 2.4 GHz 频段选择）。 |
| 烧录/固件下载 | ESP32-C3：riscv32-esp-elf-gdb build/app.elf | RP2350：picotool info -a build/app.uf2 | ESP32-C3 与 RP2350 的差异：Wi-Fi 与 BLE/802.15.4 共存按 SDK 共存策略配置；Wi-Fi 连接失败先查天线净空、3.3V 供电、AP 2.4 GHz 兼容与密码/信号；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（Wi-Fi 2.4 GHz 频段选择）。 |
| 协议/串口调试 | ESP32-C3：idf.py size | RP2350：picotool load -x build/app.uf2 | ESP32-C3 与 RP2350 的差异：Wi-Fi 使用 2.4 GHz 射频，天线净空 ≥15 mm 并做 50 Ω 匹配；Pico 2 W 的 CYW43439 占用 GPIO23/24/25/29 与板载天线，用户代码不得再把这些引脚分配给其他外设；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（Wi-Fi 2.4 GHz 频段选择）。 |
| 网络/空口验证 | ESP32-C3：idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置 | RP2350：screen /dev/ttyACM0 115200 | ESP32-C3 与 RP2350 的差异：STA 连接前配置 SSID/密码与 WPA2/WPA3 模式，DHCP 由 esp_netif 提供；初始化顺序为 cyw43_arch_init → enable_sta_mode → wifi_connect_timeout_ms，访问 lwIP 前后用 cyw43_arch_lwip_begin/end 保护，主循环周期调用 cyw43_arch_poll；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（Wi-Fi 2.4 GHz 频段选择）。 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R05-003 · ESP32-C3 · Wi-Fi/802.11 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: Wi-Fi 2.4 GHz 频段选择 | 适用: ESP32-C3
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
echo 'verify R05-003 wifi esp32-c3 done'
```

### RP2350 侧片段

```bash
# R05-003 · RP2350 · Wi-Fi/802.11 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
# 主题: Wi-Fi 2.4 GHz 频段选择 | 适用: RP2350
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/app.uf2
picotool load -x build/app.uf2
screen /dev/ttyACM0 115200
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R05-003 wifi rp2350 done'
```

## 使用与核验建议

阅读本表后可按 ESP32-C3 ↔ RP2350 的「Wi-Fi 2.4 GHz 频段选择」查验清单复核 ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） 与 ESP32-C3：esp_wifi_init()，以免把其他系列或旧版 SDK 的射频/协议设置套用到本表对象。 本页为跨平台对照，涉及 ESP32-C3 与 RP2350；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-cross-porting-toolchain-wifi）。

## 易错点与边界条件

- ESP32-C3：ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init）（本篇 R05-003-cross-porting-toolchain-wifi 观察项）。
- ESP32-C3：ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start）（本篇 R05-003-cross-porting-toolchain-wifi 观察项）。
- ESP32-C3：ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配）（本篇 R05-003-cross-porting-toolchain-wifi 观察项）。
- 电气与射频边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「Wi-Fi 2.4 GHz 频段选择」结果，超出本表手册范围的操作不得作为量产依据。（本表 R05-003-cross-porting-toolchain-wifi）
- 版本边界：R05-003-cross-porting-toolchain-wifi 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 RP2350；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-003-cross-porting-toolchain-wifi 迁移前先核对「Wi-Fi 2.4 GHz 频段选择」涉及的 Wi-Fi/802.11 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） 与 ESP32-C3：esp_wifi_init()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（ESP32-C3 ↔ RP2350）：围绕「Wi-Fi 2.4 GHz 频段选择」在 ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 monitor` 的输出，并查验 `RP2350：PADS_BANK0_GPIOx（上下拉/驱动强度）` 的读回值。
- 任务 B：以 ESP32-C3：esp_wifi_init() 作交叉核对，对照 `ESP32-C3：WIFI_MAC/BB 控制器（esp_wifi 组件设定 STA/AP 模式）` 与 `ESP32-C3：GPIO2（strapping，ADC1_CH2）` 核对电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「RP2350：DHCP 未获取地址（未在 cyw43_arch_lwip_begin 保护下访问 lwIP 或热点无 DHCP）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C3 ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：Wi-Fi/802.11（交叉八类）｜R05-003｜本表 R05-003-cross-porting-toolchain-wifi｜核验人/日期：______。

```bash
# R05-003 复核命令单 | ESP32-C3 ↔ RP2350 | ESP32-C3 ↔ RP2350
# 主题: Wi-Fi 2.4 GHz 频段选择 | 域: Wi-Fi/802.11 | 焦点: ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用）
cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/app.uf2
picotool load -x build/app.uf2
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32-C3：GPIO2（strapping，ADC1_CH2）；ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | ESP32-C3：eFuse 工厂 MAC 与校准区（EFUSE_RD_REG_BASE） / RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） 的复用、电平与天线净空核对 | R05-003-P274 |
| 寄存器/接口与配置值（示例） | ESP32-C3：UART_CONF0_REG / RP2350：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | 示例位域/配置值 0x22；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R05-003-R562 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 33 ms；超时示例 697 ms；速率档位示例 750 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T049 |
| 保护/恢复与错误项 | 错误示例：ESP32-C3：ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E037 |
| 复核命令与证据 | `screen /dev/ttyACM0 115200` | ESP32-C3 ↔ RP2350；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C094 |

- 本页核对顺序：ESP32-C3：GPIO2（strapping，ADC1_CH2） → ESP32-C3：UART_CONF0_REG → ESP32-C3：ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start） → `screen /dev/ttyACM0 115200`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-cross-porting-toolchain-wifi-7073；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | RP2350：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | RP2350：cyw43_arch_wifi_connect_timeout_ms() | RP2350：cyw43_arch_wifi_connect_timeout_ms 返回非 0（连接超时/密码/信号） | `idf.py -p /dev/ttyACM0 monitor` | R05-003-cross-porting-toolchain-wifi-S1-5362 |
| 快照 2（Wi-Fi/802.11） | ESP32-C3：GPIO8（strapping，I2C SDA 常用） | RP2350：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | RP2350：cyw43_arch_lwip_begin() | RP2350：DHCP 未获取地址（未在 cyw43_arch_lwip_begin 保护下访问 lwIP 或热点无 DHCP） | `idf.py size-components` | R05-003-cross-porting-toolchain-wifi-S2-5356 |
| 快照 3（Wi-Fi/802.11） | ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） | RP2350：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | RP2350：cyw43_arch_lwip_end() | RP2350：Wi-Fi 频繁断线（供电跌落/天线净空/AP 漫游） | `idf.py --version` | R05-003-cross-porting-toolchain-wifi-S3-1080 |
| 快照 4（Wi-Fi/802.11） | RP2350：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | RP2350：IO_BANK0_GPIOx_CTRL（引脚功能/中断） | ESP32-C3：esp_netif_init() | ESP32-C3：ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init） | `idf.py set-target esp32c3` | R05-003-cross-porting-toolchain-wifi-S4-2942 |
| 快照 5（Wi-Fi/802.11） | RP2350：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | RP2350：PADS_BANK0_GPIOx（上下拉/驱动强度） | ESP32-C3：esp_event_loop_create_default() | ESP32-C3：ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start） | `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-003-cross-porting-toolchain-wifi-S5-2057 |
| 快照 6（Wi-Fi/802.11） | RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | ESP32-C3：WIFI_MAC/BB 控制器（esp_wifi 组件配置 STA/AP 模式） | ESP32-C3：esp_netif_create_default_wifi_sta() | ESP32-C3：ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配） | `ninja -C build` | R05-003-cross-porting-toolchain-wifi-S6-5997 |
| 快照 7（Wi-Fi/802.11） | RP2350：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | ESP32-C3：PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init） | ESP32-C3：esp_wifi_init() | ESP32-C3：ESP_ERR_WIFI_SSID（SSID 为空或长度越界） | `picotool info -a build/app.uf2` | R05-003-cross-porting-toolchain-wifi-S7-3706 |
| 快照 8（Wi-Fi/802.11） | RP2350：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | ESP32-C3：eFuse 工厂 MAC 与校准区（EFUSE_RD_REG_BASE） | ESP32-C3：esp_wifi_set_mode() | RP2350：cyw43_arch_init 返回非 0（CYW43439 未检测/固件缺失/SPI 引脚冲突） | `picotool load -x build/app.uf2` | R05-003-cross-porting-toolchain-wifi-S8-3693 |
| 快照 9（Wi-Fi/802.11） | RP2350：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | ESP32-C3：UART_CONF0_REG | RP2350：cyw43_arch_init() | RP2350：cyw43_arch_wifi_connect_timeout_ms 返回非 0（连接超时/密码/信号） | `screen /dev/ttyACM0 115200` | R05-003-cross-porting-toolchain-wifi-S9-4940 |
| 快照 10（Wi-Fi/802.11） | ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | ESP32-C3：UART_CONF1_REG | RP2350：cyw43_arch_enable_sta_mode() | RP2350：DHCP 未获取地址（未在 cyw43_arch_lwip_begin 保护下访问 lwIP 或热点无 DHCP） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-003-cross-porting-toolchain-wifi-S10-5635 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-3488 CH=4 RSSI=-45dBm 0x5967` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V472 |
| V2 | `SSID=r05-5301 CH=11 RSSI=-72dBm 0x3E16` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V500 |
| V3 | `SSID=r05-5235 CH=5 RSSI=-51dBm 0x437E` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V917 |
| V4 | `SSID=r05-9657 CH=6 RSSI=-45dBm 0x3FC6` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V610 |
| V5 | `SSID=r05-7956 CH=11 RSSI=-68dBm 0x1DEF` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V744 |
| V6 | `SSID=r05-2350 CH=1 RSSI=-85dBm 0xD28E` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V782 |
| V7 | `SSID=r05-3358 CH=7 RSSI=-45dBm 0x6776` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V267 |
| V8 | `SSID=r05-1245 CH=11 RSSI=-84dBm 0x66F0` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V601 |
| V9 | `SSID=r05-2370 CH=6 RSSI=-53dBm 0x3AC2` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V361 |
| V10 | `SSID=r05-7284 CH=8 RSSI=-52dBm 0x84DE` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V474 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）

- 口径说明（R05-003-cross-porting-toolchain-wifi）：适用 ESP32-C3 ↔ RP2350，主题「Wi-Fi 2.4 GHz 频段选择」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-cross-porting-toolchain-004.md)
- [上一轮同类速查表 R04](./r04-cross-porting-toolchain-003.md)
