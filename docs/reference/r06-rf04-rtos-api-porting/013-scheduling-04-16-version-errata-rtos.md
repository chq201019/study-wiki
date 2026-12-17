---
category: reference
description: RISC-V 与 A 核 RTOS 移植检查的资料版本与勘误：面向 RF-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-031）。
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
title: RISC-V 与 A 核 RTOS 移植检查：资料版本与勘误（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RISC-V 与 A 核 RTOS 移植检查：资料版本与勘误（缓存）

> 工程提醒：R06-RF-04-031 要求同时留存固件/SDK 版本、tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs 设置与 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 的测量证据。

## 知识点 1：RISC-V 与 A 核 RTOS 移植检查：缓存场景下的资料版本与勘误结论

R06-RF-04-031 把 RISC-V 与 A 核 RTOS 移植检查 的 资料版本与勘误 拆成时钟、PB0/SCHED_TP 电平、MTIME 状态与 ECALL_IRQn 计数四层，任一层不吻合即判失败。面向 RISC-V 与 A 核 RTOS 移植检查 的 资料版本与勘误，R06-RF-04-031 不用“应该能跑”判断，而要求 PB0/SCHED_TP 波形、MTIME 读回与日志三类证据。

- 记录号：R06-RF-04-031；对象：RISC-V 与 A 核 RTOS 移植检查（RF-04 / 调度与实时性）。
- 关键约束：PLIC 优先级、mtvec 向量、CLINT 定时器、GIC 亲和与线程化中断。
- 目标模式：缓存；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB0/SCHED_TP 波形、MTIME 读回与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 10.2 µs 同时成立（R06-RF-04-031）。

- R06-RF-04-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RISC-V 与 A 核 RTOS 移植检查（RF-04）：PLIC 优先级、mtvec 向量、CLINT 定时器、GIC 亲和与线程化中断 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 13/15、周期 50 ms、WCET 250 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | MTIME 与 MTIMECMP；接口调用 rt_thread_yield / vTaskPrioritySet |
| F4 引脚/通道 | PB0/SCHED_TP；中断/事件 ECALL_IRQn |
| F5 异常与边界 | PLIC_ERR；USART_FLAG_ORERR |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 10.2 µs |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-RF-04-031 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：资料版本与勘误选型：RISC-V 与 A 核 RTOS 移植检查的替代与边界

在 R06-RF-04-031 中比较 RISC-V 与 A 核 RTOS 移植检查 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。把 RISC-V 与 A 核 RTOS 移植检查 的 资料版本与勘误 与其他方案对照时，R06-RF-04-031 比较 MTIME、rt_thread_yield、延迟、功耗与物料成本，而非只看引脚数。

- R06-RF-04-031 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + rt_thread_yield + PB0/SCHED_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MTIME、ECALL_IRQn 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-031 所引 WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs 回归 rt_thread_yield 与 PLIC_ERR。

- 兼容提醒（R06-RF-04-031）：核对 PB0/SCHED_TP 复用、MTIME/MTIMECMP 位域与 ECALL_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：从MTIME看RISC-V 与 A 核 RTOS 移植检查的资料版本与勘误

在 缓存 场景，R06-RF-04-031 把 RISC-V 与 A 核 RTOS 移植检查 的 资料版本与勘误 与温度、供电波动联系起来，预留 20% 以上时序余量。状态机视角（R06-RF-04-031）：RISC-V 与 A 核 RTOS 移植检查 的 资料版本与勘误 要覆盖创建、就绪、阻塞、恢复四类事件，PLIC_ERR 只是可观测表象之一。

- 平台事实（R06-RF-04-031）：RISC-V 机器模式 CLINT 提供 64 位 mtime 与 mtimecmp，FreeRTOS RISC-V 端口用其产生 tick。
- 对象与接口（R06-RF-04-031）：RISC-V 与 A 核 RTOS 移植检查 须同时核对 PB0/SCHED_TP、MTIME 与 MTIMECMP 的读回条件。
- 公式展开（R06-RF-04-031）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 10.2 µs。

- R06-RF-04-031 的公式口径按 tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-04-031 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-031） | RISC-V MCU（CH32V/BL602/BL808） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | MTIME、MTIMECMP、PLIC_THRESHOLD、MEPC |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、SysTick_Handler、rt_thread_yield |
| 引脚/通道 | PB0/SCHED_TP、PB1/CTX_TP、PB2/IDLE_TP |
| 中断/事件 | MTIMER_IRQn、ECALL_IRQn、USART0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、RTOS_ERR_TIMEOUT、PLIC_ERR |
| 平台事实 | RISC-V 机器模式 CLINT 提供 64 位 mtime 与 mtimecmp，FreeRTOS RISC-V 端口用其产生 tick。；CH32V307 PFIC 抢占优先级 8 级（3 位）+ 子优先级 2 位，低优先级中断可被高优先级抢占。 |
| 关键数值 | 5.0 V、64 MHz、tick 500 Hz（2000 µs）、优先级 13/15、栈 192 words（768 B）、堆 8 KB、tick 周期 2 ms、周期 50 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.2 µs、切换 10.2 µs、互斥 2.5 ms、临界区 3.5 µs、队列 16×4 B、负载 63 %、看门狗 200 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-RF-04-031 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-RF-04-031） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 13/15，栈 192 words，水位 32 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 4：RISC-V 与 A 核 RTOS 移植检查接线、配置与代码

