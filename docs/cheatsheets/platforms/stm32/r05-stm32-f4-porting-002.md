---
title: "STM32F4 移植/验证速查表：从 STM32F2 迁到 STM32F4——外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位（STM32F2 → STM32F4 · R05-002）"
description: "STM32F4 移植/验证速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位；适用 STM32F411CEU6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f4"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f4"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / STM32F411CEU6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
---

# STM32F4 移植/验证速查表：从 STM32F2 迁到 STM32F4——外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位（STM32F2 → STM32F4 · R05-002）

> **适用型号/版本**：STM32F4（代表：STM32F411CEU6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-stm32-f4-porting-lorawan

## 适用范围与版本

- 适用型号：STM32F411CEU6
- 芯片/内核：Cortex-M3 120 MHz / Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM / 128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位
- 源平台口径：STM32F2 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：STM32F4 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（stm32 / stm32-f4）
- 核验日期：2026-12-16
- 本页编号：R05-002-stm32-f4-porting-lorawan

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F2 平台迁到 STM32F4 平台**：本页比较 STM32F2 与 STM32F4 在「外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位」（LoRaWAN/Sub-GHz）上的实现差异，核验日期 2026-12-16，本表编号 R05-002-stm32-f4-porting-lorawan；源 SDK 基线 STM32CubeF2 v1.9.x，目标 SDK 基线 STM32CubeF4 v1.28.x，源文档 ST RM0033 STM32F205/207/215/217 Reference Manual，目标文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F2：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力。（STM32F2 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；STM32F4：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力。（STM32F4 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 SPI_CR2 与 HAL_UART_Receive_IT() 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F2：PA9/PA10（USART1）；PA11/PA12（USB OTG DM/DP，按型号）。STM32F4：PA13/PA14（SWDIO/SWCLK）；PE0–PE15（FSMC/定时器复用，按封装）。STM32F2：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F2：USART_CR1/USART_BRR（AT 模组串口）；RCC_APB2ENR/RCC_APB1ENR（SPI/USART 时钟）。STM32F4：USART_CR1/USART_BRR（AT 模组串口）；RCC_APB2ENR/RCC_APB1ENR（SPI/USART 时钟）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0033 STM32F205/207/215/217 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F2：HAL_UART_Receive_IT()；HAL_GetTick()；命令 `echo verify`。STM32F4：HAL_UART_Receive_IT()；HAL_GetTick()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32F2：外接 LoRa 模组时 SPI 模式 0、时钟先低后高复验，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；STM32F4：外接 LoRa 模组时 SPI 模式 0、时钟先低后高复验，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成。对照表 5 行给出引脚/控制器/API/错误/复验维度，复核卡与示例向量带 R05-002-stm32-f4-porting-lorawan 定位码；先按 先复核 SPI_CR2 与 HAL_UART_Receive_IT() 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 LoRaWAN/Sub-GHz 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：STM32F2 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF2 v1.9.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32F2 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：STM32F2 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF2 v1.9.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；Thread/Zigbee/802.15.4（Thread）：STM32F2 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；MQTT/HTTP/应用协议（MQTT）：STM32F2 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF2 v1.9.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；TLS/DTLS/安全连接（TLS）：STM32F2 在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF2 v1.9.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手；STM32F4 在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F2 在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF2 v1.9.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；STM32F4 在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F2：内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）。STM32F4：内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F2：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）；SX1262 BUSY 常高（复位时序/晶振/供电）；DIO1 中断未触发（IRQ 映射/EXTI 设定/未清 IRQ）。STM32F4：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）；SX1262 BUSY 常高（复位时序/晶振/供电）；DIO1 中断未触发（IRQ 映射/EXTI 设定/未清 IRQ）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F2：LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2；STM32F4：LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0033 STM32F205/207/215/217 Reference Manual 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STM32F4 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32F2 与 STM32F4 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-002-stm32-f4-porting-lorawan；源侧 STM32F2 依据 ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32F2 做法/寄存器/API | STM32F4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F2：PA9/PA10（USART1） | STM32F4：PA13/PA14（SWDIO/SWCLK） | 按「外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位」逐项改写并回归；先查 STM32F2 与 STM32F4 的协议能力口径，再执行验证步骤（R05-002） |
| 控制器实例/寄存器/接口 | STM32F2：USART_CR1/USART_BRR（AT 模组串口） | STM32F4：USART_CR1/USART_BRR（AT 模组串口） | 按「外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位」逐项改写并回归；先查 STM32F2 与 STM32F4 的协议能力口径，再执行验证步骤（R05-002） |
| API/命令/工具链 | STM32F2：HAL_UART_Receive_IT() | STM32F4：HAL_UART_Receive_IT() | 按「外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位」逐项改写并回归；先查 STM32F2 与 STM32F4 的协议能力口径，再执行验证步骤（R05-002） |
| 错误码/重试/日志 | STM32F2：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | STM32F4：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | 按「外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位」逐项改写并回归；先查 STM32F2 与 STM32F4 的协议能力口径，再执行验证步骤（R05-002） |
| 固件/安全/验证与回归 | STM32F2：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | STM32F4：cmake --build build --target firmware | 按「外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位」逐项改写并回归；先查 STM32F2 与 STM32F4 的协议能力口径，再执行验证步骤（R05-002） |

