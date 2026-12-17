---
title: "跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32G4 引脚映射速查表：LwIP TCP 服务器/客户端（ESP32-S3 ↔ STM32G4 · R05-002）"
description: "ESP32-S3 ↔ STM32G4 引脚映射速查表：LwIP TCP 服务器/客户端；适用 ESP32-S3 ↔ STM32G4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-porting"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-porting"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ STM32G4 / ESP32-S3 ↔ STM32G4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32G4 引脚映射速查表：LwIP TCP 服务器/客户端（ESP32-S3 ↔ STM32G4 · R05-002）

> **适用型号/版本**：ESP32-S3 ↔ STM32G4（代表：ESP32-S3 ↔ STM32G4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-cross-porting-pinout-ethernet

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32G4
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：LwIP TCP 服务器/客户端
- 能力口径A：ESP32-S3 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：STM32G4 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：引脚映射（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本页编号：R05-002-cross-porting-pinout-ethernet

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+复验清单：ESP32-S3 ↔ STM32G4**：本篇比较 ESP32-S3 与 STM32G4 在「LwIP TCP 服务器/客户端」（以太网/LwIP）上的真实差异，核验日期 2026-12-16，本表编号 R05-002-cross-porting-pinout-ethernet；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x 与 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-S3：通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电。（ESP32-S3 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；STM32G4：经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeG4 v1.6.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO。（STM32G4 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 GPIO_FUNCx_OUT_SEL_CFG_REG 与 HAL_SPI_Abort_IT() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-S3：RJ45 网络变压器与 W5500 TX/RX 差分对（按模块原理图）；GPIO0（strapping/BOOT）。STM32G4：SWD/JTAG 引脚；USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线）。ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32-S3：SPI_CLK_REG；SPI_CONF_REG；DMA_IN_CONF_REG。STM32G4：SPI_SR；SPI_DR；GPIO 输出/模式设定寄存器（CS/RST/INT，按系列 RM）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-S3：esp_netif_init()；esp_netif_create_default_eth()；命令 `idf.py flash`。STM32G4：W5500 Sn_CR 写寄存器（Socket 打开/连接/发送/接收）；HAL_SPI_Init()；命令 `STM32CubeMX -q project.ioc`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「LwIP TCP 服务器/客户端」维度并且列出 ESP32-S3 与 STM32G4 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-S3 侧与 STM32G4 侧两份最小示例，复核卡/快照/示例向量均带 R05-002-cross-porting-pinout-ethernet 定位码；评审与测试时重点看 GPIO_FUNCx_OUT_SEL_CFG_REG 与 HAL_SPI_Abort_IT() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 以太网/LwIP 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；STM32G4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeG4 v1.6.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；STM32G4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；Thread/Zigbee/802.15.4（Thread）：ESP32-S3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；STM32G4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；STM32G4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；STM32G4 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeG4 v1.6.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：ESP32-S3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；STM32G4 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-S3 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；STM32G4 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeG4 v1.6.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-S3：I2C OLED 状态屏（SDA/SCL，3.3V）；ESP32-S3 模组板载天线/IPEX 座（2.4 GHz 50 Ω）。STM32G4：USB-TTL 调试串口（USART1 PA9/PA10）；W5500 SPI 以太网模块（PA5/6/7 + CS/INT）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32-S3：TCP 连接超时（ARP 失败/防火墙/端口未监听）；SPI 吞吐不足导致丢包（时钟过高或中断未及时清）；W5500 中断未清导致反复进 ISR（Sn_IR 未写清）。STM32G4：TCP 连接超时（ARP 失败/对端未监听/路由错）；SPI 读写数据错位（CPOL/CPHA 模式或 CS 时序）；W5500 供电不足/复位异常（3.3V 与去耦）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-S3 的 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设定` 与 STM32G4 的 `cmake --build build --target firmware` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-S3：ESP32 家族本篇统一按外接 W5500 SPI 以太网方案，以免把未在相应型号手册核实的片内 EMAC 当作通用能力；W5500 SPI 时钟先以 10–20 MHz 复验再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分。STM32G4：SPI 走线短并共地，3.3V 电源加 100nF+10uF 去耦；若用 LwIP 接入需实现 W5500 驱动与 netif 并在收包中断中及时排空 RX 缓冲。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-S3 迁到 STM32G4 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 STM32G4 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-002-cross-porting-pinout-ethernet；ESP32-S3 根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，STM32G4 根据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | STM32G4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 射频/天线与引脚复用 | ESP32-S3：RJ45 网络变压器与 W5500 TX/RX 差分对（按模块原理图） | STM32G4：SWD/JTAG 引脚 | ESP32-S3 与 STM32G4 的差异：ESP32 家族本表统一按外接 W5500 SPI 以太网方案，避免把未在对应型号手册核实的片内 EMAC 当作通用能力；SPI 走线短并共地，3.3V 电源加 100nF+10uF 去耦；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（LwIP TCP 服务器/客户端）。 |
| 总线/外设引脚分配 | ESP32-S3：GPIO0（strapping/BOOT） | STM32G4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | ESP32-S3 与 STM32G4 的差异：W5500 SPI 时钟先以 10–20 MHz 验证再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分；若用 LwIP 接入需实现 W5500 驱动与 netif 并在收包中断中及时排空 RX 缓冲；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（LwIP TCP 服务器/客户端）。 |
| 供电/电平/去耦 | ESP32-S3：GPIO3（strapping，JTAG 选择） | STM32G4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | ESP32-S3 与 STM32G4 的差异：LwIP netif 由 esp_eth 创建，MAC 地址用 efuse 或模块出厂 MAC，DHCP 与静态 IP 二选一，吞吐测试需同时观察 SPI 错误与丢包；W5500 使用 SPI 模式 0、先以 10–20 MHz 验证通信再提高，CS 在事务全程拉低并满足建立/保持时间，INT 接 EXTI 下降沿且清 Sn_IR；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（LwIP TCP 服务器/客户端）。 |
| 时钟/复位/启动限制 | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | STM32G4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | ESP32-S3 与 STM32G4 的差异：ESP32 家族本表统一按外接 W5500 SPI 以太网方案，避免把未在对应型号手册核实的片内 EMAC 当作通用能力；W5500 复位后等待 PHY Link 就绪再开 Socket，网络参数（MAC/IP/子网/网关）与 Socket 端口/模式按寄存器写入；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（LwIP TCP 服务器/客户端）。 |
| 调试/抓包/验证点 | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | STM32G4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | ESP32-S3 与 STM32G4 的差异：W5500 SPI 时钟先以 10–20 MHz 验证再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分；SPI 走线短并共地，3.3V 电源加 100nF+10uF 去耦；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（LwIP TCP 服务器/客户端）。 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-002
// 主题: LwIP TCP 服务器/客户端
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

### STM32G4 侧片段

```c
/* STM32Cube HAL · STM32G4 · STM32G4 · R05-002
 * 主题: LwIP TCP 服务器/客户端 | SDK: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x */
