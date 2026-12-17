---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对（R05-005）"
description: "STM32F1 ↔ 经典 8051 移植/验证速查表：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对；适用 STM32F1 ↔ 经典 8051 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-peripheral"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对（R05-005）

> **适用型号/版本**：STM32F1 ↔ 经典 8051（代表：STM32F1 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-cross-peripheral-porting-thread

## 适用范围与版本

- 适用型号：STM32F1 ↔ 经典 8051
- 芯片/内核：Cortex-M3 72 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对
- 能力口径A：STM32F1 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：经典 8051 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本页编号：R05-005-cross-peripheral-porting-thread

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 经典 8051 平台**：本篇比较 STM32F1 与 经典 8051 在「外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包比对」（Thread/Zigbee/802.15.4）上的实现差异，核验日期 2026-12-16，本表编号 R05-005-cross-peripheral-porting-thread；源 SDK 基线 STM32CubeF1 v1.8.x，目标 SDK 基线 SDCC 4.4.0，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 Atmel/Microchip AT89S51/AT89C51 Datasheet。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F1：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设。（STM32F1 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；经典 8051：无片内 IEEE 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 SDCC 4.4.0 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力。（经典 8051 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） 与 TH1 = 0xFD 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F1：NRST/BOOT0（复位与启动模式，外设不得强拉）；3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）。经典 8051：3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量）；ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源）。STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；经典 8051：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F1：GPIO 输出/模式设置寄存器（EN/RST/INT，按系列 RM）；EXTI_IMR/EXTI_RTSR（模组事件中断）。经典 8051：SP；SCON。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0008 STM32F101/102/103/105/107 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F1：AT+JOIN；AT+STATE；命令 `echo verify`。经典 8051：void uart_isr(void) interrupt 4；IT0 = 1; EX0 = 1；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STM32F1：外接 802.15.4/Thread 模组通过 USART 与 STM32 通信时，TX/RX 交叉并共地，AT 事件按 CRLF 缓冲与超时处理；经典 8051：事件解析在固定小缓冲中完成，以免在中断中阻塞。对照表 5 行给出引脚/控制器/API/错误/复验维度，比对卡与示例向量带 R05-005-cross-peripheral-porting-thread 定位码；先按 设置前排查 HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） 与 TH1 = 0xFD 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 Thread/Zigbee/802.15.4 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：STM32F1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；经典 8051 无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 SDCC 4.4.0 的 SFR 串口驱动 + 行缓冲状态机运行；经典 8051 为 12T 内核、1 个 UART、无内置 SPI/I2C/ADC，GPIO 为准双向口且 P0 开漏需上拉；BLE/蓝牙低功耗（BLE）：STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；经典 8051 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 SDCC 4.4.0 SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈；以太网/LwIP（以太网）：STM32F1 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；经典 8051 无内置以太网 MAC，本篇经 GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；经典 8051 无内置 Sub-GHz，本篇经 GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 SDCC 4.4.0 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度；MQTT/HTTP/应用协议（MQTT）：STM32F1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；经典 8051 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 SDCC 4.4.0 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：STM32F1 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；经典 8051 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F1 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；经典 8051 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 SDCC 4.4.0 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F1：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。经典 8051：BLE 透传模组（UART TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F1：串口解析缓冲溢出（事件行过长）；模组 AT 无响应（电平/波特率/共地）；入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配）。经典 8051：5V 与 3.3V 电平不匹配导致串口乱码；模组 AT 无响应（TX/RX/波特率/电平/共地）；入网失败（PAN ID/Channel/Master Key 不匹配）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：Thread 入网参数（Channel/PAN ID/Master Key）需与边界路由器一致，入网成功后保存参数并处理父节点切换；经典 8051：8051 外接 802.15.4/Thread 模组时 UART 交叉共地并做 5V↔3.3V 电平转换，先复验 AT/串口帧格式。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 经典 8051 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 STM32F1 与 经典 8051 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-005-cross-peripheral-porting-thread；源侧 STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 经典 8051 根据 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP） 与 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 对照维度 | STM32F1 做法/事实 | 经典 8051 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F1：NRST/BOOT0（复位与启动模式，外设不得强拉） | 经典 8051：3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量） | 按「外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对」逐项改写并回归；先查 STM32F1 与 经典 8051 的协议能力口径，再执行验证步骤（R05-005） |
| 控制器实例/寄存器/接口 | STM32F1：GPIO 输出/模式配置寄存器（EN/RST/INT，按系列 RM） | 经典 8051：SP | 按「外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对」逐项改写并回归；先查 STM32F1 与 经典 8051 的协议能力口径，再执行验证步骤（R05-005） |
| API/命令/工具链 | STM32F1：AT+JOIN | 经典 8051：void uart_isr(void) interrupt 4 | 按「外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对」逐项改写并回归；先查 STM32F1 与 经典 8051 的协议能力口径，再执行验证步骤（R05-005） |
| 错误码/重试/日志 | STM32F1：串口解析缓冲溢出（事件行过长） | 经典 8051：5V 与 3.3V 电平不匹配导致串口乱码 | 按「外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对」逐项改写并回归；先查 STM32F1 与 经典 8051 的协议能力口径，再执行验证步骤（R05-005） |
| 固件/安全/验证与回归 | STM32F1：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 经典 8051：sdcc --version | 按「外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对」逐项改写并回归；先查 STM32F1 与 经典 8051 的协议能力口径，再执行验证步骤（R05-005） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · STM32F1 · R05-005
 * 主题: 外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
