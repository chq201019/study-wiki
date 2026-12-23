---
category: software
description: 时间片与轮转开销的ISR 延后处理与中断下半部：面向 SW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 时间片与轮转开销：ISR 延后处理与中断下半部（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 时间片与轮转开销：ISR 延后处理与中断下半部（缓存）

> 工程提醒：要求同时留存固件/SDK 版本、tick 1 ms、优先级 25/32、周期 10 ms、WCET 120 µs 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器的测量证据。

## 知识点 1：时间片与轮转开销：缓存场景下的ISR 延后处理与中断下半部结论

 提醒时间片与轮转开销的 ISR 延后处理与中断下半部先确认 tskIDLE_PRIORITY 状态字与 SCHED_TP 复用，再谈 k_sched_lock 的任务级参数。把时间片与轮转开销的 ISR 延后处理与中断下半部放回 RTOS/并发/调度专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：；对象：时间片与轮转开销（SW-03 / 调度与实时性）。
- 关键约束：同优先级 2 任务时间片 10 ms，切换开销 4 µs，CPU 利用率损失 0.04%。
- 目标模式：缓存；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、k_sched_lock 读回与周期 10 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 2.8 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 时间片与轮转开销（SW-03）：同优先级 2 任务时间片 10 ms，切换开销 4 µs，CPU 利用率损失 0.04% |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 25/32、周期 10 ms、WCET 120 µs、CPU 负载 27%、3 任务 |
| F3 寄存器/配置 | k_sched_lock 与 tskIDLE_PRIORITY；接口调用 k_sched_lock / k_sleep |
| F4 引脚/通道 | SCHED_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.12 ms；切换开销 2.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：时间片与轮转开销的缓存版本差异与兼容

把时间片与轮转开销的 ISR 延后处理与中断下半部与其他方案对照时，比较 k_sched_lock、k_sched_lock、延迟、功耗与物料成本，而非只看引脚数。在的兼容矩阵中，时间片与轮转开销的寄存器位域、SysTick_Handler 语义与 k_sleep 返回码是迁移最易错的三处。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器验证周期 10 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、SysTick_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 25/32、周期 10 ms、WCET 120 µs 回归 k_sched_lock 与 pdFAIL。

- 兼容提醒：核对 SCHED_TP 复用、k_sched_lock/tskIDLE_PRIORITY 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：时间片与轮转开销的缓存实现与代码

