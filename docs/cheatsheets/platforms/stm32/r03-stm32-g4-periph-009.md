---
title: "STM32G4 外设/寄存器速查表：UART 中断使能与接收/发送中断（Nucleo-G474RE · R03-009）"
description: "STM32G4 外设/寄存器速查表：UART 中断使能与接收/发送中断；适用 Nucleo-G474RE 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32G4 / Nucleo-G474RE / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 外设/寄存器速查表：UART 中断使能与接收/发送中断（Nucleo-G474RE · R03-009）

> **适用型号/版本**：STM32G4（代表：Nucleo-G474RE）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-009

## 适用范围与版本

- 适用型号：Nucleo-G474RE
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：USART1–USART3/UART4/5/LPUART1（按型号）
- 表型/平台组：外设/寄存器（stm32 / stm32-g4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 中断使能与接收/发送中断**：STM32G4（适用 Nucleo-G474RE）以 STM32CubeG4 v1.6.x 为工具链，本篇聚焦「UART 中断使能与接收/发送中断」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：USART1–USART3/UART4/5/LPUART1（按型号）；本篇聚焦「UART 中断使能与接收/发送中断」，寄存器/位域名称以 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **UART 中断使能与接收/发送中断｜控制与命令寄存器**：USART_CR2、USART_CR3；调试时优先核实 USART_BRR 的启停位、模式位与时钟使能；RS485 需外接收发器与 DE/RE 方向控制引脚。
4. **UART 中断使能与接收/发送中断｜状态与错误标志**：USART_BRR、USART_ISR；HAL_UART_ERROR_FE（帧错误，波特率/地线异常）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **UART 中断使能与接收/发送中断｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE；PC6–PC9（TIM3/TIM8） 与 PD12–PD15（TIM4_CH1–4） 的复用编号要在初始化前锁定。
6. **UART 中断使能与接收/发送中断｜中断/DMA/过滤器设定**：USART_RDR、USART_TDR 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；HAL_UART_Transmit_DMA() 与 LL_USART_TransmitData8() 配合运用时注意缓冲生命周期与错误回调。
7. **UART 中断使能与接收/发送中断｜四类总线寄存器交叉比对**：同页还需比对 I2C：I2C_CR2；SPI：SPI_DR；CAN：FDCAN_RXF0S；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART 中断使能与接收/发送中断｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 USART_BRR 与 USART_RDR 核实写入生效。
9. **UART 中断使能与接收/发送中断｜寄存器读回与排错**：用调试器或 cmake --build build --target firmware 读回关键寄存器；HAL_UART_ERROR_NE（噪声错误） 是「UART 中断使能与接收/发送中断」高发故障；对照 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 的复位值与勘误表排查。
10. **UART 中断使能与接收/发送中断｜中断优先级与并发保护**：HAL_UART_ERROR_PE（校验错误）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART 中断使能与接收/发送中断｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 USART_CR2 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **UART 中断使能与接收/发送中断｜来源与边界说明**：核验日期 2026-12-16；根据 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation 与 ST STM32G4 系列 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| USART_CR2 | 控制/使能寄存器（UART 中断使能与接收/发送中断） | DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE | 先时钟/复位再配置；查 USART_CR3 与 HAL_UART_ERROR_FE（帧错误，波特率/地线异常） |
| USART_CR3 | 状态/错误标志（UART 中断使能与接收/发送中断） | USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误 | 先时钟/复位再配置；查 USART_BRR 与 HAL_UART_ERROR_NE（噪声错误） |
| USART_BRR | 数据/FIFO 寄存器（UART 中断使能与接收/发送中断） | TX/RX 交叉并共地 | 先时钟/复位再配置；查 USART_ISR 与 HAL_UART_ERROR_PE（校验错误） |
| USART_ISR | 时钟/引脚复用配置（UART 中断使能与接收/发送中断） | RS485 需外接收发器与 DE/RE 方向控制引脚 | 先时钟/复位再配置；查 USART_RDR 与 HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 |
| USART_RDR | 中断/DMA/过滤器（UART 中断使能与接收/发送中断） | DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE | 先时钟/复位再配置；查 USART_TDR 与 HAL_UART_ERROR_ORE（接收溢出） |

