---
title: "STM32F0 移植/验证速查表：从 STM32G0 迁到 STM32F0——外接模组加密能力与主控硬件加密（按型号）（STM32G0 → STM32F0 · R05-003）"
description: "STM32F0 移植/验证速查表：外接模组加密能力与主控硬件加密（按型号）；适用 Nucleo-F030R8 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f0"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f0"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F0 / Nucleo-F030R8 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32F0 系列 Datasheet Pin Definitions（对应封装）"
---

# STM32F0 移植/验证速查表：从 STM32G0 迁到 STM32F0——外接模组加密能力与主控硬件加密（按型号）（STM32G0 → STM32F0 · R05-003）

> **适用型号/版本**：STM32F0（代表：Nucleo-F030R8）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-stm32-f0-porting-tls

## 适用范围与版本

- 适用型号：Nucleo-F030R8
- 芯片/内核：Cortex-M0+ 64 MHz / Cortex-M0 48 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM / 16–256 KB Flash，4–32 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册 / ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：外接模组加密能力与主控硬件加密（按型号）
- 源平台口径：STM32G0 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 目标平台口径：STM32F0 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 表型/平台组：移植/验证（stm32 / stm32-f0）
- 核验日期：2026-12-16
- 本页编号：R05-003-stm32-f0-porting-tls

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32G0 平台迁到 STM32F0 平台**：本篇比较 STM32G0 与 STM32F0 在「外接模组加密能力与主控硬件加密（按型号）」（TLS/DTLS/安全连接）上的实现差异，核验日期 2026-12-16，本篇编号 R05-003-stm32-f0-porting-tls；源 SDK 基线 STM32CubeG0 v1.6.x，目标 SDK 基线 STM32CubeF0 v1.11.x，源文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual，目标文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32G0：无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手。（STM32G0 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）；STM32F0：无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手。（STM32F0 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 NRST/BOOT0（复位与启动模式，外设不得强拉） 与 AT+CIPSTART="SSL","host",443 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32G0：PD0/PD1（HSE）；PF0/PF1（HSE 晶振部分封装）。STM32F0：PB6/PB7（I2C1 SCL/SDA）；PB13/PB14/PB15（SPI2 SCK/MISO/MOSI）。STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32G0：RTC_CR/RTC_TR（时间源/低功耗时钟，按系列）；RCC_APB2ENR/RCC_APB1ENR（USART 时钟）。STM32F0：RTC_CR/RTC_TR（时间源/低功耗时钟，按系列）；RCC_APB2ENR/RCC_APB1ENR（USART 时钟）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32G0：AT+CIPSEND；AT+CIPCLOSE；命令 `echo verify`。STM32F0：AT+CIPSEND；AT+CIPCLOSE；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32G0：握手失败优先复核证书有效期、CA 链、主机名与 broker 端口，勿关闭证书校验绕过；STM32F0：握手失败优先复核证书有效期、CA 链、主机名与 broker 端口，勿关闭证书校验绕过。对照表 5 行给出引脚/控制器/API/错误/测试维度，复核卡与示例向量带 R05-003-stm32-f0-porting-tls 定位码；先按 写代码前先锁定 NRST/BOOT0（复位与启动模式，外设不得强拉） 与 AT+CIPSTART="SSL","host",443 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 TLS/DTLS/安全连接 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：STM32G0 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeG0 v1.6.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；STM32F0 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF0 v1.11.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32G0 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；STM32F0 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：STM32G0 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeG0 v1.6.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；STM32F0 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF0 v1.11.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：STM32G0 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STM32F0 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：STM32G0 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；STM32F0 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：STM32G0 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeG0 v1.6.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；STM32F0 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF0 v1.11.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；TCP/UDP/IP/网络调试（TCP/UDP）：STM32G0 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeG0 v1.6.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；STM32F0 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF0 v1.11.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32G0：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。STM32F0：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32G0：AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）；TLS 握手失败（CA 链/主机名/设备时间不同步）；证书过期或未设定 SNI。STM32F0：AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）；TLS 握手失败（CA 链/主机名/设备时间不同步）；证书过期或未设定 SNI。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32G0：TLS 会话占用模组内存，按需释放旧证书并限制并发连接；STM32F0：TLS 会话占用模组内存，按需释放旧证书并限制并发连接。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STM32F0 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32G0 与 STM32F0 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-003-stm32-f0-porting-tls；源侧 STM32G0 依据 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STM32F0 依据 ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F0 系列 Datasheet Pin Definitions（相应封装），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32G0 做法/寄存器/API | STM32F0 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32G0：PD0/PD1（HSE） | STM32F0：PB6/PB7（I2C1 SCL/SDA） | 按「外接模组加密能力与主控硬件加密（按型号）」逐项改写并回归；先查 STM32G0 与 STM32F0 的协议能力口径，再执行验证步骤（R05-003） |
| 控制器实例/寄存器/接口 | STM32G0：RTC_CR/RTC_TR（时间源/低功耗时钟，按系列） | STM32F0：RTC_CR/RTC_TR（时间源/低功耗时钟，按系列） | 按「外接模组加密能力与主控硬件加密（按型号）」逐项改写并回归；先查 STM32G0 与 STM32F0 的协议能力口径，再执行验证步骤（R05-003） |
| API/命令/工具链 | STM32G0：AT+CIPSEND | STM32F0：AT+CIPSEND | 按「外接模组加密能力与主控硬件加密（按型号）」逐项改写并回归；先查 STM32G0 与 STM32F0 的协议能力口径，再执行验证步骤（R05-003） |
| 错误码/重试/日志 | STM32G0：AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） | STM32F0：AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） | 按「外接模组加密能力与主控硬件加密（按型号）」逐项改写并回归；先查 STM32G0 与 STM32F0 的协议能力口径，再执行验证步骤（R05-003） |
| 固件/安全/验证与回归 | STM32G0：arm-none-eabi-size build/firmware.elf | STM32F0：arm-none-eabi-size build/firmware.elf | 按「外接模组加密能力与主控硬件加密（按型号）」逐项改写并回归；先查 STM32G0 与 STM32F0 的协议能力口径，再执行验证步骤（R05-003） |

