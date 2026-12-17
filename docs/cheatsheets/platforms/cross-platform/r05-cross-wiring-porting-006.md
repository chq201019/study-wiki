---
title: "跨平台模块接线｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端（R05-006）"
description: "STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端；适用 STM32F1 ↔ MSP430G2 LaunchPad 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-wiring"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-wiring"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ MSP430G2 LaunchPad / STM32F1 ↔ MSP430G2 LaunchPad / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
---

# 跨平台模块接线｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端（R05-006）

> **适用型号/版本**：STM32F1 ↔ MSP430G2 LaunchPad（代表：STM32F1 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-cross-wiring-porting-ethernet

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430G2 LaunchPad
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端
- 能力口径A：STM32F1 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：MSP430G2 LaunchPad 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本页编号：R05-006-cross-wiring-porting-ethernet

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台**：本页比较 STM32F1 与 MSP430G2 LaunchPad 在「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」（以太网/LwIP）上的实现差异，核验日期 2026-12-16，本表编号 R05-006-cross-wiring-porting-ethernet；源 SDK 基线 STM32CubeF1 v1.8.x，目标 SDK 基线 TI MSP430 GCC 14.2，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 MSP430G2553 Datasheet SLAS735。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F1：经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO。（STM32F1 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；MSP430G2 LaunchPad：无内置以太网 MAC，本页经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地。（MSP430G2 LaunchPad 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 TA0CCR0/TA0CTL 定时唤醒 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F1：PA13/PA14（SWDIO/SWCLK 调试，默认复用）；PC13（LED/侵入检测，驱动弱）。MSP430G2 LaunchPad：P1.0（LED1/TA0.0/A0/普通 IO）；P1.1（TA0.1/UCA0RXD/A1）。STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F1：DMA_ISR（SPI DMA 可选）；RCC_APB2ENR/RCC_APB1ENR（SPI/GPIO 时钟）。MSP430G2 LaunchPad：P1SEL；P1SEL2。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0008 STM32F101/102/103/105/107 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F1：HAL_SPI_TransmitReceive()；HAL_SPI_Transmit_DMA()；命令 `echo verify`。MSP430G2 LaunchPad：UCA0RXBUF 获取；__bis_SR_register(LPM3_bits + GIE)；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STM32F1：SPI 走线短并共地，3.3V 电源加 100nF+10uF 去耦；MSP430G2 LaunchPad：MSP430 RAM 有限，按小缓冲分块收发并限制并且打开 Socket。对照表 5 行给出引脚/控制器/API/错误/测试维度，复核卡与示例向量带 R05-006-cross-wiring-porting-ethernet 定位码；先按 记录与复现时保留 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 TA0CCR0/TA0CTL 定时唤醒 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 以太网/LwIP 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：STM32F1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；MSP430G2 LaunchPad 无片内 Wi-Fi，本页经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430G2 LaunchPad（G2553 等）运用 USCI_A0（UART/SPI）与 USCI_B0（SPI/I2C），3.3V 供电、LPM3/LPM4 低功耗；BLE/蓝牙低功耗（BLE）：STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；MSP430G2 LaunchPad 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；Thread/Zigbee/802.15.4（Thread）：STM32F1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；MSP430G2 LaunchPad 无片内 IEEE 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MSP430G2 LaunchPad 无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MQTT/HTTP/应用协议（MQTT）：STM32F1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；MSP430G2 LaunchPad 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：STM32F1 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；MSP430G2 LaunchPad 不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F1 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；MSP430G2 LaunchPad 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F1：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。MSP430G2 LaunchPad：BLE 透传模组（USCI_A0 TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F1：SPI 读写数据错位（CPOL/CPHA 模式或 CS 时序）；W5500 供电不足/复位异常（3.3V 与去耦）；DMA 与 SPI 并运用导致数据损坏（缓存一致性异常）。MSP430G2 LaunchPad：MSP430 RAM 不足（Socket 缓冲/响应拼接溢出）；LPM 下 SPI/USCI 时钟关闭导致收发异常；W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：若用 LwIP 接入需实现 W5500 驱动与 netif 并在收包中断中及时排空 RX 缓冲；MSP430G2 LaunchPad：低功耗时校验 USCI 时钟与 LPM 唤醒路径，调试先查版本寄存器回读与 PHY Link。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 MSP430G2 LaunchPad 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 STM32F1 与 MSP430G2 LaunchPad 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-006-cross-wiring-porting-ethernet；源侧 STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 MSP430G2 LaunchPad 依据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 对照维度 | STM32F1 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F1：PA13/PA14（SWDIO/SWCLK 调试，默认复用） | MSP430G2 LaunchPad：P1.0（LED1/TA0.0/A0/普通 IO） | 按「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」逐项改写并回归；先查 STM32F1 与 MSP430G2 LaunchPad 的协议能力口径，再执行验证步骤（R05-006） |
| 控制器实例/寄存器/接口 | STM32F1：DMA_ISR（SPI DMA 可选） | MSP430G2 LaunchPad：P1SEL | 按「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」逐项改写并回归；先查 STM32F1 与 MSP430G2 LaunchPad 的协议能力口径，再执行验证步骤（R05-006） |
| API/命令/工具链 | STM32F1：HAL_SPI_TransmitReceive() | MSP430G2 LaunchPad：UCA0RXBUF 读取 | 按「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」逐项改写并回归；先查 STM32F1 与 MSP430G2 LaunchPad 的协议能力口径，再执行验证步骤（R05-006） |
| 错误码/重试/日志 | STM32F1：SPI 读写数据错位（CPOL/CPHA 模式或 CS 时序） | MSP430G2 LaunchPad：MSP430 RAM 不足（Socket 缓冲/响应拼接溢出） | 按「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」逐项改写并回归；先查 STM32F1 与 MSP430G2 LaunchPad 的协议能力口径，再执行验证步骤（R05-006） |
| 固件/安全/验证与回归 | STM32F1：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | MSP430G2 LaunchPad：mspdebug rf2500 'erase' | 按「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」逐项改写并回归；先查 STM32F1 与 MSP430G2 LaunchPad 的协议能力口径，再执行验证步骤（R05-006） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · STM32F1 · R05-006
 * 主题: 外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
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

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · MSP430G2 LaunchPad · R05-006
 * 主题: 外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x */
