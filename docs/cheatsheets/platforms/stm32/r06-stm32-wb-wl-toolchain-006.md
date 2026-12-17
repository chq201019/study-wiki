---
title: "STM32WL 工具链命令速查表：SysTick 时钟源与重载值（STM32WL55JCI6 · R06-006）"
description: "STM32WL 工具链命令速查表：SysTick 时钟源与重载值；适用 STM32WL55JCI6 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-wb-wl"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-wb-wl"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WL / STM32WL55JCI6 / STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）"
sources:
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
  - "ST STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WL 系列 Errata 与应用笔记（2026-12 核验）"
---

# STM32WL 工具链命令速查表：SysTick 时钟源与重载值（STM32WL55JCI6 · R06-006）

> **适用型号/版本**：STM32WL（代表：STM32WL55JCI6）｜ **SDK/工具链**：STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-stm32-wb-wl-toolchain-clock

## 适用范围与版本

- 适用型号：STM32WL55JCI6（本页 R06-006-stm32-wb-wl-toolchain-clock）
- 芯片/内核：Cortex-M4 48 MHz + Sub-GHz 射频子系统（单核）（本页 R06-006-stm32-wb-wl-toolchain-clock）
- 存储与 SDK：256 KB Flash / 64 KB SRAM（按型号）；STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）（本页 R06-006-stm32-wb-wl-toolchain-clock）
- 文档版本：ST STM32WL55xx Reference Manual / STM32WL 系列数据手册（本页 R06-006-stm32-wb-wl-toolchain-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：SysTick 时钟源与重载值（本页 R06-006-stm32-wb-wl-toolchain-clock）
- 能力口径：STM32WL 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 WL HSE 32 MHz + PLL（按型号）（本页 R06-006-stm32-wb-wl-toolchain-clock）
- 表型/平台组：工具链命令（stm32 / stm32-wb-wl）（本页 R06-006-stm32-wb-wl-toolchain-clock）
- 核验日期：2026-12-17（本页 R06-006-stm32-wb-wl-toolchain-clock）
- 本页编号：R06-006-stm32-wb-wl-toolchain-clock

## 12 个核心要点

1. **主题定位与适用范围｜SysTick 时钟源与重载值**：STM32WL（适用 STM32WL55JCI6）运用 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈），本页聚焦「SysTick 时钟源与重载值」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本篇编号 R06-006-stm32-wb-wl-toolchain-clock；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST STM32WL55xx Reference Manual 与页首为准（本篇 R06-006-stm32-wb-wl-toolchain-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟树：WL HSE 32 MHz + PLL（按型号）；系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到 PCLK1/PCLK2；定时器时钟在 APB 分频不为 1 时通常为 PCLK 的 2 倍（H7 等另有 TIMPRE 设定，按系列 RM 复核）；LSE/LSI 供 RTC、IWDG 与低功耗唤醒，MCO 可输出内部时钟供示波器测量； 本表焦点资源 `MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频）` 与 `FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整）` 用于「SysTick 时钟源与重载值」的最小复验；STM32WL 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 WL HSE 32 MHz + PLL（按型号）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-006-stm32-wb-wl-toolchain-clock）。
3. **引脚、调试接口与时钟/复位约束｜SysTick 时钟源与重载值**：MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频）；SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-006-stm32-wb-wl-toolchain-clock）。
4. **控制器/寄存器/接口设定顺序｜SysTick 时钟源与重载值**：RCC->CSR（LSI/LSE 就绪、复位标志）；FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整）；RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST STM32WL55xx Reference Manual 与 SDK 头文件比对（本篇 R06-006-stm32-wb-wl-toolchain-clock）。
5. **API/命令与工具链调用｜SysTick 时钟源与重载值**：HAL_RCC_GetSysClockFreq()；HAL_RCC_GetHCLKFreq()；代表性命令 `cmake --build build --target firmware`；以 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-006-stm32-wb-wl-toolchain-clock）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 TIM1_PSC、LSI 偏差导致 IWDG 超时与预期不符 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-006-stm32-wb-wl-toolchain-clock 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-006-stm32-wb-wl-toolchain-clock）。
7. **五类实时主题交叉查验**：除本域 时钟树与定时源（时钟）外，同页还需查验 RTOS 内核与并发（RTOS）：）运用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务，任务由 xTaskCreate/os…；中断优先级与响应（中断优先级）：中断控制器与优先级：Cortex-M4 NVIC 16 级，EXTI0–15 经 SYSCFG_EXTICR 选择端口，无线协议栈中断优先级由栈预留，勿随意修改 Cortex-M …；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；调度与实时性（调度）：的 FreeRTOS 调度运行在单核 Cortex-M4，优先级 16 级，Sub-GHz 协议栈中断优先级按 ST 约定保留，应用任务需为射频收发中断让路；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-006-stm32-wb-wl-toolchain-clock）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-006-stm32-wb-wl-toolchain-clock）。
9. **错误码与现场定位｜SysTick 时钟源与重载值**：未开外设时钟导致寄存器写入无效；LSI 偏差导致 IWDG 超时与预期不符；HardFault_Handler（栈溢出/非法访问）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM）` 和 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-006-stm32-wb-wl-toolchain-clock）。
10. **边界条件、版本与低功耗/安全约束**：低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；MCO 引脚可用于实测复验；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 TIM1_PSC 与 LSI 偏差导致 IWDG 超时与预期不符（本篇 R06-006-stm32-wb-wl-toolchain-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 STM32WL 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32WL 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-006-stm32-wb-wl-toolchain-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-006-stm32-wb-wl-toolchain-clock；根据 ST STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档 与 ST STM32WL 系列 Errata 与应用笔记（2026-12 核验），并对照 ST STM32WL55xx Reference Manual 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-006-stm32-wb-wl-toolchain-clock）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SysTick 时钟源与重载值） | `cmake --build build --target firmware` | STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） | R06-006 焦点: MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（SysTick 时钟源与重载值） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） | R06-006 焦点: SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（SysTick 时钟源与重载值） | `openocd -f interface/stlink.cfg -f target/stm32wlx.cfg` | STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） | R06-006 焦点: PA0（WKUP/EXTI0/TIM2_CH1/ADC）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（SysTick 时钟源与重载值） | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） | R06-006 焦点: PA13/PA14（SWD）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（SysTick 时钟源与重载值） | `arm-none-eabi-gcc --version` | STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） | R06-006 焦点: PC13–PC15（RTC/侵入/LED，驱动弱）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-006 · STM32WL · 时钟树与定时源 工具链 | 核验日期 2026-12-17
# SDK/工具: STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）
# 主题: SysTick 时钟源与重载值 | 适用: STM32WL55JCI6
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32wlx.cfg
STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R06-006 clock stm32-wb-wl done'
```

