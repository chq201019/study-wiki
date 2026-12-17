---
title: "跨平台引脚复用与电气｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——外接以太网控制器（SPI W5500）：PoE 供电与隔离（R05-005）"
description: "STM32F1 ↔ 经典 8051 移植/验证速查表：外接以太网控制器（SPI W5500）：PoE 供电与隔离；适用 STM32F1 ↔ 经典 8051 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-pin"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-pin"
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

# 跨平台引脚复用与电气｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——外接以太网控制器（SPI W5500）：PoE 供电与隔离（R05-005）

> **适用型号/版本**：STM32F1 ↔ 经典 8051（代表：STM32F1 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-cross-pin-porting-ethernet

## 适用范围与版本

- 适用型号：STM32F1 ↔ 经典 8051
- 芯片/内核：Cortex-M3 72 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：PoE 供电与隔离
- 能力口径A：STM32F1 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：经典 8051 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本页编号：R05-005-cross-pin-porting-ethernet

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 经典 8051 平台**：本篇比较 STM32F1 与 经典 8051 在「外接以太网控制器（SPI W5500）：PoE 供电与隔离」（以太网/LwIP）上的实现差异，核验日期 2026-12-16，本表编号 R05-005-cross-pin-porting-ethernet；源 SDK 基线 STM32CubeF1 v1.8.x，目标 SDK 基线 SDCC 4.4.0，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 Atmel/Microchip AT89S51/AT89C51 Datasheet。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F1：经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO。（STM32F1 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；经典 8051：无内置以太网 MAC，本篇经 GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换。（经典 8051 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 PC13（LED/侵入检测，驱动弱） 与 Socket 打开失败（Sn_CR 未清/端口被占用） 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F1：HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）；NRST/BOOT0（复位与启动模式，外设不得强拉）。经典 8051：SPI SCK/MOSI/MISO/CS（本型号无硬件 SPI，采用 GPIO 软件 SPI，按具体引脚分配并控制时序）；I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C）。STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F1：SPI_SR；SPI_DR。经典 8051：IP；P0。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0008 STM32F101/102/103/105/107 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F1：HAL_Delay()；HAL_GetTick()；命令 `echo verify`。经典 8051：SBUF = c; while (!TI); TI = 0；void uart_isr(void) interrupt 4；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32F1：若用 LwIP 接入需实现 W5500 驱动与 netif 并在收包中断中及时排空 RX 缓冲；经典 8051：8051 内存有限，按小缓冲分块收发并限制并且打开的 Socket 数，调试先查版本寄存器回读与链路状态。对照表 5 行给出引脚/控制器/API/错误/测试维度，比对卡与示例向量带 R05-005-cross-pin-porting-ethernet 定位码；先按 实板测试重点 PC13（LED/侵入检测，驱动弱） 与 Socket 打开失败（Sn_CR 未清/端口被占用） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 以太网/LwIP 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：STM32F1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；经典 8051 无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 SDCC 4.4.0 的 SFR 串口驱动 + 行缓冲状态机运行；经典 8051 为 12T 内核、1 个 UART、无内置 SPI/I2C/ADC，GPIO 为准双向口且 P0 开漏需上拉；BLE/蓝牙低功耗（BLE）：STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；经典 8051 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 SDCC 4.4.0 SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈；Thread/Zigbee/802.15.4（Thread）：STM32F1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；经典 8051 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 SDCC 4.4.0 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；经典 8051 无内置 Sub-GHz，本篇经 GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 SDCC 4.4.0 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度；MQTT/HTTP/应用协议（MQTT）：STM32F1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；经典 8051 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 SDCC 4.4.0 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：STM32F1 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；经典 8051 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F1 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；经典 8051 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 SDCC 4.4.0 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F1：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。经典 8051：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；BLE 透传模组（UART TX/RX + EN）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F1：Socket 打开失败（Sn_CR 未清或端口被占用）；Sn_IR 中断未清导致反复进 EXTI 回调；TCP 连接超时（ARP 失败/对端未监听/路由错）。经典 8051：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/电平/供电错）；SPI 时序不满足（软件 SPI 延时不足/CS 未拉低）；W5500 复位未完成或 PHY Link Down（网线/变压器）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：W5500 运用 SPI 模式 0、先以 10–20 MHz 测试通信再提高，CS 在事务全程拉低并满足建立/保持时间，INT 接 EXTI 下降沿且清 Sn_IR；经典 8051：8051 外接 W5500 时 SPI 模式 0，先低时钟读版本寄存器校验通信，CS 独立 GPIO 且事务全程拉低、SCK/MOSI 经电平转换到 3.3V。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 经典 8051 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32F1 与 经典 8051 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-005-cross-pin-porting-ethernet；源侧 STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 经典 8051 根据 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP） 与 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 对照维度 | STM32F1 做法/事实 | 经典 8051 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F1：HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | 经典 8051：SPI SCK/MOSI/MISO/CS（本型号无硬件 SPI，使用 GPIO 软件 SPI，按具体引脚分配并控制时序） | 按「外接以太网控制器（SPI W5500）：PoE 供电与隔离」逐项改写并回归；先查 STM32F1 与 经典 8051 的协议能力口径，再执行验证步骤（R05-005） |
| 控制器实例/寄存器/接口 | STM32F1：SPI_SR | 经典 8051：IP | 按「外接以太网控制器（SPI W5500）：PoE 供电与隔离」逐项改写并回归；先查 STM32F1 与 经典 8051 的协议能力口径，再执行验证步骤（R05-005） |
| API/命令/工具链 | STM32F1：HAL_Delay() | 经典 8051：SBUF = c; while (!TI); TI = 0 | 按「外接以太网控制器（SPI W5500）：PoE 供电与隔离」逐项改写并回归；先查 STM32F1 与 经典 8051 的协议能力口径，再执行验证步骤（R05-005） |
| 错误码/重试/日志 | STM32F1：Socket 打开失败（Sn_CR 未清或端口被占用） | 经典 8051：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/电平/供电错） | 按「外接以太网控制器（SPI W5500）：PoE 供电与隔离」逐项改写并回归；先查 STM32F1 与 经典 8051 的协议能力口径，再执行验证步骤（R05-005） |
| 固件/安全/验证与回归 | STM32F1：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | 经典 8051：picocom -b 115200 /dev/ttyUSB0 | 按「外接以太网控制器（SPI W5500）：PoE 供电与隔离」逐项改写并回归；先查 STM32F1 与 经典 8051 的协议能力口径，再执行验证步骤（R05-005） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · STM32F1 · R05-005
 * 主题: 外接以太网控制器（SPI W5500）：PoE 供电与隔离 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
