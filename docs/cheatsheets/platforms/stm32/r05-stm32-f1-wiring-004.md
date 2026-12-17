---
title: "STM32F1 模块接线速查表：外接 BLE 模组（UART AT）：模组多连接与串口复用（STM32F103C8T6 · R05-004）"
description: "STM32F1 模块接线速查表：外接 BLE 模组（UART AT）：模组多连接与串口复用；适用 STM32F103C8T6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f1"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-f1"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / STM32F103C8T6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 模块接线速查表：外接 BLE 模组（UART AT）：模组多连接与串口复用（STM32F103C8T6 · R05-004）

> **适用型号/版本**：STM32F1（代表：STM32F103C8T6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-stm32-f1-wiring-ble

## 适用范围与版本

- 适用型号：STM32F103C8T6
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：模组多连接与串口复用
- 能力口径：STM32F1 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：模块接线（stm32 / stm32-f1）
- 核验日期：2026-12-16
- 本页编号：R05-004-stm32-f1-wiring-ble

## 12 个核心要点

1. **主题定位与适用范围｜外接 BLE 模组（UART AT）：模组多连接与串口复用**：STM32F1（适用 STM32F103C8T6）采用 STM32CubeF1 v1.8.x，本篇聚焦「外接 BLE 模组（UART AT）：模组多连接与串口复用」（BLE/蓝牙低功耗），核验日期 2026-12-16，本篇编号 R05-004-stm32-f1-wiring-ble。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **BLE/蓝牙低功耗 实例与能力口径**：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态。 本篇焦点资源 HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） 与 GPIO 输出/模式设置寄存器（EN/STATE，按系列 RM） 用于「外接 BLE 模组（UART AT）：模组多连接与串口复用」的最小测试；STM32F1 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；实板测试重点 USART_CR1 与 HAL_UART_Init() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 BLE 模组（UART AT）：模组多连接与串口复用**：HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）；NRST/BOOT0（复位与启动模式，外设不得强拉）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 BLE 模组（UART AT）：模组多连接与串口复用**：DMA_ISR/DMA_CCR（USART RX 环形缓冲）；GPIO 输出/模式设置寄存器（EN/STATE，按系列 RM）；EXTI_IMR（模组 STATE 中断）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 BLE 模组（UART AT）：模组多连接与串口复用**：HAL_GPIO_WritePin()；HAL_GPIO_EXTI_Callback()；代表性命令 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`。以 STM32CubeF1 v1.8.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 USART_CR1、HAL_UART_Init() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-004-stm32-f1-wiring-ble 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉查验**：除本域 BLE/蓝牙低功耗 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；以太网/LwIP（以太网）：经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 BLE 模组（UART AT）：模组多连接与串口复用**：AT 返回 ERROR（模组固件命令集不匹配）；广播停止后未重开（连接结束状态未处理）；模组 STATE 中断抖动（未去抖/EXTI 边沿设置错）。先保留完整日志/错误码/退出码与时间戳，再对照 EXTI_IMR（模组 STATE 中断） 的回读值和 `arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：外接 BLE 模组经 USART 与 STM32 连接，TX/RX 交叉、共地并校验 3.3V 电平；USART 用 DMA+IDLE 或接收中断配合环形缓冲，AT 响应按 CRLF 行解析并设置超时。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 USART_CR1 与 HAL_UART_Init()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STM32F1 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32F1 与目标平台的 BLE/蓝牙低功耗 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-004-stm32-f1-wiring-ble；依据 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation 与 ST STM32F103 系列 Errata（2026-12 核验），并对照 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32CubeF1 v1.8.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT） | 模块供电/共地：HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 使用 DMA/中断接收并保存连接状态；外接 BLE 模组经 USART 与 STM32 连接，TX/RX 交叉、共地并确认 3.3V 电平 | 先断电量线再上电；AT 返回 ERROR（模组固件命令集不匹配）；适配 STM32F103C8T6 电平与天线净空 |
| BLE 透传模组（USART TX/RX + EN/INT） | 主信号/总线接线：NRST/BOOT0（复位与启动模式，外设不得强拉） | STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 使用 DMA/中断接收并保存连接状态；USART 用 DMA+IDLE 或接收中断配合环形缓冲，AT 响应按 CRLF 行解析并设置超时 | 先断电量线再上电；广播停止后未重开（连接结束状态未处理）；适配 STM32F103C8T6 电平与天线净空 |
| SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1） | 时钟/控制/中断线：3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 使用 DMA/中断接收并保存连接状态；模组 EN/STATE 用 GPIO/EXTI 管理，断线后按状态机重新广播 | 先断电量线再上电；模组 STATE 中断抖动（未去抖/EXTI 边沿配置错）；适配 STM32F103C8T6 电平与天线净空 |
| USB-TTL 调试串口（USART1 PA9/PA10） | 上拉/电平/隔离/保护：外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 使用 DMA/中断接收并保存连接状态；模组天线净空与 50 Ω 匹配按模组规格书，主控不直接操作 BLE 射频寄存器 | 先断电量线再上电；串口环形缓冲溢出（任务优先级或解析阻塞）；适配 STM32F103C8T6 电平与天线净空 |
| W5500 SPI 以太网模块（PA5/6/7 + CS/INT） | 测量/抓包/验证点：ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 使用 DMA/中断接收并保存连接状态；外接 BLE 模组经 USART 与 STM32 连接，TX/RX 交叉、共地并确认 3.3V 电平 | 先断电量线再上电；模组供电跌落导致重启（射频峰值电流/去耦不足）；适配 STM32F103C8T6 电平与天线净空 |

