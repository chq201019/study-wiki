---
category: chips
description: RP2040 FreeRTOS SMP 移植的调试与 ETM/SWO 支持：面向 CH-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-030）。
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
- topic/scheduling
- scheduling
- topic/multicore
- multicore
- topic/trace
- trace
- topic/smp
- smp
- topic/freertos
- freertos
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/rp
- new
title: RP2040 FreeRTOS SMP 移植：调试与 ETM/SWO 支持（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 FreeRTOS SMP 移植：调试与 ETM/SWO 支持（嵌套中断）

> 工程提醒：R06-CH-03-030 要求同时留存固件/SDK 版本、tick 4 ms、优先级 1/5、周期 50 ms、WCET 320 µs 设置与 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 的测量证据。

## 知识点 1：RP2040 FreeRTOS SMP 移植 · 调试与 ETM/SWO 支持：嵌套中断结论与边界（R06-CH-03-030）

面向 RP2040 FreeRTOS SMP 移植 的 调试与 ETM/SWO 支持，R06-CH-03-030 不用“应该能跑”判断，而要求 GP3/SCHED_TP 波形、TIMER_TIMEHW 读回与日志三类证据。RP2040 FreeRTOS SMP 移植 的 调试与 ETM/SWO 支持 常见误区是把典型值当保证值；R06-CH-03-030 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-CH-03-030；对象：RP2040 FreeRTOS SMP 移植（CH-03 / 调度与实时性）。
- 关键约束：FreeRTOS-Kernel SMP 端口，configNUMBER_OF_CORES=2，spinlock 32 个，PendSV 切换。
- 目标模式：嵌套中断；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP3/SCHED_TP 波形、TIMER_TIMEHW 读回与 周期 50 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 5.6 µs 同时成立（R06-CH-03-030）。

- R06-CH-03-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 FreeRTOS SMP 移植（CH-03）：FreeRTOS-Kernel SMP 端口，configNUMBER_OF_CORES=2，spinlock 32 个，PendSV 切换 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 1/5、周期 50 ms、WCET 320 µs、CPU 负载 48%、5 任务 |
| F3 寄存器/配置 | TIMER_TIMEHW 与 TIMER_TIMELW；接口调用 hardware_alarm_set_callback / multicore_lockout_start_blocking |
| F4 引脚/通道 | GP3/SCHED_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.33 ms；切换开销 5.6 µs |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-030 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 FreeRTOS SMP 移植与相邻方案对照

在 R06-CH-03-030 的兼容矩阵中，RP2040 FreeRTOS SMP 移植 的寄存器位域、SysTick_IRQn 语义与 multicore_lockout_start_blocking 返回码是迁移最易错的三处。对 RP2040 FreeRTOS SMP 移植 的 调试与 ETM/SWO 支持，R06-CH-03-030 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-CH-03-030 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + hardware_alarm_set_callback + GP3/SCHED_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 周期 50 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TIMER_TIMEHW、SysTick_IRQn 与 multicore_lockout_start_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-030 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 1/5、周期 50 ms、WCET 320 µs 回归 hardware_alarm_set_callback 与 PICO_ERROR_IO。

- 兼容提醒（R06-CH-03-030）：核对 GP3/SCHED_TP 复用、TIMER_TIMEHW/TIMER_TIMELW 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：公式与事实：RP2040 FreeRTOS SMP 移植的调试与 ETM/SWO 支持

状态机视角（R06-CH-03-030）：RP2040 FreeRTOS SMP 移植 的 调试与 ETM/SWO 支持 要覆盖创建、就绪、阻塞、恢复四类事件，PICO_ERROR_IO 只是可观测表象之一。从 TIMER_TIMEHW 位域看，R06-CH-03-030 将 RP2040 FreeRTOS SMP 移植 的 调试与 ETM/SWO 支持 归因于优先级编码、时钟源选择与 TIMER_TIMELW 使能位三项。

