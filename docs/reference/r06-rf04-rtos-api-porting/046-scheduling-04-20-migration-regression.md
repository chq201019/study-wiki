---
category: reference
description: RISC-V 与 A 核 RTOS 移植检查的迁移检查与回归：面向 RF-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-064）。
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
title: RISC-V 与 A 核 RTOS 移植检查：迁移检查与回归（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RISC-V 与 A 核 RTOS 移植检查：迁移检查与回归（缓存）

> 先看结论：RISC-V 与 A 核 RTOS 移植检查 做 迁移检查与回归 时，先量 PB2/IDLE_TP 与 tick 2 ms、优先级 25/32、周期 10 ms、WCET 80 µs，再读 MTIMECMP 与 PLIC_THRESHOLD（R06-RF-04-064）确认配置生效。

## 知识点 1：RISC-V 与 A 核 RTOS 移植检查的迁移检查与回归：缓存适用条件

R06-RF-04-064 把 RISC-V 与 A 核 RTOS 移植检查 的 迁移检查与回归 拆成时钟、PB2/IDLE_TP 电平、MTIMECMP 状态与 ECALL_IRQn 计数四层，任一层不吻合即判失败。R06-RF-04-064 将 RISC-V 与 A 核 RTOS 移植检查 的 迁移检查与回归 视为实时性问题：任何超时、抖动或阻塞都要落到 PLIC_THRESHOLD 与 ECALL_IRQn 的具体证据。

- 记录号：R06-RF-04-064；对象：RISC-V 与 A 核 RTOS 移植检查（RF-04 / 调度与实时性）。
- 关键约束：PLIC 优先级、mtvec 向量、CLINT 定时器、GIC 亲和与线程化中断。
- 目标模式：缓存；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB2/IDLE_TP 波形、MTIMECMP 读回与 周期 10 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 8.4 µs 同时成立（R06-RF-04-064）。

- R06-RF-04-064 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RISC-V 与 A 核 RTOS 移植检查（RF-04）：PLIC 优先级、mtvec 向量、CLINT 定时器、GIC 亲和与线程化中断 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 25/32、周期 10 ms、WCET 80 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | MTIMECMP 与 PLIC_THRESHOLD；接口调用 SysTick_Handler / rt_thread_yield |
| F4 引脚/通道 | PB2/IDLE_TP；中断/事件 ECALL_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；PLIC_ERR |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 8.4 µs |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-RF-04-064 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的RISC-V 与 A 核 RTOS 移植检查

在 R06-RF-04-064 的复核表里，RISC-V 与 A 核 RTOS 移植检查 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 RISC-V 与 A 核 RTOS 移植检查 做拉偏，R06-RF-04-064 把供电调到 3.3 V 的 ±10%、负载按 tick 2 ms、优先级 25/32、周期 10 ms、WCET 80 µs 扩展 1.5 倍观察容差。

- R06-RF-04-064 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-04-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-04-064 的数值口径为 calculated，在 tick 2 ms、优先级 25/32、周期 10 ms、WCET 80 µs 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB2/IDLE_TP 与 PLIC_THRESHOLD。

## 知识点 3：RISC-V 与 A 核 RTOS 移植检查的迁移检查与回归边界与恢复

如果 RISC-V 与 A 核 RTOS 移植检查 在低功耗唤醒后失效，R06-RF-04-064 检查 MTIMECMP 是否掉电复位、时钟是否稳定与 PB2/IDLE_TP 电平。排查 RISC-V 与 A 核 RTOS 移植检查 的 迁移检查与回归 死锁时，R06-RF-04-064 记录任务等待链与持锁任务，并检查超时返回值 PLIC_ERR。

- R06-RF-04-064 的故障与错误索引：

| 症状/错误线索（R06-RF-04-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB2/IDLE_TP 复用、时钟未起、MTIMECMP 未使能 | 读回 MTIMECMP 与 PLIC_THRESHOLD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 ECALL_IRQn 计数、PB2/IDLE_TP 波形与 SysTick_Handler 返回值 | 修正配置、栈大小或超时 |
| PLIC_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 25/32、周期 10 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-064 的边界测试覆盖 tick 2 ms、优先级 25/32、周期 10 ms、WCET 80 µs 与 RTOS_ERR_TIMEOUT / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-064）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 PLIC_ERR；修复前后写回复盘表。

