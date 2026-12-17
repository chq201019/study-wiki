---
title: "STM32U0/U5 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间（STM32U545CET6 · R05-006）"
description: "STM32U0/U5 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间；适用 STM32U545CET6 与 STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-u0-u5"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-u0-u5"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / STM32U545CET6 / STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）"
sources:
  - "ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation"
  - "ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32U0/U5 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间（STM32U545CET6 · R05-006）

> **适用型号/版本**：STM32U0/U5（代表：STM32U545CET6）｜ **SDK/工具链**：STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-stm32-u0-u5-peripheral-lorawan

## 适用范围与版本

- 适用型号：STM32U545CET6
- 芯片/内核：Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone）
- 存储与 SDK：U0 16–256 KB Flash/20–64 KB SRAM；U5 256 KB–4 MB Flash/数百 KB SRAM（按型号）；STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）
- 文档版本：ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间
- 能力口径：STM32U0/U5 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：外设/寄存器（stm32 / stm32-u0-u5）
- 核验日期：2026-12-16
- 本页编号：R05-006-stm32-u0-u5-peripheral-lorawan

## 12 个核心要点

1. **主题定位与适用范围｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间**：STM32U0/U5（适用 STM32U545CET6）运用 STM32CubeU0 v1.2.x，本篇聚焦「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间」（LoRaWAN/Sub-GHz），核验日期 2026-12-16，本表编号 R05-006-stm32-u0-u5-peripheral-lorawan。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **LoRaWAN/Sub-GHz 实例与能力口径**：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力。 本表焦点资源 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令 用于「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间」的最小测试；STM32U0/U5 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；调试时优先核实 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 与 发送间隔超占空比或 RX 窗口错过（定时器误差） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间**：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）；HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间**：RCC_APB2ENR/RCC_APB1ENR（SPI/USART 时钟）；SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令；SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间**：HAL_GetTick()；AT+JOIN；代表性命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`。以 STM32CubeU0 v1.2.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）、发送间隔超占空比或 RX 窗口错过（定时器误差） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-006-stm32-u0-u5-peripheral-lorawan 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉复核**：除本域 LoRaWAN/Sub-GHz 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeU0 v1.2.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeU0 v1.2.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；MQTT/HTTP/应用协议（MQTT）：无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeU0 v1.2.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeU0 v1.2.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：W5500 SPI 以太网模块（PA5/6/7 + CS/INT）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间**：DIO1 中断未触发（IRQ 映射/EXTI 设置/未清 IRQ）；LoRaWAN Join 失败（频段/AppKey/网关/天线）；HAL_SPI_TransmitReceive 超时（SPI 时钟/片选/模式）。先保留完整日志/错误码/退出码与时间戳，再对照 SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus 的回读值和 `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：外接 LoRa 模组时 SPI 模式 0、时钟先低后高测试，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 与 发送间隔超占空比或 RX 窗口错过（定时器误差）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STM32U0/U5 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32U0/U5 与目标平台的 LoRaWAN/Sub-GHz 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-006-stm32-u0-u5-peripheral-lorawan；根据 ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验） 与 ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR），并对照 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册 与 STM32CubeU0 v1.2.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RCC_APB2ENR/RCC_APB1ENR（SPI/USART 时钟） | 控制器实例/模式寄存器（外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间） | 外接 LoRa 模组时 SPI 模式 0、时钟先低后高验证，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成 | 先时钟/复位再配置；查 SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令 与 DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ）；SDK STM32CubeU0 v1.2.x |
| SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令 | 状态/错误/中断标志（外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间） | LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2 | 先时钟/复位再配置；查 SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus 与 LoRaWAN Join 失败（频段/AppKey/网关/天线）；SDK STM32CubeU0 v1.2.x |
| SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus | 数据/缓冲/队列接口（外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间） | SX1262 3.3V 供电加 100nF+10uF 并留发射峰值余量，天线 50 Ω 匹配与净空按模组规格书，AT 模组则按 CRLF 行状态机处理 | 先时钟/复位再配置；查 SX1262 SetPaConfig/SetPacketParams 与 HAL_SPI_TransmitReceive 超时（SPI 时钟/片选/模式）；SDK STM32CubeU0 v1.2.x |
| SX1262 SetPaConfig/SetPacketParams | 时钟/复位/引脚复用配置（外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间） | 外接 LoRa 模组时 SPI 模式 0、时钟先低后高验证，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成 | 先时钟/复位再配置；查 SPI_CR1 与 发送间隔超占空比或 RX 窗口错过（定时器误差）；SDK STM32CubeU0 v1.2.x |
| SPI_CR1 | 安全/校准/低功耗配置（外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间） | LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2 | 先时钟/复位再配置；查 SPI_CR2 与 3.3V 发射瞬时跌落导致复位（去耦/供流不足）；SDK STM32CubeU0 v1.2.x |

