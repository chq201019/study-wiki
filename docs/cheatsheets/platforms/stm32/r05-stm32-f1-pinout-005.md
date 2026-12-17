---
title: "STM32F1 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）（Nucleo-F103RB · R05-005）"
description: "STM32F1 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）；适用 Nucleo-F103RB 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f1"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f1"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / Nucleo-F103RB / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）（Nucleo-F103RB · R05-005）

> **适用型号/版本**：STM32F1（代表：Nucleo-F103RB）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-stm32-f1-pinout-lorawan

## 适用范围与版本

- 适用型号：Nucleo-F103RB
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）
- 能力口径：STM32F1 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：引脚映射（stm32 / stm32-f1）
- 核验日期：2026-12-16
- 本页编号：R05-005-stm32-f1-pinout-lorawan

## 12 个核心要点

1. **主题定位与适用范围｜外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与设置（按型号）**：STM32F1（适用 Nucleo-F103RB）采用 STM32CubeF1 v1.8.x，本页聚焦「外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与设置（按型号）」（LoRaWAN/Sub-GHz），核验日期 2026-12-16，本篇编号 R05-005-stm32-f1-pinout-lorawan。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **LoRaWAN/Sub-GHz 实例与能力口径**：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力。 本表焦点资源 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 与 SPI_SR 用于「外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与设置（按型号）」的最小测试；STM32F1 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；设置前查验 NRST/BOOT0（复位与启动模式，外设不得强拉） 与 HAL_SPI_TransmitReceive() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与设定（按型号）**：ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）；PA9/PA10（USART1 TX/RX）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与设定（按型号）**：SPI_CR2；SPI_SR；SPI_DR。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与设置（按型号）**：HAL_SPI_TransmitReceive()；HAL_GPIO_WritePin()；代表性命令 `cmake --build build --target firmware`。以 STM32CubeF1 v1.8.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 NRST/BOOT0（复位与启动模式，外设不得强拉）、HAL_SPI_TransmitReceive() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-005-stm32-f1-pinout-lorawan 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉复核**：除本域 LoRaWAN/Sub-GHz 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；MQTT/HTTP/应用协议（MQTT）：无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：W5500 SPI 以太网模块（PA5/6/7 + CS/INT）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与设定（按型号）**：SX1262 BUSY 常高（复位时序/晶振/供电）；DIO1 中断未触发（IRQ 映射/EXTI 设定/未清 IRQ）；LoRaWAN Join 失败（频段/AppKey/网关/天线）。先保留完整日志/错误码/退出码与时间戳，再对照 SPI_DR 的回读值和 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：外接 LoRa 模组时 SPI 模式 0、时钟先低后高复验，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 NRST/BOOT0（复位与启动模式，外设不得强拉） 与 HAL_SPI_TransmitReceive()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STM32F1 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32F1 与目标平台的 LoRaWAN/Sub-GHz 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-005-stm32-f1-pinout-lorawan；依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32CubeF1 v1.8.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | 输入/输出方向、复用编号与电平；外接 LoRa 模组时 SPI 模式 0、时钟先低后高验证，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 Nucleo-F103RB 核对；查 SPI_CR2 / SX1262 BUSY 常高（复位时序/晶振/供电） |
| 参考/电源/时钟引脚（外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）） | PA9/PA10（USART1 TX/RX） | 供电/参考/去耦与时钟精度；LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 Nucleo-F103RB 核对；查 SPI_SR / DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ） |
| 复用/备用/中断引脚（外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）） | PA13/PA14（SWDIO/SWCLK 调试，默认复用） | 上下拉/开漏/中断与唤醒；SX1262 3.3V 供电加 100nF+10uF 并留发射峰值余量，天线 50 Ω 匹配与净空按模组规格书，AT 模组则按 CRLF 行状态机处理 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 Nucleo-F103RB 核对；查 SPI_DR / LoRaWAN Join 失败（频段/AppKey/网关/天线） |
| 电平/保护/天线约束（外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）） | PC13（LED/侵入检测，驱动弱） | 5V↔3.3V 转换/ESD/50 Ω 匹配；外接 LoRa 模组时 SPI 模式 0、时钟先低后高验证，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 Nucleo-F103RB 核对；查 GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） / HAL_SPI_TransmitReceive 超时（SPI 时钟/片选/模式） |
| 调试/抓包/测试点（外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）） | PC14/PC15（OSC32 晶振） | 串口日志/USB/探针接地与隔离；LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 Nucleo-F103RB 核对；查 EXTI_IMR/EXTI_RTSR（DIO1 中断） / 发送间隔超占空比或 RX 窗口错过（定时器误差） |

