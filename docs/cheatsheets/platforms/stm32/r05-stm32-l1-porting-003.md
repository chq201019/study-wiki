---
title: "STM32L1 移植/验证速查表：从 STM32G0 迁到 STM32L1——外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端（STM32G0 → STM32L1 · R05-003）"
description: "STM32L1 移植/验证速查表：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端；适用 Nucleo-L152RE 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l1"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-l1"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L1 / Nucleo-L152RE / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32L1 移植/验证速查表：从 STM32G0 迁到 STM32L1——外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端（STM32G0 → STM32L1 · R05-003）

> **适用型号/版本**：STM32L1（代表：Nucleo-L152RE）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-stm32-l1-porting-ethernet

## 适用范围与版本

- 适用型号：Nucleo-L152RE
- 芯片/内核：Cortex-M0+ 64 MHz / Cortex-M3 32 MHz（超低功耗）
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM / 32–512 KB Flash，10–80 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册 / ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端
- 源平台口径：STM32G0 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：STM32L1 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（stm32 / stm32-l1）
- 核验日期：2026-12-16
- 本页编号：R05-003-stm32-l1-porting-ethernet

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32G0 平台迁到 STM32L1 平台**：本页比较 STM32G0 与 STM32L1 在「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」（以太网/LwIP）上的实现差异，核验日期 2026-12-16，本表编号 R05-003-stm32-l1-porting-ethernet；源 SDK 基线 STM32CubeG0 v1.6.x，目标 SDK 基线 STM32CubeL1 v1.10.x，源文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual，目标文档 ST RM0038 STM32L151xx/152xx Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32G0：经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeG0 v1.6.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO。（STM32G0 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；STM32L1：经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeL1 v1.10.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO。（STM32L1 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 USART1 TX/RX（PA9/PA10，按 AF 表与封装复核；AT 模组交叉接线） 与 W5500 Sn_CR 写寄存器（Socket 打开/连接/发送/接收） 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32G0：PD0/PD1（HSE）；PF0/PF1（HSE 晶振部分封装）。STM32L1：PB12–PB15（SPI2 与普通 IO，按 AF 表）；PC13–PC15（RTC/侵入/LED，驱动弱）。STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32G0：EXTI_IMR/EXTI_RTSR（W5500 INT 输入）；DMA_ISR（SPI DMA 可选）。STM32L1：EXTI_IMR/EXTI_RTSR（W5500 INT 输入）；DMA_ISR（SPI DMA 可选）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32G0：HAL_SPI_Transmit_DMA()；HAL_GPIO_WritePin()；命令 `echo verify`。STM32L1：HAL_SPI_Transmit_DMA()；HAL_GPIO_WritePin()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32G0：W5500 复位后等待 PHY Link 就绪再开 Socket，网络参数（MAC/IP/子网/网关）与 Socket 端口/模式按寄存器写入；STM32L1：W5500 复位后等待 PHY Link 就绪再开 Socket，网络参数（MAC/IP/子网/网关）与 Socket 端口/模式按寄存器写入。对照表 5 行给出引脚/控制器/API/错误/测试维度，查验卡与示例向量带 R05-003-stm32-l1-porting-ethernet 定位码；先按 设置前查验 USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线） 与 W5500 Sn_CR 写寄存器（Socket 打开/连接/发送/接收） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 以太网/LwIP 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：STM32G0 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeG0 v1.6.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；STM32L1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeL1 v1.10.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32G0 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；STM32L1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；Thread/Zigbee/802.15.4（Thread）：STM32G0 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STM32L1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：STM32G0 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；STM32L1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：STM32G0 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeG0 v1.6.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；STM32L1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeL1 v1.10.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：STM32G0 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；STM32L1 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：STM32G0 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeG0 v1.6.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；STM32L1 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeL1 v1.10.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32G0：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。STM32L1：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32G0：HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清）；PHY Link Down（网线/变压器/W5500 复位未完成）；Socket 打开失败（Sn_CR 未清或端口被占用）。STM32L1：HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清）；PHY Link Down（网线/变压器/W5500 复位未完成）；Socket 打开失败（Sn_CR 未清或端口被占用）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32G0：SPI 走线短并共地，3.3V 电源加 100nF+10uF 去耦；STM32L1：SPI 走线短并共地，3.3V 电源加 100nF+10uF 去耦。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STM32L1 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 STM32G0 与 STM32L1 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-003-stm32-l1-porting-ethernet；源侧 STM32G0 根据 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STM32L1 根据 ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD） 与 ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32G0 做法/寄存器/API | STM32L1 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32G0：PD0/PD1（HSE） | STM32L1：PB12–PB15（SPI2 与普通 IO，按 AF 表） | 按「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」逐项改写并回归；先查 STM32G0 与 STM32L1 的协议能力口径，再执行验证步骤（R05-003） |
| 控制器实例/寄存器/接口 | STM32G0：EXTI_IMR/EXTI_RTSR（W5500 INT 输入） | STM32L1：EXTI_IMR/EXTI_RTSR（W5500 INT 输入） | 按「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」逐项改写并回归；先查 STM32G0 与 STM32L1 的协议能力口径，再执行验证步骤（R05-003） |
| API/命令/工具链 | STM32G0：HAL_SPI_Transmit_DMA() | STM32L1：HAL_SPI_Transmit_DMA() | 按「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」逐项改写并回归；先查 STM32G0 与 STM32L1 的协议能力口径，再执行验证步骤（R05-003） |
| 错误码/重试/日志 | STM32G0：HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清） | STM32L1：HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清） | 按「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」逐项改写并回归；先查 STM32G0 与 STM32L1 的协议能力口径，再执行验证步骤（R05-003） |
| 固件/安全/验证与回归 | STM32G0：picocom -b 115200 /dev/ttyUSB0 | STM32L1：picocom -b 115200 /dev/ttyUSB0 | 按「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」逐项改写并回归；先查 STM32G0 与 STM32L1 的协议能力口径，再执行验证步骤（R05-003） |

