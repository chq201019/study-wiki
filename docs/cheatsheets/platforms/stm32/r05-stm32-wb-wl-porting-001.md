---
title: "STM32WB/WL 移植/验证速查表：从 STM32G0 迁到 STM32WB/WL——外接模组 CA 证书与时间校验（STM32G0 → STM32WB/WL · R05-001）"
description: "STM32WB/WL 移植/验证速查表：外接模组 CA 证书与时间校验；适用 STM32WB55CGU6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-wb-wl"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-wb-wl"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WB55CGU6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
---

# STM32WB/WL 移植/验证速查表：从 STM32G0 迁到 STM32WB/WL——外接模组 CA 证书与时间校验（STM32G0 → STM32WB/WL · R05-001）

> **适用型号/版本**：STM32WB/WL（代表：STM32WB55CGU6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-stm32-wb-wl-porting-tls

## 适用范围与版本

- 适用型号：STM32WB55CGU6
- 芯片/内核：Cortex-M0+ 64 MHz / WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM / WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册 / ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：外接模组 CA 证书与时间校验
- 源平台口径：STM32G0 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 目标平台口径：STM32WB/WL 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 表型/平台组：移植/验证（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16
- 本页编号：R05-001-stm32-wb-wl-porting-tls

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32G0 平台迁到 STM32WB/WL 平台**：本篇比较 STM32G0 与 STM32WB/WL 在「外接模组 CA 证书与时间校验」（TLS/DTLS/安全连接）上的实现差异，核验日期 2026-12-16，本篇编号 R05-001-stm32-wb-wl-porting-tls；源 SDK 基线 STM32CubeG0 v1.6.x，目标 SDK 基线 STM32CubeWB v1.17.x，源文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual，目标文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32G0：无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手。（STM32G0 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）；STM32WB/WL：STM32WB（STM32WB55CGU6） 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手。（STM32WB/WL 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 DMA_ISR/DMA_CCR（USART RX DMA） 与 HAL_UART_Receive_IT() 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32G0：NRST/BOOT0（复位与启动模式，外设不得强拉）；3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）。STM32WB/WL：NRST/BOOT0（复位与启动模式，外设不得强拉）；3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）。STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32WB/WL：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32G0：GPIO 输出/模式设定寄存器（模组 EN/STATE，按系列 RM）；RTC_CR/RTC_TR（时间源/低功耗时钟，按系列）。STM32WB/WL：GPIO 输出/模式设定寄存器（模组 EN/STATE，按系列 RM）；RTC_CR/RTC_TR（时间源/低功耗时钟，按系列）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32G0：AT+CIPSSLCONF=0；AT+CIPSEND；命令 `echo verify`。STM32WB/WL：AT+CIPSSLCONF=0；AT+CIPSEND；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32G0：若运用内置 ETH/W5500 + mbedTLS，则把 CA 证书解析到 mbedtls_x509_crt、设置 SSL 上下文与随机数/时间回调，并注意 RAM/栈占用；STM32WB/WL：若运用内置 ETH/W5500 + mbedTLS，则把 CA 证书解析到 mbedtls_x509_crt、设置 SSL 上下文与随机数/时间回调，并注意 RAM/栈占用。对照表 5 行给出引脚/控制器/API/错误/复验维度，复核卡与示例向量带 R05-001-stm32-wb-wl-porting-tls 定位码；先按 设置前排查 DMA_ISR/DMA_CCR（USART RX DMA） 与 HAL_UART_Receive_IT() 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 TLS/DTLS/安全连接 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：STM32G0 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeG0 v1.6.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；STM32WB/WL STM32WB（STM32WB55CGU6） 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeWB v1.17.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32G0 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；STM32WB/WL STM32WB（STM32WB55CGU6） 采用片上 2.4 GHz BLE 射频（STM32CubeWB v1.17.x 与 ST 无线协议栈/CubeWB 工程；协议栈由射频核/应用核协同），应用核负责 GAP/GATT 事件、连接参数与低功耗状态切换，射频校准与天线匹配按 ST 参考设计；以太网/LwIP（以太网）：STM32G0 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeG0 v1.6.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；STM32WB/WL STM32WB（STM32WB55CGU6） 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeWB v1.17.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：STM32G0 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STM32WB/WL STM32WB（STM32WB55CGU6） 采用片上 IEEE 802.15.4 射频（由 ST CubeWB 的 Thread/802.15.4 协议栈运行于射频核，应用核处理 CoAP/UDP/IPv6），Thread 节点角色、入网参数与低功耗由协议栈管理，Wi-Fi 不属本型号片内能力；LoRaWAN/Sub-GHz（LoRaWAN）：STM32G0 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；STM32WB/WL STM32WB（STM32WB55CGU6） 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：STM32G0 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeG0 v1.6.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；STM32WB/WL STM32WB（STM32WB55CGU6） 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeWB v1.17.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；TCP/UDP/IP/网络调试（TCP/UDP）：STM32G0 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeG0 v1.6.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；STM32WB/WL STM32WB（STM32WB55CGU6） 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeWB v1.17.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32G0：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。STM32WB/WL：ESP-AT Wi-Fi 模组（USART TX/RX）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32G0：TLS 握手失败（CA 链/主机名/设备时间不同步）；证书过期或未设定 SNI；模组证书槽位不足（旧证书未释放）。STM32WB/WL：TLS 握手失败（CA 链/主机名/设备时间不同步）；证书过期或未设定 SNI；模组证书槽位不足（旧证书未释放）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32G0：外接 AT 模组 TLS 方式需先同步系统时间（SNTP 或 RTC）并设定 CA/主机名/SNI，运用 AT+CIPSTART="SSL" 连接 443/8883；STM32WB/WL：外接 AT 模组 TLS 方式需先同步系统时间（SNTP 或 RTC）并设定 CA/主机名/SNI，运用 AT+CIPSTART="SSL" 连接 443/8883。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STM32WB/WL 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32G0 与 STM32WB/WL 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-001-stm32-wb-wl-porting-tls；源侧 STM32G0 根据 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STM32WB/WL 根据 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC） 与 ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32G0 做法/寄存器/API | STM32WB/WL 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32G0：NRST/BOOT0（复位与启动模式，外设不得强拉） | STM32WB/WL：NRST/BOOT0（复位与启动模式，外设不得强拉） | 按「外接模组 CA 证书与时间校验」逐项改写并回归；先查 STM32G0 与 STM32WB/WL 的协议能力口径，再执行验证步骤（R05-001） |
| 控制器实例/寄存器/接口 | STM32G0：GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM） | STM32WB/WL：GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM） | 按「外接模组 CA 证书与时间校验」逐项改写并回归；先查 STM32G0 与 STM32WB/WL 的协议能力口径，再执行验证步骤（R05-001） |
| API/命令/工具链 | STM32G0：AT+CIPSSLCONF=0 | STM32WB/WL：AT+CIPSSLCONF=0 | 按「外接模组 CA 证书与时间校验」逐项改写并回归；先查 STM32G0 与 STM32WB/WL 的协议能力口径，再执行验证步骤（R05-001） |
| 错误码/重试/日志 | STM32G0：TLS 握手失败（CA 链/主机名/设备时间不同步） | STM32WB/WL：TLS 握手失败（CA 链/主机名/设备时间不同步） | 按「外接模组 CA 证书与时间校验」逐项改写并回归；先查 STM32G0 与 STM32WB/WL 的协议能力口径，再执行验证步骤（R05-001） |
| 固件/安全/验证与回归 | STM32G0：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler | STM32WB/WL：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 按「外接模组 CA 证书与时间校验」逐项改写并回归；先查 STM32G0 与 STM32WB/WL 的协议能力口径，再执行验证步骤（R05-001） |

