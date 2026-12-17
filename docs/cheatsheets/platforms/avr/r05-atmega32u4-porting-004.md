---
title: "ATmega32U4 移植/验证速查表：从 STM32F1 迁到 ATmega32U4——外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接（STM32F1 → ATmega32U4 · R05-004）"
description: "ATmega32U4 移植/验证速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接；适用 ATmega32U4-MU（QFN-44） 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega32u4"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega32u4"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / ATmega32U4-MU（QFN-44） / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
---

# ATmega32U4 移植/验证速查表：从 STM32F1 迁到 ATmega32U4——外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接（STM32F1 → ATmega32U4 · R05-004）

> **适用型号/版本**：ATmega32U4（代表：ATmega32U4-MU（QFN-44））｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-atmega32u4-porting-thread

## 适用范围与版本

- 适用型号：ATmega32U4-MU（QFN-44）
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR + 片上 USB 控制器
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接
- 源平台口径：STM32F1 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：ATmega32U4 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（avr / atmega32u4）
- 核验日期：2026-12-16
- 本页编号：R05-004-atmega32u4-porting-thread

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 ATmega32U4 平台**：本篇比较 STM32F1 与 ATmega32U4 在「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接」（Thread/Zigbee/802.15.4）上的实现差异，核验日期 2026-12-16，本篇编号 R05-004-atmega32u4-porting-thread；源 SDK 基线 STM32CubeF1 v1.8.x，目标 SDK 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 Microchip ATmega32U4 Datasheet DS40002166。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F1：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设。（STM32F1 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；ATmega32U4：） 无内置 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力。（ATmega32U4 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 EXTI_IMR/EXTI_RTSR（模组事件中断） 与 AT 返回 ERROR（命令集/参数格式错） 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F1：PC14/PC15（OSC32 晶振）；USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线）。ATmega32U4：USB D-/D+（片内 USB 控制器，按板卡与保险丝/晶振设计）；D0/RX（PD2，USB 复用，勿作普通 IO）。STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega32U4：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F1：DMA_ISR（UART RX DMA）；USART_CR1。ATmega32U4：TWCR；TWDR。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0008 STM32F101/102/103/105/107 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F1：AT+SEND；HAL_UART_Init()；命令 `echo verify`。ATmega32U4：ISR(USART1_RX_vect)；SPCR |= (1 &lt;&lt; SPE) | (1 &lt;&lt; MSTR)；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STM32F1：外接 802.15.4/Thread 模组通过 USART 与 STM32 通信时，TX/RX 交叉并共地，AT 事件按 CRLF 缓冲与超时处理；ATmega32U4：AVR 外接 802.15.4/Thread 模组时，UART 交叉共地并做 5V↔3.3V 电平转换，先测试 AT/串口帧格式。对照表 5 行给出引脚/控制器/API/错误/测试维度，比对卡与示例向量带 R05-004-atmega32u4-porting-thread 定位码；先按 评审与测试时重点看 EXTI_IMR/EXTI_RTSR（模组事件中断） 与 AT 返回 ERROR（命令集/参数格式错） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 Thread/Zigbee/802.15.4 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：STM32F1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；ATmega32U4 ） 无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；ATmega32U4 有 1 个硬件 USART、SPI 与片内 USB 控制器（USB CDC/DFU 可用），无片内无线/以太网；BLE/蓝牙低功耗（BLE）：STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；ATmega32U4 ） 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若运用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；以太网/LwIP（以太网）：STM32F1 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；ATmega32U4 ） 无内置以太网 MAC，本页经 SPI 外接 W5500 以太网控制器，主控运用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；ATmega32U4 ） 无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；MQTT/HTTP/应用协议（MQTT）：STM32F1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；ATmega32U4 ） 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：STM32F1 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；ATmega32U4 ） 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F1 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；ATmega32U4 ） 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F1：USB-TTL 调试串口（USART1 PA9/PA10）；W5500 SPI 以太网模块（PA5/6/7 + CS/INT）。ATmega32U4：5V/3.3V LDO 与电平转换板（独立供电共地）；ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F1：入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配）；AT 返回 ERROR（命令集/参数格式错）；HAL_UART_Receive_IT 未重挂导致丢事件。ATmega32U4：入网失败（PAN ID/Channel/Master Key 不匹配）；AT 返回 ERROR（命令集/参数格式错）；UART 接收缓冲溢出（事件行过长或中断阻塞）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：Thread 入网参数（Channel/PAN ID/Master Key）需与边界路由器一致，入网成功后保存参数并处理父节点切换；ATmega32U4：Thread 入网需统一 Channel、PAN ID、Master Key 并对接边界路由器，入网成功后保存参数、断线按退避重试。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ATmega32U4 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 STM32F1 与 ATmega32U4 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-004-atmega32u4-porting-thread；源侧 STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 ATmega32U4 根据 Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT） 与 Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32F1 做法/寄存器/API | ATmega32U4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F1：PC14/PC15（OSC32 晶振） | ATmega32U4：USB D-/D+（片内 USB 控制器，按板卡与保险丝/晶振设计） | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接」逐项改写并回归；先查 STM32F1 与 ATmega32U4 的协议能力口径，再执行验证步骤（R05-004） |
| 控制器实例/寄存器/接口 | STM32F1：DMA_ISR（UART RX DMA） | ATmega32U4：TWCR | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接」逐项改写并回归；先查 STM32F1 与 ATmega32U4 的协议能力口径，再执行验证步骤（R05-004） |
| API/命令/工具链 | STM32F1：AT+SEND | ATmega32U4：ISR(USART1_RX_vect) | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接」逐项改写并回归；先查 STM32F1 与 ATmega32U4 的协议能力口径，再执行验证步骤（R05-004） |
| 错误码/重试/日志 | STM32F1：入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配） | ATmega32U4：入网失败（PAN ID/Channel/Master Key 不匹配） | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接」逐项改写并回归；先查 STM32F1 与 ATmega32U4 的协议能力口径，再执行验证步骤（R05-004） |
| 固件/安全/验证与回归 | STM32F1：STM32CubeMX -q project.ioc | ATmega32U4：avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接」逐项改写并回归；先查 STM32F1 与 ATmega32U4 的协议能力口径，再执行验证步骤（R05-004） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · STM32F1 · R05-004
 * 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
