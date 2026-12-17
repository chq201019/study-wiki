---
title: "STM32G4 移植/验证速查表：从 STM32L0 迁到 STM32G4——外接 AT 网关：MQTT 客户端 ID 冲突（STM32L0 → STM32G4 · R05-003）"
description: "STM32G4 移植/验证速查表：外接 AT 网关：MQTT 客户端 ID 冲突；适用 Nucleo-G474RE 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-g4"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-g4"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / Nucleo-G474RE / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32G4 移植/验证速查表：从 STM32L0 迁到 STM32G4——外接 AT 网关：MQTT 客户端 ID 冲突（STM32L0 → STM32G4 · R05-003）

> **适用型号/版本**：STM32G4（代表：Nucleo-G474RE）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-stm32-g4-porting-mqtt

## 适用范围与版本

- 适用型号：Nucleo-G474RE
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗） / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：外接 AT 网关：MQTT 客户端 ID 冲突
- 源平台口径：STM32L0 的 MQTT/HTTP/应用协议 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 目标平台口径：STM32G4 的 MQTT/HTTP/应用协议 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 表型/平台组：移植/验证（stm32 / stm32-g4）
- 核验日期：2026-12-16
- 本页编号：R05-003-stm32-g4-porting-mqtt

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32L0 平台迁到 STM32G4 平台**：本页比较 STM32L0 与 STM32G4 在「外接 AT 网关：MQTT 客户端 ID 冲突」（MQTT/HTTP/应用协议）上的实现差异，核验日期 2026-12-16，本表编号 R05-003-stm32-g4-porting-mqtt；源 SDK 基线 STM32CubeL0 v1.12.x，目标 SDK 基线 STM32CubeG4 v1.6.x，源文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual，目标文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32L0：无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeL0 v1.12.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线。（STM32L0 的 MQTT/HTTP/应用协议 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）；STM32G4：无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeG4 v1.6.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线。（STM32G4 的 MQTT/HTTP/应用协议 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 USART_CR3 与 AT+MQTTCONN=0,"broker",1883,0 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32L0：3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）；外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）。STM32G4：3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）；外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）。STM32L0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32L0：EXTI_IMR（模组事件中断）；RCC_APB2ENR/RCC_APB1ENR（USART 时钟）。STM32G4：EXTI_IMR（模组事件中断）；RCC_APB2ENR/RCC_APB1ENR（USART 时钟）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0377 STM32L0x1/x2/x3 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32L0：AT+MQTTUSERCFG=0,1,"client","user","pass",0,0,""；AT+MQTTCONN=0,"broker",1883,0；命令 `echo verify`。STM32G4：AT+MQTTUSERCFG=0,1,"client","user","pass",0,0,""；AT+MQTTCONN=0,"broker",1883,0；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STM32L0：Client ID 全局唯一，QoS0/1 按业务选择并处理 PUBACK/重试；STM32G4：Client ID 全局唯一，QoS0/1 按业务选择并处理 PUBACK/重试。对照表 5 行给出引脚/控制器/API/错误/复验维度，比对卡与示例向量带 R05-003-stm32-g4-porting-mqtt 定位码；先按 评审与测试时重点看 USART_CR3 与 AT+MQTTCONN=0,"broker",1883,0 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 MQTT/HTTP/应用协议 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：STM32L0 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeL0 v1.12.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；STM32G4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeG4 v1.6.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32L0 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；STM32G4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：STM32L0 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeL0 v1.12.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；STM32G4 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeG4 v1.6.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：STM32L0 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STM32G4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：STM32L0 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；STM32G4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；TLS/DTLS/安全连接（TLS）：STM32L0 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；STM32G4 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：STM32L0 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeL0 v1.12.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；STM32G4 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeG4 v1.6.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32L0：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。STM32G4：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32L0：AT+MQTTPUB ERROR（未连接/负载超长）；USART ORE/FE 置位导致 AT 响应乱码；HAL_UART_Receive_IT 未重挂导致事件丢失。STM32G4：AT+MQTTPUB ERROR（未连接/负载超长）；USART ORE/FE 置位导致 AT 响应乱码；HAL_UART_Receive_IT 未重挂导致事件丢失。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32L0：Keep Alive 与断线退避防止 broker 踢线，MQTT over TLS 走 8883 并设置模组 SSL 证书/时间；STM32G4：Keep Alive 与断线退避防止 broker 踢线，MQTT over TLS 走 8883 并设置模组 SSL 证书/时间。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STM32G4 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 STM32L0 与 STM32G4 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-003-stm32-g4-porting-mqtt；源侧 STM32L0 依据 ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STM32G4 依据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32L0 做法/寄存器/API | STM32G4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32L0：3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | STM32G4：3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | 按「外接 AT 网关：MQTT 客户端 ID 冲突」逐项改写并回归；先查 STM32L0 与 STM32G4 的协议能力口径，再执行验证步骤（R05-003） |
| 控制器实例/寄存器/接口 | STM32L0：EXTI_IMR（模组事件中断） | STM32G4：EXTI_IMR（模组事件中断） | 按「外接 AT 网关：MQTT 客户端 ID 冲突」逐项改写并回归；先查 STM32L0 与 STM32G4 的协议能力口径，再执行验证步骤（R05-003） |
| API/命令/工具链 | STM32L0：AT+MQTTUSERCFG=0,1,"client","user","pass",0,0,"" | STM32G4：AT+MQTTUSERCFG=0,1,"client","user","pass",0,0,"" | 按「外接 AT 网关：MQTT 客户端 ID 冲突」逐项改写并回归；先查 STM32L0 与 STM32G4 的协议能力口径，再执行验证步骤（R05-003） |
| 错误码/重试/日志 | STM32L0：AT+MQTTPUB ERROR（未连接/负载超长） | STM32G4：AT+MQTTPUB ERROR（未连接/负载超长） | 按「外接 AT 网关：MQTT 客户端 ID 冲突」逐项改写并回归；先查 STM32L0 与 STM32G4 的协议能力口径，再执行验证步骤（R05-003） |
| 固件/安全/验证与回归 | STM32L0：arm-none-eabi-size build/firmware.elf | STM32G4：arm-none-eabi-size build/firmware.elf | 按「外接 AT 网关：MQTT 客户端 ID 冲突」逐项改写并回归；先查 STM32L0 与 STM32G4 的协议能力口径，再执行验证步骤（R05-003） |