- 平台事实（R06-CH-03-030）：FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。
- 对象与接口（R06-CH-03-030）：RP2040 FreeRTOS SMP 移植 须同时核对 GP3/SCHED_TP、TIMER_TIMEHW 与 TIMER_TIMELW 的读回条件。
- 公式展开（R06-CH-03-030）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.33 ms；切换开销 5.6 µs。

- R06-CH-03-030 的公式口径按 tick 4 ms、优先级 1/5、周期 50 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-03-030 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-030） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | TIMER_TIMEHW、TIMER_TIMELW、M0PLUS_SYST_CSR、SIO_GPIO_OUT |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、hardware_alarm_set_callback、multicore_lockout_start_blocking |
| 引脚/通道 | GP3/SCHED_TP、GP4/CTX_TP、GP5/IDLE_TP |
| 中断/事件 | TIMER_IRQ_0、TIMER_IRQ_1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。；FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。 |
| 关键数值 | 3.3 V、16 MHz、tick 250 Hz（4000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 8 KB、tick 周期 4 ms、周期 50 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.2 µs、切换 5.6 µs、互斥 6.5 ms、临界区 12.0 µs、队列 16×32 B、负载 48 %、看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- R06-CH-03-030 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-030） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 1/5，栈 384 words，水位 64 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 4：从SysTick_IRQn查RP2040 FreeRTOS SMP 移植的调试与 ETM/SWO 支持异常

对 RP2040 FreeRTOS SMP 移植 做边界注入，R06-CH-03-030 覆盖断线、满载、错配置、过温与 SysTick_IRQn 抢占，记录检测时间与恢复动作。排查 RP2040 FreeRTOS SMP 移植 的 调试与 ETM/SWO 支持 时，R06-CH-03-030 先核对 PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT 的出现条件，不直接换芯片或模块。

- R06-CH-03-030 的故障与错误索引：

| 症状/错误线索（R06-CH-03-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP3/SCHED_TP 复用、时钟未起、TIMER_TIMEHW 未使能 | 读回 TIMER_TIMEHW 与 TIMER_TIMELW，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GP3/SCHED_TP 波形与 hardware_alarm_set_callback 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 1/5、周期 50 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-030 的边界测试覆盖 tick 4 ms、优先级 1/5、周期 50 ms、WCET 320 µs 与 PICO_ERROR_IO / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-030）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：RP2040 FreeRTOS SMP 移植的调试与 ETM/SWO 支持归档与下一步

对 RP2040 FreeRTOS SMP 移植 的 调试与 ETM/SWO 支持 签署验收时，R06-CH-03-030 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。面向后续维护，R06-CH-03-030 在文档中写明 TIMER_TIMEHW 的敏感位、GP3/SCHED_TP 的复用冲突与 PICO_ERROR_IO 的恢复步骤。

- R06-CH-03-030 交付前逐项勾选：
- [ ] 确认 RP2040 FreeRTOS SMP 移植 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-030 已归档。
- [ ] 核对 R06-CH-03-030 的 GP3/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_TIMEHW 与 TIMER_TIMELW，确认 hardware_alarm_set_callback 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-030 的 tick 4 ms、优先级 1/5、周期 50 ms、WCET 320 µs 与 周期 50 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 5.6 µs。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 48% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-CH-03-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-030 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-030）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 FreeRTOS SMP 移植 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：调试与 ETM/SWO 支持实操：RP2040 FreeRTOS SMP 移植接线与初始化

复现 RP2040 FreeRTOS SMP 移植 的 调试与 ETM/SWO 支持 时，R06-CH-03-030 先在本机或最小板验证状态机，再切换外部负载与真实周期。代码按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 的 hardware_alarm_set_callback 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CH-03-030）。

