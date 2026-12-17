---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ 树莓派 5 API 对照速查表：低优先级任务喂狗风险（STM32F4 ↔ 树莓派 5 · R06-006）"
description: "STM32F4 ↔ 树莓派 5 API 对照速查表：低优先级任务喂狗风险；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-peripheral"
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
series: "cross-peripheral"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ 树莓派 5 (Raspberry Pi 5 (8GB)) / R06 跨平台"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档"
---

# 跨平台外设/寄存器对照｜STM32F4 ↔ 树莓派 5 API 对照速查表：低优先级任务喂狗风险（STM32F4 ↔ 树莓派 5 · R06-006）

> **适用型号/版本**：STM32F4 ↔ 树莓派 5（代表：STM32F4 ↔ 树莓派 5）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-cross-peripheral-api-watchdog

## 适用范围与版本

- 适用型号：STM32F4 ↔ 树莓派 5（本页 R06-006-cross-peripheral-api-watchdog）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R06-006-cross-peripheral-api-watchdog）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 4/8/16 GB LPDDR4X；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-006-cross-peripheral-api-watchdog）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R06-006-cross-peripheral-api-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：低优先级任务喂狗风险（本页 R06-006-cross-peripheral-api-watchdog）
- 能力口径 A：STM32F4 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-006-cross-peripheral-api-watchdog）
- 能力口径 B：树莓派 5 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.4 GHz（四核 A76）（本页 R06-006-cross-peripheral-api-watchdog）
- 表型/平台组：API 对照（cross-platform / cross-peripheral）（本页 R06-006-cross-peripheral-api-watchdog）
- 核验日期：2026-12-17（本页 R06-006-cross-peripheral-api-watchdog）
- 本页编号：R06-006-cross-peripheral-api-watchdog

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：STM32F4 ↔ 树莓派 5**：本页比较 STM32F4 与 树莓派 5 在「低优先级任务喂狗风险」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本表编号 R06-006-cross-peripheral-api-watchdog；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-006-cross-peripheral-api-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；树莓派 5：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 PA13/PA14（SWDIO/SWCLK） 与 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） 分别来自两侧，不能混用外设实例名（本表 R06-006-cross-peripheral-api-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：STM32F4：PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）；PB6/PB7（I2C1，TIM4_CH1/CH2）；树莓派 5：物理 7：GPIO4（1-Wire/普通 IO）；物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-006-cross-peripheral-api-watchdog）。
4. **控制器/寄存器/中断优先级对照**：STM32F4：IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪）；WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频）；树莓派 5：/sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125;；内核设置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 和两侧 SDK 头文件复核复位值与保留位（本篇 R06-006-cross-peripheral-api-watchdog）。
5. **API/命令与工具链对照**：STM32F4：HAL_DBGMCU_EnableDBGStopMode()；HAL_IWDG_Init()；命令 `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4`；树莓派 5：echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用）；wdctl（查看 watchdog 设备/超时/剩余时间）；命令 `wdctl 2>/dev/null // true`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-006-cross-peripheral-api-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「低优先级任务喂狗风险」维度并列出 STM32F4 与 树莓派 5 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 STM32F4 侧与 树莓派 5 侧两份最小示例，查验卡/快照/示例向量均带 R06-006-cross-peripheral-api-watchdog 定位码；量产签核前复核 PA13/PA14（SWDIO/SWCLK） 与 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-006-cross-peripheral-api-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需比对 RTOS 内核与并发（RTOS）：STM32F4 ）运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 运行 Raspberry Pi…；中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 中断体系：Linux GPIO…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 时钟：2.4 GHz（四核 A…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的调度与实时性：Linux C…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-006-cross-peripheral-api-watchdog）。
8. **模块接线、探针与保护对照**：STM32F4：USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；树莓派 5：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-006-cross-peripheral-api-watchdog）。
9. **错误码/现象与定位方法对照**：STM32F4：EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）；IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗）；树莓派 5：打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）；nowayout=1 时无法通过 magic close 关闭看门狗；systemd RuntimeWatchdogSec 与 watchdog 守护进程并且喂狗导致行为冲突；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F4 的 `arm-none-eabi-gcc --version` 与 树莓派 5 的 `gpiodetect --version` 留证（本表 R06-006-cross-peripheral-api-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：STM32F4：调试时可按需用 DBGMCU 冻结看门狗，但量产固件务必测试不冻结条件下的复位与恢复流程；复位后获取 RCC->CSR 标志并清除，记录复位原因；树莓派 5：不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前校验 nowayout 与复位原因；勿并启用多个喂狗者造成互相掩护；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-006-cross-peripheral-api-watchdog）。
11. **从 STM32F4 迁到 树莓派 5 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 树莓派 5 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-006-cross-peripheral-api-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-006-cross-peripheral-api-watchdog；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，树莓派 5 根据 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与 Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-006-cross-peripheral-api-watchdog）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | 树莓派 5 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 任务/线程 API | STM32F4：HAL_DBGMCU_EnableDBGStopMode() | 树莓派 5：echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | STM32F4 与 树莓派 5 的差异：调试时可按需用 DBGMCU 冻结看门狗，但量产固件必须验证不冻结条件下的复位与恢复流程；不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前确认 nowayout 与复位原因；对照两侧寄存器/接口/命令后再在 树莓派 5 侧跑最小验证（低优先级任务喂狗风险）。 |
| 同步/队列 API | STM32F4：HAL_IWDG_Init() | 树莓派 5：wdctl（查看 watchdog 设备/超时/剩余时间） | STM32F4 与 树莓派 5 的差异：复位后读取 RCC->CSR 标志并清除，记录复位原因；不要同时启用多个喂狗者造成互相掩护；对照两侧寄存器/接口/命令后再在 树莓派 5 侧跑最小验证（低优先级任务喂狗风险）。 |
| 定时/时钟 API | STM32F4：HAL_IWDG_Refresh() | 树莓派 5：echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | STM32F4 与 树莓派 5 的差异：STM32F4 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算必须用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的 Linux 看门狗是最后一道复位保障，但无法定位应用死锁（应用卡死但内核仍在运行且其他进程喂狗会掩盖问题）；对照两侧寄存器/接口/命令后再在 树莓派 5 侧跑最小验证（低优先级任务喂狗风险）。 |
| 中断/看门狗 API | STM32F4：WWDG 复位（刷新早于窗口或晚于 0x40 下溢） | 树莓派 5：看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | STM32F4 与 树莓派 5 的差异：IWDG 启动后不可软件关闭，需确保所有低功耗/阻塞路径都有喂狗或合理复位策略；systemd 托管 RuntimeWatchdogSec 时由 PID1 喂狗，应用级故障需额外健康检查/服务重启策略；对照两侧寄存器/接口/命令后再在 树莓派 5 侧跑最小验证（低优先级任务喂狗风险）。 |
| 错误处理/验证 | STM32F4：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 树莓派 5：gpioget -c gpiochip0 17 | STM32F4 与 树莓派 5 的差异：WWDG 需同时满足窗口与下限，适合检测任务运行过快/过慢；不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前确认 nowayout 与复位原因；对照两侧寄存器/接口/命令后再在 树莓派 5 侧跑最小验证（低优先级任务喂狗风险）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F4 事实 | 树莓派 5 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | 树莓派 5：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；架构/存储：ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器；4/8/16 GB LPDDR4X | 把 STM32F4 的任务/队列/信号量/定时器调用改写为 树莓派 5 对应 API，核对栈单位、内核与内存模型（低优先级任务喂狗风险） |
| 中断优先级 | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | 树莓派 5：Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核驱动用 threaded IRQ | 列出中断源表并按 树莓派 5 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 树莓派 5：2.4 GHz（四核 A76）；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC) | 按 树莓派 5 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；F4 的 Stop 进入前需配置 PWR_CR 并清 PWR_CSR.WU | 树莓派 5：Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；树莓派无深度睡眠（Linux SBC 常开） | 对照 树莓派 5 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | 树莓派 5：CONFIG_PREEMPT_RT / isolcpus= / nohz_full= / irqaffinity=（/boot/firmware/cmdline.txt）/ RuntimeWatchdogSec=；用户线程栈默认 8 MB（ulimit -s）但实时线程需 mlockall 锁定内存避免缺页抖动；内核栈固定大小按架构；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils | 把 STM32F4 静态配置迁移到 树莓派 5 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-006 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 低优先级任务喂狗风险
#include "stm32f4xx_hal.h"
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