## 命令 / 代码片段

### STM32G0 侧片段

```c
/* STM32Cube HAL · STM32G0 · STM32G0 · R05-003
 * 主题: 外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端 | SDK: STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x */
#include "stm32g0xx_hal.h"
static uint8_t tx[8] = {0x01, 0x02, 0x03, 0x04, 0x00, 0x00, 0x00, 0x00};
void r05_w5500_spi(SPI_HandleTypeDef *hspi) {
    /* 外接 W5500：SPI 模式 0，CS 独立 GPIO 并在事务全程拉低；先读版本寄存器 */
    HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
    HAL_SPI_Transmit(hspi, tx, sizeof(tx), 100);
    HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
    /* INT 接 EXTI 并清 Sn_IR；SPI 回读为 0x00/0xFF 先查 MISO/CS/电平/供电（SPI_CR1） */
}
```

### STM32L1 侧片段

```c
/* STM32Cube HAL · STM32L1 · Nucleo-L152RE · R05-003
 * 主题: 外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端 | SDK: STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x */
#include "stm32l1xx_hal.h"
static uint8_t tx[8] = {0x01, 0x02, 0x03, 0x04, 0x00, 0x00, 0x00, 0x00};
void r05_w5500_spi(SPI_HandleTypeDef *hspi) {
    /* 外接 W5500：SPI 模式 0，CS 独立 GPIO 并在事务全程拉低；先读版本寄存器 */
    HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
    HAL_SPI_Transmit(hspi, tx, sizeof(tx), 100);
    HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
    /* INT 接 EXTI 并清 Sn_IR；SPI 回读为 0x00/0xFF 先查 MISO/CS/电平/供电（SPI_CR1） */
}
```

## 使用与核验建议

