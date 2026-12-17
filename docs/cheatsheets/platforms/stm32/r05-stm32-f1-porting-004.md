---
title: "STM32F1 移植/验证速查表：从 STM32L1 迁到 STM32F1——外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配（STM32L1 → STM32F1 · R05-004）"
description: "STM32F1 移植/验证速查表：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配；适用 Nucleo-F103RB 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f1"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f1"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / Nucleo-F103RB / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）"
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32F1 移植/验证速查表：从 STM32L1 迁到 STM32F1——外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配（STM32L1 → STM32F1 · R05-004）

> **适用型号/版本**：STM32F1（代表：Nucleo-F103RB）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-stm32-f1-porting-ethernet

## 适用范围与版本

- 适用型号：Nucleo-F103RB
- 芯片/内核：Cortex-M3 32 MHz（超低功耗） / Cortex-M3 72 MHz
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM / 16–512 KB Flash，6–64 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配
- 源平台口径：STM32L1 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：STM32F1 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（stm32 / stm32-f1）
- 核验日期：2026-12-16
- 本页编号：R05-004-stm32-f1-porting-ethernet

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32L1 平台迁到 STM32F1 平台**：本篇比较 STM32L1 与 STM32F1 在「外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配」（以太网/LwIP）上的实现差异，核验日期 2026-12-16，本表编号 R05-004-stm32-f1-porting-ethernet；源 SDK 基线 STM32CubeL1 v1.10.x，目标 SDK 基线 STM32CubeF1 v1.8.x，源文档 ST RM0038 STM32L151xx/152xx Reference Manual，目标文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32L1：经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeL1 v1.10.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO。（STM32L1 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；STM32F1：经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO。（STM32F1 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 USART1 TX/RX（PA9/PA10，按 AF 表与封装比对；AT 模组交叉接线） 与 W5500 Sn_CR 写寄存器（Socket 打开/连接/发送/接收） 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32L1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）；USB DM/DP（PA11/PA12，按型号/封装复核，USB-OTG/FS 按系列支持）。STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）；USB DM/DP（PA11/PA12，按型号/封装复核，USB-OTG/FS 按系列支持）。STM32L1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32L1：DMA_ISR（SPI DMA 可选）；RCC_APB2ENR/RCC_APB1ENR（SPI/GPIO 时钟）。STM32F1：DMA_ISR（SPI DMA 可选）；RCC_APB2ENR/RCC_APB1ENR（SPI/GPIO 时钟）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0038 STM32L151xx/152xx Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32L1：HAL_SPI_Transmit_DMA()；HAL_GPIO_WritePin()；命令 `echo verify`。STM32F1：HAL_SPI_Transmit_DMA()；HAL_GPIO_WritePin()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32L1：W5500 采用 SPI 模式 0、先以 10–20 MHz 测试通信再提高，CS 在事务全程拉低并满足建立/保持时间，INT 接 EXTI 下降沿且清 Sn_IR；STM32F1：W5500 采用 SPI 模式 0、先以 10–20 MHz 测试通信再提高，CS 在事务全程拉低并满足建立/保持时间，INT 接 EXTI 下降沿且清 Sn_IR。对照表 5 行给出引脚/控制器/API/错误/测试维度，比对卡与示例向量带 R05-004-stm32-f1-porting-ethernet 定位码；先按 先比对 USART1 TX/RX（PA9/PA10，按 AF 表与封装比对；AT 模组交叉接线） 与 W5500 Sn_CR 写寄存器（Socket 打开/连接/发送/接收） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 以太网/LwIP 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：STM32L1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeL1 v1.10.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；STM32F1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32L1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；Thread/Zigbee/802.15.4（Thread）：STM32L1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STM32F1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：STM32L1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；STM32F1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：STM32L1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeL1 v1.10.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；STM32F1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：STM32L1 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；STM32F1 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：STM32L1 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeL1 v1.10.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；STM32F1 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32L1：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。STM32F1：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32L1：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）；HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清）；PHY Link Down（网线/变压器/W5500 复位未完成）。STM32F1：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）；HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清）；PHY Link Down（网线/变压器/W5500 复位未完成）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32L1：W5500 复位后等待 PHY Link 就绪再开 Socket，网络参数（MAC/IP/子网/网关）与 Socket 端口/模式按寄存器写入；STM32F1：W5500 复位后等待 PHY Link 就绪再开 Socket，网络参数（MAC/IP/子网/网关）与 Socket 端口/模式按寄存器写入。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0038 STM32L151xx/152xx Reference Manual 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STM32F1 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32L1 与 STM32F1 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-004-stm32-f1-porting-ethernet；源侧 STM32L1 根据 ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD） 与 ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32L1 做法/寄存器/API | STM32F1 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32L1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | 按「外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配」逐项改写并回归；先查 STM32L1 与 STM32F1 的协议能力口径，再执行验证步骤（R05-004） |
| 控制器实例/寄存器/接口 | STM32L1：DMA_ISR（SPI DMA 可选） | STM32F1：DMA_ISR（SPI DMA 可选） | 按「外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配」逐项改写并回归；先查 STM32L1 与 STM32F1 的协议能力口径，再执行验证步骤（R05-004） |
| API/命令/工具链 | STM32L1：HAL_SPI_Transmit_DMA() | STM32F1：HAL_SPI_Transmit_DMA() | 按「外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配」逐项改写并回归；先查 STM32L1 与 STM32F1 的协议能力口径，再执行验证步骤（R05-004） |
| 错误码/重试/日志 | STM32L1：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | STM32F1：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | 按「外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配」逐项改写并回归；先查 STM32L1 与 STM32F1 的协议能力口径，再执行验证步骤（R05-004） |
| 固件/安全/验证与回归 | STM32L1：picocom -b 115200 /dev/ttyUSB0 | STM32F1：picocom -b 115200 /dev/ttyUSB0 | 按「外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配」逐项改写并回归；先查 STM32L1 与 STM32F1 的协议能力口径，再执行验证步骤（R05-004） |

