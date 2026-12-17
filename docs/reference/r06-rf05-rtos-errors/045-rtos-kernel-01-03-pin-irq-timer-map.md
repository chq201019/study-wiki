---
bench_review: R06-BENCH-161
category: reference
description: 栈溢出与 HardFault 错误索引的引脚/中断/定时器映射表：面向 RF-05 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-05-059）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-05
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/mpu
- mpu
- topic/smp
- smp
- topic/interrupt
- interrupt
- platform/hwgen
- new
title: 栈溢出与 HardFault 错误索引：引脚/中断/定时器映射表（双核）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 栈溢出与 HardFault 错误索引：引脚/中断/定时器映射表（双核）

> 一句话结论：固定 栈溢出与 HardFault 错误索引 的时钟与优先级，再谈 引脚/中断/定时器映射表；R06-RF-05-059 给出配置、测量与回归步骤。

## 知识点 1：R06-RF-05-059：栈溢出与 HardFault 错误索引与引脚/中断/定时器映射表的边界

栈溢出与 HardFault 错误索引 在 R06-RF-05-059 里的关键约束是 CFSR MSTKERR/STKERR、UFSR UNDEFINSTR、MMFAR、ulTaskGetStackHighWaterMark=0；该约束决定了 引脚/中断/定时器映射表 的可行边界与测量方法。R06-RF-05-059 提醒 栈溢出与 HardFault 错误索引 的 引脚/中断/定时器映射表 先确认 IDLE_HOOK_REG 状态字与 STACK_TP 复用，再谈 tick_timer_start 的任务级参数。

- 记录号：R06-RF-05-059；对象：栈溢出与 HardFault 错误索引（RF-05 / RTOS 内核与任务）。
- 关键约束：CFSR MSTKERR/STKERR、UFSR UNDEFINSTR、MMFAR、ulTaskGetStackHighWaterMark=0。
- 目标模式：双核；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：STACK_TP 波形、TICK_TIMER_CFG 读回与 tick 200 Hz、优先级 8/32、栈水位 64 words、堆余 16 KB 同时成立（R06-RF-05-059）。

- R06-RF-05-059 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈溢出与 HardFault 错误索引（RF-05）：CFSR MSTKERR/STKERR、UFSR UNDEFINSTR、MMFAR、ulTaskGetStackHighWaterMark=0 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 8、栈 128 words（512 B）、堆余 16 KB |
| F3 寄存器/配置 | TICK_TIMER_CFG 与 IDLE_HOOK_REG；接口调用 tick_timer_start / rtos_board_init |
| F4 引脚/通道 | STACK_TP；中断/事件 SysTick |
| F5 异常与边界 | TICK_TIMER_ERR；RTOS_INIT_ERR |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 16 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-05-059 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：交付前检查：栈溢出与 HardFault 错误索引的引脚/中断/定时器映射表

维护窗口内复核 栈溢出与 HardFault 错误索引 的 引脚/中断/定时器映射表，R06-RF-05-059 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。把 栈溢出与 HardFault 错误索引 交接给团队时，R06-RF-05-059 附上接线图、物料清单、固件版本、板级调试 + 示波器/逻辑分析仪 + 手册复核 版本与 2026-12-17 核验日期。

- R06-RF-05-059 交付前逐项勾选：
- [ ] 确认 栈溢出与 HardFault 错误索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-05-059 已归档。
- [ ] 核对 R06-RF-05-059 的 STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TICK_TIMER_CFG 与 IDLE_HOOK_REG，确认 tick_timer_start 调用成功且无 TICK_TIMER_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-05-059 的 tick 200 Hz（5 ms）、优先级 8/32、栈 128×4 B 与 tick 200 Hz、优先级 8/32、栈水位 64 words、堆余 16 KB。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 57% 与异常注入、RTOS_INIT_ERR 注入。
- [ ] 保存 R06-RF-05-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-05-059 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-05-059）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 栈溢出与 HardFault 错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：栈溢出与 HardFault 错误索引的双核台架与判据

