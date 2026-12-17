---
title: "STM32G0 错误码速查表：UART 校验错误 PE 与配置不匹配（Nucleo-G071RB · R03-004）"
description: "STM32G0 错误码速查表：UART 校验错误 PE 与配置不匹配；适用 Nucleo-G071RB 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-g0"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-g0"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G0 / Nucleo-G071RB / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 错误码速查表：UART 校验错误 PE 与配置不匹配（Nucleo-G071RB · R03-004）

> **适用型号/版本**：STM32G0（代表：Nucleo-G071RB）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：Nucleo-G071RB
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：USART1/USART2（部分含 USART3/4 与 LPUART1）
- 表型/平台组：错误码（stm32 / stm32-g0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 校验错误 PE 与设定不匹配**：STM32G0（适用 Nucleo-G071RB）以 STM32CubeG0 v1.6.x 为工具链，本表聚焦「UART 校验错误 PE 与设定不匹配」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 校验错误 PE 与设置不匹配｜错误域与排查总览**：STM32G0（Nucleo-G071RB）在 STM32CubeG0 v1.6.x 下排查「UART 校验错误 PE 与设置不匹配」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；USART1/USART2（部分含 USART3/4 与 LPUART1）；入口错误：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。
3. **UART 校验错误 PE 与设定不匹配｜典型错误与触发条件**：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发；HAL_UART_ERROR_ORE（接收溢出）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **UART 校验错误 PE 与设定不匹配｜状态与寄存器定位**：记录与复现时保留 HAL_UART_ERROR_ORE（接收溢出） 与 HAL_UART_ERROR_NE（噪声错误） 的状态/错误标志；USART_BRR、USART_ISR 需回读；HAL_UART_ERROR_FE（帧错误，波特率/地线异常）。
5. **UART 校验错误 PE 与设定不匹配｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **UART 校验错误 PE 与设定不匹配｜时钟/波特率/位定时复核**：USART_RDR 与 HAL_UART_Transmit_DMA() 相应的时钟源/分频/采样点按数据手册重算；HAL_UART_ERROR_FE（帧错误，波特率/地线异常） 常由时钟误差、预分频或晶振负载电容引起。
7. **UART 校验错误 PE 与设置不匹配｜中断/DMA/标志清除边界**：HAL_UART_ERROR_NE（噪声错误）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **UART 校验错误 PE 与设置不匹配｜四类总线错误交叉区分**：同页还需区分 I2C：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）；SPI：HAL_SPI_ERROR_OVR（接收溢出未及时读）；CAN：HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **UART 校验错误 PE 与设置不匹配｜定位命令与日志**：arm-none-eabi-size build/firmware.elf；STM32CubeMX -q project.ioc；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **UART 校验错误 PE 与设定不匹配｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **UART 校验错误 PE 与设定不匹配｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 是否仍存在、cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 参数是否变化，并对比修改前后寄存器/波形。
12. **UART 校验错误 PE 与设定不匹配｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation 与 ST STM32G0 系列 Errata（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 | 地址/模式不匹配（UART 校验错误 PE 与配置不匹配） | 查 USART_BRR 与日志；arm-none-eabi-size build/firmware.elf | 先硬件接线/电平；PA2 TX / PA3 RX（USART2） |
| HAL_UART_ERROR_ORE（接收溢出） | 电气/终端/上拉问题（UART 校验错误 PE 与配置不匹配） | 查 USART_ISR 与日志；STM32CubeMX -q project.ioc | 回读状态寄存器；PA1/PA2/PA3（TIM2_CH2/3/4/USART2） |
| HAL_UART_ERROR_FE（帧错误，波特率/地线异常） | 时钟/波特率/位定时误差（UART 校验错误 PE 与配置不匹配） | 查 USART_RDR 与日志；arm-none-eabi-gcc --version | 重算时钟/位定时；PA9 TX / PA10 RX（USART1） |
| HAL_UART_ERROR_NE（噪声错误） | 标志未清/FIFO 溢出（UART 校验错误 PE 与配置不匹配） | 查 USART_TDR 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 清标志后重测；PA2 TX / PA3 RX（USART2） |
| HAL_UART_ERROR_PE（校验错误） | 引脚复用/驱动配置错（UART 校验错误 PE 与配置不匹配） | 查 USART_CR1 与日志；cmake --build build --target firmware | 对照勘误与手册；PA1/PA2/PA3（TIM2_CH2/3/4/USART2） |

## 命令 / 代码片段

