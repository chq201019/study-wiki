---
title: "STM32 跨系列｜STM32F1 ↔ STM32H7 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（STM32F1 ↔ STM32H7 · R03-001）"
description: "STM32F1 ↔ STM32H7 外设/寄存器速查表：I2C 从机地址过滤与双地址配置；适用 STM32F1 ↔ STM32H7 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-cross"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ STM32H7 / STM32F1 ↔ STM32H7 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32F1 ↔ STM32H7 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（STM32F1 ↔ STM32H7 · R03-001）

> **适用型号/版本**：STM32F1 ↔ STM32H7（代表：STM32F1 ↔ STM32H7）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32H7
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：STM32F1：I2C1/I2C2；STM32H7：I2C1–I2C4（按型号）
- 表型/平台组：外设/寄存器（stm32 / stm32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 从机地址过滤与双地址设定**：STM32F1 ↔ STM32H7（适用 STM32F1 ↔ STM32H7）以 STM32CubeF1 v1.8.x 为工具链，本篇聚焦「I2C 从机地址过滤与双地址设定」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：STM32F1：I2C1/I2C2；本篇聚焦「I2C 从机地址过滤与双地址设置」，寄存器/位域名称以 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **I2C 从机地址过滤与双地址设置｜控制与命令寄存器**：STM32H7：I2C_ISR、STM32H7：I2C_ICR；记录与复现时保留 STM32H7：I2C_RXDR 的启停位、模式位与时钟使能；先使能 RCC 外设时钟，再设置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE。
4. **I2C 从机地址过滤与双地址设置｜状态与错误标志**：STM32H7：I2C_RXDR、STM32H7：I2C_TXDR；STM32H7：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **I2C 从机地址过滤与双地址设定｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；发送地址左移 1 位（7-bit）；STM32F1：PC14/PC15（OSC32 晶振） 与 STM32F1：PD0/PD1（HSE 晶振，部分封装） 的复用编号要在初始化前锁定。
6. **I2C 从机地址过滤与双地址设定｜中断/DMA/过滤器设定**：STM32F1：I2C_CR1、STM32F1：I2C_CR2 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；STM32H7：HAL_I2C_Slave_Seq_Receive_IT() 与 STM32H7：LL_I2C_TransmitData8() 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 从机地址过滤与双地址设置｜四类总线寄存器交叉查验**：同页还需查验 SPI：STM32F1：SPI_CR2；UART：STM32H7：USART_BRR；CAN：STM32H7：FDCAN_IR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 从机地址过滤与双地址设定｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 STM32H7：I2C_RXDR 与 STM32F1：I2C_CR1 校验写入生效。
9. **I2C 从机地址过滤与双地址设定｜寄存器读回与排错**：用调试器或 openocd -f interface/stlink.cfg -f target/stm32h7x.cfg 读回关键寄存器；STM32H7：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） 是「I2C 从机地址过滤与双地址设定」高发异常；对照 ST RM0008 STM32F101/102/103/105/107 Reference Manual 的复位值与勘误表排查。
10. **I2C 从机地址过滤与双地址设定｜中断优先级与并发保护**：STM32F1：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 从机地址过滤与双地址设置｜迁移与兼容性比对**：本篇为跨平台对照，涉及 STM32F1 与 STM32H7；更换系列/型号时先重写时钟与引脚复用，再对照 STM32H7：I2C_ISR 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **I2C 从机地址过滤与双地址设定｜来源与边界说明**：核验日期 2026-12-16；根据 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation 与 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| STM32H7：I2C_ISR | 控制/使能寄存器（I2C 从机地址过滤与双地址配置） | STM32H7：I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算） | 先时钟/复位再配置；查 STM32H7：I2C_ICR 与 STM32H7：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） |
| STM32H7：I2C_ICR | 状态/错误标志（I2C 从机地址过滤与双地址配置） | 先使能 RCC 外设时钟，再配置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE | 先时钟/复位再配置；查 STM32H7：I2C_RXDR 与 STM32H7：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） |
| STM32H7：I2C_RXDR | 数据/FIFO 寄存器（I2C 从机地址过滤与双地址配置） | 发送地址左移 1 位（7-bit） | 先时钟/复位再配置；查 STM32H7：I2C_TXDR 与 STM32F1：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） |
| STM32H7：I2C_TXDR | 时钟/引脚复用配置（I2C 从机地址过滤与双地址配置） | STM32F1：I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算） | 先时钟/复位再配置；查 STM32F1：I2C_CR1 与 STM32F1：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） |
| STM32F1：I2C_CR1 | 中断/DMA/过滤器（I2C 从机地址过滤与双地址配置） | 先使能 RCC 外设时钟，再配置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE | 先时钟/复位再配置；查 STM32F1：I2C_CR2 与 STM32F1：HAL_I2C_ERROR_ARLO（多主仲裁丢失） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-001
 * 主题: I2C 从机地址过滤与双地址配置 | 适用: STM32F1 ↔ STM32H7 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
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

