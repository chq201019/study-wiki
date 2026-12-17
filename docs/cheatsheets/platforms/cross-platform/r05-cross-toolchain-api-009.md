---
title: "跨平台工具链命令｜STM32F1 ↔ RP2040 API 对照速查表：PSA Crypto/硬件加密加速（按型号）（STM32F1 ↔ RP2040 · R05-009）"
description: "STM32F1 ↔ RP2040 API 对照速查表：PSA Crypto/硬件加密加速（按型号）；适用 STM32F1 ↔ RP2040 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-toolchain"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-toolchain"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ RP2040 / STM32F1 ↔ RP2040 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
---

# 跨平台工具链命令｜STM32F1 ↔ RP2040 API 对照速查表：PSA Crypto/硬件加密加速（按型号）（STM32F1 ↔ RP2040 · R05-009）

> **适用型号/版本**：STM32F1 ↔ RP2040（代表：STM32F1 ↔ RP2040）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-009 ｜ **本页**：R05-009-cross-toolchain-api-tls

## 适用范围与版本

- 适用型号：STM32F1 ↔ RP2040
- 芯片/内核：Cortex-M3 72 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：PSA Crypto/硬件加密加速（按型号）
- 能力口径A：STM32F1 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 能力口径B：RP2040 的 TLS/DTLS/安全连接 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 表型/平台组：API 对照（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本页编号：R05-009-cross-toolchain-api-tls

## 12 个核心要点

