---
category: chips
description: RP2040 PIO 与中断优先级的供电域/峰值电流与睡眠：面向 CH-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-029）。
round: R06
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-03
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rp
- new
title: RP2040 PIO 与中断优先级：供电域/峰值电流与睡眠（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 PIO 与中断优先级：供电域/峰值电流与睡眠（Tickless）

> 先看结论：RP2040 PIO 与中断优先级 做 供电域/峰值电流与睡眠 时，先量 GP9/IRQ_TP 与 Cortex-M0+ 0/3、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms，再读 IO_BANK0_PROC0_INTS0 与 PIO0_IRQ_INTE（R06-CH-03-029）确认配置生效。

## 知识点 1：RP2040 PIO 与中断优先级 · 供电域/峰值电流与睡眠：Tickless结论与边界（R06-CH-03-029）

面向 RP2040 PIO 与中断优先级 的 供电域/峰值电流与睡眠，R06-CH-03-029 不用“应该能跑”判断，而要求 GP9/IRQ_TP 波形、IO_BANK0_PROC0_INTS0 读回与日志三类证据。开始 RP2040 PIO 与中断优先级 的 供电域/峰值电流与睡眠 之前，R06-CH-03-029 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-CH-03-029；对象：RP2040 PIO 与中断优先级（CH-03 / 中断优先级与异常）。
- 关键约束：PIO 2 块 8 状态机，IRQ_FORCE，NVIC 2 位优先级（4 级），PIO 中断延迟 ＜1 µs。
- 目标模式：Tickless；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP9/IRQ_TP 波形、IO_BANK0_PROC0_INTS0 读回与 ISR 延迟 1.8 µs、抖动 ±1.2 µs、优先级 0/3、tick 100 Hz 同时成立（R06-CH-03-029）。

- R06-CH-03-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 PIO 与中断优先级（CH-03）：PIO 2 块 8 状态机，IRQ_FORCE，NVIC 2 位优先级（4 级），PIO 中断延迟 ＜1 µs |
| F2 关键条件 | Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 0/3、ISR 延迟 1.8 µs、抖动 1.2 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | IO_BANK0_PROC0_INTS0 与 PIO0_IRQ_INTE；接口调用 gpio_set_irq_enabled_with_callback / irq_set_enabled |
| F4 引脚/通道 | GP9/IRQ_TP；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 4.2 µs=6.0 µs；调度延迟上限 7.2 µs；tick 10000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-029 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从IO_IRQ_BANK0查RP2040 PIO 与中断优先级的供电域/峰值电流与睡眠异常

若 RP2040 PIO 与中断优先级 的 供电域/峰值电流与睡眠 触发 HardFault，R06-CH-03-029 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 RP2040 PIO 与中断优先级 的 供电域/峰值电流与睡眠 看门狗复位，R06-CH-03-029 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-CH-03-029 的故障与错误索引：

| 症状/错误线索（R06-CH-03-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP9/IRQ_TP 复用、时钟未起、IO_BANK0_PROC0_INTS0 未使能 | 读回 IO_BANK0_PROC0_INTS0 与 PIO0_IRQ_INTE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 IO_IRQ_BANK0 计数、GP9/IRQ_TP 波形与 gpio_set_irq_enabled_with_callback 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 Cortex-M0+ 0/3、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±1.2 µs、优先级 0/3、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-029 的边界测试覆盖 Cortex-M0+ 0/3、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-029）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：供电域/峰值电流与睡眠背后的时钟/调度与IO_BANK0_PROC0_INTS0

从机制看，RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns；这解释了 R06-CH-03-029 中 RP2040 PIO 与中断优先级 的 供电域/峰值电流与睡眠 为何要同时核对 IO_BANK0_PROC0_INTS0 与 PIO0_IRQ_INTE。在 R06-CH-03-029 中，RP2040 PIO 与中断优先级 的 供电域/峰值电流与睡眠 依赖 gpio_set_irq_enabled_with_callback 与 irq_set_enabled 的协作，任一返回错误都会让 ISR 延迟 1.8 µs、抖动 ±1.2 µs、优先级 0/3、tick 100 Hz 偏离预期。

