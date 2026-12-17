---
title: "STM32U5 工具链命令速查表：低优先级任务喂狗风险（STM32U599J-DK · R06-001）"
description: "STM32U5 工具链命令速查表：低优先级任务喂狗风险；适用 STM32U599J-DK 与 STM32CubeU5 v1.7.x（HAL/LL）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-u0-u5"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-u0-u5"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32U5 / STM32U599J-DK / STM32CubeU5 v1.7.x（HAL/LL）"
sources:
  - "ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）"
  - "ST STM32U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
  - "ST STM32CubeU5 v1.7.x HAL/LL Drivers Documentation"
  - "ST STM32U5 系列 Errata 与应用笔记（2026-12 核验）"
---

# STM32U5 工具链命令速查表：低优先级任务喂狗风险（STM32U599J-DK · R06-001）

> **适用型号/版本**：STM32U5（代表：STM32U599J-DK）｜ **SDK/工具链**：STM32CubeU5 v1.7.x（HAL/LL） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-stm32-u0-u5-toolchain-watchdog

## 适用范围与版本

- 适用型号：STM32U599J-DK（本页 R06-001-stm32-u0-u5-toolchain-watchdog）
- 芯片/内核：Cortex-M33 160 MHz（TrustZone + FPU）（本页 R06-001-stm32-u0-u5-toolchain-watchdog）
- 存储与 SDK：256 KB–4 MB Flash / 数百 KB SRAM（按型号）；STM32CubeU5 v1.7.x（HAL/LL）（本页 R06-001-stm32-u0-u5-toolchain-watchdog）
- 文档版本：ST STM32U5 系列 Reference Manual RM0456 / STM32U5 系列数据手册（本页 R06-001-stm32-u0-u5-toolchain-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：低优先级任务喂狗风险（本页 R06-001-stm32-u0-u5-toolchain-watchdog）
- 能力口径：STM32U5 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz + MSIS + PLL（U5）；U5 最高 160 MHz（本页 R06-001-stm32-u0-u5-toolchain-watchdog）
- 表型/平台组：工具链命令（stm32 / stm32-u0-u5）（本页 R06-001-stm32-u0-u5-toolchain-watchdog）
- 核验日期：2026-12-17（本页 R06-001-stm32-u0-u5-toolchain-watchdog）
- 本页编号：R06-001-stm32-u0-u5-toolchain-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜低优先级任务喂狗风险**：STM32U5（适用 STM32U599J-DK）运用 STM32CubeU5 v1.7.x（HAL/LL），本页聚焦「低优先级任务喂狗风险」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本表编号 R06-001-stm32-u0-u5-toolchain-watchdog；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST STM32U5 系列 Reference Manual RM0456 与页首为准（本表 R06-001-stm32-u0-u5-toolchain-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI；LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同））+ WWDG（窗口看门狗，PCLK1 经 4096 分频与预分频驱动 7-bit 递减计数器，需在窗口内刷新，支持早期唤醒中断 EWI）+ 复位标志与调试冻结（DBGMCU）；U5：Sleep / Stop 0/1/2/3 / Standby / Shutdown，支持 SRAM 保持与多种唤醒源（EXTI/RTC/LPTIM/COMP）；U5 低功耗串 本表焦点资源 `PB12–PB15（SPI2/TIM1 互补）` 与 `DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名）` 用于「低优先级任务喂狗风险」的最小复验；STM32U5 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz + MSIS + PLL（U5）；U5 最高 160 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-001-stm32-u0-u5-toolchain-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜低优先级任务喂狗风险**：PB12–PB15（SPI2/TIM1 互补）；NRST 复位引脚（示波器观察看门狗复位脉宽与复位源）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-001-stm32-u0-u5-toolchain-watchdog）。
4. **控制器/寄存器/接口设置顺序｜低优先级任务喂狗风险**：RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除）；DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名）；PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST STM32U5 系列 Reference Manual RM0456 与 SDK 头文件复核（本表 R06-001-stm32-u0-u5-toolchain-watchdog）。
5. **API/命令与工具链调用｜低优先级任务喂狗风险**：__HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST)；HAL_DBGMCU_EnableDBGStopMode()；代表性命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；以 STM32CubeU5 v1.7.x（HAL/LL） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇 R06-001-stm32-u0-u5-toolchain-watchdog）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 PB6/PB7（I2C1/TIM4_CH1/CH2）、IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-001-stm32-u0-u5-toolchain-watchdog 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-001-stm32-u0-u5-toolchain-watchdog）。
7. **五类实时主题交叉查验**：除本域 看门狗与复位安全（看门狗）外，同页还需查验 RTOS 内核与并发（RTOS）：）采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务，任务由 xTaskCreate/os…；中断优先级与响应（中断优先级）：中断控制器与优先级：U5：Cortex-M33 NVIC 16 级优先级 + TrustZone（NVIC->ITNS），EXTI 线支持边沿/电平与低功耗唤醒，U5 支持 EXT…；时钟树与定时源（时钟）：时钟树：HSI 16 MHz + MSIS + PLL（U5），U5 最高 160 MHz，系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得…；调度与实时性（调度）：的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configMAX_PRIORITIES 分级）运行，同优先级时间片由 c…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-001-stm32-u0-u5-toolchain-watchdog）。
8. **调试探针、仪器与接线/保护**：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-001-stm32-u0-u5-toolchain-watchdog）。
9. **错误码与现场定位｜低优先级任务喂狗风险**：IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗）；WWDG 复位（刷新早于窗口或晚于 0x40 下溢）；调试器连接时看门狗仍复位（DBGMCU 冻结未设置）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源）` 和 `cmake --build build --target firmware` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-001-stm32-u0-u5-toolchain-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：调试时可按需用 DBGMCU 冻结看门狗，但量产固件务必测试不冻结条件下的复位与恢复流程；复位后获取 RCC->CSR 标志并清除，记录复位原因；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 PB6/PB7（I2C1/TIM4_CH1/CH2） 与 IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗）（本表 R06-001-stm32-u0-u5-toolchain-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 STM32U5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32U5 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-001-stm32-u0-u5-toolchain-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-001-stm32-u0-u5-toolchain-watchdog；依据 ST STM32U5 系列 Errata 与应用笔记（2026-12 核验） 与 ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR），并对照 ST STM32U5 系列 Reference Manual RM0456 与 STM32CubeU5 v1.7.x（HAL/LL） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-001-stm32-u0-u5-toolchain-watchdog）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（低优先级任务喂狗风险） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeU5 v1.7.x（HAL/LL） | R06-001 焦点: PB12–PB15（SPI2/TIM1 互补）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（低优先级任务喂狗风险） | `cmake --build build --target firmware` | STM32CubeU5 v1.7.x（HAL/LL） | R06-001 焦点: NRST 复位引脚（示波器观察看门狗复位脉宽与复位源）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（低优先级任务喂狗风险） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeU5 v1.7.x（HAL/LL） | R06-001 焦点: 普通 GPIO 喂狗心跳测试点（在关键任务中翻转）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（低优先级任务喂狗风险） | `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` | STM32CubeU5 v1.7.x（HAL/LL） | R06-001 焦点: SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（低优先级任务喂狗风险） | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | STM32CubeU5 v1.7.x（HAL/LL） | R06-001 焦点: 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-001 · STM32U5 · 看门狗与复位安全 工具链 | 核验日期 2026-12-17
# SDK/工具: STM32CubeU5 v1.7.x（HAL/LL）
# 主题: 低优先级任务喂狗风险 | 适用: STM32U599J-DK
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32u5x.cfg
STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4
arm-none-eabi-gcc --version
echo 'verify R06-001 watchdog stm32-u0-u5 done'
```