围绕 STM32L1 的「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」，先在实板或仿真中测试 USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线），再对照 W5500 Sn_CR 写寄存器（Socket 打开/连接/发送/接收） 与下方表格完成无线/网络链路复核。 本页给出从 STM32G0 平台迁到 STM32L1 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-stm32-l1-porting-ethernet）。

## 易错点与边界条件

- HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清）（本表 R05-003-stm32-l1-porting-ethernet 观察项）。
- PHY Link Down（网线/变压器/W5500 复位未完成）（本表 R05-003-stm32-l1-porting-ethernet 观察项）。
- Socket 打开失败（Sn_CR 未清或端口被占用）（本表 R05-003-stm32-l1-porting-ethernet 观察项）。
- 电气边界：STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 USART1 TX/RX（PA9/PA10，按 AF 表与封装比对；AT 模组交叉接线） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册比对，实板异常先断电量测再上电。（本篇 R05-003-stm32-l1-porting-ethernet）
- 版本边界：R05-003-stm32-l1-porting-ethernet 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G0 平台迁到 STM32L1 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32G0 与 STM32L1 的 以太网/LwIP 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） 的目标接口与 stm32-g0→stm32-l1 差异（R05-003-stm32-l1-porting-ethernet）。
- 步骤 2（控制器/寄存器/接口）：把源侧 EXTI_IMR/EXTI_RTSR（W5500 INT 输入） 改写为目标侧 EXTI_IMR/EXTI_RTSR（W5500 INT 输入），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-003-stm32-l1-porting-ethernet）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_SPI_Transmit_DMA() 改写为目标侧 HAL_SPI_Transmit_DMA()，重写连接/收发/重试/TLS 证书与 HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清） 的错误恢复（R05-003-stm32-l1-porting-ethernet）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picocom -b 115200 /dev/ttyUSB0` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-003-stm32-l1-porting-ethernet）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STM32L1 版本、实测数据与遗留差异（R05-003-stm32-l1-porting-ethernet）。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（Nucleo-L152RE）：围绕「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」在 USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线） 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 的输出，并查验 `SPI_CR2` 的读回值。
- 任务 B：以 W5500 Sn_CR 写寄存器（Socket 打开/连接/发送/接收） 作交叉排查，对照 `SPI_SR` 与 `I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）` 排查电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「W5500 供电不足/复位异常（3.3V 与去耦）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Nucleo-L152RE｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：以太网/LwIP（交叉八类）｜R05-003｜本表 R05-003-stm32-l1-porting-ethernet｜核验人/日期：______。

```bash
# R05-003 复核命令单 | STM32L1 | Nucleo-L152RE
# 主题: 外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端 | 域: 以太网/LwIP | 焦点: USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）
openocd -f interface/stlink.cfg -f target/stm32l1.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）；SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | EXTI_IMR/EXTI_RTSR（W5500 INT 输入） / PB12–PB15（SPI2 与普通 IO，按 AF 表） 的复用、电平与天线净空核对 | R05-003-P257 |
| 寄存器/接口与配置值（示例） | GPIO 输出/模式配置寄存器（CS/RST/INT，按系列 RM） / DMA_ISR（SPI DMA 可选） | 示例位域/配置值 0x48；按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 读回 | R05-003-R049 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 30 ms；超时示例 636 ms；速率档位示例 100 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T307 |
| 保护/恢复与错误项 | 错误示例：DMA 与 SPI 同时使用导致数据损坏（缓存一致性问题）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E904 |
| 复核命令与证据 | `cmake --build build --target firmware` | Nucleo-L152RE；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C740 |