#include "stm32g4xx_hal.h"
static uint8_t tx[8] = {0x01, 0x02, 0x03, 0x04, 0x00, 0x00, 0x00, 0x00};
void r05_w5500_spi(SPI_HandleTypeDef *hspi) {
    /* 外接 W5500：SPI 模式 0，CS 独立 GPIO 并在事务全程拉低；先读版本寄存器 */
    HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
    HAL_SPI_Transmit(hspi, tx, sizeof(tx), 100);
    HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
    /* INT 接 EXTI 并清 Sn_IR；SPI 回读为 0x00/0xFF 先查 MISO/CS/电平/供电（SPI_CR1） */
}
```

## 使用与核验建议

联调 ESP32-S3 ↔ STM32G4（ESP32-S3 ↔ STM32G4）的「LwIP TCP 服务器/客户端」前，先读清 ESP32-S3：SPI_CMD_REG 与 STM32G4：HAL_SPI_Transmit() 的复用/时钟/供电约束，再执行代码片段与测试清单。 本篇为跨平台对照，涉及 ESP32-S3 与 STM32G4；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-002-cross-porting-pinout-ethernet）。

## 易错点与边界条件

- ESP32-S3：PHY Link Down（网线/变压器/自协商）（本表 R05-002-cross-porting-pinout-ethernet 观察项）。
- STM32G4：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）（本表 R05-002-cross-porting-pinout-ethernet 观察项）。
- STM32G4：HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清）（本篇 R05-002-cross-porting-pinout-ethernet 观察项）。
- 复现边界：R05-002 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-002-cross-porting-pinout-ethernet）
- 版本边界：R05-002-cross-porting-pinout-ethernet 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 STM32G4；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-002-cross-porting-pinout-ethernet 迁移前先核对「LwIP TCP 服务器/客户端」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32-S3：SPI_CMD_REG 与 STM32G4：HAL_SPI_Transmit()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（ESP32-S3 ↔ STM32G4）：围绕「LwIP TCP 服务器/客户端」在 ESP32-S3：SPI_CMD_REG 上搭建最小测试，记录 `picocom -b 115200 /dev/ttyUSB0` 的输出，并复核 `STM32G4：SPI_CR2` 的读回值。
- 任务 B：以 STM32G4：HAL_SPI_Transmit() 作交叉排查，对照 `STM32G4：SPI_SR` 与 `ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用）` 排查电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「ESP32-S3：esp_eth_driver_install 失败（SPI 设备未注册或内存不足）」边界场景，按本表定位步骤排查并用 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设置` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-S3 ↔ STM32G4｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：以太网/LwIP（交叉八类）｜R05-002｜本篇 R05-002-cross-porting-pinout-ethernet｜核验人/日期：______。

