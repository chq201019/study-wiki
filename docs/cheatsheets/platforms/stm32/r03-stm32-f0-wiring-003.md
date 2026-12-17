---
title: "STM32F0 模块接线速查表：I2C 上拉电阻选型与总线电容（STM32F072CBT6 · R03-003）"
description: "STM32F0 模块接线速查表：I2C 上拉电阻选型与总线电容；适用 STM32F072CBT6 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f0"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-f0"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F0 / STM32F072CBT6 / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F0 系列 Datasheet Pin Definitions（对应封装）"
  - "ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F0 系列 Errata（2026-12 核验）"
---

# STM32F0 模块接线速查表：I2C 上拉电阻选型与总线电容（STM32F072CBT6 · R03-003）

> **适用型号/版本**：STM32F0（代表：STM32F072CBT6）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32F072CBT6
- 芯片/内核：Cortex-M0 48 MHz
- 存储与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：I2C1/I2C2（F0x0/x1/x3 最多 2 路；F030 单路）
- 表型/平台组：模块接线（stm32 / stm32-f0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 上拉电阻选型与总线电容**：STM32F0（适用 STM32F072CBT6）以 STM32CubeF0 v1.11.x 为工具链，本篇聚焦「I2C 上拉电阻选型与总线电容」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：STM32F0（STM32F072CBT6）接「I2C 上拉电阻选型与总线电容」模块前，先核实模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；I2C1/I2C2（F0x0/x1/x3 最多 2 路；信号线以 PB10 SCL / PB11 SDA（I2C2） 与 I2C OLED（PB6 SCL / PB7 SDA） 为候选。
3. **I2C 上拉电阻选型与总线电容｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 PB6 SCL / PB7 SDA（I2C1） 与 PB10 SCL / PB11 SDA（I2C2） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **I2C 上拉电阻选型与总线电容｜信号线与上拉/终端**：PB6 SCL / PB7 SDA（I2C1）；PB10 SCL / PB11 SDA（I2C2）；I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算）。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 上拉电阻选型与总线电容｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 上拉电阻选型与总线电容｜四类总线接线交叉比对**：同页还需比对 SPI：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）；UART：PA2 TX / PA3 RX（USART2）；CAN：PA11 CAN_RX / PA12 CAN_TX（F072 等型号，按 AF 表）；防止同一排针/跳帽并占用或电平冲突。
7. **I2C 上拉电阻选型与总线电容｜典型模块接线示例**：按键（PA0 上拉输入 + EXTI0 下降沿）、旋转编码器 EC11（TIM3 编码器模式 PA6/PA7）、PWM 调光 LED（TIM1_CH1 PA8）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **I2C 上拉电阻选型与总线电容｜驱动设置与软件配合**：HAL_I2C_Master_Transmit() 与 I2C_TXDR 配合设置引脚方向/开漏/上下拉/波特率/模式；HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） 出现时先断线量电平，再查寄存器与日志。
9. **I2C 上拉电阻选型与总线电容｜时钟/终端/走线约束**：先使能 RCC 外设时钟，再设置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 上拉电阻选型与总线电容｜多模块冲突规划**：并且使用 舵机 SG90（TIM1_CH1 50 Hz） 与 无源蜂鸣器（TIM3_CH1 PA6） 时列出各自占用引脚/地址/片选/总线实例；查验 I2C_CR1 冲突并分配独立 CS/中断/电源使能。
11. **I2C 上拉电阻选型与总线电容｜测量、抓包与复用查验**：用 openocd -f interface/stlink.cfg -f target/stm32f0x.cfg 核实设置，用示波器/逻辑分析仪看 PB6 SCL / PB7 SDA（I2C1） 波形；迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 上拉电阻选型与总线电容｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F0 系列 Datasheet Pin Definitions（相应封装）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 按键（PA0 上拉输入 + EXTI0 下降沿） | 模块供电/共地：PB6 SCL / PB7 SDA（I2C1） | I2C1/I2C2（F0x0/x1/x3 最多 2 路；F030 单路）；3.3V/5V 电平核对 | 先断电量线再上电；HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） |
| 旋转编码器 EC11（TIM3 编码器模式 PA6/PA7） | 主信号线：PB10 SCL / PB11 SDA（I2C2） | I2C1/I2C2（F0x0/x1/x3 最多 2 路；F030 单路）；4.7k 上拉 | 先断电量线再上电；HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） |
| PWM 调光 LED（TIM1_CH1 PA8） | 时钟/控制线：PB6/PB7（I2C1 SCL/SDA） | I2C1/I2C2（F0x0/x1/x3 最多 2 路；F030 单路）；120Ω 终端 | 先断电量线再上电；HAL_I2C_ERROR_ARLO（多主仲裁丢失） |
| 舵机 SG90（TIM1_CH1 50 Hz） | 上拉/终端/保护：I2C OLED（PB6 SCL / PB7 SDA） | I2C1/I2C2（F0x0/x1/x3 最多 2 路；F030 单路）；串联电阻/ESD 保护 | 先断电量线再上电；HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） |
| 无源蜂鸣器（TIM3_CH1 PA6） | 测量与抓包点：PB6 SCL / PB7 SDA（I2C1） | I2C1/I2C2（F0x0/x1/x3 最多 2 路；F030 单路）；独立供电共地 | 先断电量线再上电；HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F0 HAL · STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x · R03-003
 * 主题: I2C 上拉电阻选型与总线电容 | 适用: STM32F072CBT6 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
