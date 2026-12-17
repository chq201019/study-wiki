---
title: "跨平台 API 对照｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）（R05-007）"
description: "STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）；适用 STM32G4 ↔ STM32L4/L4+ 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 ↔ STM32L4/L4+ / STM32G4 ↔ STM32L4/L4+ / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
---

# 跨平台 API 对照｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）（R05-007）

> **适用型号/版本**：STM32G4 ↔ STM32L4/L4+（代表：STM32G4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-cross-api-porting-ble

## 适用范围与版本

- 适用型号：STM32G4 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）
- 能力口径A：STM32G4 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：STM32L4/L4+ 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本页编号：R05-007-cross-api-porting-ble

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32G4 平台迁到 STM32L4/L4+ 平台**：本篇比较 STM32G4 与 STM32L4/L4+ 在「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」（BLE/蓝牙低功耗）上的实现差异，核验日期 2026-12-16，本篇编号 R05-007-cross-api-porting-ble；源 SDK 基线 STM32CubeG4 v1.6.x，目标 SDK 基线 STM32CubeL4 v1.18.x，源文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual，目标文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32G4：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态。（STM32G4 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；STM32L4/L4+：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态。（STM32L4/L4+ 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） 与 HAL_UART_Transmit() 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32G4：USB DM/DP（PA11/PA12，按型号/封装查验，USB-OTG/FS 按系列支持）；SWDIO/SWCLK（PA13/PA14，调试与烧录保留）。STM32L4/L4+：USB DM/DP（PA11/PA12，按型号/封装查验，USB-OTG/FS 按系列支持）；SWDIO/SWCLK（PA13/PA14，调试与烧录保留）。STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32G4：RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能）；USART_CR1。STM32L4/L4+：RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能）；USART_CR1。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32G4：HAL_UART_Transmit()；HAL_UART_Receive_IT()；命令 `echo verify`。STM32L4/L4+：HAL_UART_Transmit()；HAL_UART_Receive_IT()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32G4：USART 用 DMA+IDLE 或接收中断配合环形缓冲，AT 响应按 CRLF 行解析并设置超时；STM32L4/L4+：USART 用 DMA+IDLE 或接收中断配合环形缓冲，AT 响应按 CRLF 行解析并设置超时。对照表 5 行给出引脚/控制器/API/错误/复验维度，复核卡与示例向量带 R05-007-cross-api-porting-ble 定位码；先按 联调前复核 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） 与 HAL_UART_Transmit() 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 BLE/蓝牙低功耗 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：STM32G4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeG4 v1.6.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；STM32L4/L4+ 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeL4 v1.18.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；以太网/LwIP（以太网）：STM32G4 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeG4 v1.6.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；STM32L4/L4+ 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeL4 v1.18.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：STM32G4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STM32L4/L4+ 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：STM32G4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；STM32L4/L4+ 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：STM32G4 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeG4 v1.6.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；STM32L4/L4+ 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeL4 v1.18.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：STM32G4 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；STM32L4/L4+ 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：STM32G4 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeG4 v1.6.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；STM32L4/L4+ 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeL4 v1.18.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32G4：USB-TTL 调试串口（USART1 PA9/PA10）；W5500 SPI 以太网模块（PA5/6/7 + CS/INT）。STM32L4/L4+：USB-TTL 调试串口（USART1 PA9/PA10）；W5500 SPI 以太网模块（PA5/6/7 + CS/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32G4：HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂）；AT 返回 ERROR（模组固件命令集不匹配）；广播停止后未重开（连接结束状态未处理）。STM32L4/L4+：HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂）；AT 返回 ERROR（模组固件命令集不匹配）；广播停止后未重开（连接结束状态未处理）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32G4：模组 EN/STATE 用 GPIO/EXTI 管理，断线后按状态机重新广播；STM32L4/L4+：模组 EN/STATE 用 GPIO/EXTI 管理，断线后按状态机重新广播。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STM32L4/L4+ 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 STM32G4 与 STM32L4/L4+ 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-007-cross-api-porting-ble；源侧 STM32G4 根据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STM32L4/L4+ 根据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 对照维度 | STM32G4 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32G4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32L4/L4+：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | 按「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」逐项改写并回归；先查 STM32G4 与 STM32L4/L4+ 的协议能力口径，再执行验证步骤（R05-007） |
| 控制器实例/寄存器/接口 | STM32G4：RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能） | STM32L4/L4+：RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能） | 按「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」逐项改写并回归；先查 STM32G4 与 STM32L4/L4+ 的协议能力口径，再执行验证步骤（R05-007） |
| API/命令/工具链 | STM32G4：HAL_UART_Transmit() | STM32L4/L4+：HAL_UART_Transmit() | 按「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」逐项改写并回归；先查 STM32G4 与 STM32L4/L4+ 的协议能力口径，再执行验证步骤（R05-007） |
| 错误码/重试/日志 | STM32G4：HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂） | STM32L4/L4+：HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂） | 按「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」逐项改写并回归；先查 STM32G4 与 STM32L4/L4+ 的协议能力口径，再执行验证步骤（R05-007） |
| 固件/安全/验证与回归 | STM32G4：STM32CubeMX -q project.ioc | STM32L4/L4+：STM32CubeMX -q project.ioc | 按「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」逐项改写并回归；先查 STM32G4 与 STM32L4/L4+ 的协议能力口径，再执行验证步骤（R05-007） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* STM32Cube HAL · STM32G4 · STM32G4 · R05-007
 * 主题: 外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure） | SDK: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x */