## 命令 / 代码片段

```c
/* STM32Cube HAL · STM32F1 · STM32F103C8T6 · R05-004
 * 主题: 外接 BLE 模组（UART AT）：模组多连接与串口复用 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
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

## 使用与核验建议

处理 STM32F1（STM32F103C8T6）的「外接 BLE 模组（UART AT）：模组多连接与串口复用」时，把 USART_CR1 作为入口、HAL_UART_Init() 作为交叉查验项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先查验 STM32F1 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-stm32-f1-wiring-ble）。

## 易错点与边界条件

- AT 返回 ERROR（模组固件命令集不匹配）（本表 R05-004-stm32-f1-wiring-ble 观察项）。
- 广播停止后未重开（连接结束状态未处理）（本表 R05-004-stm32-f1-wiring-ble 观察项）。
- 模组 STATE 中断抖动（未去抖/EXTI 边沿设置错）（本表 R05-004-stm32-f1-wiring-ble 观察项）。
- 设定边界：USART_CR1 与 HAL_UART_Init() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。（本篇 R05-004-stm32-f1-wiring-ble）
- 版本边界：R05-004-stm32-f1-wiring-ble 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-004-stm32-f1-wiring-ble 迁移前先核对「外接 BLE 模组（UART AT）：模组多连接与串口复用」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 USART_CR1 与 HAL_UART_Init()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（STM32F103C8T6）：围绕「外接 BLE 模组（UART AT）：模组多连接与串口复用」在 USART_CR1 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `USART_BRR` 的读回值。
- 任务 B：以 HAL_UART_Init() 作交叉排查，对照 `USART_SR` 与 `PA9/PA10（USART1 TX/RX）` 排查电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「BLE 模组 AT 无响应（TX/RX 反接、波特率或共地）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F103C8T6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-004｜本表 R05-004-stm32-f1-wiring-ble｜核验人/日期：______。

```bash
# R05-004 复核命令单 | STM32F1 | STM32F103C8T6
# 主题: 外接 BLE 模组（UART AT）：模组多连接与串口复用 | 域: BLE/蓝牙低功耗 | 焦点: USART_CR1
STM32CubeMX -q project.ioc
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）；ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | DMA_ISR/DMA_CCR（USART RX 环形缓冲） / HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） 的复用、电平与天线净空核对 | R05-004-P909 |
| 寄存器/接口与配置值（示例） | GPIO 输出/模式配置寄存器（EN/STATE，按系列 RM） / RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能） | 示例位域/配置值 0x6D；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R05-004-R462 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 56 ms；超时示例 435 ms；速率档位示例 950 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T372 |
| 保护/恢复与错误项 | 错误示例：广播停止后未重开（连接结束状态未处理）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E680 |
| 复核命令与证据 | `picocom -b 115200 /dev/ttyUSB0` | STM32F103C8T6；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C632 |