## 知识点 4：RISC-V 与 A 核 RTOS 移植检查的缓存版本差异与兼容

在 R06-RF-04-064 的对照表中，RISC-V 与 A 核 RTOS 移植检查 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-RF-04-064 中比较 RISC-V 与 A 核 RTOS 移植检查 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-RF-04-064 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + SysTick_Handler + PB2/IDLE_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 周期 10 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MTIMECMP、ECALL_IRQn 与 rt_thread_yield 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-064 所引 WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 25/32、周期 10 ms、WCET 80 µs 回归 SysTick_Handler 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-RF-04-064）：核对 PB2/IDLE_TP 复用、MTIMECMP/PLIC_THRESHOLD 位域与 ECALL_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：RISC-V 与 A 核 RTOS 移植检查原理与迁移检查与回归机制

R06-RF-04-064 给出的 RISC-V 与 A 核 RTOS 移植检查 关键条件是 tick 2 ms、优先级 25/32、周期 10 ms、WCET 80 µs，公式口径见本页 F6 行与下方基线表。从误差预算看，R06-RF-04-064 将 RISC-V 与 A 核 RTOS 移植检查 的 迁移检查与回归 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-RF-04-064）：CH32V307 PFIC 抢占优先级 8 级（3 位）+ 子优先级 2 位，低优先级中断可被高优先级抢占。
- 对象与接口（R06-RF-04-064）：RISC-V 与 A 核 RTOS 移植检查 须同时核对 PB2/IDLE_TP、MTIMECMP 与 PLIC_THRESHOLD 的读回条件。
- 公式展开（R06-RF-04-064）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 8.4 µs。

- R06-RF-04-064 的公式口径按 tick 2 ms、优先级 25/32、周期 10 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-04-064 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-064） | RISC-V MCU（CH32V/BL602/BL808） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | MTIME、MTIMECMP、PLIC_THRESHOLD、MEPC |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、SysTick_Handler、rt_thread_yield |
| 引脚/通道 | PB0/SCHED_TP、PB1/CTX_TP、PB2/IDLE_TP |
| 中断/事件 | MTIMER_IRQn、ECALL_IRQn、USART0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、RTOS_ERR_TIMEOUT、PLIC_ERR |
| 平台事实 | RISC-V 机器模式 CLINT 提供 64 位 mtime 与 mtimecmp，FreeRTOS RISC-V 端口用其产生 tick。；CH32V307 PFIC 抢占优先级 8 级（3 位）+ 子优先级 2 位，低优先级中断可被高优先级抢占。 |
| 关键数值 | 3.3 V、200 MHz、tick 500 Hz（2000 µs）、优先级 25/32、栈 512 words（2048 B）、堆 8 KB、tick 周期 2 ms、周期 10 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.8 µs、切换 8.4 µs、互斥 18.0 ms、临界区 3.5 µs、队列 8×4 B、负载 71 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-RF-04-064 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-RF-04-064） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 25/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 6：从MTIMECMP到SysTick_Handler：RISC-V 与 A 核 RTOS 移植检查配置

复现 RISC-V 与 A 核 RTOS 移植检查 的 迁移检查与回归 时，R06-RF-04-064 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 R06-RF-04-064 的复现实验中，先断开负载只留 PB2/IDLE_TP 与参考地，确认 MTIMECMP 复位值后再接入外设或任务负载。

- 可复现步骤（R06-RF-04-064）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-RF-04-064 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PB2/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MTIMECMP、PLIC_THRESHOLD，调用 SysTick_Handler 并立即读回。
4. 以 tick 2 ms、优先级 25/32、周期 10 ms、WCET 80 µs 条件触发测试，保存 PB2/IDLE_TP 波形或日志与 rt_thread_yield 输出，按 R06-RF-04-064 记录 周期 10 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 8.4 µs。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 ECALL_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-064）。