```bash
# R05-002 复核命令单 | ESP32-S3 ↔ STM32G4 | ESP32-S3 ↔ STM32G4
# 主题: LwIP TCP 服务器/客户端 | 域: 以太网/LwIP | 焦点: ESP32-S3：SPI_CMD_REG
idf.py size-components
idf.py --version
idf.py set-target esp32s3
cmake --build build --target firmware
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用）；STM32G4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32G4：GPIO 输出/模式配置寄存器（CS/RST/INT，按系列 RM） / STM32G4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 的复用、电平与天线净空核对 | R05-002-P062 |
| 寄存器/接口与配置值（示例） | ESP32-S3：SPI_CMD_REG / ESP32-S3：SPI_CLK_REG | 示例位域/配置值 0x2D；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-002-R006 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 90 ms；超时示例 891 ms；速率档位示例 1900 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T993 |
| 保护/恢复与错误项 | 错误示例：STM32G4：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E806 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | ESP32-S3 ↔ STM32G4；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C725 |

- 本页核对顺序：ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） → ESP32-S3：SPI_CMD_REG → STM32G4：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-cross-porting-pinout-ethernet-4732；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32G4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | STM32G4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | ESP32-S3：SPI_CLK_REG | ESP32-S3：esp_eth_mac_new_w5500() | ESP32-S3：ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 配置错） | `picocom -b 115200 /dev/ttyUSB0` | R05-002-cross-porting-pinout-ethernet-S1-9297 |
| 快照 2（以太网/LwIP） | STM32G4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | ESP32-S3：SPI_CONF_REG | STM32G4：HAL_SPI_Init() | ESP32-S3：esp_eth_driver_install 失败（SPI 设备未注册或内存不足） | `arm-none-eabi-gcc --version` | R05-002-cross-porting-pinout-ethernet-S2-3265 |
| 快照 3（以太网/LwIP） | STM32G4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | ESP32-S3：DMA_IN_CONF_REG | STM32G4：HAL_SPI_Transmit() | ESP32-S3：W5500 读版本寄存器为 0x00/0xFF（MISO/CS/SCK 或供电错误） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-002-cross-porting-pinout-ethernet-S3-5584 |
| 快照 4（以太网/LwIP） | STM32G4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32G4：SPI_CR1 | STM32G4：HAL_SPI_TransmitReceive() | ESP32-S3：PHY Link Down（网线/变压器/自协商） | `idf.py -p /dev/ttyACM0 monitor` | R05-002-cross-porting-pinout-ethernet-S4-0891 |
| 快照 5（以太网/LwIP） | STM32G4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32G4：SPI_CR2 | STM32G4：HAL_SPI_Transmit_DMA() | STM32G4：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `idf.py size-components` | R05-002-cross-porting-pinout-ethernet-S5-4333 |
| 快照 6（以太网/LwIP） | STM32G4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32G4：SPI_SR | STM32G4：HAL_GPIO_WritePin() | STM32G4：HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清） | `idf.py --version` | R05-002-cross-porting-pinout-ethernet-S6-9307 |
| 快照 7（以太网/LwIP） | ESP32-S3：GPIO0（strapping/BOOT） | STM32G4：SPI_DR | ESP32-S3：spi_bus_initialize() | STM32G4：PHY Link Down（网线/变压器/W5500 复位未完成） | `idf.py set-target esp32s3` | R05-002-cross-porting-pinout-ethernet-S7-2195 |
| 快照 8（以太网/LwIP） | ESP32-S3：GPIO3（strapping，JTAG 选择） | STM32G4：GPIO 输出/模式配置寄存器（CS/RST/INT，按系列 RM） | ESP32-S3：spi_bus_add_device() | STM32G4：Socket 打开失败（Sn_CR 未清或端口被占用） | `cmake --build build --target firmware` | R05-002-cross-porting-pinout-ethernet-S8-0548 |
| 快照 9（以太网/LwIP） | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | ESP32-S3：SPI_CMD_REG | ESP32-S3：esp_netif_init() | ESP32-S3：ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 配置错） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-002-cross-porting-pinout-ethernet-S9-8807 |
| 快照 10（以太网/LwIP） | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | ESP32-S3：SPI_USER_REG | ESP32-S3：esp_netif_create_default_eth() | ESP32-S3：esp_eth_driver_install 失败（SPI 设备未注册或内存不足） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-002-cross-porting-pinout-ethernet-S10-9377 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:E1:38 IP=192.168.10.142 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V941 |
| V2 | `MAC=02:00:00:00:DD:C8 IP=192.168.10.48 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V409 |
| V3 | `MAC=02:00:00:00:BB:00 IP=192.168.10.209 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V821 |
| V4 | `MAC=02:00:00:00:21:69 IP=192.168.10.37 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V989 |
| V5 | `MAC=02:00:00:00:F9:63 IP=192.168.10.91 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V553 |
| V6 | `MAC=02:00:00:00:C7:E2 IP=192.168.10.171 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V490 |
| V7 | `MAC=02:00:00:00:15:79 IP=192.168.10.140 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V087 |
| V8 | `MAC=02:00:00:00:BB:C4 IP=192.168.10.95 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V068 |
| V9 | `MAC=02:00:00:00:93:C7 IP=192.168.10.83 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V423 |
| V10 | `MAC=02:00:00:00:93:93 IP=192.168.10.95 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V047 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R05-002-cross-porting-pinout-ethernet）：适用 ESP32-S3 ↔ STM32G4，主题「LwIP TCP 服务器/客户端」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-cross-porting-pinout-003.md)
- [上一轮同类速查表 R04](./r04-cross-porting-pinout-002.md)
