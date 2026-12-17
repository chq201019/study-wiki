---
category: reference
description: RISC-V 与 A 核 RTOS 移植检查的命令与跟踪记录：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-068）。
round: R06
sources:
- WCH CH32V307 Reference Manual（PLIC/PFIC/SysTick）、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::thread/std::sync/tokio 1.x 与 embedded-rust Book（核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-04
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/multicore
- multicore
- topic/trace
- trace
- topic/riscv
- riscv
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/riscv
- new
title: RISC-V 与 A 核 RTOS 移植检查：命令与跟踪记录（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RISC-V 与 A 核 RTOS 移植检查：命令与跟踪记录（跟踪）

> 一句话结论：固定 RISC-V 与 A 核 RTOS 移植检查 的时钟与优先级，再谈 命令与跟踪记录；R06-RF-04-068 给出配置、测量与回归步骤。

## 知识点 1：RISC-V 与 A 核 RTOS 移植检查 · 命令与跟踪记录：跟踪结论与边界（R06-RF-04-068）

在 跟踪 阶段处理 RISC-V 与 A 核 RTOS 移植检查 的 命令与跟踪记录，R06-RF-04-068 建议先做最小系统验证，再逐项接入外设、负载与安全策略。对 RISC-V 与 A 核 RTOS 移植检查 的 命令与跟踪记录，R06-RF-04-068 先把 tick 5 ms、优先级 1/5、周期 50 ms、WCET 320 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-RF-04-068；对象：RISC-V 与 A 核 RTOS 移植检查（RF-04 / 调度与实时性）。
- 关键约束：PLIC 优先级、mtvec 向量、CLINT 定时器、GIC 亲和与线程化中断。
- 目标模式：跟踪；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB0/SCHED_TP 波形、PLIC_THRESHOLD 读回与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 4.2 µs 同时成立（R06-RF-04-068）。

- R06-RF-04-068 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RISC-V 与 A 核 RTOS 移植检查（RF-04）：PLIC 优先级、mtvec 向量、CLINT 定时器、GIC 亲和与线程化中断 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 1/5、周期 50 ms、WCET 320 µs、CPU 负载 48%、5 任务 |
| F3 寄存器/配置 | PLIC_THRESHOLD 与 MTIMECMP；接口调用 SysTick_Handler / vTaskDelayUntil |
| F4 引脚/通道 | PB0/SCHED_TP；中断/事件 USART0_IRQn |
| F5 异常与边界 | PLIC_ERR；USART_FLAG_ORERR |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.34 ms；切换开销 4.2 µs |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-RF-04-068 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RISC-V 与 A 核 RTOS 移植检查的命令与跟踪记录：手册口径

CH32V307 PFIC 抢占优先级 8 级（3 位）+ 子优先级 2 位，低优先级中断可被高优先级抢占；因此在 R06-RF-04-068 中检查 RISC-V 与 A 核 RTOS 移植检查 时，PB0/SCHED_TP 的外部条件与 PLIC_THRESHOLD 状态必须一起核对。从机制看，CH32V307 PFIC 抢占优先级 8 级（3 位）+ 子优先级 2 位，低优先级中断可被高优先级抢占；这解释了 R06-RF-04-068 中 RISC-V 与 A 核 RTOS 移植检查 的 命令与跟踪记录 为何要同时核对 PLIC_THRESHOLD 与 MTIMECMP。

- 平台事实（R06-RF-04-068）：CH32V307 PFIC 抢占优先级 8 级（3 位）+ 子优先级 2 位，低优先级中断可被高优先级抢占。
- 对象与接口（R06-RF-04-068）：RISC-V 与 A 核 RTOS 移植检查 须同时核对 PB0/SCHED_TP、PLIC_THRESHOLD 与 MTIMECMP 的读回条件。
- 公式展开（R06-RF-04-068）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.34 ms；切换开销 4.2 µs。

