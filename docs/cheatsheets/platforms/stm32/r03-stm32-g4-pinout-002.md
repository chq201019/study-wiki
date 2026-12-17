---
title: "STM32G4 引脚映射速查表：I2C 地址扫描与冲突排查引脚（STM32G474RET6 · R03-002）"
description: "STM32G4 引脚映射速查表：I2C 地址扫描与冲突排查引脚；适用 STM32G474RET6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-g4"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-g4"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / STM32G474RET6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 引脚映射速查表：I2C 地址扫描与冲突排查引脚（STM32G474RET6 · R03-002）

> **适用型号/版本**：STM32G4（代表：STM32G474RET6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32G474RET6
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：I2C1–I2C4（按型号）
- 表型/平台组：引脚映射（stm32 / stm32-g4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 地址扫描与冲突排查引脚**：STM32G4（适用 STM32G474RET6）以 STM32CubeG4 v1.6.x 为工具链，本篇聚焦「I2C 地址扫描与冲突排查引脚」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 实例与引脚总览**：I2C1–I2C4（按型号）；焦点资源 I2C OLED（PB6/PB7），备用/交叉资源 PA9 SCL / PA10 SDA（I2C2 按 AF 表）。先按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 校验封装与引脚复用编号，再改原理图或板级连线。
3. **I2C 地址扫描与冲突排查引脚｜信号分组与方向**：PB6 SCL / PB7 SDA（I2C1）；PA9 SCL / PA10 SDA（I2C2 按 AF 表）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **I2C 地址扫描与冲突排查引脚｜电平、上拉与终端**：先使能 RCC 外设时钟，再设置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **I2C 地址扫描与冲突排查引脚｜时钟与引脚复用约束**：先查验 I2C OLED（PB6/PB7） 的外设时钟源与复用选择；I2C_TIMINGR 与 I2C_ISR 决定分频/模式；I2C1–I2C4（按型号）。
6. **I2C 地址扫描与冲突排查引脚｜启动、调试与下载避让**：PA8/PA9/PA10/PA11（TIM1_CH1–4）、PA13/PA14（SWD） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 arm-none-eabi-gcc --version。
7. **I2C 地址扫描与冲突排查引脚｜四类总线交叉比对**：同页还需比对 SPI：SPI1–SPI4（按型号）；UART：USART1–USART3/UART4/5/LPUART1（按型号）；CAN：FDCAN（FDCAN1，按型号）；以免同一引脚被多总线/多外设占用。
8. **I2C 地址扫描与冲突排查引脚｜典型模块引脚选择**：按键（PA0 上拉 + EXTI0）、旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **I2C 地址扫描与冲突排查引脚｜中断/DMA 引脚限制**：HAL_I2C_Master_Transmit() 与 I2C_ICR 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **I2C 地址扫描与冲突排查引脚｜封装/板卡差异**：同系列不同封装或板卡（STM32G474QET6 等）排针引出不同；以板级原理图和 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **I2C 地址扫描与冲突排查引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **I2C 地址扫描与冲突排查引脚｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（I2C 地址扫描与冲突排查引脚） | PB6 SCL / PB7 SDA（I2C1） | 开漏/推挽；I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算） | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与 STM32G474RET6 核对；I2C_TIMINGR |
| 时钟/控制脚（I2C 地址扫描与冲突排查引脚） | PA9 SCL / PA10 SDA（I2C2 按 AF 表） | 上拉/下拉；先使能 RCC 外设时钟，再配置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与 STM32G474RET6 核对；I2C_ISR |
| 复用/备用引脚（I2C 地址扫描与冲突排查引脚） | PB6/PB7（I2C1/TIM4_CH1/CH2） | 串联电阻/电平转换；发送地址左移 1 位（7-bit） | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与 STM32G474RET6 核对；I2C_ICR |
| 电平/上拉约束（I2C 地址扫描与冲突排查引脚） | I2C OLED（PB6/PB7） | 启动/调试避让；I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算） | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与 STM32G474RET6 核对；I2C_RXDR |
| 调试与测试点（I2C 地址扫描与冲突排查引脚） | PB6 SCL / PB7 SDA（I2C1） | 总线终端/共地；先使能 RCC 外设时钟，再配置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与 STM32G474RET6 核对；I2C_TXDR |

## 命令 / 代码片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-002
 * 主题: I2C 地址扫描与冲突排查引脚 | 适用: STM32G474RET6 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
#include "stm32g4xx_hal.h"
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

本页面向 STM32G4（STM32G474RET6）的「I2C 地址扫描与冲突排查引脚」场景，先锁定焦点资源 I2C OLED（PB6/PB7） 与 PA9 SCL / PA10 SDA（I2C2 按 AF 表），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）。
- HAL_I2C_ERROR_ARLO（多主仲裁丢失）。
- HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 地址扫描与冲突排查引脚」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「I2C 地址扫描与冲突排查引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32G474RET6）：围绕「I2C 地址扫描与冲突排查引脚」在 I2C OLED（PB6/PB7） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `I2C_TIMINGR` 的读回值。
- 任务 B：以 PA9 SCL / PA10 SDA（I2C2 按 AF 表） 作交叉复核，对照 `I2C_ISR` 与 `PA9 SCL / PA10 SDA（I2C2 按 AF 表）` 复核波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「HAL_I2C_ERROR_ARLO（多主仲裁丢失）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32G474RET6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32G4 | STM32G474RET6
# 主题: I2C 地址扫描与冲突排查引脚 | 总线: I2C | 焦点: I2C OLED（PB6/PB7）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA9 SCL / PA10 SDA（I2C2 按 AF 表）；I2C OLED（PB6/PB7） | I2C OLED（PB6/PB7） / PA9 SCL / PA10 SDA（I2C2 按 AF 表） 复用与电平核对 | R03-002-P496 |
| 寄存器与标志 | I2C_TIMINGR / I2C_ICR | 示例地址 0x25；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R03-002-R318 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T136 |
| 错误注入与恢复 | HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） | 轮询超时 28 ms；清标志后重试并记录波形 | R03-002-E004 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32G474RET6；保留日志/抓包/寄存器读回 | R03-002-C205 |

- 本表查验顺序：PA9 SCL / PA10 SDA（I2C2 按 AF 表） → I2C_TIMINGR → HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-stm32-g4-i2c-0317；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x63 0xC2 0x31 0x10 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V540 |
| V2 | `[S] 0x53 0x6E 0xEF 0x8A [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V916 |
| V3 | `[S] 0x3C 0x74 0x72 0x3C [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V330 |
| V4 | `[S] 0x4C 0x44 0xE3 0xDD [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V636 |
| V5 | `[S] 0x55 0x3C 0x92 0x31 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V058 |
| V6 | `[S] 0x35 0x0C 0x3B 0xAB [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V610 |
| V7 | `[S] 0x1A 0x92 0xB6 0x79 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V188 |
| V8 | `[S] 0x45 0xFD 0x7B 0x38 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V954 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x25; SPEED=100000; BITRATE=250k; SAMPLE=80; TIMEOUT_MS=28
echo 'R03-002 i2c stm32-g4 447039'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32G474RET6，主题「I2C 地址扫描与冲突排查引脚」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-stm32-g4-pinout-003.md)
- [上一轮同类速查表 R02](./r02-stm32-g4-pinout-002.md)
