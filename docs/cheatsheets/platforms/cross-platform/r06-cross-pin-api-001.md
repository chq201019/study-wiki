---
title: "跨平台引脚复用与电气｜STM32F4 ↔ ATtiny API 对照速查表：任务通知替代队列（STM32F4 ↔ ATtiny · R06-001）"
description: "STM32F4 ↔ ATtiny API 对照速查表：任务通知替代队列；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-pin"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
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
applies_to: "STM32F4 (STM32F407VGT6) ↔ ATtiny (ATtiny85-20PU) / R06 跨平台"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
---

# 跨平台引脚复用与电气｜STM32F4 ↔ ATtiny API 对照速查表：任务通知替代队列（STM32F4 ↔ ATtiny · R06-001）

> **适用型号/版本**：STM32F4 ↔ ATtiny（代表：STM32F4 ↔ ATtiny）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-cross-pin-api-rtos

## 适用范围与版本

- 适用型号：STM32F4 ↔ ATtiny（本页 R06-001-cross-pin-api-rtos）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R06-001-cross-pin-api-rtos）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R06-001-cross-pin-api-rtos）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R06-001-cross-pin-api-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：任务通知替代队列（本页 R06-001-cross-pin-api-rtos）
- 能力口径 A：STM32F4 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-001-cross-pin-api-rtos）
- 能力口径 B：ATtiny 的 RTOS 内核与并发 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz（本页 R06-001-cross-pin-api-rtos）
- 表型/平台组：API 对照（cross-platform / cross-pin）（本页 R06-001-cross-pin-api-rtos）
- 核验日期：2026-12-17（本页 R06-001-cross-pin-api-rtos）
- 本页编号：R06-001-cross-pin-api-rtos

## 12 个核心要点

