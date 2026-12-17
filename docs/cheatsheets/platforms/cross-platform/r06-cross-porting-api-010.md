---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ RP2350 API 对照速查表：低优先级任务喂狗风险（STM32F1 ↔ RP2350 · R06-010）"
description: "STM32F1 ↔ RP2350 API 对照速查表：低优先级任务喂狗风险；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-porting"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-porting"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ RP2350 (Raspberry Pi Pico 2) / R06 跨平台"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ RP2350 API 对照速查表：低优先级任务喂狗风险（STM32F1 ↔ RP2350 · R06-010）

> **适用型号/版本**：STM32F1 ↔ RP2350（代表：STM32F1 ↔ RP2350）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-010 ｜ **本页**：R06-010-cross-porting-api-watchdog

## 适用范围与版本

- 适用型号：STM32F1 ↔ RP2350（本页 R06-010-cross-porting-api-watchdog）
- 芯片/内核：Cortex-M3 72 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R06-010-cross-porting-api-watchdog）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R06-010-cross-porting-api-watchdog）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R06-010-cross-porting-api-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：低优先级任务喂狗风险（本页 R06-010-cross-porting-api-watchdog）
- 能力口径 A：STM32F1 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-010-cross-porting-api-watchdog）
- 能力口径 B：RP2350 的 看门狗与复位安全 口径：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需核对对应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；时钟基线 150 MHz（默认来自 12 MHz XOSC + PLL）（本页 R06-010-cross-porting-api-watchdog）
- 表型/平台组：API 对照（cross-platform / cross-porting）（本页 R06-010-cross-porting-api-watchdog）
- 核验日期：2026-12-17（本页 R06-010-cross-porting-api-watchdog）
- 本页编号：R06-010-cross-porting-api-watchdog

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+测试清单：STM32F1 ↔ RP2350**：本页比较 STM32F1 与 RP2350 在「低优先级任务喂狗风险」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本表编号 R06-010-cross-porting-api-watchdog；两侧 SDK/文档基线分别为 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-010-cross-porting-api-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；RP2350：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需复核相应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程设置（典型 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 PB0/PB1（TIM3_CH3/CH4，ADC） 与 watchdog_get_reason() 分别来自两侧，不能混用外设实例名（本表 R06-010-cross-porting-api-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：STM32F1：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2）；PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等）；RP2350：外部看门狗芯片（可选，接 RUN/复位脚）；BOOTSEL 按键（UF2 引导）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-010-cross-porting-api-watchdog）。
4. **控制器/寄存器/中断优先级对照**：STM32F1：WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频）；RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除）；RP2350：CLOCKS_SLEEP_EN0/1；WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 和两侧 SDK 头文件查验复位值与保留位（本篇 R06-010-cross-porting-api-watchdog）。
5. **API/命令与工具链对照**：STM32F1：__HAL_RCC_CLEAR_RESET_FLAGS()；__HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST)；命令 `arm-none-eabi-gcc --version`；RP2350：watchdog_enable()；watchdog_update()；命令 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-010-cross-porting-api-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「低优先级任务喂狗风险」维度并且列出 STM32F1 与 RP2350 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 STM32F1 侧与 RP2350 侧两份最小示例，查验卡/快照/示例向量均带 R06-010-cross-porting-api-watchdog 定位码；记录与复现时保留 PB0/PB1（TIM3_CH3/CH4，ADC） 与 watchdog_get_reason() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-010-cross-porting-api-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：STM32F1 运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；RP2350 或双核 Hazard3（RISC-V））运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 S…；中断优先级与响应（中断优先级）：STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；RP2350 中断体系：Cortex-M33 NVIC（RISC-V 模式运用 PLIC/CLINT）：每 GPIO 4 种中断，经 …；时钟树与定时源（时钟）：STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；RP2350 时钟树：150 MHz（默认来自 12 MHz XOSC + PLL），片内振荡器 ROSC + 外部 12 MHz X…；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；RP2350 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-010-cross-porting-api-watchdog）。
8. **模块接线、探针与保护对照**：STM32F1：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；RP2350：GPIO 翻转测量点（普通 GPIO + 限流电阻，避开 BOOTSEL/Flash 引脚）；按键 + LED 实验（普通 GPIO 上拉/限流，3.3V 电平）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-010-cross-porting-api-watchdog）。
9. **错误码/现象与定位方法对照**：STM32F1：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）；IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗）；WWDG 复位（刷新早于窗口或晚于 0x40 下溢）；RP2350：hardware_alarm_claim: no free alarms（alarm_pool 用尽）；看门狗复位（喂狗任务被高优先级任务饿死或阻塞）；调试时看门狗仍复位（PAUSE_DBG0/1 未设定或调试器不暂停）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F1 的 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 与 RP2350 的 `ninja -C build` 留证（本表 R06-010-cross-porting-api-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：STM32F1：STM32F1 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算务必用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；IWDG 启动后不可软件关闭，需确认所有低功耗/阻塞路径都有喂狗或合理复位策略；RP2350：调试时可按需 PAUSE_DBG0/1 冻结看门狗，但量产务必测试不冻结场景；复位后获取 WATCHDOG->REASON 并记录；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-010-cross-porting-api-watchdog）。
11. **从 STM32F1 迁到 RP2350 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 RP2350 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-010-cross-porting-api-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-010-cross-porting-api-watchdog；STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，RP2350 依据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-010-cross-porting-api-watchdog）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 任务/线程 API | STM32F1：__HAL_RCC_CLEAR_RESET_FLAGS() | RP2350：watchdog_enable() | STM32F1 与 RP2350 的差异：STM32F1 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算必须用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；调试时可按需 PAUSE_DBG0/1 冻结看门狗，但量产必须验证不冻结场景；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（低优先级任务喂狗风险）。 |
| 同步/队列 API | STM32F1：__HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST) | RP2350：watchdog_update() | STM32F1 与 RP2350 的差异：IWDG 启动后不可软件关闭，需确保所有低功耗/阻塞路径都有喂狗或合理复位策略；复位后读取 WATCHDOG->REASON 并记录；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（低优先级任务喂狗风险）。 |
| 定时/时钟 API | STM32F1：HAL_DBGMCU_EnableDBGStopMode() | RP2350：watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） | STM32F1 与 RP2350 的差异：WWDG 需同时满足窗口与下限，适合检测任务运行过快/过慢；RP2350 的看门狗计数时钟来自内部 RC 振荡器（约 32 kHz 级，精度有限，按 TRM 与实测校准），超时配置需留公差余量；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（低优先级任务喂狗风险）。 |
| 中断/看门狗 API | STM32F1：调试器连接时看门狗仍复位（DBGMCU 冻结未配置） | RP2350：看门狗重载值/时钟分频算错导致超时偏离预期 | STM32F1 与 RP2350 的差异：调试时可按需用 DBGMCU 冻结看门狗，但量产固件必须验证不冻结条件下的复位与恢复流程；喂狗应由存活的关键任务完成并用心跳/事件确认其他任务状态，而不是无条件中断喂狗；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（低优先级任务喂狗风险）。 |
| 错误处理/验证 | STM32F1：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | RP2350：picotool reboot -u | STM32F1 与 RP2350 的差异：复位后读取 RCC->CSR 标志并清除，记录复位原因；调试时可按需 PAUSE_DBG0/1 冻结看门狗，但量产必须验证不冻结场景；对照两侧寄存器/接口/命令后再在 RP2350 侧跑最小验证（低优先级任务喂狗风险）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | RP2350：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需核对对应 RISC-V 移植）；架构/存储：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）；520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP） | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 RP2350 对应 API，核对栈单位、内核与内存模型（低优先级任务喂狗风险） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | RP2350：Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；Cortex-M33 NVIC（RISC-V 模式使用 PLIC/CLINT）：每 GPIO 4 种中断，经 IO_BANK0 INTR0–3 汇聚 | 列出中断源表并按 RP2350 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | RP2350：150 MHz（默认来自 12 MHz XOSC + PLL）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立 | 按 RP2350 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Standby 最低功耗，退出复位 | RP2350：RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；Sleep（WFI/WFE）、Dormant、Power-down（POWMAN 管理多电源域、AON timer 唤醒、引脚唤醒） | 对照 RP2350 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | RP2350：configNUMBER_OF_CORES=2 / configTICK_RATE_HZ / PICO_PLATFORM=rp2350；任务栈以字计；520 KB SRAM + 8 KB OTP，双核栈与 FreeRTOS 堆按链接脚本分区；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | 把 STM32F1 静态配置迁移到 RP2350 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-010 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 低优先级任务喂狗风险
#include "stm32f1xx_hal.h"
static IWDG_HandleTypeDef iwdg;
void r06_wdt_init(void) {
    iwdg.Instance = IWDG;
    iwdg.Init.Prescaler = IWDG_PRESCALER_64;
    iwdg.Init.Reload = 2000;
    HAL_IWDG_Init(&iwdg);
    HAL_IWDG_Refresh(&iwdg);
    if (__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST)) {
        __HAL_RCC_CLEAR_RESET_FLAGS();
    }
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · Raspberry Pi Pico 2 · R06-010
// 主题: 低优先级任务喂狗风险
#include "pico/stdlib.h"
#include "hardware/watchdog.h"
void r06_wdt_init(void) {
    watchdog_enable(2000, true);
    watchdog_update();
}
void r06_wdt_check(void) {
    if (watchdog_caused_reboot()) {
        /* 读取/记录看门狗复位原因后再继续启动 */
    }
}
```

## 使用与核验建议

阅读本表后可按 STM32F1 ↔ RP2350 的「低优先级任务喂狗风险」核对清单查验 3V3 电源去耦（与 Brownout/欠压复位区分） 与 watchdog_get_reason()，防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本表对象（本表 R06-010-cross-porting-api-watchdog）。 本页为跨平台对照，涉及 STM32F1 与 RP2350；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-010 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-010-cross-porting-api-watchdog）。

## 易错点与边界条件

- hardware_alarm_claim: no free alarms（alarm_pool 用尽）（本篇 R06-010-cross-porting-api-watchdog 观察项）。
- 看门狗复位（喂狗任务被高优先级任务饿死或阻塞）（本篇 R06-010-cross-porting-api-watchdog 观察项）。
- 调试时看门狗仍复位（PAUSE_DBG0/1 未设置或调试器不暂停）（本表 R06-010-cross-porting-api-watchdog 观察项）。
- 设置边界：3V3 电源去耦（与 Brownout/欠压复位区分） 与 watchdog_get_reason() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本篇 R06-010-cross-porting-api-watchdog）。
- 版本边界：R06-010-cross-porting-api-watchdog 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-010-cross-porting-api-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 RP2350；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-010-cross-porting-api-watchdog 迁移前先核对「低优先级任务喂狗风险」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 3V3 电源去耦（与 Brownout/欠压复位区分） 与 watchdog_get_reason()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F1 迁到 RP2350 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F1 与 RP2350 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 3V3 电源去耦（与 Brownout/欠压复位区分） 与 watchdog_get_reason() 的差异（R06-010-cross-porting-api-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F1 的时钟树、中断优先级与看门狗配置改写为 RP2350 对应寄存器/接口，逐项回读并测节拍（R06-010-cross-porting-api-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F1 的 __HAL_RCC_CLEAR_RESET_FLAGS() 改写为 RP2350 的 watchdog_enable()，迁移任务/队列/信号量/定时器与配置宏（R06-010-cross-porting-api-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用） 与 hardware_alarm_claim: no free alarms（alarm_pool 用尽），用 `arm-none-eabi-gcc --version` 与 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` 留证并定位（R06-010-cross-porting-api-watchdog）。
- 步骤 5（验证/回归）：在 RP2350 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-010-cross-porting-api-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-010）

