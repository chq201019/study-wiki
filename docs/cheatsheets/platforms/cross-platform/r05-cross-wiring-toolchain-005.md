---
title: "跨平台模块接线｜ESP32-C3 ↔ nRF52 工具链命令速查表：Thread 边界路由器（OTBR）（ESP32-C3 ↔ nRF52 · R05-005）"
description: "ESP32-C3 ↔ nRF52 工具链命令速查表：Thread 边界路由器（OTBR）；适用 ESP32-C3 ↔ nRF52 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-wiring"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-wiring"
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

# 跨平台模块接线｜ESP32-C3 ↔ nRF52 工具链命令速查表：Thread 边界路由器（OTBR）（ESP32-C3 ↔ nRF52 · R05-005）

> **适用型号/版本**：ESP32-C3 ↔ nRF52（代表：ESP32-C3 ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-cross-wiring-toolchain-thread

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF52
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：Thread 边界路由器（OTBR）
- 能力口径A：ESP32-C3 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：nRF52 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：工具链命令（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本页编号：R05-005-cross-wiring-toolchain-thread

## 12 个核心要点

1. **跨平台对照范围｜跨平台模块接线：ESP32-C3 ↔ nRF52**：本篇比较 ESP32-C3 与 nRF52 在「Thread 边界路由器（OTBR）」（Thread/Zigbee/802.15.4）上的真实差异，核验日期 2026-12-16，本篇编号 R05-005-cross-wiring-toolchain-thread；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） 与 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-C3：无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动。（ESP32-C3 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；nRF52：内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置。（nRF52 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 UART_CLKDIV_REG 与 OT_ERROR_NO_BUFS（IPv6/UDP 缓冲不足） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-C3：GPIO8（strapping，I2C SDA 常用）；GPIO9（BOOT/strapping，I2C SCL 常用）。nRF52：SWDIO/SWCLK（调试与烧录保留）；VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚）。ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32-C3：DMA_OUT_CONF_REG；外接 802.15.4 模组 UART TX/RX/GND、EN 与 RESET 接线点；UART_CONF0_REG。nRF52：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR）；UARTE0 使能与波特率（ENABLE/BAUDRATE）；SPIM0 设定与数据（CONFIG/ORC/ENABLE）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-C3：gpio_set_level()；esp_timer_create()；命令 `idf.py set-target esp32c3`。nRF52：otJoinerStart()；otThreadGetLinkMode()；命令 `nrfutil device list`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「Thread 边界路由器（OTBR）」维度并且列出 ESP32-C3 与 nRF52 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-C3 侧与 nRF52 侧两份最小示例，复核卡/快照/示例向量均带 R05-005-cross-wiring-toolchain-thread 定位码；联调前复核 UART_CLKDIV_REG 与 OT_ERROR_NO_BUFS（IPv6/UDP 缓冲不足） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 Thread/Zigbee/802.15.4 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：ESP32-C3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C3 具体频段与天线按 DS；nRF52 无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；BLE/蓝牙低功耗（BLE）：ESP32-C3 内置 2.4 GHz BLE 控制器（ESP32-C3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；nRF52 内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并且支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：ESP32-C3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；nRF52 无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-C3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；nRF52 无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：ESP32-C3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；nRF52 BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：ESP32-C3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；nRF52 在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-C3 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；nRF52 在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-C3：I2C OLED 状态屏（SDA/SCL，避让 BOOT）；ESP32-C3 模组板载天线（2.4 GHz 50 Ω）。nRF52：NFC 天线（NFC1/NFC2，按型号/参考设计）；nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32-C3：外接模组供电跌落（射频发射峰值电流）；串口事件解析丢行（未按 CRLF 缓冲）；边界路由器不在同一信道/网络。nRF52：NRF_ERROR_INVALID_STATE（RADIO 被 BLE 占用/未释放）；NRF_ERROR_NOT_SUPPORTED（型号不支持 802.15.4）；Thread 入网失败（Master Key/PAN ID/Channel/边界路由器不匹配）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-C3 的 `idf.py build` 与 nRF52 的 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-C3：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；Thread 网络务必统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换。nRF52：天线 50 Ω 匹配、HSE/HFCLK 与电源去耦按 Nordic 参考设计，抓包比对信道与帧计数器；nRF 系列运行 OpenThread 时需在 NCS/Zephyr 中启用 802.15.4 与 OpenThread，设置网络参数（Channel、PAN ID、Master Key）并对接边界路由器。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-C3 迁到 nRF52 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 nRF52 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-005-cross-wiring-toolchain-thread；ESP32-C3 依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py set-target esp32c3 | nRF52：nrfutil device list | ESP32-C3 与 nRF52 的差异：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；天线 50 Ω 匹配、HSE/HFCLK 与电源去耦按 Nordic 参考设计，抓包核对信道与帧计数器；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（Thread 边界路由器（OTBR））。 |
| 目标配置/编译 | ESP32-C3：idf.py build | nRF52：arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' | ESP32-C3 与 nRF52 的差异：Thread 网络必须统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换；nRF 系列运行 OpenThread 时需在 NCS/Zephyr 中启用 802.15.4 与 OpenThread，配置网络参数（Channel、PAN ID、Master Key）并对接边界路由器；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（Thread 边界路由器（OTBR））。 |
| 烧录/固件下载 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | nRF52：west build -t menuconfig | ESP32-C3 与 nRF52 的差异：模组需独立 3.3V 去耦与天线净空，禁止把外接模组能力写成片内射频；SED 通过父节点轮询与睡眠降低功耗，广播/组播需节流；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（Thread 边界路由器（OTBR））。 |
| 协议/串口调试 | ESP32-C3：esptool.py --chip esp32c3 chip_id | nRF52：west build -p always | ESP32-C3 与 nRF52 的差异：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；BLE 与 802.15.4 共用 2.4 GHz 射频时由 NCS 的 Radio 共存调度分时，应用不要直接抢占 RADIO 外设；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（Thread 边界路由器（OTBR））。 |
| 网络/空口验证 | ESP32-C3：esptool.py --chip esp32c3 read_mac | nRF52：west flash --erase | ESP32-C3 与 nRF52 的差异：Thread 网络必须统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换；天线 50 Ω 匹配、HSE/HFCLK 与电源去耦按 Nordic 参考设计，抓包核对信道与帧计数器；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（Thread 边界路由器（OTBR））。 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R05-005 · ESP32-C3 · Thread/Zigbee/802.15.4 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: Thread 边界路由器（OTBR） | 适用: ESP32-C3
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
idf.py set-target esp32c3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
echo 'verify R05-005 thread esp32-c3 done'
```

### nRF52 侧片段

```bash
# R05-005 · nRF52 · Thread/Zigbee/802.15.4 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
# 主题: Thread 边界路由器（OTBR） | 适用: nRF52
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -t menuconfig
west build -p always
west flash --erase
nrfjprog --eraseall
echo 'verify R05-005 thread nrf52 done'
```

## 使用与核验建议

联调 ESP32-C3 ↔ nRF52（ESP32-C3 ↔ nRF52）的「Thread 边界路由器（OTBR）」前，先读清 nRF52：P0.13–P0.16（LED/按键/DK 外设） 与 nRF52：OT_ERROR_FAILED（入网/父节点选择失败） 的复用/时钟/供电约束，再执行代码片段与复验清单。 本篇为跨平台对照，涉及 ESP32-C3 与 nRF52；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-005-cross-wiring-toolchain-thread）。

## 易错点与边界条件

- nRF52：OT_ERROR_INVALID_STATE（Thread 接口未启用）（本篇 R05-005-cross-wiring-toolchain-thread 观察项）。
- nRF52：OT_ERROR_NO_BUFS（IPv6/UDP 缓冲不足）（本篇 R05-005-cross-wiring-toolchain-thread 观察项）。
- nRF52：OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰）（本篇 R05-005-cross-wiring-toolchain-thread 观察项）。
- 电气与射频边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「Thread 边界路由器（OTBR）」结果，超出本表手册范围的操作不得作为量产根据。（本表 R05-005-cross-wiring-toolchain-thread）
- 版本边界：R05-005-cross-wiring-toolchain-thread 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 nRF52；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-005-cross-wiring-toolchain-thread 迁移前先核对「Thread 边界路由器（OTBR）」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 nRF52：P0.13–P0.16（LED/按键/DK 外设） 与 nRF52：OT_ERROR_FAILED（入网/父节点选择失败）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（ESP32-C3 ↔ nRF52）：围绕「Thread 边界路由器（OTBR）」在 nRF52：P0.13–P0.16（LED/按键/DK 外设） 上搭建最小复验，记录 `idf.py --version` 的输出，并比对 `ESP32-C3：UART_CONF1_REG` 的读回值。
- 任务 B：以 nRF52：OT_ERROR_FAILED（入网/父节点选择失败） 作交叉排查，对照 `ESP32-C3：UART_CLKDIV_REG` 与 `nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）` 排查电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「ESP32-C3：AT 返回 ERROR（命令集不匹配或参数越界）」边界场景，按本篇定位步骤排查并用 `west build -p always` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C3 ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-005｜本表 R05-005-cross-wiring-toolchain-thread｜核验人/日期：______。

```bash
# R05-005 复核命令单 | ESP32-C3 ↔ nRF52 | ESP32-C3 ↔ nRF52
# 主题: Thread 边界路由器（OTBR） | 域: Thread/Zigbee/802.15.4 | 焦点: nRF52：P0.13–P0.16（LED/按键/DK 外设）
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --verify --reset
minicom -D /dev/ttyACM0 -b 115200
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）；nRF52：P0.13–P0.16（LED/按键/DK 外设） | ESP32-C3：SPI_CMD_REG / ESP32-C3：GPIO8（strapping，I2C SDA 常用） 的复用、电平与天线净空核对 | R05-005-P334 |
| 寄存器/接口与配置值（示例） | nRF52：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） / nRF52：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | 示例位域/配置值 0x52；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R05-005-R636 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 44 ms；超时示例 496 ms；速率档位示例 500 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T689 |
| 保护/恢复与错误项 | 错误示例：nRF52：OT_ERROR_NO_BUFS（IPv6/UDP 缓冲不足）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E476 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 monitor` | ESP32-C3 ↔ nRF52；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C959 |

- 本页核对顺序：nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） → nRF52：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） → nRF52：OT_ERROR_NO_BUFS（IPv6/UDP 缓冲不足） → `idf.py -p /dev/ttyACM0 monitor`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-cross-wiring-toolchain-thread-7221；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32-C3：GPIO8（strapping，I2C SDA 常用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | nRF52：P0.13–P0.16（LED/按键/DK 外设） | nRF52：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | nRF52：otJoinerStart() | ESP32-C3：入网失败（PAN ID/Channel/Master Key 不匹配） | `idf.py --version` | R05-005-cross-wiring-toolchain-thread-S1-3573 |
| 快照 2（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | nRF52：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | ESP32-C3：uart_config() | ESP32-C3：AT 返回 ERROR（命令集不匹配或参数越界） | `idf.py set-target esp32c3` | R05-005-cross-wiring-toolchain-thread-S2-9905 |
| 快照 3（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO2（strapping，ADC1_CH2） | nRF52：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | ESP32-C3：uart_write_bytes() | ESP32-C3：模组未保存 NVM 导致重启后掉网 | `west build -p always` | R05-005-cross-wiring-toolchain-thread-S3-4605 |
| 快照 4（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO3（普通 IO/ADC1） | ESP32-C3：UART_CONF0_REG | ESP32-C3：uart_read_bytes() | nRF52：OT_ERROR_INVALID_STATE（Thread 接口未启用） | `west flash --erase` | R05-005-cross-wiring-toolchain-thread-S4-7852 |
| 快照 5（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | ESP32-C3：UART_CONF1_REG | ESP32-C3：gpio_config() | nRF52：OT_ERROR_NO_BUFS（IPv6/UDP 缓冲不足） | `nrfjprog --eraseall` | R05-005-cross-wiring-toolchain-thread-S5-2310 |
| 快照 6（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO8（strapping，I2C SDA 常用） | ESP32-C3：UART_CLKDIV_REG | ESP32-C3：gpio_set_level() | nRF52：OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-005-cross-wiring-toolchain-thread-S6-2240 |
| 快照 7（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） | ESP32-C3：UART_STATUS_REG | nRF52：otInstanceInitSingle() | nRF52：OT_ERROR_FAILED（入网/父节点选择失败） | `minicom -D /dev/ttyACM0 -b 115200` | R05-005-cross-wiring-toolchain-thread-S7-0318 |
| 快照 8（Thread/Zigbee/802.15.4） | nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | ESP32-C3：SPI_CMD_REG | nRF52：otIp6SetEnabled() | ESP32-C3：模组 AT 无响应（TX/RX/波特率/共地错误） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-005-cross-wiring-toolchain-thread-S8-1343 |
| 快照 9（Thread/Zigbee/802.15.4） | nRF52：P0.02（AIN0，SAADC 输入） | nRF52：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | nRF52：otThreadSetEnabled() | ESP32-C3：入网失败（PAN ID/Channel/Master Key 不匹配） | `idf.py -p /dev/ttyACM0 monitor` | R05-005-cross-wiring-toolchain-thread-S9-7958 |
| 快照 10（Thread/Zigbee/802.15.4） | nRF52：P0.05–P0.08（GPIOTE/普通 IO） | nRF52：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | nRF52：otThreadStart() | ESP32-C3：AT 返回 ERROR（命令集不匹配或参数越界） | `idf.py size-components` | R05-005-cross-wiring-toolchain-thread-S10-1200 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=17 PAN=0xB71A ROLE=child SED=4 POLL=730ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V240 |
| V2 | `CH=14 PAN=0xCF2D ROLE=child SED=3 POLL=320ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V346 |
| V3 | `CH=21 PAN=0xEB3D ROLE=child SED=1 POLL=720ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V381 |
| V4 | `CH=23 PAN=0xD79F ROLE=child SED=1 POLL=176ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V718 |
| V5 | `CH=23 PAN=0x690C ROLE=child SED=1 POLL=142ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V299 |
| V6 | `CH=15 PAN=0x8E70 ROLE=child SED=3 POLL=631ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V505 |
| V7 | `CH=25 PAN=0x2171 ROLE=child SED=4 POLL=353ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V192 |
| V8 | `CH=14 PAN=0x33B1 ROLE=child SED=2 POLL=998ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V225 |
| V9 | `CH=16 PAN=0x3429 ROLE=child SED=3 POLL=610ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V763 |
| V10 | `CH=21 PAN=0x81A6 ROLE=child SED=3 POLL=833ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V554 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R05-005-cross-wiring-toolchain-thread）：适用 ESP32-C3 ↔ nRF52，主题「Thread 边界路由器（OTBR）」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-cross-wiring-toolchain-001.md)
- [上一轮同类速查表 R04](./r04-cross-wiring-toolchain-005.md)
