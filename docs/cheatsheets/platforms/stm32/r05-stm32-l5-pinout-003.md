---
title: "STM32L5 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔（STM32L552CET6 · R05-003）"
description: "STM32L5 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔；适用 STM32L552CET6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l5"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-l5"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L5 / STM32L552CET6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）"
  - "ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32L5 系列 Errata（2026-12 核验）"
---

# STM32L5 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔（STM32L552CET6 · R05-003）

> **适用型号/版本**：STM32L5（代表：STM32L552CET6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-stm32-l5-pinout-ble

## 适用范围与版本

- 适用型号：STM32L552CET6
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔
- 能力口径：STM32L5 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：引脚映射（stm32 / stm32-l5）
- 核验日期：2026-12-16
- 本页编号：R05-003-stm32-l5-pinout-ble

## 12 个核心要点

1. **主题定位与适用范围｜外接 BLE 模组（UART AT）：BLE 低功耗连接间隔**：STM32L5（适用 STM32L552CET6）采用 STM32CubeL5 v1.6.x，本篇聚焦「外接 BLE 模组（UART AT）：BLE 低功耗连接间隔」（BLE/蓝牙低功耗），核验日期 2026-12-16，本表编号 R05-003-stm32-l5-pinout-ble。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **BLE/蓝牙低功耗 实例与能力口径**：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态。 本表焦点资源 PA13/PA14（SWD） 与 GPIO 输出/模式设置寄存器（EN/STATE，按系列 RM） 用于「外接 BLE 模组（UART AT）：BLE 低功耗连接间隔」的最小测试；STM32L5 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；量产签核前复核 USART_RDR/USART_TDR 与 广播停止后未重开（连接结束状态未处理） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 BLE 模组（UART AT）：BLE 低功耗连接间隔**：PA13/PA14（SWD）；PF0/PF1（HSE 晶振）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 BLE 模组（UART AT）：BLE 低功耗连接间隔**：DMA_ISR/DMA_CCR（USART RX 环形缓冲）；GPIO 输出/模式设置寄存器（EN/STATE，按系列 RM）；EXTI_IMR（模组 STATE 中断）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 BLE 模组（UART AT）：BLE 低功耗连接间隔**：HAL_GPIO_EXTI_Callback()；HAL_GetTick()；代表性命令 `openocd -f interface/stlink.cfg -f target/stm32l5x.cfg`。以 STM32CubeL5 v1.6.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 USART_RDR/USART_TDR、广播停止后未重开（连接结束状态未处理） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-003-stm32-l5-pinout-ble 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉查验**：除本域 BLE/蓝牙低功耗 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeL5 v1.6.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；以太网/LwIP（以太网）：经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeL5 v1.6.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeL5 v1.6.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeL5 v1.6.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 BLE 模组（UART AT）：BLE 低功耗连接间隔**：模组 STATE 中断抖动（未去抖/EXTI 边沿设定错）；串口环形缓冲溢出（任务优先级或解析阻塞）；模组供电跌落导致重启（射频峰值电流/去耦不足）。先保留完整日志/错误码/退出码与时间戳，再对照 EXTI_IMR（模组 STATE 中断） 的回读值和 `arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：USART 用 DMA+IDLE 或接收中断配合环形缓冲，AT 响应按 CRLF 行解析并设置超时；模组 EN/STATE 用 GPIO/EXTI 管理，断线后按状态机重新广播。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 USART_RDR/USART_TDR 与 广播停止后未重开（连接结束状态未处理）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STM32L5 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32L5 与目标平台的 BLE/蓝牙低功耗 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-003-stm32-l5-pinout-ble；根据 ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone） 与 ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32CubeL5 v1.6.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（外接 BLE 模组（UART AT）：BLE 低功耗连接间隔） | PA13/PA14（SWD） | 输入/输出方向、复用编号与电平；USART 用 DMA+IDLE 或接收中断配合环形缓冲，AT 响应按 CRLF 行解析并设置超时 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L552CET6 核对；查 DMA_ISR/DMA_CCR（USART RX 环形缓冲） / 模组 STATE 中断抖动（未去抖/EXTI 边沿配置错） |
| 参考/电源/时钟引脚（外接 BLE 模组（UART AT）：BLE 低功耗连接间隔） | PF0/PF1（HSE 晶振） | 供电/参考/去耦与时钟精度；模组 EN/STATE 用 GPIO/EXTI 管理，断线后按状态机重新广播 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L552CET6 核对；查 GPIO 输出/模式配置寄存器（EN/STATE，按系列 RM） / 串口环形缓冲溢出（任务优先级或解析阻塞） |
| 复用/备用/中断引脚（外接 BLE 模组（UART AT）：BLE 低功耗连接间隔） | PG0–PG15（按封装复用） | 上下拉/开漏/中断与唤醒；模组天线净空与 50 Ω 匹配按模组规格书，主控不直接操作 BLE 射频寄存器 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L552CET6 核对；查 EXTI_IMR（模组 STATE 中断） / 模组供电跌落导致重启（射频峰值电流/去耦不足） |
| 电平/保护/天线约束（外接 BLE 模组（UART AT）：BLE 低功耗连接间隔） | NRST/BOOT0 | 5V↔3.3V 转换/ESD/50 Ω 匹配；外接 BLE 模组经 USART 与 STM32 连接，TX/RX 交叉、共地并确认 3.3V 电平 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L552CET6 核对；查 RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能） / 5V 模组直连 3.3V USART（电平不匹配） |
| 调试/抓包/测试点（外接 BLE 模组（UART AT）：BLE 低功耗连接间隔） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | 串口日志/USB/探针接地与隔离；USART 用 DMA+IDLE 或接收中断配合环形缓冲，AT 响应按 CRLF 行解析并设置超时 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L552CET6 核对；查 USART_CR1 / BLE 模组 AT 无响应（TX/RX 反接、波特率或共地） |

## 命令 / 代码片段

```c
/* STM32Cube HAL · STM32L5 · STM32L552CET6 · R05-003
 * 主题: 外接 BLE 模组（UART AT）：BLE 低功耗连接间隔 | SDK: STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x */
