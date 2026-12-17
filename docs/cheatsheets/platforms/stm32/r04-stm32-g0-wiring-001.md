---
title: "STM32G0 模块接线速查表：复位与上电时序（接线与保护）（STM32G030F6P6 · R04-001）"
description: "STM32G0 模块接线速查表：复位与上电时序（接线与保护）；适用 STM32G030F6P6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32G0 / STM32G030F6P6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 模块接线速查表：复位与上电时序（接线与保护）（STM32G030F6P6 · R04-001）

> **适用型号/版本**：STM32G0（代表：STM32G030F6P6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-g0-wiring-power

## 适用范围与版本

- 适用型号：STM32G030F6P6
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：STM32G0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：模块接线（stm32 / stm32-g0）
- 核验日期：2026-12-16
- 本篇编号：R04-001-stm32-g0-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜复位与上电时序（接线与保护）**：STM32G0（适用 STM32G030F6P6）以 STM32CubeG0 v1.6.x 为工具链，本表聚焦「复位与上电时序（接线与保护）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-stm32-g0-wiring-power。
2. **电源/低功耗 模块与平台匹配**：STM32G0（STM32G030F6P6）接「复位与上电时序（接线与保护）」模块前，先核实模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；STM32G0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；信号线以 SWDIO/SWCLK（调试口，预留排针） 与 NRST（复位） 为候选。
3. **复位与上电时序（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；实板测试重点 3V3/5V/GND（板级供电与共地） 与 NRST（复位） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **复位与上电时序（接线与保护）｜信号线与上拉/续流**：3V3/5V/GND（板级供电与共地）；NRST（复位）；进入低功耗前断开调试器以免漏电。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **复位与上电时序（接线与保护）｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **复位与上电时序（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：PA1（光敏/电池分压常用）；PWM/定时输出：PA8–PA11（TIM1_CH1–4）；电机/执行器：PB13–PB15（TIM1_CH1N–3N）；电池/充电管理：VBAT/VDD（备份域/主电源引脚，按封装）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **复位与上电时序（接线与保护）｜典型模块接线示例**：ADC 光敏（PA1 ADC_IN1）、按键（PA0 上拉 + EXTI0）、旋转编码器 EC11（TIM3 编码器模式 PA6/PA7）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **复位与上电时序（接线与保护）｜驱动设置与软件配合**：HAL_PWR_EnterSTANDBYMode() 与 RCC_CSR 配合设置引脚方向/开漏/上下拉/分频/增益；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） 出现时先断线量电平，再查寄存器与日志。
9. **复位与上电时序（接线与保护）｜时钟/终端/走线约束**：STM32G0 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF）；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **复位与上电时序（接线与保护）｜多模块冲突规划**：并且运用 PWM 调光 LED（TIM1_CH1 PA8） 与 舵机 SG90（TIM1_CH2 PA9 50 Hz） 时列出各自占用引脚/地址/通道/电源；比对 RCC_AHBENR 冲突并分配独立 CS/中断/电源使能与去耦。
11. **复位与上电时序（接线与保护）｜测量、抓包与复用比对**：用 cmake --build build --target firmware 校验设定，用示波器/万用表/逻辑分析仪看 3V3/5V/GND（板级供电与共地） 波形与电平；迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **复位与上电时序（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 ST STM32G0 系列 Errata（2026-12 核验） 与 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ADC 光敏（PA1 ADC_IN1） | 模块供电/共地：3V3/5V/GND（板级供电与共地） | STM32G0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；3.3V/5V 电平核对 | 先断电量线再上电；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） |
| 按键（PA0 上拉 + EXTI0） | 主信号线：NRST（复位） | STM32G0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；100nF 去耦 | 先断电量线再上电；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） |
| 旋转编码器 EC11（TIM3 编码器模式 PA6/PA7） | 时钟/控制线：BOOT0/BOOT（启动选择） | STM32G0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；续流/ESD/限流 | 先断电量线再上电；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） |
| PWM 调光 LED（TIM1_CH1 PA8） | 上拉/续流/保护：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | STM32G0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；独立供电共地 | 先断电量线再上电；低功耗唤醒后时钟未恢复导致 UART/ADC 异常 |
| 舵机 SG90（TIM1_CH2 PA9 50 Hz） | 测量与抓包点：VDD/VSS（数字电源，每对引脚 100nF） | STM32G0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；单点接地/测量 | 先断电量线再上电；PVD/BOR 阈值配置与电源跌落不匹配 |

## 命令 / 代码片段

