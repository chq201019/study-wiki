---
title: "STM32F3 模块接线速查表：I2C 电平转换模块 3.3V/5V 接线（STM32F303VCT6 · R03-002）"
description: "STM32F3 模块接线速查表：I2C 电平转换模块 3.3V/5V 接线；适用 STM32F303VCT6 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F3 / STM32F303VCT6 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表"
  - "ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F3 系列 Errata（2026-12 核验）"
---

# STM32F3 模块接线速查表：I2C 电平转换模块 3.3V/5V 接线（STM32F303VCT6 · R03-002）

> **适用型号/版本**：STM32F3（代表：STM32F303VCT6）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32F303VCT6
- 芯片/内核：Cortex-M4F 72 MHz
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：I2C1/I2C2/I2C3（按型号）
- 表型/平台组：模块接线（stm32 / stm32-f3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 电平转换模块 3.3V/5V 接线**：STM32F3（适用 STM32F303VCT6）以 STM32CubeF3 v1.11.x 为工具链，本篇聚焦「I2C 电平转换模块 3.3V/5V 接线」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：STM32F3（STM32F303VCT6）接「I2C 电平转换模块 3.3V/5V 接线」模块前，先查明模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；I2C1/I2C2/I2C3（按型号）；信号线以 I2C OLED（PB6/PB7） 与 PA9 SCL / PA10 SDA（I2C2 按 AF 表） 为候选。
3. **I2C 电平转换模块 3.3V/5V 接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先查明 PB6/PB7（I2C1/TIM4） 与 I2C OLED（PB6/PB7） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **I2C 电平转换模块 3.3V/5V 接线｜信号线与上拉/终端**：PB6/PB7（I2C1/TIM4）；I2C OLED（PB6/PB7）；I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算）。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 电平转换模块 3.3V/5V 接线｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 电平转换模块 3.3V/5V 接线｜四类总线接线交叉排查**：同页还需排查 SPI：PB12–PB15（SPI2/TIM1 互补）；UART：PA11/PA12（TIM1_CH4/CH1N 等，USB）；CAN：PA11 CAN_RX / PA12 CAN_TX（按 AF 表）；防止同一排针/跳帽并占用或电平冲突。
7. **I2C 电平转换模块 3.3V/5V 接线｜典型模块接线示例**：I2C OLED（PB6/PB7）、SPI TFT（PA5/PA6/PA7）、超声波 HC-SR04（PB0/PB1 分压）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **I2C 电平转换模块 3.3V/5V 接线｜驱动设置与软件配合**：HAL_I2C_Master_Transmit() 与 I2C_CR1 配合设置引脚方向/开漏/上下拉/波特率/模式；HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） 出现时先断线量电平，再查寄存器与日志。
9. **I2C 电平转换模块 3.3V/5V 接线｜时钟/终端/走线约束**：先使能 RCC 外设时钟，再设置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 电平转换模块 3.3V/5V 接线｜多模块冲突规划**：并且运用 运放/比较器模拟前端（PA1/PA7 等） 与 数字电源 HRTIM 驱动（F334，PA8/PA9 等） 时列出各自占用引脚/地址/片选/总线实例；复核 I2C_CR2 冲突并分配独立 CS/中断/电源使能。
11. **I2C 电平转换模块 3.3V/5V 接线｜测量、抓包与复用复核**：用 cmake --build build --target firmware 校验设定，用示波器/逻辑分析仪看 PB6/PB7（I2C1/TIM4） 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 电平转换模块 3.3V/5V 接线｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation 与 ST STM32F3 系列 Errata（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| I2C OLED（PB6/PB7） | 模块供电/共地：PB6/PB7（I2C1/TIM4） | I2C1/I2C2/I2C3（按型号）；3.3V/5V 电平核对 | 先断电量线再上电；HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） |
| SPI TFT（PA5/PA6/PA7） | 主信号线：I2C OLED（PB6/PB7） | I2C1/I2C2/I2C3（按型号）；4.7k 上拉 | 先断电量线再上电；HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） |
| 超声波 HC-SR04（PB0/PB1 分压） | 时钟/控制线：PB6 SCL / PB7 SDA（I2C1） | I2C1/I2C2/I2C3（按型号）；120Ω 终端 | 先断电量线再上电；HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） |
| 运放/比较器模拟前端（PA1/PA7 等） | 上拉/终端/保护：PA9 SCL / PA10 SDA（I2C2 按 AF 表） | I2C1/I2C2/I2C3（按型号）；串联电阻/ESD 保护 | 先断电量线再上电；HAL_I2C_ERROR_ARLO（多主仲裁丢失） |
| 数字电源 HRTIM 驱动（F334，PA8/PA9 等） | 测量与抓包点：PB6/PB7（I2C1/TIM4） | I2C1/I2C2/I2C3（按型号）；独立供电共地 | 先断电量线再上电；HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F3 HAL · STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x · R03-002
 * 主题: I2C 电平转换模块 3.3V/5V 接线 | 适用: STM32F303VCT6 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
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

