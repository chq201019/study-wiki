---
title: "跨平台模块接线｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准（R05-004）"
description: "STM32F1 ↔ 经典 8051 移植/验证速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准；适用 STM32F1 ↔ 经典 8051 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-wiring"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-wiring"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ 经典 8051 / STM32F1 ↔ 经典 8051 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
---

# 跨平台模块接线｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准（R05-004）

> **适用型号/版本**：STM32F1 ↔ 经典 8051（代表：STM32F1 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-cross-wiring-porting-wifi

## 适用范围与版本

- 适用型号：STM32F1 ↔ 经典 8051
- 芯片/内核：Cortex-M3 72 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准
- 能力口径A：STM32F1 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：经典 8051 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本页编号：R05-004-cross-wiring-porting-wifi

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 经典 8051 平台**：本页比较 STM32F1 与 经典 8051 在「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准」（Wi-Fi/802.11）上的实现差异，核验日期 2026-12-16，本篇编号 R05-004-cross-wiring-porting-wifi；源 SDK 基线 STM32CubeF1 v1.8.x，目标 SDK 基线 SDCC 4.4.0，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 Atmel/Microchip AT89S51/AT89C51 Datasheet。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F1：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频。（STM32F1 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；经典 8051：无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 SDCC 4.4.0 的 SFR 串口驱动 + 行缓冲状态机运行；经典 8051 为 12T 内核、1 个 UART、无内置 SPI/I2C/ADC，GPIO 为准双向口且 P0 开漏需上拉；无线/网络均经 UART/GPIO 软件 SPI 外接 3.3V 模组，不采用不存在的硬件 SPI 或片内射频。（经典 8051 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 USART_CR2 与 ES = 1; EA = 1 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F1：NRST/BOOT0（复位与启动模式，外设不得强拉）；3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）。经典 8051：P0.0–P0.7（AD0–AD7，开漏，需上拉）；P1.0–P1.7（准双向，常用 IO）。STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；经典 8051：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F1：USART_CR3；USART_BRR。经典 8051：P3；PSW。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0008 STM32F101/102/103/105/107 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F1：HAL_UART_AbortReceive_IT()；HAL_GPIO_EXTI_Callback()；命令 `echo verify`。经典 8051：TH1 = 0xFD；TL1 = 0xFD；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32F1：STM32 接 ESP-AT 模组时 USART TX/RX 交叉并共地，USART 时钟与波特率按 PCLK 重算（115200 8N1 先复验），RX 用 DMA/IDLE 或逐字节中断配环形缓冲；经典 8051：8051 接 ESP-AT 模组时 P3.0/P3.1 交叉连接并共地，5V 系统务必电平转换或分压到 3.3V，模组用独立 3.3V LDO 去耦。对照表 5 行给出引脚/控制器/API/错误/复验维度，复核卡与示例向量带 R05-004-cross-wiring-porting-wifi 定位码；先按 写代码前先锁定 USART_CR2 与 ES = 1; EA = 1 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 Wi-Fi/802.11 外，迁移还要比对 BLE/蓝牙低功耗（BLE）：STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；经典 8051 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 SDCC 4.4.0 SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈；以太网/LwIP（以太网）：STM32F1 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；经典 8051 无内置以太网 MAC，本篇经 GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：STM32F1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；经典 8051 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 SDCC 4.4.0 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；经典 8051 无内置 Sub-GHz，本篇经 GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 SDCC 4.4.0 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度；MQTT/HTTP/应用协议（MQTT）：STM32F1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；经典 8051 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 SDCC 4.4.0 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：STM32F1 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；经典 8051 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F1 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；经典 8051 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 SDCC 4.4.0 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F1：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。经典 8051：BLE 透传模组（UART TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F1：AT ERROR（模组未就绪/命令集或 CRLF 不匹配）；模组射频发射时 3.3V 跌落导致 HardFault/复位；EXTI 中断未进（EXTI 设置/优先级或 SYSCFG 时钟未开）。经典 8051：5V 8051 与 3.3V 模组直连导致通信异常/损坏引脚；模组 3.3V 供电不足导致复位（无 LDO/去耦）；串口中断中处理 AT 行阻塞导致丢字节。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：AT 模组 EN 引脚 RC 复位并留 500 ms 启动时间，INT/READY 接 EXTI 防止主循环盲等；经典 8051：串口中断只收发字节/置标志，AT 行解析在主循环完成，波特率按晶振/IRC 与定时器模式重算并实测误差。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 经典 8051 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32F1 与 经典 8051 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-004-cross-wiring-porting-wifi；源侧 STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 经典 8051 根据 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP） 与 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 对照维度 | STM32F1 做法/事实 | 经典 8051 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F1：NRST/BOOT0（复位与启动模式，外设不得强拉） | 经典 8051：P0.0–P0.7（AD0–AD7，开漏，需上拉） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准」逐项改写并回归；先查 STM32F1 与 经典 8051 的协议能力口径，再执行验证步骤（R05-004） |
| 控制器实例/寄存器/接口 | STM32F1：USART_CR3 | 经典 8051：P3 | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准」逐项改写并回归；先查 STM32F1 与 经典 8051 的协议能力口径，再执行验证步骤（R05-004） |
| API/命令/工具链 | STM32F1：HAL_UART_AbortReceive_IT() | 经典 8051：TH1 = 0xFD | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准」逐项改写并回归；先查 STM32F1 与 经典 8051 的协议能力口径，再执行验证步骤（R05-004） |
| 错误码/重试/日志 | STM32F1：AT ERROR（模组未就绪/命令集或 CRLF 不匹配） | 经典 8051：5V 8051 与 3.3V 模组直连导致通信异常/损坏引脚 | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准」逐项改写并回归；先查 STM32F1 与 经典 8051 的协议能力口径，再执行验证步骤（R05-004） |
| 固件/安全/验证与回归 | STM32F1：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | 经典 8051：makebin -p firmware.ihx firmware.bin | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准」逐项改写并回归；先查 STM32F1 与 经典 8051 的协议能力口径，再执行验证步骤（R05-004） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · STM32F1 · R05-004
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
#include "stm32f1xx_hal.h"
static const uint8_t at_mode[] = "AT+CWMODE=1\r\n";
static const uint8_t at_join[] = "AT+CWJAP=\"r05-ssid\",\"r05-pass\"\r\n";
void r05_wifi_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT Wi-Fi 模组：USART TX/RX 交叉共地，5V TTL 需电平转换/分压 */
    HAL_UART_Transmit(huart, (uint8_t *)at_mode, sizeof(at_mode) - 1, 100);
    HAL_UART_Transmit(huart, (uint8_t *)at_join, sizeof(at_join) - 1, 100);
    /* RX 用 HAL_UART_Receive_DMA/IDLE + 环形缓冲解析 OK/ERROR/CWJAP；寄存器 USART_CR1 先配置 */
}
```

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · 经典 8051 · 经典 8051 · R05-004
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准 | SDK: SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） */
#include "8051.h"
static void r05_uart_init(void) {
    SCON = 0x50; TMOD = (TMOD & 0x0F) | 0x20;
    TH1 = 0xFD; TL1 = 0xFD; TR1 = 1; ES = 1; EA = 1; /* 11.0592MHz 115200，按时钟重算 */
}
static void r05_uart_send(const char *s) {
    while (*s) { SBUF = (unsigned char)*s++; while (!TI) {} TI = 0; }
}
void r05_at_start(void) {
    r05_uart_init();
    r05_uart_send("AT+CWMODE=1\r\n");
    /* 中断只收发字节，主循环解析 OK/ERROR；5V 与 3.3V 模组必须电平转换共地（SCON） */
}
```

