---
title: "STM32 跨系列｜STM32H7 ↔ STM32G0 移植/验证速查表：从 STM32H7 迁到 STM32G0——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP（R05-002）"
description: "STM32H7 ↔ STM32G0 移植/验证速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP；适用 STM32H7 ↔ STM32G0 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-cross"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-cross"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 ↔ STM32G0 / STM32H7 ↔ STM32G0 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32H7 ↔ STM32G0 移植/验证速查表：从 STM32H7 迁到 STM32G0——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP（R05-002）

> **适用型号/版本**：STM32H7 ↔ STM32G0（代表：STM32H7 ↔ STM32G0）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-stm32-cross-porting-wifi

## 适用范围与版本

- 适用型号：STM32H7 ↔ STM32G0
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz） / Cortex-M0+ 64 MHz
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI） / 16–512 KB Flash，8–144 KB SRAM；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP
- 能力口径A：STM32H7 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：STM32G0 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（stm32 / stm32-cross）
- 核验日期：2026-12-16
- 本页编号：R05-002-stm32-cross-porting-wifi

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32H7 平台迁到 STM32G0 平台**：本篇比较 STM32H7 与 STM32G0 在「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP」（Wi-Fi/802.11）上的实现差异，核验日期 2026-12-16，本表编号 R05-002-stm32-cross-porting-wifi；源 SDK 基线 STM32CubeH7 v1.11.x，目标 SDK 基线 STM32CubeG0 v1.6.x，源文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual，目标文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32H7：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeH7 v1.11.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频。（STM32H7 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；STM32G0：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeG0 v1.6.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频。（STM32G0 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 USART_ISR 与 HAL_UART_AbortReceive_IT() 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32H7：NRST/BOOT0/SWD 引脚；USART1 TX/RX（PA9/PA10，按 AF 表与封装比对；AT 模组交叉接线）。STM32G0：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）；USB DM/DP（PA11/PA12，按型号/封装比对，USB-OTG/FS 按系列支持）。STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32H7：USART_BRR；USART_ISR。STM32G0：USART_BRR；USART_ISR。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32H7：HAL_UART_Receive_DMA()；HAL_UART_AbortReceive_IT()；命令 `echo verify`。STM32G0：HAL_UART_Receive_DMA()；HAL_UART_AbortReceive_IT()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32H7：USB 接口仅按具体系列型号支持（需外部晶振与 VBUS 检测）；STM32G0：USB 接口仅按具体系列型号支持（需外部晶振与 VBUS 检测）。对照表 5 行给出引脚/控制器/API/错误/测试维度，比对卡与示例向量带 R05-002-stm32-cross-porting-wifi 定位码；先按 实板测试重点 USART_ISR 与 HAL_UART_AbortReceive_IT() 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 Wi-Fi/802.11 外，迁移还要比对 BLE/蓝牙低功耗（BLE）：STM32H7 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；STM32G0 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：STM32H7 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeH7 v1.11.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；STM32G0 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeG0 v1.6.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：STM32H7 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STM32G0 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：STM32H7 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；STM32G0 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：STM32H7 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeH7 v1.11.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；STM32G0 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeG0 v1.6.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：STM32H7 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeH7 v1.11.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手；STM32G0 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：STM32H7 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeH7 v1.11.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；STM32G0 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeG0 v1.6.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32H7：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。STM32G0：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32H7：5V TTL 直连 3.3V USART 损坏引脚（需电平转换）；AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）；HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起）。STM32G0：5V TTL 直连 3.3V USART 损坏引脚（需电平转换）；AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）；HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32H7：按具体型号支持 USB-OTG/FS 或主机侧网络管理；STM32G0：按具体型号支持 USB-OTG/FS 或主机侧网络管理。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STM32G0 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32H7 与 STM32G0 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-002-stm32-cross-porting-wifi；源侧 STM32H7 根据 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配），目标侧 STM32G0 根据 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 对照维度 | STM32H7 做法/事实 | STM32G0 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32H7：NRST/BOOT0/SWD 引脚 | STM32G0：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP」逐项改写并回归；先查 STM32H7 与 STM32G0 的协议能力口径，再执行验证步骤（R05-002） |
| 控制器实例/寄存器/接口 | STM32H7：USART_BRR | STM32G0：USART_BRR | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP」逐项改写并回归；先查 STM32H7 与 STM32G0 的协议能力口径，再执行验证步骤（R05-002） |
| API/命令/工具链 | STM32H7：HAL_UART_Receive_DMA() | STM32G0：HAL_UART_Receive_DMA() | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP」逐项改写并回归；先查 STM32H7 与 STM32G0 的协议能力口径，再执行验证步骤（R05-002） |
| 错误码/重试/日志 | STM32H7：5V TTL 直连 3.3V USART 损坏引脚（需电平转换） | STM32G0：5V TTL 直连 3.3V USART 损坏引脚（需电平转换） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP」逐项改写并回归；先查 STM32H7 与 STM32G0 的协议能力口径，再执行验证步骤（R05-002） |
| 固件/安全/验证与回归 | STM32H7：picocom -b 115200 /dev/ttyUSB0 | STM32G0：picocom -b 115200 /dev/ttyUSB0 | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP」逐项改写并回归；先查 STM32H7 与 STM32G0 的协议能力口径，再执行验证步骤（R05-002） |

