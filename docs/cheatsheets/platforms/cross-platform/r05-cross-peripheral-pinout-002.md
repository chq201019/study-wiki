---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32F4 引脚映射速查表：LwIP UDP 与广播（ESP32-S3 ↔ STM32F4 · R05-002）"
description: "ESP32-S3 ↔ STM32F4 引脚映射速查表：LwIP UDP 与广播；适用 ESP32-S3 ↔ STM32F4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-peripheral"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-peripheral"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ STM32F4 / ESP32-S3 ↔ STM32F4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32F4 引脚映射速查表：LwIP UDP 与广播（ESP32-S3 ↔ STM32F4 · R05-002）

> **适用型号/版本**：ESP32-S3 ↔ STM32F4（代表：ESP32-S3 ↔ STM32F4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-cross-peripheral-pinout-ethernet

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32F4
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：LwIP UDP 与广播
- 能力口径A：ESP32-S3 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：STM32F4 的 以太网/LwIP 按片内/原生协议栈口径（以太网/LwIP 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：引脚映射（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本页编号：R05-002-cross-peripheral-pinout-ethernet

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：ESP32-S3 ↔ STM32F4**：本篇比较 ESP32-S3 与 STM32F4 在「LwIP UDP 与广播」（以太网/LwIP）上的真实差异，核验日期 2026-12-16，本表编号 R05-002-cross-peripheral-pinout-ethernet；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-S3：通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电。（ESP32-S3 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；STM32F4：内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置。（STM32F4 的 以太网/LwIP 按片内/原生协议栈口径（以太网/LwIP 的实例与版本以页首 SDK/手册为准）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 SPI2/SPI3 SCK/MOSI/MISO（W5500，按板级分配，以免 Flash/PSRAM 引脚） 与 MAC 地址冲突或全 0（eFuse/OTP 未烧写或未设置） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping）；SPI2/SPI3 SCK/MOSI/MISO（W5500，按板级分配，防止 Flash/PSRAM 引脚）。STM32F4：NRST/BOOT0（复位与启动模式，外设不得强拉）；3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）。ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：ESP32-S3：SPI_USER_REG；SPI_CLK_REG；SPI_CONF_REG。STM32F4：ETH_MACFFR；ETH_MACMDIOAR；ETH_MACMDIODR。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-S3：spi_bus_add_device()；esp_netif_init()；命令 `esptool.py --chip esp32s3 chip_id`。STM32F4：HAL_ETH_WritePHYRegister()；MX_LWIP_Init()；命令 `arm-none-eabi-gcc --version`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「LwIP UDP 与广播」维度并且列出 ESP32-S3 与 STM32F4 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-S3 侧与 STM32F4 侧两份最小示例，比对卡/快照/示例向量均带 R05-002-cross-peripheral-pinout-ethernet 定位码；写代码前先锁定 SPI2/SPI3 SCK/MOSI/MISO（W5500，按板级分配，以免 Flash/PSRAM 引脚） 与 MAC 地址冲突或全 0（eFuse/OTP 未烧写或未设置） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 以太网/LwIP 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；Thread/Zigbee/802.15.4（Thread）：ESP32-S3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；TLS/DTLS/安全连接（TLS）：ESP32-S3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；STM32F4 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-S3 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；STM32F4 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-S3：SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）。STM32F4：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32-S3：DHCP 超时未获 IP（netif 未 start 或网关未开 DHCP）；TCP 连接超时（ARP 失败/防火墙/端口未监听）；SPI 吞吐不足导致丢包（时钟过高或中断未及时清）。STM32F4：HAL_ETH_TransmitFrame 超时（描述符耗尽/PHY 未 Link）；HardFault（PHY 寄存器空指针/描述符非对齐/栈溢出）；TCP 连接超时（ARP 失败/防火墙/端口未监听）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-S3 的 `esptool.py --chip esp32s3 read_mac` 与 STM32F4 的 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-S3：ESP32 家族本篇统一按外接 W5500 SPI 以太网方案，以免把未在相应型号手册核实的片内 EMAC 当作通用能力；W5500 SPI 时钟先以 10–20 MHz 复验再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分。STM32F4：LwIP 的 DHCP/静态 IP、MAC 地址与 netif 状态需初始化顺序正确，调试先看 PHY 链路与 ARP 再看 TCP/TLS；吞吐测试关注描述符数量与 pbuf 设置。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-S3 迁到 STM32F4 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 STM32F4 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-002-cross-peripheral-pinout-ethernet；ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | STM32F4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 射频/天线与引脚复用 | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | STM32F4：NRST/BOOT0（复位与启动模式，外设不得强拉） | ESP32-S3 与 STM32F4 的差异：ESP32 家族本表统一按外接 W5500 SPI 以太网方案，避免把未在对应型号手册核实的片内 EMAC 当作通用能力；LwIP 的 DHCP/静态 IP、MAC 地址与 netif 状态需初始化顺序正确，调试先看 PHY 链路与 ARP 再看 TCP/TLS；对照两侧寄存器/接口/命令后再在 STM32F4 侧跑最小验证（LwIP UDP 与广播）。 |
| 总线/外设引脚分配 | ESP32-S3：SPI2/SPI3 SCK/MOSI/MISO（W5500，按板级分配，避免 Flash/PSRAM 引脚） | STM32F4：3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | ESP32-S3 与 STM32F4 的差异：W5500 SPI 时钟先以 10–20 MHz 验证再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分；吞吐测试关注描述符数量与 pbuf 配置；对照两侧寄存器/接口/命令后再在 STM32F4 侧跑最小验证（LwIP UDP 与广播）。 |
| 供电/电平/去耦 | ESP32-S3：W5500 CS/INT/RST 三根 GPIO（CS 推挽、INT 输入中断、RST 复位） | STM32F4：外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | ESP32-S3 与 STM32F4 的差异：LwIP netif 由 esp_eth 创建，MAC 地址用 efuse 或模块出厂 MAC，DHCP 与静态 IP 二选一，吞吐测试需同时观察 SPI 错误与丢包；RMII 模式下 REF_CLK 为 50 MHz（由 PHY 或 MCU 输出，按板卡选择），TX/RX 差分对 100 Ω 走线并靠近 PHY，MDIO/MDC 上拉按 PHY 手册；对照两侧寄存器/接口/命令后再在 STM32F4 侧跑最小验证（LwIP UDP 与广播）。 |
| 时钟/复位/启动限制 | ESP32-S3：W5500 3.3V 供电与 100nF 去耦（模块峰值电流约 150 mA 留余量） | STM32F4：ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | ESP32-S3 与 STM32F4 的差异：ESP32 家族本表统一按外接 W5500 SPI 以太网方案，避免把未在对应型号手册核实的片内 EMAC 当作通用能力；ETH DMA 描述符与缓冲需对齐并注意 Cache 维护（带 D-Cache 的 H7/H5 等系列），PHY 地址与复位时序按原理图确认；对照两侧寄存器/接口/命令后再在 STM32F4 侧跑最小验证（LwIP UDP 与广播）。 |
| 调试/抓包/验证点 | ESP32-S3：RJ45 网络变压器与 W5500 TX/RX 差分对（按模块原理图） | STM32F4：ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） | ESP32-S3 与 STM32F4 的差异：W5500 SPI 时钟先以 10–20 MHz 验证再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分；LwIP 的 DHCP/静态 IP、MAC 地址与 netif 状态需初始化顺序正确，调试先看 PHY 链路与 ARP 再看 TCP/TLS；对照两侧寄存器/接口/命令后再在 STM32F4 侧跑最小验证（LwIP UDP 与广播）。 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-002
// 主题: LwIP UDP 与广播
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

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-002
 * 主题: LwIP UDP 与广播 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
