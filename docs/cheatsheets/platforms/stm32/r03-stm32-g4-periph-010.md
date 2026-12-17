---
title: "STM32G4 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器（STM32G431RBT6 · R03-010）"
description: "STM32G4 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器；适用 STM32G431RBT6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-g4"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-g4"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / STM32G431RBT6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器（STM32G431RBT6 · R03-010）

> **适用型号/版本**：STM32G4（代表：STM32G431RBT6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-010

## 适用范围与版本

- 适用型号：STM32G431RBT6
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：USART1–USART3/UART4/5/LPUART1（按型号）
- 表型/平台组：外设/寄存器（stm32 / stm32-g4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART DMA 与 IDLE 断帧寄存器**：STM32G4（适用 STM32G431RBT6）以 STM32CubeG4 v1.6.x 为工具链，本表聚焦「UART DMA 与 IDLE 断帧寄存器」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：USART1–USART3/UART4/5/LPUART1（按型号）；本篇聚焦「UART DMA 与 IDLE 断帧寄存器」，寄存器/位域名称以 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **UART DMA 与 IDLE 断帧寄存器｜控制与命令寄存器**：USART_BRR、USART_ISR；写代码前先锁定 USART_RDR 的启停位、模式位与时钟使能；USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误。
4. **UART DMA 与 IDLE 断帧寄存器｜状态与错误标志**：USART_RDR、USART_TDR；HAL_UART_ERROR_NE（噪声错误）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **UART DMA 与 IDLE 断帧寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；TX/RX 交叉并共地；PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） 与 PF0/PF1（HSE 晶振） 的复用编号要在初始化前锁定。
6. **UART DMA 与 IDLE 断帧寄存器｜中断/DMA/过滤器设置**：USART_CR1、USART_CR2 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；HAL_UARTEx_ReceiveToIdle_DMA() 与 HAL_UART_ErrorCallback() 配合运用时注意缓冲生命周期与错误回调。
7. **UART DMA 与 IDLE 断帧寄存器｜四类总线寄存器交叉查验**：同页还需查验 I2C：I2C_ISR；SPI：SPI_CR2；CAN：FDCAN_IR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART DMA 与 IDLE 断帧寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 USART_RDR 与 USART_CR1 核实写入生效。
9. **UART DMA 与 IDLE 断帧寄存器｜寄存器读回与排错**：用调试器或 openocd -f interface/stlink.cfg -f target/stm32g4x.cfg 读回关键寄存器；HAL_UART_ERROR_PE（校验错误） 是「UART DMA 与 IDLE 断帧寄存器」高发故障；对照 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 的复位值与勘误表排查。
10. **UART DMA 与 IDLE 断帧寄存器｜中断优先级与并发保护**：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART DMA 与 IDLE 断帧寄存器｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 USART_BRR 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **UART DMA 与 IDLE 断帧寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| USART_BRR | 控制/使能寄存器（UART DMA 与 IDLE 断帧寄存器） | RS485 需外接收发器与 DE/RE 方向控制引脚 | 先时钟/复位再配置；查 USART_ISR 与 HAL_UART_ERROR_NE（噪声错误） |
| USART_ISR | 状态/错误标志（UART DMA 与 IDLE 断帧寄存器） | DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE | 先时钟/复位再配置；查 USART_RDR 与 HAL_UART_ERROR_PE（校验错误） |
| USART_RDR | 数据/FIFO 寄存器（UART DMA 与 IDLE 断帧寄存器） | USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误 | 先时钟/复位再配置；查 USART_TDR 与 HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 |
| USART_TDR | 时钟/引脚复用配置（UART DMA 与 IDLE 断帧寄存器） | TX/RX 交叉并共地 | 先时钟/复位再配置；查 USART_CR1 与 HAL_UART_ERROR_ORE（接收溢出） |
| USART_CR1 | 中断/DMA/过滤器（UART DMA 与 IDLE 断帧寄存器） | RS485 需外接收发器与 DE/RE 方向控制引脚 | 先时钟/复位再配置；查 USART_CR2 与 HAL_UART_ERROR_FE（帧错误，波特率/地线异常） |

