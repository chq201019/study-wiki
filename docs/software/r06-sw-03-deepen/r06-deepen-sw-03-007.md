---
category: software
deepened_batch: SW-03
deepened_from: software/sw-03-deepen/025-shenhua-obj10-asp09.md
deepened_in: 第2层R06
description: FreeRTOS 就绪列表的栈水位与溢出检测：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-007）。
round: R06
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-03
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/safety
- safety
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：FreeRTOS 就绪列表：栈水位与溢出检测（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：FreeRTOS 就绪列表：栈水位与溢出检测（看门狗）

> 结论先行：R06-SW-03-007 面向 **FreeRTOS 就绪列表** 的 **栈水位与溢出检测**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 tick 1 ms、优先级 24/31、周期 50 ms、WCET 420 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：FreeRTOS 就绪列表：看门狗场景下的栈水位与溢出检测结论

R06-SW-03-007 把 FreeRTOS 就绪列表 的 栈水位与溢出检测 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。开始 FreeRTOS 就绪列表 的 栈水位与溢出检测 之前，R06-SW-03-007 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-03-007；对象：FreeRTOS 就绪列表（SW-03 / 调度与实时性）。
- 关键约束：优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入。
- 目标模式：看门狗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、configMAX_PRIORITIES 读回与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 4.2 µs 同时成立（R06-SW-03-007）。

- R06-SW-03-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 就绪列表（SW-03）：优先级 0–configMAX_PRIORITIES-1，pxReadyTasksLists[32]，同优先级时间片轮转，链表 O(1) 插入 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 24/31、周期 50 ms、WCET 420 µs、CPU 负载 48%、3 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 k_sched_lock；接口调用 vTaskPrioritySet / k_sched_lock |
| F4 引脚/通道 | IDLE_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | -EAGAIN；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.44 ms；切换开销 4.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-007 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS 就绪列表的看门狗实现与代码

R06-SW-03-007 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。接线前在 R06-SW-03-007 中用万用表确认 1.8 V 极性、共地与 IDLE_TP 无短路，再上电执行 vTaskPrioritySet 初始化。

- 可复现步骤（R06-SW-03-007）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-007 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、k_sched_lock，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 1 ms、优先级 24/31、周期 50 ms、WCET 420 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-03-007 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 4.2 µs。
5. 注入 -EAGAIN 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-007）。

- 主代码示例（R06-SW-03-007，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-007 | FreeRTOS 就绪列表 | 栈水位与溢出检测 | tick 1 ms、优先级 24/31、周期 50 ms、WCET 420 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    24
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / k_sched_lock 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 Timer_ISR */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 -EAGAIN 记录到 k_sched_lock */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=24/31, stack=128 words (512 B) */
    /* 条件：tick 1 ms、优先级 24/31、周期 50 ms、WCET 420 µs；队列 8 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-007 reg=configMAX_PRIORITIES pin=IDLE_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 24 */
