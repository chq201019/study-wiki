---
title: "跨平台错误码对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验（R05-004）"
description: "STM32F1 ↔ MSP430F5529 移植/验证速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验；适用 STM32F1 ↔ MSP430F5529 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-error"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-error"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ MSP430F5529 / STM32F1 ↔ MSP430F5529 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533"
---

# 跨平台错误码对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验（R05-004）

> **适用型号/版本**：STM32F1 ↔ MSP430F5529（代表：STM32F1 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-cross-error-porting-wifi

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430F5529
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验
- 能力口径A：STM32F1 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：MSP430F5529 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本页编号：R05-004-cross-error-porting-wifi

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 MSP430F5529 平台**：本页比较 STM32F1 与 MSP430F5529 在「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验」（Wi-Fi/802.11）上的实现差异，核验日期 2026-12-16，本表编号 R05-004-cross-error-porting-wifi；源 SDK 基线 STM32CubeF1 v1.8.x，目标 SDK 基线 TI MSP430 GCC 14.2，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 MSP430F5529 Datasheet SLAS590。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F1：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频。（STM32F1 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；MSP430F5529：无片内 Wi-Fi，本篇经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430F5529 为 16-bit MSP430 超低功耗 MCU（3.3V、LPM 模式与 USC/EnergyTrace 生态），无片内 Wi-Fi/BLE/Thread/LoRaWAN/以太网；无线与网络均经 USCI/eUSCI UART/SPI 外接 3.3V 模组，TLS/MQTT 由 AT 网关或外接 W5500 方案承载。（MSP430F5529 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 USART_CR3 与 UCA0TXBUF = c; while (!(UCA0IFG & UCTXIFG)) 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F1：PC13（LED/侵入检测，驱动弱）；PC14/PC15（OSC32 晶振）。MSP430F5529：P5.0–P5.7（USB/GPIO 复用，按 DS）；UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地）。STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F1：DMA_ISR/DMA_CCR（USART RX DMA，按系列）；RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能）。MSP430F5529：UCB0IE；UCB0IFG。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0008 STM32F101/102/103/105/107 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F1：HAL_UART_AbortReceive_IT()；HAL_GPIO_EXTI_Callback()；命令 `echo verify`。MSP430F5529：P1IES/P1IE/P1IFG 端口中断；UCA0CTL1 |= UCSWRST；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STM32F1：STM32 接 ESP-AT 模组时 USART TX/RX 交叉并共地，USART 时钟与波特率按 PCLK 重算（115200 8N1 先复验），RX 用 DMA/IDLE 或逐字节中断配环形缓冲；MSP430F5529：RX 中断保存字节/置标志，主循环解析 AT 行并维护连接状态。对照表 5 行给出引脚/控制器/API/错误/复验维度，比对卡与示例向量带 R05-004-cross-error-porting-wifi 定位码；先按 写代码前先锁定 USART_CR3 与 UCA0TXBUF = c; while (!(UCA0IFG & UCTXIFG)) 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 Wi-Fi/802.11 外，迁移还要复核 BLE/蓝牙低功耗（BLE）：STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；MSP430F5529 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；以太网/LwIP（以太网）：STM32F1 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；MSP430F5529 无内置以太网 MAC，本篇经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；Thread/Zigbee/802.15.4（Thread）：STM32F1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；MSP430F5529 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MSP430F5529 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MQTT/HTTP/应用协议（MQTT）：STM32F1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；MSP430F5529 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：STM32F1 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；MSP430F5529 不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F1 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；MSP430F5529 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F1：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。MSP430F5529：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；3.3V LDO 与 100nF/10uF 去耦。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F1：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）；HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起）；HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配）。MSP430F5529：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）；AT 无响应（TX/RX 交叉/波特率/共地/电平）；UCA0IFG 标志未清导致中断风暴或丢字节。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：AT 模组 EN 引脚 RC 复位并留 500 ms 启动时间，INT/READY 接 EXTI 以免主循环盲等；MSP430F5529：低功耗时注意 UART 时钟与 LPM 模式，唤醒后重开接收并处理溢出。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 MSP430F5529 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32F1 与 MSP430F5529 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-004-cross-error-porting-wifi；源侧 STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 MSP430F5529 依据 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12） 与 TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 对照维度 | STM32F1 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F1：PC13（LED/侵入检测，驱动弱） | MSP430F5529：P5.0–P5.7（USB/GPIO 复用，按 DS） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验」逐项改写并回归；先查 STM32F1 与 MSP430F5529 的协议能力口径，再执行验证步骤（R05-004） |
| 控制器实例/寄存器/接口 | STM32F1：DMA_ISR/DMA_CCR（USART RX DMA，按系列） | MSP430F5529：UCB0IE | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验」逐项改写并回归；先查 STM32F1 与 MSP430F5529 的协议能力口径，再执行验证步骤（R05-004） |
| API/命令/工具链 | STM32F1：HAL_UART_AbortReceive_IT() | MSP430F5529：P1IES/P1IE/P1IFG 端口中断 | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验」逐项改写并回归；先查 STM32F1 与 MSP430F5529 的协议能力口径，再执行验证步骤（R05-004） |
| 错误码/重试/日志 | STM32F1：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | MSP430F5529：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验」逐项改写并回归；先查 STM32F1 与 MSP430F5529 的协议能力口径，再执行验证步骤（R05-004） |
| 固件/安全/验证与回归 | STM32F1：arm-none-eabi-size build/firmware.elf | MSP430F5529：minicom -D /dev/ttyACM0 -b 115200 | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验」逐项改写并回归；先查 STM32F1 与 MSP430F5529 的协议能力口径，再执行验证步骤（R05-004） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · STM32F1 · R05-004
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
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

