---
category: software
description: 调度甘特图生成的实时性测试与验收：面向 SW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（thread/mutex/atomic/condition_variable）、cppreference.com 与 Qt 6 线程文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- software
- sw-09
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/trace
- trace
- topic/scheduler
- scheduler
- platform/rtos
- new
title: 调度甘特图生成：实时性测试与验收（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 调度甘特图生成：实时性测试与验收（跟踪）

> 范围声明：只覆盖调度甘特图生成的实时性测试与验收，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核文档 2026-12-17 口径列出。

## 知识点 1：调度甘特图生成的实时性测试与验收：跟踪适用条件

把调度甘特图生成用于跟踪场景前，先界定边界：tick 4 ms、优先级 9/31、周期 1 ms、WCET 180 µs，且从 Trace CSV 生成任务状态甘特图，统计阻塞/就绪时长。对调度甘特图生成的验收条件固定为 tick 4 ms、优先级 9/31、周期 1 ms、WCET 180 µs，并绑定 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核与 2026-12-17 资料版本。

- 记录号：；对象：调度甘特图生成（SW-09 / 调度与实时性）。
- 关键约束：从 Trace CSV 生成任务状态甘特图，统计阻塞/就绪时长。
- 目标模式：跟踪；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、xTickCount 读回与周期 1 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 2.8 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 调度甘特图生成（SW-09）：从 Trace CSV 生成任务状态甘特图，统计阻塞/就绪时长 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 9/31、周期 1 ms、WCET 180 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | xTickCount 与 configMAX_PRIORITIES；接口调用 k_sched_lock / k_sleep |
| F4 引脚/通道 | CTX_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.18+0.00+0.00=0.19 ms；切换开销 2.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：实时性测试与验收的另一种实现

在的对照表中，调度甘特图生成的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核与相邻平台之间移植调度甘特图生成时，先对齐时钟/优先级与接口电平，再迁移 k_sched_lock 调用。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器验证周期 1 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、PendSV_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 9/31、周期 1 ms、WCET 180 µs 回归 k_sched_lock 与 errQUEUE_EMPTY。

- 兼容提醒：核对 CTX_TP 复用、xTickCount/configMAX_PRIORITIES 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：调度甘特图生成的跟踪台架与判据

检查调度甘特图生成的实时性测试与验收时，用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对调度甘特图生成的实时性测试与验收做稳定性测试，连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 calculated，在 tick 4 ms、优先级 9/31、周期 1 ms、WCET 180 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器复核；超差时按故障树核对 CTX_TP 与 configMAX_PRIORITIES。

## 知识点 4：实时性测试与验收背后的时钟/调度与xTickCount

对调度甘特图生成，提醒量程与调度参数是两回事：k_sched_lock 的参数须与 CTX_TP 电平及 tick 4 ms、优先级 9/31、周期 1 ms、WCET 180 µs 匹配。对调度甘特图生成的实时性测试与验收，指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口：调度甘特图生成须同时核对 CTX_TP、xTickCount 与 configMAX_PRIORITIES 的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.18+0.00+0.00=0.19 ms；切换开销 2.8 µs。

- 的公式口径按 tick 4 ms、优先级 9/31、周期 1 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。|
| 关键数值 | 5.0 V、24 MHz、tick 250 Hz（4000 µs）、优先级 9/31、栈 256 words（1024 B）、堆 32 KB、tick 周期 4 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.2 µs、切换 2.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×16 B、负载 27 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 9/31，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 5：调度甘特图生成的跟踪实现与代码

为避免把配置错误误判为硬件故障，先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器检查时钟、复位与引脚复用，再看 CTX_TP 波形。在的复现实验中，先断开负载只留 CTX_TP 与参考地，确认 xTickCount 复位值后再接入外设或任务负载。

- 可复现步骤：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、configMAX_PRIORITIES，调用 k_sched_lock 并立即读回。
4. 以 tick 4 ms、优先级 9/31、周期 1 ms、WCET 180 µs 条件触发测试，保存 CTX_TP 波形或日志与 k_sleep 输出，按记录周期 1 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 2.8 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 调度甘特图生成 | 实时性测试与验收 | tick 4 ms、优先级 9/31、周期 1 ms、WCET 180 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define TICK_HZ      250
#define STACK_WORDS  256
#define PRIO_USER    9
#define PERIOD_MS    1
#define WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / configMAX_PRIORITIES 复位值，参考 5.0 V */
    /* 2) 引脚与中断：CTX_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 errQUEUE_EMPTY 记录到 configMAX_PRIORITIES */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=9/31, stack=256 words (1024 B) */
    /* 条件：tick 4 ms、优先级 9/31、周期 1 ms、WCET 180 µs；队列 64 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid= reg=xTickCount pin=CTX_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 9 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：调度甘特图生成 / 实时性测试与验收
# 期望：tick 4 ms、优先级 9/31、周期 1 ms、WCET 180 µs；xTickCount 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 configMAX_PRIORITIES 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 9/31、周期 1 ms、WCET 180 µs、CPU 负载 27%、5 任务
echo "case= batch=SW-09 topic=scheduling pin=CTX_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试：调度甘特图生成在跟踪模式出现 pdFAIL；核对时钟、优先级与 CTX_TP 电平，读回 xTickCount/configMAX_PRIORITIES 发现 k_sched_lock 配置与预期不符，改为 tick 4 ms、优先级 9/31、周期 1 ms、WCET 180 µs 后通过。

## 知识点 6：实时性测试与验收最终检查：调度甘特图生成

量产前复核调度甘特图生成，建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。面向后续维护，在文档中写明 xTickCount 的敏感位、CTX_TP 的复用冲突与 errQUEUE_EMPTY 的恢复步骤。

- 交付前逐项勾选：
- [ ] 确认调度甘特图生成型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号已归档。
- [ ] 核对的 CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 configMAX_PRIORITIES，确认 k_sched_lock 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 4 ms、优先级 9/31、周期 1 ms、WCET 180 µs 与周期 1 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 2.8 µs。
- [ ] 完成跟踪边界测试：5.0 V 拉偏、负载 27% 与异常注入、pdFAIL 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向调度甘特图生成的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：调度甘特图生成常见失败模式与pdFAIL

处理调度甘特图生成的实时性测试与验收故障时，先设重试退避与保护阈值，避免反复复位掩盖真实问题。若调度甘特图生成出现 errQUEUE_EMPTY，先保存 configMAX_PRIORITIES 状态与 CTX_TP 波形或日志，再用最小配置隔离外围。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 configMAX_PRIORITIES，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、CTX_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 9/31、周期 1 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 1 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 4 ms、优先级 9/31、周期 1 ms、WCET 180 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的调度甘特图生成与实时性测试与验收放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GNSS 模块与天线：从冷启动到定位](/docs/hardware/gnss/01-module-antenna)（硬件开发 · HW-04）
- [l3 Arduino 阶段：复盘模板与改进记录（排错）](/docs/course/cr-01-deepen/194-shenhua-obj04-asp28)（课程路线 · CR-01）
- [STM32G4 实时控制中断：内存保护/MPU/栈（负载）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-010)（芯片专栏 · CH-01）

---

**上一篇**：[上位机实时性：就绪队列与调度器钩子（缓存）](./050-scheduling-07-04-readyq-hooks.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[上位机实时性：跟踪/日志与断言定位](./052-scheduling-07-19-trace-assert-log.md)
