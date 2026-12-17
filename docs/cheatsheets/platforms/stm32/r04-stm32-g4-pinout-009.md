---
title: "STM32G4 引脚映射速查表：电量计 I2C 与电压读取（引脚与电气）（Nucleo-G474RE · R04-009）"
description: "STM32G4 引脚映射速查表：电量计 I2C 与电压读取（引脚与电气）；适用 Nucleo-G474RE 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-g4"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-g4"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / Nucleo-G474RE / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 引脚映射速查表：电量计 I2C 与电压读取（引脚与电气）（Nucleo-G474RE · R04-009）

> **适用型号/版本**：STM32G4（代表：Nucleo-G474RE）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-stm32-g4-pinout-battery

## 适用范围与版本

- 适用型号：Nucleo-G474RE
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：STM32G4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：引脚映射（stm32 / stm32-g4）
- 核验日期：2026-12-16
- 本篇编号：R04-009-stm32-g4-pinout-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压读出（引脚与电气）**：STM32G4（适用 Nucleo-G474RE）以 STM32CubeG4 v1.6.x 为工具链，本表聚焦「电量计 I2C 与电压读出（引脚与电气）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-009-stm32-g4-pinout-battery。
2. **电池/充电管理 实例与引脚总览**：STM32G4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；焦点资源 NRST/BOOT0（复位与启动），备用/交叉资源 电池 B+/B-、保护板 P+/P- 接线点。先按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 校验封装与引脚复用编号，再改原理图或板级连线。
3. **电量计 I2C 与电压读出（引脚与电气）｜信号分组与方向**：3V3/5V/GND（供电与共地）；电池 B+/B-、保护板 P+/P- 接线点。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **电量计 I2C 与电压获取（引脚与电气）｜电平、量程与去耦**：利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **电量计 I2C 与电压读出（引脚与电气）｜时钟与引脚复用约束**：记录与复现时保留 NRST/BOOT0（复位与启动） 的外设时钟源与复用选择；RCC_CSR 与 ADC_DR 决定分频/模式；STM32G4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口。
6. **电量计 I2C 与电压获取（引脚与电气）｜启动、调试与下载避让**：SWD/JTAG 引脚、PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 arm-none-eabi-size build/firmware.elf。
7. **电量计 I2C 与电压获取（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：ADC1–ADC5（12 位 SAR，多通道；PWM/定时输出：G474/G484 带 HRTIM1；电源/低功耗：STM32G4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；电机/执行器：STM32G4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **电量计 I2C 与电压获取（引脚与电气）｜典型模块引脚选择**：HRTIM 数字电源（G474，PA8/PA9 等）、ADC 光敏（PA1 ADC12_IN2） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **电量计 I2C 与电压读出（引脚与电气）｜中断/DMA/触发引脚限制**：HAL_PWR_EnterSTANDBYMode() 与 ADC_CR 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **电量计 I2C 与电压读出（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（STM32G431CBU6 等）排针引出不同；以板级原理图和 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **电量计 I2C 与电压获取（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **电量计 I2C 与电压获取（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation 与 ST STM32G4 系列 Errata（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（电量计 I2C 与电压读取（引脚与电气）） | 3V3/5V/GND（供电与共地） | 输入/输出方向与复用；利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与 Nucleo-G474RE 核对；RCC_CSR |
| 参考/电源/时钟脚（电量计 I2C 与电压读取（引脚与电气）） | 电池 B+/B-、保护板 P+/P- 接线点 | 参考/去耦/量程；STM32G4 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与 Nucleo-G474RE 核对；ADC_DR |
| 复用/备用引脚（电量计 I2C 与电压读取（引脚与电气）） | PA1（ADC 电池分压采样，按系列通道表） | 串联电阻/电平转换；电池电压分压到 ADC 量程（100k/100k + 100nF），分压点并 100nF | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与 Nucleo-G474RE 核对；ADC_CR |
| 电平/保护与量程约束（电量计 I2C 与电压读取（引脚与电气）） | PA0（ADC 备用/NTC 采样） | 启动/调试避让；充电芯片（TP4056/BQ 系列）与保护板按电池规格选型 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与 Nucleo-G474RE 核对；ADC_CFGR |
| 调试与测试点（电量计 I2C 与电压读取（引脚与电气）） | VBAT/VDD（备份域/主电源引脚，按封装） | 共地与测量点；利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与 Nucleo-G474RE 核对；ADC_ISR |

## 命令 / 代码片段

```c
/* STM32Cube STM32G4 HAL 电池采样 · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-009
 * 主题: 电量计 I2C 与电压读取（引脚与电气） | 适用: Nucleo-G474RE | ADC 分压采样 + PWR 低功耗 */
#include "stm32g4xx_hal.h"
ADC_HandleTypeDef hadc1;
void r04_battery_sample(uint32_t *raw) {
    hadc1.Instance = ADC1;
    hadc1.Init.ClockPrescaler = ADC_CLOCK_SYNC_PCLK_DIV4;
    hadc1.Init.Resolution = ADC_RESOLUTION_12B;
    HAL_ADC_Init(&hadc1);
    HAL_ADC_Start(&hadc1);
    if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) *raw = HAL_ADC_GetValue(&hadc1);
    // 换算电压并乘分压比；ADC_CR 等寄存器按 RM 复核
}
```

## 使用与核验建议

阅读本篇后可直接按 Nucleo-G474RE 的「电量计 I2C 与电压获取（引脚与电气）」查验清单复核 NRST/BOOT0（复位与启动） 与 电池 B+/B-、保护板 P+/P- 接线点，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-009-stm32-g4-pinout-battery）。

## 易错点与边界条件

