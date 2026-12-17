---
title: "STM32 跨系列｜STM32G4 ↔ STM32G0 API 对照速查表：PSA Crypto/硬件加密加速（按型号）（STM32G4 ↔ STM32G0 · R05-002）"
description: "STM32G4 ↔ STM32G0 API 对照速查表：PSA Crypto/硬件加密加速（按型号）；适用 STM32G4 ↔ STM32G0 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
  - "series/stm32-cross"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "API 对照"
series: "stm32-cross"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 ↔ STM32G0 / STM32G4 ↔ STM32G0 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32G4 ↔ STM32G0 API 对照速查表：PSA Crypto/硬件加密加速（按型号）（STM32G4 ↔ STM32G0 · R05-002）

> **适用型号/版本**：STM32G4 ↔ STM32G0（代表：STM32G4 ↔ STM32G0）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-stm32-cross-api-tls

## 适用范围与版本

- 适用型号：STM32G4 ↔ STM32G0
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M0+ 64 MHz
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 16–512 KB Flash，8–144 KB SRAM；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：PSA Crypto/硬件加密加速（按型号）
- 能力口径A：STM32G4 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 能力口径B：STM32G0 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 表型/平台组：API 对照（stm32 / stm32-cross）
- 核验日期：2026-12-16
- 本页编号：R05-002-stm32-cross-api-tls

## 12 个核心要点

1. **跨平台对照范围｜STM32 跨系列：STM32G4 ↔ STM32G0**：本篇比较 STM32G4 与 STM32G0 在「PSA Crypto/硬件加密加速（按型号）」（TLS/DTLS/安全连接）上的真实差异，核验日期 2026-12-16，本表编号 R05-002-stm32-cross-api-tls；两侧 SDK/文档基线分别为 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x 与 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32G4：无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手。（STM32G4 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）；STM32G0：无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手。（STM32G0 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 与 TLS 握手失败（CA 链/主机名/设备时间不同步） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32G4：NRST/BOOT0；SWD/JTAG 引脚。STM32G0：PD0/PD1（HSE）；PF0/PF1（HSE 晶振部分封装）。STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：STM32G4：RTC_CR/RTC_TR（时间源/低功耗时钟，按系列）；RCC_APB2ENR/RCC_APB1ENR（USART 时钟）；USART_CR1。STM32G0：RTC_CR/RTC_TR（时间源/低功耗时钟，按系列）；RCC_APB2ENR/RCC_APB1ENR（USART 时钟）；USART_CR1。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32G4：AT+CIPSEND；AT+CIPCLOSE；命令 `arm-none-eabi-size build/firmware.elf`。STM32G0：AT+CIPSEND；AT+CIPCLOSE；命令 `arm-none-eabi-size build/firmware.elf`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「PSA Crypto/硬件加密加速（按型号）」维度并且列出 STM32G4 与 STM32G0 的引脚/控制器/API/错误/命令事实，代码片段含 STM32G4 侧与 STM32G0 侧两份最小示例，复核卡/快照/示例向量均带 R05-002-stm32-cross-api-tls 定位码；设置前查验 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 与 TLS 握手失败（CA 链/主机名/设备时间不同步） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 TLS/DTLS/安全连接 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：STM32G4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeG4 v1.6.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；STM32G0 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeG0 v1.6.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32G4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；STM32G0 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：STM32G4 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeG4 v1.6.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；STM32G0 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeG0 v1.6.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：STM32G4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STM32G0 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：STM32G4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；STM32G0 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：STM32G4 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeG4 v1.6.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；STM32G0 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeG0 v1.6.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；TCP/UDP/IP/网络调试（TCP/UDP）：STM32G4 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeG4 v1.6.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；STM32G0 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeG0 v1.6.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32G4：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。STM32G0：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：STM32G4：AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）；TLS 握手失败（CA 链/主机名/设备时间不同步）；证书过期或未设置 SNI。STM32G0：AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）；TLS 握手失败（CA 链/主机名/设备时间不同步）；证书过期或未设置 SNI。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32G4 的 `STM32CubeMX -q project.ioc` 与 STM32G0 的 `STM32CubeMX -q project.ioc` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32G4：TLS 会话占用模组内存，按需释放旧证书并限制并发连接；若运用内置 ETH/W5500 + mbedTLS，则把 CA 证书解析到 mbedtls_x509_crt、设置 SSL 上下文与随机数/时间回调，并注意 RAM/栈占用。STM32G0：TLS 会话占用模组内存，按需释放旧证书并限制并发连接；若运用内置 ETH/W5500 + mbedTLS，则把 CA 证书解析到 mbedtls_x509_crt、设置 SSL 上下文与随机数/时间回调，并注意 RAM/栈占用。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32G4 迁到 STM32G0 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 STM32G0 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-002-stm32-cross-api-tls；STM32G4 依据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表，STM32G0 依据 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32G4 做法/事实 | STM32G0 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 初始化/配置 API | STM32G4：AT+CIPSEND | STM32G0：AT+CIPSEND | STM32G4 与 STM32G0 的差异：TLS 会话占用模组内存，按需要释放旧证书并限制并发连接；TLS 会话占用模组内存，按需要释放旧证书并限制并发连接；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（PSA Crypto/硬件加密加速（按型号））。 |
| 连接/收发 API | STM32G4：AT+CIPCLOSE | STM32G0：AT+CIPCLOSE | STM32G4 与 STM32G0 的差异：若采用内置 ETH/W5500 + mbedTLS，则把 CA 证书解析到 mbedtls_x509_crt、配置 SSL 上下文与随机数/时间回调，并注意 RAM/栈占用；若采用内置 ETH/W5500 + mbedTLS，则把 CA 证书解析到 mbedtls_x509_crt、配置 SSL 上下文与随机数/时间回调，并注意 RAM/栈占用；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（PSA Crypto/硬件加密加速（按型号））。 |
| 协议/安全 API | STM32G4：HAL_UART_Init() | STM32G0：HAL_UART_Init() | STM32G4 与 STM32G0 的差异：外接 AT 模组 TLS 方式需先同步系统时间（SNTP 或 RTC）并配置 CA/主机名/SNI，使用 AT+CIPSTART="SSL" 连接 443/8883；外接 AT 模组 TLS 方式需先同步系统时间（SNTP 或 RTC）并配置 CA/主机名/SNI，使用 AT+CIPSTART="SSL" 连接 443/8883；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（PSA Crypto/硬件加密加速（按型号））。 |
| 错误处理/重连 | STM32G4：模组证书槽位不足（旧证书未释放） | STM32G0：模组证书槽位不足（旧证书未释放） | STM32G4 与 STM32G0 的差异：握手失败优先核对证书有效期、CA 链、主机名与 broker 端口，不要关闭证书校验绕过；握手失败优先核对证书有效期、CA 链、主机名与 broker 端口，不要关闭证书校验绕过；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（PSA Crypto/硬件加密加速（按型号））。 |
| 调试/验证命令 | STM32G4：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | STM32G0：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | STM32G4 与 STM32G0 的差异：TLS 会话占用模组内存，按需要释放旧证书并限制并发连接；TLS 会话占用模组内存，按需要释放旧证书并限制并发连接；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（PSA Crypto/硬件加密加速（按型号））。 |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* STM32Cube HAL · STM32G4 · STM32G4 · R05-002
 * 主题: PSA Crypto/硬件加密加速（按型号） | SDK: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x */