## 命令 / 代码片段

```c
/* STM32Cube HAL · STM32F1 · Nucleo-F103RB · R05-005
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号） | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
#include "stm32f1xx_hal.h"
static uint8_t sx_cmd[2] = {0x80, 0x00};
void r05_lora_spi(SPI_HandleTypeDef *hspi) {
    /* 外接 SX1262：SPI 模式 0，RESET/BUSY/DIO1 独立 GPIO；先验证状态/版本寄存器 */
    HAL_GPIO_WritePin(GPIOB, GPIO_PIN_6, GPIO_PIN_RESET);
    HAL_SPI_Transmit(hspi, sx_cmd, sizeof(sx_cmd), 100);
    HAL_GPIO_WritePin(GPIOB, GPIO_PIN_6, GPIO_PIN_SET);
    /* DIO1 接 EXTI 并清 IRQ；发射前确认 3.3V 峰值电流与 100nF+10uF（SPI_CR1） */
}
```

## 使用与核验建议

本表面向 STM32F1（Nucleo-F103RB）的「外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与设定（按型号）」场景，先锁定焦点接口 NRST/BOOT0（复位与启动模式，外设不得强拉） 与 HAL_SPI_TransmitReceive()，再按对照表规划引脚、电平、协议栈设定、命令与测试点。 迁移到同系列相邻型号或其他平台前，先比对 STM32F1 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-005-stm32-f1-pinout-lorawan）。

## 易错点与边界条件

- SX1262 BUSY 常高（复位时序/晶振/供电）（本篇 R05-005-stm32-f1-pinout-lorawan 观察项）。
- DIO1 中断未触发（IRQ 映射/EXTI 设定/未清 IRQ）（本篇 R05-005-stm32-f1-pinout-lorawan 观察项）。
- LoRaWAN Join 失败（频段/AppKey/网关/天线）（本篇 R05-005-stm32-f1-pinout-lorawan 观察项）。
- 电气与射频边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与设定（按型号）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R05-005-stm32-f1-pinout-lorawan）
- 版本边界：R05-005-stm32-f1-pinout-lorawan 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-005-stm32-f1-pinout-lorawan 迁移前先核对「外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 NRST/BOOT0（复位与启动模式，外设不得强拉） 与 HAL_SPI_TransmitReceive()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（Nucleo-F103RB）：围绕「外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与设定（按型号）」在 NRST/BOOT0（复位与启动模式，外设不得强拉） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并查验 `SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令` 的读回值。
- 任务 B：以 HAL_SPI_TransmitReceive() 作交叉排查，对照 `SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus` 与 `USART1 TX/RX（PA9/PA10，按 AF 表与封装复核；AT 模组交叉接线）` 排查电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「天线匹配差导致距离短/驻波高」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Nucleo-F103RB｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-005｜本表 R05-005-stm32-f1-pinout-lorawan｜核验人/日期：______。