### 树莓派 5 侧片段

```bash
# R06-006 · 树莓派 5 · 看门狗与复位安全 | 核验日期 2026-12-17
# 适用: Raspberry Pi 5 (8GB) | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: 低优先级任务喂狗风险 | 命令/接口名按实机替换，先读 --help/manual
set -u
ls -l /dev/watchdog* 2>/dev/null || true
wdctl 2>/dev/null || true
systemctl show -p RuntimeWatchdogUSec 2>/dev/null || true
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R06-006 watchdog rpi done'
```

## 使用与核验建议

处理 STM32F4 ↔ 树莓派 5（STM32F4 ↔ 树莓派 5）的「低优先级任务喂狗风险」时，把 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） 作为入口、看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-006-cross-peripheral-api-watchdog）。 本页为跨平台对照，涉及 STM32F4 与 树莓派 5；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-006-cross-peripheral-api-watchdog）。

## 易错点与边界条件

- 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）（本篇 R06-006-cross-peripheral-api-watchdog 观察项）。
- nowayout=1 时无法通过 magic close 关闭看门狗（本篇 R06-006-cross-peripheral-api-watchdog 观察项）。
- systemd RuntimeWatchdogSec 与 watchdog 守护进程并喂狗导致行为冲突（本篇 R06-006-cross-peripheral-api-watchdog 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册查验，实板异常先断电量测再上电（本表 R06-006-cross-peripheral-api-watchdog）。
- 版本边界：R06-006-cross-peripheral-api-watchdog 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-006-cross-peripheral-api-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 树莓派 5；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-006-cross-peripheral-api-watchdog 迁移前先核对「低优先级任务喂狗风险」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） 与 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F4 迁到 树莓派 5 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F4 与 树莓派 5 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） 与 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） 的差异（R06-006-cross-peripheral-api-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F4 的时钟树、中断优先级与看门狗配置改写为 树莓派 5 对应寄存器/接口，逐项回读并测节拍（R06-006-cross-peripheral-api-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F4 的 HAL_DBGMCU_EnableDBGStopMode() 改写为 树莓派 5 的 echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用），迁移任务/队列/信号量/定时器与配置宏（R06-006-cross-peripheral-api-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误） 与 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动），用 `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` 与 `wdctl 2>/dev/null // true` 留证并定位（R06-006-cross-peripheral-api-watchdog）。
- 步骤 5（验证/回归）：在 树莓派 5 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-006-cross-peripheral-api-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（STM32F4 ↔ 树莓派 5）：围绕「低优先级任务喂狗风险」在 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） 上搭建最小测试，记录 `wdctl 2>/dev/null // true` 的输出，并查验 `systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=` 的读回值（R06-006-cross-peripheral-api-watchdog）。
- 任务 B：以 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） 作交叉排查，对照 `启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）` 与 `普通 GPIO 喂狗心跳测试点（可选，外部看门狗）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-cross-peripheral-api-watchdog）。
- 任务 C：构造「gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect）」边界场景，按本表定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形截图（R06-006-cross-peripheral-api-watchdog）。
- 验收记录：型号 STM32F4 ↔ 树莓派 5｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-006｜本表 R06-006-cross-peripheral-api-watchdog｜核验人/日期：______。

```bash
# R06-006 复核命令单 | STM32F4 ↔ 树莓派 5 | STM32F4 ↔ 树莓派 5
# 主题: 低优先级任务喂狗风险 | 域: 看门狗与复位安全 | 焦点: 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断）
gpioget -c gpiochip0 17
gpiomon -c gpiochip0 17
pinctrl get 12
vcgencmd measure_temp
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; / 物理 7：GPIO4（1-Wire/普通 IO） 的复用、电平、调试口与时钟约束 | R06-006-P745 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 12 ms；超时示例 1746 ms | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） / 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）；示例位域 0x12，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-006-R485 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1611 ms；栈/队列深度示例 2 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T112 |
| 保护/恢复与错误项 | 错误示例：nowayout=1 时无法通过 magic close 关闭看门狗；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E930 |
| 复核命令与证据 | `wdctl 2>/dev/null // true` | STM32F4 ↔ 树莓派 5；保留日志/波形/寄存器读回与版本 | R06-006-C427 |