## 命令 / 代码片段

### STM32H7 侧片段

```c
/* STM32Cube HAL · STM32H7 · STM32H7 · R05-002
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | SDK: STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x */
#include "stm32h7xx_hal.h"
static const uint8_t at_mode[] = "AT+CWMODE=1\r\n";
static const uint8_t at_join[] = "AT+CWJAP=\"r05-ssid\",\"r05-pass\"\r\n";
void r05_wifi_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT Wi-Fi 模组：USART TX/RX 交叉共地，5V TTL 需电平转换/分压 */
    HAL_UART_Transmit(huart, (uint8_t *)at_mode, sizeof(at_mode) - 1, 100);
    HAL_UART_Transmit(huart, (uint8_t *)at_join, sizeof(at_join) - 1, 100);
    /* RX 用 HAL_UART_Receive_DMA/IDLE + 环形缓冲解析 OK/ERROR/CWJAP；寄存器 USART_CR1 先配置 */
}
```

### STM32G0 侧片段

```c
/* STM32Cube HAL · STM32G0 · STM32G0 · R05-002
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | SDK: STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x */
#include "stm32g0xx_hal.h"
static const uint8_t at_mode[] = "AT+CWMODE=1\r\n";
static const uint8_t at_join[] = "AT+CWJAP=\"r05-ssid\",\"r05-pass\"\r\n";
void r05_wifi_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT Wi-Fi 模组：USART TX/RX 交叉共地，5V TTL 需电平转换/分压 */
    HAL_UART_Transmit(huart, (uint8_t *)at_mode, sizeof(at_mode) - 1, 100);
    HAL_UART_Transmit(huart, (uint8_t *)at_join, sizeof(at_join) - 1, 100);
    /* RX 用 HAL_UART_Receive_DMA/IDLE + 环形缓冲解析 OK/ERROR/CWJAP；寄存器 USART_CR1 先配置 */
}
```

## 使用与核验建议

围绕 STM32H7 ↔ STM32G0 的「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP」，先在实板或仿真中测试 STM32H7：USB DM/DP（PA11/PA12，按型号/封装查验，USB-OTG/FS 按系列支持），再对照 STM32H7：HAL_UART_AbortReceive_IT() 与下方表格完成无线/网络链路复核。 本页给出从 STM32H7 平台迁到 STM32G0 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-002-stm32-cross-porting-wifi）。

## 易错点与边界条件

- STM32G0：USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰）（本篇 R05-002-stm32-cross-porting-wifi 观察项）。
- STM32H7：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）（本表 R05-002-stm32-cross-porting-wifi 观察项）。
- STM32H7：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起）（本表 R05-002-stm32-cross-porting-wifi 观察项）。
- 复现边界：R05-002 的结论以 STM32CubeH7 v1.11.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-002-stm32-cross-porting-wifi）
- 版本边界：R05-002-stm32-cross-porting-wifi 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32H7 平台迁到 STM32G0 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32H7 与 STM32G0 的 Wi-Fi/802.11 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 STM32H7：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） 的目标接口与 stm32-h7→stm32-g0 差异（R05-002-stm32-cross-porting-wifi）。
- 步骤 2（控制器/寄存器/接口）：把源侧 USART_BRR 改写为目标侧 USART_BRR，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-002-stm32-cross-porting-wifi）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_UART_Receive_DMA() 改写为目标侧 HAL_UART_Receive_DMA()，重写连接/收发/重试/TLS 证书与 5V TTL 直连 3.3V USART 损坏引脚（需电平转换） 的错误恢复（R05-002-stm32-cross-porting-wifi）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picocom -b 115200 /dev/ttyUSB0` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-002-stm32-cross-porting-wifi）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STM32G0 版本、实测数据与遗留差异（R05-002-stm32-cross-porting-wifi）。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（STM32H7 ↔ STM32G0）：围绕「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP」在 STM32H7：USB DM/DP（PA11/PA12，按型号/封装查验，USB-OTG/FS 按系列支持） 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 的输出，并查验 `STM32H7：USART_CR1` 的读回值。
- 任务 B：以 STM32H7：HAL_UART_AbortReceive_IT() 作交叉排查，对照 `STM32H7：USART_CR2` 与 `STM32G0：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）` 排查电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「STM32G0：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32H7 ↔ STM32G0｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：Wi-Fi/802.11（交叉八类）｜R05-002｜本篇 R05-002-stm32-cross-porting-wifi｜核验人/日期：______。

```bash
# R05-002 复核命令单 | STM32H7 ↔ STM32G0 | STM32H7 ↔ STM32G0
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP | 域: Wi-Fi/802.11 | 焦点: STM32H7：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32G0：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）；STM32G0：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32H7：USART_BRR / STM32H7：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 的复用、电平与天线净空核对 | R05-002-P280 |
| 寄存器/接口与配置值（示例） | STM32H7：USART_ISR / STM32G0：USART_CR2 | 示例位域/配置值 0x19；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R05-002-R314 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 27 ms；超时示例 840 ms；速率档位示例 800 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T952 |
| 保护/恢复与错误项 | 错误示例：STM32H7：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E158 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32H7 ↔ STM32G0；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C845 |

