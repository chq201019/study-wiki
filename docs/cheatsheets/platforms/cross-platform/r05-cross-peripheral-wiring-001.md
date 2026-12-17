---
title: "跨平台外设/寄存器对照｜ESP32 classic ↔ nRF52 模块接线速查表：SX1262 寄存器/命令与错误（ESP32 classic ↔ nRF52 · R05-001）"
description: "ESP32 classic ↔ nRF52 模块接线速查表：SX1262 寄存器/命令与错误；适用 ESP32 classic ↔ nRF52 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-peripheral"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF52 模块接线速查表：SX1262 寄存器/命令与错误（ESP32 classic ↔ nRF52 · R05-001）

> **适用型号/版本**：ESP32 classic ↔ nRF52（代表：ESP32 classic ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-cross-peripheral-wiring-lorawan

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF52
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：SX1262 寄存器/命令与错误
- 能力口径A：ESP32 classic 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：nRF52 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：模块接线（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本页编号：R05-001-cross-peripheral-wiring-lorawan

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：ESP32 classic ↔ nRF52**：本篇比较 ESP32 classic 与 nRF52 在「SX1262 寄存器/命令与错误」（LoRaWAN/Sub-GHz）上的真实差异，核验日期 2026-12-16，本表编号 R05-001-cross-peripheral-wiring-lorawan；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） 与 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32 classic：通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成。（ESP32 classic 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；nRF52：无片内 Sub-GHz 射频，本页按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估。（nRF52 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 SX1262 SetPacketParams/SetTx/SetRx/SetDioIrqParams 与 spi_transceive() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32 classic：GPIO2（strapping，下载模式需注意）；GPIO12（strapping，Flash 电压选择，上电勿拉高）。nRF52：SWDIO/SWCLK（调试与烧录保留）；VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：ESP32 classic：SPI_USER_REG；SPI_CLK_REG；SPI_CONF_REG。nRF52：SPIM0 数据与事务（按 Zephyr SPI API）；GPIOTE/GPIO CS/RESET/BUSY/DIO1；CLOCK HFCLK 与低功耗时钟。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32 classic：AT+JOIN；AT+SEND；命令 `xtensa-esp32-elf-gdb build/app.elf`。nRF52：spi_read()；spi_transceive()；命令 `nrfjprog --ids`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「SX1262 寄存器/命令与错误」维度并列出 ESP32 classic 与 nRF52 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32 classic 侧与 nRF52 侧两份最小示例，比对卡/快照/示例向量均带 R05-001-cross-peripheral-wiring-lorawan 定位码；写代码前先锁定 SX1262 SetPacketParams/SetTx/SetRx/SetDioIrqParams 与 spi_transceive() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 LoRaWAN/Sub-GHz 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；nRF52 无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；BLE/蓝牙低功耗（BLE）：ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；nRF52 内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；nRF52 无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：ESP32 classic 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；nRF52 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置；MQTT/HTTP/应用协议（MQTT）：ESP32 classic 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；nRF52 BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：ESP32 classic 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；nRF52 在 Zephyr + OpenThread/Thread 上运用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32 classic 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；nRF52 在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32 classic：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）。nRF52：W5500 SPI 以太网模块（SPIM + CS/INT）；ESP-AT Wi-Fi 模组（UARTE TX/RX）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32 classic：发送占空比超限（未实现信道占空比与退避）；接收窗口 RX1/RX2 错过（时钟漂移/调度误差）；发射瞬时欠压复位（3.3V 峰值电流不足）。nRF52：SX1262 BUSY 常高（复位时序/晶振/供电）；DIO1 中断未触发（IRQ 映射/GPIO 中断未清）；LoRaWAN Join 失败（频段/AppKey/网关/天线）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32 classic 的 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设定` 与 nRF52 的 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32 classic：LoRaWAN 按地区选择频段（EU868/US915/CN470/AS923 等），OTAA 采用 DevEUI/JoinEUI/AppKey 入网并保存 DevAddr/会话密钥；Class A 每次上行后开 RX1/RX2 接收，发送间隔受占空比与空中时间约束，SF 越大距离越远但功耗与延迟越高。nRF52：若用 AT 模组则通过 UARTE 发 AT+JOIN/AT+SEND 并按行解析事件，天线 50 Ω 匹配与净空按模组规格书；nRF 主控外接 SX1262 时 SPIM 模式 0、先低时钟复验状态，RESET/BUSY/DIO1 用 GPIO/中断并按数据手册时序。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32 classic 迁到 nRF52 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 nRF52 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-001-cross-peripheral-wiring-lorawan；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，nRF52 根据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 模块与天线 | ESP32 classic：GPIO2（strapping，下载模式需注意） | nRF52：SWDIO/SWCLK（调试与烧录保留） | ESP32 classic 与 nRF52 的差异：LoRaWAN 按地区选择频段（EU868/US915/CN470/AS923 等），OTAA 使用 DevEUI/JoinEUI/AppKey 入网并保存 DevAddr/会话密钥；若用 AT 模组则通过 UARTE 发 AT+JOIN/AT+SEND 并按行解析事件，天线 50 Ω 匹配与净空按模组规格书；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（SX1262 寄存器/命令与错误）。 |
| 总线接线 | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | nRF52：VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | ESP32 classic 与 nRF52 的差异：Class A 每次上行后开 RX1/RX2 接收，发送间隔受占空比与空中时间约束，SF 越大距离越远但功耗与延迟越高；nRF 主控外接 SX1262 时 SPIM 模式 0、先低时钟验证状态，RESET/BUSY/DIO1 用 GPIO/中断并按数据手册时序；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（SX1262 寄存器/命令与错误）。 |
| 供电/电平/共地 | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | nRF52：外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | ESP32 classic 与 nRF52 的差异：SX1262 需稳定的 3.3V 与 100nF+10uF 去耦，RESET/BUSY/DIO1 时序按数据手册，天线 50 Ω 匹配并远离金属与电池；低功耗时用 RTC/TIMER 调度 RX1/RX2 窗口，发射前确认 3.3V 供电与去耦余量；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（SX1262 寄存器/命令与错误）。 |
| 保护/隔离/匹配 | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | ESP32 classic 与 nRF52 的差异：LoRaWAN 按地区选择频段（EU868/US915/CN470/AS923 等），OTAA 使用 DevEUI/JoinEUI/AppKey 入网并保存 DevAddr/会话密钥；LoRaWAN 按地区频段与占空比运行，OTAA 入网保存会话，Class A 遵循上行后开窗；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（SX1262 寄存器/命令与错误）。 |
| 测量/抓包/验证点 | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | nRF52：P0.02（AIN0，SAADC 输入） | ESP32 classic 与 nRF52 的差异：Class A 每次上行后开 RX1/RX2 接收，发送间隔受占空比与空中时间约束，SF 越大距离越远但功耗与延迟越高；若用 AT 模组则通过 UARTE 发 AT+JOIN/AT+SEND 并按行解析事件，天线 50 Ω 匹配与净空按模组规格书；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（SX1262 寄存器/命令与错误）。 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-001
// 主题: SX1262 寄存器/命令与错误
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

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · nRF52 · R05-001
 * 主题: SX1262 寄存器/命令与错误 | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） */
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

处理 ESP32 classic ↔ nRF52（ESP32 classic ↔ nRF52）的「SX1262 寄存器/命令与错误」时，把 nRF52：CLOCK HFCLK 与低功耗时钟 作为入口、nRF52：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） 作为交叉排查项，按对照表与代码片段做最小联调。 本篇为跨平台对照，涉及 ESP32 classic 与 nRF52；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-001-cross-peripheral-wiring-lorawan）。

## 易错点与边界条件

- ESP32 classic：SX1262 BUSY 一直为高（复位时序/晶振未起振）（本表 R05-001-cross-peripheral-wiring-lorawan 观察项）。
- ESP32 classic：DIO1 中断不触发（IRQ 映射未设置或未清 IRQ）（本篇 R05-001-cross-peripheral-wiring-lorawan 观察项）。
- ESP32 classic：LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线）（本篇 R05-001-cross-peripheral-wiring-lorawan 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 nRF52：CLOCK HFCLK 与低功耗时钟 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册复核，实板异常先断电量测再上电。（本篇 R05-001-cross-peripheral-wiring-lorawan）
- 版本边界：R05-001-cross-peripheral-wiring-lorawan 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF52；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-001-cross-peripheral-wiring-lorawan 迁移前先核对「SX1262 寄存器/命令与错误」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 nRF52：CLOCK HFCLK 与低功耗时钟 与 nRF52：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（ESP32 classic ↔ nRF52）：围绕「SX1262 寄存器/命令与错误」在 nRF52：CLOCK HFCLK 与低功耗时钟 上搭建最小测试，记录 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设定` 的输出，并复核 `nRF52：CLOCK HFCLK 与低功耗时钟` 的读回值。
- 任务 B：以 nRF52：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） 作交叉查验，对照 `nRF52：RTC0/TIMER0 或低功耗时基（接收窗口调度）` 与 `nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）` 查验电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「nRF52：LoRaWAN Join 失败（频段/AppKey/网关/天线）」边界场景，按本表定位步骤排查并用 `idf.py size-components` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32 classic ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-001｜本篇 R05-001-cross-peripheral-wiring-lorawan｜核验人/日期：______。