- 本页核对顺序：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） → 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） → nowayout=1 时无法通过 magic close 关闭看门狗 → `wdctl 2>/dev/null // true`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-cross-peripheral-api-watchdog）。
- 本页唯一编号：R06-006-cross-peripheral-api-watchdog-8024；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 物理 7：GPIO4（1-Wire/普通 IO）（本页 R06-006-cross-peripheral-api-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `gpioinfo` | R06-006-cross-peripheral-api-watchdog-S1-1994 |
| 快照 2（看门狗与复位安全） | 物理 7：GPIO4（1-Wire/普通 IO） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect） | `gpioget -c gpiochip0 17` | R06-006-cross-peripheral-api-watchdog-S2-2748 |
| 快照 3（看门狗与复位安全） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | wdctl（查看 watchdog 设备/超时/剩余时间） | 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | `gpiomon -c gpiochip0 17` | R06-006-cross-peripheral-api-watchdog-S3-3668 |
| 快照 4（看门狗与复位安全） | 物理 11/13：GPIO17/GPIO27 | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | `pinctrl get 12` | R06-006-cross-peripheral-api-watchdog-S4-8245 |
| 快照 5（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | systemctl show -p RuntimeWatchdogUSec | nowayout=1 时无法通过 magic close 关闭看门狗 | `vcgencmd measure_temp` | R06-006-cross-peripheral-api-watchdog-S5-5991 |
| 快照 6（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | systemd-analyze cat-config systemd/system.conf / grep Watchdog | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `ls -l /dev/watchdog* 2>/dev/null // true` | R06-006-cross-peripheral-api-watchdog-S6-4262 |
| 快照 7（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `wdctl 2>/dev/null // true` | R06-006-cross-peripheral-api-watchdog-S7-2814 |
| 快照 8（看门狗与复位安全） | 电源去耦与散热 | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `gpiodetect --version` | R06-006-cross-peripheral-api-watchdog-S8-3756 |
| 快照 9（看门狗与复位安全） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | wdctl（查看 watchdog 设备/超时/剩余时间） | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `gpiodetect` | R06-006-cross-peripheral-api-watchdog-S9-1992 |
| 快照 10（看门狗与复位安全） | 物理 7：GPIO4（1-Wire/普通 IO） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect） | `gpioinfo` | R06-006-cross-peripheral-api-watchdog-S10-5046 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-2 TIMEOUT=2831ms PRESC=106 RELOAD=149 RST=0xA2` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V459 |
| V2 | `WDT=IWDG-3 TIMEOUT=2338ms PRESC=145 RELOAD=3564 RST=0xB7` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V582 |
| V3 | `WDT=IWDG-2 TIMEOUT=2149ms PRESC=24 RELOAD=3114 RST=0x4A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V102 |
| V4 | `WDT=IWDG-1 TIMEOUT=564ms PRESC=70 RELOAD=155 RST=0x7F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V061 |
| V5 | `WDT=IWDG-0 TIMEOUT=1114ms PRESC=235 RELOAD=4002 RST=0xB9` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V451 |
| V6 | `WDT=IWDG-2 TIMEOUT=2155ms PRESC=242 RELOAD=1479 RST=0xFD` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V406 |
| V7 | `WDT=IWDG-3 TIMEOUT=3002ms PRESC=247 RELOAD=352 RST=0x88` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V767 |
| V8 | `WDT=IWDG-2 TIMEOUT=2479ms PRESC=176 RELOAD=949 RST=0x14` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V505 |
| V9 | `WDT=IWDG-3 TIMEOUT=1352ms PRESC=193 RELOAD=839 RST=0x23` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V367 |
| V10 | `WDT=IWDG-0 TIMEOUT=949ms PRESC=235 RELOAD=3888 RST=0x50` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V482 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档

- 口径说明（R06-006-cross-peripheral-api-watchdog）：适用 STM32F4 ↔ 树莓派 5，主题「低优先级任务喂狗风险」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-007（同系列同表型）](./r06-cross-peripheral-api-007.md)
- [上一轮同类速查表 R05](./r05-cross-peripheral-api-006.md)