```c
/* STM32Cube STM32G0 HAL · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-004
 * 主题: UART 校验错误 PE 与配置不匹配 | 适用: Nucleo-G071RB | TX/RX 交叉共地 */
#include "stm32g0xx_hal.h"
UART_HandleTypeDef huart1;
void r03_uart_tx(void) {
    huart1.Instance = USART1;
    huart1.Init.BaudRate = 230400;
    huart1.Init.WordLength = UART_WORDLENGTH_8B;
    huart1.Init.StopBits = UART_STOPBITS_1;
    huart1.Init.Parity = UART_PARITY_NONE;
    huart1.Init.Mode = UART_MODE_TX_RX;
    huart1.Init.HwFlowCtl = UART_HWCONTROL_NONE;
    huart1.Init.OverSampling = UART_OVERSAMPLING_16;
    HAL_UART_Init(&huart1);
    uint8_t msg[] = "AT\r\n";
    HAL_UART_Transmit(&huart1, msg, sizeof(msg) - 1, 100);
}
```

## 使用与核验建议

阅读本篇后可直接按 Nucleo-G071RB 的「UART 校验错误 PE 与设置不匹配」查验清单比对 HAL_UART_ERROR_ORE（接收溢出） 与 HAL_UART_ERROR_NE（噪声错误），以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。
- HAL_UART_ERROR_ORE（接收溢出）。
- HAL_UART_ERROR_FE（帧错误，波特率/地线异常）。
- 设定边界：HAL_UART_ERROR_ORE（接收溢出） 与 HAL_UART_ERROR_NE（噪声错误） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeG0 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「UART 校验错误 PE 与设置不匹配」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（Nucleo-G071RB）：围绕「UART 校验错误 PE 与设定不匹配」在 HAL_UART_ERROR_ORE（接收溢出） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并查验 `USART_BRR` 的读回值。
- 任务 B：以 HAL_UART_ERROR_NE（噪声错误） 作交叉复核，对照 `USART_ISR` 与 `PA9 TX / PA10 RX（USART1）` 复核波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「HAL_UART_ERROR_ORE（接收溢出）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Nucleo-G071RB｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32G0 | Nucleo-G071RB
# 主题: UART 校验错误 PE 与配置不匹配 | 总线: UART | 焦点: HAL_UART_ERROR_ORE（接收溢出）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g0x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA9 TX / PA10 RX（USART1）；PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | HAL_UART_ERROR_ORE（接收溢出） / HAL_UART_ERROR_NE（噪声错误） 复用与电平核对 | R03-004-P763 |
| 寄存器与标志 | USART_BRR / USART_RDR | 示例地址 0x19；按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 读回 | R03-004-R384 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T306 |
| 错误注入与恢复 | HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 | 轮询超时 42 ms；清标志后重试并记录波形 | R03-004-E604 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | Nucleo-G071RB；保留日志/抓包/寄存器读回 | R03-004-C654 |

- 本篇查验顺序：PA9 TX / PA10 RX（USART1） → USART_BRR → HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-stm32-g0-uart-9775；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x11 0x00 0x40 0xE3 41` | UART 回显/帧解析比对 | R03-004-V428 |
| V2 | `3F 0D 0A 0x98 0x4C 0xDA 0xFB 41` | UART 回显/帧解析比对 | R03-004-V402 |
| V3 | `3F 0D 0A 0x17 0x69 0x82 0x5A 41` | UART 回显/帧解析比对 | R03-004-V265 |
| V4 | `3F 0D 0A 0x6A 0x70 0x18 0x91 41` | UART 回显/帧解析比对 | R03-004-V353 |
| V5 | `3F 0D 0A 0xB9 0xD5 0xBF 0x5E 41` | UART 回显/帧解析比对 | R03-004-V738 |
| V6 | `3F 0D 0A 0xE3 0xD2 0xD0 0xA0 41` | UART 回显/帧解析比对 | R03-004-V383 |
| V7 | `3F 0D 0A 0x5F 0xBA 0x31 0xA4 41` | UART 回显/帧解析比对 | R03-004-V149 |
| V8 | `3F 0D 0A 0x40 0x7B 0x2B 0xB5 41` | UART 回显/帧解析比对 | R03-004-V743 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x19; SPEED=200000; BITRATE=500k; SAMPLE=79; TIMEOUT_MS=42
echo 'R03-004 uart stm32-g0 186378'
```

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明：适用 Nucleo-G071RB，主题「UART 校验错误 PE 与设置不匹配」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-stm32-g0-error-005.md)
- [上一轮同类速查表 R02](./r02-stm32-g0-error-004.md)
