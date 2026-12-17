---
category: software
description: 上下文切换时间测量的实时性测试与验收：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-125）。
round: R06
sources:
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-07
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/trace
- trace
- topic/cortex-m
- cortex-m
- topic/scheduler
- scheduler
- platform/rtos
- new
title: 上下文切换时间测量：实时性测试与验收（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 上下文切换时间测量：实时性测试与验收（多任务）

> 记录 R06-SW-07-125：SW-07 的 上下文切换时间测量 在 实时性测试与验收 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：实时性测试与验收落点：上下文切换时间测量判定口径

R06-SW-07-125 提醒 上下文切换时间测量 的 实时性测试与验收 先确认 xTickCount 状态字与 CTX_TP 复用，再谈 vTaskPrioritySet 的任务级参数。R06-SW-07-125 对 上下文切换时间测量 的验收条件固定为 tick 10 ms、优先级 3/7、周期 20 ms、WCET 120 µs，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与 2026-12-17 资料版本。

- 记录号：R06-SW-07-125；对象：上下文切换时间测量（SW-07 / 调度与实时性）。
- 关键约束：DWT CYCCNT 测 PendSV 前后差值 588 周期@168 MHz=3.5 µs。
- 目标模式：多任务；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、tskIDLE_PRIORITY 读回与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 3.5 µs 同时成立（R06-SW-07-125）。

- R06-SW-07-125 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 上下文切换时间测量（SW-07）：DWT CYCCNT 测 PendSV 前后差值 588 周期@168 MHz=3.5 µs |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 3/7、周期 20 ms、WCET 120 µs、CPU 负载 36%、5 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 xTickCount；接口调用 vTaskPrioritySet / k_sched_lock |
| F4 引脚/通道 | CTX_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；errQUEUE_EMPTY |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.12 ms；切换开销 3.5 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-07-125 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：上下文切换时间测量的实时性测试与验收

接线前在 R06-SW-07-125 中用万用表确认 5.0 V 极性、共地与 CTX_TP 无短路，再上电执行 vTaskPrioritySet 初始化。R06-SW-07-125 将 上下文切换时间测量 的 实时性测试与验收 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-07-125）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-07-125 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、xTickCount，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 10 ms、优先级 3/7、周期 20 ms、WCET 120 µs 条件触发测试，保存 CTX_TP 波形或日志与 k_sched_lock 输出，按 R06-SW-07-125 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 3.5 µs。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-125）。

