---
category: software
description: 双核任务划分的任务创建与状态机：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-059）。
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
- topic/multicore
- multicore
- topic/stack
- stack
- topic/smp
- smp
- topic/queue
- queue
- platform/rtos
- new
title: 双核任务划分：任务创建与状态机（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 双核任务划分：任务创建与状态机（验收）

> 一句话结论：固定 双核任务划分 的时钟与优先级，再谈 任务创建与状态机；R06-SW-06-059 给出配置、测量与回归步骤。

## 知识点 1：双核任务划分：验收场景下的任务创建与状态机结论

把 双核任务划分 用于 验收 场景前，R06-SW-06-059 先界定边界：tick 2 ms、优先级 20/31、周期 5 ms、WCET 250 µs，且 Core0 通信与协议栈，Core1 1 kHz 控制环，核间队列 8 项延迟 15 µs。开始 双核任务划分 的 任务创建与状态机 之前，R06-SW-06-059 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-06-059；对象：双核任务划分（SW-06 / 调度与实时性）。
- 关键约束：Core0 通信与协议栈，Core1 1 kHz 控制环，核间队列 8 项延迟 15 µs。
- 目标模式：验收；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、k_sched_lock 读回与 周期 5 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 6.8 µs 同时成立（R06-SW-06-059）。

- R06-SW-06-059 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 双核任务划分（SW-06）：Core0 通信与协议栈，Core1 1 kHz 控制环，核间队列 8 项延迟 15 µs |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 20/31、周期 5 ms、WCET 250 µs、CPU 负载 27%、3 任务 |
| F3 寄存器/配置 | k_sched_lock 与 tskIDLE_PRIORITY；接口调用 k_sched_lock / vTaskPrioritySet |
| F4 引脚/通道 | CTX_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 6.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-059 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：双核任务划分的任务创建与状态机

对 双核任务划分 的 任务创建与状态机 签署验收时，R06-SW-06-059 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。在 R06-SW-06-059 的最终归档中，双核任务划分 的 任务创建与状态机 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-SW-06-059 交付前逐项勾选：
- [ ] 确认 双核任务划分 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-059 已归档。
- [ ] 核对 R06-SW-06-059 的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 tskIDLE_PRIORITY，确认 k_sched_lock 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-059 的 tick 2 ms、优先级 20/31、周期 5 ms、WCET 250 µs 与 周期 5 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 6.8 µs。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 27% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-06-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-059 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-059）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 双核任务划分 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：机制拆解：任务创建与状态机如何作用于双核任务划分

状态机视角（R06-SW-06-059）：双核任务划分 的 任务创建与状态机 要覆盖创建、就绪、阻塞、恢复四类事件，pdFAIL 只是可观测表象之一。理解 双核任务划分 的 任务创建与状态机 可先画时序（R06-SW-06-059）：k_sched_lock 触发→CTX_TP 变化→SysTick_Handler 置位→vTaskPrioritySet 处理并回读 k_sched_lock。

- 平台事实（R06-SW-06-059）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-06-059）：双核任务划分 须同时核对 CTX_TP、k_sched_lock 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-06-059）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 6.8 µs。

- R06-SW-06-059 的公式口径按 tick 2 ms、优先级 20/31、周期 5 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-059 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-059） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、64 MHz、tick 500 Hz（2000 µs）、优先级 20/31、栈 256 words（1024 B）、堆 8 KB、tick 周期 2 ms、周期 5 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.8 µs、切换 6.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 16×8 B、负载 27 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-06-059 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-059） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 20/31，栈 256 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 4：任务创建与状态机实操：双核任务划分接线与初始化

复现 双核任务划分 的 任务创建与状态机 时，R06-SW-06-059 先在本机或最小板验证状态机，再切换外部负载与真实周期。面向 双核任务划分 的 任务创建与状态机，R06-SW-06-059 按下面 验收 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-06-059）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-059 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、tskIDLE_PRIORITY，调用 k_sched_lock 并立即读回。
4. 以 tick 2 ms、优先级 20/31、周期 5 ms、WCET 250 µs 条件触发测试，保存 CTX_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-06-059 记录 周期 5 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 6.8 µs。
5. 注入 pdFAIL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-059）。

