---
title: "STM32U0/U5 移植/验证速查表：从 STM32L5 迁到 STM32U0/U5——外接 AT 网关：MQTT 遗嘱消息与 Retain（STM32L5 → STM32U0/U5 · R05-001）"
description: "STM32U0/U5 移植/验证速查表：外接 AT 网关：MQTT 遗嘱消息与 Retain；适用 STM32U545CET6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-u0-u5"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-u0-u5"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / STM32U545CET6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）"
sources:
  - "ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）"
  - "ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）"
---

# STM32U0/U5 移植/验证速查表：从 STM32L5 迁到 STM32U0/U5——外接 AT 网关：MQTT 遗嘱消息与 Retain（STM32L5 → STM32U0/U5 · R05-001）

> **适用型号/版本**：STM32U0/U5（代表：STM32U545CET6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-stm32-u0-u5-porting-mqtt

## 适用范围与版本

- 适用型号：STM32U545CET6
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗） / Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM / U0 16–256 KB Flash/20–64 KB SRAM；U5 256 KB–4 MB Flash/数百 KB SRAM（按型号）；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 / ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：外接 AT 网关：MQTT 遗嘱消息与 Retain
- 源平台口径：STM32L5 的 MQTT/HTTP/应用协议 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 目标平台口径：STM32U0/U5 的 MQTT/HTTP/应用协议 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 表型/平台组：移植/验证（stm32 / stm32-u0-u5）
- 核验日期：2026-12-16
- 本页编号：R05-001-stm32-u0-u5-porting-mqtt

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32L5 平台迁到 STM32U0/U5 平台**：本篇比较 STM32L5 与 STM32U0/U5 在「外接 AT 网关：MQTT 遗嘱消息与 Retain」（MQTT/HTTP/应用协议）上的实现差异，核验日期 2026-12-16，本表编号 R05-001-stm32-u0-u5-porting-mqtt；源 SDK 基线 STM32CubeL5 v1.6.x，目标 SDK 基线 STM32CubeU0 v1.2.x，源文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册，目标文档 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32L5：无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeL5 v1.6.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线。（STM32L5 的 MQTT/HTTP/应用协议 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）；STM32U0/U5：无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeU0 v1.2.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线。（STM32U0/U5 的 MQTT/HTTP/应用协议 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 USART_CR1 与 USART ORE/FE 置位导致 AT 响应乱码 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32L5：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）；SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）。STM32U0/U5：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）；SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）。STM32L5：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32U0/U5：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32L5：DMA_ISR/DMA_CCR（USART RX DMA）；GPIO 输出/模式设置寄存器（模组 EN/STATE，按系列 RM）。STM32U0/U5：DMA_ISR/DMA_CCR（USART RX DMA）；GPIO 输出/模式设置寄存器（模组 EN/STATE，按系列 RM）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32L5：HAL_UART_AbortReceive_IT()；HAL_GPIO_WritePin()；命令 `echo verify`。STM32U0/U5：HAL_UART_AbortReceive_IT()；HAL_GPIO_WritePin()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32L5：若采用 W5500+LwIP+MQTT 客户端，则需先校验 PHY Link/ARP/DHCP，再初始化 MQTT 会话并处理 lwIP 超时错误；STM32U0/U5：若采用 W5500+LwIP+MQTT 客户端，则需先校验 PHY Link/ARP/DHCP，再初始化 MQTT 会话并处理 lwIP 超时错误。对照表 5 行给出引脚/控制器/API/错误/测试维度，复核卡与示例向量带 R05-001-stm32-u0-u5-porting-mqtt 定位码；先按 写代码前先锁定 USART_CR1 与 USART ORE/FE 置位导致 AT 响应乱码 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 MQTT/HTTP/应用协议 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：STM32L5 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeL5 v1.6.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；STM32U0/U5 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeU0 v1.2.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32L5 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；STM32U0/U5 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：STM32L5 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeL5 v1.6.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；STM32U0/U5 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeU0 v1.2.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：STM32L5 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STM32U0/U5 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：STM32L5 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；STM32U0/U5 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；TLS/DTLS/安全连接（TLS）：STM32L5 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；STM32U0/U5 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：STM32L5 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeL5 v1.6.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；STM32U0/U5 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeU0 v1.2.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32L5：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。STM32U0/U5：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32L5：AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪）；MQTT CONNACK 0x05（用户名密码/ACL 拒绝）；MQTT CONNACK 0x02（Client ID 被拒绝）。STM32U0/U5：AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪）；MQTT CONNACK 0x05（用户名密码/ACL 拒绝）；MQTT CONNACK 0x02（Client ID 被拒绝）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32L5：AT 网关方式下 MQTT 连接、发布、订阅由模组完成，STM32 需实现 USART DMA 环形缓冲 + IDLE 中断与 CRLF 行解析；STM32U0/U5：AT 网关方式下 MQTT 连接、发布、订阅由模组完成，STM32 需实现 USART DMA 环形缓冲 + IDLE 中断与 CRLF 行解析。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STM32U0/U5 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32L5 与 STM32U0/U5 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-001-stm32-u0-u5-porting-mqtt；源侧 STM32L5 根据 ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone） 与 ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STM32U0/U5 根据 ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32L5 做法/寄存器/API | STM32U0/U5 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32L5：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32U0/U5：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | 按「外接 AT 网关：MQTT 遗嘱消息与 Retain」逐项改写并回归；先查 STM32L5 与 STM32U0/U5 的协议能力口径，再执行验证步骤（R05-001） |
| 控制器实例/寄存器/接口 | STM32L5：DMA_ISR/DMA_CCR（USART RX DMA） | STM32U0/U5：DMA_ISR/DMA_CCR（USART RX DMA） | 按「外接 AT 网关：MQTT 遗嘱消息与 Retain」逐项改写并回归；先查 STM32L5 与 STM32U0/U5 的协议能力口径，再执行验证步骤（R05-001） |
| API/命令/工具链 | STM32L5：HAL_UART_AbortReceive_IT() | STM32U0/U5：HAL_UART_AbortReceive_IT() | 按「外接 AT 网关：MQTT 遗嘱消息与 Retain」逐项改写并回归；先查 STM32L5 与 STM32U0/U5 的协议能力口径，再执行验证步骤（R05-001） |
| 错误码/重试/日志 | STM32L5：AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪） | STM32U0/U5：AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪） | 按「外接 AT 网关：MQTT 遗嘱消息与 Retain」逐项改写并回归；先查 STM32L5 与 STM32U0/U5 的协议能力口径，再执行验证步骤（R05-001） |
| 固件/安全/验证与回归 | STM32L5：openocd -f interface/stlink.cfg -f target/stm32l5x.cfg | STM32U0/U5：openocd -f interface/stlink.cfg -f target/stm32u5x.cfg | 按「外接 AT 网关：MQTT 遗嘱消息与 Retain」逐项改写并回归；先查 STM32L5 与 STM32U0/U5 的协议能力口径，再执行验证步骤（R05-001） |

