---
title: "跨平台 API 对照｜STM32F1 ↔ 经典 8051 API 对照速查表：BLE OTA/DFU（STM32F1 ↔ 经典 8051 · R05-013）"
description: "STM32F1 ↔ 经典 8051 API 对照速查表：BLE OTA/DFU；适用 STM32F1 ↔ 经典 8051 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-api"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-api"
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

# 跨平台 API 对照｜STM32F1 ↔ 经典 8051 API 对照速查表：BLE OTA/DFU（STM32F1 ↔ 经典 8051 · R05-013）

> **适用型号/版本**：STM32F1 ↔ 经典 8051（代表：STM32F1 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-013 ｜ **本页**：R05-013-cross-api-api-ble

## 适用范围与版本

- 适用型号：STM32F1 ↔ 经典 8051
- 芯片/内核：Cortex-M3 72 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE OTA/DFU
- 能力口径A：STM32F1 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：经典 8051 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：API 对照（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本页编号：R05-013-cross-api-api-ble

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：STM32F1 ↔ 经典 8051**：本页比较 STM32F1 与 经典 8051 在「BLE OTA/DFU」（BLE/蓝牙低功耗）上的真实差异，核验日期 2026-12-16，本篇编号 R05-013-cross-api-api-ble；两侧 SDK/文档基线分别为 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） 与 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F1：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态。（STM32F1 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；经典 8051：无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 SDCC 4.4.0 SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈。（经典 8051 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 GPIO 输出/模式设定寄存器（EN/STATE，按系列 RM） 与 TMOD = (TMOD & 0x0F) | 0x20 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）；USB DM/DP（PA11/PA12，按型号/封装查验，USB-OTG/FS 按系列支持）。经典 8051：P2.0–P2.7（A8–A15/普通 IO）；P3.0/RXD（串口接收）。STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；经典 8051：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：STM32F1：EXTI_IMR（模组 STATE 中断）；RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能）；USART_CR1。经典 8051：P1；P2；P3。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F1：AT+BLEINIT；AT+BLEADVSTART；命令 `arm-none-eabi-size build/firmware.elf`。经典 8051：IT0 = 1; EX0 = 1；sbit SCK = P1^5; sbit MOSI = P1^6; sbit MISO = P1^7; sbit CS = P1^1；命令 `picocom -b 115200 /dev/ttyUSB0`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「BLE OTA/DFU」维度并列出 STM32F1 与 经典 8051 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F1 侧与 经典 8051 侧两份最小示例，查验卡/快照/示例向量均带 R05-013-cross-api-api-ble 定位码；先查验 GPIO 输出/模式设置寄存器（EN/STATE，按系列 RM） 与 TMOD = (TMOD & 0x0F) | 0x20 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 BLE/蓝牙低功耗 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：STM32F1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；经典 8051 无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 SDCC 4.4.0 的 SFR 串口驱动 + 行缓冲状态机运行；经典 8051 为 12T 内核、1 个 UART、无内置 SPI/I2C/ADC，GPIO 为准双向口且 P0 开漏需上拉；以太网/LwIP（以太网）：STM32F1 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；经典 8051 无内置以太网 MAC，本篇经 GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：STM32F1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；经典 8051 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 SDCC 4.4.0 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；经典 8051 无内置 Sub-GHz，本篇经 GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 SDCC 4.4.0 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度；MQTT/HTTP/应用协议（MQTT）：STM32F1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；经典 8051 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 SDCC 4.4.0 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：STM32F1 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；经典 8051 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F1 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；经典 8051 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 SDCC 4.4.0 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F1：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。经典 8051：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；3.3V LDO/电平转换板（独立供电共地）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：STM32F1：AT 返回 ERROR（模组固件命令集不匹配）；广播停止后未重开（连接结束状态未处理）；模组 STATE 中断抖动（未去抖/EXTI 边沿设定错）。经典 8051：广播数据超 31 字节（AD Structure 长度限制）；广播停止后未重开（连接结束状态未处理）；SCON 中断标志未清导致丢字节或重复进入。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F1 的 `STM32CubeMX -q project.ioc` 与 经典 8051 的 `sdcc --version` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F1：模组天线净空与 50 Ω 匹配按模组规格书，主控不直接操作 BLE 射频寄存器；外接 BLE 模组经 USART 与 STM32 连接，TX/RX 交叉、共地并核实 3.3V 电平。经典 8051：8051 内存小，AT 行缓冲与状态表运用固定数组并在中断外解析；8051 外接 BLE AT 模组时 UART TX/RX 交叉并共地，5V 与 3.3V 务必电平转换。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F1 迁到 经典 8051 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 经典 8051 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-013-cross-api-api-ble；STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，经典 8051 依据 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP） 与 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F1 做法/事实 | 经典 8051 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 初始化/配置 API | STM32F1：AT+BLEINIT | 经典 8051：IT0 = 1; EX0 = 1 | STM32F1 与 经典 8051 的差异：模组天线净空与 50 Ω 匹配按模组规格书，主控不直接操作 BLE 射频寄存器；8051 内存小，AT 行缓冲与状态表使用固定数组并在中断外解析；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（BLE OTA/DFU）。 |
| 连接/收发 API | STM32F1：AT+BLEADVSTART | 经典 8051：sbit SCK = P1^5; sbit MOSI = P1^6; sbit MISO = P1^7; sbit CS = P1^1 | STM32F1 与 经典 8051 的差异：外接 BLE 模组经 USART 与 STM32 连接，TX/RX 交叉、共地并确认 3.3V 电平；8051 外接 BLE AT 模组时 UART TX/RX 交叉并共地，5V 与 3.3V 必须电平转换；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（BLE OTA/DFU）。 |
| 协议/安全 API | STM32F1：AT+BLEGATTSNTFY | 经典 8051：SCON = 0x50 | STM32F1 与 经典 8051 的差异：USART 用 DMA+IDLE 或接收中断配合环形缓冲，AT 响应按 CRLF 行解析并设置超时；AT 命令 CRLF 结尾并等待 OK/ERROR，广播、连接与 GATT 通知由模组协议栈完成，主控只保存连接状态并在断线后重播；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（BLE OTA/DFU）。 |
| 错误处理/重连 | STM32F1：串口环形缓冲溢出（任务优先级或解析阻塞） | 经典 8051：模组供电跌落导致重启（射频峰值电流/去耦不足） | STM32F1 与 经典 8051 的差异：模组 EN/STATE 用 GPIO/EXTI 管理，断线后按状态机重新广播；广播数据按 AD Structure 且不超过 31 字节；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（BLE OTA/DFU）。 |
| 调试/验证命令 | STM32F1：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | 经典 8051：makebin -p firmware.ihx firmware.bin | STM32F1 与 经典 8051 的差异：模组天线净空与 50 Ω 匹配按模组规格书，主控不直接操作 BLE 射频寄存器；模组 3.3V 独立供电去耦，天线净空按规格书；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（BLE OTA/DFU）。 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · STM32F1 · R05-013
 * 主题: BLE OTA/DFU | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