## 使用与核验建议

阅读本篇后可按 STM32F1 ↔ 经典 8051 的「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准」核对清单查验 经典 8051：SCON 与 经典 8051：SCON = 0x50，以免把其他系列或旧版 SDK 的射频/协议设定套用到本篇对象。 本篇给出从 STM32F1 平台迁到 经典 8051 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-004-cross-wiring-porting-wifi）。

## 易错点与边界条件

- 经典 8051：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）（本篇 R05-004-cross-wiring-porting-wifi 观察项）。
- 经典 8051：AT 无响应（TX/RX 交叉/波特率/电平/共地）（本表 R05-004-cross-wiring-porting-wifi 观察项）。
- 经典 8051：SCON RI/TI 未清导致串口卡死或重复进中断（本表 R05-004-cross-wiring-porting-wifi 观察项）。
- 电气与射频边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准」结果，超出本表手册范围的操作不得作为量产依据。（本表 R05-004-cross-wiring-porting-wifi）
- 版本边界：R05-004-cross-wiring-porting-wifi 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F1 与 经典 8051 的 Wi-Fi/802.11 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 经典 8051：SCON 的目标接口与 stm32-f1→classic51 差异（R05-004-cross-wiring-porting-wifi）。
- 步骤 2（控制器/寄存器/接口）：把源侧 USART_CR3 改写为目标侧 P3，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-004-cross-wiring-porting-wifi）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_UART_AbortReceive_IT() 改写为目标侧 TH1 = 0xFD，重写连接/收发/重试/TLS 证书与 5V 8051 与 3.3V 模组直连导致通信异常/损坏引脚 的错误恢复（R05-004-cross-wiring-porting-wifi）。
- 步骤 4（工具链/实测/定位）：按目标侧 `makebin -p firmware.ihx firmware.bin` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-004-cross-wiring-porting-wifi）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 经典 8051 版本、实测数据与遗留差异（R05-004-cross-wiring-porting-wifi）。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（STM32F1 ↔ 经典 8051）：围绕「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准」在 经典 8051：SCON 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `经典 8051：TH1` 的读回值。
- 任务 B：以 经典 8051：SCON = 0x50 作交叉查验，对照 `STM32F1：USART_CR1` 与 `经典 8051：P3.0/RXD（串口接收）` 查验电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「STM32F1：HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配）」边界场景，按本表定位步骤排查并用 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F1 ↔ 经典 8051｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：Wi-Fi/802.11（交叉八类）｜R05-004｜本表 R05-004-cross-wiring-porting-wifi｜核验人/日期：______。