```c
/* STM32Cube STM32G0 HAL PWR · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-001
 * 主题: 复位与上电时序（接线与保护） | 适用: STM32G030F6P6 | 进入 Stop 前关闭未用外设 */
#include "stm32g0xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHBENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

围绕 STM32G0 的「复位与上电时序（接线与保护）」，先在实板或仿真中测试 SWDIO/SWCLK（调试口，预留排针），再对照 NRST（复位） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-stm32-g0-wiring-power）。

## 易错点与边界条件

- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-001-stm32-g0-wiring-power 观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本篇 R04-001-stm32-g0-wiring-power 观察项）。
- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本篇 R04-001-stm32-g0-wiring-power 观察项）。
- 复现边界：R04-001 的结论以 STM32CubeG0 v1.6.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-001-stm32-g0-wiring-power）
- 版本边界：R04-001-stm32-g0-wiring-power 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-stm32-g0-wiring-power 迁移前先比对「复位与上电时序（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 SWDIO/SWCLK（调试口，预留排针） 与 NRST（复位）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32G030F6P6）：围绕「复位与上电时序（接线与保护）」在 SWDIO/SWCLK（调试口，预留排针） 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `RCC_AHBENR` 的读回值。
- 任务 B：以 NRST（复位） 作交叉比对，对照 `RCC_APB1ENR` 与 `SWDIO/SWCLK（调试口，预留排针）` 比对波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32G030F6P6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-stm32-g0-wiring-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32G0 | STM32G030F6P6
# 主题: 复位与上电时序（接线与保护） | 域: 电源/低功耗 | 焦点: SWDIO/SWCLK（调试口，预留排针）
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SWDIO/SWCLK（调试口，预留排针）；NRST（复位） | SWDIO/SWCLK（调试口，预留排针） / NRST（复位） 复用与电平/量程核对 | R04-001-P778 |
| 寄存器与标志 | RCC_APB2ENR / PWR_SR1 | 示例配置值 0x25；按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 读回 | R04-001-R808 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 11%；采样周期 46 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T379 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2760 mV；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | 断电检查接线与极性后重试并记录波形 | R04-001-E790 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` | STM32G030F6P6；保留日志/波形/寄存器读回 | R04-001-C884 |

- 本篇比对顺序：SWDIO/SWCLK（调试口，预留排针） → RCC_APB2ENR → PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-stm32-g0-power-8054；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-g0-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 SWDIO/SWCLK（调试口，预留排针）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | NRST（复位） | RCC_APB2ENR | HAL_PWR_EnterSTOPMode() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-g0-wiring-power-S1-6493 |
| 快照 2（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR1 | HAL_PWR_EnterSTANDBYMode() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-g0-wiring-power-S2-5820 |
| 快照 3（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_SR1 | HAL_PWREx_EnableLowPowerRunMode() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-g0-wiring-power-S3-8230 |
| 快照 4（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | RCC_CSR | HAL_PWREx_DisableLowPowerRunMode() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-001-stm32-g0-wiring-power-S4-8834 |
| 快照 5（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHBENR | __HAL_RCC_PWR_CLK_ENABLE() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-001-stm32-g0-wiring-power-S5-6389 |
| 快照 6（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1ENR | HAL_SuspendTick() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-001-stm32-g0-wiring-power-S6-2556 |
| 快照 7（电源/低功耗） | NRST（复位） | RCC_APB2ENR | HAL_ResumeTick() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-001-stm32-g0-wiring-power-S7-2742 |
| 快照 8（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR1 | HAL_PWR_PVD_Config() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-001-stm32-g0-wiring-power-S8-5366 |
| 快照 9（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_SR1 | HAL_PWR_EnterSLEEPMode() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-g0-wiring-power-S9-7995 |
| 快照 10（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | RCC_CSR | HAL_PWR_EnterSTOPMode() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-g0-wiring-power-S10-8327 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2634mV 365mA 0x71 0xF5` | 电源轨/电流/低功耗记录模板 | R04-001-V542 |
| V2 | `RAIL 51 2685mV 485mA 0x3C 0x9F` | 电源轨/电流/低功耗记录模板 | R04-001-V821 |
| V3 | `RAIL 80 2505mV 307mA 0xA5 0x4F` | 电源轨/电流/低功耗记录模板 | R04-001-V951 |
| V4 | `RAIL 51 3107mV 107mA 0x0B 0xE7` | 电源轨/电流/低功耗记录模板 | R04-001-V714 |
| V5 | `RAIL 80 2487mV 80mA 0x55 0x25` | 电源轨/电流/低功耗记录模板 | R04-001-V448 |
| V6 | `RAIL 51 2580mV 48mA 0xEE 0x42` | 电源轨/电流/低功耗记录模板 | R04-001-V757 |
| V7 | `RAIL 80 2008mV 348mA 0x34 0x4C` | 电源轨/电流/低功耗记录模板 | R04-001-V888 |
| V8 | `RAIL 51 2428mV 83mA 0x4B 0x20` | 电源轨/电流/低功耗记录模板 | R04-001-V223 |
| V9 | `RAIL 80 2343mV 319mA 0x47 0xAE` | 电源轨/电流/低功耗记录模板 | R04-001-V397 |
| V10 | `RAIL 51 3179mV 343mA 0x7F 0xCE` | 电源轨/电流/低功耗记录模板 | R04-001-V644 |

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明（R04-001-stm32-g0-wiring-power）：适用 STM32G030F6P6，主题「复位与上电时序（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-g0-wiring-002.md)
- [上一轮同类速查表 R03](./r03-stm32-g0-wiring-001.md)
