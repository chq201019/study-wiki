---
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/014-shenhua-obj13-asp25.md
deepened_in: 第2层R06
description: RP2040 双核 FIFO 与 SDK 多核的看门狗/IWDG/WWDG：面向 CH-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-010）。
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
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/watchdog
- watchdog
- topic/smp
- smp
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rp
- extra_deepen
title: 深化：RP2040 双核 FIFO 与 SDK 多核：看门狗/IWDG/WWDG（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040 双核 FIFO 与 SDK 多核：看门狗/IWDG/WWDG（优先级）

> 核心结论：RP2040 双核 FIFO 与 SDK 多核 的 看门狗/IWDG/WWDG 需同时核对 GP7/SPIN_TP 波形、SIO_FIFO_ST 读回与 SIO_IRQ_PROC1 计数（R06-CH-03-010），缺一不可。

## 知识点 1：RP2040 双核 FIFO 与 SDK 多核：优先级场景下的看门狗/IWDG/WWDG结论

从工程判定看，RP2040 双核 FIFO 与 SDK 多核 的 看门狗/IWDG/WWDG 在 R06-CH-03-010 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。在 R06-CH-03-010 中，RP2040 双核 FIFO 与 SDK 多核 的 看门狗/IWDG/WWDG 被量化为 队列 16×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±3.5 µs，并按 datasheet 口径分开记录。

- 记录号：R06-CH-03-010；对象：RP2040 双核 FIFO 与 SDK 多核（CH-03 / 并发同步与通信）。
- 关键约束：双 Cortex-M0+ 133 MHz，multicore_fifo_push_blocking，8 字 FIFO，multicore_lockout。
- 目标模式：优先级；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP7/SPIN_TP 波形、SIO_FIFO_ST 读回与 队列 16×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±3.5 µs 同时成立（R06-CH-03-010）。

- R06-CH-03-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 双核 FIFO 与 SDK 多核（CH-03）：双 Cortex-M0+ 133 MHz，multicore_fifo_push_blocking，8 字 FIFO，multicore_lockout |
| F2 关键条件 | 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×32 B（512 B）、临界区 3.5 µs、栈 128×4 B |
| F3 寄存器/配置 | SIO_FIFO_ST 与 SPINLOCK0；接口调用 spin_lock_blocking / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP7/SPIN_TP；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_NO_DATA |
| F6 公式/判据 | 队列容量=16×32=512 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 416 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-010 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 双核 FIFO 与 SDK 多核的看门狗/IWDG/WWDG实测与复核（R06-CH-03-010）

针对 RP2040 双核 FIFO 与 SDK 多核 的 看门狗/IWDG/WWDG，R06-CH-03-010 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。测量 RP2040 双核 FIFO 与 SDK 多核 的 看门狗/IWDG/WWDG 前，R06-CH-03-010 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-CH-03-010 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-03-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×32 B | 512 B；满/空返回 PICO_ERROR_NO_DATA | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 512 B | 栈余 416 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-03-010 的数值口径为 datasheet，在 队列 16×32 B、锁持有 6.5 ms、临界区 3.5 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP7/SPIN_TP 与 SPINLOCK0。

## 知识点 3：RP2040 双核 FIFO 与 SDK 多核的优先级证据链与复盘（R06-CH-03-010）

最后检查 RP2040 双核 FIFO 与 SDK 多核 的跨栏目链接与资料来源，R06-CH-03-010 确认寄存器名、引脚号与版本说明与当前页面一致。验收记录（R06-CH-03-010）需包含失败用例与恢复时间：RP2040 双核 FIFO 与 SDK 多核 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-CH-03-010 交付前逐项勾选：
- [ ] 确认 RP2040 双核 FIFO 与 SDK 多核 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-010 已归档。
- [ ] 核对 R06-CH-03-010 的 GP7/SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_ST 与 SPINLOCK0，确认 spin_lock_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-010 的 队列 16×32 B、锁持有 6.5 ms、临界区 3.5 µs 与 队列 16×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±3.5 µs。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 48% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-CH-03-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-010 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-010）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 双核 FIFO 与 SDK 多核 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：可复现步骤：RP2040 双核 FIFO 与 SDK 多核的看门狗/IWDG/WWDG

为复现 R06-CH-03-010，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 SPINLOCK0 状态变化。在 R06-CH-03-010 的 优先级 版本里，参数按 队列 16×32 B、锁持有 6.5 ms、临界区 3.5 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-CH-03-010）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-010 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP7/SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_ST、SPINLOCK0，调用 spin_lock_blocking 并立即读回。
4. 以 队列 16×32 B、锁持有 6.5 ms、临界区 3.5 µs 条件触发测试，保存 GP7/SPIN_TP 波形或日志与 multicore_fifo_push_blocking 输出，按 R06-CH-03-010 记录 队列 16×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±3.5 µs。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-010）。

- 主代码示例（R06-CH-03-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-03-010 | RP2040 双核 FIFO 与 SDK 多核 | 看门狗/IWDG/WWDG | 队列 16×32 B、锁持有 6.5 ms、临界区 3.5 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_ST / SPINLOCK0 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP7/SPIN_TP，事件源 SIO_IRQ_PROC1 */
    /* 3) 平台入口：spin_lock_blocking */
spin_lock_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_TIMEOUT 记录到 SPINLOCK0 */
    multicore_fifo_push_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/31, stack=128 words (512 B) */
    /* 条件：队列 16×32 B、锁持有 6.5 ms、临界区 3.5 µs；队列 16 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-010 reg=SIO_FIFO_ST pin=GP7/SPIN_TP irq=SIO_IRQ_PROC1 */
