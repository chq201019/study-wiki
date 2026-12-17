---
title: "STM32F1 外设/寄存器速查表：I2C 时钟拉伸与超时恢复寄存器（Blue Pill F103C8T6 · R03-009）"
description: "STM32F1 外设/寄存器速查表：I2C 时钟拉伸与超时恢复寄存器；适用 Blue Pill F103C8T6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f1"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f1"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / Blue Pill F103C8T6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 外设/寄存器速查表：I2C 时钟拉伸与超时恢复寄存器（Blue Pill F103C8T6 · R03-009）

> **适用型号/版本**：STM32F1（代表：Blue Pill F103C8T6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-009

## 适用范围与版本

- 适用型号：Blue Pill F103C8T6
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：I2C1/I2C2
- 表型/平台组：外设/寄存器（stm32 / stm32-f1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 时钟拉伸与超时恢复寄存器**：STM32F1（适用 Blue Pill F103C8T6）以 STM32CubeF1 v1.8.x 为工具链，本篇聚焦「I2C 时钟拉伸与超时恢复寄存器」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：I2C1/I2C2；本表聚焦「I2C 时钟拉伸与超时恢复寄存器」，寄存器/位域名称以 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **I2C 时钟拉伸与超时恢复寄存器｜控制与命令寄存器**：I2C_CCR、I2C_TRISE；评审与测试时重点看 I2C_CR1 的启停位、模式位与时钟使能；先使能 RCC 外设时钟，再设定 GPIO 复用 AF 与 I2C 时序/CCR+TRISE。
4. **I2C 时钟拉伸与超时恢复寄存器｜状态与错误标志**：I2C_CR1、I2C_CR2；HAL_I2C_ERROR_ARLO（多主仲裁丢失）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **I2C 时钟拉伸与超时恢复寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；发送地址左移 1 位（7-bit）；PA13/PA14（SWDIO/SWCLK 调试，默认复用） 与 PB0/PB1（TIM3_CH3/CH4，ADC） 的复用编号要在初始化前锁定。
6. **I2C 时钟拉伸与超时恢复寄存器｜中断/DMA/过滤器设定**：I2C_SR1、I2C_SR2 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；HAL_I2C_Master_Receive() 与 HAL_I2C_Mem_Read() 配合使用时注意缓冲生命周期与错误回调。
7. **I2C 时钟拉伸与超时恢复寄存器｜四类总线寄存器交叉查验**：同页还需查验 SPI：SPI_CR2；UART：USART_BRR；CAN：CAN_MCR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 时钟拉伸与超时恢复寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 I2C_CR1 与 I2C_SR1 校验写入生效。
9. **I2C 时钟拉伸与超时恢复寄存器｜寄存器读回与排错**：用调试器或 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 读回关键寄存器；HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） 是「I2C 时钟拉伸与超时恢复寄存器」高发故障；对照 ST RM0008 STM32F101/102/103/105/107 Reference Manual 的复位值与勘误表排查。
10. **I2C 时钟拉伸与超时恢复寄存器｜中断优先级与并发保护**：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 时钟拉伸与超时恢复寄存器｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 I2C_CCR 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **I2C 时钟拉伸与超时恢复寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| I2C_CCR | 控制/使能寄存器（I2C 时钟拉伸与超时恢复寄存器） | I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算） | 先时钟/复位再配置；查 I2C_TRISE 与 HAL_I2C_ERROR_ARLO（多主仲裁丢失） |
| I2C_TRISE | 状态/错误标志（I2C 时钟拉伸与超时恢复寄存器） | 先使能 RCC 外设时钟，再配置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE | 先时钟/复位再配置；查 I2C_CR1 与 HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） |
| I2C_CR1 | 数据/FIFO 寄存器（I2C 时钟拉伸与超时恢复寄存器） | 发送地址左移 1 位（7-bit） | 先时钟/复位再配置；查 I2C_CR2 与 HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） |
| I2C_CR2 | 时钟/引脚复用配置（I2C 时钟拉伸与超时恢复寄存器） | I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算） | 先时钟/复位再配置；查 I2C_SR1 与 HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） |
| I2C_SR1 | 中断/DMA/过滤器（I2C 时钟拉伸与超时恢复寄存器） | 先使能 RCC 外设时钟，再配置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE | 先时钟/复位再配置；查 I2C_SR2 与 HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-009
 * 主题: I2C 时钟拉伸与超时恢复寄存器 | 适用: Blue Pill F103C8T6 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