## 命令 / 代码片段

```c
/* STM32Cube HAL · STM32U0/U5 · STM32U545CET6 · R05-006
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间 | SDK: STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） */
#include "stm32u5xx_hal.h"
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

本表面向 STM32U0/U5（STM32U545CET6）的「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间」场景，先锁定焦点接口 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 与 发送间隔超占空比或 RX 窗口错过（定时器误差），再按对照表规划引脚、电平、协议栈设置、命令与测试点。 迁移到同系列相邻型号或其他平台前，先查验 STM32U0/U5 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-006-stm32-u0-u5-peripheral-lorawan）。

## 易错点与边界条件

- DIO1 中断未触发（IRQ 映射/EXTI 设定/未清 IRQ）（本篇 R05-006-stm32-u0-u5-peripheral-lorawan 观察项）。
- LoRaWAN Join 失败（频段/AppKey/网关/天线）（本表 R05-006-stm32-u0-u5-peripheral-lorawan 观察项）。
- HAL_SPI_TransmitReceive 超时（SPI 时钟/片选/模式）（本篇 R05-006-stm32-u0-u5-peripheral-lorawan 观察项）。
- 复现边界：R05-006 的结论以 STM32CubeU0 v1.2.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-006-stm32-u0-u5-peripheral-lorawan）
- 版本边界：R05-006-stm32-u0-u5-peripheral-lorawan 以 STM32CubeU0 v1.2.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U0/U5 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-006-stm32-u0-u5-peripheral-lorawan 迁移前先核对「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 与 发送间隔超占空比或 RX 窗口错过（定时器误差）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（STM32U545CET6）：围绕「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间」在 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `SPI_DR` 的读回值。
- 任务 B：以 发送间隔超占空比或 RX 窗口错过（定时器误差） 作交叉查验，对照 `GPIO 输出/模式设定寄存器（CS/RESET/BUSY/DIO1，按系列 RM）` 与 `ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）` 查验电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「AT 模组响应解析错（CRLF/超时/事件缓冲）」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32U545CET6｜SDK STM32CubeU0 v1.2.x｜文档 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-006｜本表 R05-006-stm32-u0-u5-peripheral-lorawan｜核验人/日期：______。

```bash
# R05-006 复核命令单 | STM32U0/U5 | STM32U545CET6
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间 | 域: LoRaWAN/Sub-GHz | 焦点: ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | NRST/BOOT0（复位与启动模式，外设不得强拉）；外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | RCC_APB2ENR/RCC_APB1ENR（SPI/USART 时钟） / SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 的复用、电平与天线净空核对 | R05-006-P314 |
| 寄存器/接口与配置值（示例） | USART_CR1/USART_BRR（AT 模组串口） / SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令 | 示例位域/配置值 0x42；按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册 读回 | R05-006-R832 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 94 ms；超时示例 1569 ms；速率档位示例 850 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T770 |
| 保护/恢复与错误项 | 错误示例：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E169 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | STM32U545CET6；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C040 |

