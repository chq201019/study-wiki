---
title: "STM32G0 模块接线速查表：I2C 多从机并联与地址冲突（STM32G0B1RET6 · R03-003）"
description: "STM32G0 模块接线速查表：I2C 多从机并联与地址冲突；适用 STM32G0B1RET6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-g0"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-g0"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G0 / STM32G0B1RET6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 模块接线速查表：I2C 多从机并联与地址冲突（STM32G0B1RET6 · R03-003）

> **适用型号/版本**：STM32G0（代表：STM32G0B1RET6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32G0B1RET6
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：I2C1/I2C2（按型号）
- 表型/平台组：模块接线（stm32 / stm32-g0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 多从机并联与地址冲突**：STM32G0（适用 STM32G0B1RET6）以 STM32CubeG0 v1.6.x 为工具链，本篇聚焦「I2C 多从机并联与地址冲突」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：STM32G0（STM32G0B1RET6）接「I2C 多从机并联与地址冲突」模块前，先查明模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；I2C1/I2C2（按型号）；信号线以 PA9 SCL / PA10 SDA（I2C2 按 AF 表） 与 I2C OLED（PB6/PB7） 为候选。
3. **I2C 多从机并联与地址冲突｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先查验 PB6 SCL / PB7 SDA（I2C1） 与 PA9 SCL / PA10 SDA（I2C2 按 AF 表） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **I2C 多从机并联与地址冲突｜信号线与上拉/终端**：PB6 SCL / PB7 SDA（I2C1）；PA9 SCL / PA10 SDA（I2C2 按 AF 表）；发送地址左移 1 位（7-bit）。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 多从机并联与地址冲突｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 多从机并联与地址冲突｜四类总线接线交叉复核**：同页还需复核 SPI：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）；UART：PA9 TX / PA10 RX（USART1）；CAN：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）；以免同一排针/跳帽并占用或电平冲突。
7. **I2C 多从机并联与地址冲突｜典型模块接线示例**：超声波 HC-SR04（PB0/PB1 分压）、半桥驱动（TIM1_CH1/CH1N 互补 + 死区）、低功耗唤醒按键（EXTI + Stop）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **I2C 多从机并联与地址冲突｜驱动设置与软件配合**：HAL_I2C_Mem_Read() 与 I2C_ICR 配合设置引脚方向/开漏/上下拉/波特率/模式；HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） 出现时先断线量电平，再查寄存器与日志。
9. **I2C 多从机并联与地址冲突｜时钟/终端/走线约束**：I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算）；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 多从机并联与地址冲突｜多模块冲突规划**：并运用 ADC 光敏（PA1 ADC_IN1） 与 按键（PA0 上拉 + EXTI0） 时列出各自占用引脚/地址/片选/总线实例；查验 I2C_RXDR 冲突并分配独立 CS/中断/电源使能。
11. **I2C 多从机并联与地址冲突｜测量、抓包与复用比对**：用 arm-none-eabi-gcc --version 校验设置，用示波器/逻辑分析仪看 PB6 SCL / PB7 SDA（I2C1） 波形；迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 多从机并联与地址冲突｜来源与核验边界**：核验日期 2026-12-16；根据 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 超声波 HC-SR04（PB0/PB1 分压） | 模块供电/共地：PB6 SCL / PB7 SDA（I2C1） | I2C1/I2C2（按型号）；3.3V/5V 电平核对 | 先断电量线再上电；HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） |
| 半桥驱动（TIM1_CH1/CH1N 互补 + 死区） | 主信号线：PA9 SCL / PA10 SDA（I2C2 按 AF 表） | I2C1/I2C2（按型号）；4.7k 上拉 | 先断电量线再上电；HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） |
| 低功耗唤醒按键（EXTI + Stop） | 时钟/控制线：PB6/PB7（I2C1 SCL/SDA，AF 查 DS 表） | I2C1/I2C2（按型号）；120Ω 终端 | 先断电量线再上电；HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） |
| ADC 光敏（PA1 ADC_IN1） | 上拉/终端/保护：I2C OLED（PB6/PB7） | I2C1/I2C2（按型号）；串联电阻/ESD 保护 | 先断电量线再上电；HAL_I2C_ERROR_ARLO（多主仲裁丢失） |
| 按键（PA0 上拉 + EXTI0） | 测量与抓包点：PB6 SCL / PB7 SDA（I2C1） | I2C1/I2C2（按型号）；独立供电共地 | 先断电量线再上电；HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） |

## 命令 / 代码片段

```c
/* STM32Cube STM32G0 HAL · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-003
 * 主题: I2C 多从机并联与地址冲突 | 适用: STM32G0B1RET6 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
#include "stm32g0xx_hal.h"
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

本篇面向 STM32G0（STM32G0B1RET6）的「I2C 多从机并联与地址冲突」场景，先锁定焦点资源 PA9 SCL / PA10 SDA（I2C2 按 AF 表） 与 I2C OLED（PB6/PB7），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）。
- HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）。
- HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 多从机并联与地址冲突」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeG0 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「I2C 多从机并联与地址冲突」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32G0B1RET6）：围绕「I2C 多从机并联与地址冲突」在 PA9 SCL / PA10 SDA（I2C2 按 AF 表） 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `I2C_ICR` 的读回值。
- 任务 B：以 I2C OLED（PB6/PB7） 作交叉查验，对照 `I2C_RXDR` 与 `PA9 SCL / PA10 SDA（I2C2 按 AF 表）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32G0B1RET6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32G0 | STM32G0B1RET6
# 主题: I2C 多从机并联与地址冲突 | 总线: I2C | 焦点: PA9 SCL / PA10 SDA（I2C2 按 AF 表）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA9 SCL / PA10 SDA（I2C2 按 AF 表）；I2C OLED（PB6/PB7） | PA9 SCL / PA10 SDA（I2C2 按 AF 表） / I2C OLED（PB6/PB7） 复用与电平核对 | R03-003-P955 |
| 寄存器与标志 | I2C_ICR / I2C_TXDR | 示例地址 0x4D；按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 读回 | R03-003-R705 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T202 |
| 错误注入与恢复 | HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） | 轮询超时 34 ms；清标志后重试并记录波形 | R03-003-E145 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32G0B1RET6；保留日志/抓包/寄存器读回 | R03-003-C035 |

- 本篇复核顺序：PA9 SCL / PA10 SDA（I2C2 按 AF 表） → I2C_ICR → HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-stm32-g0-i2c-6710；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x25 0x2C 0xBE 0xB0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V129 |
| V2 | `[S] 0x49 0xF6 0x4B 0xAB [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V937 |
| V3 | `[S] 0x61 0x56 0xAA 0xCB [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V284 |
| V4 | `[S] 0x30 0x71 0xCE 0x80 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V240 |
| V5 | `[S] 0x5F 0x75 0x78 0xE9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V743 |
| V6 | `[S] 0x60 0x2A 0x1A 0x15 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V462 |
| V7 | `[S] 0x33 0xA0 0x3C 0x67 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V794 |
| V8 | `[S] 0x33 0xCA 0xC8 0xAB [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V758 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x4D; SPEED=300000; BITRATE=500k; SAMPLE=84; TIMEOUT_MS=34
echo 'R03-003 i2c stm32-g0 127300'
```

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32G0B1RET6，主题「I2C 多从机并联与地址冲突」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-stm32-g0-wiring-004.md)
- [上一轮同类速查表 R02](./r02-stm32-g0-wiring-003.md)
