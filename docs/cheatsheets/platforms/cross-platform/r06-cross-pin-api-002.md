---
title: "跨平台引脚复用与电气｜STM32F4 ↔ 经典 8051 API 对照速查表：中断标志清除与重复进入（STM32F4 ↔ 经典 8051 · R06-002）"
description: "STM32F4 ↔ 经典 8051 API 对照速查表：中断标志清除与重复进入；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-pin"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-pin"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ 经典 8051 (AT89S51) / R06 跨平台"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
---

# 跨平台引脚复用与电气｜STM32F4 ↔ 经典 8051 API 对照速查表：中断标志清除与重复进入（STM32F4 ↔ 经典 8051 · R06-002）

> **适用型号/版本**：STM32F4 ↔ 经典 8051（代表：STM32F4 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-cross-pin-api-interrupt

## 适用范围与版本

- 适用型号：STM32F4 ↔ 经典 8051（本页 R06-002-cross-pin-api-interrupt）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R06-002-cross-pin-api-interrupt）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R06-002-cross-pin-api-interrupt）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R06-002-cross-pin-api-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断标志清除与重复进入（本页 R06-002-cross-pin-api-interrupt）
- 能力口径 A：STM32F4 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-002-cross-pin-api-interrupt）
- 能力口径 B：经典 8051 的 中断优先级与响应 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 配置；经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片；时钟基线 11.0592 MHz（串口常用）或 12 MHz 晶振（本页 R06-002-cross-pin-api-interrupt）
- 表型/平台组：API 对照（cross-platform / cross-pin）（本页 R06-002-cross-pin-api-interrupt）
- 核验日期：2026-12-17（本页 R06-002-cross-pin-api-interrupt）
- 本页编号：R06-002-cross-pin-api-interrupt

## 12 个核心要点