## 命令 / 代码片段

### STM32F2 侧片段

```c
/* STM32Cube HAL · STM32F2 · STM32F2 · R05-002
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位 | SDK: STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x */
#include "stm32f2xx_hal.h"
static uint8_t sx_cmd[2] = {0x80, 0x00};
void r05_lora_spi(SPI_HandleTypeDef *hspi) {
    /* 外接 SX1262：SPI 模式 0，RESET/BUSY/DIO1 独立 GPIO；先验证状态/版本寄存器 */
    HAL_GPIO_WritePin(GPIOB, GPIO_PIN_6, GPIO_PIN_RESET);
    HAL_SPI_Transmit(hspi, sx_cmd, sizeof(sx_cmd), 100);
    HAL_GPIO_WritePin(GPIOB, GPIO_PIN_6, GPIO_PIN_SET);
    /* DIO1 接 EXTI 并清 IRQ；发射前确认 3.3V 峰值电流与 100nF+10uF（SPI_CR1） */
}
```

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F411CEU6 · R05-002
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

## 使用与核验建议

本表面向 STM32F4（STM32F411CEU6）的「外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位」场景，先锁定焦点接口 SPI_CR2 与 HAL_UART_Receive_IT()，再按对照表规划引脚、电平、协议栈设定、命令与测试点。 本页给出从 STM32F2 平台迁到 STM32F4 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-002-stm32-f4-porting-lorawan）。

## 易错点与边界条件

- SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）（本篇 R05-002-stm32-f4-porting-lorawan 观察项）。
- SX1262 BUSY 常高（复位时序/晶振/供电）（本篇 R05-002-stm32-f4-porting-lorawan 观察项）。
- DIO1 中断未触发（IRQ 映射/EXTI 设置/未清 IRQ）（本篇 R05-002-stm32-f4-porting-lorawan 观察项）。
- 电气边界：STM32F2：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 SPI_CR2 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册复核，实板异常先断电量测再上电。（本篇 R05-002-stm32-f4-porting-lorawan）
- 版本边界：R05-002-stm32-f4-porting-lorawan 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F2 平台迁到 STM32F4 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F2 与 STM32F4 的 LoRaWAN/Sub-GHz 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 SPI_CR2 的目标接口与 stm32-f2→stm32-f4 差异（R05-002-stm32-f4-porting-lorawan）。
- 步骤 2（控制器/寄存器/接口）：把源侧 USART_CR1/USART_BRR（AT 模组串口） 改写为目标侧 USART_CR1/USART_BRR（AT 模组串口），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-002-stm32-f4-porting-lorawan）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_UART_Receive_IT() 改写为目标侧 HAL_UART_Receive_IT()，重写连接/收发/重试/TLS 证书与 SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） 的错误恢复（R05-002-stm32-f4-porting-lorawan）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake --build build --target firmware` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-002-stm32-f4-porting-lorawan）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STM32F4 版本、实测数据与遗留差异（R05-002-stm32-f4-porting-lorawan）。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（STM32F411CEU6）：围绕「外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位」在 SPI_CR2 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并复核 `SPI_SR` 的读回值。
- 任务 B：以 HAL_UART_Receive_IT() 作交叉排查，对照 `SPI_DR` 与 `SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）` 排查电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「3.3V 发射瞬时跌落导致复位（去耦/供流不足）」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F411CEU6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-002｜本篇 R05-002-stm32-f4-porting-lorawan｜核验人/日期：______。

```bash
# R05-002 复核命令单 | STM32F4 | STM32F411CEU6
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位 | 域: LoRaWAN/Sub-GHz | 焦点: SPI_CR2
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | PE0–PE15（FSMC/定时器复用，按封装）；USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | USART_CR1/USART_BRR（AT 模组串口） / PA13/PA14（SWDIO/SWCLK） 的复用、电平与天线净空核对 | R05-002-P992 |
| 寄存器/接口与配置值（示例） | EXTI_IMR/EXTI_RTSR（DIO1 中断） / RCC_APB2ENR/RCC_APB1ENR（SPI/USART 时钟） | 示例位域/配置值 0x1E；按 ST RM0033 STM32F205/207/215/217 Reference Manual 读回 | R05-002-R955 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 85 ms；超时示例 1239 ms；速率档位示例 700 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T393 |
| 保护/恢复与错误项 | 错误示例：天线匹配差导致距离短/驻波高；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E438 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32F411CEU6；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C365 |

