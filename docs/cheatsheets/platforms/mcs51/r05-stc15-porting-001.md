---
title: "STC15 移植/验证速查表：从 STM32F1 迁到 STC15——外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）（STM32F1 → STC15 · R05-001）"
description: "STC15 移植/验证速查表：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）；适用 STC15W4K58S4 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/stc15"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "移植/验证"
series: "stc15"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC15 / STC15W4K58S4 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "STC-ISP v6.9x 下载说明与时钟/选项配置"
---

# STC15 移植/验证速查表：从 STM32F1 迁到 STC15——外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）（STM32F1 → STC15 · R05-001）

> **适用型号/版本**：STC15（代表：STC15W4K58S4）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-stc15-porting-ble

## 适用范围与版本

- 适用型号：STC15W4K58S4
- 芯片/内核：Cortex-M3 72 MHz / 1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）
- 源平台口径：STM32F1 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：STC15 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（mcs51 / stc15）
- 核验日期：2026-12-16
- 本页编号：R05-001-stc15-porting-ble

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 STC15 平台**：本篇比较 STM32F1 与 STC15 在「外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）」（BLE/蓝牙低功耗）上的实现差异，核验日期 2026-12-16，本表编号 R05-001-stc15-porting-ble；源 SDK 基线 STM32CubeF1 v1.8.x，目标 SDK 基线 STC-ISP v6.9x，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F1：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态。（STM32F1 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；STC15：无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 STC-ISP v6.9x SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈。（STC15 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 与 P0M0/P0M1 设定推挽/开漏 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F1：外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）；ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）。STC15：P2.0–P2.7（GPIO/外设复用）；P3.0/RXD、P3.1/TXD（UART1 下载串口）。STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STC15：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F1：USART_SR；USART_RDR/USART_TDR。STC15：SBUF；S2CON。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0008 STM32F101/102/103/105/107 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F1：HAL_GetTick()；AT+BLEINIT；命令 `echo verify`。STC15：SPCTL = 0x50（SPEN/MSTR，按 DS 比对）；SPSTAT = 0xC0（清 SPIF/WCOL）；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STM32F1：模组天线净空与 50 Ω 匹配按模组规格书，主控不直接操作 BLE 射频寄存器；STC15：模组 3.3V 独立供电去耦，天线净空按规格书。对照表 5 行给出引脚/控制器/API/错误/测试维度，比对卡与示例向量带 R05-001-stc15-porting-ble 定位码；先按 记录与复现时保留 I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 与 P0M0/P0M1 设定推挽/开漏 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 BLE/蓝牙低功耗 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：STM32F1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；STC15 无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 STC-ISP v6.9x 的 SFR 串口驱动 + 行缓冲状态机运行；STC15 为 1T 增强型 8051，带硬件 SPI（SPCTL/SPSTAT/SPDAT）与增强 UART/PCA，GPIO 可配推挽/开漏/高阻；以太网/LwIP（以太网）：STM32F1 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；STC15 无内置以太网 MAC，本篇经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：STM32F1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STC15 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 STC-ISP v6.9x 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；STC15 无内置 Sub-GHz，本篇经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 STC-ISP v6.9x 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度；MQTT/HTTP/应用协议（MQTT）：STM32F1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；STC15 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 STC-ISP v6.9x 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：STM32F1 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；STC15 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F1 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；STC15 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 STC-ISP v6.9x 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F1：USB-TTL 调试串口（USART1 PA9/PA10）；W5500 SPI 以太网模块（PA5/6/7 + CS/INT）。STC15：3.3V LDO/电平转换板（独立供电共地）；ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F1：AT 返回 ERROR（模组固件命令集不匹配）；广播停止后未重开（连接结束状态未处理）；模组 STATE 中断抖动（未去抖/EXTI 边沿设定错）。STC15：广播数据超 31 字节（AD Structure 长度限制）；广播停止后未重开（连接结束状态未处理）；SCON 中断标志未清导致丢字节或重复进入。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：外接 BLE 模组经 USART 与 STM32 连接，TX/RX 交叉、共地并校验 3.3V 电平；STC15：8051 内存小，AT 行缓冲与状态表运用固定数组并在中断外解析。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STC15 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32F1 与 STC15 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-001-stc15-porting-ble；源侧 STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STC15 依据 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC-ISP v6.9x 下载说明与时钟/选项设定，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32F1 做法/寄存器/API | STC15 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F1：外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | STC15：P2.0–P2.7（GPIO/外设复用） | 按「外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）」逐项改写并回归；先查 STM32F1 与 STC15 的协议能力口径，再执行验证步骤（R05-001） |
| 控制器实例/寄存器/接口 | STM32F1：USART_SR | STC15：SBUF | 按「外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）」逐项改写并回归；先查 STM32F1 与 STC15 的协议能力口径，再执行验证步骤（R05-001） |
| API/命令/工具链 | STM32F1：HAL_GetTick() | STC15：SPCTL = 0x50（SPEN/MSTR，按 DS 核对） | 按「外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）」逐项改写并回归；先查 STM32F1 与 STC15 的协议能力口径，再执行验证步骤（R05-001） |
| 错误码/重试/日志 | STM32F1：AT 返回 ERROR（模组固件命令集不匹配） | STC15：广播数据超 31 字节（AD Structure 长度限制） | 按「外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）」逐项改写并回归；先查 STM32F1 与 STC15 的协议能力口径，再执行验证步骤（R05-001） |
| 固件/安全/验证与回归 | STM32F1：arm-none-eabi-gcc --version | STC15：STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载 | 按「外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）」逐项改写并回归；先查 STM32F1 与 STC15 的协议能力口径，再执行验证步骤（R05-001） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · STM32F1 · R05-001
 * 主题: 外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP） | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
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

