---
title: "跨平台工具链命令｜ESP32-C3 ↔ nRF52 工具链命令速查表：BLE 广播数据格式（AD Structure）（ESP32-C3 ↔ nRF52 · R05-004）"
description: "ESP32-C3 ↔ nRF52 工具链命令速查表：BLE 广播数据格式（AD Structure）；适用 ESP32-C3 ↔ nRF52 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-toolchain"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-toolchain"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ nRF52 / ESP32-C3 ↔ nRF52 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
---

# 跨平台工具链命令｜ESP32-C3 ↔ nRF52 工具链命令速查表：BLE 广播数据格式（AD Structure）（ESP32-C3 ↔ nRF52 · R05-004）

> **适用型号/版本**：ESP32-C3 ↔ nRF52（代表：ESP32-C3 ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-cross-toolchain-toolchain-ble

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF52
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE 广播数据格式（AD Structure）
- 能力口径A：ESP32-C3 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 能力口径B：nRF52 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：工具链命令（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本页编号：R05-004-cross-toolchain-toolchain-ble

## 12 个核心要点

1. **跨平台对照范围｜跨平台工具链命令：ESP32-C3 ↔ nRF52**：本页比较 ESP32-C3 与 nRF52 在「BLE 广播数据格式（AD Structure）」（BLE/蓝牙低功耗）上的真实差异，核验日期 2026-12-16，本篇编号 R05-004-cross-toolchain-toolchain-ble；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） 与 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-C3：内置 2.4 GHz BLE 控制器（ESP32-C3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数。（ESP32-C3 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。）；nRF52：内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并且支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计。（nRF52 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init 与 bt_gatt_foreach_attr() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-C3：GPIO8（strapping，I2C SDA 常用）；GPIO9（BOOT/strapping，I2C SCL 常用）。nRF52：GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择）；SWDIO/SWCLK（调试与烧录保留）。ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32-C3：RTC_CNTL_STATE0_REG；UART_CONF0_REG；GPIO_FUNCx_OUT_SEL_CFG_REG。nRF52：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）；RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1）；RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-C3：esp_ble_gap_start_scanning()；esp_bt_controller_init()；命令 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设置`。nRF52：bt_enable()；bt_le_adv_start()；命令 `nrfjprog --ids`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「BLE 广播数据格式（AD Structure）」维度并列出 ESP32-C3 与 nRF52 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-C3 侧与 nRF52 侧两份最小示例，查验卡/快照/示例向量均带 R05-004-cross-toolchain-toolchain-ble 定位码；实板复验重点 2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init 与 bt_gatt_foreach_attr() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 BLE/蓝牙低功耗 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：ESP32-C3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C3 具体频段与天线按 DS；nRF52 无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；以太网/LwIP（以太网）：ESP32-C3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；nRF52 无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：ESP32-C3 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；nRF52 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-C3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；nRF52 无片内 Sub-GHz 射频，本页按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：ESP32-C3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；nRF52 BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：ESP32-C3 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；nRF52 在 Zephyr + OpenThread/Thread 上运用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-C3 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；nRF52 在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-C3：ESP-AT 外接模组（UART TX/RX/GND）；I2C OLED 状态屏（SDA/SCL，避让 BOOT）。nRF52：SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1）；NFC 天线（NFC1/NFC2，按型号/参考设计）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32-C3：ESP_GATT_ERROR（特征值权限/句柄未创建）；BLE 连接频繁断开（连接间隔/MTU/射频共存或供电跌落）；广播不可见（未设置可连接/可发现标志）。nRF52：-EALREADY（重复提交连接/扫描请求）；RADIO EVENTS_CRCERROR 增多（干扰/天线匹配差/频偏）；NRF_ERROR_INVALID_STATE（RADIO/BLE 控制器未就绪）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-C3 的 `idf.py -p /dev/ttyACM0 monitor` 与 nRF52 的 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-C3：GATT 服务/特征值由 16-bit UUID 或 128-bit UUID 定义，Notify 需 CCCD 订阅且 MTU 协商后按有效负载分包；配对优先 LE Secure Connections，调试阶段可用 Just Works 但量产需绑定与密钥存储。nRF52：连接参数需满足对端规范并防止过度频繁更新；2.4 GHz 天线 50 Ω 匹配与净空按 Nordic 参考设计，HSE/HFCLK 与电源去耦按 DK 原理图。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-C3 迁到 nRF52 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 nRF52 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-004-cross-toolchain-toolchain-ble；ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，nRF52 根据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置 | nRF52：nrfjprog --ids | ESP32-C3 与 nRF52 的差异：GATT 服务/特征值由 16-bit UUID 或 128-bit UUID 定义，Notify 需 CCCD 订阅且 MTU 协商后按有效负载分包；连接参数需满足对端规范并避免过度频繁更新；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（BLE 广播数据格式（AD Structure））。 |
| 目标配置/编译 | ESP32-C3：idf.py -p /dev/ttyACM0 monitor | nRF52：nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset | ESP32-C3 与 nRF52 的差异：配对优先 LE Secure Connections，调试阶段可用 Just Works 但量产需绑定与密钥存储；2.4 GHz 天线 50 Ω 匹配与净空按 Nordic 参考设计，HSE/HFCLK 与电源去耦按 DK 原理图；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（BLE 广播数据格式（AD Structure））。 |
| 烧录/固件下载 | ESP32-C3：idf.py size-components | nRF52：nrfutil device list | ESP32-C3 与 nRF52 的差异：2.4 GHz 天线与 Wi-Fi 共用时按 SDK 共存接口分配；nRF53/54 的无线核资源由 NCS 配置，调试用协议栈日志/空口抓包；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（BLE 广播数据格式（AD Structure））。 |
| 协议/串口调试 | ESP32-C3：idf.py --version | nRF52：arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' | ESP32-C3 与 nRF52 的差异：BLE 广播间隔 20–100 ms 常为发现速度与功耗折中；nRF 系列 BLE 通过 Zephyr Bluetooth 主机栈工作：先 bt_enable，再配置广播参数/启动广播；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（BLE 广播数据格式（AD Structure））。 |
| 网络/空口验证 | ESP32-C3：idf.py set-target esp32c3 | nRF52：west build -t menuconfig | ESP32-C3 与 nRF52 的差异：连接参数（min/max interval、latency、timeout）需满足对端规范并避免 Android/iOS 拒绝；GATT 服务用 bt_gatt_service_register 注册，Notify 需客户端订阅 CCCD 并可根据 MTU 分包；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（BLE 广播数据格式（AD Structure））。 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R05-004 · ESP32-C3 · BLE/蓝牙低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: BLE 广播数据格式（AD Structure） | 适用: ESP32-C3
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
idf.py --version
idf.py set-target esp32c3
idf.py build
echo 'verify R05-004 ble esp32-c3 done'
```

