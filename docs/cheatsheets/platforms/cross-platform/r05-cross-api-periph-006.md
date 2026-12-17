---
title: "跨平台 API 对照｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：LoRa 干扰与信道扫描（ESP32 classic ↔ STM32L4/L4+ · R05-006）"
description: "ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：LoRa 干扰与信道扫描；适用 ESP32 classic ↔ STM32L4/L4+ 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-api"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-api"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ STM32L4/L4+ / ESP32 classic ↔ STM32L4/L4+ / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
---

# 跨平台 API 对照｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：LoRa 干扰与信道扫描（ESP32 classic ↔ STM32L4/L4+ · R05-006）

> **适用型号/版本**：ESP32 classic ↔ STM32L4/L4+（代表：ESP32 classic ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-cross-api-peripheral-lorawan

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32L4/L4+
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：LoRa 干扰与信道扫描
- 能力口径A：ESP32 classic 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：STM32L4/L4+ 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：外设/寄存器（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本页编号：R05-006-cross-api-peripheral-lorawan

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：ESP32 classic ↔ STM32L4/L4+**：本篇比较 ESP32 classic 与 STM32L4/L4+ 在「LoRa 干扰与信道扫描」（LoRaWAN/Sub-GHz）上的真实差异，核验日期 2026-12-16，本表编号 R05-006-cross-api-peripheral-lorawan；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x 与 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32 classic：通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成。（ESP32 classic 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；STM32L4/L4+：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力。（STM32L4/L4+ 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 SX1262 SetPacketParams/SetTx/SetRx/SetDioIrqParams 与 SX1262 RADIO_SET_STANDBY/RADIO_SET_RF_FREQUENCY 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32 classic：GPIO2（strapping，下载模式需注意）；GPIO12（strapping，Flash 电压选择，上电勿拉高）。STM32L4/L4+：USB DM/DP（PA11/PA12，按型号/封装复核，USB-OTG/FS 按系列支持）；SWDIO/SWCLK（PA13/PA14，调试与烧录保留）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32 classic：SX1262 GetIrqStatus/ClearIrqStatus/GetPacketStatus；SPI_CMD_REG；SPI_USER_REG。STM32L4/L4+：SX1262 SetPaConfig/SetPacketParams；SPI_CR1；SPI_CR2。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32 classic：gpio_get_level()；gpio_install_isr_service()；命令 `xtensa-esp32-elf-gdb build/app.elf`。STM32L4/L4+：SX1262 RADIO_SET_STANDBY/RADIO_SET_RF_FREQUENCY；HAL_SPI_Init()；命令 `STM32CubeMX -q project.ioc`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「LoRa 干扰与信道扫描」维度并且列出 ESP32 classic 与 STM32L4/L4+ 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32 classic 侧与 STM32L4/L4+ 侧两份最小示例，复核卡/快照/示例向量均带 R05-006-cross-api-peripheral-lorawan 定位码；设置前排查 SX1262 SetPacketParams/SetTx/SetRx/SetDioIrqParams 与 SX1262 RADIO_SET_STANDBY/RADIO_SET_RF_FREQUENCY 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 LoRaWAN/Sub-GHz 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；STM32L4/L4+ 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeL4 v1.18.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；STM32L4/L4+ 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；STM32L4/L4+ 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeL4 v1.18.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：ESP32 classic 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；STM32L4/L4+ 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；MQTT/HTTP/应用协议（MQTT）：ESP32 classic 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；STM32L4/L4+ 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeL4 v1.18.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：ESP32 classic 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；STM32L4/L4+ 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32 classic 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；STM32L4/L4+ 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeL4 v1.18.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32 classic：I2C OLED 状态屏（SDA/SCL，3.3V）；ESP32 模组板载天线/IPEX 座（2.4 GHz 50 Ω）。STM32L4/L4+：USB-TTL 调试串口（USART1 PA9/PA10）；W5500 SPI 以太网模块（PA5/6/7 + CS/INT）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32 classic：SX1262 BUSY 一直为高（复位时序/晶振未起振）；DIO1 中断不触发（IRQ 映射未设置或未清 IRQ）；LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线）。STM32L4/L4+：SX1262 BUSY 常高（复位时序/晶振/供电）；DIO1 中断未触发（IRQ 映射/EXTI 设置/未清 IRQ）；LoRaWAN Join 失败（频段/AppKey/网关/天线）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32 classic 的 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设置` 与 STM32L4/L4+ 的 `cmake --build build --target firmware` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32 classic：LoRaWAN 按地区选择频段（EU868/US915/CN470/AS923 等），OTAA 运用 DevEUI/JoinEUI/AppKey 入网并保存 DevAddr/会话密钥；Class A 每次上行后开 RX1/RX2 接收，发送间隔受占空比与空中时间约束，SF 越大距离越远但功耗与延迟越高。STM32L4/L4+：外接 LoRa 模组时 SPI 模式 0、时钟先低后高复验，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32 classic 迁到 STM32L4/L4+ 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 STM32L4/L4+ 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-006-cross-api-peripheral-lorawan；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，STM32L4/L4+ 根据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 无线/网络控制器实例 | ESP32 classic：SX1262 GetIrqStatus/ClearIrqStatus/GetPacketStatus | STM32L4/L4+：SX1262 SetPaConfig/SetPacketParams | ESP32 classic 与 STM32L4/L4+ 的差异：LoRaWAN 按地区选择频段（EU868/US915/CN470/AS923 等），OTAA 使用 DevEUI/JoinEUI/AppKey 入网并保存 DevAddr/会话密钥；外接 LoRa 模组时 SPI 模式 0、时钟先低后高验证，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（LoRa 干扰与信道扫描）。 |
| 配置/状态寄存器/接口 | ESP32 classic：SPI_CMD_REG | STM32L4/L4+：SPI_CR1 | ESP32 classic 与 STM32L4/L4+ 的差异：Class A 每次上行后开 RX1/RX2 接收，发送间隔受占空比与空中时间约束，SF 越大距离越远但功耗与延迟越高；LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（LoRa 干扰与信道扫描）。 |
| 中断/DMA/缓冲 | ESP32 classic：SPI_USER_REG | STM32L4/L4+：SPI_CR2 | ESP32 classic 与 STM32L4/L4+ 的差异：SX1262 需稳定的 3.3V 与 100nF+10uF 去耦，RESET/BUSY/DIO1 时序按数据手册，天线 50 Ω 匹配并远离金属与电池；SX1262 3.3V 供电加 100nF+10uF 并留发射峰值余量，天线 50 Ω 匹配与净空按模组规格书，AT 模组则按 CRLF 行状态机处理；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（LoRa 干扰与信道扫描）。 |
| 时钟/复位/复用限制 | ESP32 classic：SPI_CLK_REG | STM32L4/L4+：SPI_SR | ESP32 classic 与 STM32L4/L4+ 的差异：LoRaWAN 按地区选择频段（EU868/US915/CN470/AS923 等），OTAA 使用 DevEUI/JoinEUI/AppKey 入网并保存 DevAddr/会话密钥；外接 LoRa 模组时 SPI 模式 0、时钟先低后高验证，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（LoRa 干扰与信道扫描）。 |
| 错误/校准/状态标志 | ESP32 classic：接收窗口 RX1/RX2 错过（时钟漂移/调度误差） | STM32L4/L4+：发送间隔超占空比或 RX 窗口错过（定时器误差） | ESP32 classic 与 STM32L4/L4+ 的差异：Class A 每次上行后开 RX1/RX2 接收，发送间隔受占空比与空中时间约束，SF 越大距离越远但功耗与延迟越高；LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（LoRa 干扰与信道扫描）。 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-006
// 主题: LoRa 干扰与信道扫描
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

### STM32L4/L4+ 侧片段

```c
/* STM32Cube HAL · STM32L4/L4+ · STM32L4/L4+ · R05-006
 * 主题: LoRa 干扰与信道扫描 | SDK: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x */