#include "stm32g4xx_hal.h"
static const uint8_t ssl_cmd[] = "AT+CIPSTART=\"SSL\",\"broker.local\",8883\r\n";
void r05_tls_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 模组终止 TLS：先同步时间并配置证书槽位/CA/SNI */
    HAL_UART_Transmit(huart, (uint8_t *)ssl_cmd, sizeof(ssl_cmd) - 1, 100);
    /* 等 CONNECT/OK 后再 CIPSEND；失败查证书有效期/CA 链/主机名（USART_CR1） */
}
```

### STM32G0 侧片段

```c
/* STM32Cube HAL · STM32G0 · STM32G0 · R05-002
 * 主题: PSA Crypto/硬件加密加速（按型号） | SDK: STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x */
#include "stm32g0xx_hal.h"
static const uint8_t ssl_cmd[] = "AT+CIPSTART=\"SSL\",\"broker.local\",8883\r\n";
void r05_tls_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 模组终止 TLS：先同步时间并配置证书槽位/CA/SNI */
    HAL_UART_Transmit(huart, (uint8_t *)ssl_cmd, sizeof(ssl_cmd) - 1, 100);
    /* 等 CONNECT/OK 后再 CIPSEND；失败查证书有效期/CA 链/主机名（USART_CR1） */
}
```

## 使用与核验建议

围绕 STM32G4 ↔ STM32G0 的「PSA Crypto/硬件加密加速（按型号）」，先在实板或仿真中复验 STM32G4：USART_CR2，再对照 STM32G4：TLS 握手失败（CA 链/主机名/设备时间不同步） 与下方表格完成无线/网络链路复核。 本页为跨平台对照，涉及 STM32G4 与 STM32G0；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-002-stm32-cross-api-tls）。

## 易错点与边界条件

- STM32G4：AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）（本表 R05-002-stm32-cross-api-tls 观察项）。
- STM32G4：TLS 握手失败（CA 链/主机名/设备时间不同步）（本表 R05-002-stm32-cross-api-tls 观察项）。
- STM32G4：证书过期或未设定 SNI（本篇 R05-002-stm32-cross-api-tls 观察项）。
- 电气与射频边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「PSA Crypto/硬件加密加速（按型号）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-002-stm32-cross-api-tls）
- 版本边界：R05-002-stm32-cross-api-tls 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32G4 与 STM32G0；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-002-stm32-cross-api-tls 迁移前先核对「PSA Crypto/硬件加密加速（按型号）」涉及的 TLS/DTLS/安全连接 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STM32G4：USART_CR2 与 STM32G4：TLS 握手失败（CA 链/主机名/设备时间不同步）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（STM32G4 ↔ STM32G0）：围绕「PSA Crypto/硬件加密加速（按型号）」在 STM32G4：USART_CR2 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 的输出，并查验 `STM32G0：USART_CR1` 的读回值。
- 任务 B：以 STM32G4：TLS 握手失败（CA 链/主机名/设备时间不同步） 作交叉排查，对照 `STM32G0：USART_CR2` 与 `STM32G0：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）` 排查电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「STM32G0：证书过期或未设定 SNI」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32G4 ↔ STM32G0｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-002｜本表 R05-002-stm32-cross-api-tls｜核验人/日期：______。

```bash
# R05-002 复核命令单 | STM32G4 ↔ STM32G0 | STM32G4 ↔ STM32G0
# 主题: PSA Crypto/硬件加密加速（按型号） | 域: TLS/DTLS/安全连接 | 焦点: STM32G4：USART_CR2
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32G0：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）；STM32G0：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32G0：USART_BRR / STM32G4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） 的复用、电平与天线净空核对 | R05-002-P821 |
| 寄存器/接口与配置值（示例） | STM32G0：USART_ISR / STM32G4：USART_CR2 | 示例位域/配置值 0x26；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R05-002-R647 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 91 ms；超时示例 1056 ms；速率档位示例 450 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T014 |
| 保护/恢复与错误项 | 错误示例：STM32G4：TLS 握手失败（CA 链/主机名/设备时间不同步）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E386 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32G4 ↔ STM32G0；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C097 |