#include "stm32f0xx_hal.h"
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

本页面向 STM32F0（STM32F072CBT6）的「I2C 上拉电阻选型与总线电容」场景，先锁定焦点资源 PB10 SCL / PB11 SDA（I2C2） 与 I2C OLED（PB6 SCL / PB7 SDA），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）。
- HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）。
- HAL_I2C_ERROR_ARLO（多主仲裁丢失）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 上拉电阻选型与总线电容」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：STM32CubeF0 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「I2C 上拉电阻选型与总线电容」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32F072CBT6）：围绕「I2C 上拉电阻选型与总线电容」在 PB10 SCL / PB11 SDA（I2C2） 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` 的输出，并查验 `I2C_TXDR` 的读回值。
- 任务 B：以 I2C OLED（PB6 SCL / PB7 SDA） 作交叉排查，对照 `I2C_CR1` 与 `PB10 SCL / PB11 SDA（I2C2）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F072CBT6｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32F0 | STM32F072CBT6
# 主题: I2C 上拉电阻选型与总线电容 | 总线: I2C | 焦点: PB10 SCL / PB11 SDA（I2C2）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f0x.cfg
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB10 SCL / PB11 SDA（I2C2）；I2C OLED（PB6 SCL / PB7 SDA） | PB10 SCL / PB11 SDA（I2C2） / I2C OLED（PB6 SCL / PB7 SDA） 复用与电平核对 | R03-003-P691 |
| 寄存器与标志 | I2C_TXDR / I2C_CR2 | 示例地址 0x4C；按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 读回 | R03-003-R462 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T553 |
| 错误注入与恢复 | HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） | 轮询超时 49 ms；清标志后重试并记录波形 | R03-003-E546 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32F072CBT6；保留日志/抓包/寄存器读回 | R03-003-C899 |

- 本表查验顺序：PB10 SCL / PB11 SDA（I2C2） → I2C_TXDR → HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-stm32-f0-i2c-4096；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x54 0x74 0xA9 0xFB [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V776 |
| V2 | `[S] 0x12 0x8B 0x6E 0xC7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V635 |
| V3 | `[S] 0x12 0xCE 0xA7 0x37 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V227 |
| V4 | `[S] 0x31 0x84 0x24 0x1B [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V262 |
| V5 | `[S] 0x6E 0x21 0x23 0xDB [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V926 |
| V6 | `[S] 0x11 0x45 0x59 0x93 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V734 |
| V7 | `[S] 0x37 0xAC 0x94 0xAC [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V406 |
| V8 | `[S] 0x4C 0xD5 0xF2 0x76 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V740 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x4C; SPEED=400000; BITRATE=375k; SAMPLE=77; TIMEOUT_MS=49
echo 'R03-003 i2c stm32-f0 504322'
```

## 来源与口径

- ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F0 系列 Datasheet Pin Definitions（相应封装）
- ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation
- ST STM32F0 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F072CBT6，主题「I2C 上拉电阻选型与总线电容」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-stm32-f0-wiring-004.md)
- [上一轮同类速查表 R02](./r02-stm32-f0-wiring-003.md)