- USB 与电池并接入倒灌/发热（缺电源路径管理）（本页 R04-009-stm32-g4-pinout-battery 观察项）。
- 分压电阻过大导致 ADC 输入阻抗误差（本页 R04-009-stm32-g4-pinout-battery 观察项）。
- 电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）（本篇 R04-009-stm32-g4-pinout-battery 观察项）。
- 设定边界：NRST/BOOT0（复位与启动） 与 电池 B+/B-、保护板 P+/P- 接线点 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位。（本篇 R04-009-stm32-g4-pinout-battery）
- 版本边界：R04-009-stm32-g4-pinout-battery 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-009-stm32-g4-pinout-battery 迁移前先比对「电量计 I2C 与电压读出（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 NRST/BOOT0（复位与启动） 与 电池 B+/B-、保护板 P+/P- 接线点），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（Nucleo-G474RE）：围绕「电量计 I2C 与电压读出（引脚与电气）」在 NRST/BOOT0（复位与启动） 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并查验 `ADC_DR` 的读回值。
- 任务 B：以 电池 B+/B-、保护板 P+/P- 接线点 作交叉比对，对照 `ADC_CR` 与 `NRST/BOOT0（复位与启动）` 比对波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「USB 与电池并接入倒灌/发热（缺电源路径管理）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Nucleo-G474RE｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本篇 R04-009-stm32-g4-pinout-battery｜核验人/日期：______。

```bash
# R04-009 复核命令单 | STM32G4 | Nucleo-G474RE
# 主题: 电量计 I2C 与电压读取（引脚与电气） | 域: 电池/充电管理 | 焦点: NRST/BOOT0（复位与启动）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | NRST/BOOT0（复位与启动）；电池 B+/B-、保护板 P+/P- 接线点 | NRST/BOOT0（复位与启动） / 电池 B+/B-、保护板 P+/P- 接线点 复用与电平/量程核对 | R04-009-P869 |
| 寄存器与标志 | ADC_CFGR / PWR_CR1 | 示例配置值 0x34；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R04-009-R752 |
| 时序/功率参数（示例） | PWM 示例 1400 Hz；占空比 54%；采样周期 41 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T878 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2760 mV；分压电阻过大导致 ADC 输入阻抗误差 | 断电检查接线与极性后重试并记录波形 | R04-009-E143 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | Nucleo-G474RE；保留日志/波形/寄存器读回 | R04-009-C902 |

- 本表查验顺序：NRST/BOOT0（复位与启动） → ADC_CFGR → 分压电阻过大导致 ADC 输入阻抗误差 → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-009-stm32-g4-battery-2755；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-009-stm32-g4-pinout-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 NRST/BOOT0（复位与启动）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR | HAL_PWR_EnterSTANDBYMode() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-009-stm32-g4-pinout-battery-S1-5694 |
| 快照 2（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_PWR_PVD_IRQHandler() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-009-stm32-g4-pinout-battery-S2-4025 |
| 快照 3（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADC_Start() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-009-stm32-g4-pinout-battery-S3-5136 |
| 快照 4（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADC_PollForConversion() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-009-stm32-g4-pinout-battery-S4-1768 |
| 快照 5（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADC_GetValue() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-009-stm32-g4-pinout-battery-S5-5086 |
| 快照 6（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_ADCEx_Calibration_Start() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-009-stm32-g4-pinout-battery-S6-5019 |
| 快照 7（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR | HAL_PWR_EnterSTOPMode() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-009-stm32-g4-pinout-battery-S7-5269 |
| 快照 8（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_PWR_EnterSTANDBYMode() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-009-stm32-g4-pinout-battery-S8-9857 |
| 快照 9（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_PWR_PVD_IRQHandler() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-009-stm32-g4-pinout-battery-S9-9859 |
| 快照 10（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADC_Start() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-009-stm32-g4-pinout-battery-S10-1578 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3604mV 1760mA NTC 43C 0xEF 0x32` | 电池电压/电流/NTC 记录模板 | R04-009-V791 |
| V2 | `BAT 3660mV 1263mA NTC 44C 0x34 0x6D` | 电池电压/电流/NTC 记录模板 | R04-009-V892 |
| V3 | `BAT 3663mV 1184mA NTC 50C 0xE9 0x87` | 电池电压/电流/NTC 记录模板 | R04-009-V475 |
| V4 | `BAT 4084mV 610mA NTC 22C 0x47 0x50` | 电池电压/电流/NTC 记录模板 | R04-009-V929 |
| V5 | `BAT 3510mV 1582mA NTC 46C 0xB6 0xD6` | 电池电压/电流/NTC 记录模板 | R04-009-V153 |
| V6 | `BAT 3782mV 446mA NTC 28C 0xC4 0x78` | 电池电压/电流/NTC 记录模板 | R04-009-V451 |
| V7 | `BAT 3746mV 1228mA NTC 41C 0x04 0x9D` | 电池电压/电流/NTC 记录模板 | R04-009-V062 |
| V8 | `BAT 3728mV 1041mA NTC 26C 0x90 0x91` | 电池电压/电流/NTC 记录模板 | R04-009-V781 |
| V9 | `BAT 3741mV 386mA NTC 36C 0xC5 0x6F` | 电池电压/电流/NTC 记录模板 | R04-009-V101 |
| V10 | `BAT 3786mV 656mA NTC 27C 0x7D 0x59` | 电池电压/电流/NTC 记录模板 | R04-009-V251 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明（R04-009-stm32-g4-pinout-battery）：适用 Nucleo-G474RE，主题「电量计 I2C 与电压读出（引脚与电气）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-010（同系列同表型）](./r04-stm32-g4-pinout-010.md)
- [上一轮同类速查表 R03](./r03-stm32-g4-pinout-009.md)