### nRF52 侧片段

```bash
# R05-004 · nRF52 · BLE/蓝牙低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
# 主题: BLE 广播数据格式（AD Structure） | 适用: nRF52
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
nrfjprog --ids
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -t menuconfig
west build -p always
echo 'verify R05-004 ble nrf52 done'
```

## 使用与核验建议

围绕 ESP32-C3 ↔ nRF52 的「BLE 广播数据格式（AD Structure）」，先在实板或仿真中复验 nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭），再对照 ESP32-C3：ESP_GATT_ERROR（特征值权限/句柄未创建） 与下方表格完成无线/网络链路复核。 本页为跨平台对照，涉及 ESP32-C3 与 nRF52；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-cross-toolchain-toolchain-ble）。

## 易错点与边界条件

- nRF52：NRF_ERROR_INVALID_STATE（RADIO/BLE 控制器未就绪）（本表 R05-004-cross-toolchain-toolchain-ble 观察项）。
- nRF52：NRF_ERROR_NOT_SUPPORTED（具体型号不支持所选 BLE 特性）（本表 R05-004-cross-toolchain-toolchain-ble 观察项）。
- nRF52：BT 连接失败 -EIO/-ETIMEDOUT（射频/对端/地址类型）（本篇 R05-004-cross-toolchain-toolchain-ble 观察项）。
- 电气与射频边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「BLE 广播数据格式（AD Structure）」结果，超出本表手册范围的操作不得作为量产根据。（本表 R05-004-cross-toolchain-toolchain-ble）
- 版本边界：R05-004-cross-toolchain-toolchain-ble 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 nRF52；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-004-cross-toolchain-toolchain-ble 迁移前先核对「BLE 广播数据格式（AD Structure）」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 与 ESP32-C3：ESP_GATT_ERROR（特征值权限/句柄未创建）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（ESP32-C3 ↔ nRF52）：围绕「BLE 广播数据格式（AD Structure）」在 nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 上搭建最小测试，记录 `nrfjprog --eraseall` 的输出，并比对 `nRF52：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）` 的读回值。
- 任务 B：以 ESP32-C3：ESP_GATT_ERROR（特征值权限/句柄未创建） 作交叉核对，对照 `nRF52：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1）` 与 `ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用）` 核对电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「ESP32-C3：ESP_FAIL（广播参数或设备名超长）」边界场景，按本表定位步骤排查并用 `minicom -D /dev/ttyACM0 -b 115200` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C3 ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-004｜本篇 R05-004-cross-toolchain-toolchain-ble｜核验人/日期：______。