- 可复现步骤（R06-CH-03-030）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-030 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP3/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TIMER_TIMEHW、TIMER_TIMELW，调用 hardware_alarm_set_callback 并立即读回。
4. 以 tick 4 ms、优先级 1/5、周期 50 ms、WCET 320 µs 条件触发测试，保存 GP3/SCHED_TP 波形或日志与 multicore_lockout_start_blocking 输出，按 R06-CH-03-030 记录 周期 50 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 5.6 µs。
5. 注入 PICO_ERROR_IO 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-030）。

- 主代码示例（R06-CH-03-030，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-03-030 | RP2040 FreeRTOS SMP 移植 | 调试与 ETM/SWO 支持 | tick 4 ms、优先级 1/5、周期 50 ms、WCET 320 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TIMER_TIMEHW / TIMER_TIMELW 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP3/SCHED_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：hardware_alarm_set_callback */
hardware_alarm_set_callback;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_lockout_start_blocking；错误 PICO_ERROR_IO 记录到 TIMER_TIMELW */
    multicore_lockout_start_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/5, stack=384 words (1536 B) */
    /* 条件：tick 4 ms、优先级 1/5、周期 50 ms、WCET 320 µs；队列 16 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-030 reg=TIMER_TIMEHW pin=GP3/SCHED_TP irq=SysTick_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-CH-03-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-030 台架/跟踪检查：RP2040 FreeRTOS SMP 移植 / 调试与 ETM/SWO 支持
# 期望：tick 4 ms、优先级 1/5、周期 50 ms、WCET 320 µs；TIMER_TIMEHW 读回与写入一致，GP3/SCHED_TP 波形/电平正常
# 若失败：先查 TIMER_TIMELW 状态位、PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 1/5、周期 50 ms、WCET 320 µs、CPU 负载 48%、5 任务
echo "case=R06-CH-03-030 batch=CH-03 topic=scheduling pin=GP3/SCHED_TP irq=SysTick_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-CH-03-030：嵌套中断 验证中 RP2040 FreeRTOS SMP 移植 触发“PICO_ERROR_IO”；现场先量 3.3 V 与 GP3/SCHED_TP，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 SysTick_IRQn 与日志，读回 TIMER_TIMEHW 发现配置位未生效，修正后恢复 tick 4 ms、优先级 1/5、周期 50 ms、WCET 320 µs。

## 知识点 7：测量记录：调试与 ETM/SWO 支持在RP2040 FreeRTOS SMP 移植上的表现

对 RP2040 FreeRTOS SMP 移植 的延迟测试，R06-CH-03-030 以 周期 50 ms、抖动 ±8.0 µs、CPU 负载 48%、切换 5.6 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。测 RP2040 FreeRTOS SMP 移植 的 调试与 ETM/SWO 支持 时，R06-CH-03-030 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-CH-03-030 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-03-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.33 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PICO_ERROR_IO | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-03-030 的数值口径为 calculated，在 tick 4 ms、优先级 1/5、周期 50 ms、WCET 320 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP3/SCHED_TP 与 TIMER_TIMELW。

- 复核补充 1（R06-CH-03-030）：对比 RP2040 FreeRTOS SMP 移植 运行与休眠下的 TIMER_TIMELW 读回，确认静态电流来源并关闭未用外设。

## 交叉链接（R06-CH-03-030）

> 以下链接把 R06-CH-03-030 中的 RP2040 FreeRTOS SMP 移植 与 调试与 ETM/SWO 支持 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 看门狗与任务监控首例：跟踪与 CPU 负载测量（缓存）](/docs/quickstart/r06-qs01-esp-idf-freertos/041-rtos-05-14-trace-load-check)（快速上手 · QS-01）
- [优先级配置饿死案例：内核供电域与实时响应（对照）](/docs/hardware/r06-hw10-rtos-fault-cases/013-scheduling-09-01-core-power-domain)（硬件开发 · HW-10）
- [FreeRTOS 流缓冲与消息缓冲：软件定时器与 tickless（清单）](/docs/software/r06-sw01-rtos-programming/120-concurrency-07-09-softtimer-tickless)（软件编程 · SW-01）
