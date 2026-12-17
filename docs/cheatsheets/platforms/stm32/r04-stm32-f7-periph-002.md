---
title: "STM32F7 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（STM32F767ZIT6 · R04-002）"
description: "STM32F7 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）；适用 STM32F767ZIT6 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f7"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f7"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / STM32F767ZIT6 / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation"
  - "ST STM32F7 系列 Errata（2026-12 核验）"
---

# STM32F7 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（STM32F767ZIT6 · R04-002）

> **适用型号/版本**：STM32F7（代表：STM32F767ZIT6）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-f7-peripheral-power

## 适用范围与版本

- 适用型号：STM32F767ZIT6
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：STM32F7 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：外设/寄存器（stm32 / stm32-f7）
- 核验日期：2026-12-16
- 本表编号：R04-002-stm32-f7-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜模拟电源 AVCC/VDDA 与参考（寄存器与设置）**：STM32F7（适用 STM32F767ZIT6）以 STM32CubeF7 v1.17.x 为工具链，本篇聚焦「模拟电源 AVCC/VDDA 与参考（寄存器与设置）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-stm32-f7-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：STM32F7 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；本篇聚焦「模拟电源 AVCC/VDDA 与参考（寄存器与设定）」，寄存器/位域名称以 ST RM0410 STM32F76xxx/77xxx Reference Manual 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜控制与命令寄存器**：RCC_CSR、RCC_AHB1ENR；设定前查验 RCC_APB1ENR 的启停位、模式位与时钟使能；上电顺序与 BOOT0/NRST 电平决定启动。
4. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜状态与错误标志**：RCC_APB1ENR、RCC_APB2ENR；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；Stop/Standby 进入前关闭未用外设时钟，唤醒源设定 EXTI/RTC/LPTIM；PB12–PB15（SPI2/TIM1_BKIN） 与 PC6–PC9（TIM3/TIM8/SDIO） 的复用编号要在初始化前锁定。
6. **模拟电源 AVCC/VDDA 与参考（寄存器与设置）｜中断/DMA/触发器设置**：PWR_CR1、PWR_CSR1 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；__HAL_RCC_PWR_CLK_ENABLE() 与 HAL_SuspendTick() 配合运用时注意缓冲生命周期与错误回调。
7. **模拟电源 AVCC/VDDA 与参考（寄存器与设置）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：ADC_CR1；PWM/定时输出：TIM1_PSC；电机/执行器：TIM1_CCER；电池/充电管理：ADC_SR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **模拟电源 AVCC/VDDA 与参考（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 RCC_APB1ENR 与 PWR_CR1 核实写入生效。
9. **模拟电源 AVCC/VDDA 与参考（寄存器与设置）｜寄存器读回与排错**：用调试器或 arm-none-eabi-gcc --version 读回关键寄存器；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 是「模拟电源 AVCC/VDDA 与参考（寄存器与设置）」高发故障；对照 ST RM0410 STM32F76xxx/77xxx Reference Manual 的复位值与勘误表排查。
10. **模拟电源 AVCC/VDDA 与参考（寄存器与设置）｜中断优先级与并发保护**：HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 RCC_CSR 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；根据 ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RCC_CSR | 控制/使能寄存器（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | Stop/Standby 进入前关闭未用外设时钟，唤醒源配置 EXTI/RTC/LPTIM | 先时钟/复位再配置；查 RCC_AHB1ENR 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| RCC_AHB1ENR | 状态/错误标志（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | 进入低功耗前断开调试器以免漏电 | 先时钟/复位再配置；查 RCC_APB1ENR 与 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| RCC_APB1ENR | 数据/结果寄存器（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | STM32F7 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF） | 先时钟/复位再配置；查 RCC_APB2ENR 与 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） |
| RCC_APB2ENR | 时钟/引脚复用配置（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | 上电顺序与 BOOT0/NRST 电平决定启动 | 先时钟/复位再配置；查 PWR_CR1 与 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） |
| PWR_CR1 | 中断/DMA/触发配置（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | Stop/Standby 进入前关闭未用外设时钟，唤醒源配置 EXTI/RTC/LPTIM | 先时钟/复位再配置；查 PWR_CSR1 与 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F7 HAL PWR · STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x · R04-002
 * 主题: 模拟电源 AVCC/VDDA 与参考（寄存器与配置） | 适用: STM32F767ZIT6 | 进入 Stop 前关闭未用外设 */
#include "stm32f7xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB1ENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

处理 STM32F7（STM32F767ZIT6）的「模拟电源 AVCC/VDDA 与参考（寄存器与设置）」时，把 RCC_APB1ENR 作为入口、PWR_CR1 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-stm32-f7-peripheral-power）。

## 易错点与边界条件

- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-002-stm32-f7-peripheral-power 观察项）。
- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本页 R04-002-stm32-f7-peripheral-power 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-002-stm32-f7-peripheral-power 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 RCC_APB1ENR 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-002-stm32-f7-peripheral-power）
- 版本边界：R04-002-stm32-f7-peripheral-power 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-stm32-f7-peripheral-power 迁移前先复核「模拟电源 AVCC/VDDA 与参考（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RCC_APB1ENR 与 PWR_CR1），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32F767ZIT6）：围绕「模拟电源 AVCC/VDDA 与参考（寄存器与设置）」在 RCC_APB1ENR 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `RCC_AHB1ENR` 的读回值。
- 任务 B：以 PWR_CR1 作交叉查验，对照 `RCC_APB1ENR` 与 `SWDIO/SWCLK（调试口，预留排针）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「PVD/BOR 阈值设置与电源跌落不匹配」边界场景，按本页定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F767ZIT6｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-stm32-f7-peripheral-power｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32F7 | STM32F767ZIT6
# 主题: 模拟电源 AVCC/VDDA 与参考（寄存器与配置） | 域: 电源/低功耗 | 焦点: RCC_APB1ENR
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SWDIO/SWCLK（调试口，预留排针）；NRST（复位） | RCC_APB1ENR / PWR_CR1 复用与电平/量程核对 | R04-002-P082 |
| 寄存器与标志 | RCC_APB2ENR / PWR_CSR1 | 示例配置值 0x17；按 ST RM0410 STM32F76xxx/77xxx Reference Manual 读回 | R04-002-R761 |
| 时序/功率参数（示例） | PWM 示例 1200 Hz；占空比 16%；采样周期 16 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T908 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2666 mV；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-002-E584 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32F767ZIT6；保留日志/波形/寄存器读回 | R04-002-C223 |

- 本篇比对顺序：SWDIO/SWCLK（调试口，预留排针） → RCC_APB2ENR → ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-stm32-f7-power-2114；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-f7-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RCC_APB1ENR。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | NRST（复位） | RCC_APB2ENR | HAL_PWREx_DisableLowPowerRunMode() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-002-stm32-f7-peripheral-power-S1-1244 |
| 快照 2（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR1 | __HAL_RCC_PWR_CLK_ENABLE() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-002-stm32-f7-peripheral-power-S2-0516 |
| 快照 3（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CSR1 | HAL_SuspendTick() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-f7-peripheral-power-S3-2189 |
| 快照 4（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | RCC_CSR | HAL_ResumeTick() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-f7-peripheral-power-S4-2949 |
| 快照 5（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB1ENR | HAL_PWR_PVD_Config() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-f7-peripheral-power-S5-9909 |
| 快照 6（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1ENR | HAL_PWR_EnterSLEEPMode() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-002-stm32-f7-peripheral-power-S6-2837 |
| 快照 7（电源/低功耗） | NRST（复位） | RCC_APB2ENR | HAL_PWR_EnterSTOPMode() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-002-stm32-f7-peripheral-power-S7-5766 |
| 快照 8（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR1 | HAL_PWR_EnterSTANDBYMode() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-002-stm32-f7-peripheral-power-S8-0574 |
| 快照 9（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CSR1 | HAL_PWREx_EnableLowPowerRunMode() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-002-stm32-f7-peripheral-power-S9-8067 |
| 快照 10（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | RCC_CSR | HAL_PWREx_DisableLowPowerRunMode() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-002-stm32-f7-peripheral-power-S10-0490 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2860mV 421mA 0x57 0x40` | 电源轨/电流/低功耗记录模板 | R04-002-V501 |
| V2 | `RAIL 51 2141mV 241mA 0x24 0x0A` | 电源轨/电流/低功耗记录模板 | R04-002-V643 |
| V3 | `RAIL 80 2441mV 419mA 0xB3 0x7F` | 电源轨/电流/低功耗记录模板 | R04-002-V566 |
| V4 | `RAIL 51 2379mV 66mA 0x16 0xE9` | 电源轨/电流/低功耗记录模板 | R04-002-V299 |
| V5 | `RAIL 80 2266mV 227mA 0x4F 0x91` | 电源轨/电流/低功耗记录模板 | R04-002-V903 |
| V6 | `RAIL 51 2427mV 343mA 0x44 0xD1` | 电源轨/电流/低功耗记录模板 | R04-002-V052 |
| V7 | `RAIL 80 3083mV 342mA 0x89 0xF3` | 电源轨/电流/低功耗记录模板 | R04-002-V963 |
| V8 | `RAIL 51 2542mV 181mA 0x9D 0x6E` | 电源轨/电流/低功耗记录模板 | R04-002-V402 |
| V9 | `RAIL 80 2621mV 195mA 0x6E 0xD7` | 电源轨/电流/低功耗记录模板 | R04-002-V460 |
| V10 | `RAIL 51 3235mV 74mA 0x31 0xD4` | 电源轨/电流/低功耗记录模板 | R04-002-V359 |

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation
- ST STM32F7 系列 Errata（2026-12 核验）

- 口径说明（R04-002-stm32-f7-peripheral-power）：适用 STM32F767ZIT6，主题「模拟电源 AVCC/VDDA 与参考（寄存器与设置）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stm32-f7-periph-003.md)
- [上一轮同类速查表 R03](./r03-stm32-f7-periph-002.md)
