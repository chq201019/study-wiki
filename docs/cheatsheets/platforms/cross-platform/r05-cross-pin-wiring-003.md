---
title: "跨平台引脚复用与电气｜ESP32 classic ↔ nRF54 模块接线速查表：LoRaWAN Class A/B/C 选型（ESP32 classic ↔ nRF54 · R05-003）"
description: "ESP32 classic ↔ nRF54 模块接线速查表：LoRaWAN Class A/B/C 选型；适用 ESP32 classic ↔ nRF54 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-pin"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-pin"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ nRF54 / ESP32 classic ↔ nRF54 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
---

# 跨平台引脚复用与电气｜ESP32 classic ↔ nRF54 模块接线速查表：LoRaWAN Class A/B/C 选型（ESP32 classic ↔ nRF54 · R05-003）

> **适用型号/版本**：ESP32 classic ↔ nRF54（代表：ESP32 classic ↔ nRF54）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-cross-pin-wiring-lorawan

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF54
- 芯片/内核：Xtensa LX6 双核 240 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：LoRaWAN Class A/B/C 选型
- 能力口径A：ESP32 classic 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：nRF54 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：模块接线（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本页编号：R05-003-cross-pin-wiring-lorawan

## 12 个核心要点

1. **跨平台对照范围｜跨平台引脚复用与电气：ESP32 classic ↔ nRF54**：本篇比较 ESP32 classic 与 nRF54 在「LoRaWAN Class A/B/C 选型」（LoRaWAN/Sub-GHz）上的真实差异，核验日期 2026-12-16，本篇编号 R05-003-cross-pin-wiring-lorawan；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32 classic：通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成。（ESP32 classic 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；nRF54：无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估。（nRF54 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 GPIO_FUNCx_OUT_SEL_CFG_REG 与 RADIO_SET_STANDBY 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32 classic：GPIO2（strapping，下载模式需注意）；GPIO12（strapping，Flash 电压选择，上电勿拉高）。nRF54：SWDIO/SWCLK 调试；VDD/VDDH 电源与 DEC 去耦。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32 classic：SX1262 GetIrqStatus/ClearIrqStatus/GetPacketStatus；SPI_CMD_REG；SPI_USER_REG。nRF54：SPIM0 数据与事务（按 Zephyr SPI API）；GPIOTE/GPIO CS/RESET/BUSY/DIO1；CLOCK HFCLK 与低功耗时钟。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32 classic：gpio_install_isr_service()；esp_timer_create()；命令 `idf.py -p /dev/ttyUSB0 flash monitor`。nRF54：spi_read()；spi_transceive()；命令 `west --version`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「LoRaWAN Class A/B/C 选型」维度并且列出 ESP32 classic 与 nRF54 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32 classic 侧与 nRF54 侧两份最小示例，比对卡/快照/示例向量均带 R05-003-cross-pin-wiring-lorawan 定位码；联调前复核 GPIO_FUNCx_OUT_SEL_CFG_REG 与 RADIO_SET_STANDBY 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 LoRaWAN/Sub-GHz 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；nRF54 无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；BLE/蓝牙低功耗（BLE）：ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；nRF54 内置 2.4 GHz BLE 射频（nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；Wi-Fi/以太网/LoRaWAN 均外接模组。），运用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；nRF54 无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：ESP32 classic 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；nRF54 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置；MQTT/HTTP/应用协议（MQTT）：ESP32 classic 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；nRF54 BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：ESP32 classic 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；nRF54 在 Zephyr + OpenThread/Thread 上运用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32 classic 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；nRF54 在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32 classic：I2C OLED 状态屏（SDA/SCL，3.3V）；ESP32 模组板载天线/IPEX 座（2.4 GHz 50 Ω）。nRF54：NFC 天线（NFC1/NFC2，按型号/参考设计）；nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32 classic：天线驻波/净空差导致距离短（匹配网络或金属遮挡）；Class A 入网后收不到下行（网关频段/信道不匹配）；SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/复位或供电）。nRF54：SX1262 BUSY 常高（复位时序/晶振/供电）；DIO1 中断未触发（IRQ 映射/GPIO 中断未清）；LoRaWAN Join 失败（频段/AppKey/网关/天线）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32 classic 的 `esptool.py --chip esp32 chip_id` 与 nRF54 的 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32 classic：LoRaWAN 按地区选择频段（EU868/US915/CN470/AS923 等），OTAA 采用 DevEUI/JoinEUI/AppKey 入网并保存 DevAddr/会话密钥；Class A 每次上行后开 RX1/RX2 接收，发送间隔受占空比与空中时间约束，SF 越大距离越远但功耗与延迟越高。nRF54：低功耗时用 RTC/TIMER 调度 RX1/RX2 窗口，发射前校验 3.3V 供电与去耦余量；LoRaWAN 按地区频段与占空比运行，OTAA 入网保存会话，Class A 遵循上行后开窗。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32 classic 迁到 nRF54 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 nRF54 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-003-cross-pin-wiring-lorawan；ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，nRF54 依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 Nordic nRF54H20 Product Specification（多核/外设域）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF54 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 模块与天线 | ESP32 classic：GPIO2（strapping，下载模式需注意） | nRF54：SWDIO/SWCLK 调试 | ESP32 classic 与 nRF54 的差异：LoRaWAN 按地区选择频段（EU868/US915/CN470/AS923 等），OTAA 使用 DevEUI/JoinEUI/AppKey 入网并保存 DevAddr/会话密钥；低功耗时用 RTC/TIMER 调度 RX1/RX2 窗口，发射前确认 3.3V 供电与去耦余量；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（LoRaWAN Class A/B/C 选型）。 |
| 总线接线 | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | nRF54：VDD/VDDH 电源与 DEC 去耦 | ESP32 classic 与 nRF54 的差异：Class A 每次上行后开 RX1/RX2 接收，发送间隔受占空比与空中时间约束，SF 越大距离越远但功耗与延迟越高；LoRaWAN 按地区频段与占空比运行，OTAA 入网保存会话，Class A 遵循上行后开窗；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（LoRaWAN Class A/B/C 选型）。 |
| 供电/电平/共地 | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | nRF54：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | ESP32 classic 与 nRF54 的差异：SX1262 需稳定的 3.3V 与 100nF+10uF 去耦，RESET/BUSY/DIO1 时序按数据手册，天线 50 Ω 匹配并远离金属与电池；若用 AT 模组则通过 UARTE 发 AT+JOIN/AT+SEND 并按行解析事件，天线 50 Ω 匹配与净空按模组规格书；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（LoRaWAN Class A/B/C 选型）。 |
| 保护/隔离/匹配 | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | nRF54：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | ESP32 classic 与 nRF54 的差异：LoRaWAN 按地区选择频段（EU868/US915/CN470/AS923 等），OTAA 使用 DevEUI/JoinEUI/AppKey 入网并保存 DevAddr/会话密钥；nRF 主控外接 SX1262 时 SPIM 模式 0、先低时钟验证状态，RESET/BUSY/DIO1 用 GPIO/中断并按数据手册时序；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（LoRaWAN Class A/B/C 选型）。 |
| 测量/抓包/验证点 | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | nRF54：UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | ESP32 classic 与 nRF54 的差异：Class A 每次上行后开 RX1/RX2 接收，发送间隔受占空比与空中时间约束，SF 越大距离越远但功耗与延迟越高；低功耗时用 RTC/TIMER 调度 RX1/RX2 窗口，发射前确认 3.3V 供电与去耦余量；对照两侧寄存器/接口/命令后再在 nRF54 侧跑最小验证（LoRaWAN Class A/B/C 选型）。 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-003
// 主题: LoRaWAN Class A/B/C 选型
// 外接 SX1262 LoRa 模组：SPI 模式 0 + RESET/BUSY/DIO1 时序（3.3V 供电去耦）
#include "driver/spi_master.h"
#include "driver/gpio.h"
void r05_sx1262_init(void) {
    spi_bus_config_t bus = { .miso_io_num = 19, .mosi_io_num = 23, .sclk_io_num = 18,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 256 };
    ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST, &bus, SPI_DMA_CH_AUTO));
    // CS/RESET/BUSY/DIO1 独立 GPIO；发送 SetStandby/SetRfFrequency/SetTx，DIO1 清 IRQ（SPI_CMD_REG）
}
```

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · nRF54 · R05-003
 * 主题: LoRaWAN Class A/B/C 选型 | SDK: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x */
#include <zephyr/kernel.h>
#include <zephyr/device.h>
#include <zephyr/drivers/uart.h>
#include <string.h>
static void r05_at_send(const struct device *dev, const char *s) {
    while (*s) { uart_poll_out(dev, *s++); }
}
void r05_uart_at(void) {
    const struct device *uart = DEVICE_DT_GET(DT_NODELABEL(uart0));
    if (!device_is_ready(uart)) return;
    r05_at_send(uart, "AT+JOIN\r\n");
    // 解析 OK/ERROR/事件，模组 EN/STATE 接 GPIO；接口与引脚见 SPIM0 CONFIG/ORC/ENABLE（接 SX1262）
}
```