## 命令 / 代码片段

### STM32L0 侧片段

```c
/* STM32Cube HAL · STM32L0 · STM32L0 · R05-003
 * 主题: 外接 AT 网关：MQTT 客户端 ID 冲突 | SDK: STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x */
#include "stm32l0xx_hal.h"
static const uint8_t mqtt_cfg[] = "AT+MQTTUSERCFG=0,1,\"client\",\"user\",\"pass\",0,0,\"\"\r\n";
void r05_mqtt_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 网关承载 MQTT；UART 交叉共地、DMA/IDLE + 行缓冲 */
    HAL_UART_Transmit(huart, (uint8_t *)mqtt_cfg, sizeof(mqtt_cfg) - 1, 100);
    /* 等 OK 后发 MQTTCONN/MQTTPUB/MQTTSUB；CONNACK/Keep Alive/重连与 USART_CR1 配合 */
}
```

### STM32G4 侧片段

```c
/* STM32Cube HAL · STM32G4 · Nucleo-G474RE · R05-003
 * 主题: 外接 AT 网关：MQTT 客户端 ID 冲突 | SDK: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x */
#include "stm32g4xx_hal.h"
static const uint8_t mqtt_cfg[] = "AT+MQTTUSERCFG=0,1,\"client\",\"user\",\"pass\",0,0,\"\"\r\n";
void r05_mqtt_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 网关承载 MQTT；UART 交叉共地、DMA/IDLE + 行缓冲 */
    HAL_UART_Transmit(huart, (uint8_t *)mqtt_cfg, sizeof(mqtt_cfg) - 1, 100);
    /* 等 OK 后发 MQTTCONN/MQTTPUB/MQTTSUB；CONNACK/Keep Alive/重连与 USART_CR1 配合 */
}
```

## 使用与核验建议