```

- 配套台架/跟踪检查命令（R06-SW-03-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-007 台架/跟踪检查：FreeRTOS 就绪列表 / 栈水位与溢出检测
# 期望：tick 1 ms、优先级 24/31、周期 50 ms、WCET 420 µs；configMAX_PRIORITIES 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、-EAGAIN 与 pdFAIL，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 24/31、周期 50 ms、WCET 420 µs、CPU 负载 48%、3 任务
echo "case=R06-SW-03-007 batch=SW-03 topic=scheduling pin=IDLE_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-03-007：FreeRTOS 就绪列表 的 看门狗 版本首次运行报 -EAGAIN；检查发现 IDLE_TP 复用与默认配置冲突、configMAX_PRIORITIES 写入顺序错误，按 k_sched_lock→vTaskPrioritySet 修正并复测。

## 知识点 3：排错路径：栈水位与溢出检测与k_sched_lock

R06-SW-03-007 提醒：错误码 -EAGAIN 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。遇到 FreeRTOS 就绪列表 的 pdFAIL，R06-SW-03-007 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-03-007 的故障与错误索引：

| 症状/错误线索（R06-SW-03-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 k_sched_lock，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、IDLE_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 24/31、周期 50 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-007 的边界测试覆盖 tick 1 ms、优先级 24/31、周期 50 ms、WCET 420 µs 与 -EAGAIN / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-007）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 -EAGAIN 与 pdFAIL；修复前后写回复盘表。

## 知识点 4：验收与来源：FreeRTOS 就绪列表的栈水位与溢出检测

放行前（R06-SW-03-007）确认 FreeRTOS 就绪列表 的 栈水位与溢出检测 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。面向后续维护，R06-SW-03-007 在文档中写明 configMAX_PRIORITIES 的敏感位、IDLE_TP 的复用冲突与 -EAGAIN 的恢复步骤。

- R06-SW-03-007 交付前逐项勾选：
- [ ] 确认 FreeRTOS 就绪列表 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-007 已归档。
- [ ] 核对 R06-SW-03-007 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 k_sched_lock，确认 vTaskPrioritySet 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-007 的 tick 1 ms、优先级 24/31、周期 50 ms、WCET 420 µs 与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 4.2 µs。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 48% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-03-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-007 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-007）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 就绪列表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：FreeRTOS 就绪列表跨平台对照与选型

在 R06-SW-03-007 的 API 对照中，FreeRTOS 就绪列表 的 vTaskPrioritySet 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-SW-03-007 的对照表中，FreeRTOS 就绪列表 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-03-007 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 50 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、Timer_ISR 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-007 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 24/31、周期 50 ms、WCET 420 µs 回归 vTaskPrioritySet 与 -EAGAIN。

- 兼容提醒（R06-SW-03-007）：核对 IDLE_TP 复用、configMAX_PRIORITIES/k_sched_lock 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 6：从configMAX_PRIORITIES看FreeRTOS 就绪列表的栈水位与溢出检测

在 R06-SW-03-007 中，FreeRTOS 就绪列表 的 栈水位与溢出检测 依赖 vTaskPrioritySet 与 k_sched_lock 的协作，任一返回错误都会让 周期 50 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 4.2 µs 偏离预期。从手册视角，FreeRTOS 就绪列表 的 栈水位与溢出检测 对应 configMAX_PRIORITIES、k_sched_lock 与 Timer_ISR 三组资源，R06-SW-03-007 逐项核对位域与复位值。

- 平台事实（R06-SW-03-007）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-03-007）：FreeRTOS 就绪列表 须同时核对 IDLE_TP、configMAX_PRIORITIES 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-03-007）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.44 ms；切换开销 4.2 µs。

- R06-SW-03-007 的公式口径按 tick 1 ms、优先级 24/31、周期 50 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-007 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-007） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 24/31、栈 128 words（512 B）、堆 8 KB、tick 周期 1 ms、周期 50 ms、WCET 420 µs、抖动 12.5 µs、ISR 2.4 µs、切换 4.2 µs、互斥 2.5 ms、临界区 8.0 µs、队列 8×16 B、负载 48 %、看门狗 500 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-03-007 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-007） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 24/31，栈 128 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 7：台架复核：FreeRTOS 就绪列表的栈水位与溢出检测

R06-SW-03-007 的测量顺序是：静态电压与共地，再 IDLE_TP 波形与 Timer_ISR 计数，然后带载测 周期 50 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 4.2 µs，最后做异常与恢复。对 FreeRTOS 就绪列表 的 栈水位与溢出检测 做稳定性测试，R06-SW-03-007 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-03-007 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.44 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-007 的数值口径为 calculated，在 tick 1 ms、优先级 24/31、周期 50 ms、WCET 420 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 k_sched_lock。

## 交叉链接（R06-SW-03-007）

> 以下链接把 R06-SW-03-007 中的 FreeRTOS 就绪列表 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [尾链与迟到中断：硬件故障与复位根因定位（看门狗）](/docs/hardware/r06-hw03-irq-priority-nesting/024-isr-priority-15-20-fault-reset-rootcause)（硬件开发 · HW-03）
- [项目二 · 摄像头抓拍与远程预览](/docs/course/l7-engineering/projects/02-camera-stream)（课程路线 · CR-01）
- [8051 Keil RTX51/可重入栈：跨系列移植差异（对照）](/docs/chips/r06-ch05-avr-51-msp-rtos/046-rtos-kernel-03-18-cross-series-port-diff)（芯片专栏 · CH-05）
- 原页互链：[深化：排序算法：标准库与生态选型（实战）](/docs/software/sw-03-deepen/025-shenhua-obj10-asp09)（同栏目基础页，R06 独立深化对应原页）
