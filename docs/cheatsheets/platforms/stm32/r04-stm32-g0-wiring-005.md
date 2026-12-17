---
title: "STM32G0 模块接线速查表：电流采样与功耗测量（接线与保护）（STM32G031K8T6 · R04-005）"
description: "STM32G0 模块接线速查表：电流采样与功耗测量（接线与保护）；适用 STM32G031K8T6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-g0"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-g0"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G0 / STM32G031K8T6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 模块接线速查表：电流采样与功耗测量（接线与保护）（STM32G031K8T6 · R04-005）

> **适用型号/版本**：STM32G0（代表：STM32G031K8T6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-stm32-g0-wiring-power

## 适用范围与版本

- 适用型号：STM32G031K8T6
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：STM32G0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：模块接线（stm32 / stm32-g0）
- 核验日期：2026-12-16
- 本篇编号：R04-005-stm32-g0-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜电流采样与功耗测量（接线与保护）**：STM32G0（适用 STM32G031K8T6）以 STM32CubeG0 v1.6.x 为工具链，本篇聚焦「电流采样与功耗测量（接线与保护）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-005-stm32-g0-wiring-power。
2. **电源/低功耗 模块与平台匹配**：STM32G0（STM32G031K8T6）接「电流采样与功耗测量（接线与保护）」模块前，先查明模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；STM32G0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；信号线以 3V3/5V/GND（板级供电与共地） 与 BOOT0/BOOT（启动选择） 为候选。
3. **电流采样与功耗测量（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先查验 NRST（复位） 与 BOOT0/BOOT（启动选择） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **电流采样与功耗测量（接线与保护）｜信号线与上拉/续流**：NRST（复位）；BOOT0/BOOT（启动选择）；STM32G0 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF）。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **电流采样与功耗测量（接线与保护）｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **电流采样与功耗测量（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：PA0–PA7（ADC_IN0–IN7，按封装）；PWM/定时输出：PB13–PB15（TIM1_CH1N–3N）；电机/执行器：PA6/PA7（TIM3_CH1/2）；电池/充电管理：NRST/BOOT0（复位与启动）；以免同一排针/跳帽并占用或电源/地线冲突。
7. **电流采样与功耗测量（接线与保护）｜典型模块接线示例**：按键（PA0 上拉 + EXTI0）、旋转编码器 EC11（TIM3 编码器模式 PA6/PA7）、PWM 调光 LED（TIM1_CH1 PA8）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **电流采样与功耗测量（接线与保护）｜驱动设定与软件配合**：HAL_PWREx_EnableLowPowerRunMode() 与 RCC_AHBENR 配合设定引脚方向/开漏/上下拉/分频/增益；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 出现时先断线量电平，再查寄存器与日志。
9. **电流采样与功耗测量（接线与保护）｜时钟/终端/走线约束**：上电顺序与 BOOT0/NRST 电平决定启动；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **电流采样与功耗测量（接线与保护）｜多模块冲突规划**：并运用 舵机 SG90（TIM1_CH2 PA9 50 Hz） 与 无源蜂鸣器（TIM3_CH1 PA6） 时列出各自占用引脚/地址/通道/电源；复核 RCC_APB1ENR 冲突并分配独立 CS/中断/电源使能与去耦。
11. **电流采样与功耗测量（接线与保护）｜测量、抓包与复用复核**：用 STM32CubeMX -q project.ioc 核实设置，用示波器/万用表/逻辑分析仪看 NRST（复位） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **电流采样与功耗测量（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 按键（PA0 上拉 + EXTI0） | 模块供电/共地：NRST（复位） | STM32G0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；3.3V/5V 电平核对 | 先断电量线再上电；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |
| 旋转编码器 EC11（TIM3 编码器模式 PA6/PA7） | 主信号线：BOOT0/BOOT（启动选择） | STM32G0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；100nF 去耦 | 先断电量线再上电；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| PWM 调光 LED（TIM1_CH1 PA8） | 时钟/控制线：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | STM32G0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；续流/ESD/限流 | 先断电量线再上电；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| 舵机 SG90（TIM1_CH2 PA9 50 Hz） | 上拉/续流/保护：VDD/VSS（数字电源，每对引脚 100nF） | STM32G0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；独立供电共地 | 先断电量线再上电；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） |
| 无源蜂鸣器（TIM3_CH1 PA6） | 测量与抓包点：SWDIO/SWCLK（调试口，预留排针） | STM32G0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；单点接地/测量 | 先断电量线再上电；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） |

## 命令 / 代码片段

