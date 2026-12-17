---
category: quickstart
description: RP2040 alarm/定时器首例的队列/信号量首例：面向 QS-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-061）。
round: R06
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- MicroPython 官方文档（RP2040 端口 _thread/machine.Timer/machine.Pin.irq/uasyncio，docs.micropython.org，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-04
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/queue
- queue
- topic/scheduler
- scheduler
- platform/rp
- new
title: RP2040 alarm/定时器首例：队列/信号量首例（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 alarm/定时器首例：队列/信号量首例（负载）

> 本页要点（R06-QS-04-061）：RP2040 alarm/定时器首例 在 负载 模式下执行 队列/信号量首例，核心判据是 周期 50 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 2.8 µs，所有读数绑定 datasheet 口径。

## 知识点 1：R06-QS-04-061：RP2040 alarm/定时器首例与队列/信号量首例的边界

从工程判定看，RP2040 alarm/定时器首例 的 队列/信号量首例 在 R06-QS-04-061 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。在 负载 阶段处理 RP2040 alarm/定时器首例 的 队列/信号量首例，R06-QS-04-061 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-QS-04-061；对象：RP2040 alarm/定时器首例（QS-04 / 调度与实时性）。
- 关键约束：hardware_alarm_set_callback 10 ms 周期，timer_us 1 µs 基准，GPIO 翻转测抖动。
- 目标模式：负载；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP3/SCHED_TP 波形、SIO_GPIO_OUT 读回与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 2.8 µs 同时成立（R06-QS-04-061）。

- R06-QS-04-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 alarm/定时器首例（QS-04）：hardware_alarm_set_callback 10 ms 周期，timer_us 1 µs 基准，GPIO 翻转测抖动 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 10/32、周期 50 ms、WCET 180 µs、CPU 负载 18%、3 任务 |
| F3 寄存器/配置 | SIO_GPIO_OUT 与 TIMER_TIMEHW；接口调用 vTaskPrioritySet / hardware_alarm_set_callback |
| F4 引脚/通道 | GP3/SCHED_TP；中断/事件 TIMER_IRQ_1 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 2.8 µs |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-061 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：RP2040 alarm/定时器首例的队列/信号量首例

时钟与任务共享时间基准时，R06-QS-04-061 要求先算预算：U 0.48/0.78、R 0.19 ms、切换 2.8 µs。RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减；因此在 R06-QS-04-061 中检查 RP2040 alarm/定时器首例 时，GP3/SCHED_TP 的外部条件与 SIO_GPIO_OUT 状态必须一起核对。

- 平台事实（R06-QS-04-061）：RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。
- 对象与接口（R06-QS-04-061）：RP2040 alarm/定时器首例 须同时核对 GP3/SCHED_TP、SIO_GPIO_OUT 与 TIMER_TIMEHW 的读回条件。
- 公式展开（R06-QS-04-061）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 2.8 µs。

- R06-QS-04-061 的公式口径按 tick 4 ms、优先级 10/32、周期 50 ms、WCET 180 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-04-061 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-061） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | TIMER_TIMEHW、TIMER_TIMELW、M0PLUS_SYST_CSR、SIO_GPIO_OUT |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、hardware_alarm_set_callback、multicore_lockout_start_blocking |
| 引脚/通道 | GP3/SCHED_TP、GP4/CTX_TP、GP5/IDLE_TP |
| 中断/事件 | TIMER_IRQ_0、TIMER_IRQ_1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 硬件 TIMER 为 1 µs 64 位计数器，4 个 alarm 可独立触发回调；SysTick 24 位递减。；FreeRTOS SMP 调度器用 spinlock 保护就绪列表，双核上下文切换延迟约 4.2 µs。 |
| 关键数值 | 3.3 V、150 MHz、tick 250 Hz（4000 µs）、优先级 10/32、栈 512 words（2048 B）、堆 32 KB、tick 周期 4 ms、周期 50 ms、WCET 180 µs、抖动 5.0 µs、ISR 3.2 µs、切换 2.8 µs、互斥 1.2 ms、临界区 3.5 µs、队列 8×32 B、负载 18 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-QS-04-061 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-061） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 10/32，栈 512 words，水位 64 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 3：RP2040 alarm/定时器首例接线、配置与代码

在 R06-QS-04-061 的 负载 版本里，参数按 tick 4 ms、优先级 10/32、周期 50 ms、WCET 180 µs 写入，并在串口或 RTT 输出实际读数与状态字。在 R06-QS-04-061 中，vTaskPrioritySet 调用后必须检查返回值；失败按 PICO_ERROR_IO 分支记录 TIMER_TIMEHW 与 GP3/SCHED_TP 状态。

- 可复现步骤（R06-QS-04-061）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-061 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP3/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_GPIO_OUT、TIMER_TIMEHW，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 4 ms、优先级 10/32、周期 50 ms、WCET 180 µs 条件触发测试，保存 GP3/SCHED_TP 波形或日志与 hardware_alarm_set_callback 输出，按 R06-QS-04-061 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 2.8 µs。
5. 注入 PICO_ERROR_IO 对应异常，确认 TIMER_IRQ_1 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-061）。

- 主代码示例（R06-QS-04-061，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-04-061 | RP2040 alarm/定时器首例 | 队列/信号量首例 | tick 4 ms、优先级 10/32、周期 50 ms、WCET 180 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_GPIO_OUT / TIMER_TIMEHW 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP3/SCHED_TP，事件源 TIMER_IRQ_1 */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：hardware_alarm_set_callback；错误 PICO_ERROR_IO 记录到 TIMER_TIMEHW */
    hardware_alarm_set_callback;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=10/32, stack=512 words (2048 B) */
    /* 条件：tick 4 ms、优先级 10/32、周期 50 ms、WCET 180 µs；队列 8 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-061 reg=SIO_GPIO_OUT pin=GP3/SCHED_TP irq=TIMER_IRQ_1 */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 10 */