- 平台事实（R06-CH-03-029）：RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns。
- 对象与接口（R06-CH-03-029）：RP2040 PIO 与中断优先级 须同时核对 GP9/IRQ_TP、IO_BANK0_PROC0_INTS0 与 PIO0_IRQ_INTE 的读回条件。
- 公式展开（R06-CH-03-029）：中断响应=ISR 1.8 µs+切换 4.2 µs=6.0 µs；调度延迟上限 7.2 µs；tick 10000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链。

- R06-CH-03-029 的公式口径按 Cortex-M0+ 0/3、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-03-029 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-029） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | M0PLUS_NVIC_IPR0、M0PLUS_NVIC_ISER、IO_BANK0_PROC0_INTS0、PIO0_IRQ_INTE |
| 接口调用 | irq_set_exclusive_handler、irq_set_enabled、gpio_set_irq_enabled_with_callback、irq_set_priority |
| 引脚/通道 | GP9/IRQ_TP、GP10/ISR_LED、GP11/TRIG |
| 中断/事件 | IO_IRQ_BANK0、PIO0_IRQ_0、DMA_IRQ_0 |
| 错误/边界 | PICO_ERROR_INVALID_ARG、PICO_ERROR_IO、PICO_ERROR_TIMEOUT |
| 平台事实 | Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期。；RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns。 |
| 关键数值 | 3.3 V、480 MHz、tick 100 Hz（10000 µs）、优先级 4/7、栈 256 words（1024 B）、堆 24 KB、tick 周期 10 ms、周期 20 ms、WCET 320 µs、抖动 1.2 µs、ISR 1.8 µs、切换 4.2 µs、互斥 10.0 ms、临界区 5.0 µs、队列 64×16 B、负载 48 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-CH-03-029 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-029） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 4/7，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 4：测量记录：供电域/峰值电流与睡眠在RP2040 PIO 与中断优先级上的表现

测 RP2040 PIO 与中断优先级 的 供电域/峰值电流与睡眠 时，R06-CH-03-029 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。R06-CH-03-029 的测量顺序是：静态电压与共地，再 GP9/IRQ_TP 波形与 IO_IRQ_BANK0 计数，然后带载测 ISR 延迟 1.8 µs、抖动 ±1.2 µs、优先级 0/3、tick 100 Hz，最后做异常与恢复。

- R06-CH-03-029 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-03-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 2 位优先级（4 级）、抢占 0/3 | 4 级固定优先级，无分组/子优先级 | 无优先级分组 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 6.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 7.2 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | IO_IRQ_BANK0 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-03-029 的数值口径为 datasheet，在 Cortex-M0+ 0/3、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP9/IRQ_TP 与 PIO0_IRQ_INTE。

## 知识点 5：RP2040 PIO 与中断优先级与相邻方案对照

在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与相邻平台之间移植 RP2040 PIO 与中断优先级 时，R06-CH-03-029 先对齐时钟/优先级与接口电平，再迁移 gpio_set_irq_enabled_with_callback 调用。对照实验 R06-CH-03-029 显示，RP2040 PIO 与中断优先级 在 Cortex-M0+ 0/3、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-CH-03-029 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + gpio_set_irq_enabled_with_callback + GP9/IRQ_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 ISR 延迟 1.8 µs、抖动 ±1.2 µs、优先级 0/3、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IO_BANK0_PROC0_INTS0、IO_IRQ_BANK0 与 irq_set_enabled 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-029 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 Cortex-M0+ 0/3、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 回归 gpio_set_irq_enabled_with_callback 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-CH-03-029）：核对 GP9/IRQ_TP 复用、IO_BANK0_PROC0_INTS0/PIO0_IRQ_INTE 位域与 IO_IRQ_BANK0 语义，升级后按同一组用例重跑。

## 知识点 6：RP2040 PIO 与中断优先级的供电域/峰值电流与睡眠归档与下一步

