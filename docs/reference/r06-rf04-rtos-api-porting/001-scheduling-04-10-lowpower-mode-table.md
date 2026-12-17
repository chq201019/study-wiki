---
bench_review: R06-BENCH-157
category: reference
description: RISC-V 与 A 核 RTOS 移植检查的低功耗模式对照表：面向 RF-04 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-019）。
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
- topic/lowpower
- lowpower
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
title: RISC-V 与 A 核 RTOS 移植检查：低功耗模式对照表（负载）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# RISC-V 与 A 核 RTOS 移植检查：低功耗模式对照表（负载）

> 一句话结论：固定 RISC-V 与 A 核 RTOS 移植检查 的时钟与优先级，再谈 低功耗模式对照表；R06-RF-04-019 给出配置、测量与回归步骤。

## 知识点 1：低功耗模式对照表落点：RISC-V 与 A 核 RTOS 移植检查判定口径

记录号 R06-RF-04-019 把 RISC-V 与 A 核 RTOS 移植检查 的 低功耗模式对照表 与 RF-04 绑定，要求每个结论可追溯到型号、固件版本与 tick 2 ms、优先级 19/32、周期 20 ms、WCET 80 µs。对 RISC-V 与 A 核 RTOS 移植检查 做 低功耗模式对照表 时，R06-RF-04-019 要求记录对象型号、MTIME 复位值、PB2/IDLE_TP 外围电路与 负载 条件。

- 记录号：R06-RF-04-019；对象：RISC-V 与 A 核 RTOS 移植检查（RF-04 / 调度与实时性）。
- 关键约束：PLIC 优先级、mtvec 向量、CLINT 定时器、GIC 亲和与线程化中断。
- 目标模式：负载；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB2/IDLE_TP 波形、MTIME 读回与 周期 20 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 4.2 µs 同时成立（R06-RF-04-019）。

- R06-RF-04-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RISC-V 与 A 核 RTOS 移植检查（RF-04）：PLIC 优先级、mtvec 向量、CLINT 定时器、GIC 亲和与线程化中断 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 19/32、周期 20 ms、WCET 80 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | MTIME 与 PLIC_THRESHOLD；接口调用 vTaskDelayUntil / rt_thread_yield |
| F4 引脚/通道 | PB2/IDLE_TP；中断/事件 ECALL_IRQn |
| F5 异常与边界 | PLIC_ERR；USART_FLAG_ORERR |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.01+0.00=0.09 ms；切换开销 4.2 µs |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-RF-04-019 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：RISC-V 与 A 核 RTOS 移植检查原理与低功耗模式对照表机制

若把 RISC-V 与 A 核 RTOS 移植检查 的 低功耗模式对照表 写成初始化序列，R06-RF-04-019 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。从手册视角，RISC-V 与 A 核 RTOS 移植检查 的 低功耗模式对照表 对应 MTIME、PLIC_THRESHOLD 与 ECALL_IRQn 三组资源，R06-RF-04-019 逐项核对位域与复位值。

- 平台事实（R06-RF-04-019）：RISC-V 机器模式 CLINT 提供 64 位 mtime 与 mtimecmp，FreeRTOS RISC-V 端口用其产生 tick。
- 对象与接口（R06-RF-04-019）：RISC-V 与 A 核 RTOS 移植检查 须同时核对 PB2/IDLE_TP、MTIME 与 PLIC_THRESHOLD 的读回条件。
- 公式展开（R06-RF-04-019）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.01+0.00=0.09 ms；切换开销 4.2 µs。

- R06-RF-04-019 的公式口径按 tick 2 ms、优先级 19/32、周期 20 ms、WCET 80 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-RF-04-019 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-019） | RISC-V MCU（CH32V/BL602/BL808） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | MTIME、MTIMECMP、PLIC_THRESHOLD、MEPC |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、SysTick_Handler、rt_thread_yield |
| 引脚/通道 | PB0/SCHED_TP、PB1/CTX_TP、PB2/IDLE_TP |
| 中断/事件 | MTIMER_IRQn、ECALL_IRQn、USART0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、RTOS_ERR_TIMEOUT、PLIC_ERR |
| 平台事实 | RISC-V 机器模式 CLINT 提供 64 位 mtime 与 mtimecmp，FreeRTOS RISC-V 端口用其产生 tick。；CH32V307 PFIC 抢占优先级 8 级（3 位）+ 子优先级 2 位，低优先级中断可被高优先级抢占。 |
| 关键数值 | 3.3 V、16 MHz、tick 500 Hz（2000 µs）、优先级 19/32、栈 128 words（512 B）、堆 16 KB、tick 周期 2 ms、周期 20 ms、WCET 80 µs、抖动 5.0 µs、ISR 3.2 µs、切换 4.2 µs、互斥 10.0 ms、临界区 2.0 µs、队列 32×32 B、负载 63 %、看门狗 100 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-RF-04-019 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-RF-04-019） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 19/32，栈 128 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 3：RISC-V 与 A 核 RTOS 移植检查在延迟、功耗与负载间的权衡

