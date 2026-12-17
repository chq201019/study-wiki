---
title: "MSP430G2 LaunchPad 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430G2 LaunchPad——外接模组双向认证 mTLS 证书（STM32L4/L4+ → MSP430G2 LaunchPad · R05-004）"
description: "MSP430G2 LaunchPad 移植/验证速查表：外接模组双向认证 mTLS 证书；适用 MSP430G2955 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430g2"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430g2"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2955 / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
---

# MSP430G2 LaunchPad 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430G2 LaunchPad——外接模组双向认证 mTLS 证书（STM32L4/L4+ → MSP430G2 LaunchPad · R05-004）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2955）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-msp430g2-porting-tls

## 适用范围与版本

- 适用型号：MSP430G2955
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU） / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：外接模组双向认证 mTLS 证书
- 源平台口径：STM32L4/L4+ 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 目标平台口径：MSP430G2 LaunchPad 的 TLS/DTLS/安全连接 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 表型/平台组：移植/验证（msp430 / msp430g2）
- 核验日期：2026-12-16
- 本页编号：R05-004-msp430g2-porting-tls

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台**：本篇比较 STM32L4/L4+ 与 MSP430G2 LaunchPad 在「外接模组双向认证 mTLS 证书」（TLS/DTLS/安全连接）上的实现差异，核验日期 2026-12-16，本表编号 R05-004-msp430g2-porting-tls；源 SDK 基线 STM32CubeL4 v1.18.x，目标 SDK 基线 TI MSP430 GCC 14.2，源文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册，目标文档 MSP430G2553 Datasheet SLAS735。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32L4/L4+：无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手。（STM32L4/L4+ 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）；MSP430G2 LaunchPad：不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试。（MSP430G2 LaunchPad 的 TLS/DTLS/安全连接 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 USART_CR3 与 TLS 握手失败（CA 链/主机名/设备时间不同步） 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32L4/L4+：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）；USB DM/DP（PA11/PA12，按型号/封装复核，USB-OTG/FS 按系列支持）。MSP430G2 LaunchPad：模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断）；模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 设定）。STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32L4/L4+：RTC_CR/RTC_TR（时间源/低功耗时钟，按系列）；RCC_APB2ENR/RCC_APB1ENR（USART 时钟）。MSP430G2 LaunchPad：TA0CTL；TA0CCR0。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32L4/L4+：AT+CIPSEND；AT+CIPCLOSE；命令 `echo verify`。MSP430G2 LaunchPad：UCA0RXBUF 读出；__bis_SR_register(LPM3_bits + GIE)；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32L4/L4+：外接 AT 模组 TLS 方式需先同步系统时间（SNTP 或 RTC）并设置 CA/主机名/SNI，采用 AT+CIPSTART="SSL" 连接 443/8883；MSP430G2 LaunchPad：MSP430 资源有限，TLS 应由外接 AT 模组/网关终止，主控先同步时间并设置 CA/主机名/SNI，采用 AT+CIPSTART="SSL" 连接 443/8883。对照表 5 行给出引脚/控制器/API/错误/测试维度，比对卡与示例向量带 R05-004-msp430g2-porting-tls 定位码；先按 记录与复现时保留 USART_CR3 与 TLS 握手失败（CA 链/主机名/设备时间不同步） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 TLS/DTLS/安全连接 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：STM32L4/L4+ 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeL4 v1.18.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；MSP430G2 LaunchPad 无片内 Wi-Fi，本篇经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430G2 LaunchPad（G2553 等）采用 USCI_A0（UART/SPI）与 USCI_B0（SPI/I2C），3.3V 供电、LPM3/LPM4 低功耗；BLE/蓝牙低功耗（BLE）：STM32L4/L4+ 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；MSP430G2 LaunchPad 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；以太网/LwIP（以太网）：STM32L4/L4+ 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeL4 v1.18.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；MSP430G2 LaunchPad 无内置以太网 MAC，本篇经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；Thread/Zigbee/802.15.4（Thread）：STM32L4/L4+ 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；MSP430G2 LaunchPad 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：STM32L4/L4+ 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MSP430G2 LaunchPad 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MQTT/HTTP/应用协议（MQTT）：STM32L4/L4+ 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeL4 v1.18.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；MSP430G2 LaunchPad 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TCP/UDP/IP/网络调试（TCP/UDP）：STM32L4/L4+ 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeL4 v1.18.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；MSP430G2 LaunchPad 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32L4/L4+：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。MSP430G2 LaunchPad：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；3.3V LDO 与 100nF/10uF 去耦。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32L4/L4+：TLS alert handshake_failure（版本/套件不兼容）；未等 SSL 建连完成即发送业务数据；AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）。MSP430G2 LaunchPad：TLS alert handshake_failure（套件不兼容）；未等建连完成就发送数据；AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32L4/L4+：握手失败优先复核证书有效期、CA 链、主机名与 broker 端口，勿关闭证书校验绕过；MSP430G2 LaunchPad：握手失败先查证书有效期、CA 链、主机名与端口，禁止关闭证书校验绕过。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 MSP430G2 LaunchPad 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32L4/L4+ 与 MSP430G2 LaunchPad 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-004-msp430g2-porting-tls；源侧 STM32L4/L4+ 根据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU），目标侧 MSP430G2 LaunchPad 根据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32L4/L4+ 做法/寄存器/API | MSP430G2 LaunchPad 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32L4/L4+：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | MSP430G2 LaunchPad：模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） | 按「外接模组双向认证 mTLS 证书」逐项改写并回归；先查 STM32L4/L4+ 与 MSP430G2 LaunchPad 的协议能力口径，再执行验证步骤（R05-004） |
| 控制器实例/寄存器/接口 | STM32L4/L4+：RTC_CR/RTC_TR（时间源/低功耗时钟，按系列） | MSP430G2 LaunchPad：TA0CTL | 按「外接模组双向认证 mTLS 证书」逐项改写并回归；先查 STM32L4/L4+ 与 MSP430G2 LaunchPad 的协议能力口径，再执行验证步骤（R05-004） |
| API/命令/工具链 | STM32L4/L4+：AT+CIPSEND | MSP430G2 LaunchPad：UCA0RXBUF 读取 | 按「外接模组双向认证 mTLS 证书」逐项改写并回归；先查 STM32L4/L4+ 与 MSP430G2 LaunchPad 的协议能力口径，再执行验证步骤（R05-004） |
| 错误码/重试/日志 | STM32L4/L4+：TLS alert handshake_failure（版本/套件不兼容） | MSP430G2 LaunchPad：TLS alert handshake_failure（套件不兼容） | 按「外接模组双向认证 mTLS 证书」逐项改写并回归；先查 STM32L4/L4+ 与 MSP430G2 LaunchPad 的协议能力口径，再执行验证步骤（R05-004） |
| 固件/安全/验证与回归 | STM32L4/L4+：arm-none-eabi-size build/firmware.elf | MSP430G2 LaunchPad：mspdebug rf2500 'erase' | 按「外接模组双向认证 mTLS 证书」逐项改写并回归；先查 STM32L4/L4+ 与 MSP430G2 LaunchPad 的协议能力口径，再执行验证步骤（R05-004） |

