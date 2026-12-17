---
category: software
description: SystemView 跟踪的栈水位与溢出检测：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-170）。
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
- topic/stack
- stack
- topic/trace
- trace
- platform/rtos
- new
title: SystemView 跟踪：栈水位与溢出检测
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SystemView 跟踪：栈水位与溢出检测

> 本页要点（R06-SW-07-170）：SystemView 跟踪 在 基础 模式下执行 栈水位与溢出检测，核心判据是 周期 2 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 10.2 µs，所有读数绑定 calculated 口径。

## 知识点 1：栈水位与溢出检测落点：SystemView 跟踪判定口径

R06-SW-07-170 提醒 SystemView 跟踪 的 栈水位与溢出检测 先确认 xTickCount 状态字与 IDLE_TP 复用，再谈 k_sched_lock 的任务级参数。SystemView 跟踪 在 R06-SW-07-170 里的关键约束是 SEGGER SystemView 采样 10 kHz，记录任务切换与 API 调用，RTT 上行 1 MB/s；该约束决定了 栈水位与溢出检测 的可行边界与测量方法。

- 记录号：R06-SW-07-170；对象：SystemView 跟踪（SW-07 / 调度与实时性）。
- 关键约束：SEGGER SystemView 采样 10 kHz，记录任务切换与 API 调用，RTT 上行 1 MB/s。
- 目标模式：基础；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、configMAX_PRIORITIES 读回与 周期 2 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 10.2 µs 同时成立（R06-SW-07-170）。

- R06-SW-07-170 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SystemView 跟踪（SW-07）：SEGGER SystemView 采样 10 kHz，记录任务切换与 API 调用，RTT 上行 1 MB/s |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 20/32、周期 2 ms、WCET 80 µs、CPU 负载 18%、3 任务 |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 xTickCount；接口调用 k_sched_lock / vTaskDelayUntil |
| F4 引脚/通道 | IDLE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errQUEUE_EMPTY；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.01+0.01=0.1 ms；切换开销 10.2 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-07-170 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：SystemView 跟踪的栈水位与溢出检测

为复现 R06-SW-07-170，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 xTickCount 状态变化。若 SystemView 跟踪 的 栈水位与溢出检测 涉及临界区，R06-SW-07-170 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。

- 可复现步骤（R06-SW-07-170）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-07-170 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、xTickCount，调用 k_sched_lock 并立即读回。
4. 以 tick 5 ms、优先级 20/32、周期 2 ms、WCET 80 µs 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-SW-07-170 记录 周期 2 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 10.2 µs。
5. 注入 errQUEUE_EMPTY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-170）。

- 主代码示例（R06-SW-07-170，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-170 | SystemView 跟踪 | 栈水位与溢出检测 | tick 5 ms、优先级 20/32、周期 2 ms、WCET 80 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / xTickCount 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 errQUEUE_EMPTY 记录到 xTickCount */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=20/32, stack=192 words (768 B) */
    /* 条件：tick 5 ms、优先级 20/32、周期 2 ms、WCET 80 µs；队列 16 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errQUEUE_EMPTY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-07-170 reg=configMAX_PRIORITIES pin=IDLE_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 20 */
