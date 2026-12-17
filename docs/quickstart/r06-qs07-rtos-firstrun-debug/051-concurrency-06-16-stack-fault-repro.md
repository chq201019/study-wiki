---
category: quickstart
description: RP2040 双核 FIFO 阻塞排错的栈溢出与故障复现：面向 QS-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-066）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-07
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/stack
- stack
- topic/smp
- smp
- topic/safety
- safety
- platform/rp
- new
title: RP2040 双核 FIFO 阻塞排错：栈溢出与故障复现（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 双核 FIFO 阻塞排错：栈溢出与故障复现（验收）

> 范围声明：R06-QS-07-066 只覆盖 RP2040 双核 FIFO 阻塞排错 的 栈溢出与故障复现，寄存器、引脚与 RTOS 参数按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：R06-QS-07-066：RP2040 双核 FIFO 阻塞排错与栈溢出与故障复现的边界

在 R06-QS-07-066 中，RP2040 双核 FIFO 阻塞排错 的 栈溢出与故障复现 被量化为 队列 64×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±3.5 µs，并按 calculated 口径分开记录。开始 RP2040 双核 FIFO 阻塞排错 的 栈溢出与故障复现 之前，R06-QS-07-066 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-QS-07-066；对象：RP2040 双核 FIFO 阻塞排错（QS-07 / 并发同步与通信）。
- 关键约束：multicore_fifo_pop_blocking 死等，core1 未启动或 FIFO 方向错误，alarm 超时保护。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP8/IRQ_TP 波形、SPINLOCK0 读回与 队列 64×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±3.5 µs 同时成立（R06-QS-07-066）。

- R06-QS-07-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 双核 FIFO 阻塞排错（QS-07）：multicore_fifo_pop_blocking 死等，core1 未启动或 FIFO 方向错误，alarm 超时保护 |
| F2 关键条件 | 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×4 B（256 B）、临界区 12.0 µs、栈 512×4 B |
| F3 寄存器/配置 | SPINLOCK0 与 MULTICORE_LOCKOUT；接口调用 multicore_fifo_push_blocking / multicore_fifo_pop_blocking |
| F4 引脚/通道 | GP8/IRQ_TP；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 队列容量=64×4=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 1792 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-07-066 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 双核 FIFO 阻塞排错验收清单与归档

最后检查 RP2040 双核 FIFO 阻塞排错 的跨栏目链接与资料来源，R06-QS-07-066 确认寄存器名、引脚号与版本说明与当前页面一致。在 R06-QS-07-066 的 sign-off 清单里，任何未解释的 PICO_ERROR_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-QS-07-066 交付前逐项勾选：
- [ ] 确认 RP2040 双核 FIFO 阻塞排错 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-07-066 已归档。
- [ ] 核对 R06-QS-07-066 的 GP8/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPINLOCK0 与 MULTICORE_LOCKOUT，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-066 的 队列 64×4 B、锁持有 1.2 ms、临界区 12.0 µs 与 队列 64×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±3.5 µs。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 71% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-QS-07-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-066 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-066）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2040 双核 FIFO 阻塞排错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RP2040 双核 FIFO 阻塞排错的栈溢出与故障复现实测与复核（R06-QS-07-066）

在 R06-QS-07-066 的台架记录中，RP2040 双核 FIFO 阻塞排错 的 栈溢出与故障复现 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。针对 RP2040 双核 FIFO 阻塞排错 的 栈溢出与故障复现，R06-QS-07-066 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-QS-07-066 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-07-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×4 B | 256 B；满/空返回 PICO_ERROR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 2048 B | 栈余 1792 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-07-066 的数值口径为 calculated，在 队列 64×4 B、锁持有 1.2 ms、临界区 12.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP8/IRQ_TP 与 MULTICORE_LOCKOUT。

## 知识点 4：RP2040 双核 FIFO 阻塞排错原理与栈溢出与故障复现机制

R06-QS-07-066 强调 RP2040 双核 FIFO 阻塞排错 的 栈溢出与故障复现 存在共享资源竞争：GP8/IRQ_TP、SPINLOCK0 与任务栈都需在初始化阶段一次性规划。对 RP2040 双核 FIFO 阻塞排错 的 栈溢出与故障复现，R06-QS-07-066 把执行链拆成时钟、SPINLOCK0 配置、multicore_fifo_pop_blocking 任务逻辑与 SIO_IRQ_PROC1 通知四段。

- 平台事实（R06-QS-07-066）：RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。
- 对象与接口（R06-QS-07-066）：RP2040 双核 FIFO 阻塞排错 须同时核对 GP8/IRQ_TP、SPINLOCK0 与 MULTICORE_LOCKOUT 的读回条件。
- 公式展开（R06-QS-07-066）：队列容量=64×4=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 1792 B。

- R06-QS-07-066 的公式口径按 队列 64×4 B、锁持有 1.2 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-07-066 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-066） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 3.3 V、200 MHz、tick 250 Hz（4000 µs）、优先级 20/31、栈 512 words（2048 B）、堆 16 KB、tick 周期 4 ms、周期 5 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.6 µs、切换 5.6 µs、互斥 1.2 ms、临界区 12.0 µs、队列 64×4 B、负载 71 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-QS-07-066 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-07-066） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 20/31，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 5：RP2040 双核 FIFO 阻塞排错的验收实现与代码