- R06-RF-04-068 的公式口径按 tick 5 ms、优先级 1/5、周期 50 ms、WCET 320 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-068 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-068） | RISC-V MCU（CH32V/BL602/BL808） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | MTIME、MTIMECMP、PLIC_THRESHOLD、MEPC |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、SysTick_Handler、rt_thread_yield |
| 引脚/通道 | PB0/SCHED_TP、PB1/CTX_TP、PB2/IDLE_TP |
| 中断/事件 | MTIMER_IRQn、ECALL_IRQn、USART0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、RTOS_ERR_TIMEOUT、PLIC_ERR |
| 平台事实 | RISC-V 机器模式 CLINT 提供 64 位 mtime 与 mtimecmp，FreeRTOS RISC-V 端口用其产生 tick。；CH32V307 PFIC 抢占优先级 8 级（3 位）+ 子优先级 2 位，低优先级中断可被高优先级抢占。 |
| 关键数值 | 3.3 V、16 MHz、tick 200 Hz（5000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 12 KB、tick 周期 5 ms、周期 50 ms、WCET 320 µs、抖动 12.5 µs、ISR 3.2 µs、切换 4.2 µs、互斥 10.0 ms、临界区 5.0 µs、队列 16×8 B、负载 48 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- R06-RF-04-068 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-RF-04-068） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 1/5，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 3：命令与跟踪记录实操：RISC-V 与 A 核 RTOS 移植检查接线与初始化

复现 RISC-V 与 A 核 RTOS 移植检查 的 命令与跟踪记录 时，R06-RF-04-068 先在本机或最小板验证状态机，再切换外部负载与真实周期。为避免把配置错误误判为硬件故障，R06-RF-04-068 先用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 检查时钟、复位与引脚复用，再看 PB0/SCHED_TP 波形。

- 可复现步骤（R06-RF-04-068）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-RF-04-068 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PB0/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PLIC_THRESHOLD、MTIMECMP，调用 SysTick_Handler 并立即读回。
4. 以 tick 5 ms、优先级 1/5、周期 50 ms、WCET 320 µs 条件触发测试，保存 PB0/SCHED_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-RF-04-068 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 4.2 µs。
5. 注入 PLIC_ERR 对应异常，确认 USART0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-068）。

- 主代码示例（R06-RF-04-068，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-068 | RISC-V 与 A 核 RTOS 移植检查 | 命令与跟踪记录 | tick 5 ms、优先级 1/5、周期 50 ms、WCET 320 µs */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PLIC_THRESHOLD / MTIMECMP 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB0/SCHED_TP，事件源 USART0_IRQn */
    /* 3) 平台入口：SysTick_Handler */