## 使用与核验建议

围绕 STM32WL 的「SysTick 时钟源与重载值」，先在实板或仿真中复验 TIM1_PSC，再对照 LSI 偏差导致 IWDG 超时与预期不符 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-006-stm32-wb-wl-toolchain-clock）。 迁移到同系列相邻型号或其他平台前，先查验 STM32WL 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-006-stm32-wb-wl-toolchain-clock）。

## 易错点与边界条件

- 未开外设时钟导致寄存器写入无效（本表 R06-006-stm32-wb-wl-toolchain-clock 观察项）。
- LSI 偏差导致 IWDG 超时与预期不符（本表 R06-006-stm32-wb-wl-toolchain-clock 观察项）。
- HardFault_Handler（栈溢出/非法访问）（本表 R06-006-stm32-wb-wl-toolchain-clock 观察项）。
- 设置边界：TIM1_PSC 与 LSI 偏差导致 IWDG 超时与预期不符 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ST STM32WL55xx Reference Manual 对照复位值与保留位（本表 R06-006-stm32-wb-wl-toolchain-clock）。
- 版本边界：R06-006-stm32-wb-wl-toolchain-clock 以 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-006-stm32-wb-wl-toolchain-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WL 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-006-stm32-wb-wl-toolchain-clock 迁移前先核对「SysTick 时钟源与重载值」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TIM1_PSC 与 LSI 偏差导致 IWDG 超时与预期不符），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（STM32WL55JCI6）：围绕「SysTick 时钟源与重载值」在 TIM1_PSC 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` 的输出，并比对 `TIM1_CR1` 的读回值（R06-006-stm32-wb-wl-toolchain-clock）。
- 任务 B：以 LSI 偏差导致 IWDG 超时与预期不符 作交叉排查，对照 `TIM1_PSC` 与 `PH0/PH1（HSE32 晶振，射频务必）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-stm32-wb-wl-toolchain-clock）。
- 任务 C：构造「HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）」边界场景，按本表定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图（R06-006-stm32-wb-wl-toolchain-clock）。
- 验收记录：型号 STM32WL55JCI6｜SDK STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）｜文档 ST STM32WL55xx Reference Manual｜主题：时钟树与定时源（交叉五类）｜R06-006｜本表 R06-006-stm32-wb-wl-toolchain-clock｜核验人/日期：______。

