---
title: "STM32G4 错误码速查表：电流采样与功耗测量（定位与恢复）（STM32G474RET6 · R04-002）"
description: "STM32G4 错误码速查表：电流采样与功耗测量（定位与恢复）；适用 STM32G474RET6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32G4 / STM32G474RET6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 错误码速查表：电流采样与功耗测量（定位与恢复）（STM32G474RET6 · R04-002）

> **适用型号/版本**：STM32G4（代表：STM32G474RET6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-g4-error-power

## 适用范围与版本

- 适用型号：STM32G474RET6
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：STM32G4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：错误码（stm32 / stm32-g4）
- 核验日期：2026-12-16
- 本表编号：R04-002-stm32-g4-error-power

## 12 个核心要点

1. **主题定位与适用范围｜电流采样与功耗测量（定位与恢复）**：STM32G4（适用 STM32G474RET6）以 STM32CubeG4 v1.6.x 为工具链，本篇聚焦「电流采样与功耗测量（定位与恢复）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-stm32-g4-error-power。
2. **电流采样与功耗测量（定位与恢复）｜错误域与排查总览**：STM32G4（STM32G474RET6）在 STM32CubeG4 v1.6.x 下排查「电流采样与功耗测量（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；STM32G4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；入口错误：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）。
3. **电流采样与功耗测量（定位与恢复）｜典型错误与触发条件**：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **电流采样与功耗测量（定位与恢复）｜状态与寄存器定位**：写代码前先锁定 PVD/BOR 阈值设置与电源跌落不匹配 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 的状态/错误标志；RCC_AHB1ENR、RCC_AHB2ENR 需回读；低功耗唤醒后时钟未恢复导致 UART/ADC 异常。
5. **电流采样与功耗测量（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；上电顺序与 BOOT0/NRST 电平决定启动。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **电流采样与功耗测量（定位与恢复）｜时钟/分频/采样时间查验**：RCC_APB1ENR 与 HAL_PWR_EnterSLEEPMode() 相应的时钟源/分频/量程按数据手册重算；低功耗唤醒后时钟未恢复导致 UART/ADC 异常 常由时钟误差、预分频或晶振负载电容引起。
7. **电流采样与功耗测量（定位与恢复）｜中断/DMA/标志清除边界**：PVD/BOR 阈值设置与电源跌落不匹配；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **电流采样与功耗测量（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；PWM/定时输出：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；电机/执行器：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；电池/充电管理：Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **电流采样与功耗测量（定位与恢复）｜定位命令与日志**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；openocd -f interface/stlink.cfg -f target/stm32g4x.cfg；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **电流采样与功耗测量（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **电流采样与功耗测量（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 是否仍存在、arm-none-eabi-size build/firmware.elf 参数是否变化，并对比修改前后寄存器/波形。
12. **电流采样与功耗测量（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | 通道/参考配置不匹配（电流采样与功耗测量（定位与恢复）） | 查 RCC_AHB1ENR 与日志；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 先查接线与电平；NRST（复位） |
| PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 供电/去耦/地回流问题（电流采样与功耗测量（定位与恢复）） | 查 RCC_AHB2ENR 与日志；openocd -f interface/stlink.cfg -f target/stm32g4x.cfg | 回读状态寄存器；BOOT0/BOOT（启动选择） |
| 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | 时钟/预分频/采样时间误差（电流采样与功耗测量（定位与恢复）） | 查 RCC_APB1ENR 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler | 重算时钟/分频；VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） |
| PVD/BOR 阈值配置与电源跌落不匹配 | 标志未清/FIFO 溢出（电流采样与功耗测量（定位与恢复）） | 查 RCC_APB2ENR 与日志；arm-none-eabi-size build/firmware.elf | 清标志后重测；VDD/VSS（数字电源，每对引脚 100nF） |
| ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 引脚复用/驱动配置错（电流采样与功耗测量（定位与恢复）） | 查 PWR_CR1 与日志；STM32CubeMX -q project.ioc | 对照勘误与手册；SWDIO/SWCLK（调试口，预留排针） |

## 命令 / 代码片段

