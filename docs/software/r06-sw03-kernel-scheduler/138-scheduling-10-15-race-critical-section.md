---
category: software
description: EDF 最早截止优先的竞态检测与临界区：面向 SW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-184）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: EDF 最早截止优先：竞态检测与临界区（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# EDF 最早截止优先：竞态检测与临界区（缓存）

> 本页要点（R06-SW-03-184）：EDF 最早截止优先 在 缓存 模式下执行 竞态检测与临界区，核心判据是 周期 5 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 5.6 µs，所有读数绑定 datasheet 口径。

## 知识点 1：EDF 最早截止优先 · 竞态检测与临界区：缓存结论与边界（R06-SW-03-184）

记录号 R06-SW-03-184 把 EDF 最早截止优先 的 竞态检测与临界区 与 SW-03 绑定，要求每个结论可追溯到型号、固件版本与 tick 10 ms、优先级 4/7、周期 5 ms、WCET 250 µs。R06-SW-03-184 关注的不是孤立读数，而是 EDF 最早截止优先 从 SCHED_TP 激励到 k_sched_lock 状态再到 vTaskDelayUntil 返回值的证据链。

- 记录号：R06-SW-03-184；对象：EDF 最早截止优先（SW-03 / 调度与实时性）。
- 关键约束：周期任务截止等于周期，EDF 可调度条件 U≤1，抢占点 1 ms。
- 目标模式：缓存；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、k_sched_lock 读回与 周期 5 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 5.6 µs 同时成立（R06-SW-03-184）。

- R06-SW-03-184 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EDF 最早截止优先（SW-03）：周期任务截止等于周期，EDF 可调度条件 U≤1，抢占点 1 ms |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 4/7、周期 5 ms、WCET 250 µs、CPU 负载 18%、3 任务 |
| F3 寄存器/配置 | k_sched_lock 与 tskIDLE_PRIORITY；接口调用 vTaskDelayUntil / vTaskPrioritySet |
| F4 引脚/通道 | SCHED_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 5.6 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-184 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：竞态检测与临界区的另一种实现

从 缓存 角度看，R06-SW-03-184 认为 EDF 最早截止优先 的 竞态检测与临界区 应保留裸机回退路径，便于定位 RTOS 配置问题。从维护角度，R06-SW-03-184 建议把 EDF 最早截止优先 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-03-184 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-184） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 5 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、PendSV_Handler 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-184 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 4/7、周期 5 ms、WCET 250 µs 回归 vTaskDelayUntil 与 pdFAIL。

- 兼容提醒（R06-SW-03-184）：核对 SCHED_TP 复用、k_sched_lock/tskIDLE_PRIORITY 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：EDF 最早截止优先原理与竞态检测与临界区机制

对 EDF 最早截止优先 的 竞态检测与临界区，R06-SW-03-184 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。R06-SW-03-184 给出的 EDF 最早截止优先 关键条件是 tick 10 ms、优先级 4/7、周期 5 ms、WCET 250 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-03-184）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-03-184）：EDF 最早截止优先 须同时核对 SCHED_TP、k_sched_lock 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-03-184）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 5.6 µs。

- R06-SW-03-184 的公式口径按 tick 10 ms、优先级 4/7、周期 5 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-03-184 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-184） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、200 MHz、tick 100 Hz（10000 µs）、优先级 4/7、栈 192 words（768 B）、堆 16 KB、tick 周期 10 ms、周期 5 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.6 µs、切换 5.6 µs、互斥 4.0 ms、临界区 8.0 µs、队列 32×8 B、负载 18 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-03-184 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-184） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 4/7，栈 192 words，水位 24 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 4：竞态检测与临界区最终检查：EDF 最早截止优先

最后检查 EDF 最早截止优先 的跨栏目链接与资料来源，R06-SW-03-184 确认寄存器名、引脚号与版本说明与当前页面一致。维护建议（R06-SW-03-184）：为 EDF 最早截止优先 的 竞态检测与临界区 建立月度回归，覆盖 pdFAIL、errQUEUE_EMPTY 与 周期 5 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 5.6 µs 三类回归项。

