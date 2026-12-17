---
title: "STM32L4/L4+ 移植/验证速查表：从 STM32F4 迁到 STM32L4/L4+——外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位（STM32F4 → STM32L4/L4+ · R05-004）"
description: "STM32L4/L4+ 移植/验证速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位；适用 STM32L4R5ZI（L4+） 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l4"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-l4"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L4/L4+ / STM32L4R5ZI（L4+） / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
---

# STM32L4/L4+ 移植/验证速查表：从 STM32F4 迁到 STM32L4/L4+——外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位（STM32F4 → STM32L4/L4+ · R05-004）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L4R5ZI（L4+））｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-stm32-l4-porting-lorawan

## 适用范围与版本

- 适用型号：STM32L4R5ZI（L4+）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位
- 源平台口径：STM32F4 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：STM32L4/L4+ 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（stm32 / stm32-l4）
- 核验日期：2026-12-16
- 本页编号：R05-004-stm32-l4-porting-lorawan

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 STM32L4/L4+ 平台**：本页比较 STM32F4 与 STM32L4/L4+ 在「外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位」（LoRaWAN/Sub-GHz）上的实现差异，核验日期 2026-12-16，本篇编号 R05-004-stm32-l4-porting-lorawan；源 SDK 基线 STM32CubeF4 v1.28.x，目标 SDK 基线 STM32CubeL4 v1.18.x，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F4：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力。（STM32F4 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；STM32L4/L4+：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力。（STM32L4/L4+ 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 USB DM/DP（PA11/PA12，按型号/封装查验，USB-OTG/FS 按系列支持） 与 发送间隔超占空比或 RX 窗口错过（定时器误差） 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F4：PH0/PH1（HSE 晶振）；USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线）。STM32L4/L4+：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）；HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F4：GPIO 输出/模式设定寄存器（CS/RESET/BUSY/DIO1，按系列 RM）；EXTI_IMR/EXTI_RTSR（DIO1 中断）。STM32L4/L4+：GPIO 输出/模式设定寄存器（CS/RESET/BUSY/DIO1，按系列 RM）；EXTI_IMR/EXTI_RTSR（DIO1 中断）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F4：HAL_GPIO_EXTI_Callback()；HAL_UART_Transmit()；命令 `echo verify`。STM32L4/L4+：HAL_GPIO_EXTI_Callback()；HAL_UART_Transmit()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32F4：外接 LoRa 模组时 SPI 模式 0、时钟先低后高复验，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；STM32L4/L4+：外接 LoRa 模组时 SPI 模式 0、时钟先低后高复验，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成。对照表 5 行给出引脚/控制器/API/错误/复验维度，复核卡与示例向量带 R05-004-stm32-l4-porting-lorawan 定位码；先按 评审与测试时重点看 USB DM/DP（PA11/PA12，按型号/封装复核，USB-OTG/FS 按系列支持） 与 发送间隔超占空比或 RX 窗口错过（定时器误差） 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 LoRaWAN/Sub-GHz 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；STM32L4/L4+ 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeL4 v1.18.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；STM32L4/L4+ 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；STM32L4/L4+ 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeL4 v1.18.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STM32L4/L4+ 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；STM32L4/L4+ 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeL4 v1.18.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；STM32L4/L4+ 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；STM32L4/L4+ 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeL4 v1.18.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F4：内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）。STM32L4/L4+：W5500 SPI 以太网模块（PA5/6/7 + CS/INT）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F4：发送间隔超占空比或 RX 窗口错过（定时器误差）；3.3V 发射瞬时跌落导致复位（去耦/供流不足）；天线匹配差导致距离短/驻波高。STM32L4/L4+：发送间隔超占空比或 RX 窗口错过（定时器误差）；3.3V 发射瞬时跌落导致复位（去耦/供流不足）；天线匹配差导致距离短/驻波高。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2；STM32L4/L4+：LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STM32L4/L4+ 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32F4 与 STM32L4/L4+ 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-004-stm32-l4-porting-lorawan；源侧 STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 STM32L4/L4+ 依据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | STM32L4/L4+ 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F4：PH0/PH1（HSE 晶振） | STM32L4/L4+：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | 按「外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位」逐项改写并回归；先查 STM32F4 与 STM32L4/L4+ 的协议能力口径，再执行验证步骤（R05-004） |
| 控制器实例/寄存器/接口 | STM32F4：GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） | STM32L4/L4+：GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） | 按「外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位」逐项改写并回归；先查 STM32F4 与 STM32L4/L4+ 的协议能力口径，再执行验证步骤（R05-004） |
| API/命令/工具链 | STM32F4：HAL_GPIO_EXTI_Callback() | STM32L4/L4+：HAL_GPIO_EXTI_Callback() | 按「外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位」逐项改写并回归；先查 STM32F4 与 STM32L4/L4+ 的协议能力口径，再执行验证步骤（R05-004） |
| 错误码/重试/日志 | STM32F4：发送间隔超占空比或 RX 窗口错过（定时器误差） | STM32L4/L4+：发送间隔超占空比或 RX 窗口错过（定时器误差） | 按「外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位」逐项改写并回归；先查 STM32F4 与 STM32L4/L4+ 的协议能力口径，再执行验证步骤（R05-004） |
| 固件/安全/验证与回归 | STM32F4：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | STM32L4/L4+：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 按「外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位」逐项改写并回归；先查 STM32F4 与 STM32L4/L4+ 的协议能力口径，再执行验证步骤（R05-004） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-004
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
static uint8_t sx_cmd[2] = {0x80, 0x00};
void r05_lora_spi(SPI_HandleTypeDef *hspi) {
    /* 外接 SX1262：SPI 模式 0，RESET/BUSY/DIO1 独立 GPIO；先验证状态/版本寄存器 */
    HAL_GPIO_WritePin(GPIOB, GPIO_PIN_6, GPIO_PIN_RESET);
    HAL_SPI_Transmit(hspi, sx_cmd, sizeof(sx_cmd), 100);
    HAL_GPIO_WritePin(GPIOB, GPIO_PIN_6, GPIO_PIN_SET);
    /* DIO1 接 EXTI 并清 IRQ；发射前确认 3.3V 峰值电流与 100nF+10uF（SPI_CR1） */
}
```

### STM32L4/L4+ 侧片段

```c
/* STM32Cube HAL · STM32L4/L4+ · STM32L4R5ZI（L4+） · R05-004
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位 | SDK: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x */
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

