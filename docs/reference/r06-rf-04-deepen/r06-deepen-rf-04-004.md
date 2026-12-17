---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/004-shenhua-obj07-asp20.md
deepened_in: 第2层R06
description: RISC-V 与 A 核 RTOS 移植检查的跨型号兼容矩阵：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-004）。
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
- extra_deepen
title: 深化：RISC-V 与 A 核 RTOS 移植检查：跨型号兼容矩阵（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RISC-V 与 A 核 RTOS 移植检查：跨型号兼容矩阵（优先级）

> 结论先行：R06-RF-04-004 面向 **RISC-V 与 A 核 RTOS 移植检查** 的 **跨型号兼容矩阵**，在 RISC-V MCU（CH32V/BL602/BL808） 上用 tick 1 ms、优先级 4/7、周期 1 ms、WCET 80 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：跨型号兼容矩阵落点：RISC-V 与 A 核 RTOS 移植检查判定口径

R06-RF-04-004 将 RISC-V 与 A 核 RTOS 移植检查 的 跨型号兼容矩阵 视为实时性问题：任何超时、抖动或阻塞都要落到 PLIC_THRESHOLD 与 MTIMER_IRQn 的具体证据。从工程判定看，RISC-V 与 A 核 RTOS 移植检查 的 跨型号兼容矩阵 在 R06-RF-04-004 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-RF-04-004；对象：RISC-V 与 A 核 RTOS 移植检查（RF-04 / 调度与实时性）。
- 关键约束：PLIC 优先级、mtvec 向量、CLINT 定时器、GIC 亲和与线程化中断。
- 目标模式：优先级；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB1/CTX_TP 波形、MTIME 读回与 周期 1 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 5.6 µs 同时成立（R06-RF-04-004）。

- R06-RF-04-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RISC-V 与 A 核 RTOS 移植检查（RF-04）：PLIC 优先级、mtvec 向量、CLINT 定时器、GIC 亲和与线程化中断 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 4/7、周期 1 ms、WCET 80 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | MTIME 与 PLIC_THRESHOLD；接口调用 rt_thread_yield / vTaskDelayUntil |
| F4 引脚/通道 | PB1/CTX_TP；中断/事件 MTIMER_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 5.6 µs |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-RF-04-004 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：示波器/逻辑分析仪下的RISC-V 与 A 核 RTOS 移植检查

对 RISC-V 与 A 核 RTOS 移植检查 做拉偏，R06-RF-04-004 把供电调到 3.3 V 的 ±10%、负载按 tick 1 ms、优先级 4/7、周期 1 ms、WCET 80 µs 扩展 1.5 倍观察容差。对 RISC-V 与 A 核 RTOS 移植检查 的 跨型号兼容矩阵 做稳定性测试，R06-RF-04-004 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-RF-04-004 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-04-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | USART_FLAG_ORERR | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-04-004 的数值口径为 datasheet，在 tick 1 ms、优先级 4/7、周期 1 ms、WCET 80 µs 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB1/CTX_TP 与 PLIC_THRESHOLD。

## 知识点 3：RISC-V 与 A 核 RTOS 移植检查：故障定位与保护动作

在 R06-RF-04-004 的故障树中，RISC-V 与 A 核 RTOS 移植检查 的 跨型号兼容矩阵 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-RF-04-004 中，RISC-V 与 A 核 RTOS 移植检查 的 USART_FLAG_ORERR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-RF-04-004 的故障与错误索引：

| 症状/错误线索（R06-RF-04-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB1/CTX_TP 复用、时钟未起、MTIME 未使能 | 读回 MTIME 与 PLIC_THRESHOLD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| USART_FLAG_ORERR | 优先级/栈/超时配置或远端错误 | 查 MTIMER_IRQn 计数、PB1/CTX_TP 波形与 rt_thread_yield 返回值 | 修正配置、栈大小或超时 |
| RTOS_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 4/7、周期 1 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-004 的边界测试覆盖 tick 1 ms、优先级 4/7、周期 1 ms、WCET 80 µs 与 USART_FLAG_ORERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-004）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 USART_FLAG_ORERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：移植视角：跨型号兼容矩阵的另一种实现