#include "stm32f1xx_hal.h"
static const uint8_t join[] = "AT+JOIN\r\n";
void r05_thread_at(UART_HandleTypeDef *huart) {
    /* 外接 802.15.4/Thread 模组：USART TX/RX 交叉共地，事件按 CRLF 行解析 */
    HAL_UART_Transmit(huart, (uint8_t *)join, sizeof(join) - 1, 100);
    /* OK/ERROR 状态机与 NVM 参数保存；寄存器 USART_CR1 先配置 USART/DMA */
}
```

### ATmega32U4 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega32U4 · ATmega32U4-MU（QFN-44） · R05-004
 * 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接 | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA */
#include <avr/io.h>
#include <util/delay.h>
static void r05_uart_init(void) {
    UBRR1L = 8; UBRR1H = 0; /* 115200 @16MHz，按实际 F_CPU 重算 */
    UCSR1B = (1 << RXEN1) | (1 << TXEN1) | (1 << RXCIE1);
    UCSR1C = (1 << UCSZ11) | (1 << UCSZ10);
}
static void r05_uart_send(const char *s) {
    while (*s) { while (!(UCSR1A & (1 << UDRE1))) {} UDR1 = (uint8_t)*s++; }
}
void r05_at_start(void) {
    r05_uart_init();
    r05_uart_send("AT+JOIN\r\n");
    /* 接收中断/环形缓冲解析 OK/ERROR；5V 系统接 3.3V 模组必须电平转换并共地（UDR1） */
}
```

## 使用与核验建议