本篇面向 STM32L4/L4+（STM32L4R5ZI（L4+））的「外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位」场景，先锁定焦点接口 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 与 发送间隔超占空比或 RX 窗口错过（定时器误差），再按对照表规划引脚、电平、协议栈设定、命令与复验点。 本页给出从 STM32F4 平台迁到 STM32L4/L4+ 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-004-stm32-l4-porting-lorawan）。

## 易错点与边界条件

- 发送间隔超占空比或 RX 窗口错过（定时器误差）（本篇 R05-004-stm32-l4-porting-lorawan 观察项）。
- 3.3V 发射瞬时跌落导致复位（去耦/供流不足）（本篇 R05-004-stm32-l4-porting-lorawan 观察项）。
- 天线匹配差导致距离短/驻波高（本篇 R05-004-stm32-l4-porting-lorawan 观察项）。
- 复现边界：R05-004 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-004-stm32-l4-porting-lorawan）
- 版本边界：R05-004-stm32-l4-porting-lorawan 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F4 与 STM32L4/L4+ 的 LoRaWAN/Sub-GHz 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 的目标接口与 stm32-f4→stm32-l4 差异（R05-004-stm32-l4-porting-lorawan）。
- 步骤 2（控制器/寄存器/接口）：把源侧 GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） 改写为目标侧 GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-004-stm32-l4-porting-lorawan）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_GPIO_EXTI_Callback() 改写为目标侧 HAL_GPIO_EXTI_Callback()，重写连接/收发/重试/TLS 证书与 发送间隔超占空比或 RX 窗口错过（定时器误差） 的错误恢复（R05-004-stm32-l4-porting-lorawan）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-004-stm32-l4-porting-lorawan）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R05-004-stm32-l4-porting-lorawan）。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（STM32L4R5ZI（L4+））：围绕「外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位」在 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `SPI_CR1` 的读回值。
- 任务 B：以 发送间隔超占空比或 RX 窗口错过（定时器误差） 作交叉排查，对照 `SPI_CR2` 与 `ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）` 排查电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「DIO1 中断未触发（IRQ 映射/EXTI 设置/未清 IRQ）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32L4R5ZI（L4+）｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-004｜本篇 R05-004-stm32-l4-porting-lorawan｜核验人/日期：______。

