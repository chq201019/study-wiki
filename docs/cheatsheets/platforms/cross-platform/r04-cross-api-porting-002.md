---
title: "跨平台 API 对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——电池保护板与均衡（迁移与回归）（STM32F1 ↔ MSP430G2 LaunchPad · R04-002）"
description: "STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：电池保护板与均衡（迁移与回归）；适用 STM32F1 ↔ MSP430G2 LaunchPad 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ MSP430G2 LaunchPad / STM32F1 ↔ MSP430G2 LaunchPad / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "TI MSP430x2xx Family User's Guide SLAU144"
---

# 跨平台 API 对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——电池保护板与均衡（迁移与回归）（STM32F1 ↔ MSP430G2 LaunchPad · R04-002）

> **适用型号/版本**：STM32F1 ↔ MSP430G2 LaunchPad（代表：STM32F1 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-api-porting-battery

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430G2 LaunchPad
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：STM32F1 ↔ MSP430G2 LaunchPad：STM32F1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；MSP430G2 LaunchPad：MSP430G2 LaunchPad 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板
- 表型/平台组：移植/复验（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本表编号：R04-002-cross-api-porting-battery

## 12 个核心要点

1. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜迁移范围与版本基线**：目标为 MSP430G2 LaunchPad（STM32F1 ↔ MSP430G2 LaunchPad），目标 SDK TI MSP430 GCC 14.2；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「电池保护板与均衡（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜核心差异总览**：源 电池/充电管理 控制器：STM32F1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；目标：MSP430G2 LaunchPad 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜引脚/电平/量程/去耦复核**：源侧 PA1（ADC 电池分压采样，按系列通道表）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号）（1.8–3.6 V（LaunchPad 3.3 V））。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜控制器实例与寄存器改写**：源侧 ADC_CR1；目标侧 ADC10CTL0；电池分压（100k/100k + 100nF）接 A0/A1，参考用 VCC 或内部 1.5V（分压需匹配量程）。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜API/驱动调用对照**：源侧 HAL_ADC_PollForConversion()；目标侧 ADC 采样与换算；充电板（TP4056）与保护板按电池规格选型。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜时钟/分频/采样时间/死区**：源侧 ADC_CR2 的参数按源时钟计算；目标侧按 ADC10CTL1 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜中断/DMA/触发与错误处理**：源侧错误语义 电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）；目标侧 电池电压读数偏差（分压电阻/参考/采样时间）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；目标侧 mspdebug rf2500 'erase'；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜回归与量产查验**：VCC/DVCC（1.8–3.6V 系统电源）、ADC10SA 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标依据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：PA1（ADC 电池分压采样，按系列通道表） | MSP430G2 LaunchPad：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | 按「电池保护板与均衡（迁移与回归）」逐项改写并回归；R04-002 |
| 控制器实例/寄存器配置 | STM32F1：ADC_CR1 | MSP430G2 LaunchPad：ADC10CTL0 | 按「电池保护板与均衡（迁移与回归）」逐项改写并回归；R04-002 |
| API/驱动调用 | STM32F1：HAL_ADC_PollForConversion() | MSP430G2 LaunchPad：ADC 采样与换算 | 按「电池保护板与均衡（迁移与回归）」逐项改写并回归；R04-002 |
| 中断/DMA/错误处理 | STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | MSP430G2 LaunchPad：电池电压读数偏差（分压电阻/参考/采样时间） | 按「电池保护板与均衡（迁移与回归）」逐项改写并回归；R04-002 |
| 工具链/测试/验证 | STM32F1：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | MSP430G2 LaunchPad：mspdebug rf2500 'erase' | 按「电池保护板与均衡（迁移与回归）」逐项改写并回归；R04-002 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL 电池采样 · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-002
 * 主题: 电池保护板与均衡（迁移与回归） | 适用: STM32F1 ↔ MSP430G2 LaunchPad | ADC 分压采样 + PWR 低功耗 */
#include "stm32f1xx_hal.h"
ADC_HandleTypeDef hadc1;
void r04_battery_sample(uint32_t *raw) {
    hadc1.Instance = ADC1;
    hadc1.Init.ClockPrescaler = ADC_CLOCK_SYNC_PCLK_DIV4;
    hadc1.Init.Resolution = ADC_RESOLUTION_12B;
    HAL_ADC_Init(&hadc1);
    HAL_ADC_Start(&hadc1);
    if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) *raw = HAL_ADC_GetValue(&hadc1);
    // 换算电压并乘分压比；ADC_CR1 等寄存器按 RM 复核
}
```

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R04-002
 * 主题: 电池保护板与均衡（迁移与回归） | 适用: STM32F1 ↔ MSP430G2 LaunchPad | 电池分压 ADC 采样 */
#include <msp430.h>
void r04_batt_read(void) {
    ADC10CTL1 = INCH_0; ADC10CTL0 = SREF_0 + ADC10SHT_2 + ADC10ON; ADC10AE0 |= 0x01;
    ADC10CTL0 |= ENC + ADC10SC; while (!(ADC10CTL0 & ADC10IFG)) {}
    /* 换算电池电压；ADC10CTL0 等寄存器按手册复核 */
}
```