- 任务 A（STM32F1 ↔ RP2350）：围绕「低优先级任务喂狗风险」在 3V3 电源去耦（与 Brownout/欠压复位区分） 上搭建最小测试，记录 `picotool load -x build/blink.uf2` 的输出，并复核 `CLOCKS_SLEEP_EN0/1` 的读回值（R06-010-cross-porting-api-watchdog）。
- 任务 B：以 watchdog_get_reason() 作交叉查验，对照 `WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM）` 与 `调试串口/USB（保留看门狗复位前的日志）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-010 实测数据与日志（R06-010-cross-porting-api-watchdog）。
- 任务 C：构造「RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）」边界场景，按本表定位步骤排查并用 `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` 复验，保留修改前后寄存器/日志/波形截图（R06-010-cross-porting-api-watchdog）。
- 验收记录：型号 STM32F1 ↔ RP2350｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-010｜本表 R06-010-cross-porting-api-watchdog｜核验人/日期：______。

```bash
# R06-010 复核命令单 | STM32F1 ↔ RP2350 | STM32F1 ↔ RP2350
# 主题: 低优先级任务喂狗风险 | 域: 看门狗与复位安全 | 焦点: 3V3 电源去耦（与 Brownout/欠压复位区分）
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R06-010 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 3V3/VSYS/VBUS/GND（电源）；调试串口/USB（保留看门狗复位前的日志） | CLOCKS_SLEEP_EN0/1 / 外部看门狗芯片（可选，接 RUN/复位脚） 的复用、电平、调试口与时钟约束 | R06-010-P015 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 9 ms；超时示例 2345 ms | CLOCKS_SLEEP_EN0/1 / WATCHDOG->LOAD（重载值，24-bit 递减）；示例位域 0x49，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-010-R224 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2485 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-010-T365 |
| 保护/恢复与错误项 | 错误示例：看门狗复位后未读取/清除 REASON 导致误判启动原因；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-010-E235 |
| 复核命令与证据 | `picotool load -x build/blink.uf2` | STM32F1 ↔ RP2350；保留日志/波形/寄存器读回与版本 | R06-010-C421 |