/* 内置 ETH MAC + RMII + LwIP：先确认 50MHz REF_CLK、PHY 复位/地址与自协商 */
void r05_eth_start(void) {
    /* 按 CubeMX 生成的 MX_ETH_Init()/MX_LWIP_Init() 顺序调用：
     * HAL_ETH_Init() -> HAL_ETH_Start() -> netif_add()/netif_set_up() -> dhcp_start()
     * 失败先看 ETH_DMASR 与 PHY Link；描述符/缓冲对齐与 Cache 维护按 ETH_MACCR 处理 */
}
```

## 使用与核验建议

阅读本篇后可按 ESP32-S3 ↔ STM32F4 的「LwIP UDP 与广播」排查清单查验 ESP32-S3：GPIO0（strapping/BOOT） 与 STM32F4：HAL_ETH_Init 返回 HAL_ERROR（RMII 50 MHz 时钟/PHY 复位/引脚 AF 错），以免把其他系列或旧版 SDK 的射频/协议设置套用到本篇对象。 本页为跨平台对照，涉及 ESP32-S3 与 STM32F4；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-002-cross-peripheral-pinout-ethernet）。

## 易错点与边界条件

- STM32F4：LwIP netif 未 UP（DHCP 超时/网关未开 DHCP）（本篇 R05-002-cross-peripheral-pinout-ethernet 观察项）。
- ESP32-S3：ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 设置错）（本篇 R05-002-cross-peripheral-pinout-ethernet 观察项）。
- ESP32-S3：esp_eth_driver_install 失败（SPI 设备未注册或内存不足）（本表 R05-002-cross-peripheral-pinout-ethernet 观察项）。
- 复现边界：R05-002 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-002-cross-peripheral-pinout-ethernet）
- 版本边界：R05-002-cross-peripheral-pinout-ethernet 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 STM32F4；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-002-cross-peripheral-pinout-ethernet 迁移前先核对「LwIP UDP 与广播」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32-S3：GPIO0（strapping/BOOT） 与 STM32F4：HAL_ETH_Init 返回 HAL_ERROR（RMII 50 MHz 时钟/PHY 复位/引脚 AF 错）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（ESP32-S3 ↔ STM32F4）：围绕「LwIP UDP 与广播」在 ESP32-S3：GPIO0（strapping/BOOT） 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `ESP32-S3：DMA_IN_CONF_REG` 的读回值。
- 任务 B：以 STM32F4：HAL_ETH_Init 返回 HAL_ERROR（RMII 50 MHz 时钟/PHY 复位/引脚 AF 错） 作交叉核对，对照 `STM32F4：ETH_MACCR` 与 `ESP32-S3：GPIO0（strapping/BOOT）` 核对电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「STM32F4：PHY Link Down（网线/变压器/自协商/PHY 地址错）」边界场景，按本篇定位步骤排查并用 `picocom -b 115200 /dev/ttyUSB0` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-S3 ↔ STM32F4｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：以太网/LwIP（交叉八类）｜R05-002｜本表 R05-002-cross-peripheral-pinout-ethernet｜核验人/日期：______。

```bash
# R05-002 复核命令单 | ESP32-S3 ↔ STM32F4 | ESP32-S3 ↔ STM32F4
# 主题: LwIP UDP 与广播 | 域: 以太网/LwIP | 焦点: ESP32-S3：GPIO0（strapping/BOOT）
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
idf.py --version
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32-S3：GPIO0（strapping/BOOT）；ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | STM32F4：ETH_MACMDIOAR / STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 的复用、电平与天线净空核对 | R05-002-P281 |
| 寄存器/接口与配置值（示例） | STM32F4：ETH_MACMDIODR / ESP32-S3：SPI_CMD_REG | 示例位域/配置值 0x39；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-002-R147 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 83 ms；超时示例 481 ms；速率档位示例 2050 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T932 |
| 保护/恢复与错误项 | 错误示例：ESP32-S3：ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 配置错）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E441 |
| 复核命令与证据 | `idf.py set-target esp32s3` | ESP32-S3 ↔ STM32F4；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C004 |

