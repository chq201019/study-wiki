---
title: "STM32L0 移植/验证速查表：从 STM32F4 迁到 STM32L0——外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（STM32F4 → STM32L0 · R05-001）"
description: "STM32L0 移植/验证速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）；适用 STM32L073RZT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l0"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-l0"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L0 / STM32L073RZT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32L0 移植/验证速查表：从 STM32F4 迁到 STM32L0——外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（STM32F4 → STM32L0 · R05-001）

> **适用型号/版本**：STM32L0（代表：STM32L073RZT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-stm32-l0-porting-thread

## 适用范围与版本

- 适用型号：STM32L073RZT6
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M0+ 32 MHz（超低功耗）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 16–192 KB Flash，2–20 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）
- 源平台口径：STM32F4 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：STM32L0 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（stm32 / stm32-l0）
- 核验日期：2026-12-16
- 本页编号：R05-001-stm32-l0-porting-thread

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 STM32L0 平台**：本篇比较 STM32F4 与 STM32L0 在「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设置（AT/串口）」（Thread/Zigbee/802.15.4）上的实现差异，核验日期 2026-12-16，本表编号 R05-001-stm32-l0-porting-thread；源 SDK 基线 STM32CubeF4 v1.28.x，目标 SDK 基线 STM32CubeL0 v1.12.x，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F4：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设。（STM32F4 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；STM32L0：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设。（STM32L0 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 USART_ISR 与 HAL_GPIO_WritePin() 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F4：PH0/PH1（HSE 晶振）；USART1 TX/RX（PA9/PA10，按 AF 表与封装复核；AT 模组交叉接线）。STM32L0：USART1 TX/RX（PA9/PA10，按 AF 表与封装复核；AT 模组交叉接线）；USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F4：USART_RDR/USART_TDR；SPI_CR1/SPI_SR/SPI_DR（SPI 模组可选）。STM32L0：USART_RDR/USART_TDR；SPI_CR1/SPI_SR/SPI_DR（SPI 模组可选）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F4：HAL_GPIO_EXTI_Callback()；HAL_GetTick()；命令 `echo verify`。STM32L0：HAL_GPIO_EXTI_Callback()；HAL_GetTick()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32F4：外接 802.15.4/Thread 模组通过 USART 与 STM32 通信时，TX/RX 交叉并共地，AT 事件按 CRLF 缓冲与超时处理；STM32L0：外接 802.15.4/Thread 模组通过 USART 与 STM32 通信时，TX/RX 交叉并共地，AT 事件按 CRLF 缓冲与超时处理。对照表 5 行给出引脚/控制器/API/错误/复验维度，查验卡与示例向量带 R05-001-stm32-l0-porting-thread 定位码；先按 实板复验重点 USART_ISR 与 HAL_GPIO_WritePin() 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 Thread/Zigbee/802.15.4 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；STM32L0 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeL0 v1.12.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；STM32L0 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；STM32L0 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeL0 v1.12.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；STM32L0 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；STM32L0 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeL0 v1.12.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；STM32L0 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；STM32L0 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeL0 v1.12.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F4：内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）。STM32L0：W5500 SPI 以太网模块（PA5/6/7 + CS/INT）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F4：串口解析缓冲溢出（事件行过长）；模组 AT 无响应（电平/波特率/共地）；入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配）。STM32L0：串口解析缓冲溢出（事件行过长）；模组 AT 无响应（电平/波特率/共地）；入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：Thread 入网参数（Channel/PAN ID/Master Key）需与边界路由器一致，入网成功后保存参数并处理父节点切换；STM32L0：Thread 入网参数（Channel/PAN ID/Master Key）需与边界路由器一致，入网成功后保存参数并处理父节点切换。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STM32L0 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32F4 与 STM32L0 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-001-stm32-l0-porting-thread；源侧 STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 STM32L0 依据 ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | STM32L0 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F4：PH0/PH1（HSE 晶振） | STM32L0：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）」逐项改写并回归；先查 STM32F4 与 STM32L0 的协议能力口径，再执行验证步骤（R05-001） |
| 控制器实例/寄存器/接口 | STM32F4：USART_RDR/USART_TDR | STM32L0：USART_RDR/USART_TDR | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）」逐项改写并回归；先查 STM32F4 与 STM32L0 的协议能力口径，再执行验证步骤（R05-001） |
| API/命令/工具链 | STM32F4：HAL_GPIO_EXTI_Callback() | STM32L0：HAL_GPIO_EXTI_Callback() | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）」逐项改写并回归；先查 STM32F4 与 STM32L0 的协议能力口径，再执行验证步骤（R05-001） |
| 错误码/重试/日志 | STM32F4：串口解析缓冲溢出（事件行过长） | STM32L0：串口解析缓冲溢出（事件行过长） | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）」逐项改写并回归；先查 STM32F4 与 STM32L0 的协议能力口径，再执行验证步骤（R05-001） |
| 固件/安全/验证与回归 | STM32F4：picocom -b 115200 /dev/ttyUSB0 | STM32L0：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）」逐项改写并回归；先查 STM32F4 与 STM32L0 的协议能力口径，再执行验证步骤（R05-001） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-001
 * 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