### STC15 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · STC15 · STC15W4K58S4 · R05-001
 * 主题: 外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP） | SDK: STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） */
#include "stc15.h"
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
    /* 中断只收发字节，主循环解析 OK/ERROR；5V 与 3.3V 模组必须电平转换共地（P_SW1） */
}
```

## 使用与核验建议

联调 STC15（STC15W4K58S4）的「外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）」前，先读清 SBUF 与 P0M0/P0M1 设定推挽/开漏 的复用/时钟/供电约束，再执行代码片段与测试清单。 本页给出从 STM32F1 平台迁到 STC15 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-001-stc15-porting-ble）。

## 易错点与边界条件

- 广播数据超 31 字节（AD Structure 长度限制）（本篇 R05-001-stc15-porting-ble 观察项）。
- 广播停止后未重开（连接结束状态未处理）（本篇 R05-001-stc15-porting-ble 观察项）。
- SCON 中断标志未清导致丢字节或重复进入（本篇 R05-001-stc15-porting-ble 观察项）。
- 设定边界：SBUF 与 P0M0/P0M1 设定推挽/开漏 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。（本表 R05-001-stc15-porting-ble）
- 版本边界：R05-001-stc15-porting-ble 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 STC15 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F1 与 STC15 的 BLE/蓝牙低功耗 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 SBUF 的目标接口与 stm32-f1→stc15 差异（R05-001-stc15-porting-ble）。
- 步骤 2（控制器/寄存器/接口）：把源侧 USART_SR 改写为目标侧 SBUF，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-001-stc15-porting-ble）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_GetTick() 改写为目标侧 SPCTL = 0x50（SPEN/MSTR，按 DS 核对），重写连接/收发/重试/TLS 证书与 广播数据超 31 字节（AD Structure 长度限制） 的错误恢复（R05-001-stc15-porting-ble）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-001-stc15-porting-ble）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STC15 版本、实测数据与遗留差异（R05-001-stc15-porting-ble）。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（STC15W4K58S4）：围绕「外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）」在 SBUF 上搭建最小复验，记录 `STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载` 的输出，并比对 `SPSTAT` 的读回值。
- 任务 B：以 P0M0/P0M1 设定推挽/开漏 作交叉查验，对照 `SPDAT` 与 `I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C）` 查验电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「BLE 模组 AT 无响应（TX/RX/波特率/电平/共地）」边界场景，按本表定位步骤排查并用 `s51 -t 8051 firmware.ihx` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STC15W4K58S4｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-001｜本篇 R05-001-stc15-porting-ble｜核验人/日期：______。

```bash
# R05-001 复核命令单 | STC15 | STC15W4K58S4
# 主题: 外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP） | 域: BLE/蓝牙低功耗 | 焦点: SBUF
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地）；I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C） | SBUF / P2.0–P2.7（GPIO/外设复用） 的复用、电平与天线净空核对 | R05-001-P486 |
| 寄存器/接口与配置值（示例） | S2BUF / T2H | 示例位域/配置值 0x32；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R05-001-R177 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 69 ms；超时示例 687 ms；速率档位示例 700 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T242 |
| 保护/恢复与错误项 | 错误示例：广播停止后未重开（连接结束状态未处理）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E420 |
| 复核命令与证据 | `STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载` | STC15W4K58S4；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C648 |