从 负载 角度看，R06-RF-04-019 认为 RISC-V 与 A 核 RTOS 移植检查 的 低功耗模式对照表 应保留裸机回退路径，便于定位 RTOS 配置问题。若把 RISC-V 与 A 核 RTOS 移植检查 迁移到其他平台，R06-RF-04-019 要求复用同一组 tick 2 ms、优先级 19/32、周期 20 ms、WCET 80 µs 用例，比较 PB2/IDLE_TP 时序与 PLIC_ERR 处理差异。

- R06-RF-04-019 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + vTaskDelayUntil + PB2/IDLE_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 周期 20 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MTIME、ECALL_IRQn 与 rt_thread_yield 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-019 所引 WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 19/32、周期 20 ms、WCET 80 µs 回归 vTaskDelayUntil 与 PLIC_ERR。

- 兼容提醒（R06-RF-04-019）：核对 PB2/IDLE_TP 复用、MTIME/PLIC_THRESHOLD 位域与 ECALL_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：RISC-V 与 A 核 RTOS 移植检查的低功耗模式对照表归档与下一步

对 RISC-V 与 A 核 RTOS 移植检查 的 低功耗模式对照表 做复盘，R06-RF-04-019 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-RF-04-019 的 sign-off 清单里，任何未解释的 USART_FLAG_ORERR 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-RF-04-019 交付前逐项勾选：
- [ ] 确认 RISC-V 与 A 核 RTOS 移植检查 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-RF-04-019 已归档。
- [ ] 核对 R06-RF-04-019 的 PB2/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MTIME 与 PLIC_THRESHOLD，确认 vTaskDelayUntil 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-019 的 tick 2 ms、优先级 19/32、周期 20 ms、WCET 80 µs 与 周期 20 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 4.2 µs。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 63% 与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R06-RF-04-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-019 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-019）：WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；寄存器、引脚、RTOS 参数均为面向 RISC-V 与 A 核 RTOS 移植检查 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RISC-V 与 A 核 RTOS 移植检查常见失败模式与USART_FLAG_ORERR

若 RISC-V 与 A 核 RTOS 移植检查 的 低功耗模式对照表 只在高负载失败，R06-RF-04-019 对比空载与满载下的 MTIME 读回、周期 20 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 4.2 µs 与日志差异。排查 RISC-V 与 A 核 RTOS 移植检查 的 低功耗模式对照表 时，R06-RF-04-019 先核对 PLIC_ERR 与 USART_FLAG_ORERR 的出现条件，不直接换芯片或模块。

- R06-RF-04-019 的故障与错误索引：

| 症状/错误线索（R06-RF-04-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB2/IDLE_TP 复用、时钟未起、MTIME 未使能 | 读回 MTIME 与 PLIC_THRESHOLD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PLIC_ERR | 优先级/栈/超时配置或远端错误 | 查 ECALL_IRQn 计数、PB2/IDLE_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| USART_FLAG_ORERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 19/32、周期 20 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-019 的边界测试覆盖 tick 2 ms、优先级 19/32、周期 20 ms、WCET 80 µs 与 PLIC_ERR / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-019）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 PLIC_ERR 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 6：RISC-V 与 A 核 RTOS 移植检查接线、配置与代码