## 命令 / 代码片段

### STM32L5 侧片段

```c
/* STM32Cube HAL · STM32L5 · STM32L5 · R05-001
 * 主题: 外接 AT 网关：MQTT 遗嘱消息与 Retain | SDK: STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x */
#include "stm32l5xx_hal.h"
static const uint8_t mqtt_cfg[] = "AT+MQTTUSERCFG=0,1,\"client\",\"user\",\"pass\",0,0,\"\"\r\n";
void r05_mqtt_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 网关承载 MQTT；UART 交叉共地、DMA/IDLE + 行缓冲 */
    HAL_UART_Transmit(huart, (uint8_t *)mqtt_cfg, sizeof(mqtt_cfg) - 1, 100);
    /* 等 OK 后发 MQTTCONN/MQTTPUB/MQTTSUB；CONNACK/Keep Alive/重连与 USART_CR1 配合 */
}
```

### STM32U0/U5 侧片段

```c
/* STM32Cube HAL · STM32U0/U5 · STM32U545CET6 · R05-001
 * 主题: 外接 AT 网关：MQTT 遗嘱消息与 Retain | SDK: STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） */
#include "stm32u5xx_hal.h"
static const uint8_t mqtt_cfg[] = "AT+MQTTUSERCFG=0,1,\"client\",\"user\",\"pass\",0,0,\"\"\r\n";
void r05_mqtt_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 网关承载 MQTT；UART 交叉共地、DMA/IDLE + 行缓冲 */
    HAL_UART_Transmit(huart, (uint8_t *)mqtt_cfg, sizeof(mqtt_cfg) - 1, 100);
    /* 等 OK 后发 MQTTCONN/MQTTPUB/MQTTSUB；CONNACK/Keep Alive/重连与 USART_CR1 配合 */
}
```

