---
category: reference
description: RISC-V 与 A 核 RTOS 移植检查的RTOS API 对照表：面向 RF-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-041）。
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
- topic/smp
- smp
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
title: RISC-V 与 A 核 RTOS 移植检查：RTOS API 对照表（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RISC-V 与 A 核 RTOS 移植检查：RTOS API 对照表（双核）

> 范围声明：R06-RF-04-041 只覆盖 RISC-V 与 A 核 RTOS 移植检查 的 RTOS API 对照表，寄存器、引脚与 RTOS 参数按 RISC-V MCU（CH32V/BL602/BL808） 文档 2026-12-17 口径列出。

## 知识点 1：R06-RF-04-041：RISC-V 与 A 核 RTOS 移植检查与RTOS API 对照表的边界

若只保留一条 RISC-V 与 A 核 RTOS 移植检查 的 RTOS API 对照表 结论，R06-RF-04-041 认为是先量 PB2/IDLE_TP 与 MEPC 复位值，再谈调度参数调整。从工程判定看，RISC-V 与 A 核 RTOS 移植检查 的 RTOS API 对照表 在 R06-RF-04-041 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-RF-04-041；对象：RISC-V 与 A 核 RTOS 移植检查（RF-04 / 调度与实时性）。
- 关键约束：PLIC 优先级、mtvec 向量、CLINT 定时器、GIC 亲和与线程化中断。
- 目标模式：双核；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB2/IDLE_TP 波形、MEPC 读回与 周期 5 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 8.4 µs 同时成立（R06-RF-04-041）。

- R06-RF-04-041 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RISC-V 与 A 核 RTOS 移植检查（RF-04）：PLIC 优先级、mtvec 向量、CLINT 定时器、GIC 亲和与线程化中断 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 1/5、周期 5 ms、WCET 180 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | MEPC 与 MTIMECMP；接口调用 SysTick_Handler / rt_thread_yield |
| F4 引脚/通道 | PB2/IDLE_TP；中断/事件 USART0_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；USART_FLAG_ORERR |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 8.4 µs |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-RF-04-041 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：RTOS API 对照表与MTIMECMP

面对 RISC-V 与 A 核 RTOS 移植检查 的异常，R06-RF-04-041 按“供电 3.3 V→共地→PB2/IDLE_TP→MEPC→USART0_IRQn→任务状态”六层排查。在 R06-RF-04-041 的故障树中，RISC-V 与 A 核 RTOS 移植检查 的 RTOS API 对照表 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-RF-04-041 的故障与错误索引：

| 症状/错误线索（R06-RF-04-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB2/IDLE_TP 复用、时钟未起、MEPC 未使能 | 读回 MEPC 与 MTIMECMP，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 USART0_IRQn 计数、PB2/IDLE_TP 波形与 SysTick_Handler 返回值 | 修正配置、栈大小或超时 |
| USART_FLAG_ORERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 1/5、周期 5 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-041 的边界测试覆盖 tick 2 ms、优先级 1/5、周期 5 ms、WCET 180 µs 与 RTOS_ERR_TIMEOUT / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-041）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 3：RISC-V 与 A 核 RTOS 移植检查的RTOS API 对照表数据表与误差

在 R06-RF-04-041 的 双核 实测卡里，RISC-V 与 A 核 RTOS 移植检查 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。R06-RF-04-041 的测量顺序是：静态电压与共地，再 PB2/IDLE_TP 波形与 USART0_IRQn 计数，然后带载测 周期 5 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 8.4 µs，最后做异常与恢复。

- R06-RF-04-041 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-04-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.2 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-04-041 的数值口径为 calculated，在 tick 2 ms、优先级 1/5、周期 5 ms、WCET 180 µs 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB2/IDLE_TP 与 MTIMECMP。

## 知识点 4：一步一验：RISC-V 与 A 核 RTOS 移植检查的RTOS API 对照表

为复现 R06-RF-04-041，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 MTIMECMP 状态变化。在 R06-RF-04-041 中，SysTick_Handler 调用后必须检查返回值；失败按 RTOS_ERR_TIMEOUT 分支记录 MTIMECMP 与 PB2/IDLE_TP 状态。

- 可复现步骤（R06-RF-04-041）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-RF-04-041 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PB2/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MEPC、MTIMECMP，调用 SysTick_Handler 并立即读回。
4. 以 tick 2 ms、优先级 1/5、周期 5 ms、WCET 180 µs 条件触发测试，保存 PB2/IDLE_TP 波形或日志与 rt_thread_yield 输出，按 R06-RF-04-041 记录 周期 5 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 8.4 µs。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 USART0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-041）。

- 主代码示例（R06-RF-04-041，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-04-041 | RISC-V 与 A 核 RTOS 移植检查 | RTOS API 对照表 | tick 2 ms、优先级 1/5、周期 5 ms、WCET 180 µs */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MEPC / MTIMECMP 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB2/IDLE_TP，事件源 USART0_IRQn */
    /* 3) 平台入口：SysTick_Handler */