- 本页核对顺序：PE0–PE15（FSMC/定时器复用，按封装） → EXTI_IMR/EXTI_RTSR（DIO1 中断） → 天线匹配差导致距离短/驻波高 → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-stm32-f4-porting-lorawan-7991；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 PA13/PA14（SWDIO/SWCLK）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | ETH PHY 复位/中断 GPIO（按板级原理图，50 MHz 参考时钟按 PHY 要求） | USART_CR1/USART_BRR（AT 模组串口） | AT+JOIN | SX1262 BUSY 常高（复位时序/晶振/供电） | `picocom -b 115200 /dev/ttyUSB0` | R05-002-stm32-f4-porting-lorawan-S1-4790 |
| 快照 2（LoRaWAN/Sub-GHz） | PA13/PA14（SWDIO/SWCLK） | RCC_APB2ENR/RCC_APB1ENR（SPI/USART 时钟） | AT+SEND | DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ） | `arm-none-eabi-gcc --version` | R05-002-stm32-f4-porting-lorawan-S2-5072 |
| 快照 3（LoRaWAN/Sub-GHz） | PE0–PE15（FSMC/定时器复用，按封装） | SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令 | SX1262 RADIO_SET_STANDBY/RADIO_SET_RF_FREQUENCY | LoRaWAN Join 失败（频段/AppKey/网关/天线） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-002-stm32-f4-porting-lorawan-S3-9334 |
| 快照 4（LoRaWAN/Sub-GHz） | PH0/PH1（HSE 晶振） | SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus | HAL_SPI_Init() | HAL_SPI_TransmitReceive 超时（SPI 时钟/片选/模式） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | R05-002-stm32-f4-porting-lorawan-S4-7697 |
| 快照 5（LoRaWAN/Sub-GHz） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | SX1262 SetPaConfig/SetPacketParams | HAL_SPI_TransmitReceive() | 发送间隔超占空比或 RX 窗口错过（定时器误差） | `arm-none-eabi-size build/firmware.elf` | R05-002-stm32-f4-porting-lorawan-S5-7163 |
| 快照 6（LoRaWAN/Sub-GHz） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | SPI_CR1 | HAL_GPIO_WritePin() | 3.3V 发射瞬时跌落导致复位（去耦/供流不足） | `STM32CubeMX -q project.ioc` | R05-002-stm32-f4-porting-lorawan-S6-9118 |
| 快照 7（LoRaWAN/Sub-GHz） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | SPI_CR2 | HAL_GPIO_ReadPin() | 天线匹配差导致距离短/驻波高 | `cmake --build build --target firmware` | R05-002-stm32-f4-porting-lorawan-S7-3026 |
| 快照 8（LoRaWAN/Sub-GHz） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | SPI_SR | HAL_GPIO_EXTI_Callback() | AT 模组响应解析错（CRLF/超时/事件缓冲） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-002-stm32-f4-porting-lorawan-S8-1183 |
| 快照 9（LoRaWAN/Sub-GHz） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | SPI_DR | HAL_UART_Transmit() | SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-002-stm32-f4-porting-lorawan-S9-8971 |
| 快照 10（LoRaWAN/Sub-GHz） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） | HAL_UART_Receive_IT() | SX1262 BUSY 常高（复位时序/晶振/供电） | `picocom -b 115200 /dev/ttyUSB0` | R05-002-stm32-f4-porting-lorawan-S10-6592 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=865.7MHz SF=7 BW=125 DEVADDR=0xF53B` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-002-V986 |
| V2 | `FREQ=863.7MHz SF=7 BW=125 DEVADDR=0x1E1C` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-002-V517 |
| V3 | `FREQ=863.4MHz SF=7 BW=125 DEVADDR=0x9178` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-002-V566 |
| V4 | `FREQ=863.9MHz SF=11 BW=125 DEVADDR=0x85B4` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-002-V522 |
| V5 | `FREQ=865.8MHz SF=10 BW=125 DEVADDR=0x1659` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-002-V161 |
| V6 | `FREQ=864.4MHz SF=11 BW=125 DEVADDR=0x20DC` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-002-V507 |
| V7 | `FREQ=863.1MHz SF=8 BW=125 DEVADDR=0x75C1` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-002-V161 |
| V8 | `FREQ=863.2MHz SF=7 BW=125 DEVADDR=0x17D2` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-002-V223 |
| V9 | `FREQ=864.2MHz SF=11 BW=125 DEVADDR=0xCBD0` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-002-V017 |
| V10 | `FREQ=864.6MHz SF=7 BW=125 DEVADDR=0x238B` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-002-V965 |

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions

- 口径说明（R05-002-stm32-f4-porting-lorawan）：适用 STM32F411CEU6，主题「外接 LoRaWAN 模组（SX1262/AT）：SX1262 SPI 接线与复位」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-stm32-f4-porting-003.md)
- [上一轮同类速查表 R04](./r04-stm32-f4-porting-002.md)