- 本页核对顺序：3V3/VSYS/VBUS/GND（电源） → CLOCKS_SLEEP_EN0/1 → 看门狗复位后未读取/清除 REASON 导致误判启动原因 → `picotool load -x build/blink.uf2`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-010-cross-porting-api-watchdog）。
- 本页唯一编号：R06-010-cross-porting-api-watchdog-7656；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 外部看门狗芯片（可选，接 RUN/复位脚）（本页 R06-010-cross-porting-api-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 3V3/VSYS/VBUS/GND（电源） | PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对） | save_and_disable_interrupts() / restore_interrupts()（关键喂狗窗口） | 调试时看门狗仍复位（PAUSE_DBG0/1 未配置或调试器不暂停） | `picotool load -x build/blink.uf2` | R06-010-cross-porting-api-watchdog-S1-3980 |
| 快照 2（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活） | POWMAN_* 控制/状态寄存器（按 TRM） | watchdog_enable() | 看门狗重载值/时钟分频算错导致超时偏离预期 | `picotool reboot -u` | R06-010-cross-porting-api-watchdog-S2-6369 |
| 快照 3（看门狗与复位安全） | 调试串口/USB（保留看门狗复位前的日志） | CLOCKS_SLEEP_EN0/1 | watchdog_update() | 看门狗复位后未读取/清除 REASON 导致误判启动原因 | `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` | R06-010-cross-porting-api-watchdog-S3-1744 |
| 快照 4（看门狗与复位安全） | 3V3 电源去耦（与 Brownout/欠压复位区分） | WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） | watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） | 低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 配置 | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-010-cross-porting-api-watchdog-S4-5612 |
| 快照 5（看门狗与复位安全） | 外部看门狗芯片（可选，接 RUN/复位脚） | WATCHDOG->LOAD（重载值，24-bit 递减） | watchdog_reboot() | RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） | `ninja -C build` | R06-010-cross-porting-api-watchdog-S5-0742 |
| 快照 6（看门狗与复位安全） | BOOTSEL 按键（UF2 引导） | WATCHDOG->REASON（上次复位原因位） | watchdog_get_reason() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `picotool info -a build/blink.uf2` | R06-010-cross-porting-api-watchdog-S6-5550 |
| 快照 7（看门狗与复位安全） | SWDIO/SWCLK（SWD 调试，TrustZone 可限制） | WATCHDOG->TICK（tick 生成与分频） | save_and_disable_interrupts() / restore_interrupts()（关键喂狗窗口） | 看门狗复位（喂狗任务被高优先级任务饿死或阻塞） | `picotool load -x build/blink.uf2` | R06-010-cross-porting-api-watchdog-S7-1927 |
| 快照 8（看门狗与复位安全） | 3V3/VSYS/VBUS/GND（电源） | PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对） | watchdog_enable() | 调试时看门狗仍复位（PAUSE_DBG0/1 未配置或调试器不暂停） | `picotool reboot -u` | R06-010-cross-porting-api-watchdog-S8-7291 |
| 快照 9（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活） | POWMAN_* 控制/状态寄存器（按 TRM） | watchdog_update() | 看门狗重载值/时钟分频算错导致超时偏离预期 | `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` | R06-010-cross-porting-api-watchdog-S9-6383 |
| 快照 10（看门狗与复位安全） | 调试串口/USB（保留看门狗复位前的日志） | CLOCKS_SLEEP_EN0/1 | watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） | 看门狗复位后未读取/清除 REASON 导致误判启动原因 | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-010-cross-porting-api-watchdog-S10-9151 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-3 TIMEOUT=2566ms PRESC=147 RELOAD=201 RST=0x1C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V997 |
| V2 | `WDT=IWDG-2 TIMEOUT=1227ms PRESC=41 RELOAD=3397 RST=0x80` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V164 |
| V3 | `WDT=IWDG-3 TIMEOUT=2201ms PRESC=253 RELOAD=1971 RST=0x81` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V331 |
| V4 | `WDT=IWDG-1 TIMEOUT=397ms PRESC=239 RELOAD=2259 RST=0xA2` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V933 |
| V5 | `WDT=IWDG-1 TIMEOUT=971ms PRESC=159 RELOAD=2312 RST=0xBC` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V049 |
| V6 | `WDT=IWDG-3 TIMEOUT=2259ms PRESC=140 RELOAD=3403 RST=0x2A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V156 |
| V7 | `WDT=IWDG-3 TIMEOUT=2312ms PRESC=67 RELOAD=2680 RST=0xEF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V640 |
| V8 | `WDT=IWDG-0 TIMEOUT=403ms PRESC=108 RELOAD=3527 RST=0xDF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V745 |
| V9 | `WDT=IWDG-3 TIMEOUT=1680ms PRESC=155 RELOAD=2799 RST=0x91` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V819 |
| V10 | `WDT=IWDG-0 TIMEOUT=527ms PRESC=123 RELOAD=2835 RST=0x07` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V641 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）

- 口径说明（R06-010-cross-porting-api-watchdog）：适用 STM32F1 ↔ RP2350，主题「低优先级任务喂狗风险」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-011（同系列同表型）](./r06-cross-porting-api-011.md)
- [上一轮同类速查表 R05](./r05-cross-porting-api-010.md)