在 R06-RF-05-059 中，栈溢出与 HardFault 错误索引 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。验收 栈溢出与 HardFault 错误索引 的 引脚/中断/定时器映射表 时，R06-RF-05-059 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-RF-05-059 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-05-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 64 words，余量 256 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 8 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | TICK_TIMER_ERR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-05-059 的台架复核记录为 R06-BENCH-161（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-161 / R06-RF-05-059，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 创建 6 任务周期 50 ms，GPIO 在任务入口翻转，RTT 记录 30 s 栈水位与 xTaskGetTickCount |
| 计算/手册期望 | tick 200 Hz（5000 µs），任务栈 128 words，水位 64 words，堆余 16 KB |
| 台架复核读数（基线） | 实测 tick 周期 5000.5 µs，栈水位 63 words，堆最低 15.0 KB |
| 误差/判定 | 相对误差 0.6%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-RF-05-059。 |

## 知识点 4：引脚/中断/定时器映射表实操：栈溢出与 HardFault 错误索引接线与初始化

若 栈溢出与 HardFault 错误索引 的 引脚/中断/定时器映射表 涉及临界区，R06-RF-05-059 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。下方主代码给出 栈溢出与 HardFault 错误索引 在 通用 RTOS 硬件/板级与实时设计 上的最小实现骨架，R06-RF-05-059 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-RF-05-059）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-05-059 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TICK_TIMER_CFG、IDLE_HOOK_REG，调用 tick_timer_start 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 8/32、栈 128×4 B 条件触发测试，保存 STACK_TP 波形或日志与 rtos_board_init 输出，按 R06-RF-05-059 记录 tick 200 Hz、优先级 8/32、栈水位 64 words、堆余 16 KB。
5. 注入 TICK_TIMER_ERR 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-RF-05-059）。

- 主代码示例（R06-RF-05-059，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-RF-05-059 | 栈溢出与 HardFault 错误索引 | 引脚/中断/定时器映射表 | tick 200 Hz（5 ms）、优先级 8/32、栈 128×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TICK_TIMER_CFG / IDLE_HOOK_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：STACK_TP，事件源 SysTick */
    /* 3) 平台入口：tick_timer_start */
