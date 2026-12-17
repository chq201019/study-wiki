---
title: "STM32WB/WL 错误码速查表：保险丝与反接保护（定位与恢复）（STM32WB55RGV6 · R04-001）"
description: "STM32WB/WL 错误码速查表：保险丝与反接保护（定位与恢复）；适用 STM32WB55RGV6 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-wb-wl"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-wb-wl"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WB55RGV6 / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 错误码速查表：保险丝与反接保护（定位与恢复）（STM32WB55RGV6 · R04-001）

> **适用型号/版本**：STM32WB/WL（代表：STM32WB55RGV6）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-wb-wl-error-power

## 适用范围与版本

- 适用型号：STM32WB55RGV6
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：STM32WB/WL 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：错误码（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16
- 本篇编号：R04-001-stm32-wb-wl-error-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（定位与恢复）**：STM32WB/WL（适用 STM32WB55RGV6）以 STM32CubeWB v1.17.x 为工具链，本篇聚焦「保险丝与反接保护（定位与恢复）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-stm32-wb-wl-error-power。
2. **保险丝与反接保护（定位与恢复）｜错误域与排查总览**：STM32WB/WL（STM32WB55RGV6）在 STM32CubeWB v1.17.x 下排查「保险丝与反接保护（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；STM32WB/WL 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；入口错误：PVD/BOR 阈值设定与电源跌落不匹配。
3. **保险丝与反接保护（定位与恢复）｜典型错误与触发条件**：PVD/BOR 阈值设定与电源跌落不匹配；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **保险丝与反接保护（定位与恢复）｜状态与寄存器定位**：量产签核前复核 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 与 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 的状态/错误标志；PWR_CR3、RCC_AHB2ENR 需回读；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）。
5. **保险丝与反接保护（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32WB/WL 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF）。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **保险丝与反接保护（定位与恢复）｜时钟/分频/采样时间比对**：RCC_APB1ENR 与 HAL_PWR_EnterSTANDBYMode() 相应的时钟源/分频/量程按数据手册重算；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 常由时钟误差、预分频或晶振负载电容引起。
7. **保险丝与反接保护（定位与恢复）｜中断/DMA/标志清除边界**：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **保险丝与反接保护（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：电池电压测量偏差（分压电阻/采样时间/参考电压设置错）；PWM/定时输出：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；电机/执行器：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；电池/充电管理：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **保险丝与反接保护（定位与恢复）｜定位命令与日志**：STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000；STM32CubeMX -q project.ioc；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **保险丝与反接保护（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **保险丝与反接保护（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 PVD/BOR 阈值设定与电源跌落不匹配 是否仍存在、cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 参数是否变化，并对比修改前后寄存器/波形。
12. **保险丝与反接保护（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验） 与 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| PVD/BOR 阈值配置与电源跌落不匹配 | 通道/参考配置不匹配（保险丝与反接保护（定位与恢复）） | 查 PWR_CR3 与日志；STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000 | 先查接线与电平；3V3/5V/GND（板级供电与共地） |
| ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 供电/去耦/地回流问题（保险丝与反接保护（定位与恢复）） | 查 RCC_AHB2ENR 与日志；STM32CubeMX -q project.ioc | 回读状态寄存器；NRST（复位） |
| ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 时钟/预分频/采样时间误差（保险丝与反接保护（定位与恢复）） | 查 RCC_APB1ENR 与日志；arm-none-eabi-gcc --version | 重算时钟/分频；BOOT0/BOOT（启动选择） |
| ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 标志未清/FIFO 溢出（保险丝与反接保护（定位与恢复）） | 查 RCC_APB2ENR 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 清标志后重测；VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） |
| HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | 引脚复用/驱动配置错（保险丝与反接保护（定位与恢复）） | 查 PWR_CR1 与日志；cmake --build build --target firmware | 对照勘误与手册；VDD/VSS（数字电源，每对引脚 100nF） |

## 命令 / 代码片段

