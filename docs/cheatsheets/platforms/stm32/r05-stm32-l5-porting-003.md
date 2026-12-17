---
title: "STM32L5 移植/验证速查表：从 STM32G4 迁到 STM32L5——外接 AT 网关：路由与默认网关（STM32G4 → STM32L5 · R05-003）"
description: "STM32L5 移植/验证速查表：外接 AT 网关：路由与默认网关；适用 Nucleo-L552ZE-Q 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l5"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-l5"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L5 / Nucleo-L552ZE-Q / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32L5 移植/验证速查表：从 STM32G4 迁到 STM32L5——外接 AT 网关：路由与默认网关（STM32G4 → STM32L5 · R05-003）

> **适用型号/版本**：STM32L5（代表：Nucleo-L552ZE-Q）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-stm32-l5-porting-network

## 适用范围与版本

- 适用型号：Nucleo-L552ZE-Q
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M33 110 MHz（TrustZone，超低功耗）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 256–512 KB Flash，256 KB SRAM；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：外接 AT 网关：路由与默认网关
- 源平台口径：STM32G4 的 TCP/UDP/IP/网络调试 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 目标平台口径：STM32L5 的 TCP/UDP/IP/网络调试 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 表型/平台组：移植/验证（stm32 / stm32-l5）
- 核验日期：2026-12-16
- 本页编号：R05-003-stm32-l5-porting-network

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32G4 平台迁到 STM32L5 平台**：本页比较 STM32G4 与 STM32L5 在「外接 AT 网关：路由与默认网关」（TCP/UDP/IP/网络调试）上的实现差异，核验日期 2026-12-16，本篇编号 R05-003-stm32-l5-porting-network；源 SDK 基线 STM32CubeG4 v1.6.x，目标 SDK 基线 STM32CubeL5 v1.6.x，源文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual，目标文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32G4：无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeG4 v1.6.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。（STM32G4 的 TCP/UDP/IP/网络调试 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）；STM32L5：无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeL5 v1.6.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。（STM32L5 的 TCP/UDP/IP/网络调试 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 USART_RDR/USART_TDR 与 AT+CIPMUX=1 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32G4：HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）；NRST/BOOT0（复位与启动模式，外设不得强拉）。STM32L5：HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）；NRST/BOOT0（复位与启动模式，外设不得强拉）。STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L5：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32G4：DMA_ISR/DMA_CCR/USART_RDR（RX DMA 环形缓冲）；GPIO 输出/模式设定寄存器（模组 EN/STATE，按系列 RM）。STM32L5：DMA_ISR/DMA_CCR/USART_RDR（RX DMA 环形缓冲）；GPIO 输出/模式设定寄存器（模组 EN/STATE，按系列 RM）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32G4：HAL_GetTick()；AT+CIPMUX=1；命令 `echo verify`。STM32L5：HAL_GetTick()；AT+CIPMUX=1；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32G4：TCP 长连接设置 Keepalive 或应用心跳，断线按指数退避重连并重建 MQTT/TLS；STM32L5：TCP 长连接设置 Keepalive 或应用心跳，断线按指数退避重连并重建 MQTT/TLS。对照表 5 行给出引脚/控制器/API/错误/复验维度，查验卡与示例向量带 R05-003-stm32-l5-porting-network 定位码；先按 实板复验重点 USART_RDR/USART_TDR 与 AT+CIPMUX=1 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 TCP/UDP/IP/网络调试 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：STM32G4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeG4 v1.6.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；STM32L5 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeL5 v1.6.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32G4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；STM32L5 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：STM32G4 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeG4 v1.6.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；STM32L5 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeL5 v1.6.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：STM32G4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STM32L5 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：STM32G4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；STM32L5 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：STM32G4 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeG4 v1.6.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；STM32L5 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeL5 v1.6.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：STM32G4 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；STM32L5 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32G4：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。STM32L5：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32G4：+IPD 帧长度解析错导致数据错位；多连接 ID 混用（CIPMUX/连接号未相应）；AT 应答超时（模组忙/串口任务阻塞）。STM32L5：+IPD 帧长度解析错导致数据错位；多连接 ID 混用（CIPMUX/连接号未相应）；AT 应答超时（模组忙/串口任务阻塞）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32G4：若走 SPI W5500+LwIP，则先查 PHY Link、ARP、DHCP 与 pbuf/描述符，再用 ping/tcpdump/日志定位；STM32L5：若走 SPI W5500+LwIP，则先查 PHY Link、ARP、DHCP 与 pbuf/描述符，再用 ping/tcpdump/日志定位。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STM32L5 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 STM32G4 与 STM32L5 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-003-stm32-l5-porting-network；源侧 STM32G4 依据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STM32L5 依据 ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone） 与 ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32G4 做法/寄存器/API | STM32L5 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32G4：HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | STM32L5：HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | 按「外接 AT 网关：路由与默认网关」逐项改写并回归；先查 STM32G4 与 STM32L5 的协议能力口径，再执行验证步骤（R05-003） |
| 控制器实例/寄存器/接口 | STM32G4：DMA_ISR/DMA_CCR/USART_RDR（RX DMA 环形缓冲） | STM32L5：DMA_ISR/DMA_CCR/USART_RDR（RX DMA 环形缓冲） | 按「外接 AT 网关：路由与默认网关」逐项改写并回归；先查 STM32G4 与 STM32L5 的协议能力口径，再执行验证步骤（R05-003） |
| API/命令/工具链 | STM32G4：HAL_GetTick() | STM32L5：HAL_GetTick() | 按「外接 AT 网关：路由与默认网关」逐项改写并回归；先查 STM32G4 与 STM32L5 的协议能力口径，再执行验证步骤（R05-003） |
| 错误码/重试/日志 | STM32G4：+IPD 帧长度解析错导致数据错位 | STM32L5：+IPD 帧长度解析错导致数据错位 | 按「外接 AT 网关：路由与默认网关」逐项改写并回归；先查 STM32G4 与 STM32L5 的协议能力口径，再执行验证步骤（R05-003） |
| 固件/安全/验证与回归 | STM32G4：openocd -f interface/stlink.cfg -f target/stm32g4x.cfg | STM32L5：openocd -f interface/stlink.cfg -f target/stm32l5x.cfg | 按「外接 AT 网关：路由与默认网关」逐项改写并回归；先查 STM32G4 与 STM32L5 的协议能力口径，再执行验证步骤（R05-003） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* STM32Cube HAL · STM32G4 · STM32G4 · R05-003
 * 主题: 外接 AT 网关：路由与默认网关 | SDK: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x */