围绕 STM32G4 的「外接 AT 网关：MQTT 客户端 ID 冲突」，先在实板或仿真中测试 USART_CR3，再对照 AT+MQTTCONN=0,"broker",1883,0 与下方表格完成无线/网络链路复核。 本篇给出从 STM32L0 平台迁到 STM32G4 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-stm32-g4-porting-mqtt）。

## 易错点与边界条件

- AT+MQTTPUB ERROR（未连接/负载超长）（本表 R05-003-stm32-g4-porting-mqtt 观察项）。
- USART ORE/FE 置位导致 AT 响应乱码（本表 R05-003-stm32-g4-porting-mqtt 观察项）。
- HAL_UART_Receive_IT 未重挂导致事件丢失（本篇 R05-003-stm32-g4-porting-mqtt 观察项）。
- 电气与射频边界：STM32L0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 AT 网关：MQTT 客户端 ID 冲突」结果，超出本表手册范围的操作不得作为量产根据。（本表 R05-003-stm32-g4-porting-mqtt）
- 版本边界：R05-003-stm32-g4-porting-mqtt 以 STM32CubeL0 v1.12.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32L0 平台迁到 STM32G4 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32L0 与 STM32G4 的 MQTT/HTTP/应用协议 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 USART_CR3 的目标接口与 stm32-l0→stm32-g4 差异（R05-003-stm32-g4-porting-mqtt）。
- 步骤 2（控制器/寄存器/接口）：把源侧 EXTI_IMR（模组事件中断） 改写为目标侧 EXTI_IMR（模组事件中断），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-003-stm32-g4-porting-mqtt）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 AT+MQTTUSERCFG=0,1,"client","user","pass",0,0,"" 改写为目标侧 AT+MQTTUSERCFG=0,1,"client","user","pass",0,0,""，重写连接/收发/重试/TLS 证书与 AT+MQTTPUB ERROR（未连接/负载超长） 的错误恢复（R05-003-stm32-g4-porting-mqtt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/firmware.elf` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-003-stm32-g4-porting-mqtt）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STM32G4 版本、实测数据与遗留差异（R05-003-stm32-g4-porting-mqtt）。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（Nucleo-G474RE）：围绕「外接 AT 网关：MQTT 客户端 ID 冲突」在 USART_CR3 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` 的输出，并比对 `USART_RDR/USART_TDR` 的读回值。
- 任务 B：以 AT+MQTTCONN=0,"broker",1883,0 作交叉查验，对照 `DMA_ISR/DMA_CCR（USART RX DMA）` 与 `NRST/BOOT0` 查验电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「MQTT CONNACK 0x02（Client ID 被拒绝）」边界场景，按本表定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Nucleo-G474RE｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-003｜本篇 R05-003-stm32-g4-porting-mqtt｜核验人/日期：______。

