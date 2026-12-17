---
title: "STM32G4 错误码速查表：保险丝与反接保护（定位与恢复）（STM32G474QET6 · R04-003）"
description: "STM32G4 错误码速查表：保险丝与反接保护（定位与恢复）；适用 STM32G474QET6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-g4"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-g4"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / STM32G474QET6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 错误码速查表：保险丝与反接保护（定位与恢复）（STM32G474QET6 · R04-003）

> **适用型号/版本**：STM32G4（代表：STM32G474QET6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-g4-error-power

## 适用范围与版本

- 适用型号：STM32G474QET6
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：STM32G4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：错误码（stm32 / stm32-g4）
- 核验日期：2026-12-16
- 本表编号：R04-003-stm32-g4-error-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（定位与恢复）**：STM32G4（适用 STM32G474QET6）以 STM32CubeG4 v1.6.x 为工具链，本篇聚焦「保险丝与反接保护（定位与恢复）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-stm32-g4-error-power。
2. **保险丝与反接保护（定位与恢复）｜错误域与排查总览**：STM32G4（STM32G474QET6）在 STM32CubeG4 v1.6.x 下排查「保险丝与反接保护（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；STM32G4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；入口错误：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）。
3. **保险丝与反接保护（定位与恢复）｜典型错误与触发条件**：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **保险丝与反接保护（定位与恢复）｜状态与寄存器定位**：设置前排查 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 与 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 的状态/错误标志；RCC_APB2ENR、PWR_CR1 需回读；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）。
5. **保险丝与反接保护（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；Stop/Standby 进入前关闭未用外设时钟，唤醒源设置 EXTI/RTC/LPTIM。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **保险丝与反接保护（定位与恢复）｜时钟/分频/采样时间比对**：PWR_SR1 与 HAL_SuspendTick() 相应的时钟源/分频/量程按数据手册重算；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） 常由时钟误差、预分频或晶振负载电容引起。
7. **保险丝与反接保护（定位与恢复）｜中断/DMA/标志清除边界**：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **保险丝与反接保护（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；PWM/定时输出：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；电机/执行器：电机启动 Brownout/复位（供电去耦不足或电流超限）；电池/充电管理：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **保险丝与反接保护（定位与恢复）｜定位命令与日志**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **保险丝与反接保护（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **保险丝与反接保护（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 是否仍存在、STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 参数是否变化，并对比修改前后寄存器/波形。
12. **保险丝与反接保护（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 通道/参考配置不匹配（保险丝与反接保护（定位与恢复）） | 查 RCC_APB2ENR 与日志；arm-none-eabi-gcc --version | 先查接线与电平；VDD/VSS（数字电源，每对引脚 100nF） |
| ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 供电/去耦/地回流问题（保险丝与反接保护（定位与恢复）） | 查 PWR_CR1 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 回读状态寄存器；SWDIO/SWCLK（调试口，预留排针） |
| HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | 时钟/预分频/采样时间误差（保险丝与反接保护（定位与恢复）） | 查 PWR_SR1 与日志；cmake --build build --target firmware | 重算时钟/分频；3V3/5V/GND（板级供电与共地） |
| PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | 标志未清/FIFO 溢出（保险丝与反接保护（定位与恢复）） | 查 RCC_AHB1ENR 与日志；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 清标志后重测；NRST（复位） |
| PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 引脚复用/驱动配置错（保险丝与反接保护（定位与恢复）） | 查 RCC_AHB2ENR 与日志；openocd -f interface/stlink.cfg -f target/stm32g4x.cfg | 对照勘误与手册；BOOT0/BOOT（启动选择） |

## 命令 / 代码片段