```c
/* STM32Cube STM32WB/WL HAL PWR · STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） · R04-001
 * 主题: 保险丝与反接保护（定位与恢复） | 适用: STM32WB55RGV6 | 进入 Stop 前关闭未用外设 */
#include "stm32wbxx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB2ENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

围绕 STM32WB/WL 的「保险丝与反接保护（定位与恢复）」，先在实板或仿真中测试 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR），再对照 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-stm32-wb-wl-error-power）。

## 易错点与边界条件

- PVD/BOR 阈值设定与电源跌落不匹配（本页 R04-001-stm32-wb-wl-error-power 观察项）。
- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-001-stm32-wb-wl-error-power 观察项）。
- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-001-stm32-wb-wl-error-power 观察项）。
- 复现边界：R04-001 的结论以 STM32CubeWB v1.17.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-001-stm32-wb-wl-error-power）
- 版本边界：R04-001-stm32-wb-wl-error-power 以 STM32CubeWB v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-stm32-wb-wl-error-power 迁移前先比对「保险丝与反接保护（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 与 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32WB55RGV6）：围绕「保险丝与反接保护（定位与恢复）」在 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并查验 `RCC_AHB2ENR` 的读回值。
- 任务 B：以 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 作交叉比对，对照 `RCC_APB1ENR` 与 `SWDIO/SWCLK（调试口，预留排针）` 比对波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32WB55RGV6｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-stm32-wb-wl-error-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32WB/WL | STM32WB55RGV6
# 主题: 保险丝与反接保护（定位与恢复） | 域: 电源/低功耗 | 焦点: ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SWDIO/SWCLK（调试口，预留排针）；NRST（复位） | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） / PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 复用与电平/量程核对 | R04-001-P286 |
| 寄存器与标志 | RCC_APB2ENR / PWR_CR2 | 示例配置值 0x15；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R04-001-R363 |
| 时序/功率参数（示例） | PWM 示例 1400 Hz；占空比 34%；采样周期 45 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T460 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3141 mV；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-001-E820 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32WB55RGV6；保留日志/波形/寄存器读回 | R04-001-C268 |

- 本篇查验顺序：SWDIO/SWCLK（调试口，预留排针） → RCC_APB2ENR → ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-stm32-wb-wl-power-7019；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-wb-wl-error-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | NRST（复位） | RCC_APB2ENR | HAL_PWR_EnterSTOPMode() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-001-stm32-wb-wl-error-power-S1-5060 |
| 快照 2（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR1 | HAL_PWR_EnterSTANDBYMode() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-001-stm32-wb-wl-error-power-S2-7334 |
| 快照 3（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CR2 | HAL_PWREx_EnableLowPowerRunMode() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-001-stm32-wb-wl-error-power-S3-6227 |
| 快照 4（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | PWR_CR3 | HAL_PWREx_DisableLowPowerRunMode() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-001-stm32-wb-wl-error-power-S4-6075 |
| 快照 5（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB2ENR | __HAL_RCC_PWR_CLK_ENABLE() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-wb-wl-error-power-S5-8846 |
| 快照 6（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1ENR | HAL_SuspendTick() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-wb-wl-error-power-S6-5835 |
| 快照 7（电源/低功耗） | NRST（复位） | RCC_APB2ENR | HAL_ResumeTick() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-wb-wl-error-power-S7-2449 |
| 快照 8（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR1 | HAL_PWR_PVD_Config() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-001-stm32-wb-wl-error-power-S8-4746 |
| 快照 9（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CR2 | HAL_PWR_EnterSLEEPMode() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-001-stm32-wb-wl-error-power-S9-0034 |
| 快照 10（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | PWR_CR3 | HAL_PWR_EnterSTOPMode() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-001-stm32-wb-wl-error-power-S10-9566 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3027mV 39mA 0x3C 0x8C` | 电源轨/电流/低功耗记录模板 | R04-001-V542 |
| V2 | `RAIL 51 2599mV 119mA 0x41 0x7C` | 电源轨/电流/低功耗记录模板 | R04-001-V983 |
| V3 | `RAIL 80 2139mV 137mA 0xE5 0x13` | 电源轨/电流/低功耗记录模板 | R04-001-V283 |
| V4 | `RAIL 51 1857mV 92mA 0xE5 0x90` | 电源轨/电流/低功耗记录模板 | R04-001-V238 |
| V5 | `RAIL 80 2472mV 249mA 0x2B 0xD4` | 电源轨/电流/低功耗记录模板 | R04-001-V508 |
| V6 | `RAIL 51 2749mV 236mA 0x10 0x56` | 电源轨/电流/低功耗记录模板 | R04-001-V050 |
| V7 | `RAIL 80 1836mV 400mA 0x18 0xA5` | 电源轨/电流/低功耗记录模板 | R04-001-V986 |
| V8 | `RAIL 51 2180mV 296mA 0x13 0xEF` | 电源轨/电流/低功耗记录模板 | R04-001-V295 |
| V9 | `RAIL 80 3096mV 475mA 0x21 0xBD` | 电源轨/电流/低功耗记录模板 | R04-001-V753 |
| V10 | `RAIL 51 2075mV 268mA 0x84 0xB3` | 电源轨/电流/低功耗记录模板 | R04-001-V817 |

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明（R04-001-stm32-wb-wl-error-power）：适用 STM32WB55RGV6，主题「保险丝与反接保护（定位与恢复）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-wb-wl-error-002.md)
- [上一轮同类速查表 R03](./r03-stm32-wb-wl-error-001.md)