- 本页核对顺序：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） → GPIO 输出/模式配置寄存器（CS/RST/INT，按系列 RM） → DMA 与 SPI 同时使用导致数据损坏（缓存一致性问题） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-stm32-l1-porting-ethernet-2310；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 PB12–PB15（SPI2 与普通 IO，按 AF 表）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | PC13–PC15（RTC/侵入/LED，驱动弱） | EXTI_IMR/EXTI_RTSR（W5500 INT 输入） | HAL_SPI_Abort_IT() | PHY Link Down（网线/变压器/W5500 复位未完成） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-003-stm32-l1-porting-ethernet-S1-8815 |
| 快照 2（以太网/LwIP） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | DMA_ISR（SPI DMA 可选） | W5500 Sn_CR 写寄存器（Socket 打开/连接/发送/接收） | Socket 打开失败（Sn_CR 未清或端口被占用） | `picocom -b 115200 /dev/ttyUSB0` | R05-003-stm32-l1-porting-ethernet-S2-2458 |
| 快照 3（以太网/LwIP） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | RCC_APB2ENR/RCC_APB1ENR（SPI/GPIO 时钟） | HAL_SPI_Init() | Sn_IR 中断未清导致反复进 EXTI 回调 | `arm-none-eabi-gcc --version` | R05-003-stm32-l1-porting-ethernet-S3-7149 |
| 快照 4（以太网/LwIP） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR | HAL_SPI_Transmit() | TCP 连接超时（ARP 失败/对端未监听/路由错） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-003-stm32-l1-porting-ethernet-S4-8455 |
| 快照 5（以太网/LwIP） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | W5500 SIPR/RTR/RCR | HAL_SPI_TransmitReceive() | SPI 读写数据错位（CPOL/CPHA 模式或 CS 时序） | `openocd -f interface/stlink.cfg -f target/stm32l1.cfg` | R05-003-stm32-l1-porting-ethernet-S5-4979 |
| 快照 6（以太网/LwIP） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | W5500 Sn_TX_FSR/Sn_RX_RSR | HAL_SPI_Transmit_DMA() | W5500 供电不足/复位异常（3.3V 与去耦） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-003-stm32-l1-porting-ethernet-S6-9550 |
| 快照 7（以太网/LwIP） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | SPI_CR1 | HAL_GPIO_WritePin() | DMA 与 SPI 同时使用导致数据损坏（缓存一致性问题） | `arm-none-eabi-size build/firmware.elf` | R05-003-stm32-l1-porting-ethernet-S7-9692 |
| 快照 8（以太网/LwIP） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | SPI_CR2 | HAL_GPIO_EXTI_Callback() | W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `STM32CubeMX -q project.ioc` | R05-003-stm32-l1-porting-ethernet-S8-1245 |
| 快照 9（以太网/LwIP） | NRST/BOOT0（复位与启动模式，外设不得强拉） | SPI_SR | HAL_Delay() | HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清） | `cmake --build build --target firmware` | R05-003-stm32-l1-porting-ethernet-S9-9538 |
| 快照 10（以太网/LwIP） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | SPI_DR | HAL_GetTick() | PHY Link Down（网线/变压器/W5500 复位未完成） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-003-stm32-l1-porting-ethernet-S10-2580 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:DA:3B IP=192.168.10.156 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V140 |
| V2 | `MAC=02:00:00:00:23:C2 IP=192.168.10.111 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V183 |
| V3 | `MAC=02:00:00:00:64:B9 IP=192.168.10.80 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V875 |
| V4 | `MAC=02:00:00:00:B0:7F IP=192.168.10.25 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V860 |
| V5 | `MAC=02:00:00:00:82:5C IP=192.168.10.206 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V776 |
| V6 | `MAC=02:00:00:00:EA:47 IP=192.168.10.203 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V278 |
| V7 | `MAC=02:00:00:00:21:8B IP=192.168.10.90 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V493 |
| V8 | `MAC=02:00:00:00:60:8E IP=192.168.10.31 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V376 |
| V9 | `MAC=02:00:00:00:D1:F8 IP=192.168.10.204 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V334 |
| V10 | `MAC=02:00:00:00:A6:A4 IP=192.168.10.71 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V135 |

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R05-003-stm32-l1-porting-ethernet）：适用 Nucleo-L152RE，主题「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-stm32-l1-porting-001.md)
- [上一轮同类速查表 R04](./r04-stm32-l1-porting-003.md)