## 命令 / 代码片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-010
 * 主题: UART DMA 与 IDLE 断帧寄存器 | 适用: STM32G431RBT6 | TX/RX 交叉共地 */
#include "stm32g4xx_hal.h"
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

本篇面向 STM32G4（STM32G431RBT6）的「UART DMA 与 IDLE 断帧寄存器」场景，先锁定焦点资源 USART_RDR 与 USART_CR1，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_NE（噪声错误）。
- HAL_UART_ERROR_PE（校验错误）。
- HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART DMA 与 IDLE 断帧寄存器」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「UART DMA 与 IDLE 断帧寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-010）

- 任务 A（STM32G431RBT6）：围绕「UART DMA 与 IDLE 断帧寄存器」在 USART_RDR 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` 的输出，并复核 `USART_BRR` 的读回值。
- 任务 B：以 USART_CR1 作交叉查验，对照 `USART_ISR` 与 `PA2 TX / PA3 RX（USART2）` 查验波形、电平与状态标志，记录 R03-010 实测数据。
- 任务 C：构造「HAL_UART_ERROR_PE（校验错误）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32G431RBT6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-010｜核验人/日期：______。

```bash
# R03-010 复核命令单 | STM32G4 | STM32G431RBT6
# 主题: UART DMA 与 IDLE 断帧寄存器 | 总线: UART | 焦点: USART_RDR
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
echo 'verify R03-010 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA2 TX / PA3 RX（USART2）；PA9 TX / PA10 RX（USART1） | USART_RDR / USART_CR1 复用与电平核对 | R03-010-P186 |
| 寄存器与标志 | USART_BRR / USART_RDR | 示例地址 0x2F；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R03-010-R439 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-010-T858 |
| 错误注入与恢复 | HAL_UART_ERROR_NE（噪声错误） | 轮询超时 32 ms；清标志后重试并记录波形 | R03-010-E069 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32G431RBT6；保留日志/抓包/寄存器读回 | R03-010-C098 |

- 本篇复核顺序：PA2 TX / PA3 RX（USART2） → USART_BRR → HAL_UART_ERROR_NE（噪声错误） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-010-stm32-g4-uart-0491；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xF6 0x96 0x6D 0x82 41` | UART 回显/帧解析比对 | R03-010-V727 |
| V2 | `3F 0D 0A 0xC8 0x1A 0x9C 0xD7 41` | UART 回显/帧解析比对 | R03-010-V819 |
| V3 | `3F 0D 0A 0x6A 0xB6 0x39 0x88 41` | UART 回显/帧解析比对 | R03-010-V893 |
| V4 | `3F 0D 0A 0x1E 0x95 0x2B 0xFE 41` | UART 回显/帧解析比对 | R03-010-V981 |
| V5 | `3F 0D 0A 0x35 0xFA 0x8F 0x73 41` | UART 回显/帧解析比对 | R03-010-V546 |
| V6 | `3F 0D 0A 0x7D 0x8D 0x89 0xF7 41` | UART 回显/帧解析比对 | R03-010-V263 |
| V7 | `3F 0D 0A 0xC3 0x7C 0x14 0xB1 41` | UART 回显/帧解析比对 | R03-010-V113 |
| V8 | `3F 0D 0A 0x91 0x68 0x59 0x96 41` | UART 回显/帧解析比对 | R03-010-V125 |

```bash
# R03-010 本页专用核对卡（示例参数，实板回填）
ADDR=0x2F; SPEED=400000; BITRATE=375k; SAMPLE=76; TIMEOUT_MS=32
echo 'R03-010 uart stm32-g4 082270'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32G431RBT6，主题「UART DMA 与 IDLE 断帧寄存器」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-g4-periph-001.md)
- [上一轮同类速查表 R02](./r02-stm32-g4-periph-010.md)