```bash
# R05-004 复核命令单 | ESP32-C3 ↔ nRF52 | ESP32-C3 ↔ nRF52
# 主题: BLE 广播数据格式（AD Structure） | 域: BLE/蓝牙低功耗 | 焦点: nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
idf.py --version
idf.py set-target esp32c3
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用）；nRF52：P0.02（AIN0，SAADC 输入） | nRF52：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） / ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） 的复用、电平与天线净空核对 | R05-004-P952 |
| 寄存器/接口与配置值（示例） | nRF52：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） / ESP32-C3：2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init | 示例位域/配置值 0x15；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R05-004-R300 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 65 ms；超时示例 1447 ms；速率档位示例 750 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T857 |
| 保护/恢复与错误项 | 错误示例：nRF52：NRF_ERROR_NOT_SUPPORTED（具体型号不支持所选 BLE 特性）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E158 |
| 复核命令与证据 | `west build -p always` | ESP32-C3 ↔ nRF52；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C948 |

- 本页核对顺序：ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） → nRF52：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） → nRF52：NRF_ERROR_NOT_SUPPORTED（具体型号不支持所选 BLE 特性） → `west build -p always`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-cross-toolchain-toolchain-ble-3758；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | nRF52：P0.02（AIN0，SAADC 输入） | ESP32-C3：2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init | ESP32-C3：esp_bluedroid_enable() | ESP32-C3：ESP_ERR_NO_MEM（GATT 表或连接对象不足） | `nrfjprog --eraseall` | R05-004-cross-toolchain-toolchain-ble-S1-0868 |
| 快照 2（BLE/蓝牙低功耗） | nRF52：P0.05–P0.08（GPIOTE/普通 IO） | ESP32-C3：eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE） | ESP32-C3：esp_ble_gap_set_device_name() | ESP32-C3：ESP_FAIL（广播参数或设备名超长） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-004-cross-toolchain-toolchain-ble-S2-1401 |
| 快照 3（BLE/蓝牙低功耗） | nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | ESP32-C3：RTC_CNTL_STATE0_REG | nRF52：bt_enable() | ESP32-C3：ESP_GATT_ERROR（特征值权限/句柄未创建） | `minicom -D /dev/ttyACM0 -b 115200` | R05-004-cross-toolchain-toolchain-ble-S3-5814 |
| 快照 4（BLE/蓝牙低功耗） | nRF52：P0.11（按钮/普通 IO 常用） | ESP32-C3：UART_CONF0_REG | nRF52：bt_le_adv_start() | nRF52：NRF_ERROR_INVALID_STATE（RADIO/BLE 控制器未就绪） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-004-cross-toolchain-toolchain-ble-S4-4525 |
| 快照 5（BLE/蓝牙低功耗） | nRF52：P0.13–P0.16（LED/按键/DK 外设） | nRF52：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | nRF52：bt_le_scan_start() | nRF52：NRF_ERROR_NOT_SUPPORTED（具体型号不支持所选 BLE 特性） | `idf.py -p /dev/ttyACM0 monitor` | R05-004-cross-toolchain-toolchain-ble-S5-5737 |
| 快照 6（BLE/蓝牙低功耗） | ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | nRF52：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | nRF52：bt_conn_le_create() | nRF52：BT 连接失败 -EIO/-ETIMEDOUT（射频/对端/地址类型） | `idf.py size-components` | R05-004-cross-toolchain-toolchain-ble-S6-9216 |
| 快照 7（BLE/蓝牙低功耗） | ESP32-C3：GPIO2（strapping，ADC1_CH2） | nRF52：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | nRF52：bt_conn_le_param_update() | nRF52：bt_enable 超时或 HCI 无响应（HFCLK/协议栈/固件） | `idf.py --version` | R05-004-cross-toolchain-toolchain-ble-S7-9266 |
| 快照 8（BLE/蓝牙低功耗） | ESP32-C3：GPIO3（普通 IO/ADC1） | nRF52：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | ESP32-C3：esp_bt_controller_init() | ESP32-C3：ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT） | `idf.py set-target esp32c3` | R05-004-cross-toolchain-toolchain-ble-S8-5950 |
| 快照 9（BLE/蓝牙低功耗） | ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | nRF52：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | ESP32-C3：esp_bt_controller_enable() | ESP32-C3：ESP_ERR_NO_MEM（GATT 表或连接对象不足） | `west build -p always` | R05-004-cross-toolchain-toolchain-ble-S9-8428 |
| 快照 10（BLE/蓝牙低功耗） | ESP32-C3：GPIO8（strapping，I2C SDA 常用） | ESP32-C3：BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） | ESP32-C3：esp_bluedroid_init() | ESP32-C3：ESP_FAIL（广播参数或设备名超长） | `west flash --erase` | R05-004-cross-toolchain-toolchain-ble-S10-5792 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=160ms MTU=61 CONN=32ms UUID=0x750F` | BLE 广播/连接/MTU 记录模板 | R05-004-V209 |
| V2 | `ADV=118ms MTU=35 CONN=249ms UUID=0x6B69` | BLE 广播/连接/MTU 记录模板 | R05-004-V118 |
| V3 | `ADV=32ms MTU=172 CONN=143ms UUID=0x297E` | BLE 广播/连接/MTU 记录模板 | R05-004-V313 |
| V4 | `ADV=49ms MTU=226 CONN=318ms UUID=0xA31B` | BLE 广播/连接/MTU 记录模板 | R05-004-V928 |
| V5 | `ADV=103ms MTU=161 CONN=290ms UUID=0x0653` | BLE 广播/连接/MTU 记录模板 | R05-004-V142 |
| V6 | `ADV=158ms MTU=53 CONN=252ms UUID=0x7FCB` | BLE 广播/连接/MTU 记录模板 | R05-004-V632 |
| V7 | `ADV=110ms MTU=175 CONN=49ms UUID=0xBDB3` | BLE 广播/连接/MTU 记录模板 | R05-004-V045 |
| V8 | `ADV=112ms MTU=132 CONN=254ms UUID=0xAFBA` | BLE 广播/连接/MTU 记录模板 | R05-004-V129 |
| V9 | `ADV=129ms MTU=177 CONN=291ms UUID=0x57AA` | BLE 广播/连接/MTU 记录模板 | R05-004-V829 |
| V10 | `ADV=174ms MTU=214 CONN=195ms UUID=0xEF2C` | BLE 广播/连接/MTU 记录模板 | R05-004-V985 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R05-004-cross-toolchain-toolchain-ble）：适用 ESP32-C3 ↔ nRF52，主题「BLE 广播数据格式（AD Structure）」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-cross-toolchain-toolchain-005.md)
- [上一轮同类速查表 R04](./r04-cross-toolchain-toolchain-004.md)