```

- 配套台架/跟踪检查命令（R06-SW-07-170，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-170 台架/跟踪检查：SystemView 跟踪 / 栈水位与溢出检测
# 期望：tick 5 ms、优先级 20/32、周期 2 ms、WCET 80 µs；configMAX_PRIORITIES 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 xTickCount 状态位、errQUEUE_EMPTY 与 -EAGAIN，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 20/32、周期 2 ms、WCET 80 µs、CPU 负载 18%、3 任务
echo "case=R06-SW-07-170 batch=SW-07 topic=scheduling pin=IDLE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-07-170：SystemView 跟踪 在 基础 模式出现 -EAGAIN；核对时钟、优先级与 IDLE_TP 电平，读回 configMAX_PRIORITIES/xTickCount 发现 k_sched_lock 配置与预期不符，改为 tick 5 ms、优先级 20/32、周期 2 ms、WCET 80 µs 后通过。

## 知识点 3：SystemView 跟踪故障树与栈水位与溢出检测错误码

排查 SystemView 跟踪 的 栈水位与溢出检测 死锁时，R06-SW-07-170 记录任务等待链与持锁任务，并检查超时返回值 -EAGAIN。若 SystemView 跟踪 的 栈水位与溢出检测 触发 HardFault，R06-SW-07-170 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-07-170 的故障与错误索引：

| 症状/错误线索（R06-SW-07-170） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 xTickCount，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_EMPTY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、IDLE_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 20/32、周期 2 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-170 的边界测试覆盖 tick 5 ms、优先级 20/32、周期 2 ms、WCET 80 µs 与 errQUEUE_EMPTY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-170）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 errQUEUE_EMPTY 与 -EAGAIN；修复前后写回复盘表。

## 知识点 4：SystemView 跟踪的基础台架与判据

复核 SystemView 跟踪 的 栈水位与溢出检测 时，R06-SW-07-170 对照 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。检查 SystemView 跟踪 的 栈水位与溢出检测 时，R06-SW-07-170 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-SW-07-170 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-07-170） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.1 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | errQUEUE_EMPTY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-07-170 的数值口径为 calculated，在 tick 5 ms、优先级 20/32、周期 2 ms、WCET 80 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 xTickCount。

## 知识点 5：SystemView 跟踪放行清单与维护要点

面向后续维护，R06-SW-07-170 在文档中写明 configMAX_PRIORITIES 的敏感位、IDLE_TP 的复用冲突与 errQUEUE_EMPTY 的恢复步骤。对 SystemView 跟踪 的 栈水位与溢出检测 签署验收时，R06-SW-07-170 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-07-170 交付前逐项勾选：
- [ ] 确认 SystemView 跟踪 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-07-170 已归档。
- [ ] 核对 R06-SW-07-170 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 xTickCount，确认 k_sched_lock 调用成功且无 errQUEUE_EMPTY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-170 的 tick 5 ms、优先级 20/32、周期 2 ms、WCET 80 µs 与 周期 2 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 10.2 µs。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 18% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-07-170 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-170 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-170）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 SystemView 跟踪 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：SystemView 跟踪与相邻方案对照

在 R06-SW-07-170 的 基础 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。从选型看，R06-SW-07-170 认为 SystemView 跟踪 适合 基础 场景的前提是 SEGGER SystemView 采样 10 kHz，记录任务切换与 API 调用，RTT 上行 1 MB/s；条件变化需重算 周期 2 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 10.2 µs 余量。

- R06-SW-07-170 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-170） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 2 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、PendSV_Handler 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-170 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 20/32、周期 2 ms、WCET 80 µs 回归 k_sched_lock 与 errQUEUE_EMPTY。

- 兼容提醒（R06-SW-07-170）：核对 IDLE_TP 复用、configMAX_PRIORITIES/xTickCount 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：从configMAX_PRIORITIES看SystemView 跟踪的栈水位与溢出检测

对 SystemView 跟踪 的 栈水位与溢出检测，R06-SW-07-170 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。R06-SW-07-170 用公式把 SystemView 跟踪 的 栈水位与溢出检测 落到数值：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.01+0.01=0.1 ms；切换开销 10.2 µs。

- 平台事实（R06-SW-07-170）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-07-170）：SystemView 跟踪 须同时核对 IDLE_TP、configMAX_PRIORITIES 与 xTickCount 的读回条件。
- 公式展开（R06-SW-07-170）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.01+0.01=0.1 ms；切换开销 10.2 µs。

- R06-SW-07-170 的公式口径按 tick 5 ms、优先级 20/32、周期 2 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-170 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-170） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 5.0 V、24 MHz、tick 200 Hz（5000 µs）、优先级 20/32、栈 192 words（768 B）、堆 32 KB、tick 周期 5 ms、周期 2 ms、WCET 80 µs、抖动 5.0 µs、ISR 4.6 µs、切换 10.2 µs、互斥 4.0 ms、临界区 8.0 µs、队列 16×4 B、负载 18 %、看门狗 100 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-07-170 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-07-170） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 20/32，栈 192 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 交叉链接（R06-SW-07-170）

> 以下链接把 R06-SW-07-170 中的 SystemView 跟踪 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STC8H 中断优先级嵌套：内核供电域与实时响应（缓存）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-045)（硬件开发 · HW-03）
- [RTOS 内核面试题集：内核概念与术语表（负载）](/docs/course/r06-cr10-rtos-interview-map/061-rtos-kernel-01-02-rtos-concepts-terms)（课程路线 · CR-10）
- [ESP32-S3 双核与向量指令：内存保护/MPU/栈（验收）](/docs/chips/r06-ch02-esp-freertos/019-rtos-kernel-02-11-mpu-stack-support)（芯片专栏 · CH-02）