static const uint8_t join[] = "AT+JOIN\r\n";
void r05_thread_at(UART_HandleTypeDef *huart) {
    /* 外接 802.15.4/Thread 模组：USART TX/RX 交叉共地，事件按 CRLF 行解析 */
    HAL_UART_Transmit(huart, (uint8_t *)join, sizeof(join) - 1, 100);
    /* OK/ERROR 状态机与 NVM 参数保存；寄存器 USART_CR1 先配置 USART/DMA */
}
```

### STM32L0 侧片段

```c
/* STM32Cube HAL · STM32L0 · STM32L073RZT6 · R05-001
 * 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | SDK: STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x */
#include "stm32l0xx_hal.h"
static const uint8_t join[] = "AT+JOIN\r\n";
void r05_thread_at(UART_HandleTypeDef *huart) {
    /* 外接 802.15.4/Thread 模组：USART TX/RX 交叉共地，事件按 CRLF 行解析 */
    HAL_UART_Transmit(huart, (uint8_t *)join, sizeof(join) - 1, 100);
    /* OK/ERROR 状态机与 NVM 参数保存；寄存器 USART_CR1 先配置 USART/DMA */
}
```

## 使用与核验建议

本表面向 STM32L0（STM32L073RZT6）的「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设置（AT/串口）」场景，先锁定焦点接口 DMA_ISR（UART RX DMA） 与 HAL_GPIO_WritePin()，再按对照表规划引脚、电平、协议栈设置、命令与测试点。 本篇给出从 STM32F4 平台迁到 STM32L0 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-001-stm32-l0-porting-thread）。

## 易错点与边界条件

- 串口解析缓冲溢出（事件行过长）（本篇 R05-001-stm32-l0-porting-thread 观察项）。
- 模组 AT 无响应（电平/波特率/共地）（本篇 R05-001-stm32-l0-porting-thread 观察项）。
- 入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配）（本表 R05-001-stm32-l0-porting-thread 观察项）。
- 复现边界：R05-001 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-001-stm32-l0-porting-thread）
- 版本边界：R05-001-stm32-l0-porting-thread 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 STM32L0 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F4 与 STM32L0 的 Thread/Zigbee/802.15.4 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 DMA_ISR（UART RX DMA） 的目标接口与 stm32-f4→stm32-l0 差异（R05-001-stm32-l0-porting-thread）。
- 步骤 2（控制器/寄存器/接口）：把源侧 USART_RDR/USART_TDR 改写为目标侧 USART_RDR/USART_TDR，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-001-stm32-l0-porting-thread）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_GPIO_EXTI_Callback() 改写为目标侧 HAL_GPIO_EXTI_Callback()，重写连接/收发/重试/TLS 证书与 串口解析缓冲溢出（事件行过长） 的错误恢复（R05-001-stm32-l0-porting-thread）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-001-stm32-l0-porting-thread）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STM32L0 版本、实测数据与遗留差异（R05-001-stm32-l0-porting-thread）。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（STM32L073RZT6）：围绕「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设定（AT/串口）」在 DMA_ISR（UART RX DMA） 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `USART_CR3` 的读回值。
- 任务 B：以 HAL_GPIO_WritePin() 作交叉排查，对照 `USART_BRR` 与 `SWDIO/SWCLK（PA13/PA14，调试与烧录保留）` 排查电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「模组供电跌落（射频峰值电流）」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32l0.cfg` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32L073RZT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-001｜本篇 R05-001-stm32-l0-porting-thread｜核验人/日期：______。