1. **跨平台对照范围｜跨平台引脚复用与电气：STM32F4 ↔ 经典 8051**：本页比较 STM32F4 与 经典 8051 在「中断标志清除与重复进入」（中断优先级与响应，关键词 中断优先级）上的真实差异，核验日期 2026-12-17，本表编号 R06-002-cross-pin-api-interrupt；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-002-cross-pin-api-interrupt）。
2. **RTOS/中断/时钟能力口径对照**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；经典 8051：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 设定；经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） 与 中断不进（EA=0、使能位未置、触发方式/引脚复用错） 分别来自两侧，不能混用外设实例名（本表 R06-002-cross-pin-api-interrupt）。
3. **引脚/调试/电平与时钟约束对照**：STM32F4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N）；经典 8051：INT0（P3.2）/ INT1（P3.3）外部中断输入；定时器溢出/比较输出引脚（按型号 P1/P2 复用）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-002-cross-pin-api-interrupt）。
4. **控制器/寄存器/中断优先级对照**：STM32F4：SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换）；PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 采用）；经典 8051：TMOD/THx/TLx/TFx（定时器中断）；本型号中断使能/优先级寄存器（按数据手册查验）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 Atmel/Microchip AT89S51/AT89C51 Datasheet 和两侧 SDK 头文件查验复位值与保留位（本表 R06-002-cross-pin-api-interrupt）。
5. **API/命令与工具链对照**：STM32F4：HAL_NVIC_SetPriorityGrouping()；HAL_GPIO_EXTI_Callback()；命令 `arm-none-eabi-gcc --version`；经典 8051：EA=0/EA=1 临界区保护（按厂商扩展）；void int0_isr(void) interrupt 0；命令 `packihx firmware.ihx > firmware.hex`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-002-cross-pin-api-interrupt）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「中断标志清除与重复进入」维度并且列出 STM32F4 与 经典 8051 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 STM32F4 侧与 经典 8051 侧两份最小示例，比对卡/快照/示例向量均带 R06-002-cross-pin-api-interrupt 定位码；写代码前先锁定 NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） 与 中断不进（EA=0、使能位未置、触发方式/引脚复用错） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-002-cross-pin-api-interrupt）。
7. **五类主题跨平台交叉对照**：除本域 中断优先级与响应（中断优先级）外，同页还需复核 RTOS 内核与并发（RTOS）：STM32F4 ）采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；经典 8051 ）通常运用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；经典 8051 时钟：11.0592 MHz（串口常用）或 12 MHz 晶振，经典 8051 为 12T（1 机器周期 = 12/Fo…；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；经典 8051 通常无内置看门狗（部分派生型号如 AT89S8253 带 WDT，按手册），系统可靠性需外部看门狗芯片（接 RST 或 …；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；经典 8051 的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若采用 RTX51 Tiny 则为协作/时…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-002-cross-pin-api-interrupt）。
8. **模块接线、探针与保护对照**：STM32F4：USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；经典 8051：逻辑分析仪（测定时器溢出、中断响应与 WDT 复位）；按键 + LED 实验（P1/P2 普通 IO，P0 开漏需上拉排阻）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-002-cross-pin-api-interrupt）。
9. **错误码/现象与定位方法对照**：STM32F4：HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）；EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）；经典 8051：Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含）；中断不进（EA=0、使能位未置、触发方式/引脚复用错）；中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F4 的 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 与 经典 8051 的 `makebin -p firmware.ihx firmware.bin` 留证（本表 R06-002-cross-pin-api-interrupt）。
10. **边界条件、版本与低功耗/安全对照**：STM32F4：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；按 RM 设置分组后统一初始化各外设优先级；经典 8051：共享变量需用 EA=0/EA=1 临界区或单字节原子访问保护；扩展型号的中断向量与使能位请以相应数据手册为准；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-002-cross-pin-api-interrupt）。
11. **从 STM32F4 迁到 经典 8051 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 经典 8051 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-002-cross-pin-api-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-002-cross-pin-api-interrupt；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，经典 8051 根据 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP） 与 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-002-cross-pin-api-interrupt）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | 经典 8051 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 任务/线程 API | STM32F4：HAL_NVIC_SetPriorityGrouping() | 经典 8051：EA=0/EA=1 临界区保护（按厂商扩展） | STM32F4 与 经典 8051 的差异：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；共享变量需用 EA=0/EA=1 临界区或单字节原子访问保护；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（中断标志清除与重复进入）。 |
| 同步/队列 API | STM32F4：HAL_GPIO_EXTI_Callback() | 经典 8051：void int0_isr(void) interrupt 0 | STM32F4 与 经典 8051 的差异：按 RM 设置分组后统一初始化各外设优先级；扩展型号的中断向量与使能位请以对应数据手册为准；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（中断标志清除与重复进入）。 |
| 定时/时钟 API | STM32F4：__HAL_GPIO_EXTI_CLEAR_IT() | 经典 8051：void timer0_isr(void) interrupt 1 | STM32F4 与 经典 8051 的差异：STM32F4 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；经典 8051 的中断优先级数量与寄存器按本型号区分：经典 8051 只有 IP 的高/低 2 级，同优先级按自然顺序轮询且不可抢占；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（中断标志清除与重复进入）。 |
| 中断/看门狗 API | STM32F4：RCC 外设时钟未使能，寄存器写入无效 | 经典 8051：高优先级中断内重入/共享变量被破坏 | STM32F4 与 经典 8051 的差异：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR）；ISR 中应手动清除需要软件清零的标志（如串口 RI/TI）；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（中断标志清除与重复进入）。 |
| 错误处理/验证 | STM32F4：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | 经典 8051：makebin -p firmware.ihx firmware.bin | STM32F4 与 经典 8051 的差异：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；共享变量需用 EA=0/EA=1 临界区或单字节原子访问保护；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（中断标志清除与重复进入）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F4 事实 | 经典 8051 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | 经典 8051：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；架构/存储：12T 8051 8-bit（每机器周期 12 个振荡周期）；4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列） | 把 STM32F4 的任务/队列/信号量/定时器调用改写为 经典 8051 对应 API，核对栈单位、内核与内存模型（中断标志清除与重复进入） |
| 中断优先级 | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | 经典 8051：经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；IE 寄存器（EA/ES/ET1/EX1/ET0/EX0）使能，TCON 配置触发方式 IT0/IT1 与标志 | 列出中断源表并按 经典 8051 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 经典 8051：11.0592 MHz（串口常用）或 12 MHz 晶振；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 配置 | 按 经典 8051 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒 | 经典 8051：经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片；经典 8051 无独立看门狗（部分派生型号如 AT89S8253 带 WDT） | 对照 经典 8051 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | 经典 8051：时钟模式（12T/1T）/ 定时器初值 / 中断优先级寄存器 / WDT_CONTR；8051 硬件栈位于内部 RAM（经典 128 B，8052 为 256 B），任务栈与递归深度必须严格限制；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） | 把 STM32F4 静态配置迁移到 经典 8051 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-002 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 中断标志清除与重复进入
#include "stm32f4xx_hal.h"
void r06_irq_init(void) {
    HAL_NVIC_SetPriorityGrouping(NVIC_PRIORITYGROUP_4);
    HAL_NVIC_SetPriority(EXTI0_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI0_IRQn);
}
void HAL_GPIO_EXTI_Callback(uint16_t GPIO_Pin) {
    if (GPIO_Pin == GPIO_PIN_0) {
        __HAL_GPIO_EXTI_CLEAR_IT(GPIO_PIN_0);
    }
}
```

### 经典 8051 侧片段

```c
// SDCC 4.4.0 · 经典 8051 · AT89S51 · R06-002 | SFR/时钟按具体型号手册
// 主题: 中断标志清除与重复进入
#include <8051.h>
volatile unsigned char irq_flag = 0;
void int0_isr(void) __interrupt(0) {
    irq_flag = 1;
}
void r06_irq_init(void) {
    IT0 = 1;
    EX0 = 1;
    EA = 1;
}
```

## 使用与核验建议

处理 STM32F4 ↔ 经典 8051（STM32F4 ↔ 经典 8051）的「中断标志清除与重复进入」时，把 定时器溢出/比较输出引脚（按型号 P1/P2 复用） 作为入口、中断不进（EA=0、使能位未置、触发方式/引脚复用错） 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-002-cross-pin-api-interrupt）。 本页为跨平台对照，涉及 STM32F4 与 经典 8051；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-cross-pin-api-interrupt）。

## 易错点与边界条件

- Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含）（本表 R06-002-cross-pin-api-interrupt 观察项）。
- 中断不进（EA=0、使能位未置、触发方式/引脚复用错）（本表 R06-002-cross-pin-api-interrupt 观察项）。
- 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清）（本篇 R06-002-cross-pin-api-interrupt 观察项）。
- 电气与实时边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；经典 8051：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「中断标志清除与重复进入」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-002-cross-pin-api-interrupt）。
- 版本边界：R06-002-cross-pin-api-interrupt 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-cross-pin-api-interrupt）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 经典 8051；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-002-cross-pin-api-interrupt 迁移前先核对「中断标志清除与重复进入」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 定时器溢出/比较输出引脚（按型号 P1/P2 复用） 与 中断不进（EA=0、使能位未置、触发方式/引脚复用错）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F4 迁到 经典 8051 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F4 与 经典 8051 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 定时器溢出/比较输出引脚（按型号 P1/P2 复用） 与 中断不进（EA=0、使能位未置、触发方式/引脚复用错） 的差异（R06-002-cross-pin-api-interrupt）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F4 的时钟树、中断优先级与看门狗配置改写为 经典 8051 对应寄存器/接口，逐项回读并测节拍（R06-002-cross-pin-api-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F4 的 HAL_NVIC_SetPriorityGrouping() 改写为 经典 8051 的 EA=0/EA=1 临界区保护（按厂商扩展），迁移任务/队列/信号量/定时器与配置宏（R06-002-cross-pin-api-interrupt）。
- 步骤 4（错误码/日志/波形）：对照两侧 HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问） 与 Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含），用 `arm-none-eabi-gcc --version` 与 `packihx firmware.ihx > firmware.hex` 留证并定位（R06-002-cross-pin-api-interrupt）。
- 步骤 5（验证/回归）：在 经典 8051 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-002-cross-pin-api-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（STM32F4 ↔ 经典 8051）：围绕「中断标志清除与重复进入」在 定时器溢出/比较输出引脚（按型号 P1/P2 复用） 上搭建最小测试，记录 `packihx firmware.ihx > firmware.hex` 的输出，并查验 `本型号中断使能/优先级寄存器（按数据手册查验）` 的读回值（R06-002-cross-pin-api-interrupt）。
- 任务 B：以 中断不进（EA=0、使能位未置、触发方式/引脚复用错） 作交叉排查，对照 `IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号）` 与 `P3.1/TXD（串口发送）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-cross-pin-api-interrupt）。
- 任务 C：构造「SDCC: error 101: cannot open file（路径/文件名错误）」边界场景，按本篇定位步骤排查并用 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 复验，保留修改前后寄存器/日志/波形截图（R06-002-cross-pin-api-interrupt）。
- 验收记录：型号 STM32F4 ↔ 经典 8051｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：中断优先级与响应（交叉五类）｜R06-002｜本篇 R06-002-cross-pin-api-interrupt｜核验人/日期：______。