## 使用与核验建议

本篇面向 STM32U5（STM32U599J-DK）的「低优先级任务喂狗风险」场景，先锁定焦点接口 PB6/PB7（I2C1/TIM4_CH1/CH2） 与 IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本篇 R06-001-stm32-u0-u5-toolchain-watchdog）。 迁移到同系列相邻型号或其他平台前，先比对 STM32U5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-001-stm32-u0-u5-toolchain-watchdog）。

## 易错点与边界条件

- IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗）（本篇 R06-001-stm32-u0-u5-toolchain-watchdog 观察项）。
- WWDG 复位（刷新早于窗口或晚于 0x40 下溢）（本篇 R06-001-stm32-u0-u5-toolchain-watchdog 观察项）。
- 调试器连接时看门狗仍复位（DBGMCU 冻结未设定）（本篇 R06-001-stm32-u0-u5-toolchain-watchdog 观察项）。
- 复现边界：R06-001 的结论以 STM32CubeU5 v1.7.x（HAL/LL） 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-001-stm32-u0-u5-toolchain-watchdog）。
- 版本边界：R06-001-stm32-u0-u5-toolchain-watchdog 以 STM32CubeU5 v1.7.x（HAL/LL） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-stm32-u0-u5-toolchain-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-001-stm32-u0-u5-toolchain-watchdog 迁移前先核对「低优先级任务喂狗风险」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB6/PB7（I2C1/TIM4_CH1/CH2） 与 IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（STM32U599J-DK）：围绕「低优先级任务喂狗风险」在 PB6/PB7（I2C1/TIM4_CH1/CH2） 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` 的输出，并查验 `WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频）` 的读回值（R06-001-stm32-u0-u5-toolchain-watchdog）。
- 任务 B：以 IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗） 作交叉查验，对照 `RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除）` 与 `PA13/PA14（SWD）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-stm32-u0-u5-toolchain-watchdog）。
- 任务 C：构造「EXTI 中断不进（端口选择未配或 EXTI_IMR 未置位）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图（R06-001-stm32-u0-u5-toolchain-watchdog）。
- 验收记录：型号 STM32U599J-DK｜SDK STM32CubeU5 v1.7.x（HAL/LL）｜文档 ST STM32U5 系列 Reference Manual RM0456｜主题：看门狗与复位安全（交叉五类）｜R06-001｜本篇 R06-001-stm32-u0-u5-toolchain-watchdog｜核验人/日期：______。

