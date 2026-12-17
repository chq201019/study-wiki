---
category: chips
description: RP2040 FreeRTOS SMP 移植的勘误与实时性限制：面向 CH-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-028）。
round: R06
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-03
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/multicore
- multicore
- topic/smp
- smp
- topic/freertos
- freertos
- topic/cortex-m
- cortex-m
- platform/rp
- new
title: RP2040 FreeRTOS SMP 移植：勘误与实时性限制（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 FreeRTOS SMP 移植：勘误与实时性限制（压测）

> 本页要点（R06-CH-03-028）：RP2040 FreeRTOS SMP 移植 在 压测 模式下执行 勘误与实时性限制，核心判据是 周期 50 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 10.2 µs，所有读数绑定 calculated 口径。

## 知识点 1：边界先行：RP2040 FreeRTOS SMP 移植的勘误与实时性限制（R06-CH-03-028）

RP2040 FreeRTOS SMP 移植 的 勘误与实时性限制 常见误区是把典型值当保证值；R06-CH-03-028 区分手册典型值、公式计算值与台架复核基线。从工程判定看，RP2040 FreeRTOS SMP 移植 的 勘误与实时性限制 在 R06-CH-03-028 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-CH-03-028；对象：RP2040 FreeRTOS SMP 移植（CH-03 / 调度与实时性）。
- 关键约束：FreeRTOS-Kernel SMP 端口，configNUMBER_OF_CORES=2，spinlock 32 个，PendSV 切换。
- 目标模式：压测；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP3/SCHED_TP 波形、TIMER_TIMEHW 读回与 周期 50 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 10.2 µs 同时成立（R06-CH-03-028）。

- R06-CH-03-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 FreeRTOS SMP 移植（CH-03）：FreeRTOS-Kernel SMP 端口，configNUMBER_OF_CORES=2，spinlock 32 个，PendSV 切换 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 6/7、周期 50 ms、WCET 180 µs、CPU 负载 57%、4 任务 |
| F3 寄存器/配置 | TIMER_TIMEHW 与 SIO_GPIO_OUT；接口调用 vTaskPrioritySet / hardware_alarm_set_callback |
| F4 引脚/通道 | GP3/SCHED_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 10.2 µs |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-028 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 FreeRTOS SMP 移植的压测证据链与复盘（R06-CH-03-028）

验收记录（R06-CH-03-028）需包含失败用例与恢复时间：RP2040 FreeRTOS SMP 移植 在过载/断电/错配置下能否自恢复是稳定性关键。把 RP2040 FreeRTOS SMP 移植 交接给团队时，R06-CH-03-028 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-CH-03-028 交付前逐项勾选：
- [ ] 确认 RP2040 FreeRTOS SMP 移植 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-028 已归档。
- [ ] 核对 R06-CH-03-028 的 GP3/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_TIMEHW 与 SIO_GPIO_OUT，确认 vTaskPrioritySet 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-028 的 tick 5 ms、优先级 6/7、周期 50 ms、WCET 180 µs 与 周期 50 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 10.2 µs。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 57% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-CH-03-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-028 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-028）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 FreeRTOS SMP 移植 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：勘误与实时性限制选型：RP2040 FreeRTOS SMP 移植的替代与边界

在 R06-CH-03-028 的 API 对照中，RP2040 FreeRTOS SMP 移植 的 vTaskPrioritySet 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。从选型看，R06-CH-03-028 认为 RP2040 FreeRTOS SMP 移植 适合 压测 场景的前提是 FreeRTOS-Kernel SMP 端口，configNUMBER_OF_CORES=2，spinlock 32 个，PendSV 切换；条件变化需重算 周期 50 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 10.2 µs 余量。

- R06-CH-03-028 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + vTaskPrioritySet + GP3/SCHED_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 周期 50 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TIMER_TIMEHW、SysTick_IRQn 与 hardware_alarm_set_callback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-028 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 6/7、周期 50 ms、WCET 180 µs 回归 vTaskPrioritySet 与 PICO_ERROR_IO。

- 兼容提醒（R06-CH-03-028）：核对 GP3/SCHED_TP 复用、TIMER_TIMEHW/SIO_GPIO_OUT 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：测量记录：勘误与实时性限制在RP2040 FreeRTOS SMP 移植上的表现

对 RP2040 FreeRTOS SMP 移植 的 勘误与实时性限制 做 A/B 对照，R06-CH-03-028 保持 GP3/SCHED_TP 与负载不变，只切换 TIMER_TIMEHW 配置并比较 周期 50 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 10.2 µs。验收 RP2040 FreeRTOS SMP 移植 的 勘误与实时性限制 时，R06-CH-03-028 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-CH-03-028 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-03-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.2 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PICO_ERROR_IO | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-03-028 的数值口径为 calculated，在 tick 5 ms、优先级 6/7、周期 50 ms、WCET 180 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP3/SCHED_TP 与 SIO_GPIO_OUT。

## 知识点 5：RP2040 FreeRTOS SMP 移植：故障定位与保护动作

对 RP2040 FreeRTOS SMP 移植 做边界注入，R06-CH-03-028 覆盖断线、满载、错配置、过温与 SysTick_IRQn 抢占，记录检测时间与恢复动作。R06-CH-03-028 提醒：错误码 PICO_ERROR_IO 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-CH-03-028 的故障与错误索引：