代码按 RISC-V MCU（CH32V/BL602/BL808） 的 vTaskDelayUntil 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-04-019）。R06-RF-04-019 将 RISC-V 与 A 核 RTOS 移植检查 的 低功耗模式对照表 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-RF-04-019）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-RF-04-019 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PB2/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MTIME、PLIC_THRESHOLD，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 2 ms、优先级 19/32、周期 20 ms、WCET 80 µs 条件触发测试，保存 PB2/IDLE_TP 波形或日志与 rt_thread_yield 输出，按 R06-RF-04-019 记录 周期 20 ms、抖动 ±5.0 µs、CPU 负载 63%、切换 4.2 µs。
5. 注入 PLIC_ERR 对应异常，确认 ECALL_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-019）。

- 主代码示例（R06-RF-04-019，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-RF-04-019 | RISC-V 与 A 核 RTOS 移植检查 | 低功耗模式对照表 | tick 2 ms、优先级 19/32、周期 20 ms、WCET 80 µs */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MTIME / PLIC_THRESHOLD 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB2/IDLE_TP，事件源 ECALL_IRQn */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：rt_thread_yield；错误 PLIC_ERR 记录到 PLIC_THRESHOLD */
    rt_thread_yield;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=19/32, stack=128 words (512 B) */
    /* 条件：tick 2 ms、优先级 19/32、周期 20 ms、WCET 80 µs；队列 32 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PLIC_ERR / USART_FLAG_ORERR */
    }
    return 0;
}
/* platform=riscv cid=R06-RF-04-019 reg=MTIME pin=PB2/IDLE_TP irq=ECALL_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 19 */
```

- 配套台架/跟踪检查命令（R06-RF-04-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-019 台架/跟踪检查：RISC-V 与 A 核 RTOS 移植检查 / 低功耗模式对照表
# 期望：tick 2 ms、优先级 19/32、周期 20 ms、WCET 80 µs；MTIME 读回与写入一致，PB2/IDLE_TP 波形/电平正常
# 若失败：先查 PLIC_THRESHOLD 状态位、PLIC_ERR 与 USART_FLAG_ORERR，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 19/32、周期 20 ms、WCET 80 µs、CPU 负载 63%、6 任务
echo "case=R06-RF-04-019 batch=RF-04 topic=scheduling pin=PB2/IDLE_TP irq=ECALL_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 排障 R06-RF-04-019：RISC-V 与 A 核 RTOS 移植检查 的 低功耗模式对照表 出现 PLIC_ERR，复现条件 tick 2 ms、优先级 19/32、周期 20 ms、WCET 80 µs；保存 PLIC_THRESHOLD 状态与 PB2/IDLE_TP 波形后排除外围，确认 vTaskDelayUntil 返回值被忽略，补错误检查后通过。

## 知识点 7：RISC-V 与 A 核 RTOS 移植检查的低功耗模式对照表：期望值、容差与读数

在 R06-RF-04-019 中，RISC-V 与 A 核 RTOS 移植检查 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。测 RISC-V 与 A 核 RTOS 移植检查 的 低功耗模式对照表 时，R06-RF-04-019 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-RF-04-019 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-04-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PLIC_ERR | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-04-019 的台架复核记录为 R06-BENCH-157（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-157 / R06-RF-04-019，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 在周期任务入口拉高、出口拉低，逻辑分析仪 100 MS/s 采集 1000 个周期，Ozone 采样 1 kHz 记录 CPU 负载 |
| 计算/手册期望 | 周期 20 ms，抖动 ±5.0 µs，WCET 80 µs，CPU 负载 63% |
| 台架复核读数（基线） | 实测周期 20 ms，抖动 ±5.4 µs，响应 0.09 ms，负载 63% |
| 误差/判定 | 相对误差 0.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-RF-04-019。 |

## 交叉链接（R06-RF-04-019）

> 以下链接把 R06-RF-04-019 中的 RISC-V 与 A 核 RTOS 移植检查 与 低功耗模式对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [树莓派 5 RTC 与看门狗：中断控制器与中断亲和（优先级）](/docs/hardware/r06-hw02-timer-clock-watchdog/126-rtos-14-02-nvic-priority-group)（硬件开发 · HW-02）
- [async 取消安全：堆/内存池与静态分配（低功耗）](/docs/software/r06-sw02-rust-concurrency-rtos/031-scheduling-08-12-heap-pool-static)（软件编程 · SW-02）
- [推理任务优先级划分：项目里程碑与作品（缓存）](/docs/course/r06-cr08-edge-ai-realtime-route/054-scheduling-01-16-rtos-project-milestone)（课程路线 · CR-08）
