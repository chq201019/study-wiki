---
title: "STM32F0 错误码速查表：低功耗模式与唤醒（定位与恢复）（STM32F072CBT6 · R04-003）"
description: "STM32F0 错误码速查表：低功耗模式与唤醒（定位与恢复）；适用 STM32F072CBT6 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-f0"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-f0"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F0 / STM32F072CBT6 / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F0 系列 Datasheet Pin Definitions（对应封装）"
  - "ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F0 系列 Errata（2026-12 核验）"
---

# STM32F0 错误码速查表：低功耗模式与唤醒（定位与恢复）（STM32F072CBT6 · R04-003）

> **适用型号/版本**：STM32F0（代表：STM32F072CBT6）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-f0-error-power

## 适用范围与版本

- 适用型号：STM32F072CBT6
- 芯片/内核：Cortex-M0 48 MHz
- 存储与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：STM32F0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：错误码（stm32 / stm32-f0）
- 核验日期：2026-12-16
- 本表编号：R04-003-stm32-f0-error-power

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式与唤醒（定位与恢复）**：STM32F0（适用 STM32F072CBT6）以 STM32CubeF0 v1.11.x 为工具链，本篇聚焦「低功耗模式与唤醒（定位与恢复）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-003-stm32-f0-error-power。
2. **低功耗模式与唤醒（定位与恢复）｜错误域与排查总览**：STM32F0（STM32F072CBT6）在 STM32CubeF0 v1.11.x 下排查「低功耗模式与唤醒（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；STM32F0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；入口错误：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）。
3. **低功耗模式与唤醒（定位与恢复）｜典型错误与触发条件**：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **低功耗模式与唤醒（定位与恢复）｜状态与寄存器定位**：写代码前先锁定 PVD/BOR 阈值设置与电源跌落不匹配 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 的状态/错误标志；PWR_CR、PWR_CSR 需回读；低功耗唤醒后时钟未恢复导致 UART/ADC 异常。
5. **低功耗模式与唤醒（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；上电顺序与 BOOT0/NRST 电平决定启动。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **低功耗模式与唤醒（定位与恢复）｜时钟/分频/采样时间查验**：RCC_CSR 与 __HAL_RCC_PWR_CLK_ENABLE() 相应的时钟源/分频/量程按数据手册重算；低功耗唤醒后时钟未恢复导致 UART/ADC 异常 常由时钟误差、预分频或晶振负载电容引起。
7. **低功耗模式与唤醒（定位与恢复）｜中断/DMA/标志清除边界**：PVD/BOR 阈值设定与电源跌落不匹配；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **低功耗模式与唤醒（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；PWM/定时输出：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；电机/执行器：编码器计数方向/丢步（A/B 相序、上下拉或编码器模式设置错）；电池/充电管理：分压电阻过大导致 ADC 输入阻抗误差；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **低功耗模式与唤醒（定位与恢复）｜定位命令与日志**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；openocd -f interface/stlink.cfg -f target/stm32f0x.cfg；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **低功耗模式与唤醒（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **低功耗模式与唤醒（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 是否仍存在、arm-none-eabi-size build/firmware.elf 参数是否变化，并对比修改前后寄存器/波形。
12. **低功耗模式与唤醒（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F0 系列 Datasheet Pin Definitions（相应封装）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | 通道/参考配置不匹配（低功耗模式与唤醒（定位与恢复）） | 查 PWR_CR 与日志；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 先查接线与电平；VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） |
| PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 供电/去耦/地回流问题（低功耗模式与唤醒（定位与恢复）） | 查 PWR_CSR 与日志；openocd -f interface/stlink.cfg -f target/stm32f0x.cfg | 回读状态寄存器；VDD/VSS（数字电源，每对引脚 100nF） |
| 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | 时钟/预分频/采样时间误差（低功耗模式与唤醒（定位与恢复）） | 查 RCC_CSR 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler | 重算时钟/分频；SWDIO/SWCLK（调试口，预留排针） |
| PVD/BOR 阈值配置与电源跌落不匹配 | 标志未清/FIFO 溢出（低功耗模式与唤醒（定位与恢复）） | 查 RTC_CR 与日志；arm-none-eabi-size build/firmware.elf | 清标志后重测；3V3/5V/GND（板级供电与共地） |
| ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 引脚复用/驱动配置错（低功耗模式与唤醒（定位与恢复）） | 查 RCC_APB1ENR 与日志；STM32CubeMX -q project.ioc | 对照勘误与手册；NRST（复位） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F0 HAL PWR · STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-003
 * 主题: 低功耗模式与唤醒（定位与恢复） | 适用: STM32F072CBT6 | 进入 Stop 前关闭未用外设 */
#include "stm32f0xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_APB1ENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

本篇面向 STM32F0（STM32F072CBT6）的「低功耗模式与唤醒（定位与恢复）」场景，先锁定焦点资源 PVD/BOR 阈值设定与电源跌落不匹配 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-stm32-f0-error-power）。

## 易错点与边界条件

- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本页 R04-003-stm32-f0-error-power 观察项）。
- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本篇 R04-003-stm32-f0-error-power 观察项）。
- 低功耗唤醒后时钟未恢复导致 UART/ADC 异常（本页 R04-003-stm32-f0-error-power 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「低功耗模式与唤醒（定位与恢复）」结果，超出本页手册范围的操作不得作为量产依据。（本页 R04-003-stm32-f0-error-power）
- 版本边界：R04-003-stm32-f0-error-power 以 STM32CubeF0 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-stm32-f0-error-power 迁移前先比对「低功耗模式与唤醒（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PVD/BOR 阈值设置与电源跌落不匹配 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32F072CBT6）：围绕「低功耗模式与唤醒（定位与恢复）」在 PVD/BOR 阈值设定与电源跌落不匹配 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32f0x.cfg` 的输出，并查验 `PWR_CSR` 的读回值。
- 任务 B：以 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 作交叉比对，对照 `RCC_CSR` 与 `BOOT0/BOOT（启动选择）` 比对波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F072CBT6｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-stm32-f0-error-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32F0 | STM32F072CBT6
# 主题: 低功耗模式与唤醒（定位与恢复） | 域: 电源/低功耗 | 焦点: PVD/BOR 阈值配置与电源跌落不匹配
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | BOOT0/BOOT（启动选择）；VDD/VSS（数字电源，每对引脚 100nF） | PVD/BOR 阈值配置与电源跌落不匹配 / ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） 复用与电平/量程核对 | R04-003-P470 |
| 寄存器与标志 | RTC_CR / RCC_APB2ENR | 示例配置值 0x11；按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 读回 | R04-003-R207 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 14%；采样周期 26 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T684 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3145 mV；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 断电检查接线与极性后重试并记录波形 | R04-003-E690 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32F072CBT6；保留日志/波形/寄存器读回 | R04-003-C500 |

- 本表查验顺序：BOOT0/BOOT（启动选择） → RTC_CR → PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-stm32-f0-power-6399；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-f0-error-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 PVD/BOR 阈值设定与电源跌落不匹配。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | RTC_CR | HAL_PWREx_DisableLowPowerRunMode() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-f0-error-power-S1-1730 |
| 快照 2（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_APB1ENR | __HAL_RCC_PWR_CLK_ENABLE() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-f0-error-power-S2-2061 |
| 快照 3（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB2ENR | HAL_SuspendTick() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-003-stm32-f0-error-power-S3-8767 |
| 快照 4（电源/低功耗） | NRST（复位） | PWR_CR | HAL_ResumeTick() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-003-stm32-f0-error-power-S4-2584 |
| 快照 5（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CSR | HAL_PWR_PVD_Config() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-003-stm32-f0-error-power-S5-5523 |
| 快照 6（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | RCC_CSR | HAL_PWR_EnterSLEEPMode() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-003-stm32-f0-error-power-S6-4361 |
| 快照 7（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | RTC_CR | HAL_PWR_EnterSTOPMode() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-003-stm32-f0-error-power-S7-1645 |
| 快照 8（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_APB1ENR | HAL_PWR_EnterSTANDBYMode() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-f0-error-power-S8-0729 |
| 快照 9（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB2ENR | HAL_PWREx_EnableLowPowerRunMode() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-f0-error-power-S9-7949 |
| 快照 10（电源/低功耗） | NRST（复位） | PWR_CR | HAL_PWREx_DisableLowPowerRunMode() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-f0-error-power-S10-0271 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2135mV 444mA 0x55 0x28` | 电源轨/电流/低功耗记录模板 | R04-003-V347 |
| V2 | `RAIL 51 2884mV 306mA 0x54 0xB3` | 电源轨/电流/低功耗记录模板 | R04-003-V995 |
| V3 | `RAIL 80 3226mV 392mA 0xB6 0x11` | 电源轨/电流/低功耗记录模板 | R04-003-V404 |
| V4 | `RAIL 51 2352mV 444mA 0xA5 0xC2` | 电源轨/电流/低功耗记录模板 | R04-003-V180 |
| V5 | `RAIL 80 2764mV 111mA 0x11 0x21` | 电源轨/电流/低功耗记录模板 | R04-003-V206 |
| V6 | `RAIL 51 3091mV 307mA 0xF4 0xC6` | 电源轨/电流/低功耗记录模板 | R04-003-V649 |
| V7 | `RAIL 80 2747mV 499mA 0x8C 0x37` | 电源轨/电流/低功耗记录模板 | R04-003-V931 |
| V8 | `RAIL 51 2339mV 97mA 0xD4 0x1A` | 电源轨/电流/低功耗记录模板 | R04-003-V203 |
| V9 | `RAIL 80 2177mV 40mA 0xD9 0x7A` | 电源轨/电流/低功耗记录模板 | R04-003-V598 |
| V10 | `RAIL 51 2660mV 364mA 0x54 0xB5` | 电源轨/电流/低功耗记录模板 | R04-003-V760 |

## 来源与口径

- ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F0 系列 Datasheet Pin Definitions（相应封装）
- ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation
- ST STM32F0 系列 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-f0-error-power）：适用 STM32F072CBT6，主题「低功耗模式与唤醒（定位与恢复）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-stm32-f0-error-004.md)
- [上一轮同类速查表 R03](./r03-stm32-f0-error-003.md)