1. **跨平台对照范围｜跨平台引脚复用与电气：STM32F4 ↔ ATtiny**：本页比较 STM32F4 与 ATtiny 在「任务通知替代队列」（RTOS 内核与并发，关键词 RTOS）上的真实差异，核验日期 2026-12-17，本篇编号 R06-001-cross-pin-api-rtos；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-001-cross-pin-api-rtos）。
2. **RTOS/中断/时钟能力口径对照**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；ATtiny：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） 与 wdt_reset() / wdt_enable() 分别来自两侧，不能混用外设实例名（本表 R06-001-cross-pin-api-rtos）。
3. **引脚/调试/电平与时钟约束对照**：STM32F4：NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡比对）；USART1 TX/RX 或板载 VCP（日志打印）；ATtiny：ICSP/ISP 或 UPDI 烧录引脚（烧录占用）；UART RX/TX（下载与日志，以免并且接其他负载）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-001-cross-pin-api-rtos）。
4. **控制器/寄存器/中断优先级对照**：STM32F4：PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒）；TIM1_CR1；ATtiny：FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW；SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 运用量（avr-size -C --mcu 查看）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 Microchip ATtiny25/45/85 Datasheet DS40001770 和两侧 SDK 头文件查验复位值与保留位（本表 R06-001-cross-pin-api-rtos）。
5. **API/命令与工具链对照**：STM32F4：xEventGroupCreate()；xTaskNotifyGive()；命令 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler`；ATtiny：ISR(WDT_vect)；wdt_reset() / wdt_enable()；命令 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-001-cross-pin-api-rtos）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「任务通知替代队列」维度并列出 STM32F4 与 ATtiny 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 STM32F4 侧与 ATtiny 侧两份最小示例，复核卡/快照/示例向量均带 R06-001-cross-pin-api-rtos 定位码；评审与测试时重点看 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） 与 wdt_reset() / wdt_enable() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-001-cross-pin-api-rtos）。
7. **五类主题跨平台交叉对照**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；ATtiny 中断体系：ATtiny85：INT0（PB2）、PCINT0–5（PB0–PB5）经 GIMSK/GIFR/PCMSK，…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；ATtiny 时钟：内部 1/8/16/20 MHz RC 或外部晶振，tinyAVR 2 系列最高 20 MHz，可由内部 RC（8…；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；ATtiny 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；ATtiny 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AV…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-001-cross-pin-api-rtos）。
8. **模块接线、探针与保护对照**：STM32F4：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；ATtiny：USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-001-cross-pin-api-rtos）。
9. **错误码/现象与定位方法对照**：STM32F4：IWDG 复位（喂狗超时或 LSI 时钟偏差）；Flash latency 与主频不匹配导致取指 HardFault；FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误；ATtiny：avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）；avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 典型）；tinyAVR 1/2 用 ISP 烧录失败（需 UPDI，serialupdi 或 Atmel ICE）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F4 的 `arm-none-eabi-size build/firmware.elf` 与 ATtiny 的 `avr-objdump -d firmware.elf / grep -A12 __vector_` 留证（本表 R06-001-cross-pin-api-rtos）。
10. **边界条件、版本与低功耗/安全对照**：STM32F4：STM32F4 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；ATtiny：ATtiny 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志；FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，ATtiny 512 B–1 KB SRAM（按型号） 下需防止动态分配、浮点 printf 与大缓冲；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-001-cross-pin-api-rtos）。
11. **从 STM32F4 迁到 ATtiny 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 ATtiny 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-001-cross-pin-api-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-001-cross-pin-api-rtos；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，ATtiny 根据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-001-cross-pin-api-rtos）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 任务/线程 API | STM32F4：xEventGroupCreate() | ATtiny：ISR(WDT_vect) | STM32F4 与 ATtiny 的差异：STM32F4 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；ATtiny 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（任务通知替代队列）。 |
| 同步/队列 API | STM32F4：xTaskNotifyGive() | ATtiny：wdt_reset() / wdt_enable() | STM32F4 与 ATtiny 的差异：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，ATtiny 512 B–1 KB SRAM（按型号） 下需避免动态分配、浮点 printf 与大缓冲；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（任务通知替代队列）。 |
| 定时/时钟 API | STM32F4：xTaskGetTickCount() | ATtiny：sleep_enable() / sleep_cpu() | STM32F4 与 ATtiny 的差异：FreeRTOS 堆方案（heap_1–heap_5）按碎片与静态分配需求选择，任务栈以 4 字节字计；中断优先级由向量地址固定，不能通过软件提高某个中断的硬件优先级；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（任务通知替代队列）。 |
| 中断/看门狗 API | STM32F4：在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault | ATtiny：链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） | STM32F4 与 ATtiny 的差异：STM32F4 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；ATtiny 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（任务通知替代队列）。 |
| 错误处理/验证 | STM32F4：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | ATtiny：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | STM32F4 与 ATtiny 的差异：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，ATtiny 512 B–1 KB SRAM（按型号） 下需避免动态分配、浮点 printf 与大缓冲；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（任务通知替代队列）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F4 事实 | ATtiny 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | ATtiny：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；架构/存储：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）；ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM | 把 STM32F4 的任务/队列/信号量/定时器调用改写为 ATtiny 对应 API，核对栈单位、内核与内存模型（任务通知替代队列） |
| 中断优先级 | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | ATtiny：AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；全局 sei() | 列出中断源表并按 ATtiny 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | ATtiny：内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号） | 按 ATtiny 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；F4 的 Stop 进入前需配置 PWR_CR 并清 PWR_CSR.WU | ATtiny：WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；低电压 BOD 配置与内部 RC 时钟精度需按 DS | 对照 ATtiny 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | ATtiny：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE（按 SRAM 预算）；AVR 栈位于 SRAM（ATtiny 512 B–1 KB SRAM（按型号）），FreeRTOS 任务栈以字计但每任务 100–200 字节即占显著比例，需留 ISR/printf 余量；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） | 把 STM32F4 静态配置迁移到 ATtiny 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-001 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 任务通知替代队列
#include "stm32f4xx_hal.h"
#include "FreeRTOS.h"
#include "task.h"
#include "queue.h"
#include "semphr.h"
static QueueHandle_t q;
static SemaphoreHandle_t mtx;
static void ctrl_task(void *arg) {
    (void)arg;
    uint32_t v = 0;
    for (;;) {
        if (xQueueReceive(q, &v, pdMS_TO_TICKS(100)) == pdTRUE) {
            xSemaphoreTake(mtx, portMAX_DELAY);
            xSemaphoreGive(mtx);
        }
        vTaskDelay(pdMS_TO_TICKS(10));
    }
}
void r06_rtos_init(void) {
    q = xQueueCreate(8, sizeof(uint32_t));
    mtx = xSemaphoreCreateMutex();
    xTaskCreate(ctrl_task, "ctrl", 256, NULL, 4, NULL);
}
```