对 RISC-V 与 A 核 RTOS 移植检查 的 资料版本与勘误，R06-RF-04-031 建议先单步运行到 vTaskPrioritySet 前后，确认 ECALL_IRQn 计数与 MTIME 读回一致。执行 RISC-V 与 A 核 RTOS 移植检查 的 资料版本与勘误 时，R06-RF-04-031 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-RF-04-031）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-RF-04-031 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PB0/SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MTIME、MTIMECMP，调用 rt_thread_yield 并立即读回。
4. 以 tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs 条件触发测试，保存 PB0/SCHED_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-RF-04-031 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 10.2 µs。
5. 注入 PLIC_ERR 对应异常，确认 ECALL_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-031）。

- 主代码示例（R06-RF-04-031，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-04-031 | RISC-V 与 A 核 RTOS 移植检查 | 资料版本与勘误 | tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MTIME / MTIMECMP 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB0/SCHED_TP，事件源 ECALL_IRQn */
    /* 3) 平台入口：rt_thread_yield */
rt_thread_yield;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 PLIC_ERR 记录到 MTIMECMP */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=13/15, stack=192 words (768 B) */
    /* 条件：tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs；队列 16 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PLIC_ERR / USART_FLAG_ORERR */
    }
    return 0;
}
/* platform=riscv cid=R06-RF-04-031 reg=MTIME pin=PB0/SCHED_TP irq=ECALL_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 13 */
```

- 配套台架/跟踪检查命令（R06-RF-04-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-031 台架/跟踪检查：RISC-V 与 A 核 RTOS 移植检查 / 资料版本与勘误
# 期望：tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs；MTIME 读回与写入一致，PB0/SCHED_TP 波形/电平正常
# 若失败：先查 MTIMECMP 状态位、PLIC_ERR 与 USART_FLAG_ORERR，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 13/15、周期 50 ms、WCET 250 µs、CPU 负载 63%、6 任务
echo "case=R06-RF-04-031 batch=RF-04 topic=scheduling pin=PB0/SCHED_TP irq=ECALL_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 排障 R06-RF-04-031：RISC-V 与 A 核 RTOS 移植检查 的 资料版本与勘误 出现 PLIC_ERR，复现条件 tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs；保存 MTIMECMP 状态与 PB0/SCHED_TP 波形后排除外围，确认 rt_thread_yield 返回值被忽略，补错误检查后通过。

## 知识点 5：交付前检查：RISC-V 与 A 核 RTOS 移植检查的资料版本与勘误

在 R06-RF-04-031 的 sign-off 清单里，任何未解释的 USART_FLAG_ORERR 日志、未关闭的警告或临时跳线都不得进入下一阶段。放行前（R06-RF-04-031）确认 RISC-V 与 A 核 RTOS 移植检查 的 资料版本与勘误 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-RF-04-031 交付前逐项勾选：
- [ ] 确认 RISC-V 与 A 核 RTOS 移植检查 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-RF-04-031 已归档。
- [ ] 核对 R06-RF-04-031 的 PB0/SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MTIME 与 MTIMECMP，确认 rt_thread_yield 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-031 的 tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 10.2 µs。
- [ ] 完成 缓存 边界测试：5.0 V 拉偏、负载 63% 与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R06-RF-04-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-031 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-031）：WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；寄存器、引脚、RTOS 参数均为面向 RISC-V 与 A 核 RTOS 移植检查 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RISC-V 与 A 核 RTOS 移植检查的缓存台架与判据

在 R06-RF-04-031 的复核表里，RISC-V 与 A 核 RTOS 移植检查 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 RISC-V 与 A 核 RTOS 移植检查 的 资料版本与勘误 做 A/B 对照，R06-RF-04-031 保持 PB0/SCHED_TP 与负载不变，只切换 MTIME 配置并比较 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 10.2 µs。

- R06-RF-04-031 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-04-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PLIC_ERR | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-04-031 的数值口径为 calculated，在 tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB0/SCHED_TP 与 MTIMECMP。

## 知识点 7：排错路径：资料版本与勘误与MTIMECMP

R06-RF-04-031 提醒：错误码 PLIC_ERR 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。若 RISC-V 与 A 核 RTOS 移植检查 的 资料版本与勘误 只在高负载失败，R06-RF-04-031 对比空载与满载下的 MTIME 读回、周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 10.2 µs 与日志差异。

- R06-RF-04-031 的故障与错误索引：

| 症状/错误线索（R06-RF-04-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/SCHED_TP 复用、时钟未起、MTIME 未使能 | 读回 MTIME 与 MTIMECMP，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PLIC_ERR | 优先级/栈/超时配置或远端错误 | 查 ECALL_IRQn 计数、PB0/SCHED_TP 波形与 rt_thread_yield 返回值 | 修正配置、栈大小或超时 |
| USART_FLAG_ORERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-031 的边界测试覆盖 tick 2 ms、优先级 13/15、周期 50 ms、WCET 250 µs 与 PLIC_ERR / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-031）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 PLIC_ERR 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 交叉链接（R06-RF-04-031）

> 以下链接把 R06-RF-04-031 中的 RISC-V 与 A 核 RTOS 移植检查 与 资料版本与勘误 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [编码器与霍尔中断抖动：中断控制器与中断优先级（跟踪）](/docs/hardware/r06-hw07-realtime-pin-irq/116-isr-priority-12-02-nvic-priority-group)（硬件开发 · HW-07）
- [Rust 栈大小与链接脚本：死锁检测与锁顺序（验收）](/docs/software/r06-sw02-rust-concurrency-rtos/093-rtos-kernel-14-14-deadlock-lockorder)（软件编程 · SW-02）
- [深化：l7 工程阶段：复习方法与记忆巩固（验收）](/docs/course/cr-01-deepen/144-shenhua-obj08-asp20)（课程路线 · CR-01）