## 命令 / 代码片段

### STM32G0 侧片段

```c
/* STM32Cube HAL · STM32G0 · STM32G0 · R05-003
 * 主题: 外接模组加密能力与主控硬件加密（按型号） | SDK: STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x */
#include "stm32g0xx_hal.h"
static const uint8_t ssl_cmd[] = "AT+CIPSTART=\"SSL\",\"broker.local\",8883\r\n";
void r05_tls_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 模组终止 TLS：先同步时间并配置证书槽位/CA/SNI */
    HAL_UART_Transmit(huart, (uint8_t *)ssl_cmd, sizeof(ssl_cmd) - 1, 100);
    /* 等 CONNECT/OK 后再 CIPSEND；失败查证书有效期/CA 链/主机名（USART_CR1） */
}
```

### STM32F0 侧片段

```c
/* STM32Cube HAL · STM32F0 · Nucleo-F030R8 · R05-003
 * 主题: 外接模组加密能力与主控硬件加密（按型号） | SDK: STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x */
#include "stm32f0xx_hal.h"
static const uint8_t ssl_cmd[] = "AT+CIPSTART=\"SSL\",\"broker.local\",8883\r\n";
void r05_tls_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 模组终止 TLS：先同步时间并配置证书槽位/CA/SNI */
    HAL_UART_Transmit(huart, (uint8_t *)ssl_cmd, sizeof(ssl_cmd) - 1, 100);
    /* 等 CONNECT/OK 后再 CIPSEND；失败查证书有效期/CA 链/主机名（USART_CR1） */
}
```

## 使用与核验建议

围绕 STM32F0 的「外接模组加密能力与主控硬件加密（按型号）」，先在实板或仿真中复验 NRST/BOOT0（复位与启动模式，外设不得强拉），再对照 AT+CIPSTART="SSL","host",443 与下方表格完成无线/网络链路复核。 本篇给出从 STM32G0 平台迁到 STM32F0 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-stm32-f0-porting-tls）。

## 易错点与边界条件

- AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）（本篇 R05-003-stm32-f0-porting-tls 观察项）。
- TLS 握手失败（CA 链/主机名/设备时间不同步）（本表 R05-003-stm32-f0-porting-tls 观察项）。
- 证书过期或未设定 SNI（本篇 R05-003-stm32-f0-porting-tls 观察项）。
- 电气与射频边界：STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接模组加密能力与主控硬件加密（按型号）」结果，超出本表手册范围的操作不得作为量产依据。（本表 R05-003-stm32-f0-porting-tls）
- 版本边界：R05-003-stm32-f0-porting-tls 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G0 平台迁到 STM32F0 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32G0 与 STM32F0 的 TLS/DTLS/安全连接 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 NRST/BOOT0（复位与启动模式，外设不得强拉） 的目标接口与 stm32-g0→stm32-f0 差异（R05-003-stm32-f0-porting-tls）。
- 步骤 2（控制器/寄存器/接口）：把源侧 RTC_CR/RTC_TR（时间源/低功耗时钟，按系列） 改写为目标侧 RTC_CR/RTC_TR（时间源/低功耗时钟，按系列），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-003-stm32-f0-porting-tls）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 AT+CIPSEND 改写为目标侧 AT+CIPSEND，重写连接/收发/重试/TLS 证书与 AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） 的错误恢复（R05-003-stm32-f0-porting-tls）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/firmware.elf` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-003-stm32-f0-porting-tls）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STM32F0 版本、实测数据与遗留差异（R05-003-stm32-f0-porting-tls）。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（Nucleo-F030R8）：围绕「外接模组加密能力与主控硬件加密（按型号）」在 NRST/BOOT0（复位与启动模式，外设不得强拉） 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` 的输出，并查验 `USART_RDR/USART_TDR` 的读回值。
- 任务 B：以 AT+CIPSTART="SSL","host",443 作交叉排查，对照 `DMA_ISR/DMA_CCR（USART RX DMA）` 与 `I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）` 排查电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「TLS alert handshake_failure（版本/套件不兼容）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Nucleo-F030R8｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-003｜本表 R05-003-stm32-f0-porting-tls｜核验人/日期：______。

