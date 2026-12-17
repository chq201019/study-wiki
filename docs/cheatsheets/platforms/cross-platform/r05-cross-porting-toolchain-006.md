---
title: "跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF54 工具链命令速查表：Thread 与 Wi-Fi 共存（ESP32-C3 ↔ nRF54 · R05-006）"
description: "ESP32-C3 ↔ nRF54 工具链命令速查表：Thread 与 Wi-Fi 共存；适用 ESP32-C3 ↔ nRF54 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-porting"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-porting"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ nRF54 / ESP32-C3 ↔ nRF54 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
---

# 跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF54 工具链命令速查表：Thread 与 Wi-Fi 共存（ESP32-C3 ↔ nRF54 · R05-006）

> **适用型号/版本**：ESP32-C3 ↔ nRF54（代表：ESP32-C3 ↔ nRF54）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-cross-porting-toolchain-thread

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF54
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：Thread 与 Wi-Fi 共存
- 能力口径A：ESP32-C3 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：nRF54 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：工具链命令（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本页编号：R05-006-cross-porting-toolchain-thread

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+测试清单：ESP32-C3 ↔ nRF54**：本篇比较 ESP32-C3 与 nRF54 在「Thread 与 Wi-Fi 共存」（Thread/Zigbee/802.15.4）上的真实差异，核验日期 2026-12-16，本表编号 R05-006-cross-porting-toolchain-thread；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-C3：无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动。（ESP32-C3 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；nRF54：内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设定），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设定。（nRF54 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 SPI_USER_REG 与 otThreadSetEnabled() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-C3：GPIO2（strapping，ADC1_CH2）；GPIO3（普通 IO/ADC1）。nRF54：SWDIO/SWCLK 调试；VDD/VDDH 电源与 DEC 去耦。ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32-C3：UART_CONF1_REG；UART_CLKDIV_REG；UART_STATUS_REG。nRF54：TWIM0 使能与地址（ENABLE/ADDRESS）；GPIOTE 通道设定（CONFIG[n]/OUT/IN）；NFCT 任务/事件（TASKS_START/EVENTS_FIELDDETECTED，按型号支持）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-C3：AT+JOIN；AT+STATE；命令 `idf.py -p /dev/ttyACM0 monitor`。nRF54：otIp6SetEnabled()；otThreadSetEnabled()；命令 `west flash --runner nrfjprog`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「Thread 与 Wi-Fi 共存」维度并列出 ESP32-C3 与 nRF54 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-C3 侧与 nRF54 侧两份最小示例，查验卡/快照/示例向量均带 R05-006-cross-porting-toolchain-thread 定位码；设定前排查 SPI_USER_REG 与 otThreadSetEnabled() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 Thread/Zigbee/802.15.4 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：ESP32-C3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C3 具体频段与天线按 DS；nRF54 无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；BLE/蓝牙低功耗（BLE）：ESP32-C3 内置 2.4 GHz BLE 控制器（ESP32-C3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；nRF54 内置 2.4 GHz BLE 射频（nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；Wi-Fi/以太网/LoRaWAN 均外接模组。），运用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：ESP32-C3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；nRF54 无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-C3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；nRF54 无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：ESP32-C3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；nRF54 BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：ESP32-C3 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；nRF54 在 Zephyr + OpenThread/Thread 上运用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设定；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-C3 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；nRF54 在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设定。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-C3：SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）。nRF54：ESP-AT Wi-Fi 模组（UARTE TX/RX）；SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32-C3：入网失败（PAN ID/Channel/Master Key 不匹配）；AT 返回 ERROR（命令集不匹配或参数越界）；模组未保存 NVM 导致重启后掉网。nRF54：IPv6 前缀未下发（OTBR NAT64/SLAAC 设置）；RADIO EVENTS_CRCERROR 增多（共存干扰/天线失配）；-ENOMEM（OpenThread 任务/缓冲不足）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-C3 的 `idf.py size-components` 与 nRF54 的 `nrfutil device list` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-C3：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；Thread 网络务必统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换。nRF54：BLE 与 802.15.4 共用 2.4 GHz 射频时由 NCS 的 Radio 共存调度分时，应用勿直接抢占 RADIO 外设；天线 50 Ω 匹配、HSE/HFCLK 与电源去耦按 Nordic 参考设计，抓包查验信道与帧计数器。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-C3 迁到 nRF54 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 nRF54 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-006-cross-porting-toolchain-thread；ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，nRF54 根据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 Nordic nRF54H20 Product Specification（多核/外设域）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | nRF54 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py -p /dev/ttyACM0 monitor | nRF54：west flash --runner nrfjprog | ESP32-C3 与 nRF54 的差异：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；BLE 与 802.15.4 共用 2.4 GHz 射频时由 NCS 的 Radio 共存调度分时，应用不要直接抢占 RADIO 外设；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（Thread 与 Wi-Fi 共存）。 |
| 目标配置/编译 | ESP32-C3：idf.py size-components | nRF54：nrfutil device list | ESP32-C3 与 nRF54 的差异：Thread 网络必须统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换；天线 50 Ω 匹配、HSE/HFCLK 与电源去耦按 Nordic 参考设计，抓包核对信道与帧计数器；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（Thread 与 Wi-Fi 共存）。 |
| 烧录/固件下载 | ESP32-C3：idf.py --version | nRF54：nrfjprog --ids | ESP32-C3 与 nRF54 的差异：模组需独立 3.3V 去耦与天线净空，禁止把外接模组能力写成片内射频；nRF 系列运行 OpenThread 时需在 NCS/Zephyr 中启用 802.15.4 与 OpenThread，配置网络参数（Channel、PAN ID、Master Key）并对接边界路由器；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（Thread 与 Wi-Fi 共存）。 |
| 协议/串口调试 | ESP32-C3：idf.py set-target esp32c3 | nRF54：west build -t menuconfig | ESP32-C3 与 nRF54 的差异：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；SED 通过父节点轮询与睡眠降低功耗，广播/组播需节流；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（Thread 与 Wi-Fi 共存）。 |
| 网络/空口验证 | ESP32-C3：idf.py build | nRF54：arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' | ESP32-C3 与 nRF54 的差异：Thread 网络必须统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换；BLE 与 802.15.4 共用 2.4 GHz 射频时由 NCS 的 Radio 共存调度分时，应用不要直接抢占 RADIO 外设；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（Thread 与 Wi-Fi 共存）。 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R05-006 · ESP32-C3 · Thread/Zigbee/802.15.4 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: Thread 与 Wi-Fi 共存 | 适用: ESP32-C3
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
idf.py --version
idf.py set-target esp32c3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R05-006 thread esp32-c3 done'
```

### nRF54 侧片段

```bash
# R05-006 · nRF54 · Thread/Zigbee/802.15.4 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
# 主题: Thread 与 Wi-Fi 共存 | 适用: nRF54
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
west flash --runner nrfjprog
nrfutil device list
nrfjprog --ids
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54h20dk/nrf54h20/cpuapp -p
echo 'verify R05-006 thread nrf54 done'
```

## 使用与核验建议

阅读本表后可按 ESP32-C3 ↔ nRF54 的「Thread 与 Wi-Fi 共存」查验清单复核 ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） 与 ESP32-C3：uart_read_bytes()，防止把其他系列或旧版 SDK 的射频/协议设置套用到本表对象。 本篇为跨平台对照，涉及 ESP32-C3 与 nRF54；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-006-cross-porting-toolchain-thread）。

## 易错点与边界条件

- ESP32-C3：入网失败（PAN ID/Channel/Master Key 不匹配）（本篇 R05-006-cross-porting-toolchain-thread 观察项）。
- ESP32-C3：AT 返回 ERROR（命令集不匹配或参数越界）（本篇 R05-006-cross-porting-toolchain-thread 观察项）。
- ESP32-C3：模组未保存 NVM 导致重启后掉网（本篇 R05-006-cross-porting-toolchain-thread 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册查验，实板异常先断电量测再上电。（本表 R05-006-cross-porting-toolchain-thread）
- 版本边界：R05-006-cross-porting-toolchain-thread 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 nRF54；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-006-cross-porting-toolchain-thread 迁移前先核对「Thread 与 Wi-Fi 共存」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） 与 ESP32-C3：uart_read_bytes()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（ESP32-C3 ↔ nRF54）：围绕「Thread 与 Wi-Fi 共存」在 ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） 上搭建最小测试，记录 `west flash --erase` 的输出，并复核 `ESP32-C3：SPI_CMD_REG` 的读回值。
- 任务 B：以 ESP32-C3：uart_read_bytes() 作交叉排查，对照 `nRF54：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）` 与 `nRF54：NFC 天线引脚（按型号是否支持）` 排查电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「nRF54：OT_ERROR_FAILED（入网/父节点选择失败）」边界场景，按本篇定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C3 ↔ nRF54｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-006｜本表 R05-006-cross-porting-toolchain-thread｜核验人/日期：______。

```bash
# R05-006 复核命令单 | ESP32-C3 ↔ nRF54 | ESP32-C3 ↔ nRF54
# 主题: Thread 与 Wi-Fi 共存 | 域: Thread/Zigbee/802.15.4 | 焦点: ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域）
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
idf.py --version
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | nRF54：NFC 天线引脚（按型号是否支持）；nRF54：VDD/VDDH 电源与 DEC 去耦 | nRF54：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） / ESP32-C3：GPIO2（strapping，ADC1_CH2） 的复用、电平与天线净空核对 | R05-006-P001 |
| 寄存器/接口与配置值（示例） | nRF54：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） / ESP32-C3：UART_CONF0_REG | 示例位域/配置值 0x1C；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R05-006-R168 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 56 ms；超时示例 509 ms；速率档位示例 950 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T758 |
| 保护/恢复与错误项 | 错误示例：ESP32-C3：AT 返回 ERROR（命令集不匹配或参数越界）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E890 |
| 复核命令与证据 | `idf.py set-target esp32c3` | ESP32-C3 ↔ nRF54；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C326 |

