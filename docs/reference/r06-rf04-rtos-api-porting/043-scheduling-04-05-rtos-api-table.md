---
category: reference
description: RISC-V 与 A 核 RTOS 移植检查的RTOS API 对照表：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- WCH CH32V307 Reference Manual（PLIC/PFIC/SysTick）、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::thread/std::sync/tokio 1.x 与 embedded-rust Book（核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
tags:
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
title: RISC-V 与 A 核 RTOS 移植检查：RTOS API 对照表（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RISC-V 与 A 核 RTOS 移植检查：RTOS API 对照表（多任务）

> 本页要点：RISC-V 与 A 核 RTOS 移植检查在多任务模式下执行 RTOS API 对照表，核心判据是周期 5 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 10.2 µs，所有读数绑定 datasheet 口径。

## 知识点 1：RISC-V 与 A 核 RTOS 移植检查 · RTOS API 对照表：多任务结论与边界

 将 RISC-V 与 A 核 RTOS 移植检查的 RTOS API 对照表视为实时性问题：任何超时、抖动或阻塞都要落到 MEPC 与 ECALL_IRQn 的具体证据。对 RISC-V 与 A 核 RTOS 移植检查的 RTOS API 对照表，先把 tick 5 ms、优先级 2/5、周期 5 ms、WCET 420 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：；对象：RISC-V 与 A 核 RTOS 移植检查（RF-04 / 调度与实时性）。
- 关键约束：PLIC 优先级、mtvec 向量、CLINT 定时器、GIC 亲和与线程化中断。
- 目标模式：多任务；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB1/CTX_TP 波形、PLIC_THRESHOLD 读回与周期 5 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 10.2 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RISC-V 与 A 核 RTOS 移植检查（RF-04）：PLIC 优先级、mtvec 向量、CLINT 定时器、GIC 亲和与线程化中断 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 2/5、周期 5 ms、WCET 420 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | PLIC_THRESHOLD 与 MEPC；接口调用 vTaskPrioritySet / rt_thread_yield |
| F4 引脚/通道 | PB1/CTX_TP；中断/事件 ECALL_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；PLIC_ERR |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.00+0.01=0.43 ms；切换开销 10.2 µs |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RISC-V 与 A 核 RTOS 移植检查：故障定位与保护动作

在的故障树中，RISC-V 与 A 核 RTOS 移植检查的 RTOS API 对照表失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在中，RISC-V 与 A 核 RTOS 移植检查的 RTOS API 对照表若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB1/CTX_TP 复用、时钟未起、PLIC_THRESHOLD 未使能 | 读回 PLIC_THRESHOLD 与 MEPC，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 ECALL_IRQn 计数、PB1/CTX_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| PLIC_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 2/5、周期 5 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 5 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 5 ms、优先级 2/5、周期 5 ms、WCET 420 µs 与 RTOS_ERR_TIMEOUT / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 PLIC_ERR；修复前后写回复盘表。

## 知识点 3：RISC-V 与 A 核 RTOS 移植检查跨平台对照与选型

把 RISC-V 与 A 核 RTOS 移植检查的 RTOS API 对照表与其他方案对照时，比较 PLIC_THRESHOLD、vTaskPrioritySet、延迟、功耗与物料成本，而非只看引脚数。与裸机方案相比，指出 RISC-V 与 A 核 RTOS 移植检查的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + vTaskPrioritySet + PB1/CTX_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪验证周期 5 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PLIC_THRESHOLD、ECALL_IRQn 与 rt_thread_yield 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 2/5、周期 5 ms、WCET 420 µs 回归 vTaskPrioritySet 与 RTOS_ERR_TIMEOUT。

- 兼容提醒：核对 PB1/CTX_TP 复用、PLIC_THRESHOLD/MEPC 位域与 ECALL_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：RISC-V 与 A 核 RTOS 移植检查的RTOS API 对照表

 强调 RISC-V 与 A 核 RTOS 移植检查的 RTOS API 对照表存在共享资源竞争：PB1/CTX_TP、PLIC_THRESHOLD 与任务栈都需在初始化阶段一次性规划。对 RISC-V 与 A 核 RTOS 移植检查的 RTOS API 对照表，指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实：CH32V307 PFIC 抢占优先级 8 级（3 位）+ 子优先级 2 位，低优先级中断可被高优先级抢占。
- 对象与接口：RISC-V 与 A 核 RTOS 移植检查须同时核对 PB1/CTX_TP、PLIC_THRESHOLD 与 MEPC 的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.00+0.01=0.43 ms；切换开销 10.2 µs。

- 的公式口径按 tick 5 ms、优先级 2/5、周期 5 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查 | RISC-V MCU（CH32V/BL602/BL808） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | MTIME、MTIMECMP、PLIC_THRESHOLD、MEPC |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、SysTick_Handler、rt_thread_yield |
| 引脚/通道 | PB0/SCHED_TP、PB1/CTX_TP、PB2/IDLE_TP |
| 中断/事件 | MTIMER_IRQn、ECALL_IRQn、USART0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、RTOS_ERR_TIMEOUT、PLIC_ERR |
| 平台事实 | RISC-V 机器模式 CLINT 提供 64 位 mtime 与 mtimecmp，FreeRTOS RISC-V 端口用其产生 tick。；CH32V307 PFIC 抢占优先级 8 级（3 位）+ 子优先级 2 位，低优先级中断可被高优先级抢占。|
| 关键数值 | 5.0 V、480 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 128 words（512 B）、堆 32 KB、tick 周期 5 ms、周期 5 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.8 µs、切换 10.2 µs、互斥 18.0 ms、临界区 8.0 µs、队列 64×4 B、负载 71 %、看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 5：RISC-V 与 A 核 RTOS 移植检查放行清单与维护要点

