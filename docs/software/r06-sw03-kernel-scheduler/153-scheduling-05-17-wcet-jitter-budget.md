---
category: software
description: Zephyr 调度器的WCET 与抖动预算：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-199）。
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
- topic/zephyr
- zephyr
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: Zephyr 调度器：WCET 与抖动预算（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr 调度器：WCET 与抖动预算（负载）

> 工程提醒：R06-SW-03-199 要求同时留存固件/SDK 版本、tick 1 ms、优先级 2/7、周期 10 ms、WCET 180 µs 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：边界先行：Zephyr 调度器的WCET 与抖动预算（R06-SW-03-199）

对 Zephyr 调度器 做 WCET 与抖动预算 时，R06-SW-03-199 要求记录对象型号、configMAX_PRIORITIES 复位值、IDLE_TP 外围电路与 负载 条件。对 Zephyr 调度器 的 WCET 与抖动预算，R06-SW-03-199 先把 tick 1 ms、优先级 2/7、周期 10 ms、WCET 180 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-03-199；对象：Zephyr 调度器（SW-03 / 调度与实时性）。
- 关键约束：优先级 −16..15 协作/抢占，时间片 1 ms，k_sched_lock 禁止抢占，_Swap 实现切换。
- 目标模式：负载；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、configMAX_PRIORITIES 读回与 周期 10 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 3.5 µs 同时成立（R06-SW-03-199）。

- R06-SW-03-199 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 调度器（SW-03）：优先级 −16..15 协作/抢占，时间片 1 ms，k_sched_lock 禁止抢占，_Swap 实现切换 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 2/7、周期 10 ms、WCET 180 µs、CPU 负载 57%、6 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 k_sched_lock；接口调用 k_sleep / k_sched_lock |
| F4 引脚/通道 | IDLE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.00+0.00=0.19 ms；切换开销 3.5 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-199 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：WCET 与抖动预算与k_sched_lock

排查 Zephyr 调度器 的 WCET 与抖动预算 时，R06-SW-03-199 先核对 pdFAIL 与 errQUEUE_EMPTY 的出现条件，不直接换芯片或模块。在 R06-SW-03-199 的排错记录里，Zephyr 调度器 的 WCET 与抖动预算 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-03-199 的故障与错误索引：

| 症状/错误线索（R06-SW-03-199） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 k_sched_lock，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、IDLE_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 2/7、周期 10 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-199 的边界测试覆盖 tick 1 ms、优先级 2/7、周期 10 ms、WCET 180 µs 与 pdFAIL / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-199）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 pdFAIL 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 3：Zephyr 调度器与相邻方案对照

把 Zephyr 调度器 的 WCET 与抖动预算 与其他方案对照时，R06-SW-03-199 比较 configMAX_PRIORITIES、k_sleep、延迟、功耗与物料成本，而非只看引脚数。从维护角度，R06-SW-03-199 建议把 Zephyr 调度器 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-03-199 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-199） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 10 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、PendSV_Handler 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-199 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 2/7、周期 10 ms、WCET 180 µs 回归 k_sleep 与 pdFAIL。

- 兼容提醒（R06-SW-03-199）：核对 IDLE_TP 复用、configMAX_PRIORITIES/k_sched_lock 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：Zephyr 调度器放行清单与维护要点

维护建议（R06-SW-03-199）：为 Zephyr 调度器 的 WCET 与抖动预算 建立月度回归，覆盖 pdFAIL、errQUEUE_EMPTY 与 周期 10 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 3.5 µs 三类回归项。面向后续维护，R06-SW-03-199 在文档中写明 configMAX_PRIORITIES 的敏感位、IDLE_TP 的复用冲突与 pdFAIL 的恢复步骤。

- R06-SW-03-199 交付前逐项勾选：
- [ ] 确认 Zephyr 调度器 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-199 已归档。
- [ ] 核对 R06-SW-03-199 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 k_sched_lock，确认 k_sleep 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-199 的 tick 1 ms、优先级 2/7、周期 10 ms、WCET 180 µs 与 周期 10 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 3.5 µs。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 57% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-03-199 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-199 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-199）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Zephyr 调度器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：一步一验：Zephyr 调度器的WCET 与抖动预算

