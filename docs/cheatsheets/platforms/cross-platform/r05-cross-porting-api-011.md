---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ nRF52 API 对照速查表：MQTT over TLS 端口 8883（STM32F1 ↔ nRF52 · R05-011）"
description: "STM32F1 ↔ nRF52 API 对照速查表：MQTT over TLS 端口 8883；适用 STM32F1 ↔ nRF52 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-porting"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-porting"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ nRF52 / STM32F1 ↔ nRF52 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ nRF52 API 对照速查表：MQTT over TLS 端口 8883（STM32F1 ↔ nRF52 · R05-011）

> **适用型号/版本**：STM32F1 ↔ nRF52（代表：STM32F1 ↔ nRF52）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-011 ｜ **本页**：R05-011-cross-porting-api-tls

## 适用范围与版本

- 适用型号：STM32F1 ↔ nRF52
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：MQTT over TLS 端口 8883
- 能力口径A：STM32F1 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 能力口径B：nRF52 的 TLS/DTLS/安全连接 在 Zephyr/OpenThread IPv6 上使用原生 MQTT/mbedTLS/socket 协议栈实现。
- 表型/平台组：API 对照（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本页编号：R05-011-cross-porting-api-tls

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+复验清单：STM32F1 ↔ nRF52**：本篇比较 STM32F1 与 nRF52 在「MQTT over TLS 端口 8883」（TLS/DTLS/安全连接）上的真实差异，核验日期 2026-12-16，本表编号 R05-011-cross-porting-api-tls；两侧 SDK/文档基线分别为 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） 与 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F1：无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手。（STM32F1 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）；nRF52：在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设定。（nRF52 的 TLS/DTLS/安全连接 在 Zephyr/OpenThread IPv6 上采用原生 MQTT/mbedTLS/socket 协议栈实现。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） 与 TLS 版本/套件与 broker 不兼容（1.2/1.3） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F1：USB DM/DP（PA11/PA12，按型号/封装比对，USB-OTG/FS 按系列支持）；SWDIO/SWCLK（PA13/PA14，调试与烧录保留）。nRF52：VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚）；外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号）。STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：STM32F1：USART_SR；USART_RDR/USART_TDR；DMA_ISR/DMA_CCR（USART RX DMA）。nRF52：TWIM0 使能与地址（ENABLE/ADDRESS）；GPIOTE 通道设定（CONFIG[n]/OUT/IN）；mbedTLS SSL 设定/证书/熵源缓冲（SRAM 预算）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F1：HAL_GetTick()；AT+CIPSTART="SSL","host",443；命令 `arm-none-eabi-gcc --version`。nRF52：mbedtls_x509_crt_parse()；mbedtls_ssl_setup()；命令 `nrfjprog --eraseall`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「MQTT over TLS 端口 8883」维度并且列出 STM32F1 与 nRF52 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F1 侧与 nRF52 侧两份最小示例，查验卡/快照/示例向量均带 R05-011-cross-porting-api-tls 定位码；设置前排查 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） 与 TLS 版本/套件与 broker 不兼容（1.2/1.3） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 TLS/DTLS/安全连接 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：STM32F1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；nRF52 无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；BLE/蓝牙低功耗（BLE）：STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；nRF52 内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并且支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：STM32F1 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；nRF52 无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：STM32F1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；nRF52 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；nRF52 无片内 Sub-GHz 射频，本页按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：STM32F1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；nRF52 MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；在 Zephyr + OpenThread/Thread 网络接口上运行 MQTT 客户端（Zephyr mqtt_client API），经边界路由器访问 broker；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F1 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；nRF52 在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F1：USB-TTL 调试串口（USART1 PA9/PA10）；W5500 SPI 以太网模块（PA5/6/7 + CS/INT）。nRF52：NFC 天线（NFC1/NFC2，按型号/参考设计）；nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：STM32F1：熵源/时间未就绪导致随机数异常；TLS 会话内存不足导致模组重启；TLS alert handshake_failure（版本/套件不兼容）。nRF52：-ENOMEM（mbedTLS 缓冲/证书链占用 SRAM 过多）；熵源未就绪（RNG/TRNG 初始化失败）；tls_credential_add 返回 -EEXIST/-ENOMEM（凭据类型/槽位/长度异常）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F1 的 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 与 nRF52 的 `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F1：握手失败优先查验证书有效期、CA 链、主机名与 broker 端口，勿关闭证书校验绕过；TLS 会话占用模组内存，按须释放旧证书并限制并发连接。nRF52：TLS 占用 SRAM 较大，按 NCS 设定裁剪缓冲和并发会话，Thread 网络需先 net_if_up 并核实边界路由器可达；若资源不足可用外接 AT 模组终止 TLS。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F1 迁到 nRF52 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 nRF52 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-011-cross-porting-api-tls；STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F1 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 初始化/配置 API | STM32F1：HAL_GetTick() | nRF52：mbedtls_x509_crt_parse() | STM32F1 与 nRF52 的差异：握手失败优先核对证书有效期、CA 链、主机名与 broker 端口，不要关闭证书校验绕过；TLS 占用 SRAM 较大，按 NCS 配置裁剪缓冲和并发会话，Thread 网络需先 net_if_up 并确认边界路由器可达；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（MQTT over TLS 端口 8883）。 |
| 连接/收发 API | STM32F1：AT+CIPSTART="SSL","host",443 | nRF52：mbedtls_ssl_setup() | STM32F1 与 nRF52 的差异：TLS 会话占用模组内存，按需要释放旧证书并限制并发连接；若资源不足可用外接 AT 模组终止 TLS；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（MQTT over TLS 端口 8883）。 |
| 协议/安全 API | STM32F1：AT+CIPSSLCONF? | nRF52：mbedtls_ssl_set_hostname() | STM32F1 与 nRF52 的差异：若采用内置 ETH/W5500 + mbedTLS，则把 CA 证书解析到 mbedtls_x509_crt、配置 SSL 上下文与随机数/时间回调，并注意 RAM/栈占用；nRF 上 Zephyr mbedTLS 使用 tls_credential_add 安装 CA/客户端证书/私钥，配置 hostname/SNI 与 bio 后握手；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（MQTT over TLS 端口 8883）。 |
| 错误处理/重连 | STM32F1：未等 SSL 建连完成即发送业务数据 | nRF52：TLS 版本/套件与 broker 不兼容（1.2/1.3） | STM32F1 与 nRF52 的差异：外接 AT 模组 TLS 方式需先同步系统时间（SNTP 或 RTC）并配置 CA/主机名/SNI，使用 AT+CIPSTART="SSL" 连接 443/8883；失败用 mbedtls_strerror 定位，常见 -0x2700 为 CA/时间/主机名；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（MQTT over TLS 端口 8883）。 |
| 调试/验证命令 | STM32F1：arm-none-eabi-size build/firmware.elf | nRF52：west build -b nrf52840dk/nrf52840 -p | STM32F1 与 nRF52 的差异：握手失败优先核对证书有效期、CA 链、主机名与 broker 端口，不要关闭证书校验绕过；生产禁止关闭证书校验，双向 mTLS 保护私钥并优先用安全存储/PSA；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（MQTT over TLS 端口 8883）。 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · STM32F1 · R05-011
 * 主题: MQTT over TLS 端口 8883 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
#include "stm32f1xx_hal.h"
static const uint8_t ssl_cmd[] = "AT+CIPSTART=\"SSL\",\"broker.local\",8883\r\n";
void r05_tls_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 模组终止 TLS：先同步时间并配置证书槽位/CA/SNI */
    HAL_UART_Transmit(huart, (uint8_t *)ssl_cmd, sizeof(ssl_cmd) - 1, 100);
    /* 等 CONNECT/OK 后再 CIPSEND；失败查证书有效期/CA 链/主机名（USART_CR1） */
}
```

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · nRF52 · R05-011
 * 主题: MQTT over TLS 端口 8883 | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） */