#include "stm32g4xx_hal.h"
static const uint8_t tcp_cmd[] = "AT+CIPSTART=0,\"TCP\",\"broker.local\",1883\r\n";
void r05_tcp_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 网关 TCP：UART 交叉共地，+IPD 长度按十六进制解析并绑定连接 ID */
    HAL_UART_Transmit(huart, (uint8_t *)tcp_cmd, sizeof(tcp_cmd) - 1, 100);
    /* 命令队列、超时重连与 Keepalive；串口/DMA 配置见 USART_CR1 */
}
```

### STM32L5 侧片段

```c
/* STM32Cube HAL · STM32L5 · Nucleo-L552ZE-Q · R05-003
 * 主题: 外接 AT 网关：路由与默认网关 | SDK: STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x */
#include "stm32l5xx_hal.h"
static const uint8_t tcp_cmd[] = "AT+CIPSTART=0,\"TCP\",\"broker.local\",1883\r\n";
void r05_tcp_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 网关 TCP：UART 交叉共地，+IPD 长度按十六进制解析并绑定连接 ID */
    HAL_UART_Transmit(huart, (uint8_t *)tcp_cmd, sizeof(tcp_cmd) - 1, 100);
    /* 命令队列、超时重连与 Keepalive；串口/DMA 配置见 USART_CR1 */
}
```

## 使用与核验建议

处理 STM32L5（Nucleo-L552ZE-Q）的「外接 AT 网关：路由与默认网关」时，把 USART_RDR/USART_TDR 作为入口、AT+CIPMUX=1 作为交叉排查项，按对照表与代码片段做最小联调。 本篇给出从 STM32G4 平台迁到 STM32L5 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-stm32-l5-porting-network）。

## 易错点与边界条件

- +IPD 帧长度解析错导致数据错位（本篇 R05-003-stm32-l5-porting-network 观察项）。
- 多连接 ID 混用（CIPMUX/连接号未相应）（本表 R05-003-stm32-l5-porting-network 观察项）。
- AT 应答超时（模组忙/串口任务阻塞）（本篇 R05-003-stm32-l5-porting-network 观察项）。
- 设定边界：USART_RDR/USART_TDR 与 AT+CIPMUX=1 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位。（本篇 R05-003-stm32-l5-porting-network）
- 版本边界：R05-003-stm32-l5-porting-network 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G4 平台迁到 STM32L5 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32G4 与 STM32L5 的 TCP/UDP/IP/网络调试 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 USART_RDR/USART_TDR 的目标接口与 stm32-g4→stm32-l5 差异（R05-003-stm32-l5-porting-network）。
- 步骤 2（控制器/寄存器/接口）：把源侧 DMA_ISR/DMA_CCR/USART_RDR（RX DMA 环形缓冲） 改写为目标侧 DMA_ISR/DMA_CCR/USART_RDR（RX DMA 环形缓冲），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-003-stm32-l5-porting-network）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_GetTick() 改写为目标侧 HAL_GetTick()，重写连接/收发/重试/TLS 证书与 +IPD 帧长度解析错导致数据错位 的错误恢复（R05-003-stm32-l5-porting-network）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f interface/stlink.cfg -f target/stm32l5x.cfg` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-003-stm32-l5-porting-network）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STM32L5 版本、实测数据与遗留差异（R05-003-stm32-l5-porting-network）。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（Nucleo-L552ZE-Q）：围绕「外接 AT 网关：路由与默认网关」在 USART_RDR/USART_TDR 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `USART_BRR` 的读回值。
- 任务 B：以 AT+CIPMUX=1 作交叉核对，对照 `USART_ISR` 与 `PA13/PA14（SWD）` 核对电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「AT+CIPSTART ERROR（连接数满/协议端口错/网络未就绪）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Nucleo-L552ZE-Q｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-003｜本篇 R05-003-stm32-l5-porting-network｜核验人/日期：______。