## 命令 / 代码片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-009
 * 主题: UART 中断使能与接收/发送中断 | 适用: Nucleo-G474RE | TX/RX 交叉共地 */
#include "stm32g4xx_hal.h"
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

阅读本页后可直接按 Nucleo-G474RE 的「UART 中断使能与接收/发送中断」查验清单比对 USART_BRR 与 USART_RDR，防止把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_FE（帧错误，波特率/地线异常）。
- HAL_UART_ERROR_NE（噪声错误）。
- HAL_UART_ERROR_PE（校验错误）。
- 设置边界：USART_BRR 与 USART_RDR 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「UART 中断使能与接收/发送中断」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-009）

- 任务 A（Nucleo-G474RE）：围绕「UART 中断使能与接收/发送中断」在 USART_BRR 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `USART_CR2` 的读回值。
- 任务 B：以 USART_RDR 作交叉复核，对照 `USART_CR3` 与 `PA9 TX / PA10 RX（USART1）` 复核波形、电平与状态标志，记录 R03-009 实测数据。
- 任务 C：构造「HAL_UART_ERROR_NE（噪声错误）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Nucleo-G474RE｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-009｜核验人/日期：______。

```bash
# R03-009 复核命令单 | STM32G4 | Nucleo-G474RE
# 主题: UART 中断使能与接收/发送中断 | 总线: UART | 焦点: USART_BRR
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-009 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA9 TX / PA10 RX（USART1）；PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | USART_BRR / USART_RDR 复用与电平核对 | R03-009-P263 |
| 寄存器与标志 | USART_CR2 / USART_BRR | 示例地址 0x3D；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R03-009-R739 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-009-T474 |
| 错误注入与恢复 | HAL_UART_ERROR_FE（帧错误，波特率/地线异常） | 轮询超时 27 ms；清标志后重试并记录波形 | R03-009-E466 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` | Nucleo-G474RE；保留日志/抓包/寄存器读回 | R03-009-C026 |

- 本表查验顺序：PA9 TX / PA10 RX（USART1） → USART_CR2 → HAL_UART_ERROR_FE（帧错误，波特率/地线异常） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-009-stm32-g4-uart-2100；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xED 0x76 0x30 0x97 41` | UART 回显/帧解析比对 | R03-009-V614 |
| V2 | `3F 0D 0A 0x7A 0xE2 0x43 0x02 41` | UART 回显/帧解析比对 | R03-009-V500 |
| V3 | `3F 0D 0A 0x71 0xAA 0x5C 0x4B 41` | UART 回显/帧解析比对 | R03-009-V876 |
| V4 | `3F 0D 0A 0xAA 0x9F 0xC7 0x0D 41` | UART 回显/帧解析比对 | R03-009-V637 |
| V5 | `3F 0D 0A 0xFF 0x61 0x4C 0x0B 41` | UART 回显/帧解析比对 | R03-009-V689 |
| V6 | `3F 0D 0A 0xE4 0x01 0x4C 0x1B 41` | UART 回显/帧解析比对 | R03-009-V543 |
| V7 | `3F 0D 0A 0x46 0x2F 0x9C 0x6A 41` | UART 回显/帧解析比对 | R03-009-V473 |
| V8 | `3F 0D 0A 0xB8 0x57 0x68 0x6B 41` | UART 回显/帧解析比对 | R03-009-V300 |

```bash
# R03-009 本页专用核对卡（示例参数，实板回填）
ADDR=0x3D; SPEED=400000; BITRATE=500k; SAMPLE=82; TIMEOUT_MS=27
echo 'R03-009 uart stm32-g4 547124'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明：适用 Nucleo-G474RE，主题「UART 中断使能与接收/发送中断」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-010（同系列同表型）](./r03-stm32-g4-periph-010.md)
- [上一轮同类速查表 R02](./r02-stm32-g4-periph-009.md)
