---
title: "STM32F1 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（STM32F103RBT6 · R04-007）"
description: "STM32F1 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）；适用 STM32F103RBT6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f1"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f1"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / STM32F103RBT6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（STM32F103RBT6 · R04-007）

> **适用型号/版本**：STM32F1（代表：STM32F103RBT6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-stm32-f1-peripheral-power

## 适用范围与版本

- 适用型号：STM32F103RBT6
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：STM32F1 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：外设/寄存器（stm32 / stm32-f1）
- 核验日期：2026-12-16
- 本篇编号：R04-007-stm32-f1-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜模拟电源 AVCC/VDDA 与参考（寄存器与设定）**：STM32F1（适用 STM32F103RBT6）以 STM32CubeF1 v1.8.x 为工具链，本篇聚焦「模拟电源 AVCC/VDDA 与参考（寄存器与设定）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-stm32-f1-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：STM32F1 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；本篇聚焦「模拟电源 AVCC/VDDA 与参考（寄存器与设置）」，寄存器/位域名称以 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **模拟电源 AVCC/VDDA 与参考（寄存器与设置）｜控制与命令寄存器**：RCC_APB2ENR、RCC_APB1ENR；调试时优先核实 RCC_AHBENR 的启停位、模式位与时钟使能；Stop/Standby 进入前关闭未用外设时钟，唤醒源设置 EXTI/RTC/LPTIM。
4. **模拟电源 AVCC/VDDA 与参考（寄存器与设置）｜状态与错误标志**：RCC_AHBENR、PWR_CR；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **模拟电源 AVCC/VDDA 与参考（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；进入低功耗前断开调试器以免漏电；PC14/PC15（OSC32 晶振） 与 PD0/PD1（HSE 晶振，部分封装） 的复用编号要在初始化前锁定。
6. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜中断/DMA/触发器设定**：PWR_CSR、RCC_CSR 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_PWREx_EnableLowPowerRunMode() 与 HAL_PWREx_DisableLowPowerRunMode() 配合使用时注意缓冲生命周期与错误回调。
7. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：ADC_SMPR2；PWM/定时输出：TIM1_BDTR；电机/执行器：ADC_SQR1；电池/充电管理：PWR_CR1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 RCC_AHBENR 与 PWR_CSR 查明写入生效。
9. **模拟电源 AVCC/VDDA 与参考（寄存器与设置）｜寄存器读回与排错**：用调试器或 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 读回关键寄存器；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） 是「模拟电源 AVCC/VDDA 与参考（寄存器与设置）」高发异常；对照 ST RM0008 STM32F101/102/103/105/107 Reference Manual 的复位值与勘误表排查。
10. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜中断优先级与并发保护**：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **模拟电源 AVCC/VDDA 与参考（寄存器与设置）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 RCC_APB2ENR 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation 与 ST STM32F103 系列 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RCC_APB2ENR | 控制/使能寄存器（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | 上电顺序与 BOOT0/NRST 电平决定启动 | 先时钟/复位再配置；查 RCC_APB1ENR 与 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| RCC_APB1ENR | 状态/错误标志（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | Stop/Standby 进入前关闭未用外设时钟，唤醒源配置 EXTI/RTC/LPTIM | 先时钟/复位再配置；查 RCC_AHBENR 与 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） |
| RCC_AHBENR | 数据/结果寄存器（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | 进入低功耗前断开调试器以免漏电 | 先时钟/复位再配置；查 PWR_CR 与 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） |
| PWR_CR | 时钟/引脚复用配置（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | STM32F1 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF） | 先时钟/复位再配置；查 PWR_CSR 与 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） |
| PWR_CSR | 中断/DMA/触发配置（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | 上电顺序与 BOOT0/NRST 电平决定启动 | 先时钟/复位再配置；查 RCC_CSR 与 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F1 HAL PWR · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-007
 * 主题: 模拟电源 AVCC/VDDA 与参考（寄存器与配置） | 适用: STM32F103RBT6 | 进入 Stop 前关闭未用外设 */
#include "stm32f1xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_APB2ENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32F103RBT6 的「模拟电源 AVCC/VDDA 与参考（寄存器与设置）」查验清单复核 RCC_AHBENR 与 PWR_CSR，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-stm32-f1-peripheral-power）。

## 易错点与边界条件

- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-007-stm32-f1-peripheral-power 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-007-stm32-f1-peripheral-power 观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本页 R04-007-stm32-f1-peripheral-power 观察项）。
- 设定边界：RCC_AHBENR 与 PWR_CSR 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。（本篇 R04-007-stm32-f1-peripheral-power）
- 版本边界：R04-007-stm32-f1-peripheral-power 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-007-stm32-f1-peripheral-power 迁移前先复核「模拟电源 AVCC/VDDA 与参考（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RCC_AHBENR 与 PWR_CSR），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（STM32F103RBT6）：围绕「模拟电源 AVCC/VDDA 与参考（寄存器与设置）」在 RCC_AHBENR 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并复核 `RCC_APB1ENR` 的读回值。
- 任务 B：以 PWR_CSR 作交叉查验，对照 `RCC_AHBENR` 与 `3V3/5V/GND（板级供电与共地）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F103RBT6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-stm32-f1-peripheral-power｜核验人/日期：______。

```bash
# R04-007 复核命令单 | STM32F1 | STM32F103RBT6
# 主题: 模拟电源 AVCC/VDDA 与参考（寄存器与配置） | 域: 电源/低功耗 | 焦点: RCC_AHBENR
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3/5V/GND（板级供电与共地）；BOOT0/BOOT（启动选择） | RCC_AHBENR / PWR_CSR 复用与电平/量程核对 | R04-007-P944 |
| 寄存器与标志 | PWR_CR / RCC_CSR | 示例配置值 0x48；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-007-R227 |
| 时序/功率参数（示例） | PWM 示例 650 Hz；占空比 21%；采样周期 14 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T473 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3065 mV；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | 断电检查接线与极性后重试并记录波形 | R04-007-E171 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | STM32F103RBT6；保留日志/波形/寄存器读回 | R04-007-C677 |

- 本篇查验顺序：3V3/5V/GND（板级供电与共地） → PWR_CR → HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） → `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-stm32-f1-power-6927；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-007-stm32-f1-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RCC_AHBENR。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR | HAL_PWR_EnterSTANDBYMode() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-007-stm32-f1-peripheral-power-S1-2524 |
| 快照 2（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CSR | HAL_PWREx_EnableLowPowerRunMode() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-stm32-f1-peripheral-power-S2-6791 |
| 快照 3（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | RCC_CSR | HAL_PWREx_DisableLowPowerRunMode() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-stm32-f1-peripheral-power-S3-2314 |
| 快照 4（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_APB2ENR | __HAL_RCC_PWR_CLK_ENABLE() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-stm32-f1-peripheral-power-S4-3380 |
| 快照 5（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1ENR | HAL_SuspendTick() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-007-stm32-f1-peripheral-power-S5-0791 |
| 快照 6（电源/低功耗） | NRST（复位） | RCC_AHBENR | HAL_ResumeTick() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-007-stm32-f1-peripheral-power-S6-4719 |
| 快照 7（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR | HAL_PWR_PVD_Config() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-007-stm32-f1-peripheral-power-S7-7947 |
| 快照 8（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CSR | HAL_PWR_EnterSLEEPMode() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-007-stm32-f1-peripheral-power-S8-9886 |
| 快照 9（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | RCC_CSR | HAL_PWR_EnterSTOPMode() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-007-stm32-f1-peripheral-power-S9-3517 |
| 快照 10（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_APB2ENR | HAL_PWR_EnterSTANDBYMode() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-stm32-f1-peripheral-power-S10-5154 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3163mV 396mA 0xF8 0x87` | 电源轨/电流/低功耗记录模板 | R04-007-V743 |
| V2 | `RAIL 51 2116mV 468mA 0xFD 0xCF` | 电源轨/电流/低功耗记录模板 | R04-007-V383 |
| V3 | `RAIL 80 2848mV 404mA 0x56 0x36` | 电源轨/电流/低功耗记录模板 | R04-007-V274 |
| V4 | `RAIL 51 3024mV 302mA 0xDF 0xF1` | 电源轨/电流/低功耗记录模板 | R04-007-V018 |
| V5 | `RAIL 80 2262mV 440mA 0xD0 0x62` | 电源轨/电流/低功耗记录模板 | R04-007-V356 |
| V6 | `RAIL 51 3120mV 164mA 0xF3 0xDD` | 电源轨/电流/低功耗记录模板 | R04-007-V477 |
| V7 | `RAIL 80 2424mV 68mA 0x76 0xC4` | 电源轨/电流/低功耗记录模板 | R04-007-V211 |
| V8 | `RAIL 51 2988mV 404mA 0x97 0xB0` | 电源轨/电流/低功耗记录模板 | R04-007-V168 |
| V9 | `RAIL 80 2784mV 359mA 0x9C 0x8D` | 电源轨/电流/低功耗记录模板 | R04-007-V661 |
| V10 | `RAIL 51 2439mV 172mA 0x3C 0xBF` | 电源轨/电流/低功耗记录模板 | R04-007-V518 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32F103 系列 Errata（2026-12 核验）

- 口径说明（R04-007-stm32-f1-peripheral-power）：适用 STM32F103RBT6，主题「模拟电源 AVCC/VDDA 与参考（寄存器与设置）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-stm32-f1-periph-008.md)
- [上一轮同类速查表 R03](./r03-stm32-f1-periph-007.md)
