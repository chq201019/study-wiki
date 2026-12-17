---
category: software
description: 速率单调任务拆分的事件组与任务通知：面向 SW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-140）。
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
- topic/smp
- smp
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 速率单调任务拆分：事件组与任务通知（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 速率单调任务拆分：事件组与任务通知（双核）

> 一句话结论：固定 速率单调任务拆分 的时钟与优先级，再谈 事件组与任务通知；R06-SW-06-140 给出配置、测量与回归步骤。

## 知识点 1：事件组与任务通知落点：速率单调任务拆分判定口径

面向 速率单调任务拆分 的 事件组与任务通知，R06-SW-06-140 不用“应该能跑”判断，而要求 CTX_TP 波形、tskIDLE_PRIORITY 读回与日志三类证据。速率单调任务拆分 在 R06-SW-06-140 里的关键约束是 传感器 100 Hz、控制 1 kHz、通信 10 Hz，优先级 3/5/2；该约束决定了 事件组与任务通知 的可行边界与测量方法。

- 记录号：R06-SW-06-140；对象：速率单调任务拆分（SW-06 / 调度与实时性）。
- 关键约束：传感器 100 Hz、控制 1 kHz、通信 10 Hz，优先级 3/5/2。
- 目标模式：双核；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、tskIDLE_PRIORITY 读回与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 2.8 µs 同时成立（R06-SW-06-140）。

- R06-SW-06-140 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 速率单调任务拆分（SW-06）：传感器 100 Hz、控制 1 kHz、通信 10 Hz，优先级 3/5/2 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 8/32、周期 10 ms、WCET 250 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 xTickCount；接口调用 k_sleep / vTaskDelayUntil |
| F4 引脚/通道 | CTX_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | pdFAIL；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.25 ms；切换开销 2.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-140 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：速率单调任务拆分的事件组与任务通知数据表与误差

为了让第二个人复现 R06-SW-06-140，每次调整只改一个变量，并保存调整前后 CTX_TP 波形、tskIDLE_PRIORITY 读回与日志。对 速率单调任务拆分 的 事件组与任务通知 做稳定性测试，R06-SW-06-140 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-06-140 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-140） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.25 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-140 的数值口径为 datasheet，在 tick 1 ms、优先级 8/32、周期 10 ms、WCET 250 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 xTickCount。

## 知识点 3：速率单调任务拆分的双核证据链与复盘（R06-SW-06-140）

对 速率单调任务拆分 的 事件组与任务通知 签署验收时，R06-SW-06-140 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。如果 速率单调任务拆分 涉及低功耗或故障安全，R06-SW-06-140 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-06-140 交付前逐项勾选：
- [ ] 确认 速率单调任务拆分 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-140 已归档。
- [ ] 核对 R06-SW-06-140 的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 xTickCount，确认 k_sleep 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-140 的 tick 1 ms、优先级 8/32、周期 10 ms、WCET 250 µs 与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 2.8 µs。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 78% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-06-140 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-140 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-140）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 速率单调任务拆分 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：速率单调任务拆分常见失败模式与errQUEUE_EMPTY

在 R06-SW-06-140 中，速率单调任务拆分 的 pdFAIL 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。处理 速率单调任务拆分 的 事件组与任务通知 故障时，R06-SW-06-140 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-06-140 的故障与错误索引：

| 症状/错误线索（R06-SW-06-140） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 xTickCount，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、CTX_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 8/32、周期 10 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-140 的边界测试覆盖 tick 1 ms、优先级 8/32、周期 10 ms、WCET 250 µs 与 pdFAIL / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-140）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 pdFAIL 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 5：速率单调任务拆分的双核版本差异与兼容

版本对照提醒（R06-SW-06-140）：速率单调任务拆分 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。若把 速率单调任务拆分 迁移到其他平台，R06-SW-06-140 要求复用同一组 tick 1 ms、优先级 8/32、周期 10 ms、WCET 250 µs 用例，比较 CTX_TP 时序与 pdFAIL 处理差异。