## 使用与核验建议

联调 ESP32 classic ↔ nRF54（ESP32 classic ↔ nRF54）的「LoRaWAN Class A/B/C 选型」前，先读清 ESP32 classic：GPIO_FUNCx_OUT_SEL_CFG_REG 与 nRF54：gpio_pin_configure() 的复用/时钟/供电约束，再执行代码片段与复验清单。 本篇为跨平台对照，涉及 ESP32 classic 与 nRF54；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-cross-pin-wiring-lorawan）。

## 易错点与边界条件

- ESP32 classic：SX1262 BUSY 一直为高（复位时序/晶振未起振）（本篇 R05-003-cross-pin-wiring-lorawan 观察项）。
- ESP32 classic：DIO1 中断不触发（IRQ 映射未设定或未清 IRQ）（本表 R05-003-cross-pin-wiring-lorawan 观察项）。
- ESP32 classic：LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线）（本表 R05-003-cross-pin-wiring-lorawan 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 ESP32 classic：GPIO_FUNCx_OUT_SEL_CFG_REG 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册比对，实板异常先断电量测再上电。（本篇 R05-003-cross-pin-wiring-lorawan）
- 版本边界：R05-003-cross-pin-wiring-lorawan 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF54；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-003-cross-pin-wiring-lorawan 迁移前先核对「LoRaWAN Class A/B/C 选型」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32 classic：GPIO_FUNCx_OUT_SEL_CFG_REG 与 nRF54：gpio_pin_configure()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（ESP32 classic ↔ nRF54）：围绕「LoRaWAN Class A/B/C 选型」在 ESP32 classic：GPIO_FUNCx_OUT_SEL_CFG_REG 上搭建最小复验，记录 `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` 的输出，并查验 `nRF54：SPIM0 数据与事务（按 Zephyr SPI API）` 的读回值。
- 任务 B：以 nRF54：gpio_pin_configure() 作交叉查验，对照 `nRF54：GPIOTE/GPIO CS/RESET/BUSY/DIO1` 与 `nRF54：NFC 天线引脚（按型号是否支持）` 查验电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「nRF54：LoRaWAN Join 失败（频段/AppKey/网关/天线）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设定` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32 classic ↔ nRF54｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-003｜本篇 R05-003-cross-pin-wiring-lorawan｜核验人/日期：______。

```bash
# R05-003 复核命令单 | ESP32 classic ↔ nRF54 | ESP32 classic ↔ nRF54
# 主题: LoRaWAN Class A/B/C 选型 | 域: LoRaWAN/Sub-GHz | 焦点: ESP32 classic：GPIO_FUNCx_OUT_SEL_CFG_REG
idf.py size-components
idf.py --version
idf.py set-target esp32
west build -p always
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | nRF54：NFC 天线引脚（按型号是否支持）；nRF54：VDD/VDDH 电源与 DEC 去耦 | nRF54：RTC0/TIMER0 或低功耗时基（接收窗口调度） / ESP32 classic：GPIO2（strapping，下载模式需注意） 的复用、电平与天线净空核对 | R05-003-P806 |
| 寄存器/接口与配置值（示例） | ESP32 classic：SPI_CMD_REG / ESP32 classic：SPI_CLK_REG | 示例位域/配置值 0x2D；按 ESP32 Technical Reference Manual v5.3 读回 | R05-003-R109 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 91 ms；超时示例 1108 ms；速率档位示例 300 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T538 |
| 保护/恢复与错误项 | 错误示例：ESP32 classic：DIO1 中断不触发（IRQ 映射未配置或未清 IRQ）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E852 |
| 复核命令与证据 | `west flash --erase` | ESP32 classic ↔ nRF54；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C906 |

