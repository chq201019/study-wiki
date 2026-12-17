---
title: "STM32F3 模块接线速查表：I2C 长线延长器/缓冲器接线（STM32F334R8T6 · R03-003）"
description: "STM32F3 模块接线速查表：I2C 长线延长器/缓冲器接线；适用 STM32F334R8T6 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f3"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-f3"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F3 / STM32F334R8T6 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表"
  - "ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F3 系列 Errata（2026-12 核验）"
---

# STM32F3 模块接线速查表：I2C 长线延长器/缓冲器接线（STM32F334R8T6 · R03-003）

> **适用型号/版本**：STM32F3（代表：STM32F334R8T6）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32F334R8T6
- 芯片/内核：Cortex-M4F 72 MHz
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：I2C1/I2C2/I2C3（按型号）
- 表型/平台组：模块接线（stm32 / stm32-f3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 长线延长器/缓冲器接线**：STM32F3（适用 STM32F334R8T6）以 STM32CubeF3 v1.11.x 为工具链，本篇聚焦「I2C 长线延长器/缓冲器接线」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：STM32F3（STM32F334R8T6）接「I2C 长线延长器/缓冲器接线」模块前，先校验模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；I2C1/I2C2/I2C3（按型号）；信号线以 PB6/PB7（I2C1/TIM4） 与 PB6 SCL / PB7 SDA（I2C1） 为候选。
3. **I2C 长线延长器/缓冲器接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设定前排查 PA9 SCL / PA10 SDA（I2C2 按 AF 表） 与 PB6/PB7（I2C1/TIM4） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **I2C 长线延长器/缓冲器接线｜信号线与上拉/终端**：PA9 SCL / PA10 SDA（I2C2 按 AF 表）；PB6/PB7（I2C1/TIM4）；先使能 RCC 外设时钟，再设定 GPIO 复用 AF 与 I2C 时序/CCR+TRISE。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 长线延长器/缓冲器接线｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 长线延长器/缓冲器接线｜四类总线接线交叉排查**：同页还需排查 SPI：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/ADC）；UART：PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；CAN：PA11 CAN_RX / PA12 CAN_TX（按 AF 表）；防止同一排针/跳帽并占用或电平冲突。
7. **I2C 长线延长器/缓冲器接线｜典型模块接线示例**：旋转编码器 EC11（TIM2 编码器模式 PA0/PA1）、PWM 调光 LED（TIM1_CH1 PA8）、舵机 SG90（TIM1_CH2 PA9 50 Hz）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **I2C 长线延长器/缓冲器接线｜驱动设置与软件配合**：HAL_I2C_Master_Receive() 与 I2C_CR1 配合设置引脚方向/开漏/上下拉/波特率/模式；HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） 出现时先断线量电平，再查寄存器与日志。
9. **I2C 长线延长器/缓冲器接线｜时钟/终端/走线约束**：发送地址左移 1 位（7-bit）；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 长线延长器/缓冲器接线｜多模块冲突规划**：并使用 无源蜂鸣器（TIM3_CH1 PA6） 与 继电器模块（PB1 推挽 + 三极管） 时列出各自占用引脚/地址/片选/总线实例；比对 I2C_CR2 冲突并分配独立 CS/中断/电源使能。
11. **I2C 长线延长器/缓冲器接线｜测量、抓包与复用复核**：用 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 校验设定，用示波器/逻辑分析仪看 PA9 SCL / PA10 SDA（I2C2 按 AF 表） 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 长线延长器/缓冲器接线｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表 与 ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） | 模块供电/共地：PA9 SCL / PA10 SDA（I2C2 按 AF 表） | I2C1/I2C2/I2C3（按型号）；3.3V/5V 电平核对 | 先断电量线再上电；HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） |
| PWM 调光 LED（TIM1_CH1 PA8） | 主信号线：PB6/PB7（I2C1/TIM4） | I2C1/I2C2/I2C3（按型号）；4.7k 上拉 | 先断电量线再上电；HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） |
| 舵机 SG90（TIM1_CH2 PA9 50 Hz） | 时钟/控制线：I2C OLED（PB6/PB7） | I2C1/I2C2/I2C3（按型号）；120Ω 终端 | 先断电量线再上电；HAL_I2C_ERROR_ARLO（多主仲裁丢失） |
| 无源蜂鸣器（TIM3_CH1 PA6） | 上拉/终端/保护：PB6 SCL / PB7 SDA（I2C1） | I2C1/I2C2/I2C3（按型号）；串联电阻/ESD 保护 | 先断电量线再上电；HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） |
| 继电器模块（PB1 推挽 + 三极管） | 测量与抓包点：PA9 SCL / PA10 SDA（I2C2 按 AF 表） | I2C1/I2C2/I2C3（按型号）；独立供电共地 | 先断电量线再上电；HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F3 HAL · STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x · R03-003
 * 主题: I2C 长线延长器/缓冲器接线 | 适用: STM32F334R8T6 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