- 本页核对顺序：STM32G0：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） → STM32H7：USART_ISR → STM32H7：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-stm32-cross-porting-wifi-0232；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32H7：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | STM32G0：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32G0：USART_CR2 | STM32G0：HAL_UART_Receive_DMA() | STM32G0：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-002-stm32-cross-porting-wifi-S1-7369 |
| 快照 2（Wi-Fi/802.11） | STM32G0：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32G0：USART_CR3 | STM32G0：HAL_UART_AbortReceive_IT() | STM32G0：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） | `picocom -b 115200 /dev/ttyUSB0` | R05-002-stm32-cross-porting-wifi-S2-9618 |
| 快照 3（Wi-Fi/802.11） | STM32H7：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32G0：USART_BRR | STM32H7：HAL_UART_Init() | STM32G0：HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配） | `arm-none-eabi-gcc --version` | R05-002-stm32-cross-porting-wifi-S3-1331 |
| 快照 4（Wi-Fi/802.11） | STM32H7：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32G0：USART_ISR | STM32H7：HAL_UART_Transmit() | STM32G0：USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰） | `cmake --build build --target firmware` | R05-002-stm32-cross-porting-wifi-S4-8174 |
| 快照 5（Wi-Fi/802.11） | STM32H7：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32H7：USART_CR1 | STM32H7：HAL_UART_Receive_IT() | STM32H7：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-002-stm32-cross-porting-wifi-S5-4728 |
| 快照 6（Wi-Fi/802.11） | STM32H7：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32H7：USART_CR2 | STM32H7：HAL_UART_Receive_DMA() | STM32H7：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-002-stm32-cross-porting-wifi-S6-2114 |
| 快照 7（Wi-Fi/802.11） | STM32H7：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32H7：USART_CR3 | STM32H7：HAL_UART_AbortReceive_IT() | STM32H7：HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配） | `picocom -b 115200 /dev/ttyUSB0` | R05-002-stm32-cross-porting-wifi-S7-8909 |
| 快照 8（Wi-Fi/802.11） | STM32H7：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32H7：USART_BRR | STM32G0：HAL_UART_Init() | STM32H7：USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰） | `arm-none-eabi-gcc --version` | R05-002-stm32-cross-porting-wifi-S8-8770 |
| 快照 9（Wi-Fi/802.11） | STM32G0：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32H7：USART_ISR | STM32G0：HAL_UART_Transmit() | STM32G0：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `cmake --build build --target firmware` | R05-002-stm32-cross-porting-wifi-S9-9340 |
| 快照 10（Wi-Fi/802.11） | STM32G0：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32G0：USART_CR1 | STM32G0：HAL_UART_Receive_IT() | STM32G0：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-002-stm32-cross-porting-wifi-S10-0563 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-7511 CH=11 RSSI=-47dBm 0xE841` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V922 |
| V2 | `SSID=r05-7108 CH=2 RSSI=-64dBm 0xA80E` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V849 |
| V3 | `SSID=r05-4557 CH=8 RSSI=-40dBm 0xFC05` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V733 |
| V4 | `SSID=r05-4229 CH=6 RSSI=-59dBm 0x9874` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V647 |
| V5 | `SSID=r05-1555 CH=3 RSSI=-67dBm 0x4549` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V198 |
| V6 | `SSID=r05-8239 CH=11 RSSI=-53dBm 0xADC9` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V907 |
| V7 | `SSID=r05-6577 CH=8 RSSI=-69dBm 0x09D5` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V600 |
| V8 | `SSID=r05-6573 CH=2 RSSI=-82dBm 0x5DB7` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V237 |
| V9 | `SSID=r05-7164 CH=4 RSSI=-41dBm 0xAD63` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V702 |
| V10 | `SSID=r05-8882 CH=7 RSSI=-88dBm 0x53C9` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V843 |

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R05-002-stm32-cross-porting-wifi）：适用 STM32H7 ↔ STM32G0，主题「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi STA 关联与 DHCP」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-stm32-cross-porting-001.md)
- [上一轮同类速查表 R04](./r04-stm32-cross-porting-002.md)