```bash
# R05-003 复核命令单 | STM32G4 | Nucleo-G474RE
# 主题: 外接 AT 网关：MQTT 客户端 ID 冲突 | 域: MQTT/HTTP/应用协议 | 焦点: USART_CR3
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）；PF0/PF1（HSE 晶振） | EXTI_IMR（模组事件中断） / 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） 的复用、电平与天线净空核对 | R05-003-P236 |
| 寄存器/接口与配置值（示例） | RCC_APB2ENR/RCC_APB1ENR（USART 时钟） / USART_CR2 | 示例位域/配置值 0x4E；按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 读回 | R05-003-R535 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 61 ms；超时示例 1266 ms；速率档位示例 700 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T445 |
| 保护/恢复与错误项 | 错误示例：USART ORE/FE 置位导致 AT 响应乱码；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E859 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | Nucleo-G474RE；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C580 |

- 本页核对顺序：ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） → RCC_APB2ENR/RCC_APB1ENR（USART 时钟） → USART ORE/FE 置位导致 AT 响应乱码 → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-stm32-g4-porting-mqtt-5233；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | USART_CR2 | HAL_GetTick() | MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` | R05-003-stm32-g4-porting-mqtt-S1-0384 |
| 快照 2（MQTT/HTTP/应用协议） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | USART_CR3 | AT+MQTTUSERCFG=0,1,"client","user","pass",0,0,"" | MQTT CONNACK 0x02（Client ID 被拒绝） | `arm-none-eabi-size build/firmware.elf` | R05-003-stm32-g4-porting-mqtt-S2-8489 |
| 快照 3（MQTT/HTTP/应用协议） | PA13/PA14（SWD） | USART_BRR | AT+MQTTCONN=0,"broker",1883,0 | Keep Alive 超时断线（未发 PING 或任务阻塞） | `STM32CubeMX -q project.ioc` | R05-003-stm32-g4-porting-mqtt-S3-5773 |
| 快照 4（MQTT/HTTP/应用协议） | PF0/PF1（HSE 晶振） | USART_ISR | AT+MQTTPUB=0,"topic","payload",1,0 | AT+MQTTPUB ERROR（未连接/负载超长） | `cmake --build build --target firmware` | R05-003-stm32-g4-porting-mqtt-S4-8834 |
| 快照 5（MQTT/HTTP/应用协议） | NRST/BOOT0 | USART_RDR/USART_TDR | AT+MQTTSUB=0,"topic",1 | USART ORE/FE 置位导致 AT 响应乱码 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-003-stm32-g4-porting-mqtt-S5-9876 |
| 快照 6（MQTT/HTTP/应用协议） | SWD/JTAG 引脚 | DMA_ISR/DMA_CCR（USART RX DMA） | HAL_UART_Init() | HAL_UART_Receive_IT 未重挂导致事件丢失 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-003-stm32-g4-porting-mqtt-S6-5452 |
| 快照 7（MQTT/HTTP/应用协议） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM） | HAL_UART_Transmit() | DMA 环形缓冲覆盖未及时取出数据 | `picocom -b 115200 /dev/ttyUSB0` | R05-003-stm32-g4-porting-mqtt-S7-4573 |
| 快照 8（MQTT/HTTP/应用协议） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | EXTI_IMR（模组事件中断） | HAL_UART_Receive_IT() | AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪） | `arm-none-eabi-gcc --version` | R05-003-stm32-g4-porting-mqtt-S8-1494 |
| 快照 9（MQTT/HTTP/应用协议） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | RCC_APB2ENR/RCC_APB1ENR（USART 时钟） | HAL_UART_Receive_DMA() | MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-003-stm32-g4-porting-mqtt-S9-0330 |
| 快照 10（MQTT/HTTP/应用协议） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | USART_CR1 | HAL_UART_AbortReceive_IT() | MQTT CONNACK 0x02（Client ID 被拒绝） | `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` | R05-003-stm32-g4-porting-mqtt-S10-7539 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-940 TOPIC=dev/B9/telemetry QOS=1 KEEPALIVE=77s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V074 |
| V2 | `CLIENT_ID=r05-970 TOPIC=dev/58/telemetry QOS=2 KEEPALIVE=46s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V233 |
| V3 | `CLIENT_ID=r05-957 TOPIC=dev/CB/telemetry QOS=1 KEEPALIVE=49s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V496 |
| V4 | `CLIENT_ID=r05-566 TOPIC=dev/53/telemetry QOS=2 KEEPALIVE=104s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V028 |
| V5 | `CLIENT_ID=r05-389 TOPIC=dev/F6/telemetry QOS=1 KEEPALIVE=32s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V538 |
| V6 | `CLIENT_ID=r05-174 TOPIC=dev/CE/telemetry QOS=2 KEEPALIVE=35s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V247 |
| V7 | `CLIENT_ID=r05-732 TOPIC=dev/3B/telemetry QOS=1 KEEPALIVE=46s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V495 |
| V8 | `CLIENT_ID=r05-465 TOPIC=dev/1B/telemetry QOS=2 KEEPALIVE=102s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V849 |
| V9 | `CLIENT_ID=r05-836 TOPIC=dev/FB/telemetry QOS=1 KEEPALIVE=32s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V764 |
| V10 | `CLIENT_ID=r05-712 TOPIC=dev/4F/telemetry QOS=2 KEEPALIVE=92s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V665 |

## 来源与口径

- ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R05-003-stm32-g4-porting-mqtt）：适用 Nucleo-G474RE，主题「外接 AT 网关：MQTT 客户端 ID 冲突」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-stm32-g4-porting-004.md)
- [上一轮同类速查表 R04](./r04-stm32-g4-porting-003.md)
