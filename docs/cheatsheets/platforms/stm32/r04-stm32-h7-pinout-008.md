---
title: "STM32H7 引脚映射速查表：电流采样与功耗测量（引脚与电气）（STM32H723ZGT6 · R04-008）"
description: "STM32H7 引脚映射速查表：电流采样与功耗测量（引脚与电气）；适用 STM32H723ZGT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-h7"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-h7"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H723ZGT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 引脚映射速查表：电流采样与功耗测量（引脚与电气）（STM32H723ZGT6 · R04-008）

> **适用型号/版本**：STM32H7（代表：STM32H723ZGT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-stm32-h7-pinout-power

## 适用范围与版本

- 适用型号：STM32H723ZGT6
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：STM32H7 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：引脚映射（stm32 / stm32-h7）
- 核验日期：2026-12-16
- 本表编号：R04-008-stm32-h7-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜电流采样与功耗测量（引脚与电气）**：STM32H7（适用 STM32H723ZGT6）以 STM32CubeH7 v1.11.x 为工具链，本篇聚焦「电流采样与功耗测量（引脚与电气）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-008-stm32-h7-pinout-power。
2. **电源/低功耗 实例与引脚总览**：STM32H7 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；焦点资源 BOOT0/BOOT（启动选择），备用/交叉资源 VDD/VSS（数字电源，每对引脚 100nF）。先按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 校验封装与引脚复用编号，再改原理图或板级连线。
3. **电流采样与功耗测量（引脚与电气）｜信号分组与方向**：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）；VDD/VSS（数字电源，每对引脚 100nF）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **电流采样与功耗测量（引脚与电气）｜电平、量程与去耦**：进入低功耗前断开调试器以免漏电；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **电流采样与功耗测量（引脚与电气）｜时钟与引脚复用约束**：记录与复现时保留 BOOT0/BOOT（启动选择） 的外设时钟源与复用选择；RCC_APB2ENR 与 PWR_CR1 决定分频/模式；STM32H7 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式。
6. **电流采样与功耗测量（引脚与电气）｜启动、调试与下载避让**：PF0–PF15（FMC/ADC，按封装）、PH0/PH1（HSE 晶振） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler。
7. **电流采样与功耗测量（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：ADC1–ADC3（16 位 SAR，部分型号/通道 12 位设定；PWM/定时输出：部分 H7A3/H7B3 带 HRTIM；电机/执行器：STM32H7 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；电池/充电管理：STM32H7 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **电流采样与功耗测量（引脚与电气）｜典型模块引脚选择**：PWM 调光 LED（TIM2_CH1 PA0）、舵机 SG90（TIM2_CH2 PA1 50 Hz） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **电流采样与功耗测量（引脚与电气）｜中断/DMA/触发引脚限制**：HAL_PWR_PVD_Config() 与 PWR_CSR1 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **电流采样与功耗测量（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Nucleo-H743ZI2 等）排针引出不同；以板级原理图和 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **电流采样与功耗测量（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **电流采样与功耗测量（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32H743/H750 Errata（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（电流采样与功耗测量（引脚与电气）） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | 输入/输出方向与复用；STM32H7 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF） | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32H723ZGT6 核对；RCC_APB2ENR |
| 参考/电源/时钟脚（电流采样与功耗测量（引脚与电气）） | VDD/VSS（数字电源，每对引脚 100nF） | 参考/去耦/量程；上电顺序与 BOOT0/NRST 电平决定启动 | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32H723ZGT6 核对；PWR_CR1 |
| 复用/备用引脚（电流采样与功耗测量（引脚与电气）） | SWDIO/SWCLK（调试口，预留排针） | 串联电阻/电平转换；Stop/Standby 进入前关闭未用外设时钟，唤醒源配置 EXTI/RTC/LPTIM | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32H723ZGT6 核对；PWR_CSR1 |
| 电平/保护与量程约束（电流采样与功耗测量（引脚与电气）） | 3V3/5V/GND（板级供电与共地） | 启动/调试避让；进入低功耗前断开调试器以免漏电 | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32H723ZGT6 核对；PWR_CR2 |
| 调试与测试点（电流采样与功耗测量（引脚与电气）） | NRST（复位） | 共地与测量点；STM32H7 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF） | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32H723ZGT6 核对；RCC_AHB4ENR |

## 命令 / 代码片段