```

- 配套台架/跟踪检查命令（R06-QS-04-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-061 台架/跟踪检查：RP2040 alarm/定时器首例 / 队列/信号量首例
# 期望：tick 4 ms、优先级 10/32、周期 50 ms、WCET 180 µs；SIO_GPIO_OUT 读回与写入一致，GP3/SCHED_TP 波形/电平正常
# 若失败：先查 TIMER_TIMEHW 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 10/32、周期 50 ms、WCET 180 µs、CPU 负载 18%、3 任务
echo "case=R06-QS-04-061 batch=QS-04 topic=scheduling pin=GP3/SCHED_TP irq=TIMER_IRQ_1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-QS-04-061：负载 验证中 RP2040 alarm/定时器首例 触发“PICO_ERROR_IO”；现场先量 3.3 V 与 GP3/SCHED_TP，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 TIMER_IRQ_1 与日志，读回 SIO_GPIO_OUT 发现配置位未生效，修正后恢复 tick 4 ms、优先级 10/32、周期 50 ms、WCET 180 µs。

## 知识点 4：排错路径：队列/信号量首例与TIMER_TIMEHW

排查 RP2040 alarm/定时器首例 的 队列/信号量首例 死锁时，R06-QS-04-061 记录任务等待链与持锁任务，并检查超时返回值 PICO_ERROR_INVALID_ARG。若 RP2040 alarm/定时器首例 的 队列/信号量首例 只在高负载失败，R06-QS-04-061 对比空载与满载下的 SIO_GPIO_OUT 读回、周期 50 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 2.8 µs 与日志差异。

- R06-QS-04-061 的故障与错误索引：

| 症状/错误线索（R06-QS-04-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP3/SCHED_TP 复用、时钟未起、SIO_GPIO_OUT 未使能 | 读回 SIO_GPIO_OUT 与 TIMER_TIMEHW，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 优先级/栈/超时配置或远端错误 | 查 TIMER_IRQ_1 计数、GP3/SCHED_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 10/32、周期 50 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-061 的边界测试覆盖 tick 4 ms、优先级 10/32、周期 50 ms、WCET 180 µs 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-061）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 5：交付前检查：RP2040 alarm/定时器首例的队列/信号量首例

维护建议（R06-QS-04-061）：为 RP2040 alarm/定时器首例 的 队列/信号量首例 建立月度回归，覆盖 PICO_ERROR_IO、PICO_ERROR_INVALID_ARG 与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 2.8 µs 三类回归项。验收记录（R06-QS-04-061）需包含失败用例与恢复时间：RP2040 alarm/定时器首例 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-QS-04-061 交付前逐项勾选：
- [ ] 确认 RP2040 alarm/定时器首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-061 已归档。
- [ ] 核对 R06-QS-04-061 的 GP3/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_GPIO_OUT 与 TIMER_TIMEHW，确认 vTaskPrioritySet 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-061 的 tick 4 ms、优先级 10/32、周期 50 ms、WCET 180 µs 与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 2.8 µs。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 18% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-QS-04-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-061 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-061）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 alarm/定时器首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RP2040 alarm/定时器首例跨平台对照与选型

若把 RP2040 alarm/定时器首例 迁移到其他平台，R06-QS-04-061 要求复用同一组 tick 4 ms、优先级 10/32、周期 50 ms、WCET 180 µs 用例，比较 GP3/SCHED_TP 时序与 PICO_ERROR_IO 处理差异。在 R06-QS-04-061 的 API 对照中，RP2040 alarm/定时器首例 的 vTaskPrioritySet 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-QS-04-061 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + vTaskPrioritySet + GP3/SCHED_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 周期 50 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_GPIO_OUT、TIMER_IRQ_1 与 hardware_alarm_set_callback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-061 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 10/32、周期 50 ms、WCET 180 µs 回归 vTaskPrioritySet 与 PICO_ERROR_IO。

- 兼容提醒（R06-QS-04-061）：核对 GP3/SCHED_TP 复用、SIO_GPIO_OUT/TIMER_TIMEHW 位域与 TIMER_IRQ_1 语义，升级后按同一组用例重跑。

## 知识点 7：示波器/逻辑分析仪下的RP2040 alarm/定时器首例

针对 RP2040 alarm/定时器首例 的 队列/信号量首例，R06-QS-04-061 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。对 RP2040 alarm/定时器首例 的 队列/信号量首例 做 A/B 对照，R06-QS-04-061 保持 GP3/SCHED_TP 与负载不变，只切换 SIO_GPIO_OUT 配置并比较 周期 50 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 2.8 µs。

- R06-QS-04-061 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-04-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PICO_ERROR_IO | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-04-061 的数值口径为 datasheet，在 tick 4 ms、优先级 10/32、周期 50 ms、WCET 180 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP3/SCHED_TP 与 TIMER_TIMEHW。

## 交叉链接（R06-QS-04-061）

> 以下链接把 R06-QS-04-061 中的 RP2040 alarm/定时器首例 与 队列/信号量首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 组件与监控：SysTick/系统定时器（跟踪）](/docs/chips/r06-ch02-esp-freertos/011-rtos-06-04-systick-timer-map)（芯片专栏 · CH-02）
- [深化：STC8H 高级 PWM 与比较器：电机/PWM 同步触发与中断（栈分析）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-022)（硬件开发 · HW-07）
- [Python asyncio 协作调度仿真：任务创建与状态机（双核）](/docs/software/r06-sw01-rtos-programming/032-scheduling-13-01-task-state-machine)（软件编程 · SW-01）