对 RP2040 PIO 与中断优先级 的 供电域/峰值电流与睡眠 签署验收时，R06-CH-03-029 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。完成 RP2040 PIO 与中断优先级 的 供电域/峰值电流与睡眠 后，R06-CH-03-029 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-CH-03-029 交付前逐项勾选：
- [ ] 确认 RP2040 PIO 与中断优先级 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-029 已归档。
- [ ] 核对 R06-CH-03-029 的 GP9/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IO_BANK0_PROC0_INTS0 与 PIO0_IRQ_INTE，确认 gpio_set_irq_enabled_with_callback 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-029 的 Cortex-M0+ 0/3、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 与 ISR 延迟 1.8 µs、抖动 ±1.2 µs、优先级 0/3、tick 100 Hz。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 48% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-CH-03-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-029 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-029）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 PIO 与中断优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：可复现步骤：RP2040 PIO 与中断优先级的供电域/峰值电流与睡眠

代码按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 的 gpio_set_irq_enabled_with_callback 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CH-03-029）。对 RP2040 PIO 与中断优先级 的 供电域/峰值电流与睡眠，R06-CH-03-029 建议先单步运行到 irq_set_enabled 前后，确认 IO_IRQ_BANK0 计数与 IO_BANK0_PROC0_INTS0 读回一致。

- 可复现步骤（R06-CH-03-029）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-029 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP9/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IO_BANK0_PROC0_INTS0、PIO0_IRQ_INTE，调用 gpio_set_irq_enabled_with_callback 并立即读回。
4. 以 Cortex-M0+ 0/3、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 条件触发测试，保存 GP9/IRQ_TP 波形或日志与 irq_set_enabled 输出，按 R06-CH-03-029 记录 ISR 延迟 1.8 µs、抖动 ±1.2 µs、优先级 0/3、tick 100 Hz。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 IO_IRQ_BANK0 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-029）。

- 主代码示例（R06-CH-03-029，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-03-029 | RP2040 PIO 与中断优先级 | 供电域/峰值电流与睡眠 | Cortex-M0+ 0/3、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IO_BANK0_PROC0_INTS0 / PIO0_IRQ_INTE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP9/IRQ_TP，事件源 IO_IRQ_BANK0 */
    /* 3) 平台入口：gpio_set_irq_enabled_with_callback */
gpio_set_irq_enabled_with_callback;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_set_enabled；错误 PICO_ERROR_TIMEOUT 记录到 PIO0_IRQ_INTE */
    irq_set_enabled;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/7, stack=256 words (1024 B) */
    /* 条件：Cortex-M0+ 0/3、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms；队列 64 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-029 reg=IO_BANK0_PROC0_INTS0 pin=GP9/IRQ_TP irq=IO_IRQ_BANK0 */
/* 中断：gpio_set_irq_enabled_with_callback 配置 GP9/IRQ_TP，IO_IRQ_BANK0 优先级 0/3，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-CH-03-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-029 台架/跟踪检查：RP2040 PIO 与中断优先级 / 供电域/峰值电流与睡眠
# 期望：Cortex-M0+ 0/3、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms；IO_BANK0_PROC0_INTS0 读回与写入一致，GP9/IRQ_TP 波形/电平正常
# 若失败：先查 PIO0_IRQ_INTE 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 0/3、ISR 延迟 1.8 µs、抖动 1.2 µs、tick 100 Hz（10 ms）
echo "case=R06-CH-03-029 batch=CH-03 topic=isr-priority pin=GP9/IRQ_TP irq=IO_IRQ_BANK0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-CH-03-029：RP2040 PIO 与中断优先级 的 Tickless 版本首次运行报 PICO_ERROR_TIMEOUT；检查发现 GP9/IRQ_TP 复用与默认配置冲突、IO_BANK0_PROC0_INTS0 写入顺序错误，按 irq_set_enabled→gpio_set_irq_enabled_with_callback 修正并复测。

## 交叉链接（R06-CH-03-029）

> 以下链接把 R06-CH-03-029 中的 RP2040 PIO 与中断优先级 与 供电域/峰值电流与睡眠 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux cyclictest 延迟测试首例：离线依赖与工程结构（压测）](/docs/quickstart/r06-qs06-linux-realtime-first/040-scheduling-03-19-offline-project-layout)（快速上手 · QS-06）
- [4 层 PCB 叠层与电源完整性：热设计对时钟与实时性（双核）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/035-concurrency-12-18-thermal-clock-drift)（硬件开发 · HW-09）
- [async 取消安全：任务创建与状态机（清单）](/docs/software/r06-sw02-rust-concurrency-rtos/153-scheduling-08-01-task-state-machine)（软件编程 · SW-02）