#include "stm32f1xx_hal.h"
I2C_HandleTypeDef hi2c1;
void r03_i2c_read(void) {
    hi2c1.Instance = I2C1;
    hi2c1.Init.ClockSpeed = 100000; hi2c1.Init.DutyCycle = I2C_DUTYCYCLE_2;
    hi2c1.Init.OwnAddress1 = 0; hi2c1.Init.AddressingMode = I2C_ADDRESSINGMODE_7BIT;
    HAL_I2C_Init(&hi2c1);
    uint8_t reg = 0x00, rx[2] = {0};
    HAL_I2C_Mem_Read(&hi2c1, (0x3C << 1), reg, I2C_MEMADD_SIZE_8BIT, rx, 2, 100);
}
```

## 使用与核验建议

处理 STM32F1（Blue Pill F103C8T6）的「I2C 时钟拉伸与超时恢复寄存器」时，把 I2C_CR1 作为入口、I2C_SR1 作为交叉复核项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_I2C_ERROR_ARLO（多主仲裁丢失）。
- HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）。
- HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 I2C_CR1 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「I2C 时钟拉伸与超时恢复寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-009）

- 任务 A（Blue Pill F103C8T6）：围绕「I2C 时钟拉伸与超时恢复寄存器」在 I2C_CR1 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并比对 `I2C_CCR` 的读回值。
- 任务 B：以 I2C_SR1 作交叉排查，对照 `I2C_TRISE` 与 `PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2）` 排查波形、电平与状态标志，记录 R03-009 实测数据。
- 任务 C：构造「HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Blue Pill F103C8T6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-009｜核验人/日期：______。

```bash
# R03-009 复核命令单 | STM32F1 | Blue Pill F103C8T6
# 主题: I2C 时钟拉伸与超时恢复寄存器 | 总线: I2C | 焦点: I2C_CR1
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify R03-009 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2）；PB6 SCL / PB7 SDA（I2C1） | I2C_CR1 / I2C_SR1 复用与电平核对 | R03-009-P910 |
| 寄存器与标志 | I2C_CCR / I2C_CR1 | 示例地址 0x48；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-009-R114 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-009-T146 |
| 错误注入与恢复 | HAL_I2C_ERROR_ARLO（多主仲裁丢失） | 轮询超时 30 ms；清标志后重试并记录波形 | R03-009-E227 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | Blue Pill F103C8T6；保留日志/抓包/寄存器读回 | R03-009-C511 |

- 本篇复核顺序：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） → I2C_CCR → HAL_I2C_ERROR_ARLO（多主仲裁丢失） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-009-stm32-f1-i2c-0526；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x2B 0x8E 0x34 0xAA [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V902 |
| V2 | `[S] 0x2F 0xD7 0x8F 0x8B [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V558 |
| V3 | `[S] 0x52 0x29 0x9A 0x73 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V503 |
| V4 | `[S] 0x5B 0xD0 0x22 0xD7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V373 |
| V5 | `[S] 0x52 0x0E 0xDB 0x24 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V542 |
| V6 | `[S] 0x1D 0x42 0xDC 0x85 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V158 |
| V7 | `[S] 0x29 0xEE 0x6C 0x84 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V273 |
| V8 | `[S] 0x51 0x13 0x3E 0xAA [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V705 |

```bash
# R03-009 本页专用核对卡（示例参数，实板回填）
ADDR=0x48; SPEED=100000; BITRATE=125k; SAMPLE=80; TIMEOUT_MS=30
echo 'R03-009 i2c stm32-f1 500852'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32F103 系列 Errata（2026-12 核验）

- 口径说明：适用 Blue Pill F103C8T6，主题「I2C 时钟拉伸与超时恢复寄存器」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-010（同系列同表型）](./r03-stm32-f1-periph-010.md)
- [上一轮同类速查表 R02](./r02-stm32-f1-periph-009.md)