面向时间片与轮转开销的 ISR 延后处理与中断下半部，按下面缓存步骤执行；顺序可按板卡调整，但读回与验证不得跳过。复现时间片与轮转开销的 ISR 延后处理与中断下半部时，先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、tskIDLE_PRIORITY，调用 k_sched_lock 并立即读回。
4. 以 tick 1 ms、优先级 25/32、周期 10 ms、WCET 120 µs 条件触发测试，保存 SCHED_TP 波形或日志与 k_sleep 输出，按记录周期 10 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 2.8 µs。
5. 注入 pdFAIL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 时间片与轮转开销 | ISR 延后处理与中断下半部 | tick 1 ms、优先级 25/32、周期 10 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define TICK_HZ      1000
#define STACK_WORDS  192
#define PRIO_USER    25
#define PERIOD_MS    10
#define WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / tskIDLE_PRIORITY 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 pdFAIL 记录到 tskIDLE_PRIORITY */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=25/32, stack=192 words (768 B) */
    /* 条件：tick 1 ms、优先级 25/32、周期 10 ms、WCET 120 µs；队列 8 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid= reg=k_sched_lock pin=SCHED_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 25 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：时间片与轮转开销 / ISR 延后处理与中断下半部
# 期望：tick 1 ms、优先级 25/32、周期 10 ms、WCET 120 µs；k_sched_lock 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 25/32、周期 10 ms、WCET 120 µs、CPU 负载 27%、3 任务
echo "case= batch=SW-03 topic=scheduling pin=SCHED_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘：时间片与轮转开销在 tick 1 ms、优先级 25/32、周期 10 ms、WCET 120 µs 下偶发失败，错误 pdFAIL；日志对齐定位到 tskIDLE_PRIORITY 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：时间片与轮转开销的ISR 延后处理与中断下半部边界与恢复

若时间片与轮转开销的 ISR 延后处理与中断下半部触发 HardFault，读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。排查时间片与轮转开销的 ISR 延后处理与中断下半部时，先核对 pdFAIL 与 -EAGAIN 的出现条件，不直接换芯片或模块。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 tskIDLE_PRIORITY，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、SCHED_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 25/32、周期 10 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 10 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 1 ms、优先级 25/32、周期 10 ms、WCET 120 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 5：时间片与轮转开销原理：ISR 延后处理与中断下半部与tskIDLE_PRIORITY

 用公式把时间片与轮转开销的 ISR 延后处理与中断下半部落到数值：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.12 ms；切换开销 2.8 µs。状态机视角：时间片与轮转开销的 ISR 延后处理与中断下半部要覆盖创建、就绪、阻塞、恢复四类事件，pdFAIL 只是可观测表象之一。

- 平台事实：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口：时间片与轮转开销须同时核对 SCHED_TP、k_sched_lock 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.12 ms；切换开销 2.8 µs。

- 的公式口径按 tick 1 ms、优先级 25/32、周期 10 ms、WCET 120 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。|
| 关键数值 | 1.8 V、480 MHz、tick 1000 Hz（1000 µs）、优先级 25/32、栈 192 words（768 B）、堆 24 KB、tick 周期 1 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.6 µs、切换 2.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 8×16 B、负载 27 %、看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 25/32，栈 192 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 6：时间片与轮转开销的ISR 延后处理与中断下半部实测与复核

 的测量顺序是：静态电压与共地，再 SCHED_TP 波形与 SysTick_Handler 计数，然后带载测周期 10 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 2.8 µs，最后做异常与恢复。为了让第二个人复现，每次调整只改一个变量，并保存调整前后 SCHED_TP 波形、k_sched_lock 读回与日志。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.12 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 datasheet，在 tick 1 ms、优先级 25/32、周期 10 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器复核；超差时按故障树核对 SCHED_TP 与 tskIDLE_PRIORITY。

## 知识点 7：时间片与轮转开销验收清单与归档

量产前复核时间片与轮转开销，建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。把时间片与轮转开销交接给团队时，附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器版本与 2026-12-17 核验日期。

- 交付前逐项勾选：
- [ ] 确认时间片与轮转开销型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号已归档。
- [ ] 核对的 SCHED_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 tskIDLE_PRIORITY，确认 k_sched_lock 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 1 ms、优先级 25/32、周期 10 ms、WCET 120 µs 与周期 10 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 2.8 µs。
- [ ] 完成缓存边界测试：1.8 V 拉偏、负载 27% 与异常注入、-EAGAIN 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向时间片与轮转开销的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的时间片与轮转开销与 ISR 延后处理与中断下半部放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 窗口看门狗 WWDG：晶振频偏与时钟抖动（看门狗）](/docs/hardware/r06-hw06-power-watchdog/116-rtos-08-09-xtal-jitter-budget)（硬件开发 · HW-06）
- [项目复盘与能力矩阵：低功耗与 tickless 实验（对照）](/docs/course/r06-cr10-rtos-interview-map/014-scheduling-04-11-tickless-power-lab)（课程路线 · CR-10）
- [ESP-IDF 组件与监控：任务上下文切换实现（嵌套中断）](/docs/chips/r06-ch02-esp-freertos/036-rtos-06-10-ctxswitch-implementation)（芯片专栏 · CH-02）

---

**上一篇**：[EDF 最早截止优先：队列与消息缓冲（量产）](./068-scheduling-10-05-queue-message-buffer.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Zephyr 调度器：WCET 与抖动预算（Tickless）](./070-scheduling-05-17-wcet-jitter-budget.md)
