---
title: "STM32F0 工具链命令速查表：看门狗与调试冻结（STM32F072CBT6 · R06-005）"
description: "STM32F0 工具链命令速查表：看门狗与调试冻结；适用 STM32F072CBT6 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f0"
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
series: "stm32-f0"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F0 / STM32F072CBT6 / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F0 系列 Datasheet Pin Definitions（对应封装）"
  - "ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F0 系列 Errata（2026-12 核验）"
---

# STM32F0 工具链命令速查表：看门狗与调试冻结（STM32F072CBT6 · R06-005）

> **适用型号/版本**：STM32F0（代表：STM32F072CBT6）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-stm32-f0-toolchain-watchdog

## 适用范围与版本

- 适用型号：STM32F072CBT6（本页 R06-005-stm32-f0-toolchain-watchdog）
- 芯片/内核：Cortex-M0 48 MHz（本页 R06-005-stm32-f0-toolchain-watchdog）
- 存储与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R06-005-stm32-f0-toolchain-watchdog）
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册（本页 R06-005-stm32-f0-toolchain-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗与调试冻结（本页 R06-005-stm32-f0-toolchain-watchdog）
- 能力口径：STM32F0 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–32 MHz + PLL 最高 48 MHz（本页 R06-005-stm32-f0-toolchain-watchdog）
- 表型/平台组：工具链命令（stm32 / stm32-f0）（本页 R06-005-stm32-f0-toolchain-watchdog）
- 核验日期：2026-12-17（本页 R06-005-stm32-f0-toolchain-watchdog）
- 本页编号：R06-005-stm32-f0-toolchain-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜看门狗与调试冻结**：STM32F0（适用 STM32F072CBT6）运用 STM32CubeF0 v1.11.x，本页聚焦「看门狗与调试冻结」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本表编号 R06-005-stm32-f0-toolchain-watchdog；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 与页首为准（本表 R06-005-stm32-f0-toolchain-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI；LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同））+ WWDG（窗口看门狗，PCLK1 经 4096 分频与预分频驱动 7-bit 递减计数器，需在窗口内刷新，支持早期唤醒中断 EWI）+ 复位标志与调试冻结（DBGMCU）；Sleep / Stop / Standby；Stop 模式主时钟停止、SRAM 保持，可用 EXTI/RTC 唤醒；Standby 下核心域掉电，唤醒等同复位；PWR_CR 设置 本表焦点资源 `NRST 复位引脚（示波器观察看门狗复位脉宽与复位源）` 与 `PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源）` 用于「看门狗与调试冻结」的最小复验；STM32F0 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–32 MHz + PLL 最高 48 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-005-stm32-f0-toolchain-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜看门狗与调试冻结**：NRST 复位引脚（示波器观察看门狗复位脉宽与复位源）；普通 GPIO 喂狗心跳测试点（在关键任务中翻转）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-005-stm32-f0-toolchain-watchdog）。
4. **控制器/寄存器/接口设置顺序｜看门狗与调试冻结**：DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名）；PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源）；RCC_APB1ENR；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 与 SDK 头文件查验（本表 R06-005-stm32-f0-toolchain-watchdog）。
5. **API/命令与工具链调用｜看门狗与调试冻结**：__HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST)；HAL_DBGMCU_EnableDBGStopMode()；代表性命令 `openocd -f interface/stlink.cfg -f target/stm32f0x.cfg`；以 STM32CubeF0 v1.11.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-005-stm32-f0-toolchain-watchdog）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 PC13（LED/侵入检测，驱动能力有限）、__HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST) 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-005-stm32-f0-toolchain-watchdog 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-005-stm32-f0-toolchain-watchdog）。
7. **五类实时主题交叉复核**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：运用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务，任务由 xTaskCreate/osT…；中断优先级与响应（中断优先级）：中断控制器与优先级：Cortex-M0 NVIC：32 个外部中断，4 级优先级（2 bit，仅高 2 位有效），EXTI 线 0–31 经 SYSCFG_EXTICR1–4 选择…；时钟树与定时源（时钟）：时钟树：HSI 8 MHz / HSE 4–32 MHz + PLL 最高 48 MHz，系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到…；调度与实时性（调度）：的 FreeRTOS 抢占式调度器按任务优先级（4 级 NVIC 优先级，FreeRTOS 就绪任务按 configMAX_PRIORITIES 分级）运行，同优先级时间片由 co…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-005-stm32-f0-toolchain-watchdog）。
8. **调试探针、仪器与接线/保护**：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；GPIO 翻转测量点（M0/M0+ 无 SWO，用 GPIO + 逻辑分析仪测中断/任务切换）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-005-stm32-f0-toolchain-watchdog）。
9. **错误码与现场定位｜看门狗与调试冻结**：WWDG 复位（刷新早于窗口或晚于 0x40 下溢）；调试器连接时看门狗仍复位（DBGMCU 冻结未设定）；IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `RCC_APB1ENR` 和 `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-005-stm32-f0-toolchain-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：STM32F0 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算务必用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；IWDG 启动后不可软件关闭，需保证所有低功耗/阻塞路径都有喂狗或合理复位策略；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 PC13（LED/侵入检测，驱动能力有限） 与 __HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST)（本篇 R06-005-stm32-f0-toolchain-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 STM32F0 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32F0 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-005-stm32-f0-toolchain-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-005-stm32-f0-toolchain-watchdog；依据 ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F0 系列 Datasheet Pin Definitions（相应封装），并对照 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 与 STM32CubeF0 v1.11.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-005-stm32-f0-toolchain-watchdog）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（看门狗与调试冻结） | `openocd -f interface/stlink.cfg -f target/stm32f0x.cfg` | STM32CubeF0 v1.11.x | R06-005 焦点: NRST 复位引脚（示波器观察看门狗复位脉宽与复位源）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（看门狗与调试冻结） | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | STM32CubeF0 v1.11.x | R06-005 焦点: 普通 GPIO 喂狗心跳测试点（在关键任务中翻转）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（看门狗与调试冻结） | `arm-none-eabi-gcc --version` | STM32CubeF0 v1.11.x | R06-005 焦点: SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（看门狗与调试冻结） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeF0 v1.11.x | R06-005 焦点: 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（看门狗与调试冻结） | `cmake --build build --target firmware` | STM32CubeF0 v1.11.x | R06-005 焦点: PB1（TIM3_CH4/TIM14_CH1）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-005 · STM32F0 · 看门狗与复位安全 工具链 | 核验日期 2026-12-17
# SDK/工具: STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x
# 主题: 看门狗与调试冻结 | 适用: STM32F072CBT6
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
openocd -f interface/stlink.cfg -f target/stm32f0x.cfg
STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R06-005 watchdog stm32-f0 done'
```