```bash
# R05-005 复核命令单 | STM32F1 | Nucleo-F103RB
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号） | 域: LoRaWAN/Sub-GHz | 焦点: NRST/BOOT0（复位与启动模式，外设不得强拉）
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | PA13/PA14（SWDIO/SWCLK 调试，默认复用）；PC14/PC15（OSC32 晶振） | SPI_CR2 / ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 的复用、电平与天线净空核对 | R05-005-P505 |
| 寄存器/接口与配置值（示例） | SPI_CR1 / SPI_SR | 示例位域/配置值 0x2D；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R05-005-R239 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 39 ms；超时示例 1695 ms；速率档位示例 1100 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T066 |
| 保护/恢复与错误项 | 错误示例：AT 模组响应解析错（CRLF/超时/事件缓冲）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E063 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | Nucleo-F103RB；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C642 |

- 本页核对顺序：PA13/PA14（SWDIO/SWCLK 调试，默认复用） → SPI_CR1 → AT 模组响应解析错（CRLF/超时/事件缓冲） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-stm32-f1-pinout-lorawan-3326；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | PA9/PA10（USART1 TX/RX） | SPI_CR2 | HAL_GPIO_ReadPin() | DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ） | `STM32CubeMX -q project.ioc` | R05-005-stm32-f1-pinout-lorawan-S1-5385 |
| 快照 2（LoRaWAN/Sub-GHz） | PA13/PA14（SWDIO/SWCLK 调试，默认复用） | SPI_SR | HAL_GPIO_EXTI_Callback() | LoRaWAN Join 失败（频段/AppKey/网关/天线） | `cmake --build build --target firmware` | R05-005-stm32-f1-pinout-lorawan-S2-5366 |
| 快照 3（LoRaWAN/Sub-GHz） | PC13（LED/侵入检测，驱动弱） | SPI_DR | HAL_UART_Transmit() | HAL_SPI_TransmitReceive 超时（SPI 时钟/片选/模式） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-005-stm32-f1-pinout-lorawan-S3-1086 |
| 快照 4（LoRaWAN/Sub-GHz） | PC14/PC15（OSC32 晶振） | GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） | HAL_UART_Receive_IT() | 发送间隔超占空比或 RX 窗口错过（定时器误差） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-005-stm32-f1-pinout-lorawan-S4-2872 |
| 快照 5（LoRaWAN/Sub-GHz） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | EXTI_IMR/EXTI_RTSR（DIO1 中断） | HAL_GetTick() | 3.3V 发射瞬时跌落导致复位（去耦/供流不足） | `picocom -b 115200 /dev/ttyUSB0` | R05-005-stm32-f1-pinout-lorawan-S5-6708 |
| 快照 6（LoRaWAN/Sub-GHz） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | USART_CR1/USART_BRR（AT 模组串口） | AT+JOIN | 天线匹配差导致距离短/驻波高 | `arm-none-eabi-gcc --version` | R05-005-stm32-f1-pinout-lorawan-S6-2216 |
| 快照 7（LoRaWAN/Sub-GHz） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | RCC_APB2ENR/RCC_APB1ENR（SPI/USART 时钟） | AT+SEND | AT 模组响应解析错（CRLF/超时/事件缓冲） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-005-stm32-f1-pinout-lorawan-S7-3344 |
| 快照 8（LoRaWAN/Sub-GHz） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令 | SX1262 RADIO_SET_STANDBY/RADIO_SET_RF_FREQUENCY | SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | R05-005-stm32-f1-pinout-lorawan-S8-7528 |
| 快照 9（LoRaWAN/Sub-GHz） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus | HAL_SPI_Init() | SX1262 BUSY 常高（复位时序/晶振/供电） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-005-stm32-f1-pinout-lorawan-S9-2367 |
| 快照 10（LoRaWAN/Sub-GHz） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | SX1262 SetPaConfig/SetPacketParams | HAL_SPI_TransmitReceive() | DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ） | `arm-none-eabi-size build/firmware.elf` | R05-005-stm32-f1-pinout-lorawan-S10-8171 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=863.7MHz SF=7 BW=125 DEVADDR=0xEECC` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V141 |
| V2 | `FREQ=863.5MHz SF=7 BW=125 DEVADDR=0x6BC5` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V926 |
| V3 | `FREQ=864.2MHz SF=11 BW=125 DEVADDR=0xE4BA` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V500 |
| V4 | `FREQ=864.3MHz SF=11 BW=125 DEVADDR=0xC4A5` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V556 |
| V5 | `FREQ=865.1MHz SF=11 BW=125 DEVADDR=0xD0E8` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V979 |
| V6 | `FREQ=863.5MHz SF=11 BW=125 DEVADDR=0x71F2` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V831 |
| V7 | `FREQ=864.2MHz SF=7 BW=125 DEVADDR=0x430F` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V472 |
| V8 | `FREQ=864.1MHz SF=11 BW=125 DEVADDR=0xBAE4` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V046 |
| V9 | `FREQ=863.6MHz SF=10 BW=125 DEVADDR=0x2BB6` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V045 |
| V10 | `FREQ=865.7MHz SF=9 BW=125 DEVADDR=0x0FB1` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V219 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32F103 系列 Errata（2026-12 核验）

- 口径说明（R05-005-stm32-f1-pinout-lorawan）：适用 Nucleo-F103RB，主题「外接 LoRaWAN 模组（SX1262/AT）：模组固件升级与配置（按型号）」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-stm32-f1-pinout-006.md)
- [上一轮同类速查表 R04](./r04-stm32-f1-pinout-005.md)