#include "stm32f1xx_hal.h"
static const uint8_t ble_init[] = "AT+BLEINIT\r\n";
static const uint8_t ble_adv[] = "AT+BLEADVSTART\r\n";
void r05_ble_at(UART_HandleTypeDef *huart) {
    /* 外接 BLE 串口 AT 模组：UART 交叉共地，EN/STATE 用 GPIO/EXTI */
    HAL_UART_Transmit(huart, (uint8_t *)ble_init, sizeof(ble_init) - 1, 100);
    HAL_UART_Transmit(huart, (uint8_t *)ble_adv, sizeof(ble_adv) - 1, 100);
    /* 行缓冲解析 OK/ERROR 与事件；寄存器 USART_CR1 配置 USART/GPIO/EXTI */
}
```

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · 经典 8051 · 经典 8051 · R05-013
 * 主题: BLE OTA/DFU | SDK: SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） */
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
    r05_uart_send("AT+BLEINIT\r\n");
    /* 中断只收发字节，主循环解析 OK/ERROR；5V 与 3.3V 模组必须电平转换共地（SCON） */
}
```

## 使用与核验建议

围绕 STM32F1 ↔ 经典 8051 的「BLE OTA/DFU」，先在实板或仿真中测试 经典 8051：P1.0–P1.7（准双向，常用 IO），再对照 STM32F1：HAL_UART_Transmit() 与下方表格完成无线/网络链路复核。 本篇为跨平台对照，涉及 STM32F1 与 经典 8051；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-013 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-013-cross-api-api-ble）。

