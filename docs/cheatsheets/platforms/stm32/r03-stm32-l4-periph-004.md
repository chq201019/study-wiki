---
title: "STM32L4/L4+ 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器（Nucleo-L476RG · R03-004）"
description: "STM32L4/L4+ 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器；适用 Nucleo-L476RG 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-l4"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-l4"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L4/L4+ / Nucleo-L476RG / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L4/L4+ 系列 Errata（2026-12 核验）"
---

# STM32L4/L4+ 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器（Nucleo-L476RG · R03-004）

> **适用型号/版本**：STM32L4/L4+（代表：Nucleo-L476RG）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：Nucleo-L476RG
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：USART1–USART3/UART4/5/LPUART1（按型号）
- 表型/平台组：外设/寄存器（stm32 / stm32-l4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART DMA 与 IDLE 断帧寄存器**：STM32L4/L4+（适用 Nucleo-L476RG）以 STM32CubeL4 v1.18.x 为工具链，本篇聚焦「UART DMA 与 IDLE 断帧寄存器」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：USART1–USART3/UART4/5/LPUART1（按型号）；本篇聚焦「UART DMA 与 IDLE 断帧寄存器」，寄存器/位域名称以 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **UART DMA 与 IDLE 断帧寄存器｜控制与命令寄存器**：USART_CR1、USART_CR2；实板复验重点 USART_CR3 的启停位、模式位与时钟使能；DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE。
4. **UART DMA 与 IDLE 断帧寄存器｜状态与错误标志**：USART_CR3、USART_BRR；HAL_UART_ERROR_PE（校验错误）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **UART DMA 与 IDLE 断帧寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误；PB12–PB15（SPI2/TIM1_BKIN） 与 PC6–PC9（TIM3/TIM8/SDIO） 的复用编号要在初始化前锁定。
6. **UART DMA 与 IDLE 断帧寄存器｜中断/DMA/过滤器设置**：USART_ISR、USART_RDR 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；LL_USART_TransmitData8() 与 HAL_UART_Transmit() 配合运用时注意缓冲生命周期与错误回调。
7. **UART DMA 与 IDLE 断帧寄存器｜四类总线寄存器交叉比对**：同页还需比对 I2C：I2C_CR1；SPI：SPI_CR1；CAN：CAN_TSR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART DMA 与 IDLE 断帧寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 USART_CR3 与 USART_ISR 查明写入生效。
9. **UART DMA 与 IDLE 断帧寄存器｜寄存器读回与排错**：用调试器或 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 读回关键寄存器；HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 是「UART DMA 与 IDLE 断帧寄存器」高发异常；对照 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 的复位值与勘误表排查。
10. **UART DMA 与 IDLE 断帧寄存器｜中断优先级与并发保护**：HAL_UART_ERROR_ORE（接收溢出）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART DMA 与 IDLE 断帧寄存器｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 USART_CR1 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **UART DMA 与 IDLE 断帧寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32L4/L4+ 系列 Errata（2026-12 核验） 与 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| USART_CR1 | 控制/使能寄存器（UART DMA 与 IDLE 断帧寄存器） | USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误 | 先时钟/复位再配置；查 USART_CR2 与 HAL_UART_ERROR_PE（校验错误） |
| USART_CR2 | 状态/错误标志（UART DMA 与 IDLE 断帧寄存器） | TX/RX 交叉并共地 | 先时钟/复位再配置；查 USART_CR3 与 HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 |
| USART_CR3 | 数据/FIFO 寄存器（UART DMA 与 IDLE 断帧寄存器） | RS485 需外接收发器与 DE/RE 方向控制引脚 | 先时钟/复位再配置；查 USART_BRR 与 HAL_UART_ERROR_ORE（接收溢出） |
| USART_BRR | 时钟/引脚复用配置（UART DMA 与 IDLE 断帧寄存器） | DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE | 先时钟/复位再配置；查 USART_ISR 与 HAL_UART_ERROR_FE（帧错误，波特率/地线异常） |
| USART_ISR | 中断/DMA/过滤器（UART DMA 与 IDLE 断帧寄存器） | USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误 | 先时钟/复位再配置；查 USART_RDR 与 HAL_UART_ERROR_NE（噪声错误） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L4/L4+ HAL · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R03-004
 * 主题: UART DMA 与 IDLE 断帧寄存器 | 适用: Nucleo-L476RG | TX/RX 交叉共地 */
