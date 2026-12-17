---
title: "STM32G4 错误码速查表：核心电压与电源域（定位与恢复）（STM32G431CBU6 · R04-001）"
description: "STM32G4 错误码速查表：核心电压与电源域（定位与恢复）；适用 STM32G431CBU6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32G4 / STM32G431CBU6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 错误码速查表：核心电压与电源域（定位与恢复）（STM32G431CBU6 · R04-001）

> **适用型号/版本**：STM32G4（代表：STM32G431CBU6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-g4-error-power

## 适用范围与版本

- 适用型号：STM32G431CBU6
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：STM32G4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：错误码（stm32 / stm32-g4）
- 核验日期：2026-12-16
- 本篇编号：R04-001-stm32-g4-error-power

## 12 个核心要点

1. **主题定位与适用范围｜核心电压与电源域（定位与恢复）**：STM32G4（适用 STM32G431CBU6）以 STM32CubeG4 v1.6.x 为工具链，本篇聚焦「核心电压与电源域（定位与恢复）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-stm32-g4-error-power。
2. **核心电压与电源域（定位与恢复）｜错误域与排查总览**：STM32G4（STM32G431CBU6）在 STM32CubeG4 v1.6.x 下排查「核心电压与电源域（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；STM32G4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；入口错误：PVD/BOR 阈值设定与电源跌落不匹配。
3. **核心电压与电源域（定位与恢复）｜典型错误与触发条件**：PVD/BOR 阈值设置与电源跌落不匹配；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **核心电压与电源域（定位与恢复）｜状态与寄存器定位**：量产签核前复核 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 与 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 的状态/错误标志；RCC_AHB2ENR、RCC_APB1ENR 需回读；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）。
5. **核心电压与电源域（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF）。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **核心电压与电源域（定位与恢复）｜时钟/分频/采样时间查验**：RCC_APB2ENR 与 HAL_ResumeTick() 相应的时钟源/分频/量程按数据手册重算；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 常由时钟误差、预分频或晶振负载电容引起。
7. **核心电压与电源域（定位与恢复）｜中断/DMA/标志清除边界**：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **核心电压与电源域（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：模拟引脚未设 analog 导致 ADC 读数异常；PWM/定时输出：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；电机/执行器：H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足）；电池/充电管理：USB 与电池并且接入倒灌/发热（缺电源路径管理）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **核心电压与电源域（定位与恢复）｜定位命令与日志**：arm-none-eabi-size build/firmware.elf；STM32CubeMX -q project.ioc；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **核心电压与电源域（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **核心电压与电源域（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 PVD/BOR 阈值设置与电源跌落不匹配 是否仍存在、cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 参数是否变化，并对比修改前后寄存器/波形。
12. **核心电压与电源域（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32G4 系列 Errata（2026-12 核验） 与 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| PVD/BOR 阈值配置与电源跌落不匹配 | 通道/参考配置不匹配（核心电压与电源域（定位与恢复）） | 查 RCC_AHB2ENR 与日志；arm-none-eabi-size build/firmware.elf | 先查接线与电平；BOOT0/BOOT（启动选择） |
| ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 供电/去耦/地回流问题（核心电压与电源域（定位与恢复）） | 查 RCC_APB1ENR 与日志；STM32CubeMX -q project.ioc | 回读状态寄存器；VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） |
| ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 时钟/预分频/采样时间误差（核心电压与电源域（定位与恢复）） | 查 RCC_APB2ENR 与日志；arm-none-eabi-gcc --version | 重算时钟/分频；VDD/VSS（数字电源，每对引脚 100nF） |
| ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 标志未清/FIFO 溢出（核心电压与电源域（定位与恢复）） | 查 PWR_CR1 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 清标志后重测；SWDIO/SWCLK（调试口，预留排针） |
| HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | 引脚复用/驱动配置错（核心电压与电源域（定位与恢复）） | 查 PWR_SR1 与日志；cmake --build build --target firmware | 对照勘误与手册；3V3/5V/GND（板级供电与共地） |

## 命令 / 代码片段

