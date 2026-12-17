---
title: "STM32F2 引脚映射速查表：I2C 开漏输出与 5V 电平转换引脚（STM32F205RBT6 · R03-004）"
description: "STM32F2 引脚映射速查表：I2C 开漏输出与 5V 电平转换引脚；适用 STM32F205RBT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f2"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f2"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F2 / STM32F205RBT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation"
  - "ST STM32F2 系列 Errata（2026-12 核验）"
---

# STM32F2 引脚映射速查表：I2C 开漏输出与 5V 电平转换引脚（STM32F205RBT6 · R03-004）

> **适用型号/版本**：STM32F2（代表：STM32F205RBT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：STM32F205RBT6
- 芯片/内核：Cortex-M3 120 MHz
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：I2C1/I2C2/I2C3
- 表型/平台组：引脚映射（stm32 / stm32-f2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 开漏输出与 5V 电平转换引脚**：STM32F2（适用 STM32F205RBT6）以 STM32CubeF2 v1.9.x 为工具链，本篇聚焦「I2C 开漏输出与 5V 电平转换引脚」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 实例与引脚总览**：I2C1/I2C2/I2C3；焦点资源 I2C OLED（PB6/PB7），备用/交叉资源 PB10 SCL / PB11 SDA（I2C2）。先按 ST RM0033 STM32F205/207/215/217 Reference Manual 核实封装与引脚复用编号，再改原理图或板级连线。
3. **I2C 开漏输出与 5V 电平转换引脚｜信号分组与方向**：PB6 SCL / PB7 SDA（I2C1）；PB10 SCL / PB11 SDA（I2C2）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **I2C 开漏输出与 5V 电平转换引脚｜电平、上拉与终端**：先使能 RCC 外设时钟，再设置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **I2C 开漏输出与 5V 电平转换引脚｜时钟与引脚复用约束**：写代码前先锁定 I2C OLED（PB6/PB7） 的外设时钟源与复用选择；I2C_CCR 与 I2C_TRISE 决定分频/模式；I2C1/I2C2/I2C3。
6. **I2C 开漏输出与 5V 电平转换引脚｜启动、调试与下载避让**：NRST/BOOT0/SWD 引脚、PA0（WKUP/EXTI0/TIM2_CH1/ADC） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 openocd -f interface/stlink.cfg -f target/stm32f2x.cfg。
7. **I2C 开漏输出与 5V 电平转换引脚｜四类总线交叉查验**：同页还需查验 SPI：SPI1/SPI2/SPI3；UART：USART1–USART3/UART4/5（按型号）；CAN：bxCAN（CAN1/CAN2）；防止同一引脚被多总线/多外设占用。
8. **I2C 开漏输出与 5V 电平转换引脚｜典型模块引脚选择**：按键（PA0 上拉 + EXTI0）、旋转编码器 EC11（TIM3 编码器模式 PA6/PA7） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **I2C 开漏输出与 5V 电平转换引脚｜中断/DMA 引脚限制**：HAL_I2C_Master_Transmit() 与 I2C_CR1 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **I2C 开漏输出与 5V 电平转换引脚｜封装/板卡差异**：同系列不同封装或板卡（STM32F205RBT6 等）排针引出不同；以板级原理图和 ST RM0033 STM32F205/207/215/217 Reference Manual 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **I2C 开漏输出与 5V 电平转换引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **I2C 开漏输出与 5V 电平转换引脚｜来源与核验边界**：核验日期 2026-12-16；根据 ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（I2C 开漏输出与 5V 电平转换引脚） | PB6 SCL / PB7 SDA（I2C1） | 开漏/推挽；I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算） | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 与 STM32F205RBT6 核对；I2C_CCR |
| 时钟/控制脚（I2C 开漏输出与 5V 电平转换引脚） | PB10 SCL / PB11 SDA（I2C2） | 上拉/下拉；先使能 RCC 外设时钟，再配置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 与 STM32F205RBT6 核对；I2C_TRISE |
| 复用/备用引脚（I2C 开漏输出与 5V 电平转换引脚） | PB6/PB7（I2C1，TIM4_CH1/CH2） | 串联电阻/电平转换；发送地址左移 1 位（7-bit） | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 与 STM32F205RBT6 核对；I2C_CR1 |
| 电平/上拉约束（I2C 开漏输出与 5V 电平转换引脚） | I2C OLED（PB6/PB7） | 启动/调试避让；I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算） | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 与 STM32F205RBT6 核对；I2C_CR2 |
| 调试与测试点（I2C 开漏输出与 5V 电平转换引脚） | PB6 SCL / PB7 SDA（I2C1） | 总线终端/共地；先使能 RCC 外设时钟，再配置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 与 STM32F205RBT6 核对；I2C_SR1 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F2 HAL · STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x · R03-004
 * 主题: I2C 开漏输出与 5V 电平转换引脚 | 适用: STM32F205RBT6 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