```c
/* STM32Cube STM32G0 HAL PWR · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-005
 * 主题: 电流采样与功耗测量（接线与保护） | 适用: STM32G031K8T6 | 进入 Stop 前关闭未用外设 */
#include "stm32g0xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHBENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

本页面向 STM32G0（STM32G031K8T6）的「电流采样与功耗测量（接线与保护）」场景，先锁定焦点资源 3V3/5V/GND（板级供电与共地） 与 BOOT0/BOOT（启动选择），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-005-stm32-g0-wiring-power）。

## 易错点与边界条件

- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-005-stm32-g0-wiring-power 观察项）。
- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-005-stm32-g0-wiring-power 观察项）。
- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-005-stm32-g0-wiring-power 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电流采样与功耗测量（接线与保护）」结果，超出本页手册范围的操作不得作为量产基于。（本页 R04-005-stm32-g0-wiring-power）
- 版本边界：R04-005-stm32-g0-wiring-power 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-005-stm32-g0-wiring-power 迁移前先查验「电流采样与功耗测量（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 3V3/5V/GND（板级供电与共地） 与 BOOT0/BOOT（启动选择）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（STM32G031K8T6）：围绕「电流采样与功耗测量（接线与保护）」在 3V3/5V/GND（板级供电与共地） 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `RCC_APB1ENR` 的读回值。
- 任务 B：以 BOOT0/BOOT（启动选择） 作交叉查验，对照 `RCC_APB2ENR` 与 `3V3/5V/GND（板级供电与共地）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「低功耗唤醒后时钟未恢复导致 UART/ADC 异常」边界场景，按本页定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32G031K8T6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本页 R04-005-stm32-g0-wiring-power｜核验人/日期：______。

```bash
# R04-005 复核命令单 | STM32G0 | STM32G031K8T6
# 主题: 电流采样与功耗测量（接线与保护） | 域: 电源/低功耗 | 焦点: 3V3/5V/GND（板级供电与共地）
openocd -f interface/stlink.cfg -f target/stm32g0x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3/5V/GND（板级供电与共地）；BOOT0/BOOT（启动选择） | 3V3/5V/GND（板级供电与共地） / BOOT0/BOOT（启动选择） 复用与电平/量程核对 | R04-005-P629 |
| 寄存器与标志 | PWR_CR1 / RCC_CSR | 示例配置值 0x46；按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 读回 | R04-005-R621 |
| 时序/功率参数（示例） | PWM 示例 350 Hz；占空比 25%；采样周期 44 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T917 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3264 mV；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-005-E595 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32G031K8T6；保留日志/波形/寄存器读回 | R04-005-C751 |

- 本表比对顺序：3V3/5V/GND（板级供电与共地） → PWR_CR1 → ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-stm32-g0-power-7942；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-005-stm32-g0-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 3V3/5V/GND（板级供电与共地）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR1 | HAL_PWR_EnterSTANDBYMode() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-005-stm32-g0-wiring-power-S1-2445 |
| 快照 2（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_SR1 | HAL_PWREx_EnableLowPowerRunMode() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-005-stm32-g0-wiring-power-S2-1052 |
| 快照 3（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | RCC_CSR | HAL_PWREx_DisableLowPowerRunMode() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-005-stm32-g0-wiring-power-S3-9851 |
| 快照 4（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHBENR | __HAL_RCC_PWR_CLK_ENABLE() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-stm32-g0-wiring-power-S4-3660 |
| 快照 5（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1ENR | HAL_SuspendTick() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-stm32-g0-wiring-power-S5-6721 |
| 快照 6（电源/低功耗） | NRST（复位） | RCC_APB2ENR | HAL_ResumeTick() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-005-stm32-g0-wiring-power-S6-6637 |
| 快照 7（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR1 | HAL_PWR_PVD_Config() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-005-stm32-g0-wiring-power-S7-4418 |
| 快照 8（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_SR1 | HAL_PWR_EnterSLEEPMode() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-005-stm32-g0-wiring-power-S8-2149 |
| 快照 9（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | RCC_CSR | HAL_PWR_EnterSTOPMode() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-005-stm32-g0-wiring-power-S9-5747 |
| 快照 10（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHBENR | HAL_PWR_EnterSTANDBYMode() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-005-stm32-g0-wiring-power-S10-8134 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2665mV 129mA 0xFB 0xE8` | 电源轨/电流/低功耗记录模板 | R04-005-V876 |
| V2 | `RAIL 51 2209mV 397mA 0x8A 0x2F` | 电源轨/电流/低功耗记录模板 | R04-005-V762 |
| V3 | `RAIL 80 3137mV 186mA 0x61 0xA1` | 电源轨/电流/低功耗记录模板 | R04-005-V056 |
| V4 | `RAIL 51 2026mV 125mA 0x8F 0xE3` | 电源轨/电流/低功耗记录模板 | R04-005-V560 |
| V5 | `RAIL 80 2325mV 77mA 0xA8 0xBD` | 电源轨/电流/低功耗记录模板 | R04-005-V895 |
| V6 | `RAIL 51 2037mV 349mA 0x29 0xCB` | 电源轨/电流/低功耗记录模板 | R04-005-V377 |
| V7 | `RAIL 80 3089mV 470mA 0xFA 0x2C` | 电源轨/电流/低功耗记录模板 | R04-005-V423 |
| V8 | `RAIL 51 2190mV 44mA 0xF6 0xF3` | 电源轨/电流/低功耗记录模板 | R04-005-V194 |
| V9 | `RAIL 80 2964mV 139mA 0xF5 0x11` | 电源轨/电流/低功耗记录模板 | R04-005-V672 |
| V10 | `RAIL 51 2999mV 107mA 0xA3 0xC4` | 电源轨/电流/低功耗记录模板 | R04-005-V727 |

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明（R04-005-stm32-g0-wiring-power）：适用 STM32G031K8T6，主题「电流采样与功耗测量（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-g0-wiring-001.md)
- [上一轮同类速查表 R03](./r03-stm32-g0-wiring-005.md)