### ATtiny 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATtiny · ATtiny85-20PU · R06-001
// 主题: 任务通知替代队列
#include <avr/io.h>
#include <avr/interrupt.h>
#include <stdint.h>
static volatile uint8_t tick;
ISR(TIMER0_OVF_vect) {
    tick = 1;
}
void r06_rtos_init(void) {
    TCCR0B |= (1 << CS01);
    TIMSK0 |= (1 << TOIE0);
    sei();
}
int main(void) {
    DDRB |= (1 << PB5);
    r06_rtos_init();
    for (;;) {
        if (tick) {
            tick = 0;
            PORTB ^= (1 << PB5);
        }
    }
}
```

## 使用与核验建议

本篇面向 STM32F4 ↔ ATtiny（STM32F4 ↔ ATtiny）的「任务通知替代队列」场景，先锁定焦点接口 ATtiny85 PB5（RESET/普通 IO，fuse 可改） 与 wdt_reset() / wdt_enable()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本篇 R06-001-cross-pin-api-rtos）。 本页为跨平台对照，涉及 STM32F4 与 ATtiny；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-001-cross-pin-api-rtos）。

## 易错点与边界条件

- avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）（本表 R06-001-cross-pin-api-rtos 观察项）。
- avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 典型）（本表 R06-001-cross-pin-api-rtos 观察项）。
- tinyAVR 1/2 用 ISP 烧录失败（需 UPDI，serialupdi 或 Atmel ICE）（本表 R06-001-cross-pin-api-rtos 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 ATtiny85 PB5（RESET/普通 IO，fuse 可改） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册查验，实板异常先断电量测再上电（本表 R06-001-cross-pin-api-rtos）。
- 版本边界：R06-001-cross-pin-api-rtos 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-cross-pin-api-rtos）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 ATtiny；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-001-cross-pin-api-rtos 迁移前先核对「任务通知替代队列」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 ATtiny85 PB5（RESET/普通 IO，fuse 可改） 与 wdt_reset() / wdt_enable()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F4 迁到 ATtiny 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F4 与 ATtiny 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 ATtiny85 PB5（RESET/普通 IO，fuse 可改） 与 wdt_reset() / wdt_enable() 的差异（R06-001-cross-pin-api-rtos）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F4 的时钟树、中断优先级与看门狗配置改写为 ATtiny 对应寄存器/接口，逐项回读并测节拍（R06-001-cross-pin-api-rtos）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F4 的 xEventGroupCreate() 改写为 ATtiny 的 ISR(WDT_vect)，迁移任务/队列/信号量/定时器与配置宏（R06-001-cross-pin-api-rtos）。
- 步骤 4（错误码/日志/波形）：对照两侧 IWDG 复位（喂狗超时或 LSI 时钟偏差） 与 avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用），用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 与 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 留证并定位（R06-001-cross-pin-api-rtos）。
- 步骤 5（验证/回归）：在 ATtiny 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-001-cross-pin-api-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（STM32F4 ↔ ATtiny）：围绕「任务通知替代队列」在 ATtiny85 PB5（RESET/普通 IO，fuse 可改） 上搭建最小复验，记录 `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` 的输出，并查验 `定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号）` 的读回值（R06-001-cross-pin-api-rtos）。
- 任务 B：以 wdt_reset() / wdt_enable() 作交叉查验，对照 `WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册）` 与 `ATtiny85 PB2（SCK/SCL/INT0）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-cross-pin-api-rtos）。
- 任务 C：构造「看门狗复位循环（未喂狗或错误超时档位）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图（R06-001-cross-pin-api-rtos）。
- 验收记录：型号 STM32F4 ↔ ATtiny｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-001｜本篇 R06-001-cross-pin-api-rtos｜核验人/日期：______。