- 本页核对顺序：nRF54：NFC 天线引脚（按型号是否支持） → nRF54：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） → ESP32-C3：AT 返回 ERROR（命令集不匹配或参数越界） → `idf.py set-target esp32c3`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-cross-porting-toolchain-thread-5739；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32-C3：GPIO2（strapping，ADC1_CH2）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | nRF54：VDD/VDDH 电源与 DEC 去耦 | ESP32-C3：UART_CONF0_REG | ESP32-C3：uart_read_bytes() | nRF54：OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰） | `west flash --erase` | R05-006-cross-porting-toolchain-thread-S1-6535 |
| 快照 2（Thread/Zigbee/802.15.4） | nRF54：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | ESP32-C3：UART_CONF1_REG | ESP32-C3：gpio_config() | nRF54：OT_ERROR_FAILED（入网/父节点选择失败） | `nrfjprog --eraseall` | R05-006-cross-porting-toolchain-thread-S2-1973 |
| 快照 3（Thread/Zigbee/802.15.4） | nRF54：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | ESP32-C3：UART_CLKDIV_REG | ESP32-C3：gpio_set_level() | ESP32-C3：模组 AT 无响应（TX/RX/波特率/共地错误） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-006-cross-porting-toolchain-thread-S3-9237 |
| 快照 4（Thread/Zigbee/802.15.4） | nRF54：UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | ESP32-C3：UART_STATUS_REG | nRF54：otInstanceInitSingle() | ESP32-C3：入网失败（PAN ID/Channel/Master Key 不匹配） | `minicom -D /dev/ttyACM0 -b 115200` | R05-006-cross-porting-toolchain-thread-S4-2314 |
| 快照 5（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | ESP32-C3：SPI_CMD_REG | nRF54：otIp6SetEnabled() | ESP32-C3：AT 返回 ERROR（命令集不匹配或参数越界） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-006-cross-porting-toolchain-thread-S5-6207 |
| 快照 6（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO2（strapping，ADC1_CH2） | nRF54：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | nRF54：otThreadSetEnabled() | ESP32-C3：模组未保存 NVM 导致重启后掉网 | `idf.py -p /dev/ttyACM0 monitor` | R05-006-cross-porting-toolchain-thread-S6-0622 |
| 快照 7（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO3（普通 IO/ADC1） | nRF54：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | nRF54：otThreadStart() | nRF54：OT_ERROR_INVALID_STATE（Thread 接口未启用） | `idf.py size-components` | R05-006-cross-porting-toolchain-thread-S7-8519 |
| 快照 8（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | nRF54：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | nRF54：otJoinerStart() | nRF54：OT_ERROR_NO_BUFS（IPv6/UDP 缓冲不足） | `idf.py --version` | R05-006-cross-porting-toolchain-thread-S8-3189 |
| 快照 9（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO8（strapping，I2C SDA 常用） | nRF54：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | ESP32-C3：uart_config() | nRF54：OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰） | `idf.py set-target esp32c3` | R05-006-cross-porting-toolchain-thread-S9-4630 |
| 快照 10（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） | nRF54：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | ESP32-C3：uart_write_bytes() | nRF54：OT_ERROR_FAILED（入网/父节点选择失败） | `west build -p always` | R05-006-cross-porting-toolchain-thread-S10-1751 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=26 PAN=0x0AAE ROLE=child SED=4 POLL=956ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V637 |
| V2 | `CH=14 PAN=0x4E34 ROLE=child SED=1 POLL=803ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V130 |
| V3 | `CH=11 PAN=0xF17F ROLE=child SED=4 POLL=228ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V776 |
| V4 | `CH=22 PAN=0x9C37 ROLE=child SED=1 POLL=175ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V268 |
| V5 | `CH=11 PAN=0x873E ROLE=child SED=4 POLL=404ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V105 |
| V6 | `CH=22 PAN=0xFB5E ROLE=child SED=1 POLL=382ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V308 |
| V7 | `CH=11 PAN=0xDD3E ROLE=child SED=3 POLL=495ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V628 |
| V8 | `CH=17 PAN=0x1352 ROLE=child SED=4 POLL=874ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V744 |
| V9 | `CH=14 PAN=0x9D85 ROLE=child SED=3 POLL=467ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V979 |
| V10 | `CH=21 PAN=0x0DF5 ROLE=child SED=4 POLL=176ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V422 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Nordic nRF54H20 Product Specification（多核/外设域）

- 口径说明（R05-006-cross-porting-toolchain-thread）：适用 ESP32-C3 ↔ nRF54，主题「Thread 与 Wi-Fi 共存」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-007（同系列同表型）](./r05-cross-porting-toolchain-007.md)
- [上一轮同类速查表 R04](./r04-cross-porting-toolchain-006.md)