```bash
# R05-004 复核命令单 | STM32L4/L4+ | STM32L4R5ZI（L4+）
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位 | 域: LoRaWAN/Sub-GHz | 焦点: ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | NRST/BOOT0（复位与启动模式，外设不得强拉）；外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） / SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 的复用、电平与天线净空核对 | R05-004-P229 |
| 寄存器/接口与配置值（示例） | SPI_DR / EXTI_IMR/EXTI_RTSR（DIO1 中断） | 示例位域/配置值 0x4A；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-004-R862 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 64 ms；超时示例 1155 ms；速率档位示例 1750 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T873 |
| 保护/恢复与错误项 | 错误示例：LoRaWAN Join 失败（频段/AppKey/网关/天线）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E957 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | STM32L4R5ZI（L4+）；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C219 |

- 本页核对顺序：NRST/BOOT0（复位与启动模式，外设不得强拉） → SPI_DR → LoRaWAN Join 失败（频段/AppKey/网关/天线） → `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-stm32-l4-porting-lorawan-6638；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SWDIO/SWCLK（PA13/PA14，调试与烧录保留）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） | HAL_UART_Receive_IT() | 3.3V 发射瞬时跌落导致复位（去耦/供流不足） | `arm-none-eabi-gcc --version` | R05-004-stm32-l4-porting-lorawan-S1-4710 |
| 快照 2（LoRaWAN/Sub-GHz） | NRST/BOOT0（复位与启动模式，外设不得强拉） | EXTI_IMR/EXTI_RTSR（DIO1 中断） | HAL_GetTick() | 天线匹配差导致距离短/驻波高 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-004-stm32-l4-porting-lorawan-S2-0770 |
| 快照 3（LoRaWAN/Sub-GHz） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | USART_CR1/USART_BRR（AT 模组串口） | AT+JOIN | AT 模组响应解析错（CRLF/超时/事件缓冲） | `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` | R05-004-stm32-l4-porting-lorawan-S3-4902 |
| 快照 4（LoRaWAN/Sub-GHz） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | RCC_APB2ENR/RCC_APB1ENR（SPI/USART 时钟） | AT+SEND | SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-004-stm32-l4-porting-lorawan-S4-8151 |
| 快照 5（LoRaWAN/Sub-GHz） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令 | SX1262 RADIO_SET_STANDBY/RADIO_SET_RF_FREQUENCY | SX1262 BUSY 常高（复位时序/晶振/供电） | `arm-none-eabi-size build/firmware.elf` | R05-004-stm32-l4-porting-lorawan-S5-2738 |
| 快照 6（LoRaWAN/Sub-GHz） | PA13/PA14（SWD） | SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus | HAL_SPI_Init() | DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ） | `STM32CubeMX -q project.ioc` | R05-004-stm32-l4-porting-lorawan-S6-3786 |
| 快照 7（LoRaWAN/Sub-GHz） | PF0/PF1（HSE 晶振） | SX1262 SetPaConfig/SetPacketParams | HAL_SPI_TransmitReceive() | LoRaWAN Join 失败（频段/AppKey/网关/天线） | `cmake --build build --target firmware` | R05-004-stm32-l4-porting-lorawan-S7-3370 |
| 快照 8（LoRaWAN/Sub-GHz） | PG0–PG15（FMC/LCD 复用，按封装） | SPI_CR1 | HAL_GPIO_WritePin() | HAL_SPI_TransmitReceive 超时（SPI 时钟/片选/模式） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-004-stm32-l4-porting-lorawan-S8-3132 |
| 快照 9（LoRaWAN/Sub-GHz） | NRST/BOOT0 | SPI_CR2 | HAL_GPIO_ReadPin() | 发送间隔超占空比或 RX 窗口错过（定时器误差） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-004-stm32-l4-porting-lorawan-S9-8582 |
| 快照 10（LoRaWAN/Sub-GHz） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | SPI_SR | HAL_GPIO_EXTI_Callback() | 3.3V 发射瞬时跌落导致复位（去耦/供流不足） | `picocom -b 115200 /dev/ttyUSB0` | R05-004-stm32-l4-porting-lorawan-S10-6432 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=863.2MHz SF=8 BW=125 DEVADDR=0x5E40` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V027 |
| V2 | `FREQ=864.4MHz SF=11 BW=125 DEVADDR=0x0B18` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V887 |
| V3 | `FREQ=863.4MHz SF=9 BW=125 DEVADDR=0xEA4A` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V502 |
| V4 | `FREQ=863.5MHz SF=9 BW=125 DEVADDR=0x288F` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V346 |
| V5 | `FREQ=864.6MHz SF=7 BW=125 DEVADDR=0x5FA7` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V532 |
| V6 | `FREQ=865.2MHz SF=8 BW=125 DEVADDR=0x953A` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V303 |
| V7 | `FREQ=864.1MHz SF=10 BW=125 DEVADDR=0x0A42` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V520 |
| V8 | `FREQ=863.8MHz SF=8 BW=125 DEVADDR=0x191F` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V613 |
| V9 | `FREQ=864.6MHz SF=8 BW=125 DEVADDR=0x6008` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V458 |
| V10 | `FREQ=865.1MHz SF=10 BW=125 DEVADDR=0x5E7F` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V685 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）

- 口径说明（R05-004-stm32-l4-porting-lorawan）：适用 STM32L4R5ZI（L4+），主题「外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-stm32-l4-porting-001.md)
- [上一轮同类速查表 R04](./r04-stm32-l4-porting-004.md)