联调 ATmega32U4（ATmega32U4-MU（QFN-44））的「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接」前，先读清 晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） 与 AT 返回 ERROR（命令集/参数格式错） 的复用/时钟/供电约束，再执行代码片段与复验清单。 本页给出从 STM32F1 平台迁到 ATmega32U4 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-004-atmega32u4-porting-thread）。

## 易错点与边界条件

- 入网失败（PAN ID/Channel/Master Key 不匹配）（本表 R05-004-atmega32u4-porting-thread 观察项）。
- AT 返回 ERROR（命令集/参数格式错）（本篇 R05-004-atmega32u4-porting-thread 观察项）。
- UART 接收缓冲溢出（事件行过长或中断阻塞）（本篇 R05-004-atmega32u4-porting-thread 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega32U4：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V，焦点 晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册复核，实板异常先断电量测再上电。（本篇 R05-004-atmega32u4-porting-thread）
- 版本边界：R05-004-atmega32u4-porting-thread 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 ATmega32U4 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F1 与 ATmega32U4 的 Thread/Zigbee/802.15.4 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） 的目标接口与 stm32-f1→atmega32u4 差异（R05-004-atmega32u4-porting-thread）。
- 步骤 2（控制器/寄存器/接口）：把源侧 DMA_ISR（UART RX DMA） 改写为目标侧 TWCR，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-004-atmega32u4-porting-thread）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 AT+SEND 改写为目标侧 ISR(USART1_RX_vect)，重写连接/收发/重试/TLS 证书与 入网失败（PAN ID/Channel/Master Key 不匹配） 的错误恢复（R05-004-atmega32u4-porting-thread）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-004-atmega32u4-porting-thread）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ATmega32U4 版本、实测数据与遗留差异（R05-004-atmega32u4-porting-thread）。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（ATmega32U4-MU（QFN-44））：围绕「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接」在 晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） 上搭建最小测试，记录 `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` 的输出，并复核 `PRR1` 的读回值。
- 任务 B：以 AT 返回 ERROR（命令集/参数格式错） 作交叉查验，对照 `UDCON` 与 `D4（PD4）` 查验电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「5V 与 3.3V 电平不匹配导致串口乱码」边界场景，按本表定位步骤排查并用 `arduino-cli compile --fqbn arduino:avr:leonardo` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ATmega32U4-MU（QFN-44）｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-004｜本表 R05-004-atmega32u4-porting-thread｜核验人/日期：______。