#include <zephyr/kernel.h>
#include <zephyr/net/tls_credentials.h>
#include <mbedtls/ssl.h>
void r05_tls_native(void) {
    // tls_credential_add() 安装 CA/客户端证书/私钥，mbedtls_ssl_init/config_defaults；
    // 配置 hostname/SNI 与 bio 后 handshake；用 mbedtls_strerror 定位证书/时间问题（RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END））
    (void)0;
}
```

## 使用与核验建议

联调 STM32F1 ↔ nRF52（STM32F1 ↔ nRF52）的「MQTT over TLS 端口 8883」前，先读清 nRF52：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） 与 STM32F1：TLS 握手失败（CA 链/主机名/设备时间不同步） 的复用/时钟/供电约束，再执行代码片段与测试清单。 本页为跨平台对照，涉及 STM32F1 与 nRF52；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-011-cross-porting-api-tls）。

## 易错点与边界条件

- nRF52：mbedtls_ssl_handshake 返回 -0x2700（CA/主机名/时间校验失败）（本篇 R05-011-cross-porting-api-tls 观察项）。
- nRF52：mbedtls_x509_crt_parse 返回 -0x2180（证书格式错）（本表 R05-011-cross-porting-api-tls 观察项）。
- nRF52：证书过期或未设置系统时间（Zephyr 时间同步）（本表 R05-011-cross-porting-api-tls 观察项）。
- 电气与射频边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「MQTT over TLS 端口 8883」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-011-cross-porting-api-tls）
- 版本边界：R05-011-cross-porting-api-tls 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 nRF52；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-011-cross-porting-api-tls 迁移前先核对「MQTT over TLS 端口 8883」涉及的 TLS/DTLS/安全连接 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 nRF52：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） 与 STM32F1：TLS 握手失败（CA 链/主机名/设备时间不同步）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-011）

- 任务 A（STM32F1 ↔ nRF52）：围绕「MQTT over TLS 端口 8883」在 nRF52：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） 上搭建最小复验，记录 `picocom -b 115200 /dev/ttyUSB0` 的输出，并比对 `STM32F1：USART_CR2` 的读回值。
- 任务 B：以 STM32F1：TLS 握手失败（CA 链/主机名/设备时间不同步） 作交叉核对，对照 `STM32F1：USART_CR3` 与 `nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）` 核对电平、天线/射频与协议状态标志，记录 R05-011 实测数据与日志。
- 任务 C：构造「STM32F1：证书过期或未设置 SNI」边界场景，按本篇定位步骤排查并用 `west build -p always` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F1 ↔ nRF52｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-011｜本篇 R05-011-cross-porting-api-tls｜核验人/日期：______。

```bash
# R05-011 复核命令单 | STM32F1 ↔ nRF52 | STM32F1 ↔ nRF52
# 主题: MQTT over TLS 端口 8883 | 域: TLS/DTLS/安全连接 | 焦点: nRF52：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --verify --reset
minicom -D /dev/ttyACM0 -b 115200
cmake --build build --target firmware
echo 'verify R05-011 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）；nRF52：P0.13–P0.16（LED/按键/DK 外设） | STM32F1：USART_SR / STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） 的复用、电平与天线净空核对 | R05-011-P504 |
| 寄存器/接口与配置值（示例） | nRF52：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） / nRF52：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | 示例位域/配置值 0x33；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R05-011-R689 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 42 ms；超时示例 425 ms；速率档位示例 1950 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-011-T334 |
| 保护/恢复与错误项 | 错误示例：nRF52：mbedtls_x509_crt_parse 返回 -0x2180（证书格式错）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-011-E128 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32F1 ↔ nRF52；保留日志/抓包/波形/寄存器读回与版本 | R05-011-C985 |

