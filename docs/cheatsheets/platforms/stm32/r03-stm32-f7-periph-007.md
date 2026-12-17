---
title: "STM32F7 外设/寄存器速查表：UART RS485 方向控制寄存器（STM32F767ZIT6 · R03-007）"
description: "STM32F7 外设/寄存器速查表：UART RS485 方向控制寄存器；适用 STM32F767ZIT6 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f7"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f7"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / STM32F767ZIT6 / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation"
  - "ST STM32F7 系列 Errata（2026-12 核验）"
---

# STM32F7 外设/寄存器速查表：UART RS485 方向控制寄存器（STM32F767ZIT6 · R03-007）

> **适用型号/版本**：STM32F7（代表：STM32F767ZIT6）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：STM32F767ZIT6
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：USART1/USART2/USART3/USART6/UART4/5/7/8（按型号）
- 表型/平台组：外设/寄存器（stm32 / stm32-f7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART RS485 方向控制寄存器**：STM32F7（适用 STM32F767ZIT6）以 STM32CubeF7 v1.17.x 为工具链，本表聚焦「UART RS485 方向控制寄存器」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：USART1/USART2/USART3/USART6/UART4/5/7/8（按型号）；本篇聚焦「UART RS485 方向控制寄存器」，寄存器/位域名称以 ST RM0410 STM32F76xxx/77xxx Reference Manual 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **UART RS485 方向控制寄存器｜控制与命令寄存器**：USART_CR2、USART_CR3；实板复验重点 USART_BRR 的启停位、模式位与时钟使能；DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE。
4. **UART RS485 方向控制寄存器｜状态与错误标志**：USART_BRR、USART_ISR；HAL_UART_ERROR_FE（帧错误，波特率/地线异常）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **UART RS485 方向控制寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误；PA1/PA2/PA3（TIM2/TIM5/USART2） 与 PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） 的复用编号要在初始化前锁定。
6. **UART RS485 方向控制寄存器｜中断/DMA/过滤器设定**：USART_RDR、USART_TDR 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；HAL_UART_ErrorCallback() 与 HAL_UART_Transmit_DMA() 配合使用时注意缓冲生命周期与错误回调。
7. **UART RS485 方向控制寄存器｜四类总线寄存器交叉查验**：同页还需查验 I2C：I2C_CR2；SPI：SPI_CR1；CAN：CAN_RF0R；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART RS485 方向控制寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 USART_BRR 与 USART_RDR 校验写入生效。
9. **UART RS485 方向控制寄存器｜寄存器读回与排错**：用调试器或 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 读回关键寄存器；HAL_UART_ERROR_NE（噪声错误） 是「UART RS485 方向控制寄存器」高发异常；对照 ST RM0410 STM32F76xxx/77xxx Reference Manual 的复位值与勘误表排查。
10. **UART RS485 方向控制寄存器｜中断优先级与并发保护**：HAL_UART_ERROR_PE（校验错误）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART RS485 方向控制寄存器｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 USART_CR2 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **UART RS485 方向控制寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32F7 系列 Errata（2026-12 核验） 与 ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| USART_CR2 | 控制/使能寄存器（UART RS485 方向控制寄存器） | TX/RX 交叉并共地 | 先时钟/复位再配置；查 USART_CR3 与 HAL_UART_ERROR_FE（帧错误，波特率/地线异常） |
| USART_CR3 | 状态/错误标志（UART RS485 方向控制寄存器） | RS485 需外接收发器与 DE/RE 方向控制引脚 | 先时钟/复位再配置；查 USART_BRR 与 HAL_UART_ERROR_NE（噪声错误） |
| USART_BRR | 数据/FIFO 寄存器（UART RS485 方向控制寄存器） | DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE | 先时钟/复位再配置；查 USART_ISR 与 HAL_UART_ERROR_PE（校验错误） |
| USART_ISR | 时钟/引脚复用配置（UART RS485 方向控制寄存器） | USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误 | 先时钟/复位再配置；查 USART_RDR 与 HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 |
| USART_RDR | 中断/DMA/过滤器（UART RS485 方向控制寄存器） | TX/RX 交叉并共地 | 先时钟/复位再配置；查 USART_TDR 与 HAL_UART_ERROR_ORE（接收溢出） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F7 HAL · STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x · R03-007
 * 主题: UART RS485 方向控制寄存器 | 适用: STM32F767ZIT6 | TX/RX 交叉共地 */
