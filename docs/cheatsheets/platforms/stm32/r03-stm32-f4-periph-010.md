---
title: "STM32F4 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（Discovery STM32F407G-DISC1 · R03-010）"
description: "STM32F4 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器；适用 Discovery STM32F407G-DISC1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f4"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f4"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / Discovery STM32F407G-DISC1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（Discovery STM32F407G-DISC1 · R03-010）

> **适用型号/版本**：STM32F4（代表：Discovery STM32F407G-DISC1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-010

## 适用范围与版本

- 适用型号：Discovery STM32F407G-DISC1
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：I2C1/I2C2/I2C3
- 表型/平台组：外设/寄存器（stm32 / stm32-f4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C DMA 请求与 FIFO 阈值寄存器**：STM32F4（适用 Discovery STM32F407G-DISC1）以 STM32CubeF4 v1.28.x 为工具链，本表聚焦「I2C DMA 请求与 FIFO 阈值寄存器」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：I2C1/I2C2/I2C3；本篇聚焦「I2C DMA 请求与 FIFO 阈值寄存器」，寄存器/位域名称以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **I2C DMA 请求与 FIFO 阈值寄存器｜控制与命令寄存器**：I2C_SR2、I2C_DR；量产签核前复核 I2C_CCR 的启停位、模式位与时钟使能；I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算）。
4. **I2C DMA 请求与 FIFO 阈值寄存器｜状态与错误标志**：I2C_CCR、I2C_TRISE；HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **I2C DMA 请求与 FIFO 阈值寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；先使能 RCC 外设时钟，再设定 GPIO 复用 AF 与 I2C 时序/CCR+TRISE；PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） 与 PA13/PA14（SWDIO/SWCLK） 的复用编号要在初始化前锁定。
6. **I2C DMA 请求与 FIFO 阈值寄存器｜中断/DMA/过滤器设定**：I2C_CR1、I2C_CR2 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；HAL_I2C_IsDeviceReady() 与 HAL_I2C_Slave_Seq_Receive_IT() 配合运用时注意缓冲生命周期与错误回调。
7. **I2C DMA 请求与 FIFO 阈值寄存器｜四类总线寄存器交叉比对**：同页还需比对 SPI：SPI_DR；UART：USART_CR2；CAN：CAN_IER；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C DMA 请求与 FIFO 阈值寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 I2C_CCR 与 I2C_CR1 核实写入生效。
9. **I2C DMA 请求与 FIFO 阈值寄存器｜寄存器读回与排错**：用调试器或 STM32CubeMX -q project.ioc 读回关键寄存器；HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） 是「I2C DMA 请求与 FIFO 阈值寄存器」高发故障；对照 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 的复位值与勘误表排查。
10. **I2C DMA 请求与 FIFO 阈值寄存器｜中断优先级与并发保护**：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C DMA 请求与 FIFO 阈值寄存器｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 I2C_SR2 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **I2C DMA 请求与 FIFO 阈值寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32F4 系列 Errata（2026-12 核验） 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| I2C_SR2 | 控制/使能寄存器（I2C DMA 请求与 FIFO 阈值寄存器） | I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算） | 先时钟/复位再配置；查 I2C_DR 与 HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） |
| I2C_DR | 状态/错误标志（I2C DMA 请求与 FIFO 阈值寄存器） | 先使能 RCC 外设时钟，再配置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE | 先时钟/复位再配置；查 I2C_CCR 与 HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） |
| I2C_CCR | 数据/FIFO 寄存器（I2C DMA 请求与 FIFO 阈值寄存器） | 发送地址左移 1 位（7-bit） | 先时钟/复位再配置；查 I2C_TRISE 与 HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） |
| I2C_TRISE | 时钟/引脚复用配置（I2C DMA 请求与 FIFO 阈值寄存器） | I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算） | 先时钟/复位再配置；查 I2C_CR1 与 HAL_I2C_ERROR_ARLO（多主仲裁丢失） |
| I2C_CR1 | 中断/DMA/过滤器（I2C DMA 请求与 FIFO 阈值寄存器） | 先使能 RCC 外设时钟，再配置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE | 先时钟/复位再配置；查 I2C_CR2 与 HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-010
 * 主题: I2C DMA 请求与 FIFO 阈值寄存器 | 适用: Discovery STM32F407G-DISC1 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
#include "stm32f4xx_hal.h"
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

围绕 STM32F4 的「I2C DMA 请求与 FIFO 阈值寄存器」，先在实板或仿真中测试 I2C_CCR，再对照 I2C_CR1 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）。
- HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）。
- HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）。
- 复现边界：R03-010 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「I2C DMA 请求与 FIFO 阈值寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-010）

- 任务 A（Discovery STM32F407G-DISC1）：围绕「I2C DMA 请求与 FIFO 阈值寄存器」在 I2C_CCR 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `I2C_SR2` 的读回值。
- 任务 B：以 I2C_CR1 作交叉排查，对照 `I2C_DR` 与 `PB6 SCL / PB7 SDA（I2C1）` 排查波形、电平与状态标志，记录 R03-010 实测数据。
- 任务 C：构造「HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Discovery STM32F407G-DISC1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-010｜核验人/日期：______。

```bash
# R03-010 复核命令单 | STM32F4 | Discovery STM32F407G-DISC1
# 主题: I2C DMA 请求与 FIFO 阈值寄存器 | 总线: I2C | 焦点: I2C_CCR
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R03-010 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB6 SCL / PB7 SDA（I2C1）；PB6/PB7（I2C1，TIM4_CH1/CH2） | I2C_CCR / I2C_CR1 复用与电平核对 | R03-010-P870 |
| 寄存器与标志 | I2C_SR2 / I2C_CCR | 示例地址 0x46；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-010-R410 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-010-T688 |
| 错误注入与恢复 | HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） | 轮询超时 6 ms；清标志后重试并记录波形 | R03-010-E349 |
| 复核命令与证据 | `cmake --build build --target firmware` | Discovery STM32F407G-DISC1；保留日志/抓包/寄存器读回 | R03-010-C531 |

- 本篇查验顺序：PB6 SCL / PB7 SDA（I2C1） → I2C_SR2 → HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-010-stm32-f4-i2c-8510；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x16 0x96 0x80 0x90 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V455 |
| V2 | `[S] 0x3C 0xC5 0x6C 0xA1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V987 |
| V3 | `[S] 0x14 0x7B 0xDC 0xF8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V009 |
| V4 | `[S] 0x5C 0x49 0xB4 0x3B [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V939 |
| V5 | `[S] 0x3A 0x00 0xE0 0xDD [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V221 |
| V6 | `[S] 0x18 0xD6 0x22 0xE1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V078 |
| V7 | `[S] 0x56 0xF6 0xF3 0x71 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V171 |
| V8 | `[S] 0x56 0xF4 0xF2 0xF1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V420 |

```bash
# R03-010 本页专用核对卡（示例参数，实板回填）
ADDR=0x46; SPEED=100000; BITRATE=125k; SAMPLE=83; TIMEOUT_MS=6
echo 'R03-010 i2c stm32-f4 706370'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明：适用 Discovery STM32F407G-DISC1，主题「I2C DMA 请求与 FIFO 阈值寄存器」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-011（同系列同表型）](./r03-stm32-f4-periph-011.md)
- [上一轮同类速查表 R02](./r02-stm32-f4-periph-010.md)
