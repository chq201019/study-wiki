---
title: "跨平台引脚复用与电气｜ESP32 classic ↔ nRF52 模块接线速查表：W5500 Socket 寄存器与中断（ESP32 classic ↔ nRF52 · R05-001）"
description: "ESP32 classic ↔ nRF52 模块接线速查表：W5500 Socket 寄存器与中断；适用 ESP32 classic ↔ nRF52 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-pin"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-pin"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ nRF52 / ESP32 classic ↔ nRF52 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
---

# 跨平台引脚复用与电气｜ESP32 classic ↔ nRF52 模块接线速查表：W5500 Socket 寄存器与中断（ESP32 classic ↔ nRF52 · R05-001）

> **适用型号/版本**：ESP32 classic ↔ nRF52（代表：ESP32 classic ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-cross-pin-wiring-ethernet

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF52
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：W5500 Socket 寄存器与中断
- 能力口径A：ESP32 classic 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：nRF52 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：模块接线（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本页编号：R05-001-cross-pin-wiring-ethernet

## 12 个核心要点

1. **跨平台对照范围｜跨平台引脚复用与电气：ESP32 classic ↔ nRF52**：本篇比较 ESP32 classic 与 nRF52 在「W5500 Socket 寄存器与中断」（以太网/LwIP）上的真实差异，核验日期 2026-12-16，本篇编号 R05-001-cross-pin-wiring-ethernet；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） 与 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32 classic：通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电。（ESP32 classic 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；nRF52：无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP。（nRF52 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 SPI2/SPI3 SCK/MOSI/MISO（W5500，按板级分配，以免 Flash/PSRAM 引脚） 与 SPI 模式/位序不匹配导致读写错位 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32 classic：GPIO34（仅输入 ADC1_CH6）；GPIO35（仅输入 ADC1_CH7）。nRF52：P0.17–P0.20（P0.18 RESET 复用）；P0.22–P0.27（SPI/I2C/TWIM 常用）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：ESP32 classic：W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR；W5500 SIPR/RTR/RCR（源 MAC/重试/退避）；W5500 Sn_TX_FSR/Sn_RX_RSR（Socket 缓冲）。nRF52：RCC 无（nRF 时钟由 CLOCK 外设管理）；W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR；W5500 SIPR/RTR/RCR。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32 classic：esp_eth_transmit()；esp_eth_receive()；命令 `esptool.py --chip esp32 read_mac`。nRF52：spi_transceive()；spi_release()；命令 `west build -b nrf52840dk/nrf52840 -p`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「W5500 Socket 寄存器与中断」维度并且列出 ESP32 classic 与 nRF52 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32 classic 侧与 nRF52 侧两份最小示例，比对卡/快照/示例向量均带 R05-001-cross-pin-wiring-ethernet 定位码；设置前核对 SPI2/SPI3 SCK/MOSI/MISO（W5500，按板级分配，以免 Flash/PSRAM 引脚） 与 SPI 模式/位序不匹配导致读写错位 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 以太网/LwIP 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；nRF52 无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；BLE/蓝牙低功耗（BLE）：ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；nRF52 内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；Thread/Zigbee/802.15.4（Thread）：ESP32 classic 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；nRF52 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；nRF52 无片内 Sub-GHz 射频，本页按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：ESP32 classic 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；nRF52 BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：ESP32 classic 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；nRF52 在 Zephyr + OpenThread/Thread 上运用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32 classic 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；nRF52 在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32 classic：SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）。nRF52：ESP-AT Wi-Fi 模组（UARTE TX/RX）；SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32 classic：esp_eth_driver_install 失败（SPI 设备未注册或内存不足）；W5500 读版本寄存器为 0x00/0xFF（MISO/CS/SCK 或供电错误）；PHY Link Down（网线/变压器/自协商）。nRF52：INT 中断未清导致反复触发；TCP 连接超时（ARP/路由/对端）；GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32 classic 的 `openocd -f board/esp32-wrover-kit-3.3v.cfg` 与 nRF52 的 `west flash --runner nrfjprog` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32 classic：ESP32 家族本页统一按外接 W5500 SPI 以太网方案，以免把未在相应型号手册核实的片内 EMAC 当作通用能力；W5500 SPI 时钟先以 10–20 MHz 测试再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分。nRF52：3.3V 供电加 100nF+10uF 去耦，SPI 走线短并与射频天线保持距离；nRF 主控通过 SPIM 外接 W5500 时，SPI 模式 0、先低时钟测试版本寄存器，CS 独立控制且 INT/RST 独立 GPIO。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32 classic 迁到 nRF52 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 nRF52 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-001-cross-pin-wiring-ethernet；ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 模块与天线 | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | nRF52：P0.17–P0.20（P0.18 RESET 复用） | ESP32 classic 与 nRF52 的差异：ESP32 家族本表统一按外接 W5500 SPI 以太网方案，避免把未在对应型号手册核实的片内 EMAC 当作通用能力；3.3V 供电加 100nF+10uF 去耦，SPI 走线短并与射频天线保持距离；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（W5500 Socket 寄存器与中断）。 |
| 总线接线 | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用） | ESP32 classic 与 nRF52 的差异：W5500 SPI 时钟先以 10–20 MHz 验证再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分；nRF 主控通过 SPIM 外接 W5500 时，SPI 模式 0、先低时钟验证版本寄存器，CS 独立控制且 INT/RST 独立 GPIO；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（W5500 Socket 寄存器与中断）。 |
| 供电/电平/共地 | ESP32 classic：GPIO39（仅输入 ADC1_CH3/VN） | nRF52：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | ESP32 classic 与 nRF52 的差异：LwIP netif 由 esp_eth 创建，MAC 地址用 efuse 或模块出厂 MAC，DHCP 与静态 IP 二选一，吞吐测试需同时观察 SPI 错误与丢包；Zephyr 中用设备树配置 spim 节点、gpio 中断与 k_sem 通知任务，避免在 ISR 中做 SPI 事务；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（W5500 Socket 寄存器与中断）。 |
| 保护/隔离/匹配 | ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） | nRF52：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | ESP32 classic 与 nRF52 的差异：ESP32 家族本表统一按外接 W5500 SPI 以太网方案，避免把未在对应型号手册核实的片内 EMAC 当作通用能力；W5500 侧确认 PHY Link 与网络参数后再开 Socket，清 Sn_IR 标志；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（W5500 Socket 寄存器与中断）。 |
| 测量/抓包/验证点 | ESP32 classic：SPI2/SPI3 SCK/MOSI/MISO（W5500，按板级分配，避免 Flash/PSRAM 引脚） | nRF52：UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | ESP32 classic 与 nRF52 的差异：W5500 SPI 时钟先以 10–20 MHz 验证再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分；3.3V 供电加 100nF+10uF 去耦，SPI 走线短并与射频天线保持距离；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（W5500 Socket 寄存器与中断）。 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-001
// 主题: W5500 Socket 寄存器与中断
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

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · nRF52 · R05-001
 * 主题: W5500 Socket 寄存器与中断 | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） */