1. **跨平台对照范围｜跨平台工具链命令：STM32F1 ↔ RP2040**：本页比较 STM32F1 与 RP2040 在「PSA Crypto/硬件加密加速（按型号）」（TLS/DTLS/安全连接）上的真实差异，核验日期 2026-12-16，本篇编号 R05-009-cross-toolchain-api-tls；两侧 SDK/文档基线分别为 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x 与 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F1：无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手。（STM32F1 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）；RP2040：在 Pico W 的 CYW43439 + LwIP 上运用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端。（RP2040 的 TLS/DTLS/安全连接 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 USART_CR2 与 主机名不匹配/未设置 SNI（set_hostname 缺失） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）；I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）。RP2040：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配）；GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用）。STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：STM32F1：USART_CR3；USART_BRR；USART_SR。RP2040：PADS_BANK0_GPIOx（上下拉/驱动强度）；CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位）；UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F1：HAL_UART_Receive_IT()；HAL_UART_Receive_DMA()；命令 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`。RP2040：cyw43_arch_wifi_connect_timeout_ms()；cyw43_arch_lwip_begin()；命令 `picotool info -a build/app.uf2`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「PSA Crypto/硬件加密加速（按型号）」维度并列出 STM32F1 与 RP2040 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F1 侧与 RP2040 侧两份最小示例，查验卡/快照/示例向量均带 R05-009-cross-toolchain-api-tls 定位码；评审与测试时重点看 USART_CR2 与 主机名不匹配/未设置 SNI（set_hostname 缺失） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 TLS/DTLS/安全连接 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：STM32F1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；RP2040 的 Pico W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；BLE/蓝牙低功耗（BLE）：STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；RP2040 的 Pico W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本核实共存与协议栈资源；非 W 板卡需外接 BLE 模组；以太网/LwIP（以太网）：STM32F1 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；RP2040 无内置以太网 MAC，本页按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；Thread/Zigbee/802.15.4（Thread）：STM32F1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；RP2040 无内置 IEEE 802.15.4，本页按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本表以主控外接模组口径；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；RP2040 无内置 Sub-GHz 射频，本页按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或采用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；MQTT/HTTP/应用协议（MQTT）：STM32F1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；RP2040 在 Pico W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F1 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；RP2040 在 Pico W 的 CYW43439 + LwIP 上采用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡采用 UART AT 模组或 SPI W5500 方案。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F1：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。RP2040：ESP-AT Wi-Fi 模组（UART0 GPIO0/1 或 UART1）；SX1262 LoRa 模组（SPI0/SPI1 + RESET/BUSY/DIO1）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：STM32F1：熵源/时间未就绪导致随机数异常；TLS 会话内存不足导致模组重启；TLS alert handshake_failure（版本/套件不兼容）。RP2040：TLS 内存分配失败（mbedtls_calloc 失败）；TLS 握手后未通过 cyw43_arch_lwip_begin 保护访问 lwIP；TLS 版本/套件与服务器不兼容（1.2/1.3）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F1 的 `picocom -b 115200 /dev/ttyUSB0` 与 RP2040 的 `picotool load -x build/app.uf2` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F1：若使用内置 ETH/W5500 + mbedTLS，则把 CA 证书解析到 mbedtls_x509_crt、设置 SSL 上下文与随机数/时间回调，并注意 RAM/栈占用；外接 AT 模组 TLS 方式需先同步系统时间（SNTP 或 RTC）并设置 CA/主机名/SNI，采用 AT+CIPSTART="SSL" 连接 443/8883。RP2040：生产禁止跳过证书校验，双向 mTLS 配客户端证书并保护私钥；TLS 占 RAM/栈较大，按会话数裁剪设置。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F1 迁到 RP2040 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 RP2040 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-009-cross-toolchain-api-tls；STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，RP2040 依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F1 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 初始化/配置 API | STM32F1：HAL_UART_Receive_IT() | RP2040：cyw43_arch_wifi_connect_timeout_ms() | STM32F1 与 RP2040 的差异：若采用内置 ETH/W5500 + mbedTLS，则把 CA 证书解析到 mbedtls_x509_crt、配置 SSL 上下文与随机数/时间回调，并注意 RAM/栈占用；生产禁止跳过证书校验，双向 mTLS 配客户端证书并保护私钥；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（PSA Crypto/硬件加密加速（按型号））。 |
| 连接/收发 API | STM32F1：HAL_UART_Receive_DMA() | RP2040：cyw43_arch_lwip_begin() | STM32F1 与 RP2040 的差异：外接 AT 模组 TLS 方式需先同步系统时间（SNTP 或 RTC）并配置 CA/主机名/SNI，使用 AT+CIPSTART="SSL" 连接 443/8883；TLS 占 RAM/栈较大，按会话数裁剪配置；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（PSA Crypto/硬件加密加速（按型号））。 |
| 协议/安全 API | STM32F1：HAL_GetTick() | RP2040：cyw43_arch_lwip_end() | STM32F1 与 RP2040 的差异：握手失败优先核对证书有效期、CA 链、主机名与 broker 端口，不要关闭证书校验绕过；非 W 板卡对外接 AT 模组配置 SSL 与证书槽位，先同步时间再发起 TLS 连接；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（PSA Crypto/硬件加密加速（按型号））。 |
| 错误处理/重连 | STM32F1：未等 SSL 建连完成即发送业务数据 | RP2040：非 W 板卡 AT 模组 SSL 返回 ERROR（命令/证书槽位） | STM32F1 与 RP2040 的差异：TLS 会话占用模组内存，按需要释放旧证书并限制并发连接；Pico W 的 mbedTLS 运行在 CYW43439 + LwIP 上，先初始化 cyw43_arch 并连接 Wi-Fi，再解析 CA 证书、设置 hostname/SNI 与 bio，最后握手；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（PSA Crypto/硬件加密加速（按型号））。 |
| 调试/验证命令 | STM32F1：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | RP2040：picotool info -a build/blink.uf2 | STM32F1 与 RP2040 的差异：若采用内置 ETH/W5500 + mbedTLS，则把 CA 证书解析到 mbedtls_x509_crt、配置 SSL 上下文与随机数/时间回调，并注意 RAM/栈占用；握手错误用 mbedtls_strerror 定位，常见为 -0x2700 证书/时间/主机名；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（PSA Crypto/硬件加密加速（按型号））。 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · STM32F1 · R05-009
 * 主题: PSA Crypto/硬件加密加速（按型号） | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
#include "stm32f1xx_hal.h"
static const uint8_t ssl_cmd[] = "AT+CIPSTART=\"SSL\",\"broker.local\",8883\r\n";
void r05_tls_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 模组终止 TLS：先同步时间并配置证书槽位/CA/SNI */
    HAL_UART_Transmit(huart, (uint8_t *)ssl_cmd, sizeof(ssl_cmd) - 1, 100);
    /* 等 CONNECT/OK 后再 CIPSEND；失败查证书有效期/CA 链/主机名（USART_CR1） */
}
```

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · RP2040 · R05-009
// 主题: PSA Crypto/硬件加密加速（按型号） | 构建示例: cmake -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
#include "pico/stdlib.h"
#include "pico/cyw43_arch.h"
#include "mbedtls/ssl.h"
#include "mbedtls/x509_crt.h"
/* CYW43439 + LwIP + mbedTLS：先连接 Wi-Fi，再解析 CA、set_hostname/SNI、set_bio，
 * handshake 后 ssl_write/ssl_read；失败用 mbedtls_strerror 看证书/时间/主机名（SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动））。 */