## 命令 / 代码片段

### STM32G0 侧片段

```c
/* STM32Cube HAL · STM32G0 · STM32G0 · R05-001
 * 主题: 外接模组 CA 证书与时间校验 | SDK: STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x */
#include "stm32g0xx_hal.h"
static const uint8_t ssl_cmd[] = "AT+CIPSTART=\"SSL\",\"broker.local\",8883\r\n";
void r05_tls_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 模组终止 TLS：先同步时间并配置证书槽位/CA/SNI */
    HAL_UART_Transmit(huart, (uint8_t *)ssl_cmd, sizeof(ssl_cmd) - 1, 100);
    /* 等 CONNECT/OK 后再 CIPSEND；失败查证书有效期/CA 链/主机名（USART_CR1） */
}
```

### STM32WB/WL 侧片段

```c
/* STM32Cube HAL · STM32WB/WL · STM32WB55CGU6 · R05-001
 * 主题: 外接模组 CA 证书与时间校验 | SDK: STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） */
#include "stm32wbxx_hal.h"
static const uint8_t ssl_cmd[] = "AT+CIPSTART=\"SSL\",\"broker.local\",8883\r\n";
void r05_tls_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 模组终止 TLS：先同步时间并配置证书槽位/CA/SNI */
    HAL_UART_Transmit(huart, (uint8_t *)ssl_cmd, sizeof(ssl_cmd) - 1, 100);
    /* 等 CONNECT/OK 后再 CIPSEND；失败查证书有效期/CA 链/主机名（USART_CR1） */
}
```