#include <zephyr/kernel.h>
#include <zephyr/device.h>
#include <zephyr/drivers/spi.h>
#include <zephyr/drivers/gpio.h>
void r05_w5500_probe(const struct device *spi, const struct spi_config *cfg) {
    uint8_t tx[3] = {0x00, 0x00, 0x00};
    struct spi_buf buf = { .buf = tx, .len = sizeof(tx) };
    struct spi_buf_set tx_set = { .buffers = &buf, .count = 1 };
    spi_write(spi, cfg, &tx_set);
    // CS/INT/RST 独立 GPIO，SPI 模式 0 先读 VERSIONR；Socket/中断见 SPIM0 CONFIG/ORC/ENABLE（接 W5500）
}
```

## 使用与核验建议

阅读本表后可按 ESP32 classic ↔ nRF52 的「W5500 Socket 寄存器与中断」排查清单查验 nRF52：P0.02（AIN0，SAADC 输入） 与 ESP32 classic：esp_eth_driver_install 失败（SPI 设备未注册或内存不足），防止把其他系列或旧版 SDK 的射频/协议设定套用到本表对象。 本页为跨平台对照，涉及 ESP32 classic 与 nRF52；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-001-cross-pin-wiring-ethernet）。

## 易错点与边界条件

- nRF52：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）（本表 R05-001-cross-pin-wiring-ethernet 观察项）。
- nRF52：SPI 模式/位序不匹配导致读写错位（本表 R05-001-cross-pin-wiring-ethernet 观察项）。
- nRF52：W5500 复位未完成/PHY Link Down（本表 R05-001-cross-pin-wiring-ethernet 观察项）。
- 电气与射频边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「W5500 Socket 寄存器与中断」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-001-cross-pin-wiring-ethernet）
- 版本边界：R05-001-cross-pin-wiring-ethernet 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF52；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-001-cross-pin-wiring-ethernet 迁移前先核对「W5500 Socket 寄存器与中断」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 nRF52：P0.02（AIN0，SAADC 输入） 与 ESP32 classic：esp_eth_driver_install 失败（SPI 设备未注册或内存不足）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（ESP32 classic ↔ nRF52）：围绕「W5500 Socket 寄存器与中断」在 nRF52：P0.02（AIN0，SAADC 输入） 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 monitor` 的输出，并复核 `nRF52：RCC 无（nRF 时钟由 CLOCK 外设管理）` 的读回值。
- 任务 B：以 ESP32 classic：esp_eth_driver_install 失败（SPI 设备未注册或内存不足） 作交叉查验，对照 `ESP32 classic：SPI_CMD_REG` 与 `nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）` 查验电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「ESP32 classic：W5500 读版本寄存器为 0x00/0xFF（MISO/CS/SCK 或供电错误）」边界场景，按本表定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32 classic ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：以太网/LwIP（交叉八类）｜R05-001｜本篇 R05-001-cross-pin-wiring-ethernet｜核验人/日期：______。