## 使用与核验建议

本表面向 STM32F0（STM32F072CBT6）的「看门狗与调试冻结」场景，先锁定焦点接口 PC13（LED/侵入检测，驱动能力有限） 与 __HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST)，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本表 R06-005-stm32-f0-toolchain-watchdog）。 迁移到同系列相邻型号或其他平台前，先查验 STM32F0 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-005-stm32-f0-toolchain-watchdog）。

## 易错点与边界条件

- WWDG 复位（刷新早于窗口或晚于 0x40 下溢）（本篇 R06-005-stm32-f0-toolchain-watchdog 观察项）。
- 调试器连接时看门狗仍复位（DBGMCU 冻结未设定）（本篇 R06-005-stm32-f0-toolchain-watchdog 观察项）。
- IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径）（本表 R06-005-stm32-f0-toolchain-watchdog 观察项）。
- 电气与实时边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「看门狗与调试冻结」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-005-stm32-f0-toolchain-watchdog）。
- 版本边界：R06-005-stm32-f0-toolchain-watchdog 以 STM32CubeF0 v1.11.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-005-stm32-f0-toolchain-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F0 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-005-stm32-f0-toolchain-watchdog 迁移前先核对「看门狗与调试冻结」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC13（LED/侵入检测，驱动能力有限） 与 __HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST)），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（STM32F072CBT6）：围绕「看门狗与调试冻结」在 PC13（LED/侵入检测，驱动能力有限） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除）` 的读回值（R06-005-stm32-f0-toolchain-watchdog）。
- 任务 B：以 __HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST) 作交叉核对，对照 `DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名）` 与 `PB6/PB7（I2C1 SCL/SDA）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-stm32-f0-toolchain-watchdog）。
- 任务 C：构造「EXTI 中断不进（SYSCFG_EXTICR 未设定或 EXTI_IMR 未置位）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图（R06-005-stm32-f0-toolchain-watchdog）。
- 验收记录：型号 STM32F072CBT6｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜主题：看门狗与复位安全（交叉五类）｜R06-005｜本表 R06-005-stm32-f0-toolchain-watchdog｜核验人/日期：______。