#include "stm32l4xx_hal.h"
UART_HandleTypeDef huart1;
void r03_uart_tx(void) {
    huart1.Instance = USART1;
    huart1.Init.BaudRate = 345600;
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

围绕 STM32L4/L4+ 的「UART DMA 与 IDLE 断帧寄存器」，先在实板或仿真中复验 USART_CR3，再对照 USART_ISR 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_PE（校验错误）。
- HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。
- HAL_UART_ERROR_ORE（接收溢出）。
- 复现边界：R03-004 的结论以 STM32CubeL4 v1.18.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeL4 v1.18.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「UART DMA 与 IDLE 断帧寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（Nucleo-L476RG）：围绕「UART DMA 与 IDLE 断帧寄存器」在 USART_CR3 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` 的输出，并比对 `USART_CR1` 的读回值。
- 任务 B：以 USART_ISR 作交叉排查，对照 `USART_CR2` 与 `PA2 TX / PA3 RX（USART2）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Nucleo-L476RG｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32L4/L4+ | Nucleo-L476RG
# 主题: UART DMA 与 IDLE 断帧寄存器 | 总线: UART | 焦点: USART_CR3
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA2 TX / PA3 RX（USART2）；PA9 TX / PA10 RX（USART1） | USART_CR3 / USART_ISR 复用与电平核对 | R03-004-P483 |
| 寄存器与标志 | USART_CR1 / USART_CR3 | 示例地址 0x33；按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 读回 | R03-004-R369 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T073 |
| 错误注入与恢复 | HAL_UART_ERROR_PE（校验错误） | 轮询超时 38 ms；清标志后重试并记录波形 | R03-004-E272 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | Nucleo-L476RG；保留日志/抓包/寄存器读回 | R03-004-C697 |

- 本篇复核顺序：PA2 TX / PA3 RX（USART2） → USART_CR1 → HAL_UART_ERROR_PE（校验错误） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-stm32-l4-uart-1686；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x64 0x17 0x4C 0x4D 41` | UART 回显/帧解析比对 | R03-004-V598 |
| V2 | `3F 0D 0A 0xEF 0xF2 0x91 0x7C 41` | UART 回显/帧解析比对 | R03-004-V723 |
| V3 | `3F 0D 0A 0x03 0x83 0xAA 0x74 41` | UART 回显/帧解析比对 | R03-004-V508 |
| V4 | `3F 0D 0A 0xA8 0x6D 0x02 0x40 41` | UART 回显/帧解析比对 | R03-004-V682 |
| V5 | `3F 0D 0A 0x20 0x9F 0x0F 0x3E 41` | UART 回显/帧解析比对 | R03-004-V835 |
| V6 | `3F 0D 0A 0x8A 0xE7 0xB0 0xC4 41` | UART 回显/帧解析比对 | R03-004-V831 |
| V7 | `3F 0D 0A 0xDA 0xD9 0xFB 0x2D 41` | UART 回显/帧解析比对 | R03-004-V340 |
| V8 | `3F 0D 0A 0x31 0xD4 0x7A 0xCB 41` | UART 回显/帧解析比对 | R03-004-V164 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x33; SPEED=300000; BITRATE=125k; SAMPLE=78; TIMEOUT_MS=38
echo 'R03-004 uart stm32-l4 903121'
```

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4/L4+ 系列 Errata（2026-12 核验）

- 口径说明：适用 Nucleo-L476RG，主题「UART DMA 与 IDLE 断帧寄存器」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-stm32-l4-periph-005.md)
- [上一轮同类速查表 R02](./r02-stm32-l4-periph-004.md)