#include <msp430.h>
static void r05_spi_init(void) {
    UCB0CTL0 = UCMST | UCSYNC | UCCKPH; /* SPI 模式 0，按 DS 核对位名 */
    UCB0CTL1 = UCSWRST; UCB0BR0 = 8; UCB0BR1 = 0; UCB0CTL1 &= ~UCSWRST;
}
static void r05_spi_send(unsigned char v) {
    UCB0TXBUF = v; while (!(IFG2 & UCB0TXIFG)) {}
}
void r05_probe(void) {
    r05_spi_init(); r05_spi_send(0x00); r05_spi_send(0x00); r05_spi_send(0x00);
    /* 3.3V 电平直连，CS/INT/RST 独立 GPIO；读版本/状态后开 Socket 或发 LoRa（UCA0CTL0） */
}
```

## 使用与核验建议

阅读本表后可按 STM32F1 ↔ MSP430G2 LaunchPad 的「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」核对清单比对 STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 MSP430G2 LaunchPad：UCA0BR0 = 52; UCA0BR1 = 0，防止把其他系列或旧版 SDK 的射频/协议设置套用到本表对象。 本篇给出从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-006-cross-wiring-porting-ethernet）。

## 易错点与边界条件

- MSP430G2 LaunchPad：W5500 复位未完成或 PHY Link Down（网线/变压器）（本篇 R05-006-cross-wiring-porting-ethernet 观察项）。
- MSP430G2 LaunchPad：Socket 打开失败（Sn_CR 未清/端口被占用）（本篇 R05-006-cross-wiring-porting-ethernet 观察项）。
- STM32F1：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）（本篇 R05-006-cross-wiring-porting-ethernet 观察项）。
- 设置边界：STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 MSP430G2 LaunchPad：UCA0BR0 = 52; UCA0BR1 = 0 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。（本表 R05-006-cross-wiring-porting-ethernet）
- 版本边界：R05-006-cross-wiring-porting-ethernet 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F1 与 MSP430G2 LaunchPad 的 以太网/LwIP 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 的目标接口与 stm32-f1→msp430g2 差异（R05-006-cross-wiring-porting-ethernet）。
- 步骤 2（控制器/寄存器/接口）：把源侧 DMA_ISR（SPI DMA 可选） 改写为目标侧 P1SEL，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-006-cross-wiring-porting-ethernet）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_SPI_TransmitReceive() 改写为目标侧 UCA0RXBUF 读取，重写连接/收发/重试/TLS 证书与 MSP430 RAM 不足（Socket 缓冲/响应拼接溢出） 的错误恢复（R05-006-cross-wiring-porting-ethernet）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'erase'` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-006-cross-wiring-porting-ethernet）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R05-006-cross-wiring-porting-ethernet）。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（STM32F1 ↔ MSP430G2 LaunchPad）：围绕「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」在 STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并比对 `MSP430G2 LaunchPad：UCA0MCTL` 的读回值。
- 任务 B：以 MSP430G2 LaunchPad：UCA0BR0 = 52; UCA0BR1 = 0 作交叉查验，对照 `STM32F1：SPI_CR1` 与 `MSP430G2 LaunchPad：UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地）` 查验电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「MSP430G2 LaunchPad：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）」边界场景，按本篇定位步骤排查并用 `picocom -b 115200 /dev/ttyUSB0` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F1 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：以太网/LwIP（交叉八类）｜R05-006｜本篇 R05-006-cross-wiring-porting-ethernet｜核验人/日期：______。