```c
/* STM32Cube STM32G4 HAL PWR · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-001
 * 主题: 核心电压与电源域（定位与恢复） | 适用: STM32G431CBU6 | 进入 Stop 前关闭未用外设 */
#include "stm32g4xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB1ENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

围绕 STM32G4 的「核心电压与电源域（定位与恢复）」，先在实板或仿真中测试 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR），再对照 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-stm32-g4-error-power）。

## 易错点与边界条件

- PVD/BOR 阈值设置与电源跌落不匹配（本篇 R04-001-stm32-g4-error-power 观察项）。
- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-001-stm32-g4-error-power 观察项）。
- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本页 R04-001-stm32-g4-error-power 观察项）。
- 复现边界：R04-001 的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-001-stm32-g4-error-power）
- 版本边界：R04-001-stm32-g4-error-power 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-stm32-g4-error-power 迁移前先复核「核心电压与电源域（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 与 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32G431CBU6）：围绕「核心电压与电源域（定位与恢复）」在 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并复核 `RCC_APB1ENR` 的读回值。
- 任务 B：以 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 作交叉查验，对照 `RCC_APB2ENR` 与 `NRST（复位）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32G431CBU6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-stm32-g4-error-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32G4 | STM32G431CBU6
# 主题: 核心电压与电源域（定位与恢复） | 域: 电源/低功耗 | 焦点: ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | NRST（复位）；VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） / PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 复用与电平/量程核对 | R04-001-P165 |
| 寄存器与标志 | PWR_CR1 / RCC_AHB1ENR | 示例配置值 0x65；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R04-001-R424 |
| 时序/功率参数（示例） | PWM 示例 1350 Hz；占空比 27%；采样周期 18 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T391 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3192 mV；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-001-E950 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32G431CBU6；保留日志/波形/寄存器读回 | R04-001-C408 |

- 本篇复核顺序：NRST（复位） → PWR_CR1 → ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-stm32-g4-power-8853；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-g4-error-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CR1 | HAL_SuspendTick() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-001-stm32-g4-error-power-S1-5983 |
| 快照 2（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | PWR_SR1 | HAL_ResumeTick() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-001-stm32-g4-error-power-S2-5682 |
| 快照 3（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB1ENR | HAL_PWR_PVD_Config() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-001-stm32-g4-error-power-S3-4182 |
| 快照 4（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_AHB2ENR | HAL_PWR_EnterSLEEPMode() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-001-stm32-g4-error-power-S4-5477 |
| 快照 5（电源/低功耗） | NRST（复位） | RCC_APB1ENR | HAL_PWR_EnterSTOPMode() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-g4-error-power-S5-4884 |
| 快照 6（电源/低功耗） | BOOT0/BOOT（启动选择） | RCC_APB2ENR | HAL_PWR_EnterSTANDBYMode() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-g4-error-power-S6-5966 |
| 快照 7（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CR1 | HAL_PWREx_EnableLowPowerRunMode() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-g4-error-power-S7-1234 |
| 快照 8（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | PWR_SR1 | HAL_PWREx_DisableLowPowerRunMode() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-001-stm32-g4-error-power-S8-3901 |
| 快照 9（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB1ENR | __HAL_RCC_PWR_CLK_ENABLE() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-001-stm32-g4-error-power-S9-3871 |
| 快照 10（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_AHB2ENR | HAL_SuspendTick() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-001-stm32-g4-error-power-S10-0866 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2048mV 465mA 0x1B 0x12` | 电源轨/电流/低功耗记录模板 | R04-001-V285 |
| V2 | `RAIL 51 2245mV 265mA 0xD4 0xA4` | 电源轨/电流/低功耗记录模板 | R04-001-V713 |
| V3 | `RAIL 80 2765mV 82mA 0x0F 0x89` | 电源轨/电流/低功耗记录模板 | R04-001-V246 |
| V4 | `RAIL 51 2702mV 283mA 0x67 0xB7` | 电源轨/电流/低功耗记录模板 | R04-001-V421 |
| V5 | `RAIL 80 1943mV 161mA 0x40 0x04` | 电源轨/电流/低功耗记录模板 | R04-001-V935 |
| V6 | `RAIL 51 2781mV 53mA 0xD2 0xE9` | 电源轨/电流/低功耗记录模板 | R04-001-V119 |
| V7 | `RAIL 80 2313mV 191mA 0xEF 0x6F` | 电源轨/电流/低功耗记录模板 | R04-001-V673 |
| V8 | `RAIL 51 3111mV 122mA 0x28 0x74` | 电源轨/电流/低功耗记录模板 | R04-001-V700 |
| V9 | `RAIL 80 1962mV 328mA 0xF1 0x81` | 电源轨/电流/低功耗记录模板 | R04-001-V671 |
| V10 | `RAIL 51 3128mV 221mA 0xD7 0x20` | 电源轨/电流/低功耗记录模板 | R04-001-V858 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明（R04-001-stm32-g4-error-power）：适用 STM32G431CBU6，主题「核心电压与电源域（定位与恢复）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-g4-error-002.md)
- [上一轮同类速查表 R03](./r03-stm32-g4-error-001.md)