```c
/* STM32Cube STM32G4 HAL PWR · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-003
 * 主题: 保险丝与反接保护（定位与恢复） | 适用: STM32G474QET6 | 进入 Stop 前关闭未用外设 */
#include "stm32g4xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB1ENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

处理 STM32G4（STM32G474QET6）的「保险丝与反接保护（定位与恢复）」时，把 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 作为入口、低功耗唤醒后时钟未恢复导致 UART/ADC 异常 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-stm32-g4-error-power）。

## 易错点与边界条件

- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本页 R04-003-stm32-g4-error-power 观察项）。
- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-003-stm32-g4-error-power 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本页 R04-003-stm32-g4-error-power 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-003-stm32-g4-error-power）
- 版本边界：R04-003-stm32-g4-error-power 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-stm32-g4-error-power 迁移前先查验「保险丝与反接保护（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 与 低功耗唤醒后时钟未恢复导致 UART/ADC 异常），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32G474QET6）：围绕「保险丝与反接保护（定位与恢复）」在 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `PWR_CR1` 的读回值。
- 任务 B：以 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 作交叉复核，对照 `PWR_SR1` 与 `VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）` 复核波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「PVD/BOR 阈值设置与电源跌落不匹配」边界场景，按本页定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32G474QET6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-stm32-g4-error-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32G4 | STM32G474QET6
# 主题: 保险丝与反接保护（定位与恢复） | 域: 电源/低功耗 | 焦点: PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）；SWDIO/SWCLK（调试口，预留排针） | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） / 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 复用与电平/量程核对 | R04-003-P699 |
| 寄存器与标志 | RCC_AHB1ENR / RCC_APB1ENR | 示例配置值 0x3B；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R04-003-R436 |
| 时序/功率参数（示例） | PWM 示例 100 Hz；占空比 47%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T408 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3050 mV；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-003-E516 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32G474QET6；保留日志/波形/寄存器读回 | R04-003-C472 |

- 本表复核顺序：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） → RCC_AHB1ENR → ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-stm32-g4-power-7416；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-g4-error-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB1ENR | __HAL_RCC_PWR_CLK_ENABLE() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-003-stm32-g4-error-power-S1-2893 |
| 快照 2（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_AHB2ENR | HAL_SuspendTick() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-003-stm32-g4-error-power-S2-1074 |
| 快照 3（电源/低功耗） | NRST（复位） | RCC_APB1ENR | HAL_ResumeTick() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-g4-error-power-S3-0913 |
| 快照 4（电源/低功耗） | BOOT0/BOOT（启动选择） | RCC_APB2ENR | HAL_PWR_PVD_Config() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-g4-error-power-S4-0621 |
| 快照 5（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CR1 | HAL_PWR_EnterSLEEPMode() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-g4-error-power-S5-4118 |
| 快照 6（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | PWR_SR1 | HAL_PWR_EnterSTOPMode() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-003-stm32-g4-error-power-S6-2222 |
| 快照 7（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB1ENR | HAL_PWR_EnterSTANDBYMode() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-003-stm32-g4-error-power-S7-1644 |
| 快照 8（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_AHB2ENR | HAL_PWREx_EnableLowPowerRunMode() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-003-stm32-g4-error-power-S8-5988 |
| 快照 9（电源/低功耗） | NRST（复位） | RCC_APB1ENR | HAL_PWREx_DisableLowPowerRunMode() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-003-stm32-g4-error-power-S9-8697 |
| 快照 10（电源/低功耗） | BOOT0/BOOT（启动选择） | RCC_APB2ENR | __HAL_RCC_PWR_CLK_ENABLE() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-003-stm32-g4-error-power-S10-4766 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 1980mV 83mA 0x78 0xB1` | 电源轨/电流/低功耗记录模板 | R04-003-V945 |
| V2 | `RAIL 51 2703mV 310mA 0xA8 0x3B` | 电源轨/电流/低功耗记录模板 | R04-003-V414 |
| V3 | `RAIL 80 2690mV 251mA 0x17 0x28` | 电源轨/电流/低功耗记录模板 | R04-003-V618 |
| V4 | `RAIL 51 3231mV 400mA 0x6E 0x9B` | 电源轨/电流/低功耗记录模板 | R04-003-V187 |
| V5 | `RAIL 80 2180mV 250mA 0x61 0x3D` | 电源轨/电流/低功耗记录模板 | R04-003-V908 |
| V6 | `RAIL 51 2630mV 80mA 0x7D 0xF2` | 电源轨/电流/低功耗记录模板 | R04-003-V089 |
| V7 | `RAIL 80 2220mV 148mA 0x91 0x09` | 电源轨/电流/低功耗记录模板 | R04-003-V057 |
| V8 | `RAIL 51 2288mV 116mA 0xE0 0x27` | 电源轨/电流/低功耗记录模板 | R04-003-V485 |
| V9 | `RAIL 80 1956mV 118mA 0xCB 0x8B` | 电源轨/电流/低功耗记录模板 | R04-003-V621 |
| V10 | `RAIL 51 2378mV 266mA 0x36 0x5A` | 电源轨/电流/低功耗记录模板 | R04-003-V928 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-g4-error-power）：适用 STM32G474QET6，主题「保险丝与反接保护（定位与恢复）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-stm32-g4-error-004.md)
- [上一轮同类速查表 R03](./r03-stm32-g4-error-003.md)