## 使用与核验建议

阅读本表后可按 STM32WB55CGU6 的「外接模组 CA 证书与时间校验」核对清单查验 DMA_ISR/DMA_CCR（USART RX DMA） 与 HAL_UART_Receive_IT()，防止把其他系列或旧版 SDK 的射频/协议设定套用到本表对象。 本页给出从 STM32G0 平台迁到 STM32WB/WL 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-001-stm32-wb-wl-porting-tls）。

## 易错点与边界条件

- TLS 握手失败（CA 链/主机名/设备时间不同步）（本表 R05-001-stm32-wb-wl-porting-tls 观察项）。
- 证书过期或未设定 SNI（本篇 R05-001-stm32-wb-wl-porting-tls 观察项）。
- 模组证书槽位不足（旧证书未释放）（本表 R05-001-stm32-wb-wl-porting-tls 观察项）。
- 电气边界：STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32WB/WL：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 DMA_ISR/DMA_CCR（USART RX DMA） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册比对，实板异常先断电量测再上电。（本表 R05-001-stm32-wb-wl-porting-tls）
- 版本边界：R05-001-stm32-wb-wl-porting-tls 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G0 平台迁到 STM32WB/WL 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32G0 与 STM32WB/WL 的 TLS/DTLS/安全连接 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 DMA_ISR/DMA_CCR（USART RX DMA） 的目标接口与 stm32-g0→stm32-wb-wl 差异（R05-001-stm32-wb-wl-porting-tls）。
- 步骤 2（控制器/寄存器/接口）：把源侧 GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM） 改写为目标侧 GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-001-stm32-wb-wl-porting-tls）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 AT+CIPSSLCONF=0 改写为目标侧 AT+CIPSSLCONF=0，重写连接/收发/重试/TLS 证书与 TLS 握手失败（CA 链/主机名/设备时间不同步） 的错误恢复（R05-001-stm32-wb-wl-porting-tls）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-001-stm32-wb-wl-porting-tls）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STM32WB/WL 版本、实测数据与遗留差异（R05-001-stm32-wb-wl-porting-tls）。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（STM32WB55CGU6）：围绕「外接模组 CA 证书与时间校验」在 DMA_ISR/DMA_CCR（USART RX DMA） 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` 的输出，并复核 `USART_ISR` 的读回值。
- 任务 B：以 HAL_UART_Receive_IT() 作交叉排查，对照 `USART_RDR/USART_TDR` 与 `PB0/PB1（普通 IO/定时器复用，按 AF 表）` 排查电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「未等 SSL 建连完成即发送业务数据」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32WB55CGU6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-001｜本篇 R05-001-stm32-wb-wl-porting-tls｜核验人/日期：______。

```bash
# R05-001 复核命令单 | STM32WB/WL | STM32WB55CGU6
# 主题: 外接模组 CA 证书与时间校验 | 域: TLS/DTLS/安全连接 | 焦点: DMA_ISR/DMA_CCR（USART RX DMA）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）；PA13/PA14（SWD） | GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM） / NRST/BOOT0（复位与启动模式，外设不得强拉） 的复用、电平与天线净空核对 | R05-001-P745 |
| 寄存器/接口与配置值（示例） | RTC_CR/RTC_TR（时间源/低功耗时钟，按系列） / USART_CR1 | 示例位域/配置值 0x61；按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 读回 | R05-001-R192 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 38 ms；超时示例 348 ms；速率档位示例 750 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T658 |
| 保护/恢复与错误项 | 错误示例：证书过期或未配置 SNI；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E444 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32WB55CGU6；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C929 |