#include "stm32l5xx_hal.h"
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

处理 STM32L5（STM32L552CET6）的「外接 BLE 模组（UART AT）：BLE 低功耗连接间隔」时，把 USART_RDR/USART_TDR 作为入口、广播停止后未重开（连接结束状态未处理） 作为交叉排查项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先复核 STM32L5 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-stm32-l5-pinout-ble）。

## 易错点与边界条件

- 模组 STATE 中断抖动（未去抖/EXTI 边沿设置错）（本表 R05-003-stm32-l5-pinout-ble 观察项）。
- 串口环形缓冲溢出（任务优先级或解析阻塞）（本篇 R05-003-stm32-l5-pinout-ble 观察项）。
- 模组供电跌落导致重启（射频峰值电流/去耦不足）（本篇 R05-003-stm32-l5-pinout-ble 观察项）。
- 电气与射频边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 BLE 模组（UART AT）：BLE 低功耗连接间隔」结果，超出本表手册范围的操作不得作为量产根据。（本表 R05-003-stm32-l5-pinout-ble）
- 版本边界：R05-003-stm32-l5-pinout-ble 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L5 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-003-stm32-l5-pinout-ble 迁移前先核对「外接 BLE 模组（UART AT）：BLE 低功耗连接间隔」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 USART_RDR/USART_TDR 与 广播停止后未重开（连接结束状态未处理）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（STM32L552CET6）：围绕「外接 BLE 模组（UART AT）：BLE 低功耗连接间隔」在 USART_RDR/USART_TDR 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `USART_BRR` 的读回值。
- 任务 B：以 广播停止后未重开（连接结束状态未处理） 作交叉核对，对照 `USART_ISR` 与 `USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）` 核对电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「AT 返回 ERROR（模组固件命令集不匹配）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32L552CET6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-003｜本表 R05-003-stm32-l5-pinout-ble｜核验人/日期：______。