## 使用与核验建议

处理 STM32U0/U5（STM32U545CET6）的「外接 AT 网关：MQTT 遗嘱消息与 Retain」时，把 USART_CR1 作为入口、USART ORE/FE 置位导致 AT 响应乱码 作为交叉排查项，按对照表与代码片段做最小联调。 本篇给出从 STM32L5 平台迁到 STM32U0/U5 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-001-stm32-u0-u5-porting-mqtt）。

## 易错点与边界条件

- AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪）（本表 R05-001-stm32-u0-u5-porting-mqtt 观察项）。
- MQTT CONNACK 0x05（用户名密码/ACL 拒绝）（本表 R05-001-stm32-u0-u5-porting-mqtt 观察项）。
- MQTT CONNACK 0x02（Client ID 被拒绝）（本表 R05-001-stm32-u0-u5-porting-mqtt 观察项）。
- 电气与射频边界：STM32L5：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32U0/U5：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 AT 网关：MQTT 遗嘱消息与 Retain」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-001-stm32-u0-u5-porting-mqtt）
- 版本边界：R05-001-stm32-u0-u5-porting-mqtt 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32L5 平台迁到 STM32U0/U5 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32L5 与 STM32U0/U5 的 MQTT/HTTP/应用协议 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 USART_CR1 的目标接口与 stm32-l5→stm32-u0-u5 差异（R05-001-stm32-u0-u5-porting-mqtt）。
- 步骤 2（控制器/寄存器/接口）：把源侧 DMA_ISR/DMA_CCR（USART RX DMA） 改写为目标侧 DMA_ISR/DMA_CCR（USART RX DMA），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-001-stm32-u0-u5-porting-mqtt）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_UART_AbortReceive_IT() 改写为目标侧 HAL_UART_AbortReceive_IT()，重写连接/收发/重试/TLS 证书与 AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪） 的错误恢复（R05-001-stm32-u0-u5-porting-mqtt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-001-stm32-u0-u5-porting-mqtt）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STM32U0/U5 版本、实测数据与遗留差异（R05-001-stm32-u0-u5-porting-mqtt）。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（STM32U545CET6）：围绕「外接 AT 网关：MQTT 遗嘱消息与 Retain」在 USART_CR1 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `USART_BRR` 的读回值。
- 任务 B：以 USART ORE/FE 置位导致 AT 响应乱码 作交叉查验，对照 `USART_ISR` 与 `HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）` 查验电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「HAL_UART_Receive_IT 未重挂导致事件丢失」边界场景，按本表定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32U545CET6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-001｜本篇 R05-001-stm32-u0-u5-porting-mqtt｜核验人/日期：______。

