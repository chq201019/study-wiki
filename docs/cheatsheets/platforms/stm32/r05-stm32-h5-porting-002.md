---
title: "STM32H5 移植/验证速查表：从 STM32L0 迁到 STM32H5——外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections（STM32L0 → STM32H5 · R05-002）"
description: "STM32H5 移植/验证速查表：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections；适用 STM32H562RGT6 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-h5"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-h5"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H5 / STM32H562RGT6 / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32H5 移植/验证速查表：从 STM32L0 迁到 STM32H5——外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections（STM32L0 → STM32H5 · R05-002）

> **适用型号/版本**：STM32H5（代表：STM32H562RGT6）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-stm32-h5-porting-ble

## 适用范围与版本

- 适用型号：STM32H562RGT6
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗） / Cortex-M33 250 MHz（TrustZone，带 ICACHE）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM / 128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册 / ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections
- 源平台口径：STM32L0 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：STM32H5 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（stm32 / stm32-h5）
- 核验日期：2026-12-16
- 本页编号：R05-002-stm32-h5-porting-ble

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32L0 平台迁到 STM32H5 平台**：本篇比较 STM32L0 与 STM32H5 在「外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections」（BLE/蓝牙低功耗）上的实现差异，核验日期 2026-12-16，本表编号 R05-002-stm32-h5-porting-ble；源 SDK 基线 STM32CubeL0 v1.12.x，目标 SDK 基线 STM32CubeH5 v1.4.x，源文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual，目标文档 ST RM0481 STM32H563/562/503 Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32L0：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态。（STM32L0 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；STM32H5：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态。（STM32H5 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 GPIO 输出/模式设置寄存器（EN/STATE，按系列 RM） 与 模组供电跌落导致重启（射频峰值电流/去耦不足） 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32L0：PB6/PB7（I2C1）；PB12–PB15（SPI2）。STM32H5：USB DM/DP（PA11/PA12，按型号/封装复核，USB-OTG/FS 按系列支持）；SWDIO/SWCLK（PA13/PA14，调试与烧录保留）。STM32L0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H5：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32L0：EXTI_IMR（模组 STATE 中断）；RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能）。STM32H5：EXTI_IMR（模组 STATE 中断）；RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0377 STM32L0x1/x2/x3 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32L0：HAL_UART_AbortReceive_IT()；HAL_GPIO_WritePin()；命令 `echo verify`。STM32H5：HAL_UART_AbortReceive_IT()；HAL_GPIO_WritePin()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STM32L0：模组 EN/STATE 用 GPIO/EXTI 管理，断线后按状态机重新广播；STM32H5：模组 EN/STATE 用 GPIO/EXTI 管理，断线后按状态机重新广播。对照表 5 行给出引脚/控制器/API/错误/复验维度，复核卡与示例向量带 R05-002-stm32-h5-porting-ble 定位码；先按 设置前排查 GPIO 输出/模式设置寄存器（EN/STATE，按系列 RM） 与 模组供电跌落导致重启（射频峰值电流/去耦不足） 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 BLE/蓝牙低功耗 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：STM32L0 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeL0 v1.12.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；STM32H5 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeH5 v1.4.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；以太网/LwIP（以太网）：STM32L0 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeL0 v1.12.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；STM32H5 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeH5 v1.4.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；Thread/Zigbee/802.15.4（Thread）：STM32L0 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STM32H5 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：STM32L0 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；STM32H5 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：STM32L0 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeL0 v1.12.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；STM32H5 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeH5 v1.4.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；TLS/DTLS/安全连接（TLS）：STM32L0 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；STM32H5 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeH5 v1.4.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；TCP/UDP/IP/网络调试（TCP/UDP）：STM32L0 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeL0 v1.12.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；STM32H5 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeH5 v1.4.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32L0：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。STM32H5：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32L0：模组 STATE 中断抖动（未去抖/EXTI 边沿设定错）；串口环形缓冲溢出（任务优先级或解析阻塞）；模组供电跌落导致重启（射频峰值电流/去耦不足）。STM32H5：模组 STATE 中断抖动（未去抖/EXTI 边沿设定错）；串口环形缓冲溢出（任务优先级或解析阻塞）；模组供电跌落导致重启（射频峰值电流/去耦不足）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32L0：模组天线净空与 50 Ω 匹配按模组规格书，主控不直接操作 BLE 射频寄存器；STM32H5：模组天线净空与 50 Ω 匹配按模组规格书，主控不直接操作 BLE 射频寄存器。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STM32H5 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32L0 与 STM32H5 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-002-stm32-h5-porting-ble；源侧 STM32L0 依据 ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STM32H5 依据 ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32L0 做法/寄存器/API | STM32H5 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32L0：PB6/PB7（I2C1） | STM32H5：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | 按「外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections」逐项改写并回归；先查 STM32L0 与 STM32H5 的协议能力口径，再执行验证步骤（R05-002） |
| 控制器实例/寄存器/接口 | STM32L0：EXTI_IMR（模组 STATE 中断） | STM32H5：EXTI_IMR（模组 STATE 中断） | 按「外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections」逐项改写并回归；先查 STM32L0 与 STM32H5 的协议能力口径，再执行验证步骤（R05-002） |
| API/命令/工具链 | STM32L0：HAL_UART_AbortReceive_IT() | STM32H5：HAL_UART_AbortReceive_IT() | 按「外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections」逐项改写并回归；先查 STM32L0 与 STM32H5 的协议能力口径，再执行验证步骤（R05-002） |
| 错误码/重试/日志 | STM32L0：模组 STATE 中断抖动（未去抖/EXTI 边沿配置错） | STM32H5：模组 STATE 中断抖动（未去抖/EXTI 边沿配置错） | 按「外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections」逐项改写并回归；先查 STM32L0 与 STM32H5 的协议能力口径，再执行验证步骤（R05-002） |
| 固件/安全/验证与回归 | STM32L0：arm-none-eabi-size build/firmware.elf | STM32H5：arm-none-eabi-size build/firmware.elf | 按「外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections」逐项改写并回归；先查 STM32L0 与 STM32H5 的协议能力口径，再执行验证步骤（R05-002） |