```bash
# R05-006 复核命令单 | STM32F1 ↔ MSP430G2 LaunchPad | STM32F1 ↔ MSP430G2 LaunchPad
# 主题: 外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端 | 域: 以太网/LwIP | 焦点: STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）
minicom -D /dev/ttyACM0 -b 115200
mspdebug tilib 'prog firmware.elf'
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | MSP430G2 LaunchPad：UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地）；STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32F1：SPI_SR / MSP430G2 LaunchPad：P1.0（LED1/TA0.0/A0/普通 IO） 的复用、电平与天线净空核对 | R05-006-P670 |
| 寄存器/接口与配置值（示例） | STM32F1：SPI_DR / MSP430G2 LaunchPad：UCA0CTL0 | 示例位域/配置值 0x34；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R05-006-R980 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 37 ms；超时示例 267 ms；速率档位示例 600 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T018 |
| 保护/恢复与错误项 | 错误示例：MSP430G2 LaunchPad：Socket 打开失败（Sn_CR 未清/端口被占用）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E963 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | STM32F1 ↔ MSP430G2 LaunchPad；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C893 |

- 本页核对顺序：MSP430G2 LaunchPad：UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） → STM32F1：SPI_DR → MSP430G2 LaunchPad：Socket 打开失败（Sn_CR 未清/端口被占用） → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-cross-wiring-porting-ethernet-4664；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 MSP430G2 LaunchPad：P1.0（LED1/TA0.0/A0/普通 IO）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | MSP430G2 LaunchPad：UCA0CTL0 | MSP430G2 LaunchPad：UCA0BR0 = 52; UCA0BR1 = 0 | STM32F1：Socket 打开失败（Sn_CR 未清或端口被占用） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-006-cross-wiring-porting-ethernet-S1-8129 |
| 快照 2（以太网/LwIP） | STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | MSP430G2 LaunchPad：UCA0CTL1 | MSP430G2 LaunchPad：UCA0MCTL = UCBRS_1 | MSP430G2 LaunchPad：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-006-cross-wiring-porting-ethernet-S2-2773 |
| 快照 3（以太网/LwIP） | STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | MSP430G2 LaunchPad：UCA0BR0 | MSP430G2 LaunchPad：UCA0CTL1 &= ~UCSWRST | MSP430G2 LaunchPad：SPI 模式/时钟相位错导致读写数据错位 | `picocom -b 115200 /dev/ttyUSB0` | R05-006-cross-wiring-porting-ethernet-S3-7493 |
| 快照 4（以太网/LwIP） | STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | MSP430G2 LaunchPad：UCA0BR1 | STM32F1：HAL_SPI_Init() | MSP430G2 LaunchPad：W5500 复位未完成或 PHY Link Down（网线/变压器） | `arm-none-eabi-gcc --version` | R05-006-cross-wiring-porting-ethernet-S4-7098 |
| 快照 5（以太网/LwIP） | STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | MSP430G2 LaunchPad：UCA0MCTL | STM32F1：HAL_SPI_Transmit() | MSP430G2 LaunchPad：Socket 打开失败（Sn_CR 未清/端口被占用） | `minicom -D /dev/ttyACM0 -b 115200` | R05-006-cross-wiring-porting-ethernet-S5-6148 |
| 快照 6（以太网/LwIP） | MSP430G2 LaunchPad：P1.0（LED1/TA0.0/A0/普通 IO） | STM32F1：SPI_CR1 | STM32F1：HAL_SPI_TransmitReceive() | STM32F1：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `mspdebug tilib 'prog firmware.elf'` | R05-006-cross-wiring-porting-ethernet-S6-0947 |
| 快照 7（以太网/LwIP） | MSP430G2 LaunchPad：P1.1（TA0.1/UCA0RXD/A1） | STM32F1：SPI_CR2 | STM32F1：HAL_SPI_Transmit_DMA() | STM32F1：HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清） | `mspdebug rf2500 'prog firmware.elf'` | R05-006-cross-wiring-porting-ethernet-S7-9401 |
| 快照 8（以太网/LwIP） | MSP430G2 LaunchPad：P1.2（TA0.1/UCA0TXD/A2） | STM32F1：SPI_SR | STM32F1：HAL_GPIO_WritePin() | STM32F1：PHY Link Down（网线/变压器/W5500 复位未完成） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R05-006-cross-wiring-porting-ethernet-S8-0597 |
| 快照 9（以太网/LwIP） | MSP430G2 LaunchPad：P1.3（按键 S2/TA0.2/A3/PORT1 中断） | STM32F1：SPI_DR | MSP430G2 LaunchPad：UCA0CTL1 /= UCSWRST | STM32F1：Socket 打开失败（Sn_CR 未清或端口被占用） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-006-cross-wiring-porting-ethernet-S9-0132 |
| 快照 10（以太网/LwIP） | MSP430G2 LaunchPad：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | STM32F1：GPIO 输出/模式配置寄存器（CS/RST/INT，按系列 RM） | MSP430G2 LaunchPad：UCA0CTL1 /= UCSSEL_2 | MSP430G2 LaunchPad：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `cmake --build build --target firmware` | R05-006-cross-wiring-porting-ethernet-S10-1759 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:7C:45 IP=192.168.10.129 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V640 |
| V2 | `MAC=02:00:00:00:57:B6 IP=192.168.10.161 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V298 |
| V3 | `MAC=02:00:00:00:F5:BE IP=192.168.10.76 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V780 |
| V4 | `MAC=02:00:00:00:D6:81 IP=192.168.10.101 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V421 |
| V5 | `MAC=02:00:00:00:49:7A IP=192.168.10.145 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V116 |
| V6 | `MAC=02:00:00:00:AF:A6 IP=192.168.10.84 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V208 |
| V7 | `MAC=02:00:00:00:23:8F IP=192.168.10.23 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V164 |
| V8 | `MAC=02:00:00:00:6C:FD IP=192.168.10.14 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V918 |
| V9 | `MAC=02:00:00:00:2E:A6 IP=192.168.10.56 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V330 |
| V10 | `MAC=02:00:00:00:D3:BA IP=192.168.10.60 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V892 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772

- 口径说明（R05-006-cross-wiring-porting-ethernet）：适用 STM32F1 ↔ MSP430G2 LaunchPad，主题「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-cross-wiring-porting-001.md)
- [上一轮同类速查表 R04](./r04-cross-wiring-porting-006.md)