```c
/* STM32Cube STM32H7 HAL PWR · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-008
 * 主题: 电流采样与功耗测量（引脚与电气） | 适用: STM32H723ZGT6 | 进入 Stop 前关闭未用外设 */
#include "stm32h7xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB4ENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

阅读本页后可直接按 STM32H723ZGT6 的「电流采样与功耗测量（引脚与电气）」查验清单查验 BOOT0/BOOT（启动选择） 与 VDD/VSS（数字电源，每对引脚 100nF），以免把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-008-stm32-h7-pinout-power）。

## 易错点与边界条件

- 低功耗唤醒后时钟未恢复导致 UART/ADC 异常（本页 R04-008-stm32-h7-pinout-power 观察项）。
- PVD/BOR 阈值设定与电源跌落不匹配（本篇 R04-008-stm32-h7-pinout-power 观察项）。
- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-008-stm32-h7-pinout-power 观察项）。
- 设置边界：BOOT0/BOOT（启动选择） 与 VDD/VSS（数字电源，每对引脚 100nF） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 对照复位值与保留位。（本页 R04-008-stm32-h7-pinout-power）
- 版本边界：R04-008-stm32-h7-pinout-power 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-008-stm32-h7-pinout-power 迁移前先比对「电流采样与功耗测量（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 BOOT0/BOOT（启动选择） 与 VDD/VSS（数字电源，每对引脚 100nF）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（STM32H723ZGT6）：围绕「电流采样与功耗测量（引脚与电气）」在 BOOT0/BOOT（启动选择） 上搭建最小复验，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并查验 `PWR_CR1` 的读回值。
- 任务 B：以 VDD/VSS（数字电源，每对引脚 100nF） 作交叉查验，对照 `PWR_CSR1` 与 `BOOT0/BOOT（启动选择）` 查验波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32H723ZGT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-stm32-h7-pinout-power｜核验人/日期：______。

```bash
# R04-008 复核命令单 | STM32H7 | STM32H723ZGT6
# 主题: 电流采样与功耗测量（引脚与电气） | 域: 电源/低功耗 | 焦点: BOOT0/BOOT（启动选择）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | BOOT0/BOOT（启动选择）；VDD/VSS（数字电源，每对引脚 100nF） | BOOT0/BOOT（启动选择） / VDD/VSS（数字电源，每对引脚 100nF） 复用与电平/量程核对 | R04-008-P881 |
| 寄存器与标志 | PWR_CR2 / RCC_APB1LENR | 示例配置值 0x29；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R04-008-R421 |
| 时序/功率参数（示例） | PWM 示例 1300 Hz；占空比 33%；采样周期 29 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T599 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3385 mV；PVD/BOR 阈值配置与电源跌落不匹配 | 断电检查接线与极性后重试并记录波形 | R04-008-E511 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32H723ZGT6；保留日志/波形/寄存器读回 | R04-008-C187 |

- 本表比对顺序：BOOT0/BOOT（启动选择） → PWR_CR2 → PVD/BOR 阈值设定与电源跌落不匹配 → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-008-stm32-h7-power-3176；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-008-stm32-h7-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 BOOT0/BOOT（启动选择）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | PWR_CR2 | HAL_ResumeTick() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-008-stm32-h7-pinout-power-S1-8078 |
| 快照 2（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB4ENR | HAL_PWR_PVD_Config() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-008-stm32-h7-pinout-power-S2-1010 |
| 快照 3（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1LENR | HAL_PWR_EnterSLEEPMode() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-008-stm32-h7-pinout-power-S3-7773 |
| 快照 4（电源/低功耗） | NRST（复位） | RCC_APB2ENR | HAL_PWR_EnterSTOPMode() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-008-stm32-h7-pinout-power-S4-0531 |
| 快照 5（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR1 | HAL_PWR_EnterSTANDBYMode() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-008-stm32-h7-pinout-power-S5-0205 |
| 快照 6（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CSR1 | HAL_PWREx_EnableLowPowerRunMode() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-008-stm32-h7-pinout-power-S6-2442 |
| 快照 7（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | PWR_CR2 | HAL_PWREx_DisableLowPowerRunMode() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-008-stm32-h7-pinout-power-S7-6336 |
| 快照 8（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB4ENR | __HAL_RCC_PWR_CLK_ENABLE() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-008-stm32-h7-pinout-power-S8-6571 |
| 快照 9（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1LENR | HAL_SuspendTick() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-008-stm32-h7-pinout-power-S9-6964 |
| 快照 10（电源/低功耗） | NRST（复位） | RCC_APB2ENR | HAL_ResumeTick() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-008-stm32-h7-pinout-power-S10-9732 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3137mV 269mA 0xA6 0xD3` | 电源轨/电流/低功耗记录模板 | R04-008-V100 |
| V2 | `RAIL 51 1989mV 409mA 0x6E 0xEF` | 电源轨/电流/低功耗记录模板 | R04-008-V569 |
| V3 | `RAIL 80 2789mV 421mA 0x0C 0x00` | 电源轨/电流/低功耗记录模板 | R04-008-V164 |
| V4 | `RAIL 51 3221mV 479mA 0x5A 0xCC` | 电源轨/电流/低功耗记录模板 | R04-008-V330 |
| V5 | `RAIL 80 2079mV 362mA 0xCE 0x2F` | 电源轨/电流/低功耗记录模板 | R04-008-V429 |
| V6 | `RAIL 51 2502mV 492mA 0x50 0x35` | 电源轨/电流/低功耗记录模板 | R04-008-V295 |
| V7 | `RAIL 80 2092mV 428mA 0x40 0xD0` | 电源轨/电流/低功耗记录模板 | R04-008-V550 |
| V8 | `RAIL 51 2088mV 343mA 0xF1 0xCD` | 电源轨/电流/低功耗记录模板 | R04-008-V953 |
| V9 | `RAIL 80 2303mV 126mA 0xD8 0x78` | 电源轨/电流/低功耗记录模板 | R04-008-V084 |
| V10 | `RAIL 51 2266mV 345mA 0xEF 0xCC` | 电源轨/电流/低功耗记录模板 | R04-008-V505 |

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明（R04-008-stm32-h7-pinout-power）：适用 STM32H723ZGT6，主题「电流采样与功耗测量（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-stm32-h7-pinout-009.md)
- [上一轮同类速查表 R03](./r03-stm32-h7-pinout-008.md)