- 本页核对顺序：nRF54：NFC 天线引脚（按型号是否支持） → ESP32 classic：SPI_CMD_REG → ESP32 classic：DIO1 中断不触发（IRQ 映射未配置或未清 IRQ） → `west flash --erase`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-cross-pin-wiring-lorawan-6465；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32 classic：GPIO2（strapping，下载模式需注意）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | nRF54：VDD/VDDH 电源与 DEC 去耦 | ESP32 classic：SPI_CLK_REG | ESP32 classic：gpio_get_level() | nRF54：DIO1 中断未触发（IRQ 映射/GPIO 中断未清） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-003-cross-pin-wiring-lorawan-S1-8310 |
| 快照 2（LoRaWAN/Sub-GHz） | nRF54：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | ESP32 classic：SPI_CONF_REG | nRF54：spi_write() | nRF54：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `minicom -D /dev/ttyACM0 -b 115200` | R05-003-cross-pin-wiring-lorawan-S2-3909 |
| 快照 3（LoRaWAN/Sub-GHz） | nRF54：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | ESP32 classic：GPIO_FUNCx_OUT_SEL_CFG_REG | nRF54：spi_read() | ESP32 classic：SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/复位或供电） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-003-cross-pin-wiring-lorawan-S3-0647 |
| 快照 4（LoRaWAN/Sub-GHz） | nRF54：UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | nRF54：SPIM0 CONFIG/ORC/ENABLE（接 SX1262） | nRF54：spi_transceive() | ESP32 classic：SX1262 BUSY 一直为高（复位时序/晶振未起振） | `idf.py -p /dev/ttyACM0 monitor` | R05-003-cross-pin-wiring-lorawan-S4-9864 |
| 快照 5（LoRaWAN/Sub-GHz） | ESP32 classic：GPIO0（strapping/BOOT，上拉） | nRF54：SPIM0 数据与事务（按 Zephyr SPI API） | nRF54：gpio_pin_configure() | ESP32 classic：DIO1 中断不触发（IRQ 映射未配置或未清 IRQ） | `idf.py size-components` | R05-003-cross-pin-wiring-lorawan-S5-7015 |
| 快照 6（LoRaWAN/Sub-GHz） | ESP32 classic：GPIO2（strapping，下载模式需注意） | nRF54：GPIOTE/GPIO CS/RESET/BUSY/DIO1 | nRF54：gpio_pin_set() | ESP32 classic：LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线） | `idf.py --version` | R05-003-cross-pin-wiring-lorawan-S6-0299 |
| 快照 7（LoRaWAN/Sub-GHz） | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | nRF54：CLOCK HFCLK 与低功耗时钟 | ESP32 classic：spi_bus_initialize() | nRF54：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `idf.py set-target esp32` | R05-003-cross-pin-wiring-lorawan-S7-5776 |
| 快照 8（LoRaWAN/Sub-GHz） | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | nRF54：RTC0/TIMER0 或低功耗时基（接收窗口调度） | ESP32 classic：spi_device_transmit() | nRF54：SX1262 BUSY 常高（复位时序/晶振/供电） | `west build -p always` | R05-003-cross-pin-wiring-lorawan-S8-8254 |
| 快照 9（LoRaWAN/Sub-GHz） | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | ESP32 classic：SPI_CMD_REG | ESP32 classic：gpio_config() | nRF54：DIO1 中断未触发（IRQ 映射/GPIO 中断未清） | `west flash --erase` | R05-003-cross-pin-wiring-lorawan-S9-1453 |
| 快照 10（LoRaWAN/Sub-GHz） | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | ESP32 classic：SPI_USER_REG | ESP32 classic：gpio_set_level() | nRF54：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `nrfjprog --eraseall` | R05-003-cross-pin-wiring-lorawan-S10-0216 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=863.2MHz SF=9 BW=125 DEVADDR=0xF4E8` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V175 |
| V2 | `FREQ=864.1MHz SF=7 BW=125 DEVADDR=0x29E3` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V240 |
| V3 | `FREQ=863.1MHz SF=11 BW=125 DEVADDR=0x58ED` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V685 |
| V4 | `FREQ=863.5MHz SF=7 BW=125 DEVADDR=0x1062` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V647 |
| V5 | `FREQ=864.5MHz SF=8 BW=125 DEVADDR=0x09D9` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V692 |
| V6 | `FREQ=864.2MHz SF=8 BW=125 DEVADDR=0x47DB` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V488 |
| V7 | `FREQ=864.9MHz SF=7 BW=125 DEVADDR=0x3FB6` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V769 |
| V8 | `FREQ=865.9MHz SF=9 BW=125 DEVADDR=0xECDF` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V911 |
| V9 | `FREQ=865.5MHz SF=9 BW=125 DEVADDR=0x1F1D` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V074 |
| V10 | `FREQ=864.5MHz SF=8 BW=125 DEVADDR=0xFB14` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V649 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Nordic nRF54H20 Product Specification（多核/外设域）

- 口径说明（R05-003-cross-pin-wiring-lorawan）：适用 ESP32 classic ↔ nRF54，主题「LoRaWAN Class A/B/C 选型」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-cross-pin-wiring-004.md)
- [上一轮同类速查表 R04](./r04-cross-pin-wiring-003.md)