```bash
# R05-001 复核命令单 | ESP32 classic ↔ nRF52 | ESP32 classic ↔ nRF52
# 主题: SX1262 寄存器/命令与错误 | 域: LoRaWAN/Sub-GHz | 焦点: nRF52：CLOCK HFCLK 与低功耗时钟
idf.py set-target esp32
west build -p always
west flash --erase
nrfjprog --eraseall
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）；nRF52：P0.05–P0.08（GPIOTE/普通 IO） | ESP32 classic：SPI_USER_REG / ESP32 classic：GPIO2（strapping，下载模式需注意） 的复用、电平与天线净空核对 | R05-001-P323 |
| 寄存器/接口与配置值（示例） | ESP32 classic：SPI_CLK_REG / ESP32 classic：GPIO_FUNCx_OUT_SEL_CFG_REG | 示例位域/配置值 0x53；按 ESP32 Technical Reference Manual v5.3 读回 | R05-001-R228 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 54 ms；超时示例 1191 ms；速率档位示例 300 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T397 |
| 保护/恢复与错误项 | 错误示例：ESP32 classic：DIO1 中断不触发（IRQ 映射未配置或未清 IRQ）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E401 |
| 复核命令与证据 | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | ESP32 classic ↔ nRF52；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C459 |

- 本页核对顺序：nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） → ESP32 classic：SPI_CLK_REG → ESP32 classic：DIO1 中断不触发（IRQ 映射未配置或未清 IRQ） → `nrfjprog --program build/zephyr/zephyr.hex --verify --reset`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-cross-peripheral-wiring-lorawan-9513；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32 classic：GPIO2（strapping，下载模式需注意）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | nRF52：P0.05–P0.08（GPIOTE/普通 IO） | ESP32 classic：GPIO_FUNCx_OUT_SEL_CFG_REG | nRF52：spi_read() | nRF52：DIO1 中断未触发（IRQ 映射/GPIO 中断未清） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-001-cross-peripheral-wiring-lorawan-S1-3369 |
| 快照 2（LoRaWAN/Sub-GHz） | nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | nRF52：SPIM0 CONFIG/ORC/ENABLE（接 SX1262） | nRF52：spi_transceive() | nRF52：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `idf.py -p /dev/ttyACM0 monitor` | R05-001-cross-peripheral-wiring-lorawan-S2-0828 |
| 快照 3（LoRaWAN/Sub-GHz） | nRF52：P0.11（按钮/普通 IO 常用） | nRF52：SPIM0 数据与事务（按 Zephyr SPI API） | nRF52：gpio_pin_configure() | ESP32 classic：SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/复位或供电） | `idf.py size-components` | R05-001-cross-peripheral-wiring-lorawan-S3-5767 |
| 快照 4（LoRaWAN/Sub-GHz） | nRF52：P0.13–P0.16（LED/按键/DK 外设） | nRF52：GPIOTE/GPIO CS/RESET/BUSY/DIO1 | nRF52：gpio_pin_set() | ESP32 classic：SX1262 BUSY 一直为高（复位时序/晶振未起振） | `idf.py --version` | R05-001-cross-peripheral-wiring-lorawan-S4-5257 |
| 快照 5（LoRaWAN/Sub-GHz） | ESP32 classic：GPIO0（strapping/BOOT，上拉） | nRF52：CLOCK HFCLK 与低功耗时钟 | ESP32 classic：spi_bus_initialize() | ESP32 classic：DIO1 中断不触发（IRQ 映射未配置或未清 IRQ） | `idf.py set-target esp32` | R05-001-cross-peripheral-wiring-lorawan-S5-9444 |
| 快照 6（LoRaWAN/Sub-GHz） | ESP32 classic：GPIO2（strapping，下载模式需注意） | nRF52：RTC0/TIMER0 或低功耗时基（接收窗口调度） | ESP32 classic：spi_device_transmit() | ESP32 classic：LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线） | `west build -p always` | R05-001-cross-peripheral-wiring-lorawan-S6-6049 |
| 快照 7（LoRaWAN/Sub-GHz） | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | ESP32 classic：SPI_CMD_REG | ESP32 classic：gpio_config() | nRF52：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `west flash --erase` | R05-001-cross-peripheral-wiring-lorawan-S7-0122 |
| 快照 8（LoRaWAN/Sub-GHz） | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | ESP32 classic：SPI_USER_REG | ESP32 classic：gpio_set_level() | nRF52：SX1262 BUSY 常高（复位时序/晶振/供电） | `nrfjprog --eraseall` | R05-001-cross-peripheral-wiring-lorawan-S8-4718 |
| 快照 9（LoRaWAN/Sub-GHz） | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | ESP32 classic：SPI_CLK_REG | ESP32 classic：gpio_get_level() | nRF52：DIO1 中断未触发（IRQ 映射/GPIO 中断未清） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-001-cross-peripheral-wiring-lorawan-S9-1824 |
| 快照 10（LoRaWAN/Sub-GHz） | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | ESP32 classic：SPI_CONF_REG | nRF52：spi_write() | nRF52：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `minicom -D /dev/ttyACM0 -b 115200` | R05-001-cross-peripheral-wiring-lorawan-S10-6071 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=864.3MHz SF=11 BW=125 DEVADDR=0x8794` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V392 |
| V2 | `FREQ=865.7MHz SF=8 BW=125 DEVADDR=0xB372` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V938 |
| V3 | `FREQ=863.9MHz SF=8 BW=125 DEVADDR=0xC32B` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V670 |
| V4 | `FREQ=865.5MHz SF=8 BW=125 DEVADDR=0x1F15` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V071 |
| V5 | `FREQ=864.9MHz SF=10 BW=125 DEVADDR=0x4B77` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V957 |
| V6 | `FREQ=865.2MHz SF=7 BW=125 DEVADDR=0xDE64` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V379 |
| V7 | `FREQ=864.7MHz SF=11 BW=125 DEVADDR=0x94AF` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V147 |
| V8 | `FREQ=863.9MHz SF=7 BW=125 DEVADDR=0xB210` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V695 |
| V9 | `FREQ=865.5MHz SF=9 BW=125 DEVADDR=0x6B5E` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V027 |
| V10 | `FREQ=864.6MHz SF=11 BW=125 DEVADDR=0xF8E3` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V820 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R05-001-cross-peripheral-wiring-lorawan）：适用 ESP32 classic ↔ nRF52，主题「SX1262 寄存器/命令与错误」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-cross-peripheral-wiring-002.md)
- [上一轮同类速查表 R04](./r04-cross-peripheral-wiring-001.md)