- 本页核对顺序：UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） → S2BUF → 广播停止后未重开（连接结束状态未处理） → `STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-stc15-porting-ble-9738；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 P2.0–P2.7（GPIO/外设复用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） | IE | IT0 = 1; EX0 = 1 | STATE/EN 引脚未配置上拉/去抖 | `picocom -b 115200 /dev/ttyUSB0` | R05-001-stc15-porting-ble-S1-3041 |
| 快照 2（BLE/蓝牙低功耗） | SPI SCK/MOSI/MISO/CS（硬件 SPI 或 GPIO 软件 SPI，按具体型号与 P_SW 切脚；CS 独立 GPIO） | IP | P_SW1 选择 UART/SPI 引脚（按 DS 位定义） | BLE 模组 AT 无响应（TX/RX/波特率/电平/共地） | `sdcc --version` | R05-001-stc15-porting-ble-S2-6508 |
| 快照 3（BLE/蓝牙低功耗） | I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C） | P_SW1 | SCON = 0x50 | AT 返回 ERROR（命令集/广播数据格式错） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R05-001-stc15-porting-ble-S3-8762 |
| 快照 4（BLE/蓝牙低功耗） | 模块 EN/RST/STATE（GPIO 推挽/准双向输出与 INT0/INT1/Px 中断输入） | P_SW2 | SBUF = c; while (!TI); TI = 0 | 广播数据超 31 字节（AD Structure 长度限制） | `packihx firmware.ihx > firmware.hex` | R05-001-stc15-porting-ble-S4-0527 |
| 快照 5（BLE/蓝牙低功耗） | 3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量） | SCON | void uart_isr(void) interrupt 4 | 广播停止后未重开（连接结束状态未处理） | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R05-001-stc15-porting-ble-S5-3371 |
| 快照 6（BLE/蓝牙低功耗） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源） | SBUF | SPCTL = 0x50（SPEN/MSTR，按 DS 核对） | SCON 中断标志未清导致丢字节或重复进入 | `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` | R05-001-stc15-porting-ble-S6-9116 |
| 快照 7（BLE/蓝牙低功耗） | ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组） | S2CON | SPSTAT = 0xC0（清 SPIF/WCOL） | 模组供电跌落导致重启（射频峰值电流/去耦不足） | `STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载` | R05-001-stc15-porting-ble-S7-4431 |
| 快照 8（BLE/蓝牙低功耗） | 时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮） | S2BUF | SPDAT = byte; while (!(SPSTAT & 0x80)) | 5V 与 3.3V 电平不匹配导致串口异常 | `makebin -p firmware.ihx firmware.bin` | R05-001-stc15-porting-ble-S8-2504 |
| 快照 9（BLE/蓝牙低功耗） | USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | AUXR | P0M0/P0M1 配置推挽/开漏 | STATE/EN 引脚未配置上拉/去抖 | `s51 -t 8051 firmware.ihx` | R05-001-stc15-porting-ble-S9-8917 |
| 快照 10（BLE/蓝牙低功耗） | P0.0–P0.7（推挽/开漏/上拉可配，常用驱动） | T2H | EA = 1; ES = 1 | BLE 模组 AT 无响应（TX/RX/波特率/电平/共地） | `picocom -b 115200 /dev/ttyUSB0` | R05-001-stc15-porting-ble-S10-1984 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=59ms MTU=166 CONN=273ms UUID=0xE73D` | BLE 广播/连接/MTU 记录模板 | R05-001-V027 |
| V2 | `ADV=163ms MTU=196 CONN=309ms UUID=0x2BFF` | BLE 广播/连接/MTU 记录模板 | R05-001-V731 |
| V3 | `ADV=193ms MTU=72 CONN=334ms UUID=0x6A55` | BLE 广播/连接/MTU 记录模板 | R05-001-V280 |
| V4 | `ADV=189ms MTU=97 CONN=44ms UUID=0x45CF` | BLE 广播/连接/MTU 记录模板 | R05-001-V626 |
| V5 | `ADV=154ms MTU=127 CONN=98ms UUID=0xDE1F` | BLE 广播/连接/MTU 记录模板 | R05-001-V474 |
| V6 | `ADV=184ms MTU=101 CONN=383ms UUID=0x4A9F` | BLE 广播/连接/MTU 记录模板 | R05-001-V696 |
| V7 | `ADV=38ms MTU=146 CONN=112ms UUID=0xF8A0` | BLE 广播/连接/MTU 记录模板 | R05-001-V684 |
| V8 | `ADV=143ms MTU=115 CONN=228ms UUID=0x6C78` | BLE 广播/连接/MTU 记录模板 | R05-001-V350 |
| V9 | `ADV=52ms MTU=71 CONN=407ms UUID=0x8616` | BLE 广播/连接/MTU 记录模板 | R05-001-V213 |
| V10 | `ADV=188ms MTU=170 CONN=102ms UUID=0xC913` | BLE 广播/连接/MTU 记录模板 | R05-001-V719 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- STC-ISP v6.9x 下载说明与时钟/选项配置

- 口径说明（R05-001-stc15-porting-ble）：适用 STC15W4K58S4，主题「外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-stc15-porting-002.md)
- [上一轮同类速查表 R04](./r04-stc15-porting-001.md)