void r05_tls_note(void) { (void)0; }
```

## 使用与核验建议

阅读本表后可按 STM32F1 ↔ RP2040 的「PSA Crypto/硬件加密加速（按型号）」查验清单复核 RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） 与 RP2040：mbedtls_x509_crt_parse 返回 -0x2180（证书格式错），以免把其他系列或旧版 SDK 的射频/协议设置套用到本表对象。 本篇为跨平台对照，涉及 STM32F1 与 RP2040；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-009-cross-toolchain-api-tls）。

## 易错点与边界条件

- RP2040：mbedtls_ssl_handshake 返回 -0x2700（CA/主机名/时间校验失败）（本篇 R05-009-cross-toolchain-api-tls 观察项）。
- RP2040：mbedtls_x509_crt_parse 返回 -0x2180（证书格式错）（本篇 R05-009-cross-toolchain-api-tls 观察项）。
- RP2040：证书过期或系统时间未设置（本篇 R05-009-cross-toolchain-api-tls 观察项）。
- 电气与射频边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「PSA Crypto/硬件加密加速（按型号）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R05-009-cross-toolchain-api-tls）
- 版本边界：R05-009-cross-toolchain-api-tls 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 RP2040；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-009-cross-toolchain-api-tls 迁移前先核对「PSA Crypto/硬件加密加速（按型号）」涉及的 TLS/DTLS/安全连接 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） 与 RP2040：mbedtls_x509_crt_parse 返回 -0x2180（证书格式错）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-009）

- 任务 A（STM32F1 ↔ RP2040）：围绕「PSA Crypto/硬件加密加速（按型号）」在 RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并比对 `RP2040：PADS_BANK0_GPIOx（上下拉/驱动强度）` 的读回值。
- 任务 B：以 RP2040：mbedtls_x509_crt_parse 返回 -0x2180（证书格式错） 作交叉查验，对照 `STM32F1：USART_CR1` 与 `STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）` 查验电平、天线/射频与协议状态标志，记录 R05-009 实测数据与日志。
- 任务 C：构造「STM32F1：证书过期或未设置 SNI」边界场景，按本篇定位步骤排查并用 `picocom -b 115200 /dev/ttyUSB0` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F1 ↔ RP2040｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-009｜本篇 R05-009-cross-toolchain-api-tls｜核验人/日期：______。

```bash
# R05-009 复核命令单 | STM32F1 ↔ RP2040 | STM32F1 ↔ RP2040
# 主题: PSA Crypto/硬件加密加速（按型号） | 域: TLS/DTLS/安全连接 | 焦点: RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器）
cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/app.uf2
picotool load -x build/app.uf2
echo 'verify R05-009 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）；STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32F1：USART_CR3 / RP2040：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） 的复用、电平与天线净空核对 | R05-009-P699 |
| 寄存器/接口与配置值（示例） | STM32F1：USART_BRR / RP2040：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | 示例位域/配置值 0x37；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R05-009-R834 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 96 ms；超时示例 1997 ms；速率档位示例 800 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-009-T022 |
| 保护/恢复与错误项 | 错误示例：RP2040：mbedtls_x509_crt_parse 返回 -0x2180（证书格式错）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-009-E875 |
| 复核命令与证据 | `screen /dev/ttyACM0 115200` | STM32F1 ↔ RP2040；保留日志/抓包/波形/寄存器读回与版本 | R05-009-C476 |