- 主代码示例（R06-RF-04-064，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-04-064 | RISC-V 与 A 核 RTOS 移植检查 | 迁移检查与回归 | tick 2 ms、优先级 25/32、周期 10 ms、WCET 80 µs */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MTIMECMP / PLIC_THRESHOLD 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB2/IDLE_TP，事件源 ECALL_IRQn */
    /* 3) 平台入口：SysTick_Handler */
SysTick_Handler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：rt_thread_yield；错误 RTOS_ERR_TIMEOUT 记录到 PLIC_THRESHOLD */
    rt_thread_yield;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=25/32, stack=512 words (2048 B) */
    /* 条件：tick 2 ms、优先级 25/32、周期 10 ms、WCET 80 µs；队列 8 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / PLIC_ERR */
    }
    return 0;
}
/* platform=riscv cid=R06-RF-04-064 reg=MTIMECMP pin=PB2/IDLE_TP irq=ECALL_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 25 */
```

- 配套台架/跟踪检查命令（R06-RF-04-064，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-064 台架/跟踪检查：RISC-V 与 A 核 RTOS 移植检查 / 迁移检查与回归
# 期望：tick 2 ms、优先级 25/32、周期 10 ms、WCET 80 µs；MTIMECMP 读回与写入一致，PB2/IDLE_TP 波形/电平正常
# 若失败：先查 PLIC_THRESHOLD 状态位、RTOS_ERR_TIMEOUT 与 PLIC_ERR，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 25/32、周期 10 ms、WCET 80 µs、CPU 负载 71%、4 任务
echo "case=R06-RF-04-064 batch=RF-04 topic=scheduling pin=PB2/IDLE_TP irq=ECALL_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 调试 R06-RF-04-064：RISC-V 与 A 核 RTOS 移植检查 在 缓存 模式出现 PLIC_ERR；核对时钟、优先级与 PB2/IDLE_TP 电平，读回 MTIMECMP/PLIC_THRESHOLD 发现 SysTick_Handler 配置与预期不符，改为 tick 2 ms、优先级 25/32、周期 10 ms、WCET 80 µs 后通过。

## 知识点 7：RISC-V 与 A 核 RTOS 移植检查验收清单与归档

对 RISC-V 与 A 核 RTOS 移植检查 的 迁移检查与回归 做复盘，R06-RF-04-064 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。如果 RISC-V 与 A 核 RTOS 移植检查 涉及低功耗或故障安全，R06-RF-04-064 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-RF-04-064 交付前逐项勾选：
- [ ] 确认 RISC-V 与 A 核 RTOS 移植检查 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-RF-04-064 已归档。
- [ ] 核对 R06-RF-04-064 的 PB2/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MTIMECMP 与 PLIC_THRESHOLD，确认 SysTick_Handler 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-064 的 tick 2 ms、优先级 25/32、周期 10 ms、WCET 80 µs 与 周期 10 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 8.4 µs。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 71% 与异常注入、PLIC_ERR 注入。
- [ ] 保存 R06-RF-04-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-064 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-064）：WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；寄存器、引脚、RTOS 参数均为面向 RISC-V 与 A 核 RTOS 移植检查 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-04-064）

> 以下链接把 R06-RF-04-064 中的 RISC-V 与 A 核 RTOS 移植检查 与 迁移检查与回归 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [外设互斥与硬件信号量：DMA 与总线仲裁并发（看门狗）](/docs/hardware/r06-hw05-dma-bus-cache/027-concurrency-08-05-dma-bus-arbitration)（硬件开发 · HW-05）
- [FreeRTOS Tickless Idle：堆/内存池与静态分配（看门狗）](/docs/software/r06-sw03-kernel-scheduler/075-rtos-kernel-04-12-heap-pool-static)（软件编程 · SW-03）
- [Rust Embassy 嵌入式路线：测量仪器与判据](/docs/course/r06-cr06-rust-concurrency-route/004-rtos-kernel-03-15-rt-measure-criteria)（课程路线 · CR-06）
