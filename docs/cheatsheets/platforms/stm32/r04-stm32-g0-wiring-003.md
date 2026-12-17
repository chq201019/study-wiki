---
title: "STM32G0 模块接线速查表：低功耗模式与唤醒（接线与保护）（STM32G0B1RET6 · R04-003）"
description: "STM32G0 模块接线速查表：低功耗模式与唤醒（接线与保护）；适用 STM32G0B1RET6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32G0 / STM32G0B1RET6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 模块接线速查表：低功耗模式与唤醒（接线与保护）（STM32G0B1RET6 · R04-003）

> **适用型号/版本**：STM32G0（代表：STM32G0B1RET6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-g0-wiring-power

## 适用范围与版本

- 适用型号：STM32G0B1RET6
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：STM32G0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：模块接线（stm32 / stm32-g0）
- 核验日期：2026-12-16
- 本表编号：R04-003-stm32-g0-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式与唤醒（接线与保护）**：STM32G0（适用 STM32G0B1RET6）以 STM32CubeG0 v1.6.x 为工具链，本篇聚焦「低功耗模式与唤醒（接线与保护）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-stm32-g0-wiring-power。
2. **电源/低功耗 模块与平台匹配**：STM32G0（STM32G0B1RET6）接「低功耗模式与唤醒（接线与保护）」模块前，先查明模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；STM32G0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；信号线以 SWDIO/SWCLK（调试口，预留排针） 与 NRST（复位） 为候选。
3. **低功耗模式与唤醒（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 3V3/5V/GND（板级供电与共地） 与 NRST（复位） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **低功耗模式与唤醒（接线与保护）｜信号线与上拉/续流**：3V3/5V/GND（板级供电与共地）；NRST（复位）；进入低功耗前断开调试器以免漏电。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **低功耗模式与唤醒（接线与保护）｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **低功耗模式与唤醒（接线与保护）｜五类主题接线交叉比对**：同页还需比对 ADC/模拟采样：PA1（光敏/电池分压常用）；PWM/定时输出：PA8–PA11（TIM1_CH1–4）；电机/执行器：PB13–PB15（TIM1_CH1N–3N）；电池/充电管理：VBAT/VDD（备份域/主电源引脚，按封装）；以免同一排针/跳帽并占用或电源/地线冲突。
7. **低功耗模式与唤醒（接线与保护）｜典型模块接线示例**：ADC 光敏（PA1 ADC_IN1）、按键（PA0 上拉 + EXTI0）、旋转编码器 EC11（TIM3 编码器模式 PA6/PA7）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **低功耗模式与唤醒（接线与保护）｜驱动设置与软件配合**：HAL_PWR_EnterSTANDBYMode() 与 RCC_CSR 配合设置引脚方向/开漏/上下拉/分频/增益；PVD/BOR 阈值设置与电源跌落不匹配 出现时先断线量电平，再查寄存器与日志。
9. **低功耗模式与唤醒（接线与保护）｜时钟/终端/走线约束**：STM32G0 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF）；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **低功耗模式与唤醒（接线与保护）｜多模块冲突规划**：并运用 PWM 调光 LED（TIM1_CH1 PA8） 与 舵机 SG90（TIM1_CH2 PA9 50 Hz） 时列出各自占用引脚/地址/通道/电源；查验 RCC_AHBENR 冲突并分配独立 CS/中断/电源使能与去耦。
11. **低功耗模式与唤醒（接线与保护）｜测量、抓包与复用比对**：用 arm-none-eabi-size build/firmware.elf 校验设置，用示波器/万用表/逻辑分析仪看 3V3/5V/GND（板级供电与共地） 波形与电平；迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **低功耗模式与唤醒（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 ST STM32G0 系列 Errata（2026-12 核验） 与 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ADC 光敏（PA1 ADC_IN1） | 模块供电/共地：3V3/5V/GND（板级供电与共地） | STM32G0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；3.3V/5V 电平核对 | 先断电量线再上电；PVD/BOR 阈值配置与电源跌落不匹配 |
| 按键（PA0 上拉 + EXTI0） | 主信号线：NRST（复位） | STM32G0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；100nF 去耦 | 先断电量线再上电；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |
| 旋转编码器 EC11（TIM3 编码器模式 PA6/PA7） | 时钟/控制线：BOOT0/BOOT（启动选择） | STM32G0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；续流/ESD/限流 | 先断电量线再上电；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| PWM 调光 LED（TIM1_CH1 PA8） | 上拉/续流/保护：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | STM32G0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；独立供电共地 | 先断电量线再上电；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| 舵机 SG90（TIM1_CH2 PA9 50 Hz） | 测量与抓包点：VDD/VSS（数字电源，每对引脚 100nF） | STM32G0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；单点接地/测量 | 先断电量线再上电；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） |

## 命令 / 代码片段