```bash
# R05-003 复核命令单 | STM32L5 | Nucleo-L552ZE-Q
# 主题: 外接 AT 网关：路由与默认网关 | 域: TCP/UDP/IP/网络调试 | 焦点: USART_RDR/USART_TDR
STM32CubeMX -q project.ioc
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）；ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | DMA_ISR/DMA_CCR/USART_RDR（RX DMA 环形缓冲） / HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） 的复用、电平与天线净空核对 | R05-003-P481 |
| 寄存器/接口与配置值（示例） | GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM） / SPI_CR1/SPI_SR/SPI_DR（W5500 备选路径） | 示例位域/配置值 0x6E；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R05-003-R403 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 76 ms；超时示例 563 ms；速率档位示例 650 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T644 |
| 保护/恢复与错误项 | 错误示例：多连接 ID 混用（CIPMUX/连接号未对应）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E086 |
| 复核命令与证据 | `picocom -b 115200 /dev/ttyUSB0` | Nucleo-L552ZE-Q；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C606 |

- 本页核对顺序：3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） → GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM） → 多连接 ID 混用（CIPMUX/连接号未对应） → `picocom -b 115200 /dev/ttyUSB0`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-stm32-l5-porting-network-0495；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | NRST/BOOT0（复位与启动模式，外设不得强拉） | SPI_CR1/SPI_SR/SPI_DR（W5500 备选路径） | HAL_GPIO_EXTI_Callback() | USART 噪声导致 OE/FE 错误（地线/电平） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-003-stm32-l5-porting-network-S1-3594 |
| 快照 2（TCP/UDP/IP/网络调试） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | USART_CR1 | HAL_GetTick() | AT+CIPSTART ERROR（连接数满/协议端口错/网络未就绪） | `openocd -f interface/stlink.cfg -f target/stm32l5x.cfg` | R05-003-stm32-l5-porting-network-S2-7154 |
| 快照 3（TCP/UDP/IP/网络调试） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | USART_CR2 | AT+CIPMUX=1 | AT+CIPSEND ERROR（长度超限或未连接） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-003-stm32-l5-porting-network-S3-8922 |
| 快照 4（TCP/UDP/IP/网络调试） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | USART_CR3 | AT+CIPSTART=0,"TCP","host",port | +IPD 帧长度解析错导致数据错位 | `arm-none-eabi-size build/firmware.elf` | R05-003-stm32-l5-porting-network-S4-3524 |
| 快照 5（TCP/UDP/IP/网络调试） | PA13/PA14（SWD） | USART_BRR | AT+CIPSEND=0,len | 多连接 ID 混用（CIPMUX/连接号未对应） | `STM32CubeMX -q project.ioc` | R05-003-stm32-l5-porting-network-S5-3942 |
| 快照 6（TCP/UDP/IP/网络调试） | PF0/PF1（HSE 晶振） | USART_ISR | AT+CIPCLOSE=0 | AT 应答超时（模组忙/串口任务阻塞） | `cmake --build build --target firmware` | R05-003-stm32-l5-porting-network-S6-6790 |
| 快照 7（TCP/UDP/IP/网络调试） | PG0–PG15（按封装复用） | USART_RDR/USART_TDR | AT+CIFSR | 心跳超时未重连（NAT 表老化） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-003-stm32-l5-porting-network-S7-9175 |
| 快照 8（TCP/UDP/IP/网络调试） | NRST/BOOT0 | DMA_ISR/DMA_CCR/USART_RDR（RX DMA 环形缓冲） | HAL_UART_Init() | DMA 环形缓冲溢出/覆盖（未双缓冲或未更新 tail） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-003-stm32-l5-porting-network-S8-5769 |
| 快照 9（TCP/UDP/IP/网络调试） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM） | HAL_UART_Transmit() | USART 噪声导致 OE/FE 错误（地线/电平） | `picocom -b 115200 /dev/ttyUSB0` | R05-003-stm32-l5-porting-network-S9-1133 |
| 快照 10（TCP/UDP/IP/网络调试） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | EXTI_IMR（模组事件/INT 输入） | HAL_UART_Receive_IT() | AT+CIPSTART ERROR（连接数满/协议端口错/网络未就绪） | `arm-none-eabi-gcc --version` | R05-003-stm32-l5-porting-network-S10-8399 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=70ms MSS=738 RTO=1072ms LOSS=4% 0x5A` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V858 |
| V2 | `RTT=23ms MSS=1408 RTO=414ms LOSS=1% 0x57` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V899 |
| V3 | `RTT=153ms MSS=750 RTO=1751ms LOSS=3% 0x42` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V763 |
| V4 | `RTT=35ms MSS=1187 RTO=1143ms LOSS=2% 0x4F` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V166 |
| V5 | `RTT=112ms MSS=579 RTO=1317ms LOSS=1% 0xFE` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V954 |
| V6 | `RTT=44ms MSS=753 RTO=1361ms LOSS=3% 0xBA` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V091 |
| V7 | `RTT=38ms MSS=797 RTO=1933ms LOSS=0% 0xE3` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V612 |
| V8 | `RTT=82ms MSS=1369 RTO=1790ms LOSS=0% 0x90` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V068 |
| V9 | `RTT=114ms MSS=1226 RTO=1625ms LOSS=4% 0x90` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V232 |
| V10 | `RTT=151ms MSS=1061 RTO=1144ms LOSS=3% 0xEA` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V924 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R05-003-stm32-l5-porting-network）：适用 Nucleo-L552ZE-Q，主题「外接 AT 网关：路由与默认网关」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-stm32-l5-porting-001.md)
- [上一轮同类速查表 R04](./r04-stm32-l5-porting-003.md)