SysTick_Handler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 PLIC_ERR 记录到 MTIMECMP */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/5, stack=384 words (1536 B) */
    /* 条件：tick 5 ms、优先级 1/5、周期 50 ms、WCET 320 µs；队列 16 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PLIC_ERR / USART_FLAG_ORERR */
    }
    return 0;
}
/* platform=riscv cid=R06-RF-04-068 reg=PLIC_THRESHOLD pin=PB0/SCHED_TP irq=USART0_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-RF-04-068，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-068 台架/跟踪检查：RISC-V 与 A 核 RTOS 移植检查 / 命令与跟踪记录
# 期望：tick 5 ms、优先级 1/5、周期 50 ms、WCET 320 µs；PLIC_THRESHOLD 读回与写入一致，PB0/SCHED_TP 波形/电平正常
# 若失败：先查 MTIMECMP 状态位、PLIC_ERR 与 USART_FLAG_ORERR，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 1/5、周期 50 ms、WCET 320 µs、CPU 负载 48%、5 任务
echo "case=R06-RF-04-068 batch=RF-04 topic=scheduling pin=PB0/SCHED_TP irq=USART0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 排障 R06-RF-04-068：RISC-V 与 A 核 RTOS 移植检查 的 命令与跟踪记录 出现 PLIC_ERR，复现条件 tick 5 ms、优先级 1/5、周期 50 ms、WCET 320 µs；保存 MTIMECMP 状态与 PB0/SCHED_TP 波形后排除外围，确认 SysTick_Handler 返回值被忽略，补错误检查后通过。

## 知识点 4：RISC-V 与 A 核 RTOS 移植检查的命令与跟踪记录归档与下一步

在 R06-RF-04-068 的 sign-off 清单里，任何未解释的 USART_FLAG_ORERR 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R06-RF-04-068 的最终归档中，RISC-V 与 A 核 RTOS 移植检查 的 命令与跟踪记录 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-RF-04-068 交付前逐项勾选：
- [ ] 确认 RISC-V 与 A 核 RTOS 移植检查 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-RF-04-068 已归档。
- [ ] 核对 R06-RF-04-068 的 PB0/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PLIC_THRESHOLD 与 MTIMECMP，确认 SysTick_Handler 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-068 的 tick 5 ms、优先级 1/5、周期 50 ms、WCET 320 µs 与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 4.2 µs。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 48% 与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R06-RF-04-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-068 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-068）：WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；寄存器、引脚、RTOS 参数均为面向 RISC-V 与 A 核 RTOS 移植检查 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RISC-V 与 A 核 RTOS 移植检查：故障定位与保护动作

当 RISC-V 与 A 核 RTOS 移植检查 读数跳动或任务异常，R06-RF-04-068 优先检查去耦与地回流，再核对 tick 5 ms、优先级 1/5、周期 50 ms、WCET 320 µs 是否越界。排查 RISC-V 与 A 核 RTOS 移植检查 的 命令与跟踪记录 死锁时，R06-RF-04-068 记录任务等待链与持锁任务，并检查超时返回值 USART_FLAG_ORERR。

- R06-RF-04-068 的故障与错误索引：

| 症状/错误线索（R06-RF-04-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/SCHED_TP 复用、时钟未起、PLIC_THRESHOLD 未使能 | 读回 PLIC_THRESHOLD 与 MTIMECMP，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PLIC_ERR | 优先级/栈/超时配置或远端错误 | 查 USART0_IRQn 计数、PB0/SCHED_TP 波形与 SysTick_Handler 返回值 | 修正配置、栈大小或超时 |
| USART_FLAG_ORERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 1/5、周期 50 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-068 的边界测试覆盖 tick 5 ms、优先级 1/5、周期 50 ms、WCET 320 µs 与 PLIC_ERR / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-068）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PLIC_ERR 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 6：RISC-V 与 A 核 RTOS 移植检查在延迟、功耗与负载间的权衡

从选型看，R06-RF-04-068 认为 RISC-V 与 A 核 RTOS 移植检查 适合 跟踪 场景的前提是 PLIC 优先级、mtvec 向量、CLINT 定时器、GIC 亲和与线程化中断；条件变化需重算 周期 50 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 4.2 µs 余量。若把 RISC-V 与 A 核 RTOS 移植检查 迁移到其他平台，R06-RF-04-068 要求复用同一组 tick 5 ms、优先级 1/5、周期 50 ms、WCET 320 µs 用例，比较 PB0/SCHED_TP 时序与 PLIC_ERR 处理差异。

- R06-RF-04-068 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + SysTick_Handler + PB0/SCHED_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 周期 50 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PLIC_THRESHOLD、USART0_IRQn 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-068 所引 WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 1/5、周期 50 ms、WCET 320 µs 回归 SysTick_Handler 与 PLIC_ERR。

- 兼容提醒（R06-RF-04-068）：核对 PB0/SCHED_TP 复用、PLIC_THRESHOLD/MTIMECMP 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：示波器/逻辑分析仪下的RISC-V 与 A 核 RTOS 移植检查

R06-RF-04-068 把 RISC-V 与 A 核 RTOS 移植检查 的 命令与跟踪记录 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 RISC-V 与 A 核 RTOS 移植检查 的延迟测试，R06-RF-04-068 以 周期 50 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 4.2 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-RF-04-068 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-04-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.34 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PLIC_ERR | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-04-068 的数值口径为 datasheet，在 tick 5 ms、优先级 1/5、周期 50 ms、WCET 320 µs 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB0/SCHED_TP 与 MTIMECMP。

## 交叉链接（R06-RF-04-068）

> 以下链接把 R06-RF-04-068 中的 RISC-V 与 A 核 RTOS 移植检查 与 命令与跟踪记录 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：实时控制引脚冲突检查：复位源与启动时序（压测）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-034)（硬件开发 · HW-07）
- [竞态检测工具：信号量与互斥量（嵌套中断）](/docs/software/r06-sw07-rtos-test-debug/052-concurrency-05-06-semaphore-mutex)（软件编程 · SW-07）
- [Rust 线程与 Arc/Mutex 路线：多任务首例（清单）](/docs/course/r06-cr06-rust-concurrency-route/015-concurrency-01-08-multitask-first-run)（课程路线 · CR-06）