### MSP430F5529 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F5529 · MSP430F5529 · R05-004
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x */
#include <msp430.h>
static void r05_uart_init(void) {
    UCA0CTL1 |= UCSWRST; UCA0CTL1 |= UCSSEL_2; UCA0BRW = 52; UCA0MCTL = UCBRS_1; UCA0CTL1 &= ~UCSWRST; /* 115200 @SMCLK 按实际时钟重算 */
}
static void r05_uart_send(const char *s) {
    while (*s) {
        while (!(UCA0IFG & UCTXIFG)) {}
        UCA0TXBUF = (unsigned char)*s++;
    }
}
void r05_at_start(void) {
    r05_uart_init();
    r05_uart_send("AT+CWMODE=1\r\n");
    /* 中断只置标志并清 UCA0IFG，主循环解析 OK/ERROR；LPM3 唤醒按型号配置，寄存器见 UCA0CTL1 */
}
```

## 使用与核验建议

围绕 STM32F1 ↔ MSP430F5529 的「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验」，先在实板或仿真中复验 STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留），再对照 MSP430F5529：UCA0CTL1 /= UCSWRST 与下方表格完成无线/网络链路复核。 本页给出从 STM32F1 平台迁到 MSP430F5529 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-cross-error-porting-wifi）。

## 易错点与边界条件

- STM32F1：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）（本篇 R05-004-cross-error-porting-wifi 观察项）。
- STM32F1：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起）（本篇 R05-004-cross-error-porting-wifi 观察项）。
- STM32F1：HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配）（本篇 R05-004-cross-error-porting-wifi 观察项）。
- 电气与射频边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R05-004-cross-error-porting-wifi）
- 版本边界：R05-004-cross-error-porting-wifi 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 MSP430F5529 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F1 与 MSP430F5529 的 Wi-Fi/802.11 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 的目标接口与 stm32-f1→msp430f5529 差异（R05-004-cross-error-porting-wifi）。
- 步骤 2（控制器/寄存器/接口）：把源侧 DMA_ISR/DMA_CCR（USART RX DMA，按系列） 改写为目标侧 UCB0IE，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-004-cross-error-porting-wifi）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_UART_AbortReceive_IT() 改写为目标侧 P1IES/P1IE/P1IFG 端口中断，重写连接/收发/重试/TLS 证书与 AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） 的错误恢复（R05-004-cross-error-porting-wifi）。
- 步骤 4（工具链/实测/定位）：按目标侧 `minicom -D /dev/ttyACM0 -b 115200` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-004-cross-error-porting-wifi）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 MSP430F5529 版本、实测数据与遗留差异（R05-004-cross-error-porting-wifi）。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（STM32F1 ↔ MSP430F5529）：围绕「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验」在 STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 上搭建最小测试，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并复核 `MSP430F5529：UCA0CTL1` 的读回值。
- 任务 B：以 MSP430F5529：UCA0CTL1 /= UCSWRST 作交叉排查，对照 `MSP430F5529：UCA0BRW` 与 `MSP430F5529：P4.0–P4.7（端口映射 PMAP/GPIO）` 排查电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「MSP430F5529：UCA0IFG 标志未清导致中断风暴或丢字节」边界场景，按本表定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F1 ↔ MSP430F5529｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：Wi-Fi/802.11（交叉八类）｜R05-004｜本篇 R05-004-cross-error-porting-wifi｜核验人/日期：______。

```bash
# R05-004 复核命令单 | STM32F1 ↔ MSP430F5529 | STM32F1 ↔ MSP430F5529
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验 | 域: Wi-Fi/802.11 | 焦点: STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | MSP430F5529：P4.0–P4.7（端口映射 PMAP/GPIO）；MSP430F5529：UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | MSP430F5529：UCA0IE / STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） 的复用、电平与天线净空核对 | R05-004-P897 |
| 寄存器/接口与配置值（示例） | MSP430F5529：UCA0IFG / STM32F1：USART_CR2 | 示例位域/配置值 0x31；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R05-004-R060 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 26 ms；超时示例 1123 ms；速率档位示例 1700 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T927 |
| 保护/恢复与错误项 | 错误示例：STM32F1：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E684 |
| 复核命令与证据 | `minicom -D /dev/ttyACM0 -b 115200` | STM32F1 ↔ MSP430F5529；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C418 |