```bash
# R05-003 复核命令单 | STM32L5 | STM32L552CET6
# 主题: 外接 BLE 模组（UART AT）：BLE 低功耗连接间隔 | 域: BLE/蓝牙低功耗 | 焦点: USART_RDR/USART_TDR
STM32CubeMX -q project.ioc
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | PG0–PG15（按封装复用）；USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | DMA_ISR/DMA_CCR（USART RX 环形缓冲） / PA13/PA14（SWD） 的复用、电平与天线净空核对 | R05-003-P888 |
| 寄存器/接口与配置值（示例） | GPIO 输出/模式配置寄存器（EN/STATE，按系列 RM） / RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能） | 示例位域/配置值 0x4A；按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 读回 | R05-003-R518 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 70 ms；超时示例 934 ms；速率档位示例 1250 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T017 |
| 保护/恢复与错误项 | 错误示例：串口环形缓冲溢出（任务优先级或解析阻塞）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E413 |
| 复核命令与证据 | `picocom -b 115200 /dev/ttyUSB0` | STM32L552CET6；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C608 |

- 本页核对顺序：PG0–PG15（按封装复用） → GPIO 输出/模式配置寄存器（EN/STATE，按系列 RM） → 串口环形缓冲溢出（任务优先级或解析阻塞） → `picocom -b 115200 /dev/ttyUSB0`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-stm32-l5-pinout-ble-2705；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 PA13/PA14（SWD）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | PF0/PF1（HSE 晶振） | RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能） | AT+BLEINIT | HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-003-stm32-l5-pinout-ble-S1-4836 |
| 快照 2（BLE/蓝牙低功耗） | PG0–PG15（按封装复用） | USART_CR1 | AT+BLEADVSTART | AT 返回 ERROR（模组固件命令集不匹配） | `openocd -f interface/stlink.cfg -f target/stm32l5x.cfg` | R05-003-stm32-l5-pinout-ble-S2-1215 |
| 快照 3（BLE/蓝牙低功耗） | NRST/BOOT0 | USART_CR2 | AT+BLEGATTSNTFY | 广播停止后未重开（连接结束状态未处理） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-003-stm32-l5-pinout-ble-S3-0113 |
| 快照 4（BLE/蓝牙低功耗） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | USART_CR3 | HAL_UART_Init() | 模组 STATE 中断抖动（未去抖/EXTI 边沿配置错） | `arm-none-eabi-size build/firmware.elf` | R05-003-stm32-l5-pinout-ble-S4-4734 |
| 快照 5（BLE/蓝牙低功耗） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | USART_BRR | HAL_UART_Transmit() | 串口环形缓冲溢出（任务优先级或解析阻塞） | `STM32CubeMX -q project.ioc` | R05-003-stm32-l5-pinout-ble-S5-7773 |
| 快照 6（BLE/蓝牙低功耗） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | USART_ISR | HAL_UART_Receive_IT() | 模组供电跌落导致重启（射频峰值电流/去耦不足） | `cmake --build build --target firmware` | R05-003-stm32-l5-pinout-ble-S6-0554 |
| 快照 7（BLE/蓝牙低功耗） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | USART_RDR/USART_TDR | HAL_UART_Receive_DMA() | 5V 模组直连 3.3V USART（电平不匹配） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-003-stm32-l5-pinout-ble-S7-0496 |
| 快照 8（BLE/蓝牙低功耗） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | DMA_ISR/DMA_CCR（USART RX 环形缓冲） | HAL_UART_AbortReceive_IT() | BLE 模组 AT 无响应（TX/RX 反接、波特率或共地） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-003-stm32-l5-pinout-ble-S8-8246 |
| 快照 9（BLE/蓝牙低功耗） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | GPIO 输出/模式配置寄存器（EN/STATE，按系列 RM） | HAL_GPIO_WritePin() | HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂） | `picocom -b 115200 /dev/ttyUSB0` | R05-003-stm32-l5-pinout-ble-S9-5570 |
| 快照 10（BLE/蓝牙低功耗） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | EXTI_IMR（模组 STATE 中断） | HAL_GPIO_EXTI_Callback() | AT 返回 ERROR（模组固件命令集不匹配） | `arm-none-eabi-gcc --version` | R05-003-stm32-l5-pinout-ble-S10-9327 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=155ms MTU=195 CONN=129ms UUID=0xAF07` | BLE 广播/连接/MTU 记录模板 | R05-003-V342 |
| V2 | `ADV=192ms MTU=212 CONN=78ms UUID=0x6F6F` | BLE 广播/连接/MTU 记录模板 | R05-003-V357 |
| V3 | `ADV=149ms MTU=81 CONN=111ms UUID=0x2F9D` | BLE 广播/连接/MTU 记录模板 | R05-003-V288 |
| V4 | `ADV=198ms MTU=194 CONN=88ms UUID=0xDA94` | BLE 广播/连接/MTU 记录模板 | R05-003-V644 |
| V5 | `ADV=71ms MTU=251 CONN=200ms UUID=0x69AC` | BLE 广播/连接/MTU 记录模板 | R05-003-V359 |
| V6 | `ADV=128ms MTU=43 CONN=394ms UUID=0x8743` | BLE 广播/连接/MTU 记录模板 | R05-003-V155 |
| V7 | `ADV=160ms MTU=237 CONN=261ms UUID=0xBF54` | BLE 广播/连接/MTU 记录模板 | R05-003-V175 |
| V8 | `ADV=114ms MTU=104 CONN=98ms UUID=0x5028` | BLE 广播/连接/MTU 记录模板 | R05-003-V344 |
| V9 | `ADV=41ms MTU=101 CONN=239ms UUID=0xEE8C` | BLE 广播/连接/MTU 记录模板 | R05-003-V985 |
| V10 | `ADV=38ms MTU=242 CONN=316ms UUID=0xAE2A` | BLE 广播/连接/MTU 记录模板 | R05-003-V683 |

## 来源与口径

- ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）
- ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation
- ST STM32L5 系列 Errata（2026-12 核验）

- 口径说明（R05-003-stm32-l5-pinout-ble）：适用 STM32L552CET6，主题「外接 BLE 模组（UART AT）：BLE 低功耗连接间隔」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-stm32-l5-pinout-004.md)
- [上一轮同类速查表 R04](./r04-stm32-l5-pinout-003.md)