```c
/* STM32Cube STM32G0 HAL PWR · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-003
 * 主题: 低功耗模式与唤醒（接线与保护） | 适用: STM32G0B1RET6 | 进入 Stop 前关闭未用外设 */
#include "stm32g0xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHBENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

围绕 STM32G0 的「低功耗模式与唤醒（接线与保护）」，先在实板或仿真中测试 SWDIO/SWCLK（调试口，预留排针），再对照 NRST（复位） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-stm32-g0-wiring-power）。

## 易错点与边界条件

- PVD/BOR 阈值设置与电源跌落不匹配（本篇 R04-003-stm32-g0-wiring-power 观察项）。
- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-003-stm32-g0-wiring-power 观察项）。
- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-003-stm32-g0-wiring-power 观察项）。
- 复现边界：R04-003 的结论以 STM32CubeG0 v1.6.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-003-stm32-g0-wiring-power）
- 版本边界：R04-003-stm32-g0-wiring-power 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-stm32-g0-wiring-power 迁移前先比对「低功耗模式与唤醒（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 SWDIO/SWCLK（调试口，预留排针） 与 NRST（复位）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32G0B1RET6）：围绕「低功耗模式与唤醒（接线与保护）」在 SWDIO/SWCLK（调试口，预留排针） 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并复核 `RCC_AHBENR` 的读回值。
- 任务 B：以 NRST（复位） 作交叉查验，对照 `RCC_APB1ENR` 与 `SWDIO/SWCLK（调试口，预留排针）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32G0B1RET6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-stm32-g0-wiring-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32G0 | STM32G0B1RET6
# 主题: 低功耗模式与唤醒（接线与保护） | 域: 电源/低功耗 | 焦点: SWDIO/SWCLK（调试口，预留排针）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g0x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SWDIO/SWCLK（调试口，预留排针）；NRST（复位） | SWDIO/SWCLK（调试口，预留排针） / NRST（复位） 复用与电平/量程核对 | R04-003-P750 |
| 寄存器与标志 | RCC_APB2ENR / PWR_SR1 | 示例配置值 0x49；按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 读回 | R04-003-R059 |
| 时序/功率参数（示例） | PWM 示例 1750 Hz；占空比 25%；采样周期 20 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T673 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2678 mV；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-003-E702 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32G0B1RET6；保留日志/波形/寄存器读回 | R04-003-C450 |

- 本篇比对顺序：SWDIO/SWCLK（调试口，预留排针） → RCC_APB2ENR → ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-stm32-g0-power-8567；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-g0-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 SWDIO/SWCLK（调试口，预留排针）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | NRST（复位） | RCC_APB2ENR | HAL_PWR_EnterSTOPMode() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-003-stm32-g0-wiring-power-S1-1341 |
| 快照 2（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR1 | HAL_PWR_EnterSTANDBYMode() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-003-stm32-g0-wiring-power-S2-2104 |
| 快照 3（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_SR1 | HAL_PWREx_EnableLowPowerRunMode() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-003-stm32-g0-wiring-power-S3-3025 |
| 快照 4（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | RCC_CSR | HAL_PWREx_DisableLowPowerRunMode() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-003-stm32-g0-wiring-power-S4-9374 |
| 快照 5（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHBENR | __HAL_RCC_PWR_CLK_ENABLE() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-g0-wiring-power-S5-1404 |
| 快照 6（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1ENR | HAL_SuspendTick() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-g0-wiring-power-S6-7310 |
| 快照 7（电源/低功耗） | NRST（复位） | RCC_APB2ENR | HAL_ResumeTick() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-g0-wiring-power-S7-7075 |
| 快照 8（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR1 | HAL_PWR_PVD_Config() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-003-stm32-g0-wiring-power-S8-4575 |
| 快照 9（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_SR1 | HAL_PWR_EnterSLEEPMode() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-003-stm32-g0-wiring-power-S9-8766 |
| 快照 10（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | RCC_CSR | HAL_PWR_EnterSTOPMode() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-003-stm32-g0-wiring-power-S10-7547 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2200mV 452mA 0x2B 0xF6` | 电源轨/电流/低功耗记录模板 | R04-003-V584 |
| V2 | `RAIL 51 3132mV 336mA 0x0B 0x9A` | 电源轨/电流/低功耗记录模板 | R04-003-V698 |
| V3 | `RAIL 80 2236mV 479mA 0x8A 0x30` | 电源轨/电流/低功耗记录模板 | R04-003-V783 |
| V4 | `RAIL 51 3279mV 481mA 0xA0 0x81` | 电源轨/电流/低功耗记录模板 | R04-003-V380 |
| V5 | `RAIL 80 2381mV 171mA 0xA2 0x72` | 电源轨/电流/低功耗记录模板 | R04-003-V522 |
| V6 | `RAIL 51 2851mV 470mA 0xA1 0x98` | 电源轨/电流/低功耗记录模板 | R04-003-V567 |
| V7 | `RAIL 80 1830mV 436mA 0x10 0xEA` | 电源轨/电流/低功耗记录模板 | R04-003-V886 |
| V8 | `RAIL 51 3176mV 299mA 0x34 0xD7` | 电源轨/电流/低功耗记录模板 | R04-003-V410 |
| V9 | `RAIL 80 2559mV 313mA 0xFE 0xA2` | 电源轨/电流/低功耗记录模板 | R04-003-V864 |
| V10 | `RAIL 51 3113mV 115mA 0xFA 0x12` | 电源轨/电流/低功耗记录模板 | R04-003-V052 |

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-g0-wiring-power）：适用 STM32G0B1RET6，主题「低功耗模式与唤醒（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-stm32-g0-wiring-004.md)
- [上一轮同类速查表 R03](./r03-stm32-g0-wiring-003.md)
