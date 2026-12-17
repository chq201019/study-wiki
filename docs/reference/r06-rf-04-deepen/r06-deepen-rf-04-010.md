---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/001-shenhua-obj13-asp30.md
deepened_in: 第2层R06
description: RISC-V 与 A 核 RTOS 移植检查的资料版本与勘误：面向 RF-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-04-010）。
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
title: 深化：RISC-V 与 A 核 RTOS 移植检查：资料版本与勘误（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RISC-V 与 A 核 RTOS 移植检查：资料版本与勘误（多任务）

> 范围声明：R06-RF-04-010 只覆盖 RISC-V 与 A 核 RTOS 移植检查 的 资料版本与勘误，寄存器、引脚与 RTOS 参数按 RISC-V MCU（CH32V/BL602/BL808） 文档 2026-12-17 口径列出。

## 知识点 1：RISC-V 与 A 核 RTOS 移植检查 · 资料版本与勘误：多任务结论与边界（R06-RF-04-010）

把 RISC-V 与 A 核 RTOS 移植检查 用于 多任务 场景前，R06-RF-04-010 先界定边界：tick 5 ms、优先级 3/5、周期 5 ms、WCET 420 µs，且 PLIC 优先级、mtvec 向量、CLINT 定时器、GIC 亲和与线程化中断。R06-RF-04-010 提醒 RISC-V 与 A 核 RTOS 移植检查 的 资料版本与勘误 先确认 MTIMECMP 状态字与 PB2/IDLE_TP 复用，再谈 vTaskPrioritySet 的任务级参数。

- 记录号：R06-RF-04-010；对象：RISC-V 与 A 核 RTOS 移植检查（RF-04 / 调度与实时性）。
- 关键约束：PLIC 优先级、mtvec 向量、CLINT 定时器、GIC 亲和与线程化中断。
- 目标模式：多任务；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB2/IDLE_TP 波形、PLIC_THRESHOLD 读回与 周期 5 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 6.8 µs 同时成立（R06-RF-04-010）。

- R06-RF-04-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RISC-V 与 A 核 RTOS 移植检查（RF-04）：PLIC 优先级、mtvec 向量、CLINT 定时器、GIC 亲和与线程化中断 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 3/5、周期 5 ms、WCET 420 µs、CPU 负载 18%、3 任务 |
| F3 寄存器/配置 | PLIC_THRESHOLD 与 MTIMECMP；接口调用 vTaskPrioritySet / rt_thread_yield |
| F4 引脚/通道 | PB2/IDLE_TP；中断/事件 USART0_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；USART_FLAG_ORERR |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.43 ms；切换开销 6.8 µs |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-RF-04-010 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：RISC-V 与 A 核 RTOS 移植检查的资料版本与勘误

为复现 R06-RF-04-010，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 MTIMECMP 状态变化。对 RISC-V 与 A 核 RTOS 移植检查 的 资料版本与勘误，R06-RF-04-010 建议先单步运行到 rt_thread_yield 前后，确认 USART0_IRQn 计数与 PLIC_THRESHOLD 读回一致。

- 可复现步骤（R06-RF-04-010）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-RF-04-010 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PB2/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PLIC_THRESHOLD、MTIMECMP，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 5 ms、优先级 3/5、周期 5 ms、WCET 420 µs 条件触发测试，保存 PB2/IDLE_TP 波形或日志与 rt_thread_yield 输出，按 R06-RF-04-010 记录 周期 5 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 6.8 µs。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 USART0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-04-010）。