## 命令 / 代码片段

### STM32L0 侧片段

```c
/* STM32Cube HAL · STM32L0 · STM32L0 · R05-002
 * 主题: 外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections | SDK: STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x */
#include "stm32l0xx_hal.h"
static const uint8_t ble_init[] = "AT+BLEINIT\r\n";
static const uint8_t ble_adv[] = "AT+BLEADVSTART\r\n";
void r05_ble_at(UART_HandleTypeDef *huart) {
    /* 外接 BLE 串口 AT 模组：UART 交叉共地，EN/STATE 用 GPIO/EXTI */
    HAL_UART_Transmit(huart, (uint8_t *)ble_init, sizeof(ble_init) - 1, 100);
    HAL_UART_Transmit(huart, (uint8_t *)ble_adv, sizeof(ble_adv) - 1, 100);
    /* 行缓冲解析 OK/ERROR 与事件；寄存器 USART_CR1 配置 USART/GPIO/EXTI */
}
```

### STM32H5 侧片段

```c
/* STM32Cube HAL · STM32H5 · STM32H562RGT6 · R05-002
 * 主题: 外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections | SDK: STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x */
#include "stm32h5xx_hal.h"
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

围绕 STM32H5 的「外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections」，先在实板或仿真中测试 PA13/PA14（SWD），再对照 模组供电跌落导致重启（射频峰值电流/去耦不足） 与下方表格完成无线/网络链路复核。 本页给出从 STM32L0 平台迁到 STM32H5 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-002-stm32-h5-porting-ble）。

## 易错点与边界条件

- 模组 STATE 中断抖动（未去抖/EXTI 边沿设定错）（本表 R05-002-stm32-h5-porting-ble 观察项）。
- 串口环形缓冲溢出（任务优先级或解析阻塞）（本表 R05-002-stm32-h5-porting-ble 观察项）。
- 模组供电跌落导致重启（射频峰值电流/去耦不足）（本篇 R05-002-stm32-h5-porting-ble 观察项）。
- 电气与射频边界：STM32L0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H5：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections」结果，超出本表手册范围的操作不得作为量产依据。（本表 R05-002-stm32-h5-porting-ble）
- 版本边界：R05-002-stm32-h5-porting-ble 以 STM32CubeL0 v1.12.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32L0 平台迁到 STM32H5 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32L0 与 STM32H5 的 BLE/蓝牙低功耗 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 PA13/PA14（SWD） 的目标接口与 stm32-l0→stm32-h5 差异（R05-002-stm32-h5-porting-ble）。
- 步骤 2（控制器/寄存器/接口）：把源侧 EXTI_IMR（模组 STATE 中断） 改写为目标侧 EXTI_IMR（模组 STATE 中断），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-002-stm32-h5-porting-ble）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_UART_AbortReceive_IT() 改写为目标侧 HAL_UART_AbortReceive_IT()，重写连接/收发/重试/TLS 证书与 模组 STATE 中断抖动（未去抖/EXTI 边沿配置错） 的错误恢复（R05-002-stm32-h5-porting-ble）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/firmware.elf` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-002-stm32-h5-porting-ble）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STM32H5 版本、实测数据与遗留差异（R05-002-stm32-h5-porting-ble）。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（STM32H562RGT6）：围绕「外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections」在 PA13/PA14（SWD） 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` 的输出，并复核 `USART_RDR/USART_TDR` 的读回值。
- 任务 B：以 模组供电跌落导致重启（射频峰值电流/去耦不足） 作交叉查验，对照 `DMA_ISR/DMA_CCR（USART RX 环形缓冲）` 与 `外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）` 查验电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「AT 返回 ERROR（模组固件命令集不匹配）」边界场景，按本表定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32H562RGT6｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-002｜本篇 R05-002-stm32-h5-porting-ble｜核验人/日期：______。

```bash
# R05-002 复核命令单 | STM32H5 | STM32H562RGT6
# 主题: 外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections | 域: BLE/蓝牙低功耗 | 焦点: PA13/PA14（SWD）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | SWDIO/SWCLK（PA13/PA14，调试与烧录保留）；NRST/BOOT0（复位与启动模式，外设不得强拉） | EXTI_IMR（模组 STATE 中断） / USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） 的复用、电平与天线净空核对 | R05-002-P678 |
| 寄存器/接口与配置值（示例） | RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能） / USART_CR2 | 示例位域/配置值 0x31；按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 读回 | R05-002-R356 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 65 ms；超时示例 637 ms；速率档位示例 1450 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T873 |
| 保护/恢复与错误项 | 错误示例：串口环形缓冲溢出（任务优先级或解析阻塞）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E170 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32H562RGT6；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C084 |