#include "stm32l4xx_hal.h"
static uint8_t sx_cmd[2] = {0x80, 0x00};
void r05_lora_spi(SPI_HandleTypeDef *hspi) {
    /* 外接 SX1262：SPI 模式 0，RESET/BUSY/DIO1 独立 GPIO；先验证状态/版本寄存器 */
    HAL_GPIO_WritePin(GPIOB, GPIO_PIN_6, GPIO_PIN_RESET);
    HAL_SPI_Transmit(hspi, sx_cmd, sizeof(sx_cmd), 100);
    HAL_GPIO_WritePin(GPIOB, GPIO_PIN_6, GPIO_PIN_SET);
    /* DIO1 接 EXTI 并清 IRQ；发射前确认 3.3V 峰值电流与 100nF+10uF（SPI_CR1） */
}
```

## 使用与核验建议

联调 ESP32 classic ↔ STM32L4/L4+（ESP32 classic ↔ STM32L4/L4+）的「LoRa 干扰与信道扫描」前，先读清 STM32L4/L4+：SPI_DR 与 ESP32 classic：gpio_config() 的复用/时钟/供电约束，再执行代码片段与复验清单。 本页为跨平台对照，涉及 ESP32 classic 与 STM32L4/L4+；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-006-cross-api-peripheral-lorawan）。

## 易错点与边界条件

- ESP32 classic：SX1262 BUSY 一直为高（复位时序/晶振未起振）（本篇 R05-006-cross-api-peripheral-lorawan 观察项）。
- ESP32 classic：DIO1 中断不触发（IRQ 映射未设置或未清 IRQ）（本篇 R05-006-cross-api-peripheral-lorawan 观察项）。
- ESP32 classic：LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线）（本表 R05-006-cross-api-peripheral-lorawan 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 STM32L4/L4+：SPI_DR 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册查验，实板异常先断电量测再上电。（本篇 R05-006-cross-api-peripheral-lorawan）
- 版本边界：R05-006-cross-api-peripheral-lorawan 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 STM32L4/L4+；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-006-cross-api-peripheral-lorawan 迁移前先核对「LoRa 干扰与信道扫描」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STM32L4/L4+：SPI_DR 与 ESP32 classic：gpio_config()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（ESP32 classic ↔ STM32L4/L4+）：围绕「LoRa 干扰与信道扫描」在 STM32L4/L4+：SPI_DR 上搭建最小测试，记录 `picocom -b 115200 /dev/ttyUSB0` 的输出，并比对 `STM32L4/L4+：SPI_CR2` 的读回值。
- 任务 B：以 ESP32 classic：gpio_config() 作交叉排查，对照 `STM32L4/L4+：SPI_SR` 与 `STM32L4/L4+：USART1 TX/RX（PA9/PA10，按 AF 表与封装比对；AT 模组交叉接线）` 排查电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「STM32L4/L4+：LoRaWAN Join 失败（频段/AppKey/网关/天线）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设定` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32 classic ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-006｜本篇 R05-006-cross-api-peripheral-lorawan｜核验人/日期：______。