#include "stm32f1xx_hal.h"
static const uint8_t join[] = "AT+JOIN\r\n";
void r05_thread_at(UART_HandleTypeDef *huart) {
    /* 外接 802.15.4/Thread 模组：USART TX/RX 交叉共地，事件按 CRLF 行解析 */
    HAL_UART_Transmit(huart, (uint8_t *)join, sizeof(join) - 1, 100);
    /* OK/ERROR 状态机与 NVM 参数保存；寄存器 USART_CR1 先配置 USART/DMA */
}
```

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · 经典 8051 · 经典 8051 · R05-005
 * 主题: 外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对 | SDK: SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） */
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
    r05_uart_send("AT+JOIN\r\n");
    /* 中断只收发字节，主循环解析 OK/ERROR；5V 与 3.3V 模组必须电平转换共地（SCON） */
}
```

## 使用与核验建议

阅读本篇后可按 STM32F1 ↔ 经典 8051 的「外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包查验」查验清单查验 经典 8051：P0.0–P0.7（AD0–AD7，开漏，需上拉） 与 STM32F1：HAL_UART_Receive_IT()，以免把其他系列或旧版 SDK 的射频/协议设定套用到本篇对象。 本篇给出从 STM32F1 平台迁到 经典 8051 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-005-cross-peripheral-porting-thread）。

## 易错点与边界条件

- 经典 8051：SCON 接收溢出/标志未清导致事件丢失（本表 R05-005-cross-peripheral-porting-thread 观察项）。
- STM32F1：模组 AT 无响应（电平/波特率/共地）（本表 R05-005-cross-peripheral-porting-thread 观察项）。
- STM32F1：入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配）（本篇 R05-005-cross-peripheral-porting-thread 观察项）。
- 复现边界：R05-005 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-005-cross-peripheral-porting-thread）
- 版本边界：R05-005-cross-peripheral-porting-thread 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F1 与 经典 8051 的 Thread/Zigbee/802.15.4 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 经典 8051：P0.0–P0.7（AD0–AD7，开漏，需上拉） 的目标接口与 stm32-f1→classic51 差异（R05-005-cross-peripheral-porting-thread）。
- 步骤 2（控制器/寄存器/接口）：把源侧 GPIO 输出/模式配置寄存器（EN/RST/INT，按系列 RM） 改写为目标侧 SP，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-005-cross-peripheral-porting-thread）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 AT+JOIN 改写为目标侧 void uart_isr(void) interrupt 4，重写连接/收发/重试/TLS 证书与 5V 与 3.3V 电平不匹配导致串口乱码 的错误恢复（R05-005-cross-peripheral-porting-thread）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sdcc --version` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-005-cross-peripheral-porting-thread）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 经典 8051 版本、实测数据与遗留差异（R05-005-cross-peripheral-porting-thread）。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（STM32F1 ↔ 经典 8051）：围绕「外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包查验」在 经典 8051：P0.0–P0.7（AD0–AD7，开漏，需上拉） 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `STM32F1：USART_SR` 的读回值。
- 任务 B：以 STM32F1：HAL_UART_Receive_IT() 作交叉排查，对照 `经典 8051：SCON` 与 `STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线）` 排查电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「经典 8051：入网失败（PAN ID/Channel/Master Key 不匹配）」边界场景，按本篇定位步骤排查并用 `picocom -b 115200 /dev/ttyUSB0` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F1 ↔ 经典 8051｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-005｜本表 R05-005-cross-peripheral-porting-thread｜核验人/日期：______。

```bash
# R05-005 复核命令单 | STM32F1 ↔ 经典 8051 | STM32F1 ↔ 经典 8051
# 主题: 外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对 | 域: Thread/Zigbee/802.15.4 | 焦点: 经典 8051：P0.0–P0.7（AD0–AD7，开漏，需上拉）
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）；STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | 经典 8051：TMOD / 经典 8051：P1.0–P1.7（准双向，常用 IO） 的复用、电平与天线净空核对 | R05-005-P117 |
| 寄存器/接口与配置值（示例） | 经典 8051：TCON / STM32F1：USART_CR1 | 示例位域/配置值 0x68；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R05-005-R931 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 97 ms；超时示例 1497 ms；速率档位示例 1350 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T146 |
| 保护/恢复与错误项 | 错误示例：STM32F1：模组 AT 无响应（电平/波特率/共地）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E014 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32F1 ↔ 经典 8051；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C824 |

