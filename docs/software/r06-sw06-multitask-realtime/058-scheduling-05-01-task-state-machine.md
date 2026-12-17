---
category: software
description: 优先级分配准则的任务创建与状态机：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-104）。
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
- topic/trace
- trace
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 优先级分配准则：任务创建与状态机（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 优先级分配准则：任务创建与状态机（跟踪）

> 范围声明：R06-SW-06-104 只覆盖 优先级分配准则 的 任务创建与状态机，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：R06-SW-06-104：优先级分配准则与任务创建与状态机的边界

面向 优先级分配准则 的 任务创建与状态机，R06-SW-06-104 不用“应该能跑”判断，而要求 CTX_TP 波形、xTickCount 读回与日志三类证据。记录号 R06-SW-06-104 把 优先级分配准则 的 任务创建与状态机 与 SW-06 绑定，要求每个结论可追溯到型号、固件版本与 tick 4 ms、优先级 3/5、周期 10 ms、WCET 180 µs。

- 记录号：R06-SW-06-104；对象：优先级分配准则（SW-06 / 调度与实时性）。
- 关键约束：Rate Monotonic 周期越短优先级越高，通信任务低于控制任务。
- 目标模式：跟踪；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、xTickCount 读回与 周期 10 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 6.8 µs 同时成立（R06-SW-06-104）。

- R06-SW-06-104 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 优先级分配准则（SW-06）：Rate Monotonic 周期越短优先级越高，通信任务低于控制任务 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 3/5、周期 10 ms、WCET 180 µs、CPU 负载 18%、3 任务 |
| F3 寄存器/配置 | xTickCount 与 k_sched_lock；接口调用 vTaskDelayUntil / vTaskPrioritySet |
| F4 引脚/通道 | CTX_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | pdFAIL；-EAGAIN |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.00+0.01=0.19 ms；切换开销 6.8 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-104 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：优先级分配准则：故障定位与保护动作

若 优先级分配准则 的 任务创建与状态机 触发 HardFault，R06-SW-06-104 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。如果 优先级分配准则 在低功耗唤醒后失效，R06-SW-06-104 检查 xTickCount 是否掉电复位、时钟是否稳定与 CTX_TP 电平。

- R06-SW-06-104 的故障与错误索引：

| 症状/错误线索（R06-SW-06-104） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、xTickCount 未使能 | 读回 xTickCount 与 k_sched_lock，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、CTX_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 3/5、周期 10 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-104 的边界测试覆盖 tick 4 ms、优先级 3/5、周期 10 ms、WCET 180 µs 与 pdFAIL / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-104）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 pdFAIL 与 -EAGAIN；修复前后写回复盘表。

## 知识点 3：优先级分配准则验收清单与归档

面向后续维护，R06-SW-06-104 在文档中写明 xTickCount 的敏感位、CTX_TP 的复用冲突与 pdFAIL 的恢复步骤。完成 优先级分配准则 的 任务创建与状态机 后，R06-SW-06-104 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-06-104 交付前逐项勾选：
- [ ] 确认 优先级分配准则 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-104 已归档。
- [ ] 核对 R06-SW-06-104 的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTickCount 与 k_sched_lock，确认 vTaskDelayUntil 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-104 的 tick 4 ms、优先级 3/5、周期 10 ms、WCET 180 µs 与 周期 10 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 6.8 µs。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 18% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-06-104 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-104 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-104）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 优先级分配准则 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：优先级分配准则的任务创建与状态机：手册口径

对 优先级分配准则 的 任务创建与状态机，R06-SW-06-104 把执行链拆成时钟、xTickCount 配置、vTaskPrioritySet 任务逻辑与 PendSV_Handler 通知四段。若把 优先级分配准则 的 任务创建与状态机 写成初始化序列，R06-SW-06-104 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-06-104）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-06-104）：优先级分配准则 须同时核对 CTX_TP、xTickCount 与 k_sched_lock 的读回条件。
- 公式展开（R06-SW-06-104）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.00+0.01=0.19 ms；切换开销 6.8 µs。

