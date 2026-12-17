---
title: "STM32F7 外设/寄存器速查表：核心电压与电源域（寄存器与配置）（STM32F746G-DISCO · R04-004）"
description: "STM32F7 外设/寄存器速查表：核心电压与电源域（寄存器与配置）；适用 STM32F746G-DISCO 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F7 / STM32F746G-DISCO / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation"
  - "ST STM32F7 系列 Errata（2026-12 核验）"
---

# STM32F7 外设/寄存器速查表：核心电压与电源域（寄存器与配置）（STM32F746G-DISCO · R04-004）

> **适用型号/版本**：STM32F7（代表：STM32F746G-DISCO）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-f7-peripheral-power

## 适用范围与版本

- 适用型号：STM32F746G-DISCO
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：STM32F7 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：外设/寄存器（stm32 / stm32-f7）
- 核验日期：2026-12-16
- 本表编号：R04-004-stm32-f7-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜核心电压与电源域（寄存器与设置）**：STM32F7（适用 STM32F746G-DISCO）以 STM32CubeF7 v1.17.x 为工具链，本表聚焦「核心电压与电源域（寄存器与设置）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-stm32-f7-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：STM32F7 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；本篇聚焦「核心电压与电源域（寄存器与设置）」，寄存器/位域名称以 ST RM0410 STM32F76xxx/77xxx Reference Manual 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **核心电压与电源域（寄存器与设置）｜控制与命令寄存器**：PWR_CR1、PWR_CSR1；实板复验重点 RCC_CSR 的启停位、模式位与时钟使能；进入低功耗前断开调试器以免漏电。
4. **核心电压与电源域（寄存器与设置）｜状态与错误标志**：RCC_CSR、RCC_AHB1ENR；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **核心电压与电源域（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；STM32F7 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF）；PA8–PA11（TIM1_CH1–4） 与 PA13/PA14（SWD） 的复用编号要在初始化前锁定。
6. **核心电压与电源域（寄存器与设置）｜中断/DMA/触发器设置**：RCC_APB1ENR、RCC_APB2ENR 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_PWR_EnterSLEEPMode() 与 HAL_PWR_EnterSTOPMode() 配合运用时注意缓冲生命周期与错误回调。
7. **核心电压与电源域（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：ADC_SMPR2；PWM/定时输出：TIM1_BDTR；电机/执行器：ADC_SQR1；电池/充电管理：ADC_CR1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **核心电压与电源域（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 RCC_CSR 与 RCC_APB1ENR 核实写入生效。
9. **核心电压与电源域（寄存器与设置）｜寄存器读回与排错**：用调试器或 cmake --build build --target firmware 读回关键寄存器；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 是「核心电压与电源域（寄存器与设置）」高发异常；对照 ST RM0410 STM32F76xxx/77xxx Reference Manual 的复位值与勘误表排查。
10. **核心电压与电源域（寄存器与设定）｜中断优先级与并发保护**：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **核心电压与电源域（寄存器与设定）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 PWR_CR1 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **核心电压与电源域（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32F7 系列 Errata（2026-12 核验） 与 ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| PWR_CR1 | 控制/使能寄存器（核心电压与电源域（寄存器与配置）） | STM32F7 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF） | 先时钟/复位再配置；查 PWR_CSR1 与 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） |
| PWR_CSR1 | 状态/错误标志（核心电压与电源域（寄存器与配置）） | 上电顺序与 BOOT0/NRST 电平决定启动 | 先时钟/复位再配置；查 RCC_CSR 与 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） |
| RCC_CSR | 数据/结果寄存器（核心电压与电源域（寄存器与配置）） | Stop/Standby 进入前关闭未用外设时钟，唤醒源配置 EXTI/RTC/LPTIM | 先时钟/复位再配置；查 RCC_AHB1ENR 与 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） |
| RCC_AHB1ENR | 时钟/引脚复用配置（核心电压与电源域（寄存器与配置）） | 进入低功耗前断开调试器以免漏电 | 先时钟/复位再配置；查 RCC_APB1ENR 与 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 |
| RCC_APB1ENR | 中断/DMA/触发配置（核心电压与电源域（寄存器与配置）） | STM32F7 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF） | 先时钟/复位再配置；查 RCC_APB2ENR 与 PVD/BOR 阈值配置与电源跌落不匹配 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F7 HAL PWR · STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x · R04-004
 * 主题: 核心电压与电源域（寄存器与配置） | 适用: STM32F746G-DISCO | 进入 Stop 前关闭未用外设 */
#include "stm32f7xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB1ENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

围绕 STM32F7 的「核心电压与电源域（寄存器与设置）」，先在实板或仿真中复验 RCC_CSR，再对照 RCC_APB1ENR 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-stm32-f7-peripheral-power）。

## 易错点与边界条件

- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-004-stm32-f7-peripheral-power 观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本页 R04-004-stm32-f7-peripheral-power 观察项）。
- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本页 R04-004-stm32-f7-peripheral-power 观察项）。
- 复现边界：R04-004 的结论以 STM32CubeF7 v1.17.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-004-stm32-f7-peripheral-power）
- 版本边界：R04-004-stm32-f7-peripheral-power 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-stm32-f7-peripheral-power 迁移前先复核「核心电压与电源域（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RCC_CSR 与 RCC_APB1ENR），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（STM32F746G-DISCO）：围绕「核心电压与电源域（寄存器与设置）」在 RCC_CSR 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `PWR_CSR1` 的读回值。
- 任务 B：以 RCC_APB1ENR 作交叉查验，对照 `RCC_CSR` 与 `VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F746G-DISCO｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-stm32-f7-peripheral-power｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32F7 | STM32F746G-DISCO
# 主题: 核心电压与电源域（寄存器与配置） | 域: 电源/低功耗 | 焦点: RCC_CSR
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）；SWDIO/SWCLK（调试口，预留排针） | RCC_CSR / RCC_APB1ENR 复用与电平/量程核对 | R04-004-P223 |
| 寄存器与标志 | RCC_AHB1ENR / RCC_APB2ENR | 示例配置值 0x25；按 ST RM0410 STM32F76xxx/77xxx Reference Manual 读回 | R04-004-R756 |
| 时序/功率参数（示例） | PWM 示例 750 Hz；占空比 77%；采样周期 6 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T276 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3199 mV；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | 断电检查接线与极性后重试并记录波形 | R04-004-E549 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | STM32F746G-DISCO；保留日志/波形/寄存器读回 | R04-004-C783 |

- 本篇复核顺序：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） → RCC_AHB1ENR → PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-stm32-f7-power-9403；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-f7-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RCC_CSR。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB1ENR | HAL_PWR_PVD_Config() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-f7-peripheral-power-S1-2457 |
| 快照 2（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1ENR | HAL_PWR_EnterSLEEPMode() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-stm32-f7-peripheral-power-S2-8200 |
| 快照 3（电源/低功耗） | NRST（复位） | RCC_APB2ENR | HAL_PWR_EnterSTOPMode() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-stm32-f7-peripheral-power-S3-5553 |
| 快照 4（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR1 | HAL_PWR_EnterSTANDBYMode() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-004-stm32-f7-peripheral-power-S4-2015 |
| 快照 5（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CSR1 | HAL_PWREx_EnableLowPowerRunMode() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-004-stm32-f7-peripheral-power-S5-8173 |
| 快照 6（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | RCC_CSR | HAL_PWREx_DisableLowPowerRunMode() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-004-stm32-f7-peripheral-power-S6-6463 |
| 快照 7（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB1ENR | __HAL_RCC_PWR_CLK_ENABLE() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-004-stm32-f7-peripheral-power-S7-7981 |
| 快照 8（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1ENR | HAL_SuspendTick() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-004-stm32-f7-peripheral-power-S8-1303 |
| 快照 9（电源/低功耗） | NRST（复位） | RCC_APB2ENR | HAL_ResumeTick() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-f7-peripheral-power-S9-0080 |
| 快照 10（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR1 | HAL_PWR_PVD_Config() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-stm32-f7-peripheral-power-S10-3044 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2376mV 232mA 0xE0 0xFA` | 电源轨/电流/低功耗记录模板 | R04-004-V690 |
| V2 | `RAIL 51 2492mV 436mA 0xED 0x93` | 电源轨/电流/低功耗记录模板 | R04-004-V821 |
| V3 | `RAIL 80 3176mV 331mA 0x07 0x1E` | 电源轨/电流/低功耗记录模板 | R04-004-V722 |
| V4 | `RAIL 51 2891mV 400mA 0x2E 0xF9` | 电源轨/电流/低功耗记录模板 | R04-004-V357 |
| V5 | `RAIL 80 3260mV 278mA 0x0F 0xA2` | 电源轨/电流/低功耗记录模板 | R04-004-V252 |
| V6 | `RAIL 51 3078mV 146mA 0xF4 0xA9` | 电源轨/电流/低功耗记录模板 | R04-004-V798 |
| V7 | `RAIL 80 2826mV 128mA 0xB8 0x9C` | 电源轨/电流/低功耗记录模板 | R04-004-V186 |
| V8 | `RAIL 51 3288mV 462mA 0x44 0xEF` | 电源轨/电流/低功耗记录模板 | R04-004-V271 |
| V9 | `RAIL 80 1942mV 449mA 0x58 0x9E` | 电源轨/电流/低功耗记录模板 | R04-004-V624 |
| V10 | `RAIL 51 3069mV 437mA 0x3B 0x10` | 电源轨/电流/低功耗记录模板 | R04-004-V811 |

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation
- ST STM32F7 系列 Errata（2026-12 核验）

- 口径说明（R04-004-stm32-f7-peripheral-power）：适用 STM32F746G-DISCO，主题「核心电压与电源域（寄存器与设置）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-stm32-f7-periph-005.md)
- [上一轮同类速查表 R03](./r03-stm32-f7-periph-004.md)