```bash
# R05-004 复核命令单 | ATmega32U4 | ATmega32U4-MU（QFN-44）
# 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接 | 域: Thread/Zigbee/802.15.4 | 焦点: 晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图）
picocom -b 115200 /dev/ttyUSB0
avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega32u4 firmware.elf
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | D1/TX（PD3，USB 复用）；D3/SCL（PD0/INT0/PCINT/PWM） | TWCR / USB D-/D+（片内 USB 控制器，按板卡与保险丝/晶振设计） 的复用、电平与天线净空核对 | R05-004-P416 |
| 寄存器/接口与配置值（示例） | SPDR / TWCR | 示例位域/配置值 0x6B；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R05-004-R676 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 96 ms；超时示例 1593 ms；速率档位示例 1950 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T876 |
| 保护/恢复与错误项 | 错误示例：AT 返回 ERROR（命令集/参数格式错）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E996 |
| 复核命令与证据 | `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` | ATmega32U4-MU（QFN-44）；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C065 |

- 本页核对顺序：D1/TX（PD3，USB 复用） → SPDR → AT 返回 ERROR（命令集/参数格式错） → `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-atmega32u4-porting-thread-2075；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USB D-/D+（片内 USB 控制器，按板卡与保险丝/晶振设计）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | D0/RX（PD2，USB 复用，勿作普通 IO） | USBSTA | UDR1 = c | 边界路由器前缀/防火墙阻断 IPv6 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R05-004-atmega32u4-porting-thread-S1-1919 |
| 快照 2（Thread/Zigbee/802.15.4） | D1/TX（PD3，USB 复用） | UDR1 | ISR(USART1_RX_vect) | 5V 与 3.3V 电平不匹配导致串口乱码 | `picocom -b 115200 /dev/ttyUSB0` | R05-004-atmega32u4-porting-thread-S2-5661 |
| 快照 3（Thread/Zigbee/802.15.4） | D2/SDA（PD1/INT1/PCINT） | UCSR1A | SPCR /= (1 &lt;&lt; SPE) / (1 &lt;&lt; MSTR) | 模组 AT 无响应（TX/RX/波特率/电平/共地） | `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R05-004-atmega32u4-porting-thread-S3-3857 |
| 快照 4（Thread/Zigbee/802.15.4） | D3/SCL（PD0/INT0/PCINT/PWM） | UCSR1B | SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF))) | 入网失败（PAN ID/Channel/Master Key 不匹配） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-004-atmega32u4-porting-thread-S4-0182 |
| 快照 5（Thread/Zigbee/802.15.4） | D4（PD4） | UCSR1C | TWCR = (1 &lt;&lt; TWINT) / (1 &lt;&lt; TWEN) | AT 返回 ERROR（命令集/参数格式错） | `avr-size --format=avr --mcu=atmega32u4 firmware.elf` | R05-004-atmega32u4-porting-thread-S5-0348 |
| 快照 6（Thread/Zigbee/802.15.4） | UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | UBRR1L | UCSR1B /= (1 &lt;&lt; RXEN1) / (1 &lt;&lt; TXEN1) | UART 接收缓冲溢出（事件行过长或中断阻塞） | `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` | R05-004-atmega32u4-porting-thread-S6-9248 |
| 快照 7（Thread/Zigbee/802.15.4） | SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） | UBRR1H | UCSR1B /= (1 &lt;&lt; RXCIE1) | 模组 NVM 未保存导致重启掉网 | `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` | R05-004-atmega32u4-porting-thread-S7-8787 |
| 快照 8（Thread/Zigbee/802.15.4） | I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | USART1_RX_vect | UBRR1L = 8 | 模组供电跌落（射频峰值电流） | `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R05-004-atmega32u4-porting-thread-S8-9564 |
| 快照 9（Thread/Zigbee/802.15.4） | 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） | USART1_UDRE_vect | while (!(UCSR1A & (1 &lt;&lt; UDRE1))) | 边界路由器前缀/防火墙阻断 IPv6 | `arduino-cli compile --fqbn arduino:avr:leonardo` | R05-004-atmega32u4-porting-thread-S9-2540 |
| 快照 10（Thread/Zigbee/802.15.4） | 5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） | SPCR | UDR1 = c | 5V 与 3.3V 电平不匹配导致串口乱码 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R05-004-atmega32u4-porting-thread-S10-5811 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=22 PAN=0x5382 ROLE=child SED=4 POLL=205ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V467 |
| V2 | `CH=22 PAN=0xACC1 ROLE=child SED=2 POLL=966ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V373 |
| V3 | `CH=24 PAN=0xDDD5 ROLE=child SED=3 POLL=510ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V019 |
| V4 | `CH=25 PAN=0xD8B3 ROLE=child SED=3 POLL=866ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V658 |
| V5 | `CH=21 PAN=0x7DDA ROLE=child SED=3 POLL=176ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V070 |
| V6 | `CH=13 PAN=0xCE64 ROLE=child SED=1 POLL=290ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V799 |
| V7 | `CH=23 PAN=0x80D0 ROLE=child SED=3 POLL=760ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V683 |
| V8 | `CH=21 PAN=0x8F99 ROLE=child SED=1 POLL=920ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V080 |
| V9 | `CH=19 PAN=0x4BC2 ROLE=child SED=1 POLL=144ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V533 |
| V10 | `CH=23 PAN=0x63D5 ROLE=child SED=1 POLL=662ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V342 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）

- 口径说明（R05-004-atmega32u4-porting-thread）：适用 ATmega32U4-MU（QFN-44），主题「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与 Commissioner 对接」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-atmega32u4-porting-001.md)
- [上一轮同类速查表 R04](./r04-atmega32u4-porting-004.md)