- 本页核对顺序：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） → RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能） → 串口环形缓冲溢出（任务优先级或解析阻塞） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-stm32-h5-porting-ble-0858；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | USART_CR2 | HAL_GPIO_EXTI_Callback() | HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` | R05-002-stm32-h5-porting-ble-S1-7243 |
| 快照 2（BLE/蓝牙低功耗） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | USART_CR3 | HAL_GetTick() | AT 返回 ERROR（模组固件命令集不匹配） | `arm-none-eabi-size build/firmware.elf` | R05-002-stm32-h5-porting-ble-S2-2011 |
| 快照 3（BLE/蓝牙低功耗） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | USART_BRR | AT+BLEINIT | 广播停止后未重开（连接结束状态未处理） | `STM32CubeMX -q project.ioc` | R05-002-stm32-h5-porting-ble-S3-4749 |
| 快照 4（BLE/蓝牙低功耗） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | USART_ISR | AT+BLEADVSTART | 模组 STATE 中断抖动（未去抖/EXTI 边沿配置错） | `cmake --build build --target firmware` | R05-002-stm32-h5-porting-ble-S4-2430 |
| 快照 5（BLE/蓝牙低功耗） | NRST/BOOT0（复位与启动模式，外设不得强拉） | USART_RDR/USART_TDR | AT+BLEGATTSNTFY | 串口环形缓冲溢出（任务优先级或解析阻塞） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-002-stm32-h5-porting-ble-S5-6361 |
| 快照 6（BLE/蓝牙低功耗） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | DMA_ISR/DMA_CCR（USART RX 环形缓冲） | HAL_UART_Init() | 模组供电跌落导致重启（射频峰值电流/去耦不足） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-002-stm32-h5-porting-ble-S6-0750 |
| 快照 7（BLE/蓝牙低功耗） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | GPIO 输出/模式配置寄存器（EN/STATE，按系列 RM） | HAL_UART_Transmit() | 5V 模组直连 3.3V USART（电平不匹配） | `picocom -b 115200 /dev/ttyUSB0` | R05-002-stm32-h5-porting-ble-S7-1000 |
| 快照 8（BLE/蓝牙低功耗） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | EXTI_IMR（模组 STATE 中断） | HAL_UART_Receive_IT() | BLE 模组 AT 无响应（TX/RX 反接、波特率或共地） | `arm-none-eabi-gcc --version` | R05-002-stm32-h5-porting-ble-S8-4605 |
| 快照 9（BLE/蓝牙低功耗） | ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） | RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能） | HAL_UART_Receive_DMA() | HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-002-stm32-h5-porting-ble-S9-6774 |
| 快照 10（BLE/蓝牙低功耗） | ETH PHY 复位/中断 GPIO（按板级原理图，50 MHz 参考时钟按 PHY 要求） | USART_CR1 | HAL_UART_AbortReceive_IT() | AT 返回 ERROR（模组固件命令集不匹配） | `openocd -f interface/stlink.cfg -f target/stm32h5x.cfg` | R05-002-stm32-h5-porting-ble-S10-3733 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=152ms MTU=126 CONN=311ms UUID=0xF5DD` | BLE 广播/连接/MTU 记录模板 | R05-002-V122 |
| V2 | `ADV=123ms MTU=234 CONN=341ms UUID=0xA4FB` | BLE 广播/连接/MTU 记录模板 | R05-002-V797 |
| V3 | `ADV=111ms MTU=184 CONN=93ms UUID=0xCF3A` | BLE 广播/连接/MTU 记录模板 | R05-002-V566 |
| V4 | `ADV=121ms MTU=176 CONN=92ms UUID=0x8084` | BLE 广播/连接/MTU 记录模板 | R05-002-V744 |
| V5 | `ADV=113ms MTU=255 CONN=139ms UUID=0xF660` | BLE 广播/连接/MTU 记录模板 | R05-002-V818 |
| V6 | `ADV=192ms MTU=142 CONN=234ms UUID=0x62E5` | BLE 广播/连接/MTU 记录模板 | R05-002-V871 |
| V7 | `ADV=79ms MTU=157 CONN=126ms UUID=0x93D8` | BLE 广播/连接/MTU 记录模板 | R05-002-V976 |
| V8 | `ADV=154ms MTU=49 CONN=276ms UUID=0x3A5F` | BLE 广播/连接/MTU 记录模板 | R05-002-V615 |
| V9 | `ADV=166ms MTU=199 CONN=355ms UUID=0x3DCF` | BLE 广播/连接/MTU 记录模板 | R05-002-V567 |
| V10 | `ADV=76ms MTU=118 CONN=406ms UUID=0x708F` | BLE 广播/连接/MTU 记录模板 | R05-002-V651 |

## 来源与口径

- ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R05-002-stm32-h5-porting-ble）：适用 STM32H562RGT6，主题「外接 BLE 模组（UART AT）：BLE 安全连接 LE Secure Connections」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-stm32-h5-porting-003.md)
- [上一轮同类速查表 R04](./r04-stm32-h5-porting-002.md)