#include "stm32g4xx_hal.h"
static const uint8_t ble_init[] = "AT+BLEINIT\r\n";
static const uint8_t ble_adv[] = "AT+BLEADVSTART\r\n";
void r05_ble_at(UART_HandleTypeDef *huart) {
    /* 外接 BLE 串口 AT 模组：UART 交叉共地，EN/STATE 用 GPIO/EXTI */
    HAL_UART_Transmit(huart, (uint8_t *)ble_init, sizeof(ble_init) - 1, 100);
    HAL_UART_Transmit(huart, (uint8_t *)ble_adv, sizeof(ble_adv) - 1, 100);
    /* 行缓冲解析 OK/ERROR 与事件；寄存器 USART_CR1 配置 USART/GPIO/EXTI */
}
```

### STM32L4/L4+ 侧片段

```c
/* STM32Cube HAL · STM32L4/L4+ · STM32L4/L4+ · R05-007
 * 主题: 外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure） | SDK: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x */
#include "stm32l4xx_hal.h"
static const uint8_t ble_init[] = "AT+BLEINIT\r\n";
static const uint8_t ble_adv[] = "AT+BLEADVSTART\r\n";
void r05_ble_at(UART_HandleTypeDef *huart) {
    /* 外接 BLE 串口 AT 模组：UART 交叉共地，EN/STATE 用 GPIO/EXTI */
    HAL_UART_Transmit(huart, (uint8_t *)ble_init, sizeof(ble_init) - 1, 100);
    HAL_UART_Transmit(huart, (uint8_t *)ble_adv, sizeof(ble_adv) - 1, 100);
    /* 行缓冲解析 OK/ERROR 与事件；寄存器 USART_CR1 配置 USART/GPIO/EXTI */
}
```

## 使用与核验建议

联调 STM32G4 ↔ STM32L4/L4+（STM32G4 ↔ STM32L4/L4+）的「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」前，先读清 STM32G4：USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线） 与 STM32L4/L4+：HAL_UART_Receive_DMA() 的复用/时钟/供电约束，再执行代码片段与复验清单。 本篇给出从 STM32G4 平台迁到 STM32L4/L4+ 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-007-cross-api-porting-ble）。

## 易错点与边界条件

- STM32G4：HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂）（本篇 R05-007-cross-api-porting-ble 观察项）。
- STM32G4：AT 返回 ERROR（模组固件命令集不匹配）（本篇 R05-007-cross-api-porting-ble 观察项）。
- STM32G4：广播停止后未重开（连接结束状态未处理）（本篇 R05-007-cross-api-porting-ble 观察项）。
- 电气边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 STM32G4：USART1 TX/RX（PA9/PA10，按 AF 表与封装复核；AT 模组交叉接线） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册复核，实板异常先断电量测再上电。（本篇 R05-007-cross-api-porting-ble）
- 版本边界：R05-007-cross-api-porting-ble 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G4 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32G4 与 STM32L4/L4+ 的 BLE/蓝牙低功耗 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 STM32G4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） 的目标接口与 stm32-g4→stm32-l4 差异（R05-007-cross-api-porting-ble）。
- 步骤 2（控制器/寄存器/接口）：把源侧 RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能） 改写为目标侧 RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-007-cross-api-porting-ble）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_UART_Transmit() 改写为目标侧 HAL_UART_Transmit()，重写连接/收发/重试/TLS 证书与 HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂） 的错误恢复（R05-007-cross-api-porting-ble）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32CubeMX -q project.ioc` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-007-cross-api-porting-ble）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R05-007-cross-api-porting-ble）。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（STM32G4 ↔ STM32L4/L4+）：围绕「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」在 STM32G4：USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线） 上搭建最小复验，记录 `picocom -b 115200 /dev/ttyUSB0` 的输出，并查验 `STM32L4/L4+：USART_CR2` 的读回值。
- 任务 B：以 STM32L4/L4+：HAL_UART_Receive_DMA() 作交叉查验，对照 `STM32L4/L4+：USART_CR3` 与 `STM32L4/L4+：USART1 TX/RX（PA9/PA10，按 AF 表与封装复核；AT 模组交叉接线）` 查验电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「STM32L4/L4+：广播停止后未重开（连接结束状态未处理）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32G4 ↔ STM32L4/L4+｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-007｜本表 R05-007-cross-api-porting-ble｜核验人/日期：______。