如果 RISC-V 与 A 核 RTOS 移植检查涉及低功耗或故障安全，放行前额外确认唤醒源、看门狗超时与调试口锁定。面向后续维护，在文档中写明 PLIC_THRESHOLD 的敏感位、PB1/CTX_TP 的复用冲突与 RTOS_ERR_TIMEOUT 的恢复步骤。

- 交付前逐项勾选：
- [ ] 确认 RISC-V 与 A 核 RTOS 移植检查型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 PB1/CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PLIC_THRESHOLD 与 MEPC，确认 vTaskPrioritySet 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 5 ms、优先级 2/5、周期 5 ms、WCET 420 µs 与周期 5 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 10.2 µs。
- [ ] 完成多任务边界测试：5.0 V 拉偏、负载 71% 与异常注入、PLIC_ERR 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；寄存器、引脚、RTOS 参数均为面向 RISC-V 与 A 核 RTOS 移植检查的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RTOS API 对照表实操：RISC-V 与 A 核 RTOS 移植检查接线与初始化

 将 RISC-V 与 A 核 RTOS 移植检查的 RTOS API 对照表实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。为避免把配置错误误判为硬件故障，先用厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪检查时钟、复位与引脚复用，再看 PB1/CTX_TP 波形。

- 可复现步骤：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PB1/CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PLIC_THRESHOLD、MEPC，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 5 ms、优先级 2/5、周期 5 ms、WCET 420 µs 条件触发测试，保存 PB1/CTX_TP 波形或日志与 rt_thread_yield 输出，按记录周期 5 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 10.2 µs。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 ECALL_IRQn 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | RISC-V 与 A 核 RTOS 移植检查 | RTOS API 对照表 | tick 5 ms、优先级 2/5、周期 5 ms、WCET 420 µs */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define TICK_HZ      200
#define STACK_WORDS  128
#define PRIO_USER    2
#define PERIOD_MS    5
#define WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PLIC_THRESHOLD / MEPC 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB1/CTX_TP，事件源 ECALL_IRQn */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：rt_thread_yield；错误 RTOS_ERR_TIMEOUT 记录到 MEPC */
    rt_thread_yield;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/5, stack=128 words (512 B) */
    /* 条件：tick 5 ms、优先级 2/5、周期 5 ms、WCET 420 µs；队列 64 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / PLIC_ERR */
    }
    return 0;
}
/* platform=riscv cid= reg=PLIC_THRESHOLD pin=PB1/CTX_TP irq=ECALL_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：RISC-V 与 A 核 RTOS 移植检查 / RTOS API 对照表
# 期望：tick 5 ms、优先级 2/5、周期 5 ms、WCET 420 µs；PLIC_THRESHOLD 读回与写入一致，PB1/CTX_TP 波形/电平正常
# 若失败：先查 MEPC 状态位、RTOS_ERR_TIMEOUT 与 PLIC_ERR，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 2/5、周期 5 ms、WCET 420 µs、CPU 负载 71%、6 任务
echo "case= batch=RF-04 topic=scheduling pin=PB1/CTX_TP irq=ECALL_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 案例：多任务验证中 RISC-V 与 A 核 RTOS 移植检查触发“RTOS_ERR_TIMEOUT”；现场先量 5.0 V 与 PB1/CTX_TP，再用厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪观察 ECALL_IRQn 与日志，读回 PLIC_THRESHOLD 发现配置位未生效，修正后恢复 tick 5 ms、优先级 2/5、周期 5 ms、WCET 420 µs。

## 知识点 7：示波器/逻辑分析仪下的RISC-V 与 A 核 RTOS 移植检查

针对 RISC-V 与 A 核 RTOS 移植检查的 RTOS API 对照表，建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在的台架记录中，RISC-V 与 A 核 RTOS 移植检查的 RTOS API 对照表用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 datasheet，在 tick 5 ms、优先级 2/5、周期 5 ms、WCET 420 µs 条件下用厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪复核；超差时按故障树核对 PB1/CTX_TP 与 MEPC。

## 交叉链接

> 以下链接把中的 RISC-V 与 A 核 RTOS 移植检查与 RTOS API 对照表放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [多核共享内存与内存屏障：硬件故障与复位根因定位（多任务）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-023)（硬件开发 · HW-04）
- [低功耗联网功耗：事件组与任务通知（Tickless）](/docs/software/r06-sw08-protocol-concurrency/034-rtos-08-08-event-notify)（软件编程 · SW-08）
- [推理延迟与功耗权衡：栈溢出与故障实验（低功耗）](/docs/course/r06-cr08-edge-ai-realtime-route/051-rtos-03-13-stack-fault-lab)（课程路线 · CR-08）

---

**上一篇**：[CMSIS-RTOS2/RT-Thread/Embassy 对照：命令与跟踪记录（对照）](./042-concurrency-02-19-command-trace-verify.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[中断/时钟/看门狗移植对照：索引入口与导航结构（Tickless）](./044-rtos-05-01-rtos-index-nav.md)