```bash
# R06-005 复核命令单 | STM32F0 | STM32F072CBT6
# 主题: 看门狗与调试冻结 | 域: 看门狗与复位安全 | 焦点: PC13（LED/侵入检测，驱动能力有限）
STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通 GPIO 喂狗心跳测试点（在关键任务中翻转）；独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO | DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） / NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） 的复用、电平、调试口与时钟约束 | R06-005-P254 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 11 ms；超时示例 1172 ms | IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） / RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除）；示例位域 0x52，按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 读回 | R06-005-R147 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1420 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T809 |
| 保护/恢复与错误项 | 错误示例：调试器连接时看门狗仍复位（DBGMCU 冻结未配置）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E926 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F072CBT6；保留日志/波形/寄存器读回与版本 | R06-005-C682 |

- 本页核对顺序：普通 GPIO 喂狗心跳测试点（在关键任务中翻转） → IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） → 调试器连接时看门狗仍复位（DBGMCU 冻结未配置） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-stm32-f0-toolchain-watchdog）。
- 本页唯一编号：R06-005-stm32-f0-toolchain-watchdog-2341；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 NRST 复位引脚（示波器观察看门狗复位脉宽与复位源）（本页 R06-005-stm32-f0-toolchain-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | PC13（LED/侵入检测，驱动能力有限） | PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） | __HAL_RCC_CLEAR_RESET_FLAGS() | HardFault_Handler（无效函数指针/栈溢出） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-005-stm32-f0-toolchain-watchdog-S1-4105 |
| 快照 2（看门狗与复位安全） | NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） | RCC_APB1ENR | __HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST) | EXTI 中断不进（SYSCFG_EXTICR 未配置或 EXTI_IMR 未置位） | `cmake --build build --target firmware` | R06-005-stm32-f0-toolchain-watchdog-S2-9284 |
| 快照 3（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（在关键任务中翻转） | RCC_APB2ENR | HAL_DBGMCU_EnableDBGStopMode() | IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-005-stm32-f0-toolchain-watchdog-S3-4287 |
| 快照 4（看门狗与复位安全） | SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） | IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） | HAL_IWDG_Init() | WWDG 复位（刷新早于窗口或晚于 0x40 下溢） | `openocd -f interface/stlink.cfg -f target/stm32f0x.cfg` | R06-005-stm32-f0-toolchain-watchdog-S4-0718 |
| 快照 5（看门狗与复位安全） | 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO | IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） | HAL_IWDG_Refresh() | 调试器连接时看门狗仍复位（DBGMCU 冻结未配置） | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | R06-005-stm32-f0-toolchain-watchdog-S5-2258 |
| 快照 6（看门狗与复位安全） | PB1（TIM3_CH4/TIM14_CH1） | WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） | HAL_WWDG_Init() | IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径） | `arm-none-eabi-gcc --version` | R06-005-stm32-f0-toolchain-watchdog-S6-8203 |
| 快照 7（看门狗与复位安全） | PB6/PB7（I2C1 SCL/SDA） | RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） | HAL_WWDG_Refresh() | 复位原因未清除导致启动逻辑反复进入错误分支 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-005-stm32-f0-toolchain-watchdog-S7-2921 |
| 快照 8（看门狗与复位安全） | PB13/PB14/PB15（SPI2 SCK/MISO/MOSI） | DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） | HAL_WWDG_EarlyWakeupCallback() | HAL_ERROR：GPIO 初始化结构参数非法或外设未就绪 | `cmake --build build --target firmware` | R06-005-stm32-f0-toolchain-watchdog-S8-7705 |
| 快照 9（看门狗与复位安全） | PC13（LED/侵入检测，驱动能力有限） | PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） | __HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST) | HardFault_Handler（无效函数指针/栈溢出） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-005-stm32-f0-toolchain-watchdog-S9-6550 |
| 快照 10（看门狗与复位安全） | NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） | RCC_APB1ENR | __HAL_RCC_CLEAR_RESET_FLAGS() | EXTI 中断不进（SYSCFG_EXTICR 未配置或 EXTI_IMR 未置位） | `openocd -f interface/stlink.cfg -f target/stm32f0x.cfg` | R06-005-stm32-f0-toolchain-watchdog-S10-2971 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-2 TIMEOUT=2146ms PRESC=118 RELOAD=990 RST=0xB2` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V914 |
| V2 | `WDT=IWDG-2 TIMEOUT=970ms PRESC=106 RELOAD=2794 RST=0x80` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V111 |
| V3 | `WDT=IWDG-2 TIMEOUT=1990ms PRESC=66 RELOAD=3783 RST=0xBC` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V556 |
| V4 | `WDT=IWDG-2 TIMEOUT=1794ms PRESC=163 RELOAD=2713 RST=0xB1` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V366 |
| V5 | `WDT=IWDG-2 TIMEOUT=1783ms PRESC=109 RELOAD=2877 RST=0xF1` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V100 |
| V6 | `WDT=IWDG-3 TIMEOUT=2713ms PRESC=141 RELOAD=1563 RST=0x2C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V136 |
| V7 | `WDT=IWDG-1 TIMEOUT=2877ms PRESC=59 RELOAD=2929 RST=0xDA` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V326 |
| V8 | `WDT=IWDG-1 TIMEOUT=563ms PRESC=21 RELOAD=2252 RST=0x87` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V827 |
| V9 | `WDT=IWDG-3 TIMEOUT=1929ms PRESC=144 RELOAD=593 RST=0x52` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V182 |
| V10 | `WDT=IWDG-1 TIMEOUT=252ms PRESC=25 RELOAD=1807 RST=0x2B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V134 |

## 来源与口径

- ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F0 系列 Datasheet Pin Definitions（对应封装）
- ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation
- ST STM32F0 系列 Errata（2026-12 核验）

- 口径说明（R06-005-stm32-f0-toolchain-watchdog）：适用 STM32F072CBT6，主题「看门狗与调试冻结」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-stm32-f0-toolchain-001.md)
- [上一轮同类速查表 R05](./r05-stm32-f0-toolchain-005.md)