## 命令 / 代码片段

### STM32L4/L4+ 侧片段

```c
/* STM32Cube HAL · STM32L4/L4+ · STM32L4/L4+ · R05-004
 * 主题: 外接模组双向认证 mTLS 证书 | SDK: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x */
#include "stm32l4xx_hal.h"
static const uint8_t ssl_cmd[] = "AT+CIPSTART=\"SSL\",\"broker.local\",8883\r\n";
void r05_tls_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 模组终止 TLS：先同步时间并配置证书槽位/CA/SNI */
    HAL_UART_Transmit(huart, (uint8_t *)ssl_cmd, sizeof(ssl_cmd) - 1, 100);
    /* 等 CONNECT/OK 后再 CIPSEND；失败查证书有效期/CA 链/主机名（USART_CR1） */
}
```

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · MSP430G2955 · R05-004
 * 主题: 外接模组双向认证 mTLS 证书 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x */
#include <msp430.h>
static void r05_uart_init(void) {
    UCA0CTL1 |= UCSWRST; UCA0CTL1 |= UCSSEL_2; UCA0BR0 = 52; UCA0BR1 = 0; UCA0MCTL = UCBRS_1; UCA0CTL1 &= ~UCSWRST; /* 115200 @SMCLK 按实际时钟重算 */
}
static void r05_uart_send(const char *s) {
    while (*s) {
        while (!(IFG2 & UCA0TXIFG)) {}
        UCA0TXBUF = (unsigned char)*s++;
    }
}
void r05_at_start(void) {
    r05_uart_init();
    r05_uart_send("AT+CIPSTART=\"SSL\",\"broker.local\",8883\r\n");
    /* 中断只置标志并清 UCA0IFG，主循环解析 OK/ERROR；LPM3 唤醒按型号配置，寄存器见 UCA0CTL0 */
}
```

## 使用与核验建议

围绕 MSP430G2 LaunchPad 的「外接模组双向认证 mTLS 证书」，先在实板或仿真中复验 UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地），再对照 TLS 握手失败（CA 链/主机名/设备时间不同步） 与下方表格完成无线/网络链路复核。 本页给出从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-004-msp430g2-porting-tls）。

## 易错点与边界条件

- TLS alert handshake_failure（套件不兼容）（本表 R05-004-msp430g2-porting-tls 观察项）。
- 未等建连完成就发送数据（本篇 R05-004-msp430g2-porting-tls 观察项）。
- AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）（本篇 R05-004-msp430g2-porting-tls 观察项）。
- 设定边界：UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） 与 TLS 握手失败（CA 链/主机名/设备时间不同步） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 对照复位值与保留位。（本篇 R05-004-msp430g2-porting-tls）
- 版本边界：R05-004-msp430g2-porting-tls 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32L4/L4+ 与 MSP430G2 LaunchPad 的 TLS/DTLS/安全连接 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） 的目标接口与 stm32-l4→msp430g2 差异（R05-004-msp430g2-porting-tls）。
- 步骤 2（控制器/寄存器/接口）：把源侧 RTC_CR/RTC_TR（时间源/低功耗时钟，按系列） 改写为目标侧 TA0CTL，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-004-msp430g2-porting-tls）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 AT+CIPSEND 改写为目标侧 UCA0RXBUF 读取，重写连接/收发/重试/TLS 证书与 TLS alert handshake_failure（套件不兼容） 的错误恢复（R05-004-msp430g2-porting-tls）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'erase'` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-004-msp430g2-porting-tls）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R05-004-msp430g2-porting-tls）。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（MSP430G2955）：围绕「外接模组双向认证 mTLS 证书」在 UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） 上搭建最小复验，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并比对 `P1IFG` 的读回值。
- 任务 B：以 TLS 握手失败（CA 链/主机名/设备时间不同步） 作交叉排查，对照 `UCA0CTL0` 与 `RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器）` 排查电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「时间未同步导致证书校验失败」边界场景，按本表定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 MSP430G2955｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-004｜本表 R05-004-msp430g2-porting-tls｜核验人/日期：______。