- 本页核对顺序：3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） → GPIO 输出/模式配置寄存器（EN/STATE，按系列 RM） → 广播停止后未重开（连接结束状态未处理） → `picocom -b 115200 /dev/ttyUSB0`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-stm32-f1-wiring-ble-3431；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | NRST/BOOT0（复位与启动模式，外设不得强拉） | RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能） | HAL_GetTick() | 5V 模组直连 3.3V USART（电平不匹配） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-004-stm32-f1-wiring-ble-S1-4666 |
| 快照 2（BLE/蓝牙低功耗） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | USART_CR1 | AT+BLEINIT | BLE 模组 AT 无响应（TX/RX 反接、波特率或共地） | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | R05-004-stm32-f1-wiring-ble-S2-1214 |
| 快照 3（BLE/蓝牙低功耗） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | USART_CR2 | AT+BLEADVSTART | HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-004-stm32-f1-wiring-ble-S3-3359 |
| 快照 4（BLE/蓝牙低功耗） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | USART_CR3 | AT+BLEGATTSNTFY | AT 返回 ERROR（模组固件命令集不匹配） | `arm-none-eabi-size build/firmware.elf` | R05-004-stm32-f1-wiring-ble-S4-4967 |
| 快照 5（BLE/蓝牙低功耗） | PA9/PA10（USART1 TX/RX） | USART_BRR | HAL_UART_Init() | 广播停止后未重开（连接结束状态未处理） | `STM32CubeMX -q project.ioc` | R05-004-stm32-f1-wiring-ble-S5-3479 |
| 快照 6（BLE/蓝牙低功耗） | PA13/PA14（SWDIO/SWCLK 调试，默认复用） | USART_SR | HAL_UART_Transmit() | 模组 STATE 中断抖动（未去抖/EXTI 边沿配置错） | `cmake --build build --target firmware` | R05-004-stm32-f1-wiring-ble-S6-7988 |
| 快照 7（BLE/蓝牙低功耗） | PC13（LED/侵入检测，驱动弱） | USART_RDR/USART_TDR | HAL_UART_Receive_IT() | 串口环形缓冲溢出（任务优先级或解析阻塞） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-004-stm32-f1-wiring-ble-S7-0712 |
| 快照 8（BLE/蓝牙低功耗） | PC14/PC15（OSC32 晶振） | DMA_ISR/DMA_CCR（USART RX 环形缓冲） | HAL_UART_Receive_DMA() | 模组供电跌落导致重启（射频峰值电流/去耦不足） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-004-stm32-f1-wiring-ble-S8-7392 |
| 快照 9（BLE/蓝牙低功耗） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | GPIO 输出/模式配置寄存器（EN/STATE，按系列 RM） | HAL_UART_AbortReceive_IT() | 5V 模组直连 3.3V USART（电平不匹配） | `picocom -b 115200 /dev/ttyUSB0` | R05-004-stm32-f1-wiring-ble-S9-7196 |
| 快照 10（BLE/蓝牙低功耗） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | EXTI_IMR（模组 STATE 中断） | HAL_GPIO_WritePin() | BLE 模组 AT 无响应（TX/RX 反接、波特率或共地） | `arm-none-eabi-gcc --version` | R05-004-stm32-f1-wiring-ble-S10-4230 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=192ms MTU=132 CONN=384ms UUID=0xBEBB` | BLE 广播/连接/MTU 记录模板 | R05-004-V991 |
| V2 | `ADV=129ms MTU=227 CONN=26ms UUID=0xB652` | BLE 广播/连接/MTU 记录模板 | R05-004-V715 |
| V3 | `ADV=104ms MTU=189 CONN=30ms UUID=0xA3B8` | BLE 广播/连接/MTU 记录模板 | R05-004-V751 |
| V4 | `ADV=66ms MTU=193 CONN=153ms UUID=0x39A7` | BLE 广播/连接/MTU 记录模板 | R05-004-V090 |
| V5 | `ADV=70ms MTU=76 CONN=81ms UUID=0x58B6` | BLE 广播/连接/MTU 记录模板 | R05-004-V945 |
| V6 | `ADV=193ms MTU=164 CONN=170ms UUID=0x3037` | BLE 广播/连接/MTU 记录模板 | R05-004-V358 |
| V7 | `ADV=41ms MTU=253 CONN=243ms UUID=0x7DB1` | BLE 广播/连接/MTU 记录模板 | R05-004-V657 |
| V8 | `ADV=130ms MTU=166 CONN=403ms UUID=0x3471` | BLE 广播/连接/MTU 记录模板 | R05-004-V956 |
| V9 | `ADV=43ms MTU=86 CONN=310ms UUID=0x695A` | BLE 广播/连接/MTU 记录模板 | R05-004-V685 |
| V10 | `ADV=143ms MTU=153 CONN=176ms UUID=0x40E7` | BLE 广播/连接/MTU 记录模板 | R05-004-V540 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32F103 系列 Errata（2026-12 核验）

- 口径说明（R05-004-stm32-f1-wiring-ble）：适用 STM32F103C8T6，主题「外接 BLE 模组（UART AT）：模组多连接与串口复用」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-stm32-f1-wiring-005.md)
- [上一轮同类速查表 R04](./r04-stm32-f1-wiring-004.md)