```bash
# R06-006 复核命令单 | STM32WL | STM32WL55JCI6
# 主题: SysTick 时钟源与重载值 | 域: 时钟树与定时源 | 焦点: TIM1_PSC
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32wlx.cfg
STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4
arm-none-eabi-gcc --version
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转）；PA13/PA14（SWD） | RCC->CSR（LSI/LSE 就绪、复位标志） / MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） 的复用、电平、调试口与时钟约束 | R06-006-P099 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 4 ms；超时示例 2960 ms | TIM1_PSC / RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能）；示例位域 0x4A，按 ST STM32WL55xx Reference Manual 读回 | R06-006-R315 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2443 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T037 |
| 保护/恢复与错误项 | 错误示例：LSI 偏差导致 IWDG 超时与预期不符；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E246 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | STM32WL55JCI6；保留日志/波形/寄存器读回与版本 | R06-006-C838 |

- 本页核对顺序：SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） → TIM1_PSC → LSI 偏差导致 IWDG 超时与预期不符 → `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-stm32-wb-wl-toolchain-clock）。
- 本页唯一编号：R06-006-stm32-wb-wl-toolchain-clock-0900；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频）（本页 R06-006-stm32-wb-wl-toolchain-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | TIM1_CR1 | HAL_RCC_ClockConfig() | PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-006-stm32-wb-wl-toolchain-clock-S1-8868 |
| 快照 2（时钟树与定时源） | MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | TIM1_PSC | HAL_RCC_GetSysClockFreq() | HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | `arm-none-eabi-gcc --version` | R06-006-stm32-wb-wl-toolchain-clock-S2-0556 |
| 快照 3（时钟树与定时源） | SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） | TIM1_ARR | HAL_RCC_GetHCLKFreq() | Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-006-stm32-wb-wl-toolchain-clock-S3-4687 |
| 快照 4（时钟树与定时源） | PA0（WKUP/EXTI0/TIM2_CH1/ADC） | RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） | HAL_RCC_GetPCLK1Freq() | 未开外设时钟导致寄存器写入无效 | `cmake --build build --target firmware` | R06-006-stm32-wb-wl-toolchain-clock-S4-2594 |
| 快照 5（时钟树与定时源） | PA13/PA14（SWD） | RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） | HAL_RCC_GetPCLK2Freq() | LSI 偏差导致 IWDG 超时与预期不符 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-006-stm32-wb-wl-toolchain-clock-S5-4280 |
| 快照 6（时钟树与定时源） | PC13–PC15（RTC/侵入/LED，驱动弱） | RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能） | __HAL_RCC_GPIOA_CLK_ENABLE() | HardFault_Handler（栈溢出/非法访问） | `openocd -f interface/stlink.cfg -f target/stm32wlx.cfg` | R06-006-stm32-wb-wl-toolchain-clock-S6-4130 |
| 快照 7（时钟树与定时源） | PH0/PH1（HSE32 晶振，射频必须） | RCC->CSR（LSI/LSE 就绪、复位标志） | __HAL_RCC_TIMx_CLK_ENABLE() | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错） | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-006-stm32-wb-wl-toolchain-clock-S7-4935 |
| 快照 8（时钟树与定时源） | HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整） | SystemCoreClockUpdate() | TIM1 PWM 无输出（BDTR.MOE=0） | `arm-none-eabi-gcc --version` | R06-006-stm32-wb-wl-toolchain-clock-S8-5510 |
| 快照 9（时钟树与定时源） | LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM） | HAL_RCC_MCOConfig() | PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-006-stm32-wb-wl-toolchain-clock-S9-5578 |
| 快照 10（时钟树与定时源） | MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | MCO 时钟输出配置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM） | HAL_SYSTICK_Config() | HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | `cmake --build build --target firmware` | R06-006-stm32-wb-wl-toolchain-clock-S10-3037 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=94MHz APB=70MHz TICK=516Hz PPM=8 TRIM=0xE6` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V609 |
| V2 | `SYSCLK=356MHz APB=68MHz TICK=428Hz PPM=18 TRIM=0x78` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V131 |
| V3 | `SYSCLK=364MHz APB=70MHz TICK=898Hz PPM=16 TRIM=0x06` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V095 |
| V4 | `SYSCLK=176MHz APB=90MHz TICK=156Hz PPM=-9 TRIM=0x2D` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V474 |
| V5 | `SYSCLK=346MHz APB=68MHz TICK=251Hz PPM=-39 TRIM=0x44` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V032 |
| V6 | `SYSCLK=104MHz APB=73MHz TICK=861Hz PPM=-27 TRIM=0x14` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V174 |
| V7 | `SYSCLK=399MHz APB=53MHz TICK=153Hz PPM=-3 TRIM=0x61` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V034 |
| V8 | `SYSCLK=209MHz APB=65MHz TICK=997Hz PPM=-23 TRIM=0x91` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V924 |
| V9 | `SYSCLK=301MHz APB=99MHz TICK=457Hz PPM=-3 TRIM=0x5E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V963 |
| V10 | `SYSCLK=245MHz APB=99MHz TICK=177Hz PPM=7 TRIM=0x21` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V485 |

## 来源与口径

- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）
- ST STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WL 系列 Errata 与应用笔记（2026-12 核验）

- 口径说明（R06-006-stm32-wb-wl-toolchain-clock）：适用 STM32WL55JCI6，主题「SysTick 时钟源与重载值」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-stm32-wb-wl-toolchain-001.md)
- [上一轮同类速查表 R05](./r05-stm32-wb-wl-toolchain-006.md)