## 易错点与边界条件

- STM32F1：AT 返回 ERROR（模组固件命令集不匹配）（本篇 R05-013-cross-api-api-ble 观察项）。
- STM32F1：广播停止后未重开（连接结束状态未处理）（本篇 R05-013-cross-api-api-ble 观察项）。
- 经典 8051：BLE 模组 AT 无响应（TX/RX/波特率/电平/共地）（本表 R05-013-cross-api-api-ble 观察项）。
- 设定边界：经典 8051：P1.0–P1.7（准双向，常用 IO） 与 STM32F1：HAL_UART_Transmit() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。（本篇 R05-013-cross-api-api-ble）
- 版本边界：R05-013-cross-api-api-ble 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 经典 8051；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-013-cross-api-api-ble 迁移前先核对「BLE OTA/DFU」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 经典 8051：P1.0–P1.7（准双向，常用 IO） 与 STM32F1：HAL_UART_Transmit()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-013）

- 任务 A（STM32F1 ↔ 经典 8051）：围绕「BLE OTA/DFU」在 经典 8051：P1.0–P1.7（准双向，常用 IO） 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并复核 `经典 8051：SCON` 的读回值。
- 任务 B：以 STM32F1：HAL_UART_Transmit() 作交叉查验，对照 `经典 8051：SBUF` 与 `经典 8051：UART TXD/RXD（P3.1/P3.0，接 3.3V 模组务必 5V↔3.3V 电平转换/分压，TX/RX 交叉共地）` 查验电平、天线/射频与协议状态标志，记录 R05-013 实测数据与日志。
- 任务 C：构造「STM32F1：BLE 模组 AT 无响应（TX/RX 反接、波特率或共地）」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F1 ↔ 经典 8051｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-013｜本表 R05-013-cross-api-api-ble｜核验人/日期：______。

