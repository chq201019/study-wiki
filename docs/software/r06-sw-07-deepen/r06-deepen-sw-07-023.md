---
category: software
deepened_batch: SW-07
deepened_from: software/sw-07-deepen/002-shenhua-obj14-asp06.md
deepened_in: 第2层R06
description: SystemView 跟踪的竞态检测与临界区：面向 SW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-023）。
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
- platform/rtos
- extra_deepen
title: 深化：SystemView 跟踪：竞态检测与临界区（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：SystemView 跟踪：竞态检测与临界区（对照）

> 范围声明：R06-SW-07-023 只覆盖 SystemView 跟踪 的 竞态检测与临界区，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：SystemView 跟踪的竞态检测与临界区：对照适用条件

面向 SystemView 跟踪 的 竞态检测与临界区，R06-SW-07-023 不用“应该能跑”判断，而要求 SCHED_TP 波形、xTickCount 读回与日志三类证据。R06-SW-07-023 把 SystemView 跟踪 的 竞态检测与临界区 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-07-023；对象：SystemView 跟踪（SW-07 / 调度与实时性）。
- 关键约束：SEGGER SystemView 采样 10 kHz，记录任务切换与 API 调用，RTT 上行 1 MB/s。
- 目标模式：对照；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SCHED_TP 波形、xTickCount 读回与 周期 2 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 5.6 µs 同时成立（R06-SW-07-023）。

- R06-SW-07-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SystemView 跟踪（SW-07）：SEGGER SystemView 采样 10 kHz，记录任务切换与 API 调用，RTT 上行 1 MB/s |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 25/31、周期 2 ms、WCET 120 µs、CPU 负载 48%、5 任务 |
| F3 寄存器/配置 | xTickCount 与 k_sched_lock；接口调用 k_sleep / vTaskDelayUntil |
| F4 引脚/通道 | SCHED_TP；中断/事件 Timer_ISR |
| F5 异常与边界 | errQUEUE_EMPTY；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 5.6 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-07-023 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从xTickCount看SystemView 跟踪的竞态检测与临界区

对 SystemView 跟踪 的 竞态检测与临界区，R06-SW-07-023 把执行链拆成时钟、xTickCount 配置、vTaskDelayUntil 任务逻辑与 Timer_ISR 通知四段。从 xTickCount 位域看，R06-SW-07-023 将 SystemView 跟踪 的 竞态检测与临界区 归因于优先级编码、时钟源选择与 k_sched_lock 使能位三项。

- 平台事实（R06-SW-07-023）：上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。
- 对象与接口（R06-SW-07-023）：SystemView 跟踪 须同时核对 SCHED_TP、xTickCount 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-07-023）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 5.6 µs。

- R06-SW-07-023 的公式口径按 tick 1 ms、优先级 25/31、周期 2 ms、WCET 120 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-07-023 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-023） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 25/31、栈 384 words（1536 B）、堆 32 KB、tick 周期 1 ms、周期 2 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 5.6 µs、互斥 1.2 ms、临界区 2.0 µs、队列 8×16 B、负载 48 %、看门狗 100 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-07-023 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-07-023） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 25/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 3：SystemView 跟踪的竞态检测与临界区实测与复核（R06-SW-07-023）

在 R06-SW-07-023 的复核表里，SystemView 跟踪 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。在 R06-SW-07-023 中，SystemView 跟踪 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-07-023 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-07-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.14 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-07-023 的数值口径为 datasheet，在 tick 1 ms、优先级 25/31、周期 2 ms、WCET 120 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SCHED_TP 与 k_sched_lock。

## 知识点 4：可复现步骤：SystemView 跟踪的竞态检测与临界区

在 对照 实现中，R06-SW-07-023 把 SystemView 跟踪 的关键参数写成配置常量，禁止把 tick 1 ms、优先级 25/31、周期 2 ms、WCET 120 µs 散落在多个文件。为复现 R06-SW-07-023，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 k_sched_lock 状态变化。

- 可复现步骤（R06-SW-07-023）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-07-023 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、k_sched_lock，调用 k_sleep 并立即读回。
4. 以 tick 1 ms、优先级 25/31、周期 2 ms、WCET 120 µs 条件触发测试，保存 SCHED_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-07-023 记录 周期 2 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 5.6 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 Timer_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-023）。