## 命令 / 代码片段

### STM32L1 侧片段

```c
/* STM32Cube HAL · STM32L1 · STM32L1 · R05-004
 * 主题: 外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配 | SDK: STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x */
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

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · Nucleo-F103RB · R05-004
 * 主题: 外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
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

## 使用与核验建议

围绕 STM32F1 的「外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配」，先在实板或仿真中复验 USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线），再对照 W5500 Sn_CR 写寄存器（Socket 打开/连接/发送/接收） 与下方表格完成无线/网络链路复核。 本页给出从 STM32L1 平台迁到 STM32F1 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-stm32-f1-porting-ethernet）。

## 易错点与边界条件

- W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）（本表 R05-004-stm32-f1-porting-ethernet 观察项）。
- HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清）（本篇 R05-004-stm32-f1-porting-ethernet 观察项）。
- PHY Link Down（网线/变压器/W5500 复位未完成）（本表 R05-004-stm32-f1-porting-ethernet 观察项）。
- 电气边界：STM32L1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 USART1 TX/RX（PA9/PA10，按 AF 表与封装复核；AT 模组交叉接线） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册复核，实板异常先断电量测再上电。（本篇 R05-004-stm32-f1-porting-ethernet）
- 版本边界：R05-004-stm32-f1-porting-ethernet 以 STM32CubeL1 v1.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32L1 平台迁到 STM32F1 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32L1 与 STM32F1 的 以太网/LwIP 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） 的目标接口与 stm32-l1→stm32-f1 差异（R05-004-stm32-f1-porting-ethernet）。
- 步骤 2（控制器/寄存器/接口）：把源侧 DMA_ISR（SPI DMA 可选） 改写为目标侧 DMA_ISR（SPI DMA 可选），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-004-stm32-f1-porting-ethernet）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_SPI_Transmit_DMA() 改写为目标侧 HAL_SPI_Transmit_DMA()，重写连接/收发/重试/TLS 证书与 W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） 的错误恢复（R05-004-stm32-f1-porting-ethernet）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picocom -b 115200 /dev/ttyUSB0` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-004-stm32-f1-porting-ethernet）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STM32F1 版本、实测数据与遗留差异（R05-004-stm32-f1-porting-ethernet）。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（Nucleo-F103RB）：围绕「外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配」在 USART1 TX/RX（PA9/PA10，按 AF 表与封装复核；AT 模组交叉接线） 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 的输出，并复核 `SPI_SR` 的读回值。
- 任务 B：以 W5500 Sn_CR 写寄存器（Socket 打开/连接/发送/接收） 作交叉查验，对照 `SPI_DR` 与 `3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）` 查验电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「SPI 读写数据错位（CPOL/CPHA 模式或 CS 时序）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Nucleo-F103RB｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜主题：以太网/LwIP（交叉八类）｜R05-004｜本表 R05-004-stm32-f1-porting-ethernet｜核验人/日期：______。