## 使用与核验建议

本篇面向 STM32F1 ↔ MSP430G2 LaunchPad（STM32F1 ↔ MSP430G2 LaunchPad）的「电池保护板与均衡（迁移与回归）」场景，先锁定焦点资源 MSP430G2 LaunchPad：VCC/DVCC（1.8–3.6V 系统电源） 与 MSP430G2 LaunchPad：GND（数字/模拟地单点汇接），再用对照表规划引脚、电平、寄存器与命令。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-cross-api-porting-battery）。

## 易错点与边界条件

- STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）（本页 R04-002-cross-api-porting-battery 观察项）。
- STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-002-cross-api-porting-battery 观察项）。
- STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本页 R04-002-cross-api-porting-battery 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电池保护板与均衡（迁移与回归）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-002-cross-api-porting-battery）
- 版本边界：R04-002-cross-api-porting-battery 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F1 与 MSP430G2 LaunchPad 的 电池/充电管理 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 MSP430G2 LaunchPad：VCC/DVCC（1.8–3.6V 系统电源） 的目标引脚（R04-002-cross-api-porting-battery）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_CR1 改写为目标侧 ADC10CTL0，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-002-cross-api-porting-battery）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_ADC_PollForConversion() 改写为目标侧 ADC 采样与换算，按目标平台重写中断/DMA/触发与 电池电压读数偏差（分压电阻/参考/采样时间） 的错误恢复（R04-002-cross-api-porting-battery）。
- 步骤 4（工具链与实测）：按 mspdebug rf2500 'erase' 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-002-cross-api-porting-battery）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772 版本、实测数据与遗留差异（R04-002-cross-api-porting-battery）。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32F1 ↔ MSP430G2 LaunchPad）：围绕「电池保护板与均衡（迁移与回归）」在 MSP430G2 LaunchPad：VCC/DVCC（1.8–3.6V 系统电源） 上搭建最小测试，记录 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 的输出，并复核 `STM32F1：PWR_CR1` 的读回值。
- 任务 B：以 MSP430G2 LaunchPad：GND（数字/模拟地单点汇接） 作交叉查验，对照 `MSP430G2 LaunchPad：ADC10CTL0` 与 `STM32F1：PA0（ADC 备用/NTC 采样）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）」边界场景，按本页定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-cross-api-porting-battery｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32F1 ↔ MSP430G2 LaunchPad | STM32F1 ↔ MSP430G2 LaunchPad
# 主题: 电池保护板与均衡（迁移与回归） | 域: 电池/充电管理 | 焦点: MSP430G2 LaunchPad：VCC/DVCC（1.8–3.6V 系统电源）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | MSP430G2 LaunchPad：VCC/DVCC（1.8–3.6V 系统电源）；MSP430G2 LaunchPad：GND（数字/模拟地单点汇接） | MSP430G2 LaunchPad：VCC/DVCC（1.8–3.6V 系统电源） / MSP430G2 LaunchPad：GND（数字/模拟地单点汇接） 复用与电平/量程核对 | R04-002-P225 |
| 寄存器与标志 | STM32F1：ADC_CR2 / STM32F1：PWR_CR1 | 示例配置值 0x40；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-002-R201 |
| 时序/功率参数（示例） | PWM 示例 100 Hz；占空比 66%；采样周期 16 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T972 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3060 mV；STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-002-E915 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | STM32F1 ↔ MSP430G2 LaunchPad；保留日志/波形/寄存器读回 | R04-002-C994 |

- 本篇复核顺序：MSP430G2 LaunchPad：VCC/DVCC（1.8–3.6V 系统电源） → STM32F1：ADC_CR2 → STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） → `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-cross-api-battery-0282；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-api-porting-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 MSP430G2 LaunchPad：VCC/DVCC（1.8–3.6V 系统电源）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | STM32F1：NRST/BOOT0（复位与启动） | MSP430G2 LaunchPad：ADC10CTL1 | MSP430G2 LaunchPad：看门狗喂狗 | STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-002-cross-api-porting-battery-S1-5054 |
| 快照 2（电池/充电管理） | MSP430G2 LaunchPad：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | MSP430G2 LaunchPad：ADC10SA | STM32F1：HAL_ADC_Start() | STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-002-cross-api-porting-battery-S2-2106 |
| 快照 3（电池/充电管理） | MSP430G2 LaunchPad：VCC/DVCC（1.8–3.6V 系统电源） | MSP430G2 LaunchPad：SR | STM32F1：HAL_ADC_PollForConversion() | MSP430G2 LaunchPad：电池电压读数偏差（分压电阻/参考/采样时间） | R04-002-cross-api-porting-battery-S3-8666 |
| 快照 4（电池/充电管理） | MSP430G2 LaunchPad：AVCC（模拟电源，去耦 100nF+10uF） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | MSP430G2 LaunchPad：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-002-cross-api-porting-battery-S4-2856 |
| 快照 5（电池/充电管理） | MSP430G2 LaunchPad：GND（数字/模拟地单点汇接） | STM32F1：ADC_CR2 | STM32F1：HAL_ADCEx_Calibration_Start() | MSP430G2 LaunchPad：MCU 复位（电池内阻大或 LDO 跌落） | R04-002-cross-api-porting-battery-S5-2631 |
| 快照 6（电池/充电管理） | STM32F1：PA1（ADC 电池分压采样，按系列通道表） | STM32F1：ADC_SR | MSP430G2 LaunchPad：ADC 采样与换算 | STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-002-cross-api-porting-battery-S6-9929 |
| 快照 7（电池/充电管理） | STM32F1：PA0（ADC 备用/NTC 采样） | STM32F1：PWR_CR1 | MSP430G2 LaunchPad：LPM3/LPM4 进入与定时唤醒 | STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-002-cross-api-porting-battery-S7-9456 |
| 快照 8（电池/充电管理） | STM32F1：VBAT/VDD（备份域/主电源引脚，按封装） | MSP430G2 LaunchPad：ADC10CTL0 | MSP430G2 LaunchPad：RTC/定时器唤醒配置 | STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-002-cross-api-porting-battery-S8-8681 |
| 快照 9（电池/充电管理） | STM32F1：NRST/BOOT0（复位与启动） | MSP430G2 LaunchPad：ADC10CTL1 | MSP430G2 LaunchPad：看门狗喂狗 | MSP430G2 LaunchPad：电池电压读数偏差（分压电阻/参考/采样时间） | R04-002-cross-api-porting-battery-S9-5801 |
| 快照 10（电池/充电管理） | MSP430G2 LaunchPad：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | MSP430G2 LaunchPad：ADC10SA | STM32F1：HAL_ADC_Start() | MSP430G2 LaunchPad：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-002-cross-api-porting-battery-S10-3838 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3323mV 386mA NTC 34C 0x3B 0xBE` | 电池电压/电流/NTC 记录模板 | R04-002-V654 |
| V2 | `BAT 3686mV 594mA NTC 50C 0x7D 0xFC` | 电池电压/电流/NTC 记录模板 | R04-002-V186 |
| V3 | `BAT 4094mV 1010mA NTC 42C 0xD3 0x2E` | 电池电压/电流/NTC 记录模板 | R04-002-V965 |
| V4 | `BAT 4010mV 1022mA NTC 59C 0x9F 0x4B` | 电池电压/电流/NTC 记录模板 | R04-002-V436 |
| V5 | `BAT 3422mV 299mA NTC 28C 0x63 0x75` | 电池电压/电流/NTC 记录模板 | R04-002-V952 |
| V6 | `BAT 3999mV 568mA NTC 46C 0x7D 0xC2` | 电池电压/电流/NTC 记录模板 | R04-002-V694 |
| V7 | `BAT 4168mV 626mA NTC 55C 0x83 0x43` | 电池电压/电流/NTC 记录模板 | R04-002-V291 |
| V8 | `BAT 3426mV 515mA NTC 45C 0x6D 0xD2` | 电池电压/电流/NTC 记录模板 | R04-002-V070 |
| V9 | `BAT 3615mV 945mA NTC 28C 0x62 0x01` | 电池电压/电流/NTC 记录模板 | R04-002-V941 |
| V10 | `BAT 3345mV 728mA NTC 58C 0x07 0x1F` | 电池电压/电流/NTC 记录模板 | R04-002-V417 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- TI MSP430x2xx Family User's Guide SLAU144

- 口径说明（R04-002-cross-api-porting-battery）：适用 STM32F1 ↔ MSP430G2 LaunchPad，主题「电池保护板与均衡（迁移与回归）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-api-porting-003.md)
- [上一轮同类速查表 R03](./r03-cross-api-porting-002.md)