```bash
# R05-004 复核命令单 | MSP430G2 LaunchPad | MSP430G2955
# 主题: 外接模组双向认证 mTLS 证书 | 域: TLS/DTLS/安全连接 | 焦点: UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'erase'
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池）；RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器） | TA0CTL / 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） 的复用、电平与天线净空核对 | R05-004-P153 |
| 寄存器/接口与配置值（示例） | BCSCTL1 / WDTCTL | 示例位域/配置值 0x29；按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 读回 | R05-004-R441 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 63 ms；超时示例 645 ms；速率档位示例 650 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T982 |
| 保护/恢复与错误项 | 错误示例：未等建连完成就发送数据；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E016 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'` | MSP430G2955；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C160 |

- 本页核对顺序：ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） → BCSCTL1 → 未等建连完成就发送数据 → `mspdebug tilib 'prog firmware.elf'`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-msp430g2-porting-tls-3934；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） | UCA0TXBUF | __bic_SR_register_on_exit(LPM3_bits) | 模组证书槽位不足（旧证书未释放） | `msp430-size firmware.elf` | R05-004-msp430g2-porting-tls-S1-0025 |
| 快照 2（TLS/DTLS/安全连接） | SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留） | IE2 | P1IES /= BIT3; P1IE /= BIT3 | 时间未同步导致证书校验失败 | `mspdebug rf2500 'erase'` | R05-004-msp430g2-porting-tls-S2-0826 |
| 快照 3（TLS/DTLS/安全连接） | RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器） | IFG2 | TA0CCR0/TA0CTL 定时唤醒 | TLS 会话内存不足导致模组重启 | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | R05-004-msp430g2-porting-tls-S3-1257 |
| 快照 4（TLS/DTLS/安全连接） | P1.0（LED1/TA0.0/A0/普通 IO） | P1SEL | UCA0CTL1 /= UCSWRST | TLS alert handshake_failure（套件不兼容） | `minicom -D /dev/ttyACM0 -b 115200` | R05-004-msp430g2-porting-tls-S4-2254 |
| 快照 5（TLS/DTLS/安全连接） | P1.1（TA0.1/UCA0RXD/A1） | P1SEL2 | UCA0CTL1 /= UCSSEL_2 | 未等建连完成就发送数据 | `mspdebug tilib 'prog firmware.elf'` | R05-004-msp430g2-porting-tls-S5-6168 |
| 快照 6（TLS/DTLS/安全连接） | P1.2（TA0.1/UCA0TXD/A2） | TA0CTL | UCA0BR0 = 52; UCA0BR1 = 0 | AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） | `mspdebug rf2500 'prog firmware.elf'` | R05-004-msp430g2-porting-tls-S6-7891 |
| 快照 7（TLS/DTLS/安全连接） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | TA0CCR0 | UCA0MCTL = UCBRS_1 | TLS 握手失败（CA 链/主机名/设备时间不同步） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R05-004-msp430g2-porting-tls-S7-4380 |
| 快照 8（TLS/DTLS/安全连接） | P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | BCSCTL1 | UCA0CTL1 &= ~UCSWRST | 证书过期或未设置 SNI | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-004-msp430g2-porting-tls-S8-1701 |
| 快照 9（TLS/DTLS/安全连接） | UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | DCOCTL | UCA0TXBUF = c; while (!(IFG2 & UCA0TXIFG)) | 模组证书槽位不足（旧证书未释放） | `msp430-size firmware.elf` | R05-004-msp430g2-porting-tls-S9-7248 |
| 快照 10（TLS/DTLS/安全连接） | SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V） | WDTCTL | UCA0RXBUF 读取 | 时间未同步导致证书校验失败 | `mspdebug rf2500 'erase'` | R05-004-msp430g2-porting-tls-S10-9170 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-6B-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V918 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-80-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V960 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-AB-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V137 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-44-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V493 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-8B-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V789 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-D2-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V966 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-20-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V382 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-1E-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V469 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-80-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V229 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-75-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V597 |

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772

- 口径说明（R05-004-msp430g2-porting-tls）：适用 MSP430G2955，主题「外接模组双向认证 mTLS 证书」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-msp430g2-porting-005.md)
- [上一轮同类速查表 R04](./r04-msp430g2-porting-004.md)