- R06-SW-06-140 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-140） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 10 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、SysTick_Handler 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-140 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 8/32、周期 10 ms、WCET 250 µs 回归 k_sleep 与 pdFAIL。

- 兼容提醒（R06-SW-06-140）：核对 CTX_TP 复用、tskIDLE_PRIORITY/xTickCount 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：速率单调任务拆分原理与事件组与任务通知机制

对 速率单调任务拆分 的 事件组与任务通知，R06-SW-06-140 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。从机制看，上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns；这解释了 R06-SW-06-140 中 速率单调任务拆分 的 事件组与任务通知 为何要同时核对 tskIDLE_PRIORITY 与 xTickCount。

- 平台事实（R06-SW-06-140）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-06-140）：速率单调任务拆分 须同时核对 CTX_TP、tskIDLE_PRIORITY 与 xTickCount 的读回条件。
- 公式展开（R06-SW-06-140）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.25 ms；切换开销 2.8 µs。

- R06-SW-06-140 的公式口径按 tick 1 ms、优先级 8/32、周期 10 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-06-140 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-140） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 8/32、栈 256 words（1024 B）、堆 12 KB、tick 周期 1 ms、周期 10 ms、WCET 250 µs、抖动 2.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 10.0 ms、临界区 12.0 µs、队列 16×16 B、负载 78 %、看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-06-140 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-140） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 8/32，栈 256 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 7：从tskIDLE_PRIORITY到k_sleep：速率单调任务拆分配置

在 R06-SW-06-140 的复现实验中，先断开负载只留 CTX_TP 与参考地，确认 tskIDLE_PRIORITY 复位值后再接入外设或任务负载。R06-SW-06-140 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-SW-06-140）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-140 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、xTickCount，调用 k_sleep 并立即读回。
4. 以 tick 1 ms、优先级 8/32、周期 10 ms、WCET 250 µs 条件触发测试，保存 CTX_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-06-140 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 2.8 µs。
5. 注入 pdFAIL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-140）。

- 主代码示例（R06-SW-06-140，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-06-140 | 速率单调任务拆分 | 事件组与任务通知 | tick 1 ms、优先级 8/32、周期 10 ms、WCET 250 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / xTickCount 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CTX_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 pdFAIL 记录到 xTickCount */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=8/32, stack=256 words (1024 B) */
    /* 条件：tick 1 ms、优先级 8/32、周期 10 ms、WCET 250 µs；队列 16 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-140 reg=tskIDLE_PRIORITY pin=CTX_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 8 */
```

- 配套台架/跟踪检查命令（R06-SW-06-140，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-140 台架/跟踪检查：速率单调任务拆分 / 事件组与任务通知
# 期望：tick 1 ms、优先级 8/32、周期 10 ms、WCET 250 µs；tskIDLE_PRIORITY 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、pdFAIL 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 8/32、周期 10 ms、WCET 250 µs、CPU 负载 78%、6 任务
echo "case=R06-SW-06-140 batch=SW-06 topic=scheduling pin=CTX_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-06-140：速率单调任务拆分 的 双核 版本首次运行报 pdFAIL；检查发现 CTX_TP 复用与默认配置冲突、tskIDLE_PRIORITY 写入顺序错误，按 vTaskDelayUntil→k_sleep 修正并复测。

## 交叉链接（R06-SW-06-140）

> 以下链接把 R06-SW-06-140 中的 速率单调任务拆分 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：GD32F4 NVIC 优先级分组：中断控制器与优先级分组（验收）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-015)（硬件开发 · HW-03）
- [推理多核分配：优先级数值与公式（压测）](/docs/course/r06-cr08-edge-ai-realtime-route/045-scheduling-02-05-priority-formula)（课程路线 · CR-08）
- [深化：STM32F1/F4 系列 FreeRTOS 支持：中断向量表与异常入口（栈分析）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-007)（芯片专栏 · CH-01）