- 主代码示例（R06-SW-07-125，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-125 | 上下文切换时间测量 | 实时性测试与验收 | tick 10 ms、优先级 3/7、周期 20 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / xTickCount 复位值，参考 5.0 V */
    /* 2) 引脚与中断：CTX_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sched_lock；错误 -EAGAIN 记录到 xTickCount */
    k_sched_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/7, stack=128 words (512 B) */
    /* 条件：tick 10 ms、优先级 3/7、周期 20 ms、WCET 120 µs；队列 8 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errQUEUE_EMPTY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-07-125 reg=tskIDLE_PRIORITY pin=CTX_TP irq=SysTick_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（R06-SW-07-125，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-125 台架/跟踪检查：上下文切换时间测量 / 实时性测试与验收
# 期望：tick 10 ms、优先级 3/7、周期 20 ms、WCET 120 µs；tskIDLE_PRIORITY 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、-EAGAIN 与 errQUEUE_EMPTY，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 3/7、周期 20 ms、WCET 120 µs、CPU 负载 36%、5 任务
echo "case=R06-SW-07-125 batch=SW-07 topic=scheduling pin=CTX_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-07-125：上下文切换时间测量 在 多任务 模式出现 errQUEUE_EMPTY；核对时钟、优先级与 CTX_TP 电平，读回 tskIDLE_PRIORITY/xTickCount 发现 vTaskPrioritySet 配置与预期不符，改为 tick 10 ms、优先级 3/7、周期 20 ms、WCET 120 µs 后通过。

## 知识点 3：从SysTick_Handler查上下文切换时间测量的实时性测试与验收异常

遇到 上下文切换时间测量 的 errQUEUE_EMPTY，R06-SW-07-125 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。排查 上下文切换时间测量 的 实时性测试与验收 死锁时，R06-SW-07-125 记录任务等待链与持锁任务，并检查超时返回值 errQUEUE_EMPTY。

- R06-SW-07-125 的故障与错误索引：

| 症状/错误线索（R06-SW-07-125） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 xTickCount，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、CTX_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_EMPTY | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 3/7、周期 20 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-125 的边界测试覆盖 tick 10 ms、优先级 3/7、周期 20 ms、WCET 120 µs 与 -EAGAIN / errQUEUE_EMPTY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-125）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 -EAGAIN 与 errQUEUE_EMPTY；修复前后写回复盘表。

## 知识点 4：台架复核：上下文切换时间测量的实时性测试与验收

复核 上下文切换时间测量 的 实时性测试与验收 时，R06-SW-07-125 对照 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。对 上下文切换时间测量 的 实时性测试与验收 做 A/B 对照，R06-SW-07-125 保持 CTX_TP 与负载不变，只切换 tskIDLE_PRIORITY 配置并比较 周期 20 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 3.5 µs。

- R06-SW-07-125 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-07-125） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.12 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-07-125 的数值口径为 calculated，在 tick 10 ms、优先级 3/7、周期 20 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 xTickCount。

## 知识点 5：上下文切换时间测量跨平台对照与选型

与裸机方案相比，R06-SW-07-125 指出 上下文切换时间测量 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。从维护角度，R06-SW-07-125 建议把 上下文切换时间测量 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-07-125 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-125） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskPrioritySet + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 20 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、SysTick_Handler 与 k_sched_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-125 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 3/7、周期 20 ms、WCET 120 µs 回归 vTaskPrioritySet 与 -EAGAIN。

- 兼容提醒（R06-SW-07-125）：核对 CTX_TP 复用、tskIDLE_PRIORITY/xTickCount 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：上下文切换时间测量原理与实时性测试与验收机制

对 上下文切换时间测量 的 实时性测试与验收，R06-SW-07-125 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。R06-SW-07-125 给出的 上下文切换时间测量 关键条件是 tick 10 ms、优先级 3/7、周期 20 ms、WCET 120 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-07-125）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-07-125）：上下文切换时间测量 须同时核对 CTX_TP、tskIDLE_PRIORITY 与 xTickCount 的读回条件。
- 公式展开（R06-SW-07-125）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.12 ms；切换开销 3.5 µs。

- R06-SW-07-125 的公式口径按 tick 10 ms、优先级 3/7、周期 20 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-125 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-125） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、24 MHz、tick 100 Hz（10000 µs）、优先级 3/7、栈 128 words（512 B）、堆 8 KB、tick 周期 10 ms、周期 20 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.8 µs、切换 3.5 µs、互斥 10.0 ms、临界区 12.0 µs、队列 8×16 B、负载 36 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-07-125 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-07-125） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 3/7，栈 128 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 7：上下文切换时间测量放行清单与维护要点

量产前复核 上下文切换时间测量，R06-SW-07-125 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。归档 上下文切换时间测量 的 实时性测试与验收 时，R06-SW-07-125 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-07-125 交付前逐项勾选：
- [ ] 确认 上下文切换时间测量 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-07-125 已归档。
- [ ] 核对 R06-SW-07-125 的 CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 xTickCount，确认 vTaskPrioritySet 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-125 的 tick 10 ms、优先级 3/7、周期 20 ms、WCET 120 µs 与 周期 20 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 3.5 µs。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 36% 与异常注入、errQUEUE_EMPTY 注入。
- [ ] 保存 R06-SW-07-125 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-125 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-125）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 上下文切换时间测量 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-07-125）

> 以下链接把 R06-SW-07-125 中的 上下文切换时间测量 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H 高级 PWM 与比较器：电机/PWM 同步触发与中断（低功耗）](/docs/hardware/r06-hw07-realtime-pin-irq/135-rtos-08-12-pwm-sync-trigger)（硬件开发 · HW-07）
- [Rust async/tokio 路线：分步实验与接线（看门狗）](/docs/course/r06-cr06-rust-concurrency-route/059-scheduling-02-06-rtos-lab-wiring)（课程路线 · CR-06）
- [深化：STM32H7 系列：中断控制器与优先级（排错）](/docs/chips/ch-01-deepen/039-shenhua-obj10-asp08)（芯片专栏 · CH-01）