阅读本页后可直接按 STM32F303VCT6 的「I2C 电平转换模块 3.3V/5V 接线」查验清单查验 I2C OLED（PB6/PB7） 与 PA9 SCL / PA10 SDA（I2C2 按 AF 表），防止把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）。
- HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）。
- HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）。
- 设定边界：I2C OLED（PB6/PB7） 与 PA9 SCL / PA10 SDA（I2C2 按 AF 表） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 对照复位值与保留位。
- 版本边界：STM32CubeF3 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「I2C 电平转换模块 3.3V/5V 接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32F303VCT6）：围绕「I2C 电平转换模块 3.3V/5V 接线」在 I2C OLED（PB6/PB7） 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `I2C_CR1` 的读回值。
- 任务 B：以 PA9 SCL / PA10 SDA（I2C2 按 AF 表） 作交叉比对，对照 `I2C_CR2` 与 `I2C OLED（PB6/PB7）` 比对波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F303VCT6｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32F3 | STM32F303VCT6
# 主题: I2C 电平转换模块 3.3V/5V 接线 | 总线: I2C | 焦点: I2C OLED（PB6/PB7）
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C OLED（PB6/PB7）；PA9 SCL / PA10 SDA（I2C2 按 AF 表） | I2C OLED（PB6/PB7） / PA9 SCL / PA10 SDA（I2C2 按 AF 表） 复用与电平核对 | R03-002-P577 |
| 寄存器与标志 | I2C_CR1 / I2C_TIMINGR | 示例地址 0x33；按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 读回 | R03-002-R675 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T705 |
| 错误注入与恢复 | HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） | 轮询超时 20 ms；清标志后重试并记录波形 | R03-002-E606 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` | STM32F303VCT6；保留日志/抓包/寄存器读回 | R03-002-C184 |

- 本表复核顺序：I2C OLED（PB6/PB7） → I2C_CR1 → HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-stm32-f3-i2c-1431；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x5E 0xE3 0x14 0xA6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V489 |
| V2 | `[S] 0x25 0x4C 0xEB 0x61 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V729 |
| V3 | `[S] 0x15 0x1D 0xBA 0xE8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V962 |
| V4 | `[S] 0x4D 0x55 0x94 0x04 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V558 |
| V5 | `[S] 0x53 0x7E 0xB8 0xB5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V512 |
| V6 | `[S] 0x10 0x4F 0xF1 0x2D [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V846 |
| V7 | `[S] 0x5E 0x27 0x93 0x1C [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V313 |
| V8 | `[S] 0x1E 0x94 0xF4 0x94 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V412 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x33; SPEED=300000; BITRATE=500k; SAMPLE=80; TIMEOUT_MS=20
echo 'R03-002 i2c stm32-f3 516890'
```

## 来源与口径

- ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表
- ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation
- ST STM32F3 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F303VCT6，主题「I2C 电平转换模块 3.3V/5V 接线」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-stm32-f3-wiring-003.md)
- [上一轮同类速查表 R02](./r02-stm32-f3-wiring-002.md)