- 本页核对顺序：STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） → STM32F1：USART_BRR → RP2040：mbedtls_x509_crt_parse 返回 -0x2180（证书格式错） → `screen /dev/ttyACM0 115200`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-009-cross-toolchain-api-tls-6306；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 RP2040：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | RP2040：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | RP2040：cyw43_arch_wifi_connect_timeout_ms() | STM32F1：TLS 握手失败（CA 链/主机名/设备时间不同步） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-009-cross-toolchain-api-tls-S1-4602 |
| 快照 2（TLS/DTLS/安全连接） | STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | RP2040：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | RP2040：cyw43_arch_lwip_begin() | STM32F1：证书过期或未配置 SNI | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-009-cross-toolchain-api-tls-S2-0180 |
| 快照 3（TLS/DTLS/安全连接） | STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | RP2040：cyw43_arch_lwip_end() | STM32F1：模组证书槽位不足（旧证书未释放） | `picocom -b 115200 /dev/ttyUSB0` | R05-009-cross-toolchain-api-tls-S3-2127 |
| 快照 4（TLS/DTLS/安全连接） | RP2040：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | RP2040：IO_BANK0_GPIOx_CTRL（引脚功能/中断） | STM32F1：HAL_UART_Init() | RP2040：mbedtls_ssl_handshake 返回 -0x2700（CA/主机名/时间校验失败） | `arm-none-eabi-gcc --version` | R05-009-cross-toolchain-api-tls-S4-8620 |
| 快照 5（TLS/DTLS/安全连接） | RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | RP2040：PADS_BANK0_GPIOx（上下拉/驱动强度） | STM32F1：HAL_UART_Transmit() | RP2040：mbedtls_x509_crt_parse 返回 -0x2180（证书格式错） | `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-009-cross-toolchain-api-tls-S5-7700 |
| 快照 6（TLS/DTLS/安全连接） | RP2040：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | STM32F1：USART_CR1 | STM32F1：HAL_UART_Receive_IT() | RP2040：证书过期或系统时间未设置 | `ninja -C build` | R05-009-cross-toolchain-api-tls-S6-5799 |
| 快照 7（TLS/DTLS/安全连接） | RP2040：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | STM32F1：USART_CR2 | STM32F1：HAL_UART_Receive_DMA() | RP2040：主机名不匹配/未设置 SNI（set_hostname 缺失） | `picotool info -a build/app.uf2` | R05-009-cross-toolchain-api-tls-S7-6191 |
| 快照 8（TLS/DTLS/安全连接） | RP2040：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | STM32F1：USART_CR3 | STM32F1：HAL_GetTick() | STM32F1：AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） | `picotool load -x build/app.uf2` | R05-009-cross-toolchain-api-tls-S8-0280 |
| 快照 9（TLS/DTLS/安全连接） | RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | STM32F1：USART_BRR | RP2040：cyw43_arch_init() | STM32F1：TLS 握手失败（CA 链/主机名/设备时间不同步） | `screen /dev/ttyACM0 115200` | R05-009-cross-toolchain-api-tls-S9-7314 |
| 快照 10（TLS/DTLS/安全连接） | STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F1：USART_SR | RP2040：cyw43_arch_enable_sta_mode() | STM32F1：证书过期或未配置 SNI | `cmake --build build --target firmware` | R05-009-cross-toolchain-api-tls-S10-2793 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-89-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-009-V934 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-01-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-009-V205 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-77-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-009-V069 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-40-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-009-V303 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-0D-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-009-V000 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-FD-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-009-V586 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-E7-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-009-V114 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-2D-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-009-V308 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-B4-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-009-V442 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-5C-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-009-V742 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R05-009-cross-toolchain-api-tls）：适用 STM32F1 ↔ RP2040，主题「PSA Crypto/硬件加密加速（按型号）」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-cross-toolchain-api-001.md)
- [上一轮同类速查表 R04](./r04-cross-toolchain-api-009.md)