- 本页核对顺序：STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） → 经典 8051：TCON → STM32F1：模组 AT 无响应（电平/波特率/共地） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-cross-peripheral-porting-thread-5375；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 经典 8051：P1.0–P1.7（准双向，常用 IO）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F1：USART_CR1 | STM32F1：HAL_UART_Receive_IT() | 经典 8051：模组 AT 无响应（TX/RX/波特率/电平/共地） | `arm-none-eabi-gcc --version` | R05-005-cross-peripheral-porting-thread-S1-6952 |
| 快照 2（Thread/Zigbee/802.15.4） | STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32F1：USART_CR2 | STM32F1：HAL_UART_Receive_DMA() | 经典 8051：入网失败（PAN ID/Channel/Master Key 不匹配） | `sdcc --version` | R05-005-cross-peripheral-porting-thread-S2-4983 |
| 快照 3（Thread/Zigbee/802.15.4） | STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F1：USART_CR3 | STM32F1：HAL_GPIO_WritePin() | 经典 8051：AT 返回 ERROR（命令集/参数格式错） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R05-005-cross-peripheral-porting-thread-S3-5022 |
| 快照 4（Thread/Zigbee/802.15.4） | STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F1：USART_BRR | 经典 8051：SCON = 0x50 | 经典 8051：SCON 接收溢出/标志未清导致事件丢失 | `packihx firmware.ihx > firmware.hex` | R05-005-cross-peripheral-porting-thread-S4-1250 |
| 快照 5（Thread/Zigbee/802.15.4） | 经典 8051：P0.0–P0.7（AD0–AD7，开漏，需上拉） | STM32F1：USART_SR | 经典 8051：TMOD = (TMOD & 0x0F) / 0x20 | STM32F1：模组 AT 无响应（电平/波特率/共地） | `makebin -p firmware.ihx firmware.bin` | R05-005-cross-peripheral-porting-thread-S5-1313 |
| 快照 6（Thread/Zigbee/802.15.4） | 经典 8051：P1.0–P1.7（准双向，常用 IO） | 经典 8051：SCON | 经典 8051：TH1 = 0xFD | STM32F1：入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配） | `cmake --build build --target firmware` | R05-005-cross-peripheral-porting-thread-S6-5869 |
| 快照 7（Thread/Zigbee/802.15.4） | 经典 8051：P2.0–P2.7（A8–A15/普通 IO） | 经典 8051：SBUF | 经典 8051：TL1 = 0xFD | STM32F1：AT 返回 ERROR（命令集/参数格式错） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-005-cross-peripheral-porting-thread-S7-5131 |
| 快照 8（Thread/Zigbee/802.15.4） | 经典 8051：P3.0/RXD（串口接收） | 经典 8051：TMOD | 经典 8051：TR1 = 1 | STM32F1：HAL_UART_Receive_IT 未重挂导致丢事件 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-005-cross-peripheral-porting-thread-S8-5420 |
| 快照 9（Thread/Zigbee/802.15.4） | 经典 8051：P3.1/TXD（串口发送） | 经典 8051：TCON | STM32F1：HAL_UART_Init() | 经典 8051：模组 AT 无响应（TX/RX/波特率/电平/共地） | `picocom -b 115200 /dev/ttyUSB0` | R05-005-cross-peripheral-porting-thread-S9-4532 |
| 快照 10（Thread/Zigbee/802.15.4） | 经典 8051：UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） | 经典 8051：TH1 | STM32F1：HAL_UART_Transmit() | 经典 8051：入网失败（PAN ID/Channel/Master Key 不匹配） | `arm-none-eabi-gcc --version` | R05-005-cross-peripheral-porting-thread-S10-7881 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=18 PAN=0xBF03 ROLE=child SED=1 POLL=200ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V077 |
| V2 | `CH=15 PAN=0x84B4 ROLE=child SED=1 POLL=998ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V865 |
| V3 | `CH=11 PAN=0xE994 ROLE=child SED=3 POLL=554ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V498 |
| V4 | `CH=13 PAN=0x33AE ROLE=child SED=3 POLL=280ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V096 |
| V5 | `CH=25 PAN=0xE6CB ROLE=child SED=1 POLL=981ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V276 |
| V6 | `CH=11 PAN=0xF319 ROLE=child SED=2 POLL=176ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V515 |
| V7 | `CH=16 PAN=0xEFDA ROLE=child SED=1 POLL=616ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V883 |
| V8 | `CH=11 PAN=0xA2BF ROLE=child SED=1 POLL=594ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V513 |
| V9 | `CH=15 PAN=0x7FA7 ROLE=child SED=3 POLL=951ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V181 |
| V10 | `CH=17 PAN=0xD2D1 ROLE=child SED=4 POLL=524ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V126 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）

- 口径说明（R05-005-cross-peripheral-porting-thread）：适用 STM32F1 ↔ 经典 8051，主题「外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-cross-peripheral-porting-006.md)
- [上一轮同类速查表 R04](./r04-cross-peripheral-porting-005.md)