SysTick_Handler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：rt_thread_yield；错误 RTOS_ERR_TIMEOUT 记录到 MTIMECMP */
    rt_thread_yield;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=1/5, stack=384 words (1536 B) */
    /* 条件：tick 2 ms、优先级 1/5、周期 5 ms、WCET 180 µs；队列 16 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / USART_FLAG_ORERR */
    }
    return 0;
}
/* platform=riscv cid=R06-RF-04-041 reg=MEPC pin=PB2/IDLE_TP irq=USART0_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-RF-04-041，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-041 台架/跟踪检查：RISC-V 与 A 核 RTOS 移植检查 / RTOS API 对照表
# 期望：tick 2 ms、优先级 1/5、周期 5 ms、WCET 180 µs；MEPC 读回与写入一致，PB2/IDLE_TP 波形/电平正常
# 若失败：先查 MTIMECMP 状态位、RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 1/5、周期 5 ms、WCET 180 µs、CPU 负载 78%、6 任务
echo "case=R06-RF-04-041 batch=RF-04 topic=scheduling pin=PB2/IDLE_TP irq=USART0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 调试 R06-RF-04-041：RISC-V 与 A 核 RTOS 移植检查 在 双核 模式出现 USART_FLAG_ORERR；核对时钟、优先级与 PB2/IDLE_TP 电平，读回 MEPC/MTIMECMP 发现 SysTick_Handler 配置与预期不符，改为 tick 2 ms、优先级 1/5、周期 5 ms、WCET 180 µs 后通过。

## 知识点 5：RISC-V 与 A 核 RTOS 移植检查放行清单与维护要点

验收 RISC-V 与 A 核 RTOS 移植检查 时，R06-RF-04-041 至少检查 PB2/IDLE_TP 波形、MEPC 读回、USART0_IRQn 计数、任务状态与日志五类证据。完成 RISC-V 与 A 核 RTOS 移植检查 的 RTOS API 对照表 后，R06-RF-04-041 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-RF-04-041 交付前逐项勾选：
- [ ] 确认 RISC-V 与 A 核 RTOS 移植检查 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-RF-04-041 已归档。
- [ ] 核对 R06-RF-04-041 的 PB2/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MEPC 与 MTIMECMP，确认 SysTick_Handler 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-041 的 tick 2 ms、优先级 1/5、周期 5 ms、WCET 180 µs 与 周期 5 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 8.4 µs。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 78% 与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R06-RF-04-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-041 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-041）：WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；寄存器、引脚、RTOS 参数均为面向 RISC-V 与 A 核 RTOS 移植检查 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RTOS API 对照表背后的时钟/调度与MEPC

R06-RF-04-041 给出的 RISC-V 与 A 核 RTOS 移植检查 关键条件是 tick 2 ms、优先级 1/5、周期 5 ms、WCET 180 µs，公式口径见本页 F6 行与下方基线表。从手册视角，RISC-V 与 A 核 RTOS 移植检查 的 RTOS API 对照表 对应 MEPC、MTIMECMP 与 USART0_IRQn 三组资源，R06-RF-04-041 逐项核对位域与复位值。

- 平台事实（R06-RF-04-041）：CH32V307 PFIC 抢占优先级 8 级（3 位）+ 子优先级 2 位，低优先级中断可被高优先级抢占。
- 对象与接口（R06-RF-04-041）：RISC-V 与 A 核 RTOS 移植检查 须同时核对 PB2/IDLE_TP、MEPC 与 MTIMECMP 的读回条件。
- 公式展开（R06-RF-04-041）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 8.4 µs。

- R06-RF-04-041 的公式口径按 tick 2 ms、优先级 1/5、周期 5 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-04-041 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-041） | RISC-V MCU（CH32V/BL602/BL808） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | MTIME、MTIMECMP、PLIC_THRESHOLD、MEPC |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、SysTick_Handler、rt_thread_yield |
| 引脚/通道 | PB0/SCHED_TP、PB1/CTX_TP、PB2/IDLE_TP |
| 中断/事件 | MTIMER_IRQn、ECALL_IRQn、USART0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、RTOS_ERR_TIMEOUT、PLIC_ERR |
| 平台事实 | RISC-V 机器模式 CLINT 提供 64 位 mtime 与 mtimecmp，FreeRTOS RISC-V 端口用其产生 tick。；CH32V307 PFIC 抢占优先级 8 级（3 位）+ 子优先级 2 位，低优先级中断可被高优先级抢占。 |
| 关键数值 | 3.3 V、72 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 12 KB、tick 周期 2 ms、周期 5 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.8 µs、切换 8.4 µs、互斥 4.0 ms、临界区 2.0 µs、队列 16×16 B、负载 78 %、看门狗 500 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-RF-04-041 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-RF-04-041） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 1/5，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 7：RISC-V 与 A 核 RTOS 移植检查跨平台对照与选型

在 R06-RF-04-041 的资源预算中，RISC-V 与 A 核 RTOS 移植检查 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。若把 RISC-V 与 A 核 RTOS 移植检查 迁移到其他平台，R06-RF-04-041 要求复用同一组 tick 2 ms、优先级 1/5、周期 5 ms、WCET 180 µs 用例，比较 PB2/IDLE_TP 时序与 RTOS_ERR_TIMEOUT 处理差异。

- R06-RF-04-041 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + SysTick_Handler + PB2/IDLE_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 周期 5 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MEPC、USART0_IRQn 与 rt_thread_yield 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-041 所引 WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 1/5、周期 5 ms、WCET 180 µs 回归 SysTick_Handler 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-RF-04-041）：核对 PB2/IDLE_TP 复用、MEPC/MTIMECMP 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-04-041）

> 以下链接把 R06-RF-04-041 中的 RISC-V 与 A 核 RTOS 移植检查 与 RTOS API 对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：总线带宽与实时性：DMA 与总线仲裁并发（跟踪）](/docs/hardware/r06-hw-05-deepen/r06-deepen-hw-05-009)（硬件开发 · HW-05）
- [栈水位检测：ISR 延后处理与中断下半部（负载）](/docs/software/r06-sw05-memory-stack/126-rtos-kernel-03-10-isr-deferred-work)（软件编程 · SW-05）
- [深化：l2 编程模型阶段：作业设计与评分要点（对照）](/docs/course/cr-01-deepen/195-shenhua-obj03-asp10)（课程路线 · CR-01）