```bash
# R05-001 复核命令单 | ESP32 classic ↔ nRF52 | ESP32 classic ↔ nRF52
# 主题: W5500 Socket 寄存器与中断 | 域: 以太网/LwIP | 焦点: nRF52：P0.02（AIN0，SAADC 输入）
west build -p always
west flash --erase
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --verify --reset
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）；nRF52：P0.13–P0.16（LED/按键/DK 外设） | ESP32 classic：SPI_CLK_REG / ESP32 classic：GPIO34（仅输入 ADC1_CH6） 的复用、电平与天线净空核对 | R05-001-P421 |
| 寄存器/接口与配置值（示例） | ESP32 classic：SPI_CONF_REG / nRF52：SPIM0 CONFIG/ORC/ENABLE（接 W5500） | 示例位域/配置值 0x21；按 ESP32 Technical Reference Manual v5.3 读回 | R05-001-R204 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 76 ms；超时示例 1212 ms；速率档位示例 1600 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T273 |
| 保护/恢复与错误项 | 错误示例：nRF52：SPI 模式/位序不匹配导致读写错位；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E244 |
| 复核命令与证据 | `minicom -D /dev/ttyACM0 -b 115200` | ESP32 classic ↔ nRF52；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C206 |

- 本页核对顺序：nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） → ESP32 classic：SPI_CONF_REG → nRF52：SPI 模式/位序不匹配导致读写错位 → `minicom -D /dev/ttyACM0 -b 115200`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-cross-pin-wiring-ethernet-2153；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32 classic：GPIO34（仅输入 ADC1_CH6）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | nRF52：P0.13–P0.16（LED/按键/DK 外设） | nRF52：SPIM0 CONFIG/ORC/ENABLE（接 W5500） | nRF52：spi_transceive() | ESP32 classic：esp_eth_driver_install 失败（SPI 设备未注册或内存不足） | `idf.py -p /dev/ttyACM0 monitor` | R05-001-cross-pin-wiring-ethernet-S1-1425 |
| 快照 2（以太网/LwIP） | ESP32 classic：GPIO0（strapping/BOOT，上拉） | nRF52：SPIM0 数据寄存器与事务（按 Zephyr SPI API） | nRF52：spi_release() | ESP32 classic：W5500 读版本寄存器为 0x00/0xFF（MISO/CS/SCK 或供电错误） | `idf.py size-components` | R05-001-cross-pin-wiring-ethernet-S2-3909 |
| 快照 3（以太网/LwIP） | ESP32 classic：GPIO2（strapping，下载模式需注意） | nRF52：GPIO CS/INT/RST 配置与中断（GPIOTE/GPIO 驱动） | nRF52：gpio_pin_configure() | ESP32 classic：PHY Link Down（网线/变压器/自协商） | `idf.py --version` | R05-001-cross-pin-wiring-ethernet-S3-0918 |
| 快照 4（以太网/LwIP） | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | nRF52：CLOCK HFCLK 与 SPIM 时钟源 | ESP32 classic：spi_bus_initialize() | nRF52：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `idf.py set-target esp32` | R05-001-cross-pin-wiring-ethernet-S4-1645 |
| 快照 5（以太网/LwIP） | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | nRF52：RCC 无（nRF 时钟由 CLOCK 外设管理） | ESP32 classic：spi_bus_add_device() | nRF52：SPI 模式/位序不匹配导致读写错位 | `west build -p always` | R05-001-cross-pin-wiring-ethernet-S5-5282 |
| 快照 6（以太网/LwIP） | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | ESP32 classic：SPI_CMD_REG | ESP32 classic：esp_netif_init() | nRF52：W5500 复位未完成/PHY Link Down | `west flash --erase` | R05-001-cross-pin-wiring-ethernet-S6-5394 |
| 快照 7（以太网/LwIP） | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | ESP32 classic：SPI_USER_REG | ESP32 classic：esp_netif_create_default_eth() | nRF52：Socket 打开失败（Sn_CR 未清/端口占用） | `nrfjprog --eraseall` | R05-001-cross-pin-wiring-ethernet-S7-3671 |
| 快照 8（以太网/LwIP） | nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | ESP32 classic：SPI_CLK_REG | ESP32 classic：esp_eth_mac_new_w5500() | ESP32 classic：ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 配置错） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-001-cross-pin-wiring-ethernet-S8-2020 |
| 快照 9（以太网/LwIP） | nRF52：P0.02（AIN0，SAADC 输入） | ESP32 classic：SPI_CONF_REG | nRF52：spi_write() | ESP32 classic：esp_eth_driver_install 失败（SPI 设备未注册或内存不足） | `minicom -D /dev/ttyACM0 -b 115200` | R05-001-cross-pin-wiring-ethernet-S9-2397 |
| 快照 10（以太网/LwIP） | nRF52：P0.05–P0.08（GPIOTE/普通 IO） | ESP32 classic：DMA_IN_CONF_REG | nRF52：spi_read() | ESP32 classic：W5500 读版本寄存器为 0x00/0xFF（MISO/CS/SCK 或供电错误） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-001-cross-pin-wiring-ethernet-S10-6633 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:D8:6D IP=192.168.10.122 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V974 |
| V2 | `MAC=02:00:00:00:02:6E IP=192.168.10.48 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V225 |
| V3 | `MAC=02:00:00:00:1F:D4 IP=192.168.10.189 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V080 |
| V4 | `MAC=02:00:00:00:7C:F2 IP=192.168.10.205 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V492 |
| V5 | `MAC=02:00:00:00:30:FC IP=192.168.10.53 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V036 |
| V6 | `MAC=02:00:00:00:8B:DC IP=192.168.10.178 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V861 |
| V7 | `MAC=02:00:00:00:4A:69 IP=192.168.10.120 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V446 |
| V8 | `MAC=02:00:00:00:84:59 IP=192.168.10.19 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V626 |
| V9 | `MAC=02:00:00:00:56:30 IP=192.168.10.123 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V899 |
| V10 | `MAC=02:00:00:00:FE:D2 IP=192.168.10.77 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V655 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R05-001-cross-pin-wiring-ethernet）：适用 ESP32 classic ↔ nRF52，主题「W5500 Socket 寄存器与中断」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-cross-pin-wiring-002.md)
- [上一轮同类速查表 R04](./r04-cross-pin-wiring-001.md)