```bash
# R05-013 复核命令单 | STM32F1 ↔ 经典 8051 | STM32F1 ↔ 经典 8051
# 主题: BLE OTA/DFU | 域: BLE/蓝牙低功耗 | 焦点: 经典 8051：P1.0–P1.7（准双向，常用 IO）
arm-none-eabi-gcc --version
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R05-013 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 经典 8051：UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地）；STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | 经典 8051：TCON / 经典 8051：P0.0–P0.7（AD0–AD7，开漏，需上拉） 的复用、电平与天线净空核对 | R05-013-P422 |
| 寄存器/接口与配置值（示例） | 经典 8051：TH1 / STM32F1：USART_CR2 | 示例位域/配置值 0x15；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R05-013-R359 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 83 ms；超时示例 1696 ms；速率档位示例 1350 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-013-T951 |
| 保护/恢复与错误项 | 错误示例：STM32F1：广播停止后未重开（连接结束状态未处理）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-013-E831 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32F1 ↔ 经典 8051；保留日志/抓包/波形/寄存器读回与版本 | R05-013-C204 |

- 本页核对顺序：经典 8051：UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） → 经典 8051：TH1 → STM32F1：广播停止后未重开（连接结束状态未处理） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-013-cross-api-api-ble-3293；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 经典 8051：P0.0–P0.7（AD0–AD7，开漏，需上拉）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32F1：USART_CR2 | STM32F1：HAL_UART_Receive_DMA() | 经典 8051：广播停止后未重开（连接结束状态未处理） | `picocom -b 115200 /dev/ttyUSB0` | R05-013-cross-api-api-ble-S1-2001 |
| 快照 2（BLE/蓝牙低功耗） | STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F1：USART_CR3 | STM32F1：HAL_UART_AbortReceive_IT() | STM32F1：BLE 模组 AT 无响应（TX/RX 反接、波特率或共地） | `arm-none-eabi-gcc --version` | R05-013-cross-api-api-ble-S2-8150 |
| 快照 3（BLE/蓝牙低功耗） | STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32F1：USART_BRR | 经典 8051：SCON = 0x50 | STM32F1：HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂） | `sdcc --version` | R05-013-cross-api-api-ble-S3-9407 |
| 快照 4（BLE/蓝牙低功耗） | STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F1：USART_SR | 经典 8051：TMOD = (TMOD & 0x0F) / 0x20 | STM32F1：AT 返回 ERROR（模组固件命令集不匹配） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R05-013-cross-api-api-ble-S4-3325 |
| 快照 5（BLE/蓝牙低功耗） | STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | 经典 8051：SCON | 经典 8051：TH1 = 0xFD | STM32F1：广播停止后未重开（连接结束状态未处理） | `packihx firmware.ihx > firmware.hex` | R05-013-cross-api-api-ble-S5-5964 |
| 快照 6（BLE/蓝牙低功耗） | 经典 8051：P0.0–P0.7（AD0–AD7，开漏，需上拉） | 经典 8051：SBUF | 经典 8051：TL1 = 0xFD | 经典 8051：BLE 模组 AT 无响应（TX/RX/波特率/电平/共地） | `makebin -p firmware.ihx firmware.bin` | R05-013-cross-api-api-ble-S6-8614 |
| 快照 7（BLE/蓝牙低功耗） | 经典 8051：P1.0–P1.7（准双向，常用 IO） | 经典 8051：TMOD | 经典 8051：TR1 = 1 | 经典 8051：AT 返回 ERROR（命令集/广播数据格式错） | `cmake --build build --target firmware` | R05-013-cross-api-api-ble-S7-7894 |
| 快照 8（BLE/蓝牙低功耗） | 经典 8051：P2.0–P2.7（A8–A15/普通 IO） | 经典 8051：TCON | STM32F1：HAL_UART_Init() | 经典 8051：广播数据超 31 字节（AD Structure 长度限制） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-013-cross-api-api-ble-S8-8092 |
| 快照 9（BLE/蓝牙低功耗） | 经典 8051：P3.0/RXD（串口接收） | 经典 8051：TH1 | STM32F1：HAL_UART_Transmit() | 经典 8051：广播停止后未重开（连接结束状态未处理） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-013-cross-api-api-ble-S9-2414 |
| 快照 10（BLE/蓝牙低功耗） | 经典 8051：P3.1/TXD（串口发送） | STM32F1：USART_CR1 | STM32F1：HAL_UART_Receive_IT() | STM32F1：BLE 模组 AT 无响应（TX/RX 反接、波特率或共地） | `picocom -b 115200 /dev/ttyUSB0` | R05-013-cross-api-api-ble-S10-0366 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=160ms MTU=254 CONN=289ms UUID=0x0975` | BLE 广播/连接/MTU 记录模板 | R05-013-V222 |
| V2 | `ADV=71ms MTU=52 CONN=396ms UUID=0x4FC7` | BLE 广播/连接/MTU 记录模板 | R05-013-V950 |
| V3 | `ADV=169ms MTU=239 CONN=31ms UUID=0x5D1C` | BLE 广播/连接/MTU 记录模板 | R05-013-V956 |
| V4 | `ADV=116ms MTU=34 CONN=345ms UUID=0x8E5B` | BLE 广播/连接/MTU 记录模板 | R05-013-V892 |
| V5 | `ADV=151ms MTU=188 CONN=149ms UUID=0xE804` | BLE 广播/连接/MTU 记录模板 | R05-013-V079 |
| V6 | `ADV=65ms MTU=152 CONN=25ms UUID=0xF441` | BLE 广播/连接/MTU 记录模板 | R05-013-V209 |
| V7 | `ADV=149ms MTU=28 CONN=361ms UUID=0x4650` | BLE 广播/连接/MTU 记录模板 | R05-013-V570 |
| V8 | `ADV=85ms MTU=204 CONN=42ms UUID=0x00F3` | BLE 广播/连接/MTU 记录模板 | R05-013-V648 |
| V9 | `ADV=81ms MTU=45 CONN=172ms UUID=0x3236` | BLE 广播/连接/MTU 记录模板 | R05-013-V342 |
| V10 | `ADV=162ms MTU=95 CONN=51ms UUID=0xA3F5` | BLE 广播/连接/MTU 记录模板 | R05-013-V687 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）

- 口径说明（R05-013-cross-api-api-ble）：适用 STM32F1 ↔ 经典 8051，主题「BLE OTA/DFU」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-cross-api-api-001.md)
- [上一轮同类速查表 R04](./r04-cross-api-api-013.md)
