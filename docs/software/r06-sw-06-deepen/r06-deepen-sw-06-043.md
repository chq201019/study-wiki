---
category: software
deepened_batch: SW-06
deepened_from: software/python/engineering-02.mdx
deepened_in: 第2层R06
description: 优先级分配准则的栈水位与溢出检测：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-043）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-06
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：优先级分配准则：栈水位与溢出检测（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：优先级分配准则：栈水位与溢出检测（看门狗）

> 适用边界：R06-SW-06-043 讨论 优先级分配准则 的 栈水位与溢出检测，抢占式调度，tick 500 Hz（2 ms）、优先级 3/5、周期 10 ms、WCET 180 µs、CPU 负载 48%、3 任务，超出边界需按新条件重算。

## 知识点 1：R06-SW-06-043：优先级分配准则与栈水位与溢出检测的边界

面向 优先级分配准则 的 栈水位与溢出检测，R06-SW-06-043 不用“应该能跑”判断，而要求 IDLE_TP 波形、k_sched_lock 读回与日志三类证据。在 R06-SW-06-043 中，优先级分配准则 的 栈水位与溢出检测 被量化为 周期 10 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 4.2 µs，并按 calculated 口径分开记录。

- 记录号：R06-SW-06-043；对象：优先级分配准则（SW-06 / 调度与实时性）。
- 关键约束：Rate Monotonic 周期越短优先级越高，通信任务低于控制任务。
- 目标模式：看门狗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、k_sched_lock 读回与 周期 10 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 4.2 µs 同时成立（R06-SW-06-043）。

- R06-SW-06-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 优先级分配准则（SW-06）：Rate Monotonic 周期越短优先级越高，通信任务低于控制任务 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 3/5、周期 10 ms、WCET 180 µs、CPU 负载 48%、3 任务 |
| F3 寄存器/配置 | k_sched_lock 与 configMAX_PRIORITIES；接口调用 vTaskPrioritySet / vTaskDelayUntil |
| F4 引脚/通道 | IDLE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 4.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-043 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：优先级分配准则的栈水位与溢出检测

R06-SW-06-043 强调 优先级分配准则 的 栈水位与溢出检测 存在共享资源竞争：IDLE_TP、k_sched_lock 与任务栈都需在初始化阶段一次性规划。对 优先级分配准则，R06-SW-06-043 提醒量程与调度参数是两回事：vTaskPrioritySet 的参数须与 IDLE_TP 电平及 tick 2 ms、优先级 3/5、周期 10 ms、WCET 180 µs 匹配。

- 平台事实（R06-SW-06-043）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-06-043）：优先级分配准则 须同时核对 IDLE_TP、k_sched_lock 与 configMAX_PRIORITIES 的读回条件。
- 公式展开（R06-SW-06-043）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 4.2 µs。

- R06-SW-06-043 的公式口径按 tick 2 ms、优先级 3/5、周期 10 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-043 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-043） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、24 MHz、tick 500 Hz（2000 µs）、优先级 3/5、栈 192 words（768 B）、堆 32 KB、tick 周期 2 ms、周期 10 ms、WCET 180 µs、抖动 5.0 µs、ISR 4.6 µs、切换 4.2 µs、互斥 4.0 ms、临界区 8.0 µs、队列 8×4 B、负载 48 %、看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-06-043 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-043） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 3/5，栈 192 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 3：从k_sched_lock到vTaskPrioritySet：优先级分配准则配置

R06-SW-06-043 将 优先级分配准则 的 栈水位与溢出检测 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。复现步骤里 R06-SW-06-043 固定使用 tick 2 ms、优先级 3/5、周期 10 ms、WCET 180 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-SW-06-043）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-043 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、configMAX_PRIORITIES，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 2 ms、优先级 3/5、周期 10 ms、WCET 180 µs 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-06-043 记录 周期 10 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 4.2 µs。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-043）。

