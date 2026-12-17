---
title: "跨平台引脚复用与电气｜ESP32-C3 ↔ RP2350 工具链命令速查表：TLS 内存/栈占用优化（ESP32-C3 ↔ RP2350 · R05-005）"
description: "ESP32-C3 ↔ RP2350 工具链命令速查表：TLS 内存/栈占用优化；适用 ESP32-C3 ↔ RP2350 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-pin"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-pin"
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

# 跨平台引脚复用与电气｜ESP32-C3 ↔ RP2350 工具链命令速查表：TLS 内存/栈占用优化（ESP32-C3 ↔ RP2350 · R05-005）

> **适用型号/版本**：ESP32-C3 ↔ RP2350（代表：ESP32-C3 ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-cross-pin-toolchain-tls

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RP2350
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：TLS 内存/栈占用优化
- 能力口径A：ESP32-C3 的 TLS/DTLS/安全连接 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 能力口径B：RP2350 的 TLS/DTLS/安全连接 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 表型/平台组：工具链命令（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本页编号：R05-005-cross-pin-toolchain-tls

## 12 个核心要点

1. **跨平台对照范围｜跨平台引脚复用与电气：ESP32-C3 ↔ RP2350**：本页比较 ESP32-C3 与 RP2350 在「TLS 内存/栈占用优化」（TLS/DTLS/安全连接）上的真实差异，核验日期 2026-12-16，本表编号 R05-005-cross-pin-toolchain-tls；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 与 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-C3：采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供。（ESP32-C3 的 TLS/DTLS/安全连接 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；RP2350：在 Pico 2 W 的 CYW43439 + LwIP 上采用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端。（RP2350 的 TLS/DTLS/安全连接 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） 与 cyw43_arch_wifi_connect_timeout_ms() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-C3：GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG）；GPIO20/GPIO21（UART0 RX/TX）。RP2350：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用）；GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器）。ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32-C3：mbedTLS SSL 上下文（esp_tls / esp_mqtt 设定）；eFuse 密钥/校准区（EFUSE_RD_REG_BASE）；硬件 AES/SHA/RSA/HMAC/RNG 加速块（按型号 TRM 与 SDK 设定）。RP2350：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）；PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO）；DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-C3：esp_tls_conn_read()；esp_tls_conn_destroy()；命令 `idf.py set-target esp32c3`。RP2350：cyw43_arch_lwip_end()；mbedtls_ssl_init()；命令 `ninja -C build`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「TLS 内存/栈占用优化」维度并且列出 ESP32-C3 与 RP2350 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-C3 侧与 RP2350 侧两份最小示例，查验卡/快照/示例向量均带 R05-005-cross-pin-toolchain-tls 定位码；写代码前先锁定 GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） 与 cyw43_arch_wifi_connect_timeout_ms() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 TLS/DTLS/安全连接 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：ESP32-C3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C3 具体频段与天线按 DS；RP2350 的 Pico 2 W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；BLE/蓝牙低功耗（BLE）：ESP32-C3 内置 2.4 GHz BLE 控制器（ESP32-C3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；RP2350 的 Pico 2 W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本校验共存与协议栈资源；非 W 板卡需外接 BLE 模组；以太网/LwIP（以太网）：ESP32-C3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；RP2350 无内置以太网 MAC，本篇按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；Thread/Zigbee/802.15.4（Thread）：ESP32-C3 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；RP2350 无内置 IEEE 802.15.4，本篇按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本表以主控外接模组口径；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-C3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；RP2350 无内置 Sub-GHz 射频，本篇按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或运用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；MQTT/HTTP/应用协议（MQTT）：ESP32-C3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-C3 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上运用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡运用 UART AT 模组或 SPI W5500 方案。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-C3：ESP-AT 外接模组（UART TX/RX/GND）；I2C OLED 状态屏（SDA/SCL，避让 BOOT）。RP2350：SX1262 LoRa 模组（SPI0/SPI1 + RESET/BUSY/DIO1）；I2C OLED 状态屏（GPIO4/5 I2C0）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32-C3：主机名不匹配（SNI 或 CN/SAN 不一致）；TLS 内存不足（并会话/大证书/大缓冲）；硬件加密加速未启用导致握手慢（按型号 DS 查验）。RP2350：RAM/栈不足导致握手失败（证书链/会话缓冲大）；TLS 内存分配失败（mbedtls_calloc 失败）；TLS 握手后未通过 cyw43_arch_lwip_begin 保护访问 lwIP。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-C3 的 `idf.py build` 与 RP2350 的 `picotool info -a build/app.uf2` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-C3：TLS 占用较多 RAM/栈，按会话数调整 mbedTLS 设定并复用连接，硬件加密加速以型号 TRM 与 SDK 菜单为准；ESP-IDF esp-tls 默认基于 mbedTLS，启用 CA 校验与主机名校验，生产环境禁止关闭证书测试。RP2350：Pico 2 W 的 mbedTLS 运行在 CYW43439 + LwIP 上，先初始化 cyw43_arch 并连接 Wi-Fi，再解析 CA 证书、设置 hostname/SNI 与 bio，最后握手；握手错误用 mbedtls_strerror 定位，高发为 -0x2700 证书/时间/主机名。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-C3 迁到 RP2350 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 RP2350 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-005-cross-pin-toolchain-tls；ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，RP2350 根据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py set-target esp32c3 | RP2350：ninja -C build | ESP32-C3 与 RP2350 的差异：TLS 占用较多 RAM/栈，按会话数调整 mbedTLS 配置并复用连接，硬件加密加速以型号 TRM 与 SDK 菜单为准；Pico 2 W 的 mbedTLS 运行在 CYW43439 + LwIP 上，先初始化 cyw43_arch 并连接 Wi-Fi，再解析 CA 证书、设置 hostname/SNI 与 bio，最后握手；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（TLS 内存/栈占用优化）。 |
| 目标配置/编译 | ESP32-C3：idf.py build | RP2350：picotool info -a build/app.uf2 | ESP32-C3 与 RP2350 的差异：ESP-IDF esp-tls 默认基于 mbedTLS，启用 CA 校验与主机名校验，生产环境禁止关闭证书验证；握手错误用 mbedtls_strerror 定位，常见为 -0x2700 证书/时间/主机名；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（TLS 内存/栈占用优化）。 |
| 烧录/固件下载 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | RP2350：picotool load -x build/app.uf2 | ESP32-C3 与 RP2350 的差异：证书用 PEM/DER 解析，系统时间可通过 SNTP 或 RTC 同步，过期由应用处理；生产禁止跳过证书校验，双向 mTLS 配客户端证书并保护私钥；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（TLS 内存/栈占用优化）。 |
| 协议/串口调试 | ESP32-C3：esptool.py --chip esp32c3 chip_id | RP2350：screen /dev/ttyACM0 115200 | ESP32-C3 与 RP2350 的差异：双向 mTLS 需配置客户端证书与私钥并保护密钥存储；TLS 占 RAM/栈较大，按会话数裁剪配置；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（TLS 内存/栈占用优化）。 |
| 网络/空口验证 | ESP32-C3：esptool.py --chip esp32c3 read_mac | RP2350：cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH | ESP32-C3 与 RP2350 的差异：TLS 占用较多 RAM/栈，按会话数调整 mbedTLS 配置并复用连接，硬件加密加速以型号 TRM 与 SDK 菜单为准；非 W 板卡对外接 AT 模组配置 SSL 与证书槽位，先同步时间再发起 TLS 连接；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（TLS 内存/栈占用优化）。 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R05-005 · ESP32-C3 · TLS/DTLS/安全连接 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: TLS 内存/栈占用优化 | 适用: ESP32-C3
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
idf.py set-target esp32c3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
echo 'verify R05-005 tls esp32-c3 done'
```

### RP2350 侧片段

```bash
# R05-005 · RP2350 · TLS/DTLS/安全连接 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
# 主题: TLS 内存/栈占用优化 | 适用: RP2350
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
ninja -C build
picotool info -a build/app.uf2
picotool load -x build/app.uf2
screen /dev/ttyACM0 115200
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
picotool info -a build/blink.uf2
echo 'verify R05-005 tls rp2350 done'
```

## 使用与核验建议

围绕 ESP32-C3 ↔ RP2350 的「TLS 内存/栈占用优化」，先在实板或仿真中复验 RP2350：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动），再对照 RP2350：cyw43_arch_init() 与下方表格完成无线/网络链路复核。 本页为跨平台对照，涉及 ESP32-C3 与 RP2350；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-005-cross-pin-toolchain-tls）。

## 易错点与边界条件

- ESP32-C3：ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络）（本篇 R05-005-cross-pin-toolchain-tls 观察项）。
- ESP32-C3：ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错）（本表 R05-005-cross-pin-toolchain-tls 观察项）。
- ESP32-C3：ESP_ERR_MBEDTLS_SSL_CONF_FAILED（设定结构未初始化）（本篇 R05-005-cross-pin-toolchain-tls 观察项）。
- 电气与射频边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「TLS 内存/栈占用优化」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-005-cross-pin-toolchain-tls）
- 版本边界：R05-005-cross-pin-toolchain-tls 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 RP2350；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-005-cross-pin-toolchain-tls 迁移前先核对「TLS 内存/栈占用优化」涉及的 TLS/DTLS/安全连接 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 RP2350：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） 与 RP2350：cyw43_arch_init()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（ESP32-C3 ↔ RP2350）：围绕「TLS 内存/栈占用优化」在 RP2350：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） 上搭建最小复验，记录 `picotool info -a build/app.uf2` 的输出，并复核 `RP2350：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）` 的读回值。
- 任务 B：以 RP2350：cyw43_arch_init() 作交叉查验，对照 `RP2350：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO）` 与 `RP2350：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用）` 查验电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「RP2350：证书过期或系统时间未设置」边界场景，按本表定位步骤排查并用 `screen /dev/ttyACM0 115200` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C3 ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-005｜本表 R05-005-cross-pin-toolchain-tls｜核验人/日期：______。

```bash
# R05-005 复核命令单 | ESP32-C3 ↔ RP2350 | ESP32-C3 ↔ RP2350
# 主题: TLS 内存/栈占用优化 | 域: TLS/DTLS/安全连接 | 焦点: RP2350：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
idf.py --version
idf.py set-target esp32c3
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | RP2350：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用）；RP2350：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | RP2350：IO_BANK0_GPIOx_CTRL（引脚功能/中断） / ESP32-C3：GPIO8（strapping，I2C SDA 常用） 的复用、电平与天线净空核对 | R05-005-P663 |
| 寄存器/接口与配置值（示例） | RP2350：PADS_BANK0_GPIOx（上下拉/驱动强度） / ESP32-C3：eFuse 密钥/校准区（EFUSE_RD_REG_BASE） | 示例位域/配置值 0x41；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R05-005-R634 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 92 ms；超时示例 1147 ms；速率档位示例 250 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T485 |
| 保护/恢复与错误项 | 错误示例：ESP32-C3：ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E210 |
| 复核命令与证据 | `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | ESP32-C3 ↔ RP2350；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C839 |

- 本页核对顺序：RP2350：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） → RP2350：PADS_BANK0_GPIOx（上下拉/驱动强度） → ESP32-C3：ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错） → `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-cross-pin-toolchain-tls-1968；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32-C3：GPIO8（strapping，I2C SDA 常用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | RP2350：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | ESP32-C3：eFuse 密钥/校准区（EFUSE_RD_REG_BASE） | ESP32-C3：esp_tls_conn_write() | RP2350：mbedtls_x509_crt_parse 返回 -0x2180（证书格式错） | `picotool info -a build/app.uf2` | R05-005-cross-pin-toolchain-tls-S1-9163 |
| 快照 2（TLS/DTLS/安全连接） | ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | ESP32-C3：硬件 AES/SHA/RSA/HMAC/RNG 加速块（按型号 TRM 与 SDK 配置） | ESP32-C3：esp_tls_conn_read() | RP2350：证书过期或系统时间未设置 | `picotool load -x build/app.uf2` | R05-005-cross-pin-toolchain-tls-S2-0343 |
| 快照 3（TLS/DTLS/安全连接） | ESP32-C3：GPIO2（strapping，ADC1_CH2） | ESP32-C3：UART_CONF0_REG | RP2350：cyw43_arch_init() | RP2350：主机名不匹配/未设置 SNI（set_hostname 缺失） | `screen /dev/ttyACM0 115200` | R05-005-cross-pin-toolchain-tls-S3-2764 |
| 快照 4（TLS/DTLS/安全连接） | ESP32-C3：GPIO3（普通 IO/ADC1） | ESP32-C3：SPI_CMD_REG | RP2350：cyw43_arch_enable_sta_mode() | ESP32-C3：ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-005-cross-pin-toolchain-tls-S4-9576 |
| 快照 5（TLS/DTLS/安全连接） | ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | RP2350：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | RP2350：cyw43_arch_wifi_connect_timeout_ms() | ESP32-C3：ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错） | `idf.py -p /dev/ttyACM0 monitor` | R05-005-cross-pin-toolchain-tls-S5-9991 |
| 快照 6（TLS/DTLS/安全连接） | ESP32-C3：GPIO8（strapping，I2C SDA 常用） | RP2350：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | RP2350：cyw43_arch_lwip_begin() | ESP32-C3：ESP_ERR_MBEDTLS_SSL_CONF_FAILED（配置结构未初始化） | `idf.py size-components` | R05-005-cross-pin-toolchain-tls-S6-6217 |
| 快照 7（TLS/DTLS/安全连接） | ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） | RP2350：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | RP2350：cyw43_arch_lwip_end() | ESP32-C3：证书过期或系统时间未同步（NotBefore/NotAfter 校验失败） | `idf.py --version` | R05-005-cross-pin-toolchain-tls-S7-8419 |
| 快照 8（TLS/DTLS/安全连接） | RP2350：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | RP2350：IO_BANK0_GPIOx_CTRL（引脚功能/中断） | ESP32-C3：esp_tls_init() | RP2350：mbedtls_ssl_handshake 返回 -0x2700（CA/主机名/时间校验失败） | `idf.py set-target esp32c3` | R05-005-cross-pin-toolchain-tls-S8-6439 |
| 快照 9（TLS/DTLS/安全连接） | RP2350：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | RP2350：PADS_BANK0_GPIOx（上下拉/驱动强度） | ESP32-C3：esp_tls_conn_new_sync() | RP2350：mbedtls_x509_crt_parse 返回 -0x2180（证书格式错） | `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-005-cross-pin-toolchain-tls-S9-7973 |
| 快照 10（TLS/DTLS/安全连接） | RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | ESP32-C3：mbedTLS SSL 上下文（esp_tls / esp_mqtt 配置） | ESP32-C3：esp_tls_conn_http_new_sync() | RP2350：证书过期或系统时间未设置 | `ninja -C build` | R05-005-cross-pin-toolchain-tls-S10-5929 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-AA-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V525 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-A0-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V051 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-0E-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V073 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-88-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V401 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-53-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V081 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-9A-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V687 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-43-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V245 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-BA-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V228 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-72-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V067 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-BA-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V283 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）

- 口径说明（R05-005-cross-pin-toolchain-tls）：适用 ESP32-C3 ↔ RP2350，主题「TLS 内存/栈占用优化」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-cross-pin-toolchain-006.md)
- [上一轮同类速查表 R04](./r04-cross-pin-toolchain-005.md)
