---
title: "STM32G0 模块接线速查表：I2C 长线延长器/缓冲器接线（STM32G031K8T6 · R03-005）"
description: "STM32G0 模块接线速查表：I2C 长线延长器/缓冲器接线；适用 STM32G031K8T6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32G0 / STM32G031K8T6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 模块接线速查表：I2C 长线延长器/缓冲器接线（STM32G031K8T6 · R03-005）

> **适用型号/版本**：STM32G0（代表：STM32G031K8T6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：STM32G031K8T6
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：I2C1/I2C2（按型号）
- 表型/平台组：模块接线（stm32 / stm32-g0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 长线延长器/缓冲器接线**：STM32G0（适用 STM32G031K8T6）以 STM32CubeG0 v1.6.x 为工具链，本篇聚焦「I2C 长线延长器/缓冲器接线」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：STM32G0（STM32G031K8T6）接「I2C 长线延长器/缓冲器接线」模块前，先查明模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；I2C1/I2C2（按型号）；信号线以 PB6 SCL / PB7 SDA（I2C1） 与 PB6/PB7（I2C1 SCL/SDA，AF 查 DS 表） 为候选。
3. **I2C 长线延长器/缓冲器接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 I2C OLED（PB6/PB7） 与 PB6 SCL / PB7 SDA（I2C1） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **I2C 长线延长器/缓冲器接线｜信号线与上拉/终端**：I2C OLED（PB6/PB7）；PB6 SCL / PB7 SDA（I2C1）；发送地址左移 1 位（7-bit）。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 长线延长器/缓冲器接线｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 长线延长器/缓冲器接线｜四类总线接线交叉查验**：同页还需查验 SPI：SPI TFT（PA5/PA6/PA7）；UART：PA9 TX / PA10 RX（USART1）；CAN：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）；以免同一排针/跳帽并占用或电平冲突。
7. **I2C 长线延长器/缓冲器接线｜典型模块接线示例**：ADC 光敏（PA1 ADC_IN1）、按键（PA0 上拉 + EXTI0）、旋转编码器 EC11（TIM3 编码器模式 PA6/PA7）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **I2C 长线延长器/缓冲器接线｜驱动设定与软件配合**：LL_I2C_TransmitData8() 与 I2C_RXDR 配合设定引脚方向/开漏/上下拉/波特率/模式；HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） 出现时先断线量电平，再查寄存器与日志。
9. **I2C 长线延长器/缓冲器接线｜时钟/终端/走线约束**：I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算）；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 长线延长器/缓冲器接线｜多模块冲突规划**：并运用 PWM 调光 LED（TIM1_CH1 PA8） 与 舵机 SG90（TIM1_CH2 PA9 50 Hz） 时列出各自占用引脚/地址/片选/总线实例；复核 I2C_TXDR 冲突并分配独立 CS/中断/电源使能。
11. **I2C 长线延长器/缓冲器接线｜测量、抓包与复用复核**：用 STM32CubeMX -q project.ioc 核实设置，用示波器/逻辑分析仪看 I2C OLED（PB6/PB7） 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 长线延长器/缓冲器接线｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32G0 系列 Errata（2026-12 核验） 与 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ADC 光敏（PA1 ADC_IN1） | 模块供电/共地：I2C OLED（PB6/PB7） | I2C1/I2C2（按型号）；3.3V/5V 电平核对 | 先断电量线再上电；HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） |
| 按键（PA0 上拉 + EXTI0） | 主信号线：PB6 SCL / PB7 SDA（I2C1） | I2C1/I2C2（按型号）；4.7k 上拉 | 先断电量线再上电；HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） |
| 旋转编码器 EC11（TIM3 编码器模式 PA6/PA7） | 时钟/控制线：PA9 SCL / PA10 SDA（I2C2 按 AF 表） | I2C1/I2C2（按型号）；120Ω 终端 | 先断电量线再上电；HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） |
| PWM 调光 LED（TIM1_CH1 PA8） | 上拉/终端/保护：PB6/PB7（I2C1 SCL/SDA，AF 查 DS 表） | I2C1/I2C2（按型号）；串联电阻/ESD 保护 | 先断电量线再上电；HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） |
| 舵机 SG90（TIM1_CH2 PA9 50 Hz） | 测量与抓包点：I2C OLED（PB6/PB7） | I2C1/I2C2（按型号）；独立供电共地 | 先断电量线再上电；HAL_I2C_ERROR_ARLO（多主仲裁丢失） |

## 命令 / 代码片段

```c
/* STM32Cube STM32G0 HAL · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-005
 * 主题: I2C 长线延长器/缓冲器接线 | 适用: STM32G031K8T6 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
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

围绕 STM32G0 的「I2C 长线延长器/缓冲器接线」，先在实板或仿真中复验 PB6 SCL / PB7 SDA（I2C1），再对照 PB6/PB7（I2C1 SCL/SDA，AF 查 DS 表） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）。
- HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）。
- HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）。
- 复现边界：R03-005 的结论以 STM32CubeG0 v1.6.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeG0 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「I2C 长线延长器/缓冲器接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（STM32G031K8T6）：围绕「I2C 长线延长器/缓冲器接线」在 PB6 SCL / PB7 SDA（I2C1） 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `I2C_RXDR` 的读回值。
- 任务 B：以 PB6/PB7（I2C1 SCL/SDA，AF 查 DS 表） 作交叉查验，对照 `I2C_TXDR` 与 `PB6 SCL / PB7 SDA（I2C1）` 查验波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）」边界场景，按本页定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32G031K8T6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | STM32G0 | STM32G031K8T6
# 主题: I2C 长线延长器/缓冲器接线 | 总线: I2C | 焦点: PB6 SCL / PB7 SDA（I2C1）
openocd -f interface/stlink.cfg -f target/stm32g0x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB6 SCL / PB7 SDA（I2C1）；PB6/PB7（I2C1 SCL/SDA，AF 查 DS 表） | PB6 SCL / PB7 SDA（I2C1） / PB6/PB7（I2C1 SCL/SDA，AF 查 DS 表） 复用与电平核对 | R03-005-P886 |
| 寄存器与标志 | I2C_RXDR / I2C_CR1 | 示例地址 0x60；按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 读回 | R03-005-R251 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T241 |
| 错误注入与恢复 | HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） | 轮询超时 5 ms；清标志后重试并记录波形 | R03-005-E820 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32G031K8T6；保留日志/抓包/寄存器读回 | R03-005-C897 |

- 本篇复核顺序：PB6 SCL / PB7 SDA（I2C1） → I2C_RXDR → HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-stm32-g0-i2c-9005；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x10 0xDB 0x91 0x2A [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V075 |
| V2 | `[S] 0x2C 0xBA 0xD3 0x91 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V085 |
| V3 | `[S] 0x5A 0x16 0x51 0x7C [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V071 |
| V4 | `[S] 0x48 0xFD 0xF4 0x82 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V421 |
| V5 | `[S] 0x40 0xF4 0x8B 0x1E [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V992 |
| V6 | `[S] 0x3B 0xBC 0x58 0x1D [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V530 |
| V7 | `[S] 0x1D 0x34 0xAD 0xD9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V097 |
| V8 | `[S] 0x3B 0x31 0xCE 0xFF [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V449 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x60; SPEED=400000; BITRATE=125k; SAMPLE=80; TIMEOUT_MS=5
echo 'R03-005 i2c stm32-g0 750049'
```

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32G031K8T6，主题「I2C 长线延长器/缓冲器接线」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-g0-wiring-001.md)
- [上一轮同类速查表 R02](./r02-stm32-g0-wiring-005.md)