#include "stm32f1xx_hal.h"
static uint8_t tx[8] = {0x01, 0x02, 0x03, 0x04, 0x00, 0x00, 0x00, 0x00};
void r05_w5500_spi(SPI_HandleTypeDef *hspi) {
    /* 外接 W5500：SPI 模式 0，CS 独立 GPIO 并在事务全程拉低；先读版本寄存器 */
    HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
    HAL_SPI_Transmit(hspi, tx, sizeof(tx), 100);
    HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
    /* INT 接 EXTI 并清 Sn_IR；SPI 回读为 0x00/0xFF 先查 MISO/CS/电平/供电（SPI_CR1） */
}
```

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · 经典 8051 · 经典 8051 · R05-005
 * 主题: 外接以太网控制器（SPI W5500）：PoE 供电与隔离 | SDK: SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） */
#include "8051.h"
__sbit __at(0x91) CS = P1^1;
__sbit __at(0x95) SCK = P1^5;
__sbit __at(0x96) MOSI = P1^6;
__sbit __at(0x97) MISO = P1^7;
static void r05_spi_send(unsigned char v) {
    for (unsigned char i = 0; i < 8; i++) { MOSI = (v & 0x80) ? 1 : 0; SCK = 1; v <<= 1; SCK = 0; }
}
void r05_w5500_probe(void) {
    CS = 0; r05_spi_send(0x00); r05_spi_send(0x00); r05_spi_send(0x00); CS = 1;
    /* 软件 SPI 控制时序延时；5V I/O 与 3.3V W5500 必须电平转换；见 SCON */
}
```

## 使用与核验建议