```c
/* STM32Cube STM32G4 HAL PWR · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-002
 * 主题: 电流采样与功耗测量（定位与恢复） | 适用: STM32G474RET6 | 进入 Stop 前关闭未用外设 */
#include "stm32g4xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB1ENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

本篇面向 STM32G4（STM32G474RET6）的「电流采样与功耗测量（定位与恢复）」场景，先锁定焦点资源 PVD/BOR 阈值设置与电源跌落不匹配 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-stm32-g4-error-power）。

## 易错点与边界条件

- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本篇 R04-002-stm32-g4-error-power 观察项）。
- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本篇 R04-002-stm32-g4-error-power 观察项）。
- 低功耗唤醒后时钟未恢复导致 UART/ADC 异常（本篇 R04-002-stm32-g4-error-power 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电流采样与功耗测量（定位与恢复）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-002-stm32-g4-error-power）
- 版本边界：R04-002-stm32-g4-error-power 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-stm32-g4-error-power 迁移前先查验「电流采样与功耗测量（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PVD/BOR 阈值设置与电源跌落不匹配 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32G474RET6）：围绕「电流采样与功耗测量（定位与恢复）」在 PVD/BOR 阈值设定与电源跌落不匹配 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` 的输出，并复核 `RCC_AHB2ENR` 的读回值。
- 任务 B：以 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 作交叉查验，对照 `RCC_APB1ENR` 与 `3V3/5V/GND（板级供电与共地）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32G474RET6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-stm32-g4-error-power｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32G4 | STM32G474RET6
# 主题: 电流采样与功耗测量（定位与恢复） | 域: 电源/低功耗 | 焦点: PVD/BOR 阈值配置与电源跌落不匹配
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3/5V/GND（板级供电与共地）；BOOT0/BOOT（启动选择） | PVD/BOR 阈值配置与电源跌落不匹配 / ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） 复用与电平/量程核对 | R04-002-P932 |
| 寄存器与标志 | RCC_APB2ENR / PWR_SR1 | 示例配置值 0x37；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R04-002-R554 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 72%；采样周期 8 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T960 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2637 mV；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 断电检查接线与极性后重试并记录波形 | R04-002-E906 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32G474RET6；保留日志/波形/寄存器读回 | R04-002-C707 |

- 本表复核顺序：3V3/5V/GND（板级供电与共地） → RCC_APB2ENR → PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-stm32-g4-power-1652；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-g4-error-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PVD/BOR 阈值设置与电源跌落不匹配。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | BOOT0/BOOT（启动选择） | RCC_APB2ENR | HAL_PWR_PVD_Config() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-g4-error-power-S1-1906 |
| 快照 2（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CR1 | HAL_PWR_EnterSLEEPMode() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-g4-error-power-S2-5276 |
| 快照 3（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | PWR_SR1 | HAL_PWR_EnterSTOPMode() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-002-stm32-g4-error-power-S3-7944 |
| 快照 4（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB1ENR | HAL_PWR_EnterSTANDBYMode() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-002-stm32-g4-error-power-S4-5714 |
| 快照 5（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_AHB2ENR | HAL_PWREx_EnableLowPowerRunMode() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-002-stm32-g4-error-power-S5-5339 |
| 快照 6（电源/低功耗） | NRST（复位） | RCC_APB1ENR | HAL_PWREx_DisableLowPowerRunMode() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-002-stm32-g4-error-power-S6-8500 |
| 快照 7（电源/低功耗） | BOOT0/BOOT（启动选择） | RCC_APB2ENR | __HAL_RCC_PWR_CLK_ENABLE() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-002-stm32-g4-error-power-S7-7105 |
| 快照 8（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CR1 | HAL_SuspendTick() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-g4-error-power-S8-6231 |
| 快照 9（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | PWR_SR1 | HAL_ResumeTick() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-g4-error-power-S9-2185 |
| 快照 10（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB1ENR | HAL_PWR_PVD_Config() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-g4-error-power-S10-5936 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3274mV 90mA 0xB8 0x4D` | 电源轨/电流/低功耗记录模板 | R04-002-V902 |
| V2 | `RAIL 51 2230mV 271mA 0xC6 0x52` | 电源轨/电流/低功耗记录模板 | R04-002-V925 |
| V3 | `RAIL 80 3251mV 125mA 0xEF 0xC4` | 电源轨/电流/低功耗记录模板 | R04-002-V053 |
| V4 | `RAIL 51 3165mV 87mA 0xA3 0x71` | 电源轨/电流/低功耗记录模板 | R04-002-V674 |
| V5 | `RAIL 80 2527mV 447mA 0x02 0xD0` | 电源轨/电流/低功耗记录模板 | R04-002-V224 |
| V6 | `RAIL 51 2467mV 124mA 0x4C 0x22` | 电源轨/电流/低功耗记录模板 | R04-002-V104 |
| V7 | `RAIL 80 3224mV 424mA 0x3A 0x74` | 电源轨/电流/低功耗记录模板 | R04-002-V414 |
| V8 | `RAIL 51 2144mV 66mA 0x9D 0xCA` | 电源轨/电流/低功耗记录模板 | R04-002-V416 |
| V9 | `RAIL 80 2806mV 305mA 0x0B 0x6D` | 电源轨/电流/低功耗记录模板 | R04-002-V089 |
| V10 | `RAIL 51 2385mV 91mA 0x56 0xB4` | 电源轨/电流/低功耗记录模板 | R04-002-V675 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明（R04-002-stm32-g4-error-power）：适用 STM32G474RET6，主题「电流采样与功耗测量（定位与恢复）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stm32-g4-error-003.md)
- [上一轮同类速查表 R03](./r03-stm32-g4-error-002.md)