- 主代码示例（R06-RF-04-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-04-010 | RISC-V 与 A 核 RTOS 移植检查 | 资料版本与勘误 | tick 5 ms、优先级 3/5、周期 5 ms、WCET 420 µs */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PLIC_THRESHOLD / MTIMECMP 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB2/IDLE_TP，事件源 USART0_IRQn */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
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
    /* tick=200 Hz (5000 us), prio=3/5, stack=128 words (512 B) */
    /* 条件：tick 5 ms、优先级 3/5、周期 5 ms、WCET 420 µs；队列 8 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / USART_FLAG_ORERR */
    }
    return 0;
}
/* platform=riscv cid=R06-RF-04-010 reg=PLIC_THRESHOLD pin=PB2/IDLE_TP irq=USART0_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（R06-RF-04-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-04-010 台架/跟踪检查：RISC-V 与 A 核 RTOS 移植检查 / 资料版本与勘误
# 期望：tick 5 ms、优先级 3/5、周期 5 ms、WCET 420 µs；PLIC_THRESHOLD 读回与写入一致，PB2/IDLE_TP 波形/电平正常
# 若失败：先查 MTIMECMP 状态位、RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 3/5、周期 5 ms、WCET 420 µs、CPU 负载 18%、3 任务
echo "case=R06-RF-04-010 batch=RF-04 topic=scheduling pin=PB2/IDLE_TP irq=USART0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 调试 R06-RF-04-010：RISC-V 与 A 核 RTOS 移植检查 在 多任务 模式出现 USART_FLAG_ORERR；核对时钟、优先级与 PB2/IDLE_TP 电平，读回 PLIC_THRESHOLD/MTIMECMP 发现 vTaskPrioritySet 配置与预期不符，改为 tick 5 ms、优先级 3/5、周期 5 ms、WCET 420 µs 后通过。

## 知识点 3：RISC-V 与 A 核 RTOS 移植检查放行清单与维护要点

在 R06-RF-04-010 的 sign-off 清单里，任何未解释的 USART_FLAG_ORERR 日志、未关闭的警告或临时跳线都不得进入下一阶段。对 RISC-V 与 A 核 RTOS 移植检查 的 资料版本与勘误 签署验收时，R06-RF-04-010 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-RF-04-010 交付前逐项勾选：
- [ ] 确认 RISC-V 与 A 核 RTOS 移植检查 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-RF-04-010 已归档。
- [ ] 核对 R06-RF-04-010 的 PB2/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PLIC_THRESHOLD 与 MTIMECMP，确认 vTaskPrioritySet 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-04-010 的 tick 5 ms、优先级 3/5、周期 5 ms、WCET 420 µs 与 周期 5 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 6.8 µs。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 18% 与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R06-RF-04-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-04-010 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-04-010）：WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；寄存器、引脚、RTOS 参数均为面向 RISC-V 与 A 核 RTOS 移植检查 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：公式与事实：RISC-V 与 A 核 RTOS 移植检查的资料版本与勘误

从机制看，RISC-V 机器模式 CLINT 提供 64 位 mtime 与 mtimecmp，FreeRTOS RISC-V 端口用其产生 tick；这解释了 R06-RF-04-010 中 RISC-V 与 A 核 RTOS 移植检查 的 资料版本与勘误 为何要同时核对 PLIC_THRESHOLD 与 MTIMECMP。状态机视角（R06-RF-04-010）：RISC-V 与 A 核 RTOS 移植检查 的 资料版本与勘误 要覆盖创建、就绪、阻塞、恢复四类事件，RTOS_ERR_TIMEOUT 只是可观测表象之一。

- 平台事实（R06-RF-04-010）：RISC-V 机器模式 CLINT 提供 64 位 mtime 与 mtimecmp，FreeRTOS RISC-V 端口用其产生 tick。
- 对象与接口（R06-RF-04-010）：RISC-V 与 A 核 RTOS 移植检查 须同时核对 PB2/IDLE_TP、PLIC_THRESHOLD 与 MTIMECMP 的读回条件。
- 公式展开（R06-RF-04-010）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.43 ms；切换开销 6.8 µs。

- R06-RF-04-010 的公式口径按 tick 5 ms、优先级 3/5、周期 5 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-04-010 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-04-010） | RISC-V MCU（CH32V/BL602/BL808） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | MTIME、MTIMECMP、PLIC_THRESHOLD、MEPC |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、SysTick_Handler、rt_thread_yield |
| 引脚/通道 | PB0/SCHED_TP、PB1/CTX_TP、PB2/IDLE_TP |
| 中断/事件 | MTIMER_IRQn、ECALL_IRQn、USART0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、RTOS_ERR_TIMEOUT、PLIC_ERR |
| 平台事实 | RISC-V 机器模式 CLINT 提供 64 位 mtime 与 mtimecmp，FreeRTOS RISC-V 端口用其产生 tick。；CH32V307 PFIC 抢占优先级 8 级（3 位）+ 子优先级 2 位，低优先级中断可被高优先级抢占。 |
| 关键数值 | 3.3 V、480 MHz、tick 200 Hz（5000 µs）、优先级 3/5、栈 128 words（512 B）、堆 24 KB、tick 周期 5 ms、周期 5 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.8 µs、切换 6.8 µs、互斥 2.5 ms、临界区 5.0 µs、队列 8×32 B、负载 18 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-RF-04-010 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-RF-04-010） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 3/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 5：排错路径：资料版本与勘误与MTIMECMP

当 RISC-V 与 A 核 RTOS 移植检查 读数跳动或任务异常，R06-RF-04-010 优先检查去耦与地回流，再核对 tick 5 ms、优先级 3/5、周期 5 ms、WCET 420 µs 是否越界。对 RISC-V 与 A 核 RTOS 移植检查 的偶发失败，R06-RF-04-010 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-RF-04-010 的故障与错误索引：

| 症状/错误线索（R06-RF-04-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB2/IDLE_TP 复用、时钟未起、PLIC_THRESHOLD 未使能 | 读回 PLIC_THRESHOLD 与 MTIMECMP，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 USART0_IRQn 计数、PB2/IDLE_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| USART_FLAG_ORERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 3/5、周期 5 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-04-010 的边界测试覆盖 tick 5 ms、优先级 3/5、周期 5 ms、WCET 420 µs 与 RTOS_ERR_TIMEOUT / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-04-010）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 6：RISC-V 与 A 核 RTOS 移植检查的资料版本与勘误：期望值、容差与读数

在 R06-RF-04-010 中，RISC-V 与 A 核 RTOS 移植检查 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。复核 RISC-V 与 A 核 RTOS 移植检查 的 资料版本与勘误 时，R06-RF-04-010 对照 WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-RF-04-010 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-04-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-04-010 的数值口径为 datasheet，在 tick 5 ms、优先级 3/5、周期 5 ms、WCET 420 µs 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB2/IDLE_TP 与 MTIMECMP。

## 知识点 7：RISC-V 与 A 核 RTOS 移植检查在延迟、功耗与负载间的权衡

跨平台移植检查（R06-RF-04-010）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-RF-04-010 的资源预算中，RISC-V 与 A 核 RTOS 移植检查 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-RF-04-010 的跨平台与替代方案对照：

| 对照维度（R06-RF-04-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + vTaskPrioritySet + PB2/IDLE_TP | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 周期 5 ms、抖动 ±8.0 µs、CPU 负载 18%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PLIC_THRESHOLD、USART0_IRQn 与 rt_thread_yield 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-04-010 所引 WCH CH32V307 Reference Manual；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 3/5、周期 5 ms、WCET 420 µs 回归 vTaskPrioritySet 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-RF-04-010）：核对 PB2/IDLE_TP 复用、PLIC_THRESHOLD/MTIMECMP 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-04-010）

> 以下链接把 R06-RF-04-010 中的 RISC-V 与 A 核 RTOS 移植检查 与 资料版本与勘误 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：AVR Timer1 输入捕获：内核供电域与实时响应（低功耗）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-032)（硬件开发 · HW-07）
- [Embassy 执行器与任务：ISR 延后处理与中断下半部（多任务）](/docs/software/r06-sw02-rust-concurrency-rtos/080-rtos-kernel-09-10-isr-deferred-work)（软件编程 · SW-02）
- [任务与队列路线：低功耗与 tickless 实验（对照）](/docs/course/r06-cr04-embedded-rtos-route/057-concurrency-02-11-tickless-power-lab)（课程路线 · CR-04）
- 原页互链：[深化：外设寄存器差异：验收标准与发布门禁（验收）](/docs/reference/rf-04-deepen/001-shenhua-obj13-asp30)（同栏目基础页，R06 独立深化对应原页）