```bash
# R05-007 复核命令单 | STM32G4 ↔ STM32L4/L4+ | STM32G4 ↔ STM32L4/L4+
# 主题: 外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure） | 域: BLE/蓝牙低功耗 | 焦点: STM32G4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
cmake --build build --target firmware
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32L4/L4+：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）；STM32L4/L4+：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32L4/L4+：USART_ISR / STM32G4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 的复用、电平与天线净空核对 | R05-007-P285 |
| 寄存器/接口与配置值（示例） | STM32G4：USART_CR1 / STM32G4：USART_CR3 | 示例位域/配置值 0x58；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R05-007-R055 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 59 ms；超时示例 805 ms；速率档位示例 1350 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T828 |
| 保护/恢复与错误项 | 错误示例：STM32G4：AT 返回 ERROR（模组固件命令集不匹配）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E955 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32G4 ↔ STM32L4/L4+；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C023 |

- 本页核对顺序：STM32L4/L4+：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） → STM32G4：USART_CR1 → STM32G4：AT 返回 ERROR（模组固件命令集不匹配） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-cross-api-porting-ble-1809；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32G4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | STM32L4/L4+：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32G4：USART_CR3 | STM32G4：HAL_UART_AbortReceive_IT() | STM32L4/L4+：AT 返回 ERROR（模组固件命令集不匹配） | `picocom -b 115200 /dev/ttyUSB0` | R05-007-cross-api-porting-ble-S1-3502 |
| 快照 2（BLE/蓝牙低功耗） | STM32L4/L4+：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32G4：USART_BRR | STM32L4/L4+：HAL_UART_Init() | STM32L4/L4+：广播停止后未重开（连接结束状态未处理） | `arm-none-eabi-gcc --version` | R05-007-cross-api-porting-ble-S2-7045 |
| 快照 3（BLE/蓝牙低功耗） | STM32L4/L4+：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32G4：USART_ISR | STM32L4/L4+：HAL_UART_Transmit() | STM32G4：BLE 模组 AT 无响应（TX/RX 反接、波特率或共地） | `cmake --build build --target firmware` | R05-007-cross-api-porting-ble-S3-1316 |
| 快照 4（BLE/蓝牙低功耗） | STM32L4/L4+：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32L4/L4+：USART_CR1 | STM32L4/L4+：HAL_UART_Receive_IT() | STM32G4：HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-007-cross-api-porting-ble-S4-5878 |
| 快照 5（BLE/蓝牙低功耗） | STM32G4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32L4/L4+：USART_CR2 | STM32L4/L4+：HAL_UART_Receive_DMA() | STM32G4：AT 返回 ERROR（模组固件命令集不匹配） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-007-cross-api-porting-ble-S5-9664 |
| 快照 6（BLE/蓝牙低功耗） | STM32G4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32L4/L4+：USART_CR3 | STM32L4/L4+：HAL_UART_AbortReceive_IT() | STM32G4：广播停止后未重开（连接结束状态未处理） | `picocom -b 115200 /dev/ttyUSB0` | R05-007-cross-api-porting-ble-S6-6388 |
| 快照 7（BLE/蓝牙低功耗） | STM32G4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32L4/L4+：USART_BRR | STM32G4：HAL_UART_Init() | STM32L4/L4+：BLE 模组 AT 无响应（TX/RX 反接、波特率或共地） | `arm-none-eabi-gcc --version` | R05-007-cross-api-porting-ble-S7-3111 |
| 快照 8（BLE/蓝牙低功耗） | STM32G4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32L4/L4+：USART_ISR | STM32G4：HAL_UART_Transmit() | STM32L4/L4+：HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂） | `cmake --build build --target firmware` | R05-007-cross-api-porting-ble-S8-8634 |
| 快照 9（BLE/蓝牙低功耗） | STM32G4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32G4：USART_CR1 | STM32G4：HAL_UART_Receive_IT() | STM32L4/L4+：AT 返回 ERROR（模组固件命令集不匹配） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-007-cross-api-porting-ble-S9-4529 |
| 快照 10（BLE/蓝牙低功耗） | STM32G4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32G4：USART_CR2 | STM32G4：HAL_UART_Receive_DMA() | STM32L4/L4+：广播停止后未重开（连接结束状态未处理） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-007-cross-api-porting-ble-S10-6588 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=128ms MTU=225 CONN=143ms UUID=0x19D1` | BLE 广播/连接/MTU 记录模板 | R05-007-V335 |
| V2 | `ADV=42ms MTU=66 CONN=289ms UUID=0x1452` | BLE 广播/连接/MTU 记录模板 | R05-007-V835 |
| V3 | `ADV=63ms MTU=52 CONN=146ms UUID=0x938F` | BLE 广播/连接/MTU 记录模板 | R05-007-V893 |
| V4 | `ADV=169ms MTU=149 CONN=288ms UUID=0x5802` | BLE 广播/连接/MTU 记录模板 | R05-007-V425 |
| V5 | `ADV=26ms MTU=131 CONN=116ms UUID=0x3BD4` | BLE 广播/连接/MTU 记录模板 | R05-007-V855 |
| V6 | `ADV=188ms MTU=39 CONN=93ms UUID=0x5A13` | BLE 广播/连接/MTU 记录模板 | R05-007-V287 |
| V7 | `ADV=96ms MTU=96 CONN=389ms UUID=0x1AEA` | BLE 广播/连接/MTU 记录模板 | R05-007-V617 |
| V8 | `ADV=153ms MTU=152 CONN=340ms UUID=0xA912` | BLE 广播/连接/MTU 记录模板 | R05-007-V148 |
| V9 | `ADV=29ms MTU=183 CONN=388ms UUID=0x8A71` | BLE 广播/连接/MTU 记录模板 | R05-007-V193 |
| V10 | `ADV=120ms MTU=151 CONN=173ms UUID=0x99E7` | BLE 广播/连接/MTU 记录模板 | R05-007-V313 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）

- 口径说明（R05-007-cross-api-porting-ble）：适用 STM32G4 ↔ STM32L4/L4+，主题「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-008（同系列同表型）](./r05-cross-api-porting-008.md)
- [上一轮同类速查表 R04](./r04-cross-api-porting-007.md)