处理 STM32F1 ↔ 经典 8051（STM32F1 ↔ 经典 8051）的「外接以太网控制器（SPI W5500）：PoE 供电与隔离」时，把 STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 作为入口、STM32F1：Socket 打开失败（Sn_CR 未清或端口被占用） 作为交叉核对项，按对照表与代码片段做最小联调。 本篇给出从 STM32F1 平台迁到 经典 8051 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-005-cross-pin-porting-ethernet）。

## 易错点与边界条件

- STM32F1：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）（本篇 R05-005-cross-pin-porting-ethernet 观察项）。
- STM32F1：HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清）（本篇 R05-005-cross-pin-porting-ethernet 观察项）。
- STM32F1：PHY Link Down（网线/变压器/W5500 复位未完成）（本篇 R05-005-cross-pin-porting-ethernet 观察项）。
- 电气与射频边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；经典 8051：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接以太网控制器（SPI W5500）：PoE 供电与隔离」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-005-cross-pin-porting-ethernet）
- 版本边界：R05-005-cross-pin-porting-ethernet 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F1 与 经典 8051 的 以太网/LwIP 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 的目标接口与 stm32-f1→classic51 差异（R05-005-cross-pin-porting-ethernet）。
- 步骤 2（控制器/寄存器/接口）：把源侧 SPI_SR 改写为目标侧 IP，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-005-cross-pin-porting-ethernet）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_Delay() 改写为目标侧 SBUF = c; while (!TI); TI = 0，重写连接/收发/重试/TLS 证书与 W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/电平/供电错） 的错误恢复（R05-005-cross-pin-porting-ethernet）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picocom -b 115200 /dev/ttyUSB0` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-005-cross-pin-porting-ethernet）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 经典 8051 版本、实测数据与遗留差异（R05-005-cross-pin-porting-ethernet）。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（STM32F1 ↔ 经典 8051）：围绕「外接以太网控制器（SPI W5500）：PoE 供电与隔离」在 STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 上搭建最小测试，记录 `picocom -b 115200 /dev/ttyUSB0` 的输出，并查验 `STM32F1：SPI_DR` 的读回值。
- 任务 B：以 STM32F1：Socket 打开失败（Sn_CR 未清或端口被占用） 作交叉查验，对照 `STM32F1：GPIO 输出/模式设定寄存器（CS/RST/INT，按系列 RM）` 与 `STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）` 查验电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「经典 8051：W5500 复位未完成或 PHY Link Down（网线/变压器）」边界场景，按本篇定位步骤排查并用 `sdcc --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F1 ↔ 经典 8051｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：以太网/LwIP（交叉八类）｜R05-005｜本篇 R05-005-cross-pin-porting-ethernet｜核验人/日期：______。