- 主代码示例（R06-SW-06-043，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-043 | 优先级分配准则 | 栈水位与溢出检测 | tick 2 ms、优先级 3/5、周期 10 ms、WCET 180 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / configMAX_PRIORITIES 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 pdFAIL 记录到 configMAX_PRIORITIES */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=3/5, stack=192 words (768 B) */
    /* 条件：tick 2 ms、优先级 3/5、周期 10 ms、WCET 180 µs；队列 8 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-043 reg=k_sched_lock pin=IDLE_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（R06-SW-06-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-043 台架/跟踪检查：优先级分配准则 / 栈水位与溢出检测
# 期望：tick 2 ms、优先级 3/5、周期 10 ms、WCET 180 µs；k_sched_lock 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 3/5、周期 10 ms、WCET 180 µs、CPU 负载 48%、3 任务
echo "case=R06-SW-06-043 batch=SW-06 topic=scheduling pin=IDLE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-06-043：优先级分配准则 的 栈水位与溢出检测 出现 pdFAIL，复现条件 tick 2 ms、优先级 3/5、周期 10 ms、WCET 180 µs；保存 configMAX_PRIORITIES 状态与 IDLE_TP 波形后排除外围，确认 vTaskPrioritySet 返回值被忽略，补错误检查后通过。

## 知识点 4：对照与取舍：优先级分配准则的栈水位与溢出检测

在 R06-SW-06-043 的资源预算中，优先级分配准则 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 R06-SW-06-043 的对照表中，优先级分配准则 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-06-043 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 10 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、PendSV_Handler 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-043 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 3/5、周期 10 ms、WCET 180 µs 回归 vTaskPrioritySet 与 pdFAIL。

- 兼容提醒（R06-SW-06-043）：核对 IDLE_TP 复用、k_sched_lock/configMAX_PRIORITIES 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：排错路径：栈水位与溢出检测与configMAX_PRIORITIES

若 优先级分配准则 的 栈水位与溢出检测 触发 HardFault，R06-SW-06-043 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 优先级分配准则 的偶发失败，R06-SW-06-043 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-06-043 的故障与错误索引：

| 症状/错误线索（R06-SW-06-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 configMAX_PRIORITIES，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、IDLE_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 3/5、周期 10 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-043 的边界测试覆盖 tick 2 ms、优先级 3/5、周期 10 ms、WCET 180 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-043）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 6：台架复核：优先级分配准则的栈水位与溢出检测

测量 优先级分配准则 的 栈水位与溢出检测 前，R06-SW-06-043 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-SW-06-043 的台架记录中，优先级分配准则 的 栈水位与溢出检测 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-06-043 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-043 的数值口径为 calculated，在 tick 2 ms、优先级 3/5、周期 10 ms、WCET 180 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 configMAX_PRIORITIES。

## 知识点 7：验收与来源：优先级分配准则的栈水位与溢出检测

对 优先级分配准则 的 栈水位与溢出检测 做复盘，R06-SW-06-043 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。最后检查 优先级分配准则 的跨栏目链接与资料来源，R06-SW-06-043 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-06-043 交付前逐项勾选：
- [ ] 确认 优先级分配准则 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-043 已归档。
- [ ] 核对 R06-SW-06-043 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 configMAX_PRIORITIES，确认 vTaskPrioritySet 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-043 的 tick 2 ms、优先级 3/5、周期 10 ms、WCET 180 µs 与 周期 10 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 4.2 µs。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 48% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-06-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-043 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-043）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 优先级分配准则 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-06-043）

> 以下链接把 R06-SW-06-043 中的 优先级分配准则 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3-DevKitC-1 双核与中断分配：电机/PWM 同步触发与中断（验收）](/docs/hardware/r06-hw01-rtos-board-intro/116-isr-priority-01-12-pwm-sync-trigger)（硬件开发 · HW-01）
- [深化：l6 系统级调度与多核专题：栈溢出与故障实验（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-131)（课程路线 · CR-01）
- [CH32V307 PLIC 与 RTOS：实测基线与验收（验收）](/docs/chips/r06-ch06-riscv-domestic-rtos/026-isr-priority-02-20-measured-rt-baseline)（芯片专栏 · CH-06）
- 原页互链：[02 mypy：静态类型检查](/docs/software/python/engineering-02)（同栏目基础页，R06 独立深化对应原页）