```bash
# R05-001 复核命令单 | STM32U0/U5 | STM32U545CET6
# 主题: 外接 AT 网关：MQTT 遗嘱消息与 Retain | 域: MQTT/HTTP/应用协议 | 焦点: USART_CR1
STM32CubeMX -q project.ioc
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）；SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | DMA_ISR/DMA_CCR（USART RX DMA） / USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 的复用、电平与天线净空核对 | R05-001-P441 |
| 寄存器/接口与配置值（示例） | GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM） / RCC_APB2ENR/RCC_APB1ENR（USART 时钟） | 示例位域/配置值 0x18；按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 读回 | R05-001-R105 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 85 ms；超时示例 257 ms；速率档位示例 1200 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T746 |
| 保护/恢复与错误项 | 错误示例：MQTT CONNACK 0x05（用户名密码/ACL 拒绝）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E975 |
| 复核命令与证据 | `picocom -b 115200 /dev/ttyUSB0` | STM32U545CET6；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C822 |

- 本页核对顺序：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） → GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM） → MQTT CONNACK 0x05（用户名密码/ACL 拒绝） → `picocom -b 115200 /dev/ttyUSB0`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-stm32-u0-u5-porting-mqtt-5858；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | RCC_APB2ENR/RCC_APB1ENR（USART 时钟） | HAL_UART_Receive_DMA() | USART ORE/FE 置位导致 AT 响应乱码 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-001-stm32-u0-u5-porting-mqtt-S1-1011 |
| 快照 2（MQTT/HTTP/应用协议） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | USART_CR1 | HAL_UART_AbortReceive_IT() | HAL_UART_Receive_IT 未重挂导致事件丢失 | `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` | R05-001-stm32-u0-u5-porting-mqtt-S2-5235 |
| 快照 3（MQTT/HTTP/应用协议） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | USART_CR2 | HAL_GPIO_WritePin() | DMA 环形缓冲覆盖未及时取出数据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-001-stm32-u0-u5-porting-mqtt-S3-7731 |
| 快照 4（MQTT/HTTP/应用协议） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | USART_CR3 | HAL_GPIO_EXTI_Callback() | AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪） | `arm-none-eabi-size build/firmware.elf` | R05-001-stm32-u0-u5-porting-mqtt-S4-5671 |
| 快照 5（MQTT/HTTP/应用协议） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | USART_BRR | HAL_GetTick() | MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `STM32CubeMX -q project.ioc` | R05-001-stm32-u0-u5-porting-mqtt-S5-3527 |
| 快照 6（MQTT/HTTP/应用协议） | NRST/BOOT0（复位与启动模式，外设不得强拉） | USART_ISR | AT+MQTTUSERCFG=0,1,"client","user","pass",0,0,"" | MQTT CONNACK 0x02（Client ID 被拒绝） | `cmake --build build --target firmware` | R05-001-stm32-u0-u5-porting-mqtt-S6-5785 |
| 快照 7（MQTT/HTTP/应用协议） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | USART_RDR/USART_TDR | AT+MQTTCONN=0,"broker",1883,0 | Keep Alive 超时断线（未发 PING 或任务阻塞） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-001-stm32-u0-u5-porting-mqtt-S7-0940 |
| 快照 8（MQTT/HTTP/应用协议） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | DMA_ISR/DMA_CCR（USART RX DMA） | AT+MQTTPUB=0,"topic","payload",1,0 | AT+MQTTPUB ERROR（未连接/负载超长） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-001-stm32-u0-u5-porting-mqtt-S8-9710 |
| 快照 9（MQTT/HTTP/应用协议） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM） | AT+MQTTSUB=0,"topic",1 | USART ORE/FE 置位导致 AT 响应乱码 | `picocom -b 115200 /dev/ttyUSB0` | R05-001-stm32-u0-u5-porting-mqtt-S9-9446 |
| 快照 10（MQTT/HTTP/应用协议） | PA13/PA14（SWD） | EXTI_IMR（模组事件中断） | HAL_UART_Init() | HAL_UART_Receive_IT 未重挂导致事件丢失 | `arm-none-eabi-gcc --version` | R05-001-stm32-u0-u5-porting-mqtt-S10-9879 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-693 TOPIC=dev/10/telemetry QOS=1 KEEPALIVE=117s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V705 |
| V2 | `CLIENT_ID=r05-145 TOPIC=dev/6D/telemetry QOS=2 KEEPALIVE=79s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V402 |
| V3 | `CLIENT_ID=r05-817 TOPIC=dev/FC/telemetry QOS=1 KEEPALIVE=78s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V149 |
| V4 | `CLIENT_ID=r05-959 TOPIC=dev/EC/telemetry QOS=2 KEEPALIVE=104s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V763 |
| V5 | `CLIENT_ID=r05-688 TOPIC=dev/5C/telemetry QOS=1 KEEPALIVE=101s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V095 |
| V6 | `CLIENT_ID=r05-624 TOPIC=dev/41/telemetry QOS=2 KEEPALIVE=89s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V185 |
| V7 | `CLIENT_ID=r05-801 TOPIC=dev/C1/telemetry QOS=1 KEEPALIVE=66s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V092 |
| V8 | `CLIENT_ID=r05-429 TOPIC=dev/1B/telemetry QOS=2 KEEPALIVE=103s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V135 |
| V9 | `CLIENT_ID=r05-406 TOPIC=dev/7E/telemetry QOS=1 KEEPALIVE=114s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V336 |
| V10 | `CLIENT_ID=r05-713 TOPIC=dev/81/telemetry QOS=2 KEEPALIVE=117s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V112 |

## 来源与口径

- ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）
- ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）

- 口径说明（R05-001-stm32-u0-u5-porting-mqtt）：适用 STM32U545CET6，主题「外接 AT 网关：MQTT 遗嘱消息与 Retain」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-stm32-u0-u5-porting-002.md)
- [上一轮同类速查表 R04](./r04-stm32-u0-u5-porting-001.md)