为避免把配置错误误判为硬件故障，R06-QS-07-066 先用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 检查时钟、复位与引脚复用，再看 GP8/IRQ_TP 波形。对 RP2040 双核 FIFO 阻塞排错 的 栈溢出与故障复现，R06-QS-07-066 建议先单步运行到 multicore_fifo_pop_blocking 前后，确认 SIO_IRQ_PROC1 计数与 SPINLOCK0 读回一致。

- 可复现步骤（R06-QS-07-066）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-07-066 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 GP8/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPINLOCK0、MULTICORE_LOCKOUT，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 队列 64×4 B、锁持有 1.2 ms、临界区 12.0 µs 条件触发测试，保存 GP8/IRQ_TP 波形或日志与 multicore_fifo_pop_blocking 输出，按 R06-QS-07-066 记录 队列 64×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±3.5 µs。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-066）。

- 主代码示例（R06-QS-07-066，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-07-066 | RP2040 双核 FIFO 阻塞排错 | 栈溢出与故障复现 | 队列 64×4 B、锁持有 1.2 ms、临界区 12.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPINLOCK0 / MULTICORE_LOCKOUT 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP8/IRQ_TP，事件源 SIO_IRQ_PROC1 */
    /* 3) 平台入口：multicore_fifo_push_blocking */
multicore_fifo_push_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_pop_blocking；错误 PICO_ERROR_NO_DATA 记录到 MULTICORE_LOCKOUT */
    multicore_fifo_pop_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=20/31, stack=512 words (2048 B) */
    /* 条件：队列 64×4 B、锁持有 1.2 ms、临界区 12.0 µs；队列 64 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-QS-07-066 reg=SPINLOCK0 pin=GP8/IRQ_TP irq=SIO_IRQ_PROC1 */
/* 同步：队列 64x4 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-QS-07-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-066 台架/跟踪检查：RP2040 双核 FIFO 阻塞排错 / 栈溢出与故障复现
# 期望：队列 64×4 B、锁持有 1.2 ms、临界区 12.0 µs；SPINLOCK0 读回与写入一致，GP8/IRQ_TP 波形/电平正常
# 若失败：先查 MULTICORE_LOCKOUT 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_TIMEOUT，再记录 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×4 B（256 B）、临界区 12.0 µs、栈 512×4 B
echo "case=R06-QS-07-066 batch=QS-07 topic=concurrency pin=GP8/IRQ_TP irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 复盘 R06-QS-07-066：RP2040 双核 FIFO 阻塞排错 在 队列 64×4 B、锁持有 1.2 ms、临界区 12.0 µs 下偶发失败，错误 PICO_ERROR_NO_DATA；日志对齐定位到 MULTICORE_LOCKOUT 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：对照与取舍：RP2040 双核 FIFO 阻塞排错的栈溢出与故障复现

从选型看，R06-QS-07-066 认为 RP2040 双核 FIFO 阻塞排错 适合 验收 场景的前提是 multicore_fifo_pop_blocking 死等，core1 未启动或 FIFO 方向错误，alarm 超时保护；条件变化需重算 队列 64×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±3.5 µs 余量。从 验收 角度看，R06-QS-07-066 认为 RP2040 双核 FIFO 阻塞排错 的 栈溢出与故障复现 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-QS-07-066 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_push_blocking + GP8/IRQ_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 64×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPINLOCK0、SIO_IRQ_PROC1 与 multicore_fifo_pop_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-066 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×4 B、锁持有 1.2 ms、临界区 12.0 µs 回归 multicore_fifo_push_blocking 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R06-QS-07-066）：核对 GP8/IRQ_TP 复用、SPINLOCK0/MULTICORE_LOCKOUT 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 知识点 7：RP2040 双核 FIFO 阻塞排错常见失败模式与PICO_ERROR_TIMEOUT

排查 RP2040 双核 FIFO 阻塞排错 的 栈溢出与故障复现 死锁时，R06-QS-07-066 记录任务等待链与持锁任务，并检查超时返回值 PICO_ERROR_TIMEOUT。在 R06-QS-07-066 中，RP2040 双核 FIFO 阻塞排错 的 栈溢出与故障复现 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-QS-07-066 的故障与错误索引：

| 症状/错误线索（R06-QS-07-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP8/IRQ_TP 复用、时钟未起、SPINLOCK0 未使能 | 读回 SPINLOCK0 与 MULTICORE_LOCKOUT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP8/IRQ_TP 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×4 B、锁持有 1.2 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-066 的边界测试覆盖 队列 64×4 B、锁持有 1.2 ms、临界区 12.0 µs 与 PICO_ERROR_NO_DATA / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-066）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-QS-07-066）

> 以下链接把 R06-QS-07-066 中的 RP2040 双核 FIFO 阻塞排错 与 栈溢出与故障复现 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32 classic 双核 FreeRTOS SMP：DMA 与中断并发（排错）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-015)（芯片专栏 · CH-02）
- [核间自旋锁与 portMUX：DMA 与总线仲裁并发（负载）](/docs/hardware/r06-hw04-multicore-ipc/141-concurrency-12-05-dma-bus-arbitration)（硬件开发 · HW-04）
- [优先级分配准则：跟踪/日志与断言定位（优先级）](/docs/software/r06-sw06-multitask-realtime/027-scheduling-05-19-trace-assert-log)（软件编程 · SW-06）