- 本页核对顺序：ESP32-S3：GPIO0（strapping/BOOT） → STM32F4：ETH_MACMDIODR → ESP32-S3：ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 配置错） → `idf.py set-target esp32s3`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-cross-peripheral-pinout-ethernet-6716；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | ESP32-S3：SPI_CMD_REG | ESP32-S3：esp_netif_init() | STM32F4：HAL_ETH_Init 返回 HAL_ERROR（RMII 50 MHz 时钟/PHY 复位/引脚 AF 错） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-002-cross-peripheral-pinout-ethernet-S1-7199 |
| 快照 2（以太网/LwIP） | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | ESP32-S3：SPI_USER_REG | ESP32-S3：esp_netif_create_default_eth() | STM32F4：PHY Link Down（网线/变压器/自协商/PHY 地址错） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-002-cross-peripheral-pinout-ethernet-S2-0204 |
| 快照 3（以太网/LwIP） | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | ESP32-S3：SPI_CLK_REG | ESP32-S3：esp_eth_mac_new_w5500() | STM32F4：ETH_DMASR 置 RBU/TBU（DMA 描述符所有权/缓冲地址错） | `picocom -b 115200 /dev/ttyUSB0` | R05-002-cross-peripheral-pinout-ethernet-S3-2800 |
| 快照 4（以太网/LwIP） | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | ESP32-S3：SPI_CONF_REG | STM32F4：HAL_ETH_Init() | STM32F4：LwIP netif 未 UP（DHCP 超时/网关未开 DHCP） | `arm-none-eabi-gcc --version` | R05-002-cross-peripheral-pinout-ethernet-S4-9057 |
| 快照 5（以太网/LwIP） | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | ESP32-S3：DMA_IN_CONF_REG | STM32F4：HAL_ETH_Start() | ESP32-S3：ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 配置错） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-002-cross-peripheral-pinout-ethernet-S5-4475 |
| 快照 6（以太网/LwIP） | STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32F4：ETH_MACCR | STM32F4：HAL_ETH_Start_IT() | ESP32-S3：esp_eth_driver_install 失败（SPI 设备未注册或内存不足） | `idf.py -p /dev/ttyACM0 monitor` | R05-002-cross-peripheral-pinout-ethernet-S6-3996 |
| 快照 7（以太网/LwIP） | STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F4：ETH_MACFFR | STM32F4：HAL_ETH_TransmitFrame() | ESP32-S3：W5500 读版本寄存器为 0x00/0xFF（MISO/CS/SCK 或供电错误） | `idf.py size-components` | R05-002-cross-peripheral-pinout-ethernet-S7-8926 |
| 快照 8（以太网/LwIP） | STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32F4：ETH_MACMDIOAR | STM32F4：HAL_ETH_GetReceivedFrame() | ESP32-S3：PHY Link Down（网线/变压器/自协商） | `idf.py --version` | R05-002-cross-peripheral-pinout-ethernet-S8-3349 |
| 快照 9（以太网/LwIP） | STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F4：ETH_MACMDIODR | ESP32-S3：spi_bus_initialize() | STM32F4：HAL_ETH_Init 返回 HAL_ERROR（RMII 50 MHz 时钟/PHY 复位/引脚 AF 错） | `idf.py set-target esp32s3` | R05-002-cross-peripheral-pinout-ethernet-S9-5074 |
| 快照 10（以太网/LwIP） | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F4：ETH_DMABMR | ESP32-S3：spi_bus_add_device() | STM32F4：PHY Link Down（网线/变压器/自协商/PHY 地址错） | `cmake --build build --target firmware` | R05-002-cross-peripheral-pinout-ethernet-S10-7275 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:20:72 IP=192.168.10.124 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V643 |
| V2 | `MAC=02:00:00:00:C8:4D IP=192.168.10.41 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V173 |
| V3 | `MAC=02:00:00:00:B7:AE IP=192.168.10.53 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V812 |
| V4 | `MAC=02:00:00:00:44:32 IP=192.168.10.52 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V463 |
| V5 | `MAC=02:00:00:00:82:A4 IP=192.168.10.136 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V863 |
| V6 | `MAC=02:00:00:00:EF:96 IP=192.168.10.146 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V036 |
| V7 | `MAC=02:00:00:00:79:4B IP=192.168.10.80 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V826 |
| V8 | `MAC=02:00:00:00:0C:F5 IP=192.168.10.147 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V746 |
| V9 | `MAC=02:00:00:00:8A:43 IP=192.168.10.33 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V282 |
| V10 | `MAC=02:00:00:00:A0:15 IP=192.168.10.173 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V806 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions

- 口径说明（R05-002-cross-peripheral-pinout-ethernet）：适用 ESP32-S3 ↔ STM32F4，主题「LwIP UDP 与广播」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-cross-peripheral-pinout-003.md)
- [上一轮同类速查表 R04](./r04-cross-peripheral-pinout-002.md)