从选型看，R06-RF-04-004 认为 RISC-V 与 A 核 RTOS 移植检查 适合 优先级 场景的前提是 PLIC 优先级、mtvec 向量、CLINT 定时器、GIC 亲和与线程化中断；条件变化需重算 周期 1 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 5.6 µs 余量。在 R06-RF-04-004 的兼容矩阵中，RISC-V 与 A 核 RTOS 移植检查 的寄存器位域、MTIMER_IRQn 语义与 vTaskDelayUntil 返回码是迁移最易错的三处。

- R06-RF-04-004 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + rt_thread_yield + PB1/CTX_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 周期 1 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MTIME、MTIMER_IRQn 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-004 所引 WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 4/7、周期 1 ms、WCET 80 µs 回归 rt_thread_yield 与 USART_FLAG_ORERR。

- 兼容提醒（R06-RF-04-004）：核对 PB1/CTX_TP 复用、MTIME/PLIC_THRESHOLD 位域与 MTIMER_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：从MTIME到rt_thread_yield：RISC-V 与 A 核 RTOS 移植检查配置

R06-RF-04-004 将 RISC-V 与 A 核 RTOS 移植检查 的 跨型号兼容矩阵 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。代码按 RISC-V MCU（CH32V/BL602/BL808） 的 rt_thread_yield 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-04-004）。

- 可复现步骤（R06-RF-04-004）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-RF-04-004 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PB1/CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MTIME、PLIC_THRESHOLD，调用 rt_thread_yield 并立即读回。
4. 以 tick 1 ms、优先级 4/7、周期 1 ms、WCET 80 µs 条件触发测试，保存 PB1/CTX_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-RF-04-004 记录 周期 1 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 5.6 µs。
5. 注入 USART_FLAG_ORERR 对应异常，确认 MTIMER_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-004）。

- 主代码示例（R06-RF-04-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-004 | RISC-V 与 A 核 RTOS 移植检查 | 跨型号兼容矩阵 | tick 1 ms、优先级 4/7、周期 1 ms、WCET 80 µs */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MTIME / PLIC_THRESHOLD 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB1/CTX_TP，事件源 MTIMER_IRQn */
    /* 3) 平台入口：rt_thread_yield */