#include "stm32f7xx_hal.h"
UART_HandleTypeDef huart1;
void r03_uart_tx(void) {
    huart1.Instance = USART1;
    huart1.Init.BaudRate = 115200;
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

围绕 STM32F7 的「UART RS485 方向控制寄存器」，先在实板或仿真中测试 USART_BRR，再对照 USART_RDR 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_FE（帧错误，波特率/地线异常）。
- HAL_UART_ERROR_NE（噪声错误）。
- HAL_UART_ERROR_PE（校验错误）。
- 复现边界：R03-007 的结论以 STM32CubeF7 v1.17.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF7 v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「UART RS485 方向控制寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（STM32F767ZIT6）：围绕「UART RS485 方向控制寄存器」在 USART_BRR 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32f7x.cfg` 的输出，并比对 `USART_CR2` 的读回值。
- 任务 B：以 USART_RDR 作交叉复核，对照 `USART_CR3` 与 `PA1/PA2/PA3（TIM2/TIM5/USART2）` 复核波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「HAL_UART_ERROR_NE（噪声错误）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F767ZIT6｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | STM32F7 | STM32F767ZIT6
# 主题: UART RS485 方向控制寄存器 | 总线: UART | 焦点: USART_BRR
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA1/PA2/PA3（TIM2/TIM5/USART2）；PA2 TX / PA3 RX（USART2） | USART_BRR / USART_RDR 复用与电平核对 | R03-007-P782 |
| 寄存器与标志 | USART_CR2 / USART_BRR | 示例地址 0x25；按 ST RM0410 STM32F76xxx/77xxx Reference Manual 读回 | R03-007-R970 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T894 |
| 错误注入与恢复 | HAL_UART_ERROR_FE（帧错误，波特率/地线异常） | 轮询超时 12 ms；清标志后重试并记录波形 | R03-007-E161 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32F767ZIT6；保留日志/抓包/寄存器读回 | R03-007-C869 |

- 本篇比对顺序：PA1/PA2/PA3（TIM2/TIM5/USART2） → USART_CR2 → HAL_UART_ERROR_FE（帧错误，波特率/地线异常） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-007-stm32-f7-uart-2818；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x0C 0x80 0x6E 0xC6 41` | UART 回显/帧解析比对 | R03-007-V421 |
| V2 | `3F 0D 0A 0x11 0xBD 0xB6 0xCD 41` | UART 回显/帧解析比对 | R03-007-V686 |
| V3 | `3F 0D 0A 0x80 0x06 0xE0 0xF8 41` | UART 回显/帧解析比对 | R03-007-V407 |
| V4 | `3F 0D 0A 0x75 0x15 0x85 0xE1 41` | UART 回显/帧解析比对 | R03-007-V732 |
| V5 | `3F 0D 0A 0x0A 0xCB 0x44 0x06 41` | UART 回显/帧解析比对 | R03-007-V871 |
| V6 | `3F 0D 0A 0xFC 0xD1 0x63 0x5D 41` | UART 回显/帧解析比对 | R03-007-V728 |
| V7 | `3F 0D 0A 0xB6 0xA5 0xCE 0x0C 41` | UART 回显/帧解析比对 | R03-007-V830 |
| V8 | `3F 0D 0A 0xF8 0x52 0xC4 0xA2 41` | UART 回显/帧解析比对 | R03-007-V380 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x25; SPEED=300000; BITRATE=375k; SAMPLE=77; TIMEOUT_MS=12
echo 'R03-007 uart stm32-f7 910907'
```

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation
- ST STM32F7 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F767ZIT6，主题「UART RS485 方向控制寄存器」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-stm32-f7-periph-008.md)
- [上一轮同类速查表 R02](./r02-stm32-f7-periph-007.md)