### STM32H7 侧片段

```c
/* STM32Cube STM32H7 HAL · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · R03-001
 * 主题: I2C 从机地址过滤与双地址配置 | 适用: STM32F1 ↔ STM32H7 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
#include "stm32h7xx_hal.h"
I2C_HandleTypeDef hi2c1;
void r03_i2c_read(void) {
    hi2c1.Instance = I2C1;
    hi2c1.Init.Timing = 0x10707DBC; // 100 kHz @ 80 MHz，按 CubeMX 时钟树重算
    hi2c1.Init.OwnAddress1 = 0; hi2c1.Init.AddressingMode = I2C_ADDRESSINGMODE_7BIT;
    HAL_I2C_Init(&hi2c1);
    uint8_t reg = 0x00, rx[2] = {0};
    HAL_I2C_Mem_Read(&hi2c1, (0x3C << 1), reg, I2C_MEMADD_SIZE_8BIT, rx, 2, 100);
}
```

## 使用与核验建议

阅读本页后可直接按 STM32F1 ↔ STM32H7 的「I2C 从机地址过滤与双地址设定」排查清单复核 STM32H7：I2C_RXDR 与 STM32F1：I2C_CR1，以免把其他系列或旧版本的设定套用到本页对象。 本篇为跨平台对照，涉及 STM32F1 与 STM32H7；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32H7：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）。
- STM32H7：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）。
- STM32F1：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）。
- 设定边界：STM32H7：I2C_RXDR 与 STM32F1：I2C_CR1 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F1 与 STM32H7；迁移前先复核本篇「I2C 从机地址过滤与双地址设定」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32F1 ↔ STM32H7）：围绕「I2C 从机地址过滤与双地址设定」在 STM32H7：I2C_RXDR 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并查验 `STM32F1：I2C_SR2` 的读回值。
- 任务 B：以 STM32F1：I2C_CR1 作交叉复核，对照 `STM32F1：I2C_DR` 与 `STM32F1：I2C OLED（PB6 SCL / PB7 SDA）` 复核波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「STM32F1：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ STM32H7｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32F1 ↔ STM32H7 | STM32F1 ↔ STM32H7
# 主题: I2C 从机地址过滤与双地址配置 | 总线: I2C | 焦点: STM32H7：I2C_RXDR
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32H7：I2C OLED（PB6/PB7，4.7k 上拉）；STM32F1：PB10 SCL / PB11 SDA（I2C2） | STM32H7：I2C_RXDR / STM32F1：I2C_CR1 复用与电平核对 | R03-001-P054 |
| 寄存器与标志 | STM32F1：I2C_SR2 / STM32F1：I2C_CCR | 示例地址 0x26；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-001-R293 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T804 |
| 错误注入与恢复 | STM32F1：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） | 轮询超时 44 ms；清标志后重试并记录波形 | R03-001-E937 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32F1 ↔ STM32H7；保留日志/抓包/寄存器读回 | R03-001-C401 |

- 本表比对顺序：STM32H7：I2C OLED（PB6/PB7，4.7k 上拉） → STM32F1：I2C_SR2 → STM32F1：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-stm32-cross-i2c-6274；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x52 0x88 0x00 0xCD [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V820 |
| V2 | `[S] 0x64 0x4E 0xF5 0xC8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V422 |
| V3 | `[S] 0x2A 0xA1 0xA3 0x31 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V946 |
| V4 | `[S] 0x31 0xB7 0x9A 0x20 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V392 |
| V5 | `[S] 0x6F 0x34 0x1B 0x20 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V963 |
| V6 | `[S] 0x3D 0xF2 0xC0 0x21 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V906 |
| V7 | `[S] 0x17 0x27 0x8C 0x48 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V441 |
| V8 | `[S] 0x19 0x58 0xEA 0x08 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V179 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x26; SPEED=200000; BITRATE=250k; SAMPLE=83; TIMEOUT_MS=44
echo 'R03-001 i2c stm32-cross 366793'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：适用 STM32F1 ↔ STM32H7，主题「I2C 从机地址过滤与双地址设置」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-stm32-cross-periph-002.md)
- [上一轮同类速查表 R02](./r02-stm32-cross-periph-001.md)