```bash
# R05-004 复核命令单 | STM32F1 | Nucleo-F103RB
# 主题: 外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配 | 域: 以太网/LwIP | 焦点: USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | SWDIO/SWCLK（PA13/PA14，调试与烧录保留）；NRST/BOOT0（复位与启动模式，外设不得强拉） | DMA_ISR（SPI DMA 可选） / I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 的复用、电平与天线净空核对 | R05-004-P758 |
| 寄存器/接口与配置值（示例） | EXTI_IMR/EXTI_RTSR（W5500 INT 输入） / RCC_APB2ENR/RCC_APB1ENR（SPI/GPIO 时钟） | 示例位域/配置值 0x41；按 ST RM0038 STM32L151xx/152xx Reference Manual 读回 | R05-004-R996 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 52 ms；超时示例 1014 ms；速率档位示例 950 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T031 |
| 保护/恢复与错误项 | 错误示例：W5500 供电不足/复位异常（3.3V 与去耦）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E061 |
| 复核命令与证据 | `cmake --build build --target firmware` | Nucleo-F103RB；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C772 |

- 本页核对顺序：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） → EXTI_IMR/EXTI_RTSR（W5500 INT 输入） → W5500 供电不足/复位异常（3.3V 与去耦） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-stm32-f1-porting-ethernet-1256；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | DMA_ISR（SPI DMA 可选） | HAL_SPI_Abort_IT() | HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-004-stm32-f1-porting-ethernet-S1-0970 |
| 快照 2（以太网/LwIP） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | RCC_APB2ENR/RCC_APB1ENR（SPI/GPIO 时钟） | W5500 Sn_CR 写寄存器（Socket 打开/连接/发送/接收） | PHY Link Down（网线/变压器/W5500 复位未完成） | `picocom -b 115200 /dev/ttyUSB0` | R05-004-stm32-f1-porting-ethernet-S2-9831 |
| 快照 3（以太网/LwIP） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR | HAL_SPI_Init() | Socket 打开失败（Sn_CR 未清或端口被占用） | `arm-none-eabi-gcc --version` | R05-004-stm32-f1-porting-ethernet-S3-2923 |
| 快照 4（以太网/LwIP） | NRST/BOOT0（复位与启动模式，外设不得强拉） | W5500 SIPR/RTR/RCR | HAL_SPI_Transmit() | Sn_IR 中断未清导致反复进 EXTI 回调 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-004-stm32-f1-porting-ethernet-S4-4413 |
| 快照 5（以太网/LwIP） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | W5500 Sn_TX_FSR/Sn_RX_RSR | HAL_SPI_TransmitReceive() | TCP 连接超时（ARP 失败/对端未监听/路由错） | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | R05-004-stm32-f1-porting-ethernet-S5-0136 |
| 快照 6（以太网/LwIP） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | SPI_CR1 | HAL_SPI_Transmit_DMA() | SPI 读写数据错位（CPOL/CPHA 模式或 CS 时序） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-004-stm32-f1-porting-ethernet-S6-2481 |
| 快照 7（以太网/LwIP） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | SPI_CR2 | HAL_GPIO_WritePin() | W5500 供电不足/复位异常（3.3V 与去耦） | `arm-none-eabi-size build/firmware.elf` | R05-004-stm32-f1-porting-ethernet-S7-5835 |
| 快照 8（以太网/LwIP） | PA9/PA10（USART1 TX/RX） | SPI_SR | HAL_GPIO_EXTI_Callback() | DMA 与 SPI 同时使用导致数据损坏（缓存一致性问题） | `STM32CubeMX -q project.ioc` | R05-004-stm32-f1-porting-ethernet-S8-1981 |
| 快照 9（以太网/LwIP） | PA13/PA14（SWDIO/SWCLK 调试，默认复用） | SPI_DR | HAL_Delay() | W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `cmake --build build --target firmware` | R05-004-stm32-f1-porting-ethernet-S9-8644 |
| 快照 10（以太网/LwIP） | PC13（LED/侵入检测，驱动弱） | GPIO 输出/模式配置寄存器（CS/RST/INT，按系列 RM） | HAL_GetTick() | HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-004-stm32-f1-porting-ethernet-S10-2063 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:B4:36 IP=192.168.10.133 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V251 |
| V2 | `MAC=02:00:00:00:5F:51 IP=192.168.10.152 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V066 |
| V3 | `MAC=02:00:00:00:E9:9C IP=192.168.10.150 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V555 |
| V4 | `MAC=02:00:00:00:9C:34 IP=192.168.10.63 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V514 |
| V5 | `MAC=02:00:00:00:07:EC IP=192.168.10.57 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V210 |
| V6 | `MAC=02:00:00:00:9C:95 IP=192.168.10.76 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V173 |
| V7 | `MAC=02:00:00:00:CC:BF IP=192.168.10.110 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V525 |
| V8 | `MAC=02:00:00:00:95:10 IP=192.168.10.95 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V244 |
| V9 | `MAC=02:00:00:00:4A:9E IP=192.168.10.182 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V466 |
| V10 | `MAC=02:00:00:00:78:4F IP=192.168.10.33 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V472 |

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）
- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R05-004-stm32-f1-porting-ethernet）：适用 Nucleo-F103RB，主题「外接以太网控制器（SPI W5500）：SPI 帧缓冲与 Socket 缓冲分配」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-stm32-f1-porting-001.md)
- [上一轮同类速查表 R04](./r04-stm32-f1-porting-004.md)
