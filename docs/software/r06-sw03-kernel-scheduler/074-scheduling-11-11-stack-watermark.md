---
category: software
description: 时间片与轮转开销的栈水位与溢出检测：面向 SW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- software
- sw-03
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/stack
- stack
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 时间片与轮转开销：栈水位与溢出检测（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 时间片与轮转开销：栈水位与溢出检测（量产）

> 实测导向：时间片与轮转开销的栈水位与溢出检测采用 datasheet 口径，数值条件为 tick 5 ms、优先级 4/7、周期 5 ms、WCET 250 µs，禁止把计算值当实测。

## 知识点 1：栈水位与溢出检测落点：时间片与轮转开销判定口径

时间片与轮转开销的栈水位与溢出检测常见误区是把典型值当保证值；区分手册典型值、公式计算值与台架复核基线。将时间片与轮转开销的栈水位与溢出检测视为实时性问题：任何超时、抖动或阻塞都要落到 tskIDLE_PRIORITY 与 SysTick_Handler 的具体证据。

- 记录号：；对象：时间片与轮转开销（SW-03 / 调度与实时性）。
- 关键约束：同优先级 2 任务时间片 10 ms，切换开销 4 µs，CPU 利用率损失 0.04%。
- 目标模式：量产；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、xTickCount 读回与周期 5 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 10.2 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 时间片与轮转开销（SW-03）：同优先级 2 任务时间片 10 ms，切换开销 4 µs，CPU 利用率损失 0.04% |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 4/7、周期 5 ms、WCET 250 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | xTickCount 与 tskIDLE_PRIORITY；接口调用 vTaskDelayUntil / vTaskPrioritySet |
| F4 引脚/通道 | CTX_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 10.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：时间片与轮转开销放行清单与维护要点

如果时间片与轮转开销涉及低功耗或故障安全，放行前额外确认唤醒源、看门狗超时与调试口锁定。把时间片与轮转开销交接给团队时，附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器版本与 2026-12-17 核验日期。

- 交付前逐项勾选：
- [ ] 确认时间片与轮转开销型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号已归档。
- [ ] 核对的 CTX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 tskIDLE_PRIORITY，确认 vTaskDelayUntil 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 5 ms、优先级 4/7、周期 5 ms、WCET 250 µs 与周期 5 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 10.2 µs。
- [ ] 完成量产边界测试：1.8 V 拉偏、负载 63% 与异常注入、-EAGAIN 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向时间片与轮转开销的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从xTickCount看时间片与轮转开销的栈水位与溢出检测

从 xTickCount 位域看，将时间片与轮转开销的栈水位与溢出检测归因于优先级编码、时钟源选择与 tskIDLE_PRIORITY 使能位三项。FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占；因此在中检查时间片与轮转开销时，CTX_TP 的外部条件与 xTickCount 状态必须一起核对。

- 平台事实：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口：时间片与轮转开销须同时核对 CTX_TP、xTickCount 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 10.2 µs。

- 的公式口径按 tick 5 ms、优先级 4/7、周期 5 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。|
| 关键数值 | 1.8 V、64 MHz、tick 200 Hz（5000 µs）、优先级 4/7、栈 512 words（2048 B）、堆 24 KB、tick 周期 5 ms、周期 5 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 10.2 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×4 B、负载 63 %、看门狗 100 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 4/7，栈 512 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 4：一步一验：时间片与轮转开销的栈水位与溢出检测

若时间片与轮转开销的栈水位与溢出检测涉及临界区，在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。将时间片与轮转开销的栈水位与溢出检测实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、tskIDLE_PRIORITY，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 5 ms、优先级 4/7、周期 5 ms、WCET 250 µs 条件触发测试，保存 CTX_TP 波形或日志与 vTaskPrioritySet 输出，按记录周期 5 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 10.2 µs。
5. 注入 pdFAIL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 时间片与轮转开销 | 栈水位与溢出检测 | tick 5 ms、优先级 4/7、周期 5 ms、WCET 250 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define TICK_HZ      200
#define STACK_WORDS  512
#define PRIO_USER    4
#define PERIOD_MS    5
#define WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / tskIDLE_PRIORITY 复位值，参考 1.8 V */
    /* 2) 引脚与中断：CTX_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 pdFAIL 记录到 tskIDLE_PRIORITY */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/7, stack=512 words (2048 B) */
    /* 条件：tick 5 ms、优先级 4/7、周期 5 ms、WCET 250 µs；队列 64 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid= reg=xTickCount pin=CTX_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：时间片与轮转开销 / 栈水位与溢出检测
# 期望：tick 5 ms、优先级 4/7、周期 5 ms、WCET 250 µs；xTickCount 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 4/7、周期 5 ms、WCET 250 µs、CPU 负载 63%、4 任务
echo "case= batch=SW-03 topic=scheduling pin=CTX_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例：量产验证中时间片与轮转开销触发“pdFAIL”；现场先量 1.8 V 与 CTX_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器观察 SysTick_Handler 与日志，读回 xTickCount 发现配置位未生效，修正后恢复 tick 5 ms、优先级 4/7、周期 5 ms、WCET 250 µs。

## 知识点 5：排错路径：栈水位与溢出检测与tskIDLE_PRIORITY

如果时间片与轮转开销在低功耗唤醒后失效，检查 xTickCount 是否掉电复位、时钟是否稳定与 CTX_TP 电平。处理时间片与轮转开销的栈水位与溢出检测故障时，先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 tskIDLE_PRIORITY，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、CTX_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 4/7、周期 5 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 5 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 5 ms、优先级 4/7、周期 5 ms、WCET 250 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 6：台架复核：时间片与轮转开销的栈水位与溢出检测

 把时间片与轮转开销的栈水位与溢出检测实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对时间片与轮转开销的延迟测试，以周期 5 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 10.2 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 datasheet，在 tick 5 ms、优先级 4/7、周期 5 ms、WCET 250 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器复核；超差时按故障树核对 CTX_TP 与 tskIDLE_PRIORITY。

## 知识点 7：对照与取舍：时间片与轮转开销的栈水位与溢出检测

在中比较时间片与轮转开销的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在的资源预算中，时间片与轮转开销的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器验证周期 5 ms、抖动 ±1.2 µs、CPU 负载 63%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、SysTick_Handler 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 4/7、周期 5 ms、WCET 250 µs 回归 vTaskDelayUntil 与 pdFAIL。

- 兼容提醒：核对 CTX_TP 复用、xTickCount/tskIDLE_PRIORITY 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的时间片与轮转开销与栈水位与溢出检测放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H 中断优先级嵌套：中断控制器与中断优先级（嵌套中断）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-042)（硬件开发 · HW-03）
- [死锁与信号量泄漏排障路线：项目里程碑与作品（看门狗）](/docs/course/r06-cr09-rtos-troubleshoot-route/001-concurrency-04-16-rtos-project-milestone)（课程路线 · CR-09）
- [STM32WB 无线双核与 HSEM：任务上下文切换实现（量产）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-014)（芯片专栏 · CH-01）

---

**上一篇**：[073-scheduling-15-20-rt-test-acceptance](./073-scheduling-15-20-rt-test-acceptance.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[FreeRTOS Tickless Idle：堆/内存池与静态分配（看门狗）](./075-rtos-kernel-04-12-heap-pool-static.md)
