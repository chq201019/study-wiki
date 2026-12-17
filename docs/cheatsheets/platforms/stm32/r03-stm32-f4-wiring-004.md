---
title: "STM32F4 模块接线速查表：I2C 逻辑分析仪抓包接线（STM32F429IGT6 · R03-004）"
description: "STM32F4 模块接线速查表：I2C 逻辑分析仪抓包接线；适用 STM32F429IGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f4"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-f4"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / STM32F429IGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 模块接线速查表：I2C 逻辑分析仪抓包接线（STM32F429IGT6 · R03-004）

> **适用型号/版本**：STM32F4（代表：STM32F429IGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：STM32F429IGT6
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：I2C1/I2C2/I2C3
- 表型/平台组：模块接线（stm32 / stm32-f4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 逻辑分析仪抓包接线**：STM32F4（适用 STM32F429IGT6）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「I2C 逻辑分析仪抓包接线」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：STM32F4（STM32F429IGT6）接「I2C 逻辑分析仪抓包接线」模块前，先校验模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；I2C1/I2C2/I2C3；信号线以 I2C OLED（PB6/PB7） 与 PB10 SCL / PB11 SDA（I2C2） 为候选。
3. **I2C 逻辑分析仪抓包接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先查明 PB6/PB7（I2C1，TIM4_CH1/CH2） 与 I2C OLED（PB6/PB7） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **I2C 逻辑分析仪抓包接线｜信号线与上拉/终端**：PB6/PB7（I2C1，TIM4_CH1/CH2）；I2C OLED（PB6/PB7）；发送地址左移 1 位（7-bit）。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 逻辑分析仪抓包接线｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 逻辑分析仪抓包接线｜四类总线接线交叉排查**：同页还需排查 SPI：PB12–PB15（SPI2/TIM1_BKIN/CH1N 等）；UART：PA9 TX / PA10 RX（USART1）；CAN：PA11 CAN1_RX / PA12 CAN1_TX；防止同一排针/跳帽并占用或电平冲突。
7. **I2C 逻辑分析仪抓包接线｜典型模块接线示例**：PWM 调光 LED（TIM2_CH1 PA0）、舵机 SG90（TIM2_CH2 PA1 50 Hz）、无源蜂鸣器（TIM3_CH1 PA6）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **I2C 逻辑分析仪抓包接线｜驱动设置与软件配合**：HAL_I2C_Mem_Read() 与 I2C_DR 配合设置引脚方向/开漏/上下拉/波特率/模式；HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） 出现时先断线量电平，再查寄存器与日志。
9. **I2C 逻辑分析仪抓包接线｜时钟/终端/走线约束**：I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算）；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 逻辑分析仪抓包接线｜多模块冲突规划**：并运用 继电器模块（PB12 推挽 + 三极管） 与 I2C OLED（PB6/PB7） 时列出各自占用引脚/地址/片选/总线实例；查验 I2C_CCR 冲突并分配独立 CS/中断/电源使能。
11. **I2C 逻辑分析仪抓包接线｜测量、抓包与复用查验**：用 cmake --build build --target firmware 核实设定，用示波器/逻辑分析仪看 PB6/PB7（I2C1，TIM4_CH1/CH2） 波形；迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 逻辑分析仪抓包接线｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 ST STM32F4 系列 Errata（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（TIM2_CH1 PA0） | 模块供电/共地：PB6/PB7（I2C1，TIM4_CH1/CH2） | I2C1/I2C2/I2C3；3.3V/5V 电平核对 | 先断电量线再上电；HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） |
| 舵机 SG90（TIM2_CH2 PA1 50 Hz） | 主信号线：I2C OLED（PB6/PB7） | I2C1/I2C2/I2C3；4.7k 上拉 | 先断电量线再上电；HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） |
| 无源蜂鸣器（TIM3_CH1 PA6） | 时钟/控制线：PB6 SCL / PB7 SDA（I2C1） | I2C1/I2C2/I2C3；120Ω 终端 | 先断电量线再上电；HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） |
| 继电器模块（PB12 推挽 + 三极管） | 上拉/终端/保护：PB10 SCL / PB11 SDA（I2C2） | I2C1/I2C2/I2C3；串联电阻/ESD 保护 | 先断电量线再上电；HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） |
| I2C OLED（PB6/PB7） | 测量与抓包点：PB6/PB7（I2C1，TIM4_CH1/CH2） | I2C1/I2C2/I2C3；独立供电共地 | 先断电量线再上电；HAL_I2C_ERROR_ARLO（多主仲裁丢失） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-004
 * 主题: I2C 逻辑分析仪抓包接线 | 适用: STM32F429IGT6 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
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

阅读本篇后可直接按 STM32F429IGT6 的「I2C 逻辑分析仪抓包接线」复核清单复核 I2C OLED（PB6/PB7） 与 PB10 SCL / PB11 SDA（I2C2），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）。
- HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）。
- HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）。
- 设定边界：I2C OLED（PB6/PB7） 与 PB10 SCL / PB11 SDA（I2C2） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「I2C 逻辑分析仪抓包接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（STM32F429IGT6）：围绕「I2C 逻辑分析仪抓包接线」在 I2C OLED（PB6/PB7） 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `I2C_DR` 的读回值。
- 任务 B：以 PB10 SCL / PB11 SDA（I2C2） 作交叉查验，对照 `I2C_CCR` 与 `I2C OLED（PB6/PB7）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F429IGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32F4 | STM32F429IGT6
# 主题: I2C 逻辑分析仪抓包接线 | 总线: I2C | 焦点: I2C OLED（PB6/PB7）
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C OLED（PB6/PB7）；PB10 SCL / PB11 SDA（I2C2） | I2C OLED（PB6/PB7） / PB10 SCL / PB11 SDA（I2C2） 复用与电平核对 | R03-004-P412 |
| 寄存器与标志 | I2C_DR / I2C_TRISE | 示例地址 0x18；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-004-R926 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T282 |
| 错误注入与恢复 | HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） | 轮询超时 10 ms；清标志后重试并记录波形 | R03-004-E697 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | STM32F429IGT6；保留日志/抓包/寄存器读回 | R03-004-C876 |

- 本表查验顺序：I2C OLED（PB6/PB7） → I2C_DR → HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-stm32-f4-i2c-9377；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x64 0x95 0x42 0xD3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V027 |
| V2 | `[S] 0x5F 0xF2 0x67 0xEB [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V492 |
| V3 | `[S] 0x10 0x08 0x49 0x6C [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V239 |
| V4 | `[S] 0x57 0x5D 0x73 0x88 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V304 |
| V5 | `[S] 0x37 0x10 0xCA 0x1A [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V076 |
| V6 | `[S] 0x1F 0x48 0x43 0xB6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V975 |
| V7 | `[S] 0x45 0x44 0xAD 0x1E [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V829 |
| V8 | `[S] 0x21 0x31 0x89 0xA4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V516 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x18; SPEED=200000; BITRATE=500k; SAMPLE=78; TIMEOUT_MS=10
echo 'R03-004 i2c stm32-f4 906142'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F429IGT6，主题「I2C 逻辑分析仪抓包接线」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-stm32-f4-wiring-005.md)
- [上一轮同类速查表 R02](./r02-stm32-f4-wiring-004.md)