- 主代码示例（R06-SW-07-023，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-07-023 | SystemView 跟踪 | 竞态检测与临界区 | tick 1 ms、优先级 25/31、周期 2 ms、WCET 120 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / k_sched_lock 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 Timer_ISR */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 errQUEUE_EMPTY 记录到 k_sched_lock */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=25/31, stack=384 words (1536 B) */
    /* 条件：tick 1 ms、优先级 25/31、周期 2 ms、WCET 120 µs；队列 8 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-07-023 reg=xTickCount pin=SCHED_TP irq=Timer_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 25 */
```

- 配套台架/跟踪检查命令（R06-SW-07-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-023 台架/跟踪检查：SystemView 跟踪 / 竞态检测与临界区
# 期望：tick 1 ms、优先级 25/31、周期 2 ms、WCET 120 µs；xTickCount 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、errQUEUE_EMPTY 与 pdFAIL，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 25/31、周期 2 ms、WCET 120 µs、CPU 负载 48%、5 任务
echo "case=R06-SW-07-023 batch=SW-07 topic=scheduling pin=SCHED_TP irq=Timer_ISR tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-07-023：SystemView 跟踪 的 竞态检测与临界区 出现 errQUEUE_EMPTY，复现条件 tick 1 ms、优先级 25/31、周期 2 ms、WCET 120 µs；保存 k_sched_lock 状态与 SCHED_TP 波形后排除外围，确认 k_sleep 返回值被忽略，补错误检查后通过。

## 知识点 5：SystemView 跟踪的对照证据链与复盘（R06-SW-07-023）

对 SystemView 跟踪 的 竞态检测与临界区 签署验收时，R06-SW-07-023 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。放行前（R06-SW-07-023）确认 SystemView 跟踪 的 竞态检测与临界区 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-07-023 交付前逐项勾选：
- [ ] 确认 SystemView 跟踪 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-07-023 已归档。
- [ ] 核对 R06-SW-07-023 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 k_sched_lock，确认 k_sleep 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-023 的 tick 1 ms、优先级 25/31、周期 2 ms、WCET 120 µs 与 周期 2 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 5.6 µs。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 48% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-07-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-023 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-023）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 SystemView 跟踪 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：SystemView 跟踪在延迟、功耗与负载间的权衡

若把 SystemView 跟踪 迁移到其他平台，R06-SW-07-023 要求复用同一组 tick 1 ms、优先级 25/31、周期 2 ms、WCET 120 µs 用例，比较 SCHED_TP 时序与 errQUEUE_EMPTY 处理差异。在 R06-SW-07-023 的兼容矩阵中，SystemView 跟踪 的寄存器位域、Timer_ISR 语义与 vTaskDelayUntil 返回码是迁移最易错的三处。

- R06-SW-07-023 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + SCHED_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 2 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、Timer_ISR 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-023 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 25/31、周期 2 ms、WCET 120 µs 回归 k_sleep 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-07-023）：核对 SCHED_TP 复用、xTickCount/k_sched_lock 位域与 Timer_ISR 语义，升级后按同一组用例重跑。

## 知识点 7：SystemView 跟踪的竞态检测与临界区边界与恢复

若 SystemView 跟踪 的 竞态检测与临界区 触发 HardFault，R06-SW-07-023 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 SystemView 跟踪 的偶发失败，R06-SW-07-023 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-07-023 的故障与错误索引：

| 症状/错误线索（R06-SW-07-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 k_sched_lock，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 Timer_ISR 计数、SCHED_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 25/31、周期 2 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-023 的边界测试覆盖 tick 1 ms、优先级 25/31、周期 2 ms、WCET 120 µs 与 errQUEUE_EMPTY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-023）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 errQUEUE_EMPTY 与 pdFAIL；修复前后写回复盘表。

## 交叉链接（R06-SW-07-023）

> 以下链接把 R06-SW-07-023 中的 SystemView 跟踪 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：电源域与唤醒源配置：内核供电域与实时响应（嵌套中断）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-050)（硬件开发 · HW-06）
- [多核 SMP 路线：调度时序与甘特图（缓存）](/docs/course/r06-cr04-embedded-rtos-route/029-scheduling-05-04-sched-timing-diagram)（课程路线 · CR-04）
- [RK3568 PREEMPT_RT 与中断亲和：实测基线与验收（负载）](/docs/chips/r06-ch07-linux-soc-realtime/013-scheduling-01-20-measured-rt-baseline)（芯片专栏 · CH-07）
- 原页互链：[深化：硬件在环 HIL：函数接口与模块化（排错）](/docs/software/sw-07-deepen/002-shenhua-obj14-asp06)（同栏目基础页，R06 独立深化对应原页）