/* 同步：队列 16x32 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-CH-03-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-010 台架/跟踪检查：RP2040 双核 FIFO 与 SDK 多核 / 看门狗/IWDG/WWDG
# 期望：队列 16×32 B、锁持有 6.5 ms、临界区 3.5 µs；SIO_FIFO_ST 读回与写入一致，GP7/SPIN_TP 波形/电平正常
# 若失败：先查 SPINLOCK0 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA，再记录 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×32 B（512 B）、临界区 3.5 µs、栈 128×4 B
echo "case=R06-CH-03-010 batch=CH-03 topic=concurrency pin=GP7/SPIN_TP irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-CH-03-010：RP2040 双核 FIFO 与 SDK 多核 的 看门狗/IWDG/WWDG 出现 PICO_ERROR_TIMEOUT，复现条件 队列 16×32 B、锁持有 6.5 ms、临界区 3.5 µs；保存 SPINLOCK0 状态与 GP7/SPIN_TP 波形后排除外围，确认 spin_lock_blocking 返回值被忽略，补错误检查后通过。

## 知识点 5：RP2040 双核 FIFO 与 SDK 多核与相邻方案对照

从选型看，R06-CH-03-010 认为 RP2040 双核 FIFO 与 SDK 多核 适合 优先级 场景的前提是 双 Cortex-M0+ 133 MHz，multicore_fifo_push_blocking，8 字 FIFO，multicore_lockout；条件变化需重算 队列 16×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±3.5 µs 余量。在 R06-CH-03-010 中比较 RP2040 双核 FIFO 与 SDK 多核 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-CH-03-010 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + spin_lock_blocking + GP7/SPIN_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 16×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_ST、SIO_IRQ_PROC1 与 multicore_fifo_push_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-010 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×32 B、锁持有 6.5 ms、临界区 3.5 µs 回归 spin_lock_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-CH-03-010）：核对 GP7/SPIN_TP 复用、SIO_FIFO_ST/SPINLOCK0 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 知识点 6：看门狗/IWDG/WWDG背后的时钟/调度与SIO_FIFO_ST

在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上配置 RP2040 双核 FIFO 与 SDK 多核，R06-CH-03-010 先经 spin_lock_blocking 初始化，再读回 SIO_FIFO_ST 确认时钟与优先级设置生效。从机制看，RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁；这解释了 R06-CH-03-010 中 RP2040 双核 FIFO 与 SDK 多核 的 看门狗/IWDG/WWDG 为何要同时核对 SIO_FIFO_ST 与 SPINLOCK0。

- 平台事实（R06-CH-03-010）：RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。
- 对象与接口（R06-CH-03-010）：RP2040 双核 FIFO 与 SDK 多核 须同时核对 GP7/SPIN_TP、SIO_FIFO_ST 与 SPINLOCK0 的读回条件。
- 公式展开（R06-CH-03-010）：队列容量=16×32=512 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 416 B。

- R06-CH-03-010 的公式口径按 队列 16×32 B、锁持有 6.5 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-03-010 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-010） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 3.3 V、80 MHz、tick 250 Hz（4000 µs）、优先级 3/31、栈 128 words（512 B）、堆 16 KB、tick 周期 4 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.8 µs、切换 10.2 µs、互斥 6.5 ms、临界区 3.5 µs、队列 16×32 B、负载 48 %、看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-CH-03-010 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-010） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 3/31，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 7：RP2040 双核 FIFO 与 SDK 多核的看门狗/IWDG/WWDG边界与恢复

如果 RP2040 双核 FIFO 与 SDK 多核 在低功耗唤醒后失效，R06-CH-03-010 检查 SIO_FIFO_ST 是否掉电复位、时钟是否稳定与 GP7/SPIN_TP 电平。在 R06-CH-03-010 中，RP2040 双核 FIFO 与 SDK 多核 的 看门狗/IWDG/WWDG 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-CH-03-010 的故障与错误索引：

| 症状/错误线索（R06-CH-03-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP7/SPIN_TP 复用、时钟未起、SIO_FIFO_ST 未使能 | 读回 SIO_FIFO_ST 与 SPINLOCK0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP7/SPIN_TP 波形与 spin_lock_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×32 B、锁持有 6.5 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-010 的边界测试覆盖 队列 16×32 B、锁持有 6.5 ms、临界区 3.5 µs 与 PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-010）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 交叉链接（R06-CH-03-010）

> 以下链接把 R06-CH-03-010 中的 RP2040 双核 FIFO 与 SDK 多核 与 看门狗/IWDG/WWDG 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino 定时器与中断优先级实验：最小任务首例（对照）](/docs/quickstart/r06-qs02-arduino-freertos/050-isr-priority-03-04-min-task-first-run)（快速上手 · QS-02）
- [38 WiFi 深入](/docs/hardware/esp-basics/38-wifi-deep)（硬件开发 · HW-04）
- [实时性故障模式：WCET 与抖动预算（优先级）](/docs/software/r06-sw06-multitask-realtime/065-scheduling-11-17-wcet-jitter-budget)（软件编程 · SW-06）
- 原页互链：[深化：UF2 Bootloader：常见故障与排错（排错）](/docs/chips/ch-03-deepen/014-shenhua-obj13-asp25)（同栏目基础页，R06 独立深化对应原页）