- 本页核对顺序：MSP430F5529：P4.0–P4.7（端口映射 PMAP/GPIO） → MSP430F5529：UCA0IFG → STM32F1：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） → `minicom -D /dev/ttyACM0 -b 115200`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-cross-error-porting-wifi-8117；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | MSP430F5529：UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | STM32F1：USART_CR2 | STM32F1：HAL_UART_Receive_DMA() | MSP430F5529：AT 无响应（TX/RX 交叉/波特率/共地/电平） | `mspdebug rf2500 'prog firmware.elf'` | R05-004-cross-error-porting-wifi-S1-8783 |
| 快照 2（Wi-Fi/802.11） | STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F1：USART_CR3 | STM32F1：HAL_UART_AbortReceive_IT() | MSP430F5529：UCA0IFG 标志未清导致中断风暴或丢字节 | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | R05-004-cross-error-porting-wifi-S2-2822 |
| 快照 3（Wi-Fi/802.11） | STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32F1：USART_BRR | MSP430F5529：UCA0CTL1 /= UCSWRST | MSP430F5529：波特率误差大（ACLK/SMCLK 时钟源与调制器设置错） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-004-cross-error-porting-wifi-S3-1791 |
| 快照 4（Wi-Fi/802.11） | STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F1：USART_SR | MSP430F5529：UCA0CTL1 /= UCSSEL_2 | STM32F1：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `cmake --build build --target firmware` | R05-004-cross-error-porting-wifi-S4-5908 |
| 快照 5（Wi-Fi/802.11） | STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | MSP430F5529：UCA0CTL1 | MSP430F5529：UCA0BRW = 52 | STM32F1：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-004-cross-error-porting-wifi-S5-9825 |
| 快照 6（Wi-Fi/802.11） | STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | MSP430F5529：UCA0BRW | MSP430F5529：UCA0MCTL = UCBRS_1 | STM32F1：HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-004-cross-error-porting-wifi-S6-4991 |
| 快照 7（Wi-Fi/802.11） | STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | MSP430F5529：UCA0MCTL | MSP430F5529：UCA0CTL1 &= ~UCSWRST | STM32F1：USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰） | `picocom -b 115200 /dev/ttyUSB0` | R05-004-cross-error-porting-wifi-S7-6754 |
| 快照 8（Wi-Fi/802.11） | MSP430F5529：P1.0–P1.7（PORT1 中断/GPIO/外设） | MSP430F5529：UCA0IE | STM32F1：HAL_UART_Init() | MSP430F5529：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `arm-none-eabi-gcc --version` | R05-004-cross-error-porting-wifi-S8-9658 |
| 快照 9（Wi-Fi/802.11） | MSP430F5529：P2.0–P2.7（PORT2 中断/GPIO/外设） | MSP430F5529：UCA0IFG | STM32F1：HAL_UART_Transmit() | MSP430F5529：AT 无响应（TX/RX 交叉/波特率/共地/电平） | `minicom -D /dev/ttyACM0 -b 115200` | R05-004-cross-error-porting-wifi-S9-7352 |
| 快照 10（Wi-Fi/802.11） | MSP430F5529：P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C） | STM32F1：USART_CR1 | STM32F1：HAL_UART_Receive_IT() | MSP430F5529：UCA0IFG 标志未清导致中断风暴或丢字节 | `mspdebug tilib 'prog firmware.elf'` | R05-004-cross-error-porting-wifi-S10-0931 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-6767 CH=3 RSSI=-40dBm 0x80F9` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V505 |
| V2 | `SSID=r05-6247 CH=6 RSSI=-56dBm 0x5AA3` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V695 |
| V3 | `SSID=r05-7275 CH=11 RSSI=-55dBm 0xD242` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V374 |
| V4 | `SSID=r05-9071 CH=10 RSSI=-87dBm 0x9DCD` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V810 |
| V5 | `SSID=r05-3370 CH=9 RSSI=-36dBm 0x0D8E` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V750 |
| V6 | `SSID=r05-7982 CH=2 RSSI=-35dBm 0x6807` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V333 |
| V7 | `SSID=r05-5626 CH=1 RSSI=-56dBm 0xB65D` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V348 |
| V8 | `SSID=r05-4955 CH=11 RSSI=-60dBm 0x6A8E` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V894 |
| V9 | `SSID=r05-4441 CH=4 RSSI=-69dBm 0x4B85` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V275 |
| V10 | `SSID=r05-5380 CH=2 RSSI=-60dBm 0x1E30` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V726 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533

- 口径说明（R05-004-cross-error-porting-wifi）：适用 STM32F1 ↔ MSP430F5529，主题「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi OTA 下载与校验」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-cross-error-porting-005.md)
- [上一轮同类速查表 R04](./r04-cross-error-porting-004.md)
