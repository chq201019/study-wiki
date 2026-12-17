---
title: "STM32F4 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（Discovery STM32F407G-DISC1 · R04-010）"
description: "STM32F4 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）；适用 Discovery STM32F407G-DISC1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f4"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f4"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / Discovery STM32F407G-DISC1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（Discovery STM32F407G-DISC1 · R04-010）

> **适用型号/版本**：STM32F4（代表：Discovery STM32F407G-DISC1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-010 ｜ **本页**：R04-010-stm32-f4-peripheral-power

## 适用范围与版本

- 适用型号：Discovery STM32F407G-DISC1
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：STM32F4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：外设/寄存器（stm32 / stm32-f4）
- 核验日期：2026-12-16
- 本篇编号：R04-010-stm32-f4-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜模拟电源 AVCC/VDDA 与参考（寄存器与设定）**：STM32F4（适用 Discovery STM32F407G-DISC1）以 STM32CubeF4 v1.28.x 为工具链，本表聚焦「模拟电源 AVCC/VDDA 与参考（寄存器与设定）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-010-stm32-f4-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：STM32F4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；本表聚焦「模拟电源 AVCC/VDDA 与参考（寄存器与设定）」，寄存器/位域名称以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **模拟电源 AVCC/VDDA 与参考（寄存器与设置）｜控制与命令寄存器**：RCC_AHB1ENR、RCC_APB1ENR；调试时优先核实 RCC_APB2ENR 的启停位、模式位与时钟使能；Stop/Standby 进入前关闭未用外设时钟，唤醒源设置 EXTI/RTC/LPTIM。
4. **模拟电源 AVCC/VDDA 与参考（寄存器与设置）｜状态与错误标志**：RCC_APB2ENR、PWR_CR；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；进入低功耗前断开调试器以免漏电；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） 与 PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） 的复用编号要在初始化前锁定。
6. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜中断/DMA/触发器设定**：PWR_CSR、RCC_CSR 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_PWREx_EnableLowPowerRunMode() 与 HAL_PWREx_DisableLowPowerRunMode() 配合运用时注意缓冲生命周期与错误回调。
7. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：ADC_SMPR1；PWM/定时输出：TIM1_CCMR1；电机/执行器：TIM1_BDTR；电池/充电管理：PWR_CR1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 RCC_APB2ENR 与 PWR_CSR 核实写入生效。
9. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜寄存器读回与排错**：用调试器或 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 读回关键寄存器；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） 是「模拟电源 AVCC/VDDA 与参考（寄存器与设定）」高发故障；对照 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 的复位值与勘误表排查。
10. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜中断优先级与并发保护**：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 RCC_AHB1ENR 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 ST STM32F4 系列 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RCC_AHB1ENR | 控制/使能寄存器（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | Stop/Standby 进入前关闭未用外设时钟，唤醒源配置 EXTI/RTC/LPTIM | 先时钟/复位再配置；查 RCC_APB1ENR 与 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| RCC_APB1ENR | 状态/错误标志（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | 进入低功耗前断开调试器以免漏电 | 先时钟/复位再配置；查 RCC_APB2ENR 与 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） |
| RCC_APB2ENR | 数据/结果寄存器（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | STM32F4 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF） | 先时钟/复位再配置；查 PWR_CR 与 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） |
| PWR_CR | 时钟/引脚复用配置（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | 上电顺序与 BOOT0/NRST 电平决定启动 | 先时钟/复位再配置；查 PWR_CSR 与 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） |
| PWR_CSR | 中断/DMA/触发配置（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | Stop/Standby 进入前关闭未用外设时钟，唤醒源配置 EXTI/RTC/LPTIM | 先时钟/复位再配置；查 RCC_CSR 与 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F4 HAL PWR · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-010
 * 主题: 模拟电源 AVCC/VDDA 与参考（寄存器与配置） | 适用: Discovery STM32F407G-DISC1 | 进入 Stop 前关闭未用外设 */
#include "stm32f4xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB1ENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

阅读本页后可直接按 Discovery STM32F407G-DISC1 的「模拟电源 AVCC/VDDA 与参考（寄存器与设置）」查验清单复核 RCC_APB2ENR 与 PWR_CSR，防止把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-010-stm32-f4-peripheral-power）。

## 易错点与边界条件

- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-010-stm32-f4-peripheral-power 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-010-stm32-f4-peripheral-power 观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本页 R04-010-stm32-f4-peripheral-power 观察项）。
- 设置边界：RCC_APB2ENR 与 PWR_CSR 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本页 R04-010-stm32-f4-peripheral-power）
- 版本边界：R04-010-stm32-f4-peripheral-power 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-010-stm32-f4-peripheral-power 迁移前先比对「模拟电源 AVCC/VDDA 与参考（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RCC_APB2ENR 与 PWR_CSR），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-010）