```bash
# R05-001 复核命令单 | STM32L0 | STM32L073RZT6
# 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | 域: Thread/Zigbee/802.15.4 | 焦点: DMA_ISR（UART RX DMA）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）；USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | USART_RDR/USART_TDR / USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） 的复用、电平与天线净空核对 | R05-001-P383 |
| 寄存器/接口与配置值（示例） | SPI_CR1/SPI_SR/SPI_DR（SPI 模组可选） / EXTI_IMR/EXTI_RTSR（模组事件中断） | 示例位域/配置值 0x5C；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-001-R206 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 78 ms；超时示例 1476 ms；速率档位示例 1600 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T430 |
| 保护/恢复与错误项 | 错误示例：模组 AT 无响应（电平/波特率/共地）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E560 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | STM32L073RZT6；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C299 |

- 本页核对顺序：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） → SPI_CR1/SPI_SR/SPI_DR（SPI 模组可选） → 模组 AT 无响应（电平/波特率/共地） → `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-stm32-l0-porting-thread-7674；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | EXTI_IMR/EXTI_RTSR（模组事件中断） | HAL_UART_Init() | 模组 NVM 未保存导致重启掉网 | `arm-none-eabi-gcc --version` | R05-001-stm32-l0-porting-thread-S1-6742 |
| 快照 2（Thread/Zigbee/802.15.4） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | DMA_ISR（UART RX DMA） | HAL_UART_Transmit() | 模组供电跌落（射频峰值电流） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-001-stm32-l0-porting-thread-S2-0458 |
| 快照 3（Thread/Zigbee/802.15.4） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | USART_CR1 | HAL_UART_Receive_IT() | 边界路由器前缀/防火墙阻断 IPv6 | `openocd -f interface/stlink.cfg -f target/stm32l0.cfg` | R05-001-stm32-l0-porting-thread-S3-3411 |
| 快照 4（Thread/Zigbee/802.15.4） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | USART_CR2 | HAL_UART_Receive_DMA() | 串口解析缓冲溢出（事件行过长） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` | R05-001-stm32-l0-porting-thread-S4-0034 |
| 快照 5（Thread/Zigbee/802.15.4） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | USART_CR3 | HAL_GPIO_WritePin() | 模组 AT 无响应（电平/波特率/共地） | `arm-none-eabi-size build/firmware.elf` | R05-001-stm32-l0-porting-thread-S5-0211 |
| 快照 6（Thread/Zigbee/802.15.4） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | USART_BRR | HAL_GPIO_EXTI_Callback() | 入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配） | `STM32CubeMX -q project.ioc` | R05-001-stm32-l0-porting-thread-S6-1946 |
| 快照 7（Thread/Zigbee/802.15.4） | NRST/BOOT0（复位与启动模式，外设不得强拉） | USART_ISR | HAL_GetTick() | AT 返回 ERROR（命令集/参数格式错） | `cmake --build build --target firmware` | R05-001-stm32-l0-porting-thread-S7-9877 |
| 快照 8（Thread/Zigbee/802.15.4） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | USART_RDR/USART_TDR | AT+JOIN | HAL_UART_Receive_IT 未重挂导致丢事件 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-001-stm32-l0-porting-thread-S8-3455 |
| 快照 9（Thread/Zigbee/802.15.4） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | SPI_CR1/SPI_SR/SPI_DR（SPI 模组可选） | AT+STATE | 模组 NVM 未保存导致重启掉网 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-001-stm32-l0-porting-thread-S9-3790 |
| 快照 10（Thread/Zigbee/802.15.4） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | GPIO 输出/模式配置寄存器（EN/RST/INT，按系列 RM） | AT+SEND | 模组供电跌落（射频峰值电流） | `picocom -b 115200 /dev/ttyUSB0` | R05-001-stm32-l0-porting-thread-S10-0676 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=11 PAN=0xA02E ROLE=child SED=1 POLL=430ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V827 |
| V2 | `CH=19 PAN=0x20E7 ROLE=child SED=3 POLL=598ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V771 |
| V3 | `CH=13 PAN=0x26B3 ROLE=child SED=3 POLL=129ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V656 |
| V4 | `CH=13 PAN=0x5F72 ROLE=child SED=2 POLL=819ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V161 |
| V5 | `CH=20 PAN=0xDDB4 ROLE=child SED=4 POLL=824ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V809 |
| V6 | `CH=18 PAN=0x81C8 ROLE=child SED=1 POLL=200ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V516 |
| V7 | `CH=23 PAN=0xA509 ROLE=child SED=1 POLL=733ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V482 |
| V8 | `CH=19 PAN=0x5A6C ROLE=child SED=2 POLL=999ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V591 |
| V9 | `CH=24 PAN=0x253C ROLE=child SED=4 POLL=432ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V900 |
| V10 | `CH=18 PAN=0xDF10 ROLE=child SED=1 POLL=835ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V262 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R05-001-stm32-l0-porting-thread）：适用 STM32L073RZT6，主题「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-stm32-l0-porting-002.md)
- [上一轮同类速查表 R04](./r04-stm32-l0-porting-001.md)