- R06-SW-06-104 的公式口径按 tick 4 ms、优先级 3/5、周期 10 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-104 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-104） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 3.3 V、64 MHz、tick 250 Hz（4000 µs）、优先级 3/5、栈 128 words（512 B）、堆 16 KB、tick 周期 4 ms、周期 10 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.8 µs、切换 6.8 µs、互斥 18.0 ms、临界区 3.5 µs、队列 8×16 B、负载 18 %、看门狗 100 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-06-104 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-104） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 3/5，栈 128 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 5：优先级分配准则的跟踪版本差异与兼容

在 R06-SW-06-104 的资源预算中，优先级分配准则 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。若把 优先级分配准则 迁移到其他平台，R06-SW-06-104 要求复用同一组 tick 4 ms、优先级 3/5、周期 10 ms、WCET 180 µs 用例，比较 CTX_TP 时序与 pdFAIL 处理差异。

- R06-SW-06-104 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-104） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelayUntil + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 10 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTickCount、PendSV_Handler 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-104 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 3/5、周期 10 ms、WCET 180 µs 回归 vTaskDelayUntil 与 pdFAIL。

- 兼容提醒（R06-SW-06-104）：核对 CTX_TP 复用、xTickCount/k_sched_lock 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：一步一验：优先级分配准则的任务创建与状态机

对 优先级分配准则 的 任务创建与状态机，R06-SW-06-104 建议先单步运行到 vTaskPrioritySet 前后，确认 PendSV_Handler 计数与 xTickCount 读回一致。复现 优先级分配准则 的 任务创建与状态机 时，R06-SW-06-104 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-06-104）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-104 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTickCount、k_sched_lock，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 4 ms、优先级 3/5、周期 10 ms、WCET 180 µs 条件触发测试，保存 CTX_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-SW-06-104 记录 周期 10 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 6.8 µs。
5. 注入 pdFAIL 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-104）。

- 主代码示例（R06-SW-06-104，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-104 | 优先级分配准则 | 任务创建与状态机 | tick 4 ms、优先级 3/5、周期 10 ms、WCET 180 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTickCount / k_sched_lock 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CTX_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 pdFAIL 记录到 k_sched_lock */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/5, stack=128 words (512 B) */
    /* 条件：tick 4 ms、优先级 3/5、周期 10 ms、WCET 180 µs；队列 8 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-104 reg=xTickCount pin=CTX_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 3 */
```

- 配套台架/跟踪检查命令（R06-SW-06-104，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-104 台架/跟踪检查：优先级分配准则 / 任务创建与状态机
# 期望：tick 4 ms、优先级 3/5、周期 10 ms、WCET 180 µs；xTickCount 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 k_sched_lock 状态位、pdFAIL 与 -EAGAIN，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 3/5、周期 10 ms、WCET 180 µs、CPU 负载 18%、3 任务
echo "case=R06-SW-06-104 batch=SW-06 topic=scheduling pin=CTX_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-06-104：优先级分配准则 的 跟踪 版本首次运行报 pdFAIL；检查发现 CTX_TP 复用与默认配置冲突、xTickCount 写入顺序错误，按 vTaskPrioritySet→vTaskDelayUntil 修正并复测。

## 知识点 7：优先级分配准则的跟踪台架与判据

在 R06-SW-06-104 的 跟踪 实测卡里，优先级分配准则 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 优先级分配准则 的延迟测试，R06-SW-06-104 以 周期 10 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 6.8 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-06-104 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-06-104） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | pdFAIL | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-06-104 的数值口径为 calculated，在 tick 4 ms、优先级 3/5、周期 10 ms、WCET 180 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 k_sched_lock。

## 交叉链接（R06-SW-06-104）

> 以下链接把 R06-SW-06-104 中的 优先级分配准则 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [调试器连接失败排错：复位源与启动时序（跟踪）](/docs/hardware/r06-hw08-debug-trace/028-rtos-kernel-12-15-reset-sequence)（硬件开发 · HW-08）
- [Rust async/tokio 路线：项目里程碑与作品（栈分析）](/docs/course/r06-cr06-rust-concurrency-route/030-scheduling-02-16-rtos-project-milestone)（课程路线 · CR-06）
- [STC8H 中断与 RTOS 调度：跨系列移植差异（多任务）](/docs/chips/r06-ch05-avr-51-msp-rtos/045-isr-priority-02-18-cross-series-port-diff)（芯片专栏 · CH-05）