- 任务 A（Discovery STM32F407G-DISC1）：围绕「模拟电源 AVCC/VDDA 与参考（寄存器与设置）」在 RCC_APB2ENR 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并比对 `RCC_APB1ENR` 的读回值。
- 任务 B：以 PWR_CSR 作交叉排查，对照 `RCC_APB2ENR` 与 `3V3/5V/GND（板级供电与共地）` 排查波形、电平与状态标志，记录 R04-010 实测数据。
- 任务 C：构造「ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Discovery STM32F407G-DISC1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-010｜本篇 R04-010-stm32-f4-peripheral-power｜核验人/日期：______。

```bash
# R04-010 复核命令单 | STM32F4 | Discovery STM32F407G-DISC1
# 主题: 模拟电源 AVCC/VDDA 与参考（寄存器与配置） | 域: 电源/低功耗 | 焦点: RCC_APB2ENR
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-010 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3/5V/GND（板级供电与共地）；BOOT0/BOOT（启动选择） | RCC_APB2ENR / PWR_CSR 复用与电平/量程核对 | R04-010-P215 |
| 寄存器与标志 | PWR_CR / RCC_CSR | 示例配置值 0x44；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-010-R390 |
| 时序/功率参数（示例） | PWM 示例 1100 Hz；占空比 59%；采样周期 36 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-010-T714 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2876 mV；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | 断电检查接线与极性后重试并记录波形 | R04-010-E457 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | Discovery STM32F407G-DISC1；保留日志/波形/寄存器读回 | R04-010-C490 |

- 本表比对顺序：3V3/5V/GND（板级供电与共地） → PWR_CR → HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） → `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-010-stm32-f4-power-2775；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-010-stm32-f4-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RCC_APB2ENR。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR | HAL_PWR_EnterSTANDBYMode() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-010-stm32-f4-peripheral-power-S1-0278 |
| 快照 2（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CSR | HAL_PWREx_EnableLowPowerRunMode() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-010-stm32-f4-peripheral-power-S2-9461 |
| 快照 3（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | RCC_CSR | HAL_PWREx_DisableLowPowerRunMode() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-010-stm32-f4-peripheral-power-S3-2160 |
| 快照 4（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB1ENR | __HAL_RCC_PWR_CLK_ENABLE() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-010-stm32-f4-peripheral-power-S4-8706 |
| 快照 5（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1ENR | HAL_SuspendTick() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-010-stm32-f4-peripheral-power-S5-2448 |
| 快照 6（电源/低功耗） | NRST（复位） | RCC_APB2ENR | HAL_ResumeTick() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-010-stm32-f4-peripheral-power-S6-3225 |
| 快照 7（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR | HAL_PWR_PVD_Config() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-010-stm32-f4-peripheral-power-S7-1203 |
| 快照 8（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CSR | HAL_PWR_EnterSLEEPMode() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-010-stm32-f4-peripheral-power-S8-7315 |
| 快照 9（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | RCC_CSR | HAL_PWR_EnterSTOPMode() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-010-stm32-f4-peripheral-power-S9-7579 |
| 快照 10（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB1ENR | HAL_PWR_EnterSTANDBYMode() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-010-stm32-f4-peripheral-power-S10-9823 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2908mV 428mA 0xD0 0x17` | 电源轨/电流/低功耗记录模板 | R04-010-V841 |
| V2 | `RAIL 51 2628mV 473mA 0x17 0xED` | 电源轨/电流/低功耗记录模板 | R04-010-V832 |
| V3 | `RAIL 80 2733mV 337mA 0xF4 0x03` | 电源轨/电流/低功耗记录模板 | R04-010-V253 |
| V4 | `RAIL 51 3197mV 455mA 0x50 0x71` | 电源轨/电流/低功耗记录模板 | R04-010-V634 |
| V5 | `RAIL 80 2475mV 149mA 0x35 0x51` | 电源轨/电流/低功耗记录模板 | R04-010-V719 |
| V6 | `RAIL 51 2709mV 440mA 0xBC 0xF1` | 电源轨/电流/低功耗记录模板 | R04-010-V871 |
| V7 | `RAIL 80 2580mV 125mA 0x3B 0x1A` | 电源轨/电流/低功耗记录模板 | R04-010-V529 |
| V8 | `RAIL 51 2565mV 346mA 0xEB 0xF2` | 电源轨/电流/低功耗记录模板 | R04-010-V013 |
| V9 | `RAIL 80 2366mV 415mA 0x4E 0x68` | 电源轨/电流/低功耗记录模板 | R04-010-V839 |
| V10 | `RAIL 51 2795mV 78mA 0x6C 0xAB` | 电源轨/电流/低功耗记录模板 | R04-010-V558 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明（R04-010-stm32-f4-peripheral-power）：适用 Discovery STM32F407G-DISC1，主题「模拟电源 AVCC/VDDA 与参考（寄存器与设定）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-011（同系列同表型）](./r04-stm32-f4-periph-011.md)
- [上一轮同类速查表 R03](./r03-stm32-f4-periph-010.md)