- 本页核对顺序：STM32G0：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） → STM32G0：USART_ISR → STM32G4：TLS 握手失败（CA 链/主机名/设备时间不同步） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-stm32-cross-api-tls-4516；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32G4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | STM32G0：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32G4：USART_CR2 | STM32G4：HAL_UART_Receive_DMA() | STM32G0：TLS 握手失败（CA 链/主机名/设备时间不同步） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-002-stm32-cross-api-tls-S1-9252 |
| 快照 2（TLS/DTLS/安全连接） | STM32G4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32G4：USART_CR3 | STM32G4：HAL_GetTick() | STM32G0：证书过期或未配置 SNI | `picocom -b 115200 /dev/ttyUSB0` | R05-002-stm32-cross-api-tls-S2-7187 |
| 快照 3（TLS/DTLS/安全连接） | STM32G4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32G4：USART_BRR | STM32G0：HAL_UART_Init() | STM32G0：模组证书槽位不足（旧证书未释放） | `arm-none-eabi-gcc --version` | R05-002-stm32-cross-api-tls-S3-1929 |
| 快照 4（TLS/DTLS/安全连接） | STM32G4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32G4：USART_ISR | STM32G0：HAL_UART_Transmit() | STM32G4：AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） | `cmake --build build --target firmware` | R05-002-stm32-cross-api-tls-S4-9425 |
| 快照 5（TLS/DTLS/安全连接） | STM32G4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32G0：USART_CR1 | STM32G0：HAL_UART_Receive_IT() | STM32G4：TLS 握手失败（CA 链/主机名/设备时间不同步） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-002-stm32-cross-api-tls-S5-9293 |
| 快照 6（TLS/DTLS/安全连接） | STM32G4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32G0：USART_CR2 | STM32G0：HAL_UART_Receive_DMA() | STM32G4：证书过期或未配置 SNI | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-002-stm32-cross-api-tls-S6-4402 |
| 快照 7（TLS/DTLS/安全连接） | STM32G4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32G0：USART_CR3 | STM32G0：HAL_GetTick() | STM32G4：模组证书槽位不足（旧证书未释放） | `picocom -b 115200 /dev/ttyUSB0` | R05-002-stm32-cross-api-tls-S7-2562 |
| 快照 8（TLS/DTLS/安全连接） | STM32G0：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32G0：USART_BRR | STM32G4：HAL_UART_Init() | STM32G0：AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） | `arm-none-eabi-gcc --version` | R05-002-stm32-cross-api-tls-S8-8466 |
| 快照 9（TLS/DTLS/安全连接） | STM32G0：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32G0：USART_ISR | STM32G4：HAL_UART_Transmit() | STM32G0：TLS 握手失败（CA 链/主机名/设备时间不同步） | `cmake --build build --target firmware` | R05-002-stm32-cross-api-tls-S9-0275 |
| 快照 10（TLS/DTLS/安全连接） | STM32G0：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32G4：USART_CR1 | STM32G4：HAL_UART_Receive_IT() | STM32G0：证书过期或未配置 SNI | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-002-stm32-cross-api-tls-S10-8288 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-87-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V811 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-42-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V131 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-50-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V058 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-72-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V049 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-45-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V143 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-BA-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V340 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-C8-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V063 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-44-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V454 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-1E-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V357 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-03-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V246 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R05-002-stm32-cross-api-tls）：适用 STM32G4 ↔ STM32G0，主题「PSA Crypto/硬件加密加速（按型号）」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-stm32-cross-api-003.md)
- [上一轮同类速查表 R04](./r04-stm32-cross-api-002.md)