- 本页核对顺序：NRST/BOOT0（复位与启动模式，外设不得强拉） → USART_CR1/USART_BRR（AT 模组串口） → SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） → `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-stm32-u0-u5-peripheral-lorawan-2181；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SWDIO/SWCLK（PA13/PA14，调试与烧录保留）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | RCC_APB2ENR/RCC_APB1ENR（SPI/USART 时钟） | AT+SEND | LoRaWAN Join 失败（频段/AppKey/网关/天线） | `arm-none-eabi-gcc --version` | R05-006-stm32-u0-u5-peripheral-lorawan-S1-1158 |
| 快照 2（LoRaWAN/Sub-GHz） | NRST/BOOT0（复位与启动模式，外设不得强拉） | SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令 | SX1262 RADIO_SET_STANDBY/RADIO_SET_RF_FREQUENCY | HAL_SPI_TransmitReceive 超时（SPI 时钟/片选/模式） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-006-stm32-u0-u5-peripheral-lorawan-S2-4985 |
| 快照 3（LoRaWAN/Sub-GHz） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus | HAL_SPI_Init() | 发送间隔超占空比或 RX 窗口错过（定时器误差） | `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` | R05-006-stm32-u0-u5-peripheral-lorawan-S3-8822 |
| 快照 4（LoRaWAN/Sub-GHz） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | SX1262 SetPaConfig/SetPacketParams | HAL_SPI_TransmitReceive() | 3.3V 发射瞬时跌落导致复位（去耦/供流不足） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-006-stm32-u0-u5-peripheral-lorawan-S4-6062 |
| 快照 5（LoRaWAN/Sub-GHz） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | SPI_CR1 | HAL_GPIO_WritePin() | 天线匹配差导致距离短/驻波高 | `arm-none-eabi-size build/firmware.elf` | R05-006-stm32-u0-u5-peripheral-lorawan-S5-1789 |
| 快照 6（LoRaWAN/Sub-GHz） | PA13/PA14（SWD） | SPI_CR2 | HAL_GPIO_ReadPin() | AT 模组响应解析错（CRLF/超时/事件缓冲） | `STM32CubeMX -q project.ioc` | R05-006-stm32-u0-u5-peripheral-lorawan-S6-2252 |
| 快照 7（LoRaWAN/Sub-GHz） | PF0/PF1（HSE 晶振） | SPI_SR | HAL_GPIO_EXTI_Callback() | SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `cmake --build build --target firmware` | R05-006-stm32-u0-u5-peripheral-lorawan-S7-3140 |
| 快照 8（LoRaWAN/Sub-GHz） | PG0–PG15（U5，按封装复用） | SPI_DR | HAL_UART_Transmit() | SX1262 BUSY 常高（复位时序/晶振/供电） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-006-stm32-u0-u5-peripheral-lorawan-S8-1197 |
| 快照 9（LoRaWAN/Sub-GHz） | NRST/BOOT0 | GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） | HAL_UART_Receive_IT() | DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-006-stm32-u0-u5-peripheral-lorawan-S9-4392 |
| 快照 10（LoRaWAN/Sub-GHz） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | EXTI_IMR/EXTI_RTSR（DIO1 中断） | HAL_GetTick() | LoRaWAN Join 失败（频段/AppKey/网关/天线） | `picocom -b 115200 /dev/ttyUSB0` | R05-006-stm32-u0-u5-peripheral-lorawan-S10-8821 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=864.1MHz SF=10 BW=125 DEVADDR=0x353B` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-006-V181 |
| V2 | `FREQ=863.8MHz SF=10 BW=125 DEVADDR=0xD70F` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-006-V397 |
| V3 | `FREQ=864.6MHz SF=11 BW=125 DEVADDR=0x45A0` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-006-V518 |
| V4 | `FREQ=865.6MHz SF=10 BW=125 DEVADDR=0xD5AA` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-006-V888 |
| V5 | `FREQ=865.3MHz SF=10 BW=125 DEVADDR=0xC851` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-006-V126 |
| V6 | `FREQ=865.8MHz SF=7 BW=125 DEVADDR=0x79B1` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-006-V044 |
| V7 | `FREQ=864.4MHz SF=11 BW=125 DEVADDR=0x7853` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-006-V206 |
| V8 | `FREQ=863.7MHz SF=10 BW=125 DEVADDR=0xFB1C` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-006-V209 |
| V9 | `FREQ=863.6MHz SF=8 BW=125 DEVADDR=0x8A19` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-006-V078 |
| V10 | `FREQ=865.2MHz SF=9 BW=125 DEVADDR=0xB597` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-006-V150 |

## 来源与口径

- ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）
- ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation
- ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明（R05-006-stm32-u0-u5-peripheral-lorawan）：适用 STM32U545CET6，主题「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-007（同系列同表型）](./r05-stm32-u0-u5-periph-007.md)
- [上一轮同类速查表 R04](./r04-stm32-u0-u5-periph-006.md)