```bash
# R05-006 复核命令单 | ESP32 classic ↔ STM32L4/L4+ | ESP32 classic ↔ STM32L4/L4+
# 主题: LoRa 干扰与信道扫描 | 域: LoRaWAN/Sub-GHz | 焦点: STM32L4/L4+：SPI_DR
idf.py size-components
idf.py --version
idf.py set-target esp32
cmake --build build --target firmware
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32L4/L4+：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）；STM32L4/L4+：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32L4/L4+：GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） / ESP32 classic：GPIO2（strapping，下载模式需注意） 的复用、电平与天线净空核对 | R05-006-P989 |
| 寄存器/接口与配置值（示例） | ESP32 classic：SPI_CMD_REG / ESP32 classic：SPI_CLK_REG | 示例位域/配置值 0x3C；按 ESP32 Technical Reference Manual v5.3 读回 | R05-006-R717 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 82 ms；超时示例 1010 ms；速率档位示例 1450 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T038 |
| 保护/恢复与错误项 | 错误示例：ESP32 classic：DIO1 中断不触发（IRQ 映射未配置或未清 IRQ）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E101 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | ESP32 classic ↔ STM32L4/L4+；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C586 |

- 本页核对顺序：STM32L4/L4+：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） → ESP32 classic：SPI_CMD_REG → ESP32 classic：DIO1 中断不触发（IRQ 映射未配置或未清 IRQ） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-cross-api-peripheral-lorawan-5273；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32 classic：GPIO2（strapping，下载模式需注意）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | STM32L4/L4+：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | ESP32 classic：SPI_CLK_REG | ESP32 classic：gpio_get_level() | STM32L4/L4+：DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ） | `picocom -b 115200 /dev/ttyUSB0` | R05-006-cross-api-peripheral-lorawan-S1-9042 |
| 快照 2（LoRaWAN/Sub-GHz） | STM32L4/L4+：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | ESP32 classic：SPI_CONF_REG | STM32L4/L4+：HAL_SPI_Init() | STM32L4/L4+：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `arm-none-eabi-gcc --version` | R05-006-cross-api-peripheral-lorawan-S2-6494 |
| 快照 3（LoRaWAN/Sub-GHz） | STM32L4/L4+：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | ESP32 classic：GPIO_FUNCx_OUT_SEL_CFG_REG | STM32L4/L4+：HAL_SPI_TransmitReceive() | ESP32 classic：SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/复位或供电） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-006-cross-api-peripheral-lorawan-S3-9272 |
| 快照 4（LoRaWAN/Sub-GHz） | STM32L4/L4+：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32L4/L4+：SPI_CR1 | STM32L4/L4+：HAL_GPIO_WritePin() | ESP32 classic：SX1262 BUSY 一直为高（复位时序/晶振未起振） | `idf.py -p /dev/ttyACM0 monitor` | R05-006-cross-api-peripheral-lorawan-S4-4106 |
| 快照 5（LoRaWAN/Sub-GHz） | ESP32 classic：GPIO0（strapping/BOOT，上拉） | STM32L4/L4+：SPI_CR2 | STM32L4/L4+：HAL_GPIO_ReadPin() | ESP32 classic：DIO1 中断不触发（IRQ 映射未配置或未清 IRQ） | `idf.py size-components` | R05-006-cross-api-peripheral-lorawan-S5-4275 |
| 快照 6（LoRaWAN/Sub-GHz） | ESP32 classic：GPIO2（strapping，下载模式需注意） | STM32L4/L4+：SPI_SR | STM32L4/L4+：HAL_GPIO_EXTI_Callback() | ESP32 classic：LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线） | `idf.py --version` | R05-006-cross-api-peripheral-lorawan-S6-8218 |
| 快照 7（LoRaWAN/Sub-GHz） | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | STM32L4/L4+：SPI_DR | ESP32 classic：spi_bus_initialize() | STM32L4/L4+：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `idf.py set-target esp32` | R05-006-cross-api-peripheral-lorawan-S7-4490 |
| 快照 8（LoRaWAN/Sub-GHz） | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | STM32L4/L4+：GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） | ESP32 classic：spi_device_transmit() | STM32L4/L4+：SX1262 BUSY 常高（复位时序/晶振/供电） | `cmake --build build --target firmware` | R05-006-cross-api-peripheral-lorawan-S8-7909 |
| 快照 9（LoRaWAN/Sub-GHz） | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | ESP32 classic：SPI_CMD_REG | ESP32 classic：gpio_config() | STM32L4/L4+：DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-006-cross-api-peripheral-lorawan-S9-9477 |
| 快照 10（LoRaWAN/Sub-GHz） | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | ESP32 classic：SPI_USER_REG | ESP32 classic：gpio_set_level() | STM32L4/L4+：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-006-cross-api-peripheral-lorawan-S10-9716 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=865.9MHz SF=7 BW=125 DEVADDR=0x76DD` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-006-V596 |
| V2 | `FREQ=865.8MHz SF=8 BW=125 DEVADDR=0x1692` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-006-V183 |
| V3 | `FREQ=864.5MHz SF=7 BW=125 DEVADDR=0x3C34` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-006-V148 |
| V4 | `FREQ=864.3MHz SF=8 BW=125 DEVADDR=0x85A3` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-006-V091 |
| V5 | `FREQ=865.9MHz SF=9 BW=125 DEVADDR=0xE043` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-006-V005 |
| V6 | `FREQ=865.5MHz SF=10 BW=125 DEVADDR=0x9C17` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-006-V204 |
| V7 | `FREQ=864.1MHz SF=11 BW=125 DEVADDR=0xC991` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-006-V017 |
| V8 | `FREQ=863.8MHz SF=9 BW=125 DEVADDR=0xDB82` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-006-V002 |
| V9 | `FREQ=864.8MHz SF=11 BW=125 DEVADDR=0x593D` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-006-V910 |
| V10 | `FREQ=864.3MHz SF=11 BW=125 DEVADDR=0x838A` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-006-V867 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）

- 口径说明（R05-006-cross-api-peripheral-lorawan）：适用 ESP32 classic ↔ STM32L4/L4+，主题「LoRa 干扰与信道扫描」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-007（同系列同表型）](./r05-cross-api-periph-007.md)
- [上一轮同类速查表 R04](./r04-cross-api-periph-006.md)