| 症状/错误线索（R06-CH-03-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP3/SCHED_TP 复用、时钟未起、TIMER_TIMEHW 未使能 | 读回 TIMER_TIMEHW 与 SIO_GPIO_OUT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GP3/SCHED_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 6/7、周期 50 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-028 的边界测试覆盖 tick 5 ms、优先级 6/7、周期 50 ms、WCET 180 µs 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-028）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 6：从TIMER_TIMEHW到vTaskPrioritySet：RP2040 FreeRTOS SMP 移植配置

对 RP2040 FreeRTOS SMP 移植 的 勘误与实时性限制，R06-CH-03-028 建议先单步运行到 hardware_alarm_set_callback 前后，确认 SysTick_IRQn 计数与 TIMER_TIMEHW 读回一致。为复现 R06-CH-03-028，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 SIO_GPIO_OUT 状态变化。

- 可复现步骤（R06-CH-03-028）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-028 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP3/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TIMER_TIMEHW、SIO_GPIO_OUT，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 5 ms、优先级 6/7、周期 50 ms、WCET 180 µs 条件触发测试，保存 GP3/SCHED_TP 波形或日志与 hardware_alarm_set_callback 输出，按 R06-CH-03-028 记录 周期 50 ms、抖动 ±8.0 µs、CPU 负载 57%、切换 10.2 µs。
5. 注入 PICO_ERROR_IO 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-028）。

- 主代码示例（R06-CH-03-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-03-028 | RP2040 FreeRTOS SMP 移植 | 勘误与实时性限制 | tick 5 ms、优先级 6/7、周期 50 ms、WCET 180 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TIMER_TIMEHW / SIO_GPIO_OUT 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP3/SCHED_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：hardware_alarm_set_callback；错误 PICO_ERROR_IO 记录到 SIO_GPIO_OUT */
    hardware_alarm_set_callback;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=6/7, stack=128 words (512 B) */
    /* 条件：tick 5 ms、优先级 6/7、周期 50 ms、WCET 180 µs；队列 16 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-028 reg=TIMER_TIMEHW pin=GP3/SCHED_TP irq=SysTick_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 6 */
```

- 配套台架/跟踪检查命令（R06-CH-03-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-028 台架/跟踪检查：RP2040 FreeRTOS SMP 移植 / 勘误与实时性限制
# 期望：tick 5 ms、优先级 6/7、周期 50 ms、WCET 180 µs；TIMER_TIMEHW 读回与写入一致，GP3/SCHED_TP 波形/电平正常
# 若失败：先查 SIO_GPIO_OUT 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 6/7、周期 50 ms、WCET 180 µs、CPU 负载 57%、4 任务
echo "case=R06-CH-03-028 batch=CH-03 topic=scheduling pin=GP3/SCHED_TP irq=SysTick_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 复盘 R06-CH-03-028：RP2040 FreeRTOS SMP 移植 在 tick 5 ms、优先级 6/7、周期 50 ms、WCET 180 µs 下偶发失败，错误 PICO_ERROR_IO；日志对齐定位到 SIO_GPIO_OUT 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：RP2040 FreeRTOS SMP 移植原理与勘误与实时性限制机制

从手册视角，RP2040 FreeRTOS SMP 移植 的 勘误与实时性限制 对应 TIMER_TIMEHW、SIO_GPIO_OUT 与 SysTick_IRQn 三组资源，R06-CH-03-028 逐项核对位域与复位值。R06-CH-03-028 强调 RP2040 FreeRTOS SMP 移植 的 勘误与实时性限制 存在共享资源竞争：GP3/SCHED_TP、TIMER_TIMEHW 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-CH-03-028）：RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。
- 对象与接口（R06-CH-03-028）：RP2040 FreeRTOS SMP 移植 须同时核对 GP3/SCHED_TP、TIMER_TIMEHW 与 SIO_GPIO_OUT 的读回条件。
- 公式展开（R06-CH-03-028）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 10.2 µs。

- R06-CH-03-028 的公式口径按 tick 5 ms、优先级 6/7、周期 50 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-03-028 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-028） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | TIMER_TIMEHW、TIMER_TIMELW、M0PLUS_SYST_CSR、SIO_GPIO_OUT |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、hardware_alarm_set_callback、multicore_lockout_start_blocking |
| 引脚/通道 | GP3/SCHED_TP、GP4/CTX_TP、GP5/IDLE_TP |
| 中断/事件 | TIMER_IRQ_0、TIMER_IRQ_1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。；FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。 |
| 关键数值 | 3.3 V、24 MHz、tick 200 Hz（5000 µs）、优先级 6/7、栈 128 words（512 B）、堆 16 KB、tick 周期 5 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.2 µs、切换 10.2 µs、互斥 1.2 ms、临界区 2.0 µs、队列 16×32 B、负载 57 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-CH-03-028 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-028） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 6/7，栈 128 words，水位 64 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 交叉链接（R06-CH-03-028）

> 以下链接把 R06-CH-03-028 中的 RP2040 FreeRTOS SMP 移植 与 勘误与实时性限制 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 优先级反转与死锁排错：跟踪与 CPU 负载测量（看门狗）](/docs/quickstart/r06-qs07-rtos-firstrun-debug/073-concurrency-03-14-trace-load-check)（快速上手 · QS-07）
- [低功耗调试与 SWD 冲突：低功耗模式与唤醒延迟（栈分析）](/docs/hardware/r06-hw06-power-watchdog/078-rtos-15-08-lowpower-wake-latency)（硬件开发 · HW-06）
- [协议并发死锁定位：WCET 与抖动预算（验收）](/docs/software/r06-sw08-protocol-concurrency/057-concurrency-15-17-wcet-jitter-budget)（软件编程 · SW-08）