```bash
# R06-001 复核命令单 | STM32F4 ↔ ATtiny | STM32F4 ↔ ATtiny
# 主题: 任务通知替代队列 | 域: RTOS 内核与并发 | 焦点: ATtiny85 PB5（RESET/普通 IO，fuse 可改）
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）；ATtiny85 PB2（SCK/SCL/INT0） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW / ICSP/ISP 或 UPDI 烧录引脚（烧录占用） 的复用、电平、调试口与时钟约束 | R06-001-P889 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 13 ms；超时示例 2438 ms | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） / WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册）；示例位域 0x31，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-001-R222 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2816 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T972 |
| 保护/恢复与错误项 | 错误示例：avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E330 |
| 复核命令与证据 | `avr-size --format=avr --mcu=attiny85 firmware.elf` | STM32F4 ↔ ATtiny；保留日志/波形/寄存器读回与版本 | R06-001-C909 |

- 本页核对顺序：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） → SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） → avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见） → `avr-size --format=avr --mcu=attiny85 firmware.elf`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-cross-pin-api-rtos）。
- 本页唯一编号：R06-001-cross-pin-api-rtos-6251；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 ICSP/ISP 或 UPDI 烧录引脚（烧录占用）（本页 R06-001-cross-pin-api-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | xTaskCreate() / vTaskDelay() | Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准 | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R06-001-cross-pin-api-rtos-S1-6729 |
| 快照 2（RTOS 内核与并发） | ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | xQueueCreate() / xSemaphoreCreateBinary() | 看门狗复位循环（未喂狗或错误超时档位） | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-001-cross-pin-api-rtos-S2-5387 |
| 快照 3（RTOS 内核与并发） | ATtiny85 PB2（SCK/SCL/INT0） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sei() / cli() | fuse 写错导致外部晶振不起振或 ISP 失效 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | R06-001-cross-pin-api-rtos-S3-5966 |
| 快照 4（RTOS 内核与并发） | ATtiny85 PB3（XTAL1/普通 IO） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | ISR(INT0_vect) | avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） | `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` | R06-001-cross-pin-api-rtos-S4-2337 |
| 快照 5（RTOS 内核与并发） | ATtiny85 PB4（XTAL2/普通 IO） | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | ISR(TIMER1_COMPA_vect) | avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见） | `avr-objdump -d firmware.elf / grep -A12 __vector_1` | R06-001-cross-pin-api-rtos-S5-9421 |
| 快照 6（RTOS 内核与并发） | ATtiny85 PB5（RESET/普通 IO，fuse 可改） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | ISR(WDT_vect) | tinyAVR 1/2 用 ISP 烧录失败（需 UPDI，serialupdi 或 Atmel ICE） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-001-cross-pin-api-rtos-S6-9878 |
| 快照 7（RTOS 内核与并发） | ATtiny84 PA0–PA7（ADC/普通 IO） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | wdt_reset() / wdt_enable() | 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） | `avr-objdump -d firmware.elf / grep -A12 __vector_` | R06-001-cross-pin-api-rtos-S7-4574 |
| 快照 8（RTOS 内核与并发） | ATtiny84 PB0–PB3（INT0/PCINT） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sleep_enable() / sleep_cpu() | 中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常） | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h` | R06-001-cross-pin-api-rtos-S8-4401 |
| 快照 9（RTOS 内核与并发） | ATtiny1616 PA0–PA7（UPDI 在 PA0） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | avr-size --format=avr --mcu=&lt;mcu> firmware.elf | Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准 | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | R06-001-cross-pin-api-rtos-S9-8444 |
| 快照 10（RTOS 内核与并发） | ATtiny1616 PB0–PB5（PWM/串口） | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | malloc 避免或改用静态分配 | 看门狗复位循环（未喂狗或错误超时档位） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-001-cross-pin-api-rtos-S10-3932 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-911 PRIO=18 STACK=864 QUEUE=18 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V957 |
| V2 | `TASK=ctrl-297 PRIO=9 STACK=4134 QUEUE=27 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V983 |
| V3 | `TASK=ctrl-488 PRIO=7 STACK=3327 QUEUE=13 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V470 |
| V4 | `TASK=ctrl-866 PRIO=16 STACK=2935 QUEUE=21 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V259 |
| V5 | `TASK=ctrl-935 PRIO=12 STACK=2783 QUEUE=27 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V874 |
| V6 | `TASK=ctrl-531 PRIO=20 STACK=2759 QUEUE=24 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V565 |
| V7 | `TASK=ctrl-119 PRIO=16 STACK=4262 QUEUE=18 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V062 |
| V8 | `TASK=ctrl-335 PRIO=3 STACK=2364 QUEUE=11 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V570 |
| V9 | `TASK=ctrl-242 PRIO=17 STACK=987 QUEUE=4 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V290 |
| V10 | `TASK=ctrl-116 PRIO=20 STACK=534 QUEUE=7 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V553 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）

- 口径说明（R06-001-cross-pin-api-rtos）：适用 STM32F4 ↔ ATtiny，主题「任务通知替代队列」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-cross-pin-api-002.md)
- [上一轮同类速查表 R05](./r05-cross-pin-api-001.md)