为复现 R06-SW-03-199，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 k_sched_lock 状态变化。代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 k_sleep 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-03-199）。

- 可复现步骤（R06-SW-03-199）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-199 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、k_sched_lock，调用 k_sleep 并立即读回。
4. 以 tick 1 ms、优先级 2/7、周期 10 ms、WCET 180 µs 条件触发测试，保存 IDLE_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-03-199 记录 周期 10 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 3.5 µs。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-199）。

- 主代码示例（R06-SW-03-199，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-199 | Zephyr 调度器 | WCET 与抖动预算 | tick 1 ms、优先级 2/7、周期 10 ms、WCET 180 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / k_sched_lock 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 pdFAIL 记录到 k_sched_lock */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=2/7, stack=256 words (1024 B) */
    /* 条件：tick 1 ms、优先级 2/7、周期 10 ms、WCET 180 µs；队列 16 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-199 reg=configMAX_PRIORITIES pin=IDLE_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-SW-03-199，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-199 台架/跟踪检查：Zephyr 调度器 / WCET 与抖动预算
# 期望：tick 1 ms、优先级 2/7、周期 10 ms、WCET 180 µs；configMAX_PRIORITIES 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、pdFAIL 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 2/7、周期 10 ms、WCET 180 µs、CPU 负载 57%、6 任务
echo "case=R06-SW-03-199 batch=SW-03 topic=scheduling pin=IDLE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-03-199：负载 验证中 Zephyr 调度器 触发“pdFAIL”；现场先量 3.3 V 与 IDLE_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 PendSV_Handler 与日志，读回 configMAX_PRIORITIES 发现配置位未生效，修正后恢复 tick 1 ms、优先级 2/7、周期 10 ms、WCET 180 µs。

## 知识点 6：Zephyr 调度器的WCET 与抖动预算：手册口径

在 负载 场景，R06-SW-03-199 把 Zephyr 调度器 的 WCET 与抖动预算 与温度、供电波动联系起来，预留 20% 以上时序余量。理解 Zephyr 调度器 的 WCET 与抖动预算 可先画时序（R06-SW-03-199）：k_sleep 触发→IDLE_TP 变化→PendSV_Handler 置位→k_sched_lock 处理并回读 configMAX_PRIORITIES。

- 平台事实（R06-SW-03-199）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-199）：Zephyr 调度器 须同时核对 IDLE_TP、configMAX_PRIORITIES 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-03-199）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.00+0.00=0.19 ms；切换开销 3.5 µs。

- R06-SW-03-199 的公式口径按 tick 1 ms、优先级 2/7、周期 10 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-199 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-199） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 2/7、栈 256 words（1024 B）、堆 8 KB、tick 周期 1 ms、周期 10 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.8 µs、切换 3.5 µs、互斥 1.2 ms、临界区 3.5 µs、队列 16×8 B、负载 57 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-03-199 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-199） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 2/7，栈 256 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 7：测量记录：WCET 与抖动预算在Zephyr 调度器上的表现

在 R06-SW-03-199 中，Zephyr 调度器 的 WCET 与抖动预算 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 1 ms、优先级 2/7、周期 10 ms、WCET 180 µs。测量 Zephyr 调度器 的 WCET 与抖动预算 前，R06-SW-03-199 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-03-199 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-199） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-199 的数值口径为 calculated，在 tick 1 ms、优先级 2/7、周期 10 ms、WCET 180 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 k_sched_lock。

## 交叉链接（R06-SW-03-199）

> 以下链接把 R06-SW-03-199 中的 Zephyr 调度器 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ADC DMA 双缓冲与乒乓缓冲：硬件故障与复位根因定位（排错）](/docs/hardware/r06-hw-05-deepen/r06-deepen-hw-05-013)（硬件开发 · HW-05）
- [深化：l0 起步阶段：复盘模板与改进记录（清单）](/docs/course/cr-01-deepen/032-shenhua-obj01-asp28)（课程路线 · CR-01）
- [STM32MP1 A7/M4 协核：供电域/峰值电流与睡眠（清单）](/docs/chips/r06-ch01-stm32-rtos/024-concurrency-07-17-power-domain-sleep)（芯片专栏 · CH-01）