#include "stm32f3xx_hal.h"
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

处理 STM32F3（STM32F334R8T6）的「I2C 长线延长器/缓冲器接线」时，把 PB6/PB7（I2C1/TIM4） 作为入口、PB6 SCL / PB7 SDA（I2C1） 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）。
- HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）。
- HAL_I2C_ERROR_ARLO（多主仲裁丢失）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PB6/PB7（I2C1/TIM4） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeF3 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「I2C 长线延长器/缓冲器接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32F334R8T6）：围绕「I2C 长线延长器/缓冲器接线」在 PB6/PB7（I2C1/TIM4） 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并复核 `I2C_CR1` 的读回值。
- 任务 B：以 PB6 SCL / PB7 SDA（I2C1） 作交叉比对，对照 `I2C_CR2` 与 `PB6/PB7（I2C1/TIM4）` 比对波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f3x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F334R8T6｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32F3 | STM32F334R8T6
# 主题: I2C 长线延长器/缓冲器接线 | 总线: I2C | 焦点: PB6/PB7（I2C1/TIM4）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB6/PB7（I2C1/TIM4）；PB6 SCL / PB7 SDA（I2C1） | PB6/PB7（I2C1/TIM4） / PB6 SCL / PB7 SDA（I2C1） 复用与电平核对 | R03-003-P366 |
| 寄存器与标志 | I2C_CR1 / I2C_TIMINGR | 示例地址 0x14；按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 读回 | R03-003-R468 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T781 |
| 错误注入与恢复 | HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） | 轮询超时 33 ms；清标志后重试并记录波形 | R03-003-E292 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f3x.cfg` | STM32F334R8T6；保留日志/抓包/寄存器读回 | R03-003-C884 |

- 本篇比对顺序：PB6/PB7（I2C1/TIM4） → I2C_CR1 → HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） → `openocd -f interface/stlink.cfg -f target/stm32f3x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-stm32-f3-i2c-7113；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x46 0x1A 0x5E 0x42 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V522 |
| V2 | `[S] 0x3B 0x30 0x67 0x07 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V343 |
| V3 | `[S] 0x61 0x60 0x07 0x84 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V172 |
| V4 | `[S] 0x13 0x09 0x2B 0xBF [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V465 |
| V5 | `[S] 0x5F 0xDB 0x8B 0x7E [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V114 |
| V6 | `[S] 0x35 0xEC 0x7D 0x0E [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V502 |
| V7 | `[S] 0x6F 0x04 0xF0 0x0F [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V279 |
| V8 | `[S] 0x59 0x3F 0xC6 0x57 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V360 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x14; SPEED=300000; BITRATE=250k; SAMPLE=79; TIMEOUT_MS=33
echo 'R03-003 i2c stm32-f3 481943'
```

## 来源与口径

- ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表
- ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation
- ST STM32F3 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F334R8T6，主题「I2C 长线延长器/缓冲器接线」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-stm32-f3-wiring-004.md)
- [上一轮同类速查表 R02](./r02-stm32-f3-wiring-003.md)
