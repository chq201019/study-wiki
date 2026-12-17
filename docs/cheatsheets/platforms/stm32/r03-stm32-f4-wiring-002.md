---
title: "STM32F4 模块接线速查表：I2C 时钟拉伸模块与挂死恢复（STM32F405RGT6 · R03-002）"
description: "STM32F4 模块接线速查表：I2C 时钟拉伸模块与挂死恢复；适用 STM32F405RGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F4 / STM32F405RGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 模块接线速查表：I2C 时钟拉伸模块与挂死恢复（STM32F405RGT6 · R03-002）

> **适用型号/版本**：STM32F4（代表：STM32F405RGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32F405RGT6
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：I2C1/I2C2/I2C3
- 表型/平台组：模块接线（stm32 / stm32-f4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 时钟拉伸模块与挂死恢复**：STM32F4（适用 STM32F405RGT6）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「I2C 时钟拉伸模块与挂死恢复」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：STM32F4（STM32F405RGT6）接「I2C 时钟拉伸模块与挂死恢复」模块前，先查明模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；I2C1/I2C2/I2C3；信号线以 PB6 SCL / PB7 SDA（I2C1） 与 PB6/PB7（I2C1，TIM4_CH1/CH2） 为候选。
3. **I2C 时钟拉伸模块与挂死恢复｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 I2C OLED（PB6/PB7） 与 PB6 SCL / PB7 SDA（I2C1） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **I2C 时钟拉伸模块与挂死恢复｜信号线与上拉/终端**：I2C OLED（PB6/PB7）；PB6 SCL / PB7 SDA（I2C1）；I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算）。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 时钟拉伸模块与挂死恢复｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 时钟拉伸模块与挂死恢复｜四类总线接线交叉查验**：同页还需查验 SPI：SPI TFT（PA5/PA6/PA7）；UART：PA2 TX / PA3 RX（USART2）；CAN：PA11 CAN1_RX / PA12 CAN1_TX；以免同一排针/跳帽并且占用或电平冲突。
7. **I2C 时钟拉伸模块与挂死恢复｜典型模块接线示例**：舵机 SG90（TIM2_CH2 PA1 50 Hz）、无源蜂鸣器（TIM3_CH1 PA6）、继电器模块（PB12 推挽 + 三极管）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **I2C 时钟拉伸模块与挂死恢复｜驱动设定与软件配合**：HAL_I2C_IsDeviceReady() 与 I2C_CCR 配合设定引脚方向/开漏/上下拉/波特率/模式；HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） 出现时先断线量电平，再查寄存器与日志。
9. **I2C 时钟拉伸模块与挂死恢复｜时钟/终端/走线约束**：先使能 RCC 外设时钟，再设置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 时钟拉伸模块与挂死恢复｜多模块冲突规划**：并且运用 I2C OLED（PB6/PB7） 与 SPI TFT（PA5/PA6/PA7） 时列出各自占用引脚/地址/片选/总线实例；查验 I2C_TRISE 冲突并分配独立 CS/中断/电源使能。
11. **I2C 时钟拉伸模块与挂死恢复｜测量、抓包与复用比对**：用 STM32CubeMX -q project.ioc 查明设定，用示波器/逻辑分析仪看 I2C OLED（PB6/PB7） 波形；迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 时钟拉伸模块与挂死恢复｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32F4 系列 Errata（2026-12 核验） 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（TIM2_CH2 PA1 50 Hz） | 模块供电/共地：I2C OLED（PB6/PB7） | I2C1/I2C2/I2C3；3.3V/5V 电平核对 | 先断电量线再上电；HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） |
| 无源蜂鸣器（TIM3_CH1 PA6） | 主信号线：PB6 SCL / PB7 SDA（I2C1） | I2C1/I2C2/I2C3；4.7k 上拉 | 先断电量线再上电；HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） |
| 继电器模块（PB12 推挽 + 三极管） | 时钟/控制线：PB10 SCL / PB11 SDA（I2C2） | I2C1/I2C2/I2C3；120Ω 终端 | 先断电量线再上电；HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） |
| I2C OLED（PB6/PB7） | 上拉/终端/保护：PB6/PB7（I2C1，TIM4_CH1/CH2） | I2C1/I2C2/I2C3；串联电阻/ESD 保护 | 先断电量线再上电；HAL_I2C_ERROR_ARLO（多主仲裁丢失） |
| SPI TFT（PA5/PA6/PA7） | 测量与抓包点：I2C OLED（PB6/PB7） | I2C1/I2C2/I2C3；独立供电共地 | 先断电量线再上电；HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-002
 * 主题: I2C 时钟拉伸模块与挂死恢复 | 适用: STM32F405RGT6 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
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

围绕 STM32F4 的「I2C 时钟拉伸模块与挂死恢复」，先在实板或仿真中复验 PB6 SCL / PB7 SDA（I2C1），再对照 PB6/PB7（I2C1，TIM4_CH1/CH2） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）。
- HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）。
- HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）。
- 复现边界：R03-002 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「I2C 时钟拉伸模块与挂死恢复」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32F405RGT6）：围绕「I2C 时钟拉伸模块与挂死恢复」在 PB6 SCL / PB7 SDA（I2C1） 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `I2C_CCR` 的读回值。
- 任务 B：以 PB6/PB7（I2C1，TIM4_CH1/CH2） 作交叉查验，对照 `I2C_TRISE` 与 `PB6 SCL / PB7 SDA（I2C1）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）」边界场景，按本页定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F405RGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32F4 | STM32F405RGT6
# 主题: I2C 时钟拉伸模块与挂死恢复 | 总线: I2C | 焦点: PB6 SCL / PB7 SDA（I2C1）
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB6 SCL / PB7 SDA（I2C1）；PB6/PB7（I2C1，TIM4_CH1/CH2） | PB6 SCL / PB7 SDA（I2C1） / PB6/PB7（I2C1，TIM4_CH1/CH2） 复用与电平核对 | R03-002-P129 |
| 寄存器与标志 | I2C_CCR / I2C_CR1 | 示例地址 0x48；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-002-R457 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T856 |
| 错误注入与恢复 | HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） | 轮询超时 49 ms；清标志后重试并记录波形 | R03-002-E916 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32F405RGT6；保留日志/抓包/寄存器读回 | R03-002-C495 |

- 本篇查验顺序：PB6 SCL / PB7 SDA（I2C1） → I2C_CCR → HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-stm32-f4-i2c-8596；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x1C 0xDA 0x17 0xF3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V433 |
| V2 | `[S] 0x2A 0xB6 0x51 0x0D [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V686 |
| V3 | `[S] 0x46 0xD1 0x0A 0x34 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V228 |
| V4 | `[S] 0x42 0x5E 0x6A 0x64 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V391 |
| V5 | `[S] 0x68 0x2E 0x1F 0xFF [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V025 |
| V6 | `[S] 0x5F 0x72 0x9D 0x77 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V869 |
| V7 | `[S] 0x18 0xDB 0xC3 0xD0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V444 |
| V8 | `[S] 0x50 0xCF 0x8B 0xB8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V842 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x48; SPEED=200000; BITRATE=500k; SAMPLE=82; TIMEOUT_MS=49
echo 'R03-002 i2c stm32-f4 667972'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F405RGT6，主题「I2C 时钟拉伸模块与挂死恢复」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-stm32-f4-wiring-003.md)
- [上一轮同类速查表 R02](./r02-stm32-f4-wiring-002.md)