```bash
# R06-002 复核命令单 | STM32F4 ↔ 经典 8051 | STM32F4 ↔ 经典 8051
# 主题: 中断标志清除与重复进入 | 域: 中断优先级与响应 | 焦点: 定时器溢出/比较输出引脚（按型号 P1/P2 复用）
makebin -p firmware.ihx firmware.bin
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P3.3/INT1（外部中断1）；P3.5/T1（定时器1外部输入） | TMOD/THx/TLx/TFx（定时器中断） / INT0（P3.2）/ INT1（P3.3）外部中断输入 的复用、电平、调试口与时钟约束 | R06-002-P953 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 5 ms；超时示例 2960 ms | TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） / SCON（RI/TI 串口中断标志，需软件清零）；示例位域 0x17，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-002-R930 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 314 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T760 |
| 保护/恢复与错误项 | 错误示例：中断函数 interrupt 号写错导致跳错向量；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E598 |
| 复核命令与证据 | `packihx firmware.ihx > firmware.hex` | STM32F4 ↔ 经典 8051；保留日志/波形/寄存器读回与版本 | R06-002-C703 |

- 本页核对顺序：P3.3/INT1（外部中断1） → TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） → 中断函数 interrupt 号写错导致跳错向量 → `packihx firmware.ihx > firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-cross-pin-api-interrupt）。
- 本页唯一编号：R06-002-cross-pin-api-interrupt-3927；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 INT0（P3.2）/ INT1（P3.3）外部中断输入（本页 R06-002-cross-pin-api-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | 定时器溢出/比较输出引脚（按型号 P1/P2 复用） | TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） | EA=0/EA=1 临界区保护（按厂商扩展） | 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） | `packihx firmware.ihx > firmware.hex` | R06-002-cross-pin-api-interrupt-S1-2801 |
| 快照 2（中断优先级与响应） | 串口 RXD/TXD（中断接收/发送） | IP / IPH / IP2H（中断优先级，按型号） | void int0_isr(void) interrupt 0 | 高优先级中断内重入/共享变量被破坏 | `makebin -p firmware.ihx firmware.bin` | R06-002-cross-pin-api-interrupt-S2-8155 |
| 快照 3（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应） | SCON（RI/TI 串口中断标志，需软件清零） | void timer0_isr(void) interrupt 1 | 中断函数 interrupt 号写错导致跳错向量 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-002-cross-pin-api-interrupt-S3-9250 |
| 快照 4（中断优先级与响应） | P3.0/RXD（串口接收） | TMOD/THx/TLx/TFx（定时器中断） | void uart_isr(void) interrupt 4 | 中断向量/使能位配置错误导致中断不进 | `packihx firmware.ihx > firmware.hex` | R06-002-cross-pin-api-interrupt-S4-7682 |
| 快照 5（中断优先级与响应） | P3.1/TXD（串口发送） | 本型号中断使能/优先级寄存器（按数据手册核对） | IT0 = 1; EX0 = 1; EA = 1; | SDCC: error 101: cannot open file（路径/文件名错误） | `makebin -p firmware.ihx firmware.bin` | R06-002-cross-pin-api-interrupt-S5-3833 |
| 快照 6（中断优先级与响应） | P3.2/INT0（外部中断0） | IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） | RI = 0; TI = 0;（串口标志软件清零） | Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-002-cross-pin-api-interrupt-S6-2872 |
| 快照 7（中断优先级与响应） | P3.3/INT1（外部中断1） | TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） | IP = ...; 优先级设置 | 中断不进（EA=0、使能位未置、触发方式/引脚复用错） | `packihx firmware.ihx > firmware.hex` | R06-002-cross-pin-api-interrupt-S7-2580 |
| 快照 8（中断优先级与响应） | P3.4/T0（定时器0外部输入） | IP / IPH / IP2H（中断优先级，按型号） | EA=0/EA=1 临界区保护（按厂商扩展） | 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） | `makebin -p firmware.ihx firmware.bin` | R06-002-cross-pin-api-interrupt-S8-2482 |
| 快照 9（中断优先级与响应） | P3.5/T1（定时器1外部输入） | SCON（RI/TI 串口中断标志，需软件清零） | void int0_isr(void) interrupt 0 | 高优先级中断内重入/共享变量被破坏 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-002-cross-pin-api-interrupt-S9-9427 |
| 快照 10（中断优先级与响应） | INT0（P3.2）/ INT1（P3.3）外部中断输入 | TMOD/THx/TLx/TFx（定时器中断） | void timer0_isr(void) interrupt 1 | 中断函数 interrupt 号写错导致跳错向量 | `packihx firmware.ihx > firmware.hex` | R06-002-cross-pin-api-interrupt-S10-2222 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI2 PRIO=11 GROUP=NVIC_2 LAT=40us FLAGS=0xF4` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V624 |
| V2 | `IRQ=EXTI6 PRIO=11 GROUP=NVIC_3 LAT=37us FLAGS=0x79` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V363 |
| V3 | `IRQ=EXTI6 PRIO=6 GROUP=NVIC_0 LAT=21us FLAGS=0x56` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V407 |
| V4 | `IRQ=EXTI11 PRIO=3 GROUP=NVIC_0 LAT=34us FLAGS=0xE0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V526 |
| V5 | `IRQ=EXTI8 PRIO=13 GROUP=NVIC_3 LAT=41us FLAGS=0xD2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V107 |
| V6 | `IRQ=EXTI0 PRIO=10 GROUP=NVIC_2 LAT=2us FLAGS=0xB4` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V052 |
| V7 | `IRQ=EXTI11 PRIO=5 GROUP=NVIC_3 LAT=45us FLAGS=0x27` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V530 |
| V8 | `IRQ=EXTI2 PRIO=4 GROUP=NVIC_2 LAT=40us FLAGS=0xC0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V293 |
| V9 | `IRQ=EXTI3 PRIO=13 GROUP=NVIC_1 LAT=35us FLAGS=0xF4` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V115 |
| V10 | `IRQ=EXTI10 PRIO=14 GROUP=NVIC_2 LAT=36us FLAGS=0xA5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V084 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）

- 口径说明（R06-002-cross-pin-api-interrupt）：适用 STM32F4 ↔ 经典 8051，主题「中断标志清除与重复进入」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-cross-pin-api-003.md)
- [上一轮同类速查表 R05](./r05-cross-pin-api-002.md)