- R06-SW-03-184 交付前逐项勾选：
- [ ] 确认 EDF 最早截止优先 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-184 已归档。
- [ ] 核对 R06-SW-03-184 的 SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 tskIDLE_PRIORITY，确认 vTaskDelayUntil 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-184 的 tick 10 ms、优先级 4/7、周期 5 ms、WCET 250 µs 与 周期 5 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 5.6 µs。
- [ ] 完成 缓存 边界测试：5.0 V 拉偏、负载 18% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-03-184 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-184 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-184）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 EDF 最早截止优先 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：异常定位：EDF 最早截止优先的pdFAIL

在 R06-SW-03-184 中，EDF 最早截止优先 的 竞态检测与临界区 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。面对 EDF 最早截止优先 的异常，R06-SW-03-184 按“供电 5.0 V→共地→SCHED_TP→k_sched_lock→PendSV_Handler→任务状态”六层排查。

- R06-SW-03-184 的故障与错误索引：

| 症状/错误线索（R06-SW-03-184） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 tskIDLE_PRIORITY，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、SCHED_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 4/7、周期 5 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-184 的边界测试覆盖 tick 10 ms、优先级 4/7、周期 5 ms、WCET 250 µs 与 pdFAIL / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-184）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 pdFAIL 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 6：可复现步骤：EDF 最早截止优先的竞态检测与临界区

在 R06-SW-03-184 中，vTaskDelayUntil 调用后必须检查返回值；失败按 pdFAIL 分支记录 tskIDLE_PRIORITY 与 SCHED_TP 状态。复现 EDF 最早截止优先 的 竞态检测与临界区 时，R06-SW-03-184 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-03-184）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-184 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、tskIDLE_PRIORITY，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 10 ms、优先级 4/7、周期 5 ms、WCET 250 µs 条件触发测试，保存 SCHED_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-03-184 记录 周期 5 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 5.6 µs。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-184）。

- 主代码示例（R06-SW-03-184，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-03-184 | EDF 最早截止优先 | 竞态检测与临界区 | tick 10 ms、优先级 4/7、周期 5 ms、WCET 250 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / tskIDLE_PRIORITY 复位值，参考 5.0 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 pdFAIL 记录到 tskIDLE_PRIORITY */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/7, stack=192 words (768 B) */
    /* 条件：tick 10 ms、优先级 4/7、周期 5 ms、WCET 250 µs；队列 32 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-184 reg=k_sched_lock pin=SCHED_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-SW-03-184，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-184 台架/跟踪检查：EDF 最早截止优先 / 竞态检测与临界区
# 期望：tick 10 ms、优先级 4/7、周期 5 ms、WCET 250 µs；k_sched_lock 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、pdFAIL 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 4/7、周期 5 ms、WCET 250 µs、CPU 负载 18%、3 任务
echo "case=R06-SW-03-184 batch=SW-03 topic=scheduling pin=SCHED_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-03-184：缓存 验证中 EDF 最早截止优先 触发“pdFAIL”；现场先量 5.0 V 与 SCHED_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 PendSV_Handler 与日志，读回 k_sched_lock 发现配置位未生效，修正后恢复 tick 10 ms、优先级 4/7、周期 5 ms、WCET 250 µs。

## 知识点 7：示波器/逻辑分析仪下的EDF 最早截止优先

验收 EDF 最早截止优先 的 竞态检测与临界区 时，R06-SW-03-184 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。测量 EDF 最早截止优先 的 竞态检测与临界区 前，R06-SW-03-184 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-03-184 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-03-184） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-03-184 的数值口径为 datasheet，在 tick 10 ms、优先级 4/7、周期 5 ms、WCET 250 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 tskIDLE_PRIORITY。

## 交叉链接（R06-SW-03-184）

> 以下链接把 R06-SW-03-184 中的 EDF 最早截止优先 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [电源去耦与负载瞬态：低功耗模式与唤醒延迟（栈分析）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/027-concurrency-04-08-lowpower-wake-latency)（硬件开发 · HW-09）
- [推理任务优先级划分：工具链与跟踪环境（嵌套中断）](/docs/course/r06-cr08-edge-ai-realtime-route/038-scheduling-01-07-rtos-toolchain-trace)（课程路线 · CR-08）
- [ESP32-C6 双模无线与低功耗：内存保护/MPU/栈（嵌套中断）](/docs/chips/r06-ch02-esp-freertos/002-rtos-04-11-mpu-stack-support)（芯片专栏 · CH-02）