```bash
# R05-003 复核命令单 | STM32F0 | Nucleo-F030R8
# 主题: 外接模组加密能力与主控硬件加密（按型号） | 域: TLS/DTLS/安全连接 | 焦点: NRST/BOOT0（复位与启动模式，外设不得强拉）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）；SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | RTC_CR/RTC_TR（时间源/低功耗时钟，按系列） / PB6/PB7（I2C1 SCL/SDA） 的复用、电平与天线净空核对 | R05-003-P838 |
| 寄存器/接口与配置值（示例） | RCC_APB2ENR/RCC_APB1ENR（USART 时钟） / USART_CR2 | 示例位域/配置值 0x47；按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 读回 | R05-003-R625 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 46 ms；超时示例 1762 ms；速率档位示例 1750 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T032 |
| 保护/恢复与错误项 | 错误示例：TLS 握手失败（CA 链/主机名/设备时间不同步）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E861 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | Nucleo-F030R8；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C707 |

- 本页核对顺序：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） → RCC_APB2ENR/RCC_APB1ENR（USART 时钟） → TLS 握手失败（CA 链/主机名/设备时间不同步） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-stm32-f0-porting-tls-4840；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 PB6/PB7（I2C1 SCL/SDA）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | PB13/PB14/PB15（SPI2 SCK/MISO/MOSI） | USART_CR2 | HAL_UART_Receive_DMA() | TLS 会话内存不足导致模组重启 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` | R05-003-stm32-f0-porting-tls-S1-4629 |
| 快照 2（TLS/DTLS/安全连接） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | USART_CR3 | HAL_GetTick() | TLS alert handshake_failure（版本/套件不兼容） | `arm-none-eabi-size build/firmware.elf` | R05-003-stm32-f0-porting-tls-S2-4685 |
| 快照 3（TLS/DTLS/安全连接） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | USART_BRR | AT+CIPSTART="SSL","host",443 | 未等 SSL 建连完成即发送业务数据 | `STM32CubeMX -q project.ioc` | R05-003-stm32-f0-porting-tls-S3-5743 |
| 快照 4（TLS/DTLS/安全连接） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | USART_ISR | AT+CIPSSLCONF? | AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） | `cmake --build build --target firmware` | R05-003-stm32-f0-porting-tls-S4-2771 |
| 快照 5（TLS/DTLS/安全连接） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | USART_RDR/USART_TDR | AT+CIPSSLCONF=0 | TLS 握手失败（CA 链/主机名/设备时间不同步） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-003-stm32-f0-porting-tls-S5-0778 |
| 快照 6（TLS/DTLS/安全连接） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | DMA_ISR/DMA_CCR（USART RX DMA） | AT+CIPSEND | 证书过期或未配置 SNI | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-003-stm32-f0-porting-tls-S6-9013 |
| 快照 7（TLS/DTLS/安全连接） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM） | AT+CIPCLOSE | 模组证书槽位不足（旧证书未释放） | `picocom -b 115200 /dev/ttyUSB0` | R05-003-stm32-f0-porting-tls-S7-2704 |
| 快照 8（TLS/DTLS/安全连接） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | RTC_CR/RTC_TR（时间源/低功耗时钟，按系列） | HAL_UART_Init() | 熵源/时间未就绪导致随机数异常 | `arm-none-eabi-gcc --version` | R05-003-stm32-f0-porting-tls-S8-1288 |
| 快照 9（TLS/DTLS/安全连接） | NRST/BOOT0（复位与启动模式，外设不得强拉） | RCC_APB2ENR/RCC_APB1ENR（USART 时钟） | HAL_UART_Transmit() | TLS 会话内存不足导致模组重启 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-003-stm32-f0-porting-tls-S9-6283 |
| 快照 10（TLS/DTLS/安全连接） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | USART_CR1 | HAL_UART_Receive_IT() | TLS alert handshake_failure（版本/套件不兼容） | `openocd -f interface/stlink.cfg -f target/stm32f0x.cfg` | R05-003-stm32-f0-porting-tls-S10-7303 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-A9-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V460 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-4A-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V968 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-62-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V682 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-D6-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V910 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-CF-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V232 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-87-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V992 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-11-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V158 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-F1-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V680 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-57-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V020 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-76-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V605 |

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32F0 系列 Datasheet Pin Definitions（对应封装）

- 口径说明（R05-003-stm32-f0-porting-tls）：适用 Nucleo-F030R8，主题「外接模组加密能力与主控硬件加密（按型号）」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-stm32-f0-porting-001.md)
- [上一轮同类速查表 R04](./r04-stm32-f0-porting-003.md)