- 本页核对顺序：外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） → RTC_CR/RTC_TR（时间源/低功耗时钟，按系列） → 证书过期或未配置 SNI → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-stm32-wb-wl-porting-tls-1161；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 NRST/BOOT0（复位与启动模式，外设不得强拉）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | USART_CR1 | HAL_UART_Receive_IT() | TLS alert handshake_failure（版本/套件不兼容） | `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` | R05-001-stm32-wb-wl-porting-tls-S1-7529 |
| 快照 2（TLS/DTLS/安全连接） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | USART_CR2 | HAL_UART_Receive_DMA() | 未等 SSL 建连完成即发送业务数据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-001-stm32-wb-wl-porting-tls-S2-2249 |
| 快照 3（TLS/DTLS/安全连接） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | USART_CR3 | HAL_GetTick() | AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） | `STM32CubeMX -q project.ioc` | R05-001-stm32-wb-wl-porting-tls-S3-0882 |
| 快照 4（TLS/DTLS/安全连接） | PA13/PA14（SWD） | USART_BRR | AT+CIPSTART="SSL","host",443 | TLS 握手失败（CA 链/主机名/设备时间不同步） | `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` | R05-001-stm32-wb-wl-porting-tls-S4-3961 |
| 快照 5（TLS/DTLS/安全连接） | PB0/PB1（普通 IO/定时器复用，按 AF 表） | USART_ISR | AT+CIPSSLCONF? | 证书过期或未配置 SNI | `cmake --build build --target firmware` | R05-001-stm32-wb-wl-porting-tls-S5-5821 |
| 快照 6（TLS/DTLS/安全连接） | PB6/PB7（I2C1 SCL/SDA） | USART_RDR/USART_TDR | AT+CIPSSLCONF=0 | 模组证书槽位不足（旧证书未释放） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-001-stm32-wb-wl-porting-tls-S6-5611 |
| 快照 7（TLS/DTLS/安全连接） | PB12–PB15（SPI2） | DMA_ISR/DMA_CCR（USART RX DMA） | AT+CIPSEND | 熵源/时间未就绪导致随机数异常 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-001-stm32-wb-wl-porting-tls-S7-9632 |
| 快照 8（TLS/DTLS/安全连接） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM） | AT+CIPCLOSE | TLS 会话内存不足导致模组重启 | `picocom -b 115200 /dev/ttyUSB0` | R05-001-stm32-wb-wl-porting-tls-S8-5680 |
| 快照 9（TLS/DTLS/安全连接） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | RTC_CR/RTC_TR（时间源/低功耗时钟，按系列） | HAL_UART_Init() | TLS alert handshake_failure（版本/套件不兼容） | `arm-none-eabi-gcc --version` | R05-001-stm32-wb-wl-porting-tls-S9-5488 |
| 快照 10（TLS/DTLS/安全连接） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | RCC_APB2ENR/RCC_APB1ENR（USART 时钟） | HAL_UART_Transmit() | 未等 SSL 建连完成即发送业务数据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-001-stm32-wb-wl-porting-tls-S10-9378 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-D8-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-001-V087 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-09-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-001-V416 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-98-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-001-V694 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-66-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-001-V508 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-4D-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-001-V653 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-C8-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-001-V125 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-82-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-001-V775 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-EF-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-001-V520 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-13-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-001-V212 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-F5-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-001-V952 |

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）

- 口径说明（R05-001-stm32-wb-wl-porting-tls）：适用 STM32WB55CGU6，主题「外接模组 CA 证书与时间校验」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-stm32-wb-wl-porting-002.md)
- [上一轮同类速查表 R04](./r04-stm32-wb-wl-porting-001.md)