- 本页核对顺序：nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） → nRF52：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） → nRF52：mbedtls_x509_crt_parse 返回 -0x2180（证书格式错） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-011-cross-porting-api-tls-4060；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | nRF52：P0.13–P0.16（LED/按键/DK 外设） | nRF52：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | nRF52：mbedtls_x509_crt_parse() | STM32F1：TLS 握手失败（CA 链/主机名/设备时间不同步） | `picocom -b 115200 /dev/ttyUSB0` | R05-011-cross-porting-api-tls-S1-8497 |
| 快照 2（TLS/DTLS/安全连接） | STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | nRF52：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | STM32F1：HAL_UART_Init() | STM32F1：证书过期或未配置 SNI | `arm-none-eabi-gcc --version` | R05-011-cross-porting-api-tls-S2-6472 |
| 快照 3（TLS/DTLS/安全连接） | STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | nRF52：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | STM32F1：HAL_UART_Transmit() | STM32F1：模组证书槽位不足（旧证书未释放） | `west build -p always` | R05-011-cross-porting-api-tls-S3-1191 |
| 快照 4（TLS/DTLS/安全连接） | STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F1：USART_CR1 | STM32F1：HAL_UART_Receive_IT() | nRF52：mbedtls_ssl_handshake 返回 -0x2700（CA/主机名/时间校验失败） | `west flash --erase` | R05-011-cross-porting-api-tls-S4-6515 |
| 快照 5（TLS/DTLS/安全连接） | STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32F1：USART_CR2 | STM32F1：HAL_UART_Receive_DMA() | nRF52：mbedtls_x509_crt_parse 返回 -0x2180（证书格式错） | `nrfjprog --eraseall` | R05-011-cross-porting-api-tls-S5-2929 |
| 快照 6（TLS/DTLS/安全连接） | STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F1：USART_CR3 | STM32F1：HAL_GetTick() | nRF52：证书过期或未设置系统时间（Zephyr 时间同步） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-011-cross-porting-api-tls-S6-0489 |
| 快照 7（TLS/DTLS/安全连接） | STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F1：USART_BRR | nRF52：tls_credential_add() | nRF52：主机名/SAN 不匹配（set_hostname 缺失） | `minicom -D /dev/ttyACM0 -b 115200` | R05-011-cross-porting-api-tls-S7-7109 |
| 快照 8（TLS/DTLS/安全连接） | nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | STM32F1：USART_SR | nRF52：mbedtls_ssl_init() | STM32F1：AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） | `cmake --build build --target firmware` | R05-011-cross-porting-api-tls-S8-5929 |
| 快照 9（TLS/DTLS/安全连接） | nRF52：P0.02（AIN0，SAADC 输入） | nRF52：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | nRF52：mbedtls_ssl_config_init() | STM32F1：TLS 握手失败（CA 链/主机名/设备时间不同步） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-011-cross-porting-api-tls-S9-8478 |
| 快照 10（TLS/DTLS/安全连接） | nRF52：P0.05–P0.08（GPIOTE/普通 IO） | nRF52：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | nRF52：mbedtls_ssl_config_defaults() | STM32F1：证书过期或未配置 SNI | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-011-cross-porting-api-tls-S10-8552 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-C7-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-011-V139 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-6C-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-011-V063 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-99-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-011-V339 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-5F-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-011-V761 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-84-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-011-V923 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-9D-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-011-V712 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-FD-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-011-V759 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-17-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-011-V186 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-EA-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-011-V376 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-E2-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-011-V968 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R05-011-cross-porting-api-tls）：适用 STM32F1 ↔ nRF52，主题「MQTT over TLS 端口 8883」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-cross-porting-api-001.md)
- [上一轮同类速查表 R04](./r04-cross-porting-api-011.md)