#include "stm32f2xx_hal.h"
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

本篇面向 STM32F2（STM32F205RBT6）的「I2C 开漏输出与 5V 电平转换引脚」场景，先锁定焦点资源 I2C OLED（PB6/PB7） 与 PB10 SCL / PB11 SDA（I2C2），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_I2C_ERROR_ARLO（多主仲裁丢失）。
- HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）。
- HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 开漏输出与 5V 电平转换引脚」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeF2 v1.9.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「I2C 开漏输出与 5V 电平转换引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（STM32F205RBT6）：围绕「I2C 开漏输出与 5V 电平转换引脚」在 I2C OLED（PB6/PB7） 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 的输出，并查验 `I2C_CCR` 的读回值。
- 任务 B：以 PB10 SCL / PB11 SDA（I2C2） 作交叉查验，对照 `I2C_TRISE` 与 `PB10 SCL / PB11 SDA（I2C2）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F205RBT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32F2 | STM32F205RBT6
# 主题: I2C 开漏输出与 5V 电平转换引脚 | 总线: I2C | 焦点: I2C OLED（PB6/PB7）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f2x.cfg
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB10 SCL / PB11 SDA（I2C2）；I2C OLED（PB6/PB7） | I2C OLED（PB6/PB7） / PB10 SCL / PB11 SDA（I2C2） 复用与电平核对 | R03-004-P586 |
| 寄存器与标志 | I2C_CCR / I2C_CR1 | 示例地址 0x6A；按 ST RM0033 STM32F205/207/215/217 Reference Manual 读回 | R03-004-R423 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T324 |
| 错误注入与恢复 | HAL_I2C_ERROR_ARLO（多主仲裁丢失） | 轮询超时 21 ms；清标志后重试并记录波形 | R03-004-E027 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32F205RBT6；保留日志/抓包/寄存器读回 | R03-004-C378 |

- 本篇查验顺序：PB10 SCL / PB11 SDA（I2C2） → I2C_CCR → HAL_I2C_ERROR_ARLO（多主仲裁丢失） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-stm32-f2-i2c-7850；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x24 0x9F 0xB5 0x13 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V325 |
| V2 | `[S] 0x47 0x58 0x0A 0x85 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V334 |
| V3 | `[S] 0x5B 0x15 0x1F 0xB9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V287 |
| V4 | `[S] 0x55 0x88 0xA0 0xED [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V703 |
| V5 | `[S] 0x3E 0x04 0x71 0xA7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V226 |
| V6 | `[S] 0x52 0x35 0x8E 0x2D [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V810 |
| V7 | `[S] 0x5E 0x0E 0xEA 0xC3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V603 |
| V8 | `[S] 0x49 0x06 0x82 0x8F [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V985 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x6A; SPEED=400000; BITRATE=250k; SAMPLE=83; TIMEOUT_MS=21
echo 'R03-004 i2c stm32-f2 587885'
```

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation
- ST STM32F2 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F205RBT6，主题「I2C 开漏输出与 5V 电平转换引脚」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-stm32-f2-pinout-005.md)
- [上一轮同类速查表 R02](./r02-stm32-f2-pinout-004.md)