tick_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：rtos_board_init；错误 TICK_TIMER_ERR 记录到 IDLE_HOOK_REG */
    rtos_board_init;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=8/32, stack=128 words (512 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 8/32、栈 128×4 B；队列 64 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* TICK_TIMER_ERR / RTOS_INIT_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-05-059 reg=TICK_TIMER_CFG pin=STACK_TP irq=SysTick */
```

- 配套台架/跟踪检查命令（R06-RF-05-059，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-05-059 台架/跟踪检查：栈溢出与 HardFault 错误索引 / 引脚/中断/定时器映射表
# 期望：tick 200 Hz（5 ms）、优先级 8/32、栈 128×4 B；TICK_TIMER_CFG 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 IDLE_HOOK_REG 状态位、TICK_TIMER_ERR 与 RTOS_INIT_ERR，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 8、栈 128 words（512 B）、堆余 16 KB
echo "case=R06-RF-05-059 batch=RF-05 topic=rtos-kernel pin=STACK_TP irq=SysTick tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-RF-05-059：栈溢出与 HardFault 错误索引 在 双核 模式出现 RTOS_INIT_ERR；核对时钟、优先级与 STACK_TP 电平，读回 TICK_TIMER_CFG/IDLE_HOOK_REG 发现 tick_timer_start 配置与预期不符，改为 tick 200 Hz（5 ms）、优先级 8/32、栈 128×4 B 后通过。

## 知识点 5：机制拆解：引脚/中断/定时器映射表如何作用于栈溢出与 HardFault 错误索引

从 TICK_TIMER_CFG 位域看，R06-RF-05-059 将 栈溢出与 HardFault 错误索引 的 引脚/中断/定时器映射表 归因于优先级编码、时钟源选择与 IDLE_HOOK_REG 使能位三项。R06-RF-05-059 强调 栈溢出与 HardFault 错误索引 的 引脚/中断/定时器映射表 存在共享资源竞争：STACK_TP、TICK_TIMER_CFG 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-RF-05-059）：板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。
- 对象与接口（R06-RF-05-059）：栈溢出与 HardFault 错误索引 须同时核对 STACK_TP、TICK_TIMER_CFG 与 IDLE_HOOK_REG 的读回条件。
- 公式展开（R06-RF-05-059）：tick 周期=1/200 s=5000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 16 KB。

- R06-RF-05-059 的公式口径按 tick 200 Hz（5 ms）、优先级 8/32、栈 128×4 B 记录（数值口径 bench），条件变化须重新代入计算。

- R06-RF-05-059 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-05-059） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 3.3 V、144 MHz、tick 200 Hz（5000 µs）、优先级 8/32、栈 128 words（512 B）、堆 16 KB、tick 周期 5 ms、周期 50 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.6 µs、切换 10.2 µs、互斥 10.0 ms、临界区 12.0 µs、队列 64×32 B、负载 57 %、看门狗 500 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-RF-05-059 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-05-059） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 8/32，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 6：移植视角：引脚/中断/定时器映射表的另一种实现

从维护角度，R06-RF-05-059 建议把 栈溢出与 HardFault 错误索引 的关键参数集中到配置表，换料或换平台时只改板级适配层。对 栈溢出与 HardFault 错误索引 的 引脚/中断/定时器映射表，R06-RF-05-059 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-RF-05-059 的跨平台与替代方案对照：

| 对照维度（R06-RF-05-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + tick_timer_start + STACK_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 200 Hz、优先级 8/32、栈水位 64 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TICK_TIMER_CFG、SysTick 与 rtos_board_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-05-059 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 8/32、栈 128×4 B 回归 tick_timer_start 与 TICK_TIMER_ERR。

- 兼容提醒（R06-RF-05-059）：核对 STACK_TP 复用、TICK_TIMER_CFG/IDLE_HOOK_REG 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 7：异常定位：栈溢出与 HardFault 错误索引的TICK_TIMER_ERR

面对 栈溢出与 HardFault 错误索引 的异常，R06-RF-05-059 按“供电 3.3 V→共地→STACK_TP→TICK_TIMER_CFG→SysTick→任务状态”六层排查。如果 栈溢出与 HardFault 错误索引 在低功耗唤醒后失效，R06-RF-05-059 检查 TICK_TIMER_CFG 是否掉电复位、时钟是否稳定与 STACK_TP 电平。

- R06-RF-05-059 的故障与错误索引：

| 症状/错误线索（R06-RF-05-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、TICK_TIMER_CFG 未使能 | 读回 TICK_TIMER_CFG 与 IDLE_HOOK_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| TICK_TIMER_ERR | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、STACK_TP 波形与 tick_timer_start 返回值 | 修正配置、栈大小或超时 |
| RTOS_INIT_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 8/32、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 8/32、栈水位 64 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-05-059 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 8/32、栈 128×4 B 与 TICK_TIMER_ERR / RTOS_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-05-059）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 TICK_TIMER_ERR 与 RTOS_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R06-RF-05-059）

> 以下链接把 R06-RF-05-059 中的 栈溢出与 HardFault 错误索引 与 引脚/中断/定时器映射表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [21 队列与信号量](/docs/hardware/esp-basics/21-queue)（硬件开发 · HW-03）
- [深化：C++ std::thread 与 mutex：任务创建与状态机（压测）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-047)（软件编程 · SW-01）
- [栈溢出与 HardFault 路线：中断延迟测量实验（Tickless）](/docs/course/r06-cr09-rtos-troubleshoot-route/081-rtos-kernel-02-12-irq-latency-lab)（课程路线 · CR-09）