```bash
# R05-005 复核命令单 | STM32F1 ↔ 经典 8051 | STM32F1 ↔ 经典 8051
# 主题: 外接以太网控制器（SPI W5500）：PoE 供电与隔离 | 域: 以太网/LwIP | 焦点: STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）；经典 8051：P1.0–P1.7（准双向，常用 IO） | 经典 8051：SBUF / STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） 的复用、电平与天线净空核对 | R05-005-P802 |
| 寄存器/接口与配置值（示例） | 经典 8051：TMOD / 经典 8051：TH1 | 示例位域/配置值 0x38；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R05-005-R969 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 76 ms；超时示例 877 ms；速率档位示例 1050 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T708 |
| 保护/恢复与错误项 | 错误示例：STM32F1：HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E113 |
| 复核命令与证据 | `picocom -b 115200 /dev/ttyUSB0` | STM32F1 ↔ 经典 8051；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C163 |

- 本页核对顺序：STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） → 经典 8051：TMOD → STM32F1：HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清） → `picocom -b 115200 /dev/ttyUSB0`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-cross-pin-porting-ethernet-6737；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | 经典 8051：P1.0–P1.7（准双向，常用 IO） | 经典 8051：TH1 | STM32F1：HAL_SPI_Transmit() | 经典 8051：SPI 时序不满足（软件 SPI 延时不足/CS 未拉低） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R05-005-cross-pin-porting-ethernet-S1-5927 |
| 快照 2（以太网/LwIP） | 经典 8051：P2.0–P2.7（A8–A15/普通 IO） | STM32F1：SPI_CR1 | STM32F1：HAL_SPI_TransmitReceive() | 经典 8051：W5500 复位未完成或 PHY Link Down（网线/变压器） | `packihx firmware.ihx > firmware.hex` | R05-005-cross-pin-porting-ethernet-S2-7824 |
| 快照 3（以太网/LwIP） | 经典 8051：P3.0/RXD（串口接收） | STM32F1：SPI_CR2 | STM32F1：HAL_SPI_Transmit_DMA() | 经典 8051：Socket 打开失败（Sn_CR 未清/端口被占用） | `makebin -p firmware.ihx firmware.bin` | R05-005-cross-pin-porting-ethernet-S3-7115 |
| 快照 4（以太网/LwIP） | 经典 8051：P3.1/TXD（串口发送） | STM32F1：SPI_SR | STM32F1：HAL_GPIO_WritePin() | STM32F1：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `cmake --build build --target firmware` | R05-005-cross-pin-porting-ethernet-S4-8174 |
| 快照 5（以太网/LwIP） | 经典 8051：UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） | STM32F1：SPI_DR | 经典 8051：SCON = 0x50 | STM32F1：HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-005-cross-pin-porting-ethernet-S5-4426 |
| 快照 6（以太网/LwIP） | STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F1：GPIO 输出/模式配置寄存器（CS/RST/INT，按系列 RM） | 经典 8051：TMOD = (TMOD & 0x0F) / 0x20 | STM32F1：PHY Link Down（网线/变压器/W5500 复位未完成） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-005-cross-pin-porting-ethernet-S6-3890 |
| 快照 7（以太网/LwIP） | STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | 经典 8051：SCON | 经典 8051：TH1 = 0xFD | STM32F1：Socket 打开失败（Sn_CR 未清或端口被占用） | `picocom -b 115200 /dev/ttyUSB0` | R05-005-cross-pin-porting-ethernet-S7-3071 |
| 快照 8（以太网/LwIP） | STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | 经典 8051：SBUF | 经典 8051：TL1 = 0xFD | 经典 8051：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/电平/供电错） | `arm-none-eabi-gcc --version` | R05-005-cross-pin-porting-ethernet-S8-4312 |
| 快照 9（以太网/LwIP） | STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | 经典 8051：TMOD | 经典 8051：TR1 = 1 | 经典 8051：SPI 时序不满足（软件 SPI 延时不足/CS 未拉低） | `sdcc --version` | R05-005-cross-pin-porting-ethernet-S9-0550 |
| 快照 10（以太网/LwIP） | STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | 经典 8051：TCON | STM32F1：HAL_SPI_Init() | 经典 8051：W5500 复位未完成或 PHY Link Down（网线/变压器） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R05-005-cross-pin-porting-ethernet-S10-3463 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:DB:10 IP=192.168.10.196 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-005-V714 |
| V2 | `MAC=02:00:00:00:8E:D5 IP=192.168.10.150 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-005-V690 |
| V3 | `MAC=02:00:00:00:B1:0E IP=192.168.10.11 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-005-V919 |
| V4 | `MAC=02:00:00:00:48:60 IP=192.168.10.91 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-005-V017 |
| V5 | `MAC=02:00:00:00:2C:11 IP=192.168.10.175 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-005-V936 |
| V6 | `MAC=02:00:00:00:2B:9A IP=192.168.10.186 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-005-V419 |
| V7 | `MAC=02:00:00:00:6A:C9 IP=192.168.10.28 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-005-V837 |
| V8 | `MAC=02:00:00:00:C7:75 IP=192.168.10.24 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-005-V060 |
| V9 | `MAC=02:00:00:00:60:A0 IP=192.168.10.170 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-005-V431 |
| V10 | `MAC=02:00:00:00:EA:FE IP=192.168.10.47 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-005-V960 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）

- 口径说明（R05-005-cross-pin-porting-ethernet）：适用 STM32F1 ↔ 经典 8051，主题「外接以太网控制器（SPI W5500）：PoE 供电与隔离」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-cross-pin-porting-006.md)
- [上一轮同类速查表 R04](./r04-cross-pin-porting-005.md)