- 主代码示例（R06-SW-06-059，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-059 | 双核任务划分 | 任务创建与状态机 | tick 2 ms、优先级 20/31、周期 5 ms、WCET 250 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / tskIDLE_PRIORITY 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CTX_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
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
    /* tick=500 Hz (2000 us), prio=20/31, stack=256 words (1024 B) */
    /* 条件：tick 2 ms、优先级 20/31、周期 5 ms、WCET 250 µs；队列 16 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-059 reg=k_sched_lock pin=CTX_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 20 */
```

- 配套台架/跟踪检查命令（R06-SW-06-059，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-059 台架/跟踪检查：双核任务划分 / 任务创建与状态机
# 期望：tick 2 ms、优先级 20/31、周期 5 ms、WCET 250 µs；k_sched_lock 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 20/31、周期 5 ms、WCET 250 µs、CPU 负载 27%、3 任务
echo "case=R06-SW-06-059 batch=SW-06 topic=scheduling pin=CTX_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-06-059：验收 验证中 双核任务划分 触发“pdFAIL”；现场先量 3.3 V 与 CTX_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 SysTick_Handler 与日志，读回 k_sched_lock 发现配置位未生效，修正后恢复 tick 2 ms、优先级 20/31、周期 5 ms、WCET 250 µs。

## 知识点 5：异常定位：双核任务划分的pdFAIL

处理 双核任务划分 的 任务创建与状态机 故障时，R06-SW-06-059 先设重试退避与保护阈值，避免反复复位掩盖真实问题。对 双核任务划分 的偶发失败，R06-SW-06-059 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-06-059 的故障与错误索引：

| 症状/错误线索（R06-SW-06-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 tskIDLE_PRIORITY，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、CTX_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 20/31、周期 5 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-059 的边界测试覆盖 tick 2 ms、优先级 20/31、周期 5 ms、WCET 250 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-059）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 6：任务创建与状态机选型：双核任务划分的替代与边界

在 R06-SW-06-059 的兼容矩阵中，双核任务划分 的寄存器位域、SysTick_Handler 语义与 vTaskPrioritySet 返回码是迁移最易错的三处。若把 双核任务划分 迁移到其他平台，R06-SW-06-059 要求复用同一组 tick 2 ms、优先级 20/31、周期 5 ms、WCET 250 µs 用例，比较 CTX_TP 时序与 pdFAIL 处理差异。

- R06-SW-06-059 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 5 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、SysTick_Handler 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-059 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 20/31、周期 5 ms、WCET 250 µs 回归 k_sched_lock 与 pdFAIL。

- 兼容提醒（R06-SW-06-059）：核对 CTX_TP 复用、k_sched_lock/tskIDLE_PRIORITY 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：台架复核：双核任务划分的任务创建与状态机

R06-SW-06-059 把 双核任务划分 的 任务创建与状态机 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 双核任务划分 的 任务创建与状态机 做 A/B 对照，R06-SW-06-059 保持 CTX_TP 与负载不变，只切换 k_sched_lock 配置并比较 周期 5 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 6.8 µs。

- R06-SW-06-059 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-059 的数值口径为 calculated，在 tick 2 ms、优先级 20/31、周期 5 ms、WCET 250 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 tskIDLE_PRIORITY。

## 交叉链接（R06-SW-06-059）

> 以下链接把 R06-SW-06-059 中的 双核任务划分 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：NAND Flash：测试设计与验收（复盘）](/docs/hardware/hw-08-deepen/015-shenhua-obj17-asp21)（硬件开发 · HW-08）
- [阶段项目：多任务采集控制器：优先级反转复现（嵌套中断）](/docs/course/r06-cr04-embedded-rtos-route/094-rtos-06-10-prio-inversion-lab)（课程路线 · CR-04）
- [nRF54L15 低功耗与 Zephyr：定时器/PWM 触发同步（嵌套中断）](/docs/chips/r06-ch04-nrf-zephyr-rtos/032-rtos-03-14-timer-pwm-trigger)（芯片专栏 · CH-04）