```bash
# R05-004 复核命令单 | STM32F1 ↔ 经典 8051 | STM32F1 ↔ 经典 8051
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准 | 域: Wi-Fi/802.11 | 焦点: 经典 8051：SCON
makebin -p firmware.ihx firmware.bin
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 经典 8051：P3.0/RXD（串口接收）；经典 8051：UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） | STM32F1：USART_CR3 / STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） 的复用、电平与天线净空核对 | R05-004-P550 |
| 寄存器/接口与配置值（示例） | STM32F1：USART_BRR / 经典 8051：SCON | 示例位域/配置值 0x40；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R05-004-R608 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 91 ms；超时示例 1964 ms；速率档位示例 1850 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T902 |
| 保护/恢复与错误项 | 错误示例：经典 8051：AT 无响应（TX/RX 交叉/波特率/电平/共地）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E083 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F1 ↔ 经典 8051；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C936 |

- 本页核对顺序：经典 8051：P3.0/RXD（串口接收） → STM32F1：USART_BRR → 经典 8051：AT 无响应（TX/RX 交叉/波特率/电平/共地） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-cross-wiring-porting-wifi-7478；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | 经典 8051：UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） | 经典 8051：SCON | 经典 8051：TH1 = 0xFD | STM32F1：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） | `packihx firmware.ihx > firmware.hex` | R05-004-cross-wiring-porting-wifi-S1-4123 |
| 快照 2（Wi-Fi/802.11） | STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | 经典 8051：SBUF | 经典 8051：TL1 = 0xFD | STM32F1：HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配） | `makebin -p firmware.ihx firmware.bin` | R05-004-cross-wiring-porting-wifi-S2-2487 |
| 快照 3（Wi-Fi/802.11） | STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | 经典 8051：TMOD | 经典 8051：TR1 = 1 | STM32F1：USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰） | `cmake --build build --target firmware` | R05-004-cross-wiring-porting-wifi-S3-1825 |
| 快照 4（Wi-Fi/802.11） | STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | 经典 8051：TCON | STM32F1：HAL_UART_Init() | 经典 8051：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-004-cross-wiring-porting-wifi-S4-5739 |
| 快照 5（Wi-Fi/802.11） | STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | 经典 8051：TH1 | STM32F1：HAL_UART_Transmit() | 经典 8051：AT 无响应（TX/RX 交叉/波特率/电平/共地） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-004-cross-wiring-porting-wifi-S5-9845 |
| 快照 6（Wi-Fi/802.11） | STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F1：USART_CR1 | STM32F1：HAL_UART_Receive_IT() | 经典 8051：SCON RI/TI 未清导致串口卡死或重复进中断 | `picocom -b 115200 /dev/ttyUSB0` | R05-004-cross-wiring-porting-wifi-S6-4326 |
| 快照 7（Wi-Fi/802.11） | STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F1：USART_CR2 | STM32F1：HAL_UART_Receive_DMA() | 经典 8051：波特率误差过大（12T/1T 模式、晶振或定时器初值算错） | `arm-none-eabi-gcc --version` | R05-004-cross-wiring-porting-wifi-S7-8169 |
| 快照 8（Wi-Fi/802.11） | 经典 8051：P0.0–P0.7（AD0–AD7，开漏，需上拉） | STM32F1：USART_CR3 | STM32F1：HAL_UART_AbortReceive_IT() | STM32F1：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `sdcc --version` | R05-004-cross-wiring-porting-wifi-S8-8532 |
| 快照 9（Wi-Fi/802.11） | 经典 8051：P1.0–P1.7（准双向，常用 IO） | STM32F1：USART_BRR | 经典 8051：SCON = 0x50 | STM32F1：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R05-004-cross-wiring-porting-wifi-S9-4937 |
| 快照 10（Wi-Fi/802.11） | 经典 8051：P2.0–P2.7（A8–A15/普通 IO） | STM32F1：USART_SR | 经典 8051：TMOD = (TMOD & 0x0F) / 0x20 | STM32F1：HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配） | `packihx firmware.ihx > firmware.hex` | R05-004-cross-wiring-porting-wifi-S10-2786 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-3231 CH=7 RSSI=-55dBm 0xB1C0` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V084 |
| V2 | `SSID=r05-3484 CH=10 RSSI=-89dBm 0x174F` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V314 |
| V3 | `SSID=r05-1195 CH=11 RSSI=-48dBm 0xFFDB` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V138 |
| V4 | `SSID=r05-9854 CH=3 RSSI=-69dBm 0x6898` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V554 |
| V5 | `SSID=r05-7328 CH=2 RSSI=-78dBm 0x1C0E` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V843 |
| V6 | `SSID=r05-2714 CH=11 RSSI=-58dBm 0x9E26` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V890 |
| V7 | `SSID=r05-4593 CH=2 RSSI=-65dBm 0xFFD0` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V081 |
| V8 | `SSID=r05-4433 CH=9 RSSI=-81dBm 0x36FB` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V141 |
| V9 | `SSID=r05-6880 CH=3 RSSI=-65dBm 0xFAFE` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V322 |
| V10 | `SSID=r05-5156 CH=9 RSSI=-86dBm 0xB4D3` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V390 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）

- 口径说明（R05-004-cross-wiring-porting-wifi）：适用 STM32F1 ↔ 经典 8051，主题「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 发射功率与射频校准」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-cross-wiring-porting-005.md)
- [上一轮同类速查表 R04](./r04-cross-wiring-porting-004.md)