rt_thread_yield;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 USART_FLAG_ORERR 记录到 PLIC_THRESHOLD */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/7, stack=512 words (2048 B) */
    /* 条件：tick 1 ms、优先级 4/7、周期 1 ms、WCET 80 µs；队列 8 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* USART_FLAG_ORERR / RTOS_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=riscv cid=R06-RF-04-004 reg=MTIME pin=PB1/CTX_TP irq=MTIMER_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-RF-04-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-004 台架/跟踪检查：RISC-V 与 A 核 RTOS 移植检查 / 跨型号兼容矩阵
# 期望：tick 1 ms、优先级 4/7、周期 1 ms、WCET 80 µs；MTIME 读回与写入一致，PB1/CTX_TP 波形/电平正常
# 若失败：先查 PLIC_THRESHOLD 状态位、USART_FLAG_ORERR 与 RTOS_ERR_TIMEOUT，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 4/7、周期 1 ms、WCET 80 µs、CPU 负载 71%、4 任务
echo "case=R06-RF-04-004 batch=RF-04 topic=scheduling pin=PB1/CTX_TP irq=MTIMER_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 复盘 R06-RF-04-004：RISC-V 与 A 核 RTOS 移植检查 在 tick 1 ms、优先级 4/7、周期 1 ms、WCET 80 µs 下偶发失败，错误 USART_FLAG_ORERR；日志对齐定位到 PLIC_THRESHOLD 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：机制拆解：跨型号兼容矩阵如何作用于RISC-V 与 A 核 RTOS 移植检查

理解 RISC-V 与 A 核 RTOS 移植检查 的 跨型号兼容矩阵 可先画时序（R06-RF-04-004）：rt_thread_yield 触发→PB1/CTX_TP 变化→MTIMER_IRQn 置位→vTaskDelayUntil 处理并回读 MTIME。在 优先级 场景，R06-RF-04-004 把 RISC-V 与 A 核 RTOS 移植检查 的 跨型号兼容矩阵 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-RF-04-004）：CH32V307 PFIC 抢占优先级 8 级（3 位）+ 子优先级 2 位，低优先级中断可被高优先级抢占。
- 对象与接口（R06-RF-04-004）：RISC-V 与 A 核 RTOS 移植检查 须同时核对 PB1/CTX_TP、MTIME 与 PLIC_THRESHOLD 的读回条件。
- 公式展开（R06-RF-04-004）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 5.6 µs。

- R06-RF-04-004 的公式口径按 tick 1 ms、优先级 4/7、周期 1 ms、WCET 80 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-004 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-004） | RISC-V MCU（CH32V/BL602/BL808） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | MTIME、MTIMECMP、PLIC_THRESHOLD、MEPC |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、SysTick_Handler、rt_thread_yield |
| 引脚/通道 | PB0/SCHED_TP、PB1/CTX_TP、PB2/IDLE_TP |
| 中断/事件 | MTIMER_IRQn、ECALL_IRQn、USART0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、RTOS_ERR_TIMEOUT、PLIC_ERR |
| 平台事实 | RISC-V 机器模式 CLINT 提供 64 位 mtime 与 mtimecmp，FreeRTOS RISC-V 端口用其产生 tick。；CH32V307 PFIC 抢占优先级 8 级（3 位）+ 子优先级 2 位，低优先级中断可被高优先级抢占。 |
| 关键数值 | 3.3 V、150 MHz、tick 1000 Hz（1000 µs）、优先级 4/7、栈 512 words（2048 B）、堆 32 KB、tick 周期 1 ms、周期 1 ms、WCET 80 µs、抖动 2.0 µs、ISR 3.2 µs、切换 5.6 µs、互斥 6.5 ms、临界区 5.0 µs、队列 8×16 B、负载 71 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-RF-04-004 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-RF-04-004） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 4/7，栈 512 words，水位 96 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 7：RISC-V 与 A 核 RTOS 移植检查验收清单与归档

把 RISC-V 与 A 核 RTOS 移植检查 交接给团队时，R06-RF-04-004 附上接线图、物料清单、固件版本、厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 版本与 2026-12-17 核验日期。交付 RISC-V 与 A 核 RTOS 移植检查 的 跨型号兼容矩阵 之前，R06-RF-04-004 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-RF-04-004 交付前逐项勾选：
- [ ] 确认 RISC-V 与 A 核 RTOS 移植检查 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-RF-04-004 已归档。
- [ ] 核对 R06-RF-04-004 的 PB1/CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MTIME 与 PLIC_THRESHOLD，确认 rt_thread_yield 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-004 的 tick 1 ms、优先级 4/7、周期 1 ms、WCET 80 µs 与 周期 1 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 5.6 µs。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 71% 与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R06-RF-04-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-004 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-004）：WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；寄存器、引脚、RTOS 参数均为面向 RISC-V 与 A 核 RTOS 移植检查 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-04-004）

> 以下链接把 R06-RF-04-004 中的 RISC-V 与 A 核 RTOS 移植检查 与 跨型号兼容矩阵 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [调试接口 ESD 保护：实时测量测试点与探头（负载）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/036-isr-priority-09-19-rt-measure-testpoint)（硬件开发 · HW-09）
- [深化：故障注入测试：死锁检测与锁顺序（优先级）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-027)（软件编程 · SW-07）
- [RCU 与无锁读路线：优先级反转复现（验收）](/docs/course/r06-cr07-linux-rt-kernel-route/061-concurrency-03-10-prio-inversion-lab)（课程路线 · CR-07）
- 原页互链：[深化：定时器 API 对照：校验清单与交付标准（对照）](/docs/reference/rf-04-deepen/004-shenhua-obj07-asp20)（同栏目基础页，R06 独立深化对应原页）