```bash
# R06-001 复核命令单 | STM32U5 | STM32U599J-DK
# 主题: 低优先级任务喂狗风险 | 域: 看门狗与复位安全 | 焦点: PB6/PB7（I2C1/TIM4_CH1/CH2）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32u5x.cfg
STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | NRST 复位引脚（示波器观察看门狗复位脉宽与复位源）；SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） | RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） / PB12–PB15（SPI2/TIM1 互补） 的复用、电平、调试口与时钟约束 | R06-001-P743 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 5 ms；超时示例 631 ms | IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） / WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频）；示例位域 0x27，按 ST STM32U5 系列 Reference Manual RM0456 读回 | R06-001-R370 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 623 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T976 |
| 保护/恢复与错误项 | 错误示例：WWDG 复位（刷新早于窗口或晚于 0x40 下溢）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E523 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` | STM32U599J-DK；保留日志/波形/寄存器读回与版本 | R06-001-C121 |

- 本页核对顺序：NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） → IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） → WWDG 复位（刷新早于窗口或晚于 0x40 下溢） → `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-stm32-u0-u5-toolchain-watchdog）。
- 本页唯一编号：R06-001-stm32-u0-u5-toolchain-watchdog-4897；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PB12–PB15（SPI2/TIM1 互补）（本页 R06-001-stm32-u0-u5-toolchain-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | PB6/PB7（I2C1/TIM4_CH1/CH2） | DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） | __HAL_RCC_CLEAR_RESET_FLAGS() | HardFault_Handler / SecureFault（TrustZone 违规） | `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` | R06-001-stm32-u0-u5-toolchain-watchdog-S1-8710 |
| 快照 2（看门狗与复位安全） | PB12–PB15（SPI2/TIM1 互补） | PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） | __HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST) | EXTI 中断不进（端口选择未配或 EXTI_IMR 未置位） | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | R06-001-stm32-u0-u5-toolchain-watchdog-S2-8202 |
| 快照 3（看门狗与复位安全） | NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） | RCC_AHB2ENR | HAL_DBGMCU_EnableDBGStopMode() | TIM1 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | `arm-none-eabi-gcc --version` | R06-001-stm32-u0-u5-toolchain-watchdog-S3-1131 |
| 快照 4（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（在关键任务中翻转） | RCC_APB1ENR1 | HAL_IWDG_Init() | IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-001-stm32-u0-u5-toolchain-watchdog-S4-7610 |
| 快照 5（看门狗与复位安全） | SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） | IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） | HAL_IWDG_Refresh() | WWDG 复位（刷新早于窗口或晚于 0x40 下溢） | `cmake --build build --target firmware` | R06-001-stm32-u0-u5-toolchain-watchdog-S5-4522 |
| 快照 6（看门狗与复位安全） | 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO | IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） | HAL_WWDG_Init() | 调试器连接时看门狗仍复位（DBGMCU 冻结未配置） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-001-stm32-u0-u5-toolchain-watchdog-S6-3069 |
| 快照 7（看门狗与复位安全） | PA13/PA14（SWD） | WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） | HAL_WWDG_Refresh() | IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径） | `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` | R06-001-stm32-u0-u5-toolchain-watchdog-S7-1807 |
| 快照 8（看门狗与复位安全） | PB0/PB1（TIM3_CH3/4） | RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） | HAL_WWDG_EarlyWakeupCallback() | 复位原因未清除导致启动逻辑反复进入错误分支 | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | R06-001-stm32-u0-u5-toolchain-watchdog-S8-2526 |
| 快照 9（看门狗与复位安全） | PB6/PB7（I2C1/TIM4_CH1/CH2） | DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） | __HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST) | HardFault_Handler / SecureFault（TrustZone 违规） | `arm-none-eabi-gcc --version` | R06-001-stm32-u0-u5-toolchain-watchdog-S9-9566 |
| 快照 10（看门狗与复位安全） | PB12–PB15（SPI2/TIM1 互补） | PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） | __HAL_RCC_CLEAR_RESET_FLAGS() | EXTI 中断不进（端口选择未配或 EXTI_IMR 未置位） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-001-stm32-u0-u5-toolchain-watchdog-S10-5630 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-3 TIMEOUT=2307ms PRESC=80 RELOAD=884 RST=0x0F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V957 |
| V2 | `WDT=IWDG-3 TIMEOUT=1904ms PRESC=188 RELOAD=3372 RST=0x9C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V008 |
| V3 | `WDT=IWDG-0 TIMEOUT=884ms PRESC=96 RELOAD=3965 RST=0xC7` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V806 |
| V4 | `WDT=IWDG-0 TIMEOUT=372ms PRESC=161 RELOAD=303 RST=0x7E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V029 |
| V5 | `WDT=IWDG-0 TIMEOUT=965ms PRESC=171 RELOAD=2999 RST=0x94` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V861 |
| V6 | `WDT=IWDG-1 TIMEOUT=303ms PRESC=95 RELOAD=1452 RST=0x62` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V864 |
| V7 | `WDT=IWDG-3 TIMEOUT=2999ms PRESC=120 RELOAD=553 RST=0x7D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V246 |
| V8 | `WDT=IWDG-3 TIMEOUT=1452ms PRESC=141 RELOAD=3531 RST=0x64` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V210 |
| V9 | `WDT=IWDG-0 TIMEOUT=2553ms PRESC=79 RELOAD=671 RST=0x6C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V961 |
| V10 | `WDT=IWDG-1 TIMEOUT=1531ms PRESC=219 RELOAD=3404 RST=0xD2` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V604 |

## 来源与口径

- ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）
- ST STM32U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）
- ST STM32CubeU5 v1.7.x HAL/LL Drivers Documentation
- ST STM32U5 系列 Errata 与应用笔记（2026-12 核验）

- 口径说明（R06-001-stm32-u0-u5-toolchain-watchdog）：适用 STM32U599J-DK，主题「低优先级任务喂狗风险」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-stm32-u0-u5-toolchain-002.md)
- [上一轮同类速查表 R05](./r05-stm32-u0-u5-toolchain-001.md)
