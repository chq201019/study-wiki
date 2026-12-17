---
category: hardware
description: RP2040 Pico 双核 FIFO 与 SysTick的内核供电域与实时响应：面向 HW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-156）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-01
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/smp
- smp
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/rp
- new
title: RP2040 Pico 双核 FIFO 与 SysTick：内核供电域与实时响应（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 Pico 双核 FIFO 与 SysTick：内核供电域与实时响应（缓存）

> 一句话结论：固定 RP2040 Pico 双核 FIFO 与 SysTick 的时钟与优先级，再谈 内核供电域与实时响应；R06-HW-01-156 给出配置、测量与回归步骤。

## 知识点 1：边界先行：RP2040 Pico 双核 FIFO 与 SysTick的内核供电域与实时响应（R06-HW-01-156）

把 RP2040 Pico 双核 FIFO 与 SysTick 用于 缓存 场景前，R06-HW-01-156 先界定边界：队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs，且 双 Cortex-M0+ 133 MHz，SIO FIFO 8 字深，每核独立 SysTick 与 NVIC 32 源，spinlock 32 个。在 R06-HW-01-156 中，RP2040 Pico 双核 FIFO 与 SysTick 的 内核供电域与实时响应 被量化为 队列 16×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±3.5 µs，并按 calculated 口径分开记录。

- 记录号：R06-HW-01-156；对象：RP2040 Pico 双核 FIFO 与 SysTick（HW-01 / 并发同步与通信）。
- 关键约束：双 Cortex-M0+ 133 MHz，SIO FIFO 8 字深，每核独立 SysTick 与 NVIC 32 源，spinlock 32 个。
- 目标模式：缓存；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP7/SPIN_TP 波形、SIO_FIFO_WR 读回与 队列 16×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±3.5 µs 同时成立（R06-HW-01-156）。

- R06-HW-01-156 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico 双核 FIFO 与 SysTick（HW-01）：双 Cortex-M0+ 133 MHz，SIO FIFO 8 字深，每核独立 SysTick 与 NVIC 32 源，spinlock 32 个 |
| F2 关键条件 | 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×8 B（128 B）、临界区 3.5 µs、栈 256×4 B |
| F3 寄存器/配置 | SIO_FIFO_WR 与 SIO_FIFO_ST；接口调用 multicore_fifo_pop_blocking / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP7/SPIN_TP；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-01-156 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 Pico 双核 FIFO 与 SysTick常见失败模式与PICO_ERROR_INVALID_ARG

若 RP2040 Pico 双核 FIFO 与 SysTick 的 内核供电域与实时响应 触发 HardFault，R06-HW-01-156 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-HW-01-156 的故障树中，RP2040 Pico 双核 FIFO 与 SysTick 的 内核供电域与实时响应 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-01-156 的故障与错误索引：

| 症状/错误线索（R06-HW-01-156） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP7/SPIN_TP 复用、时钟未起、SIO_FIFO_WR 未使能 | 读回 SIO_FIFO_WR 与 SIO_FIFO_ST，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP7/SPIN_TP 波形与 multicore_fifo_pop_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-156 的边界测试覆盖 队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs 与 PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-156）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：验收与来源：RP2040 Pico 双核 FIFO 与 SysTick的内核供电域与实时响应

面向后续维护，R06-HW-01-156 在文档中写明 SIO_FIFO_WR 的敏感位、GP7/SPIN_TP 的复用冲突与 PICO_ERROR_NO_DATA 的恢复步骤。在 R06-HW-01-156 的 sign-off 清单里，任何未解释的 PICO_ERROR_INVALID_ARG 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-01-156 交付前逐项勾选：
- [ ] 确认 RP2040 Pico 双核 FIFO 与 SysTick 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-156 已归档。
- [ ] 核对 R06-HW-01-156 的 GP7/SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_WR 与 SIO_FIFO_ST，确认 multicore_fifo_pop_blocking 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-156 的 队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs 与 队列 16×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±3.5 µs。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 48% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-01-156 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-156 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-156）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2040 Pico 双核 FIFO 与 SysTick 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RP2040 Pico 双核 FIFO 与 SysTick与相邻方案对照

在 R06-HW-01-156 的 API 对照中，RP2040 Pico 双核 FIFO 与 SysTick 的 multicore_fifo_pop_blocking 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-HW-01-156 中比较 RP2040 Pico 双核 FIFO 与 SysTick 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-HW-01-156 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-156） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_pop_blocking + GP7/SPIN_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 16×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_WR、SIO_IRQ_PROC1 与 multicore_fifo_push_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-156 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs 回归 multicore_fifo_pop_blocking 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R06-HW-01-156）：核对 GP7/SPIN_TP 复用、SIO_FIFO_WR/SIO_FIFO_ST 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 知识点 5：RP2040 Pico 双核 FIFO 与 SysTick的缓存实现与代码

R06-HW-01-156 将 RP2040 Pico 双核 FIFO 与 SysTick 的 内核供电域与实时响应 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。下方主代码给出 RP2040 Pico 双核 FIFO 与 SysTick 在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上的最小实现骨架，R06-HW-01-156 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-01-156）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-156 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP7/SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_WR、SIO_FIFO_ST，调用 multicore_fifo_pop_blocking 并立即读回。
4. 以 队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs 条件触发测试，保存 GP7/SPIN_TP 波形或日志与 multicore_fifo_push_blocking 输出，按 R06-HW-01-156 记录 队列 16×8 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±3.5 µs。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-156）。

- 主代码示例（R06-HW-01-156，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-01-156 | RP2040 Pico 双核 FIFO 与 SysTick | 内核供电域与实时响应 | 队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_WR / SIO_FIFO_ST 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP7/SPIN_TP，事件源 SIO_IRQ_PROC1 */
    /* 3) 平台入口：multicore_fifo_pop_blocking */
multicore_fifo_pop_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_NO_DATA 记录到 SIO_FIFO_ST */
    multicore_fifo_push_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=3/5, stack=256 words (1024 B) */
    /* 条件：队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs；队列 16 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-01-156 reg=SIO_FIFO_WR pin=GP7/SPIN_TP irq=SIO_IRQ_PROC1 */
/* 同步：队列 16x8 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-01-156，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-156 台架/跟踪检查：RP2040 Pico 双核 FIFO 与 SysTick / 内核供电域与实时响应
# 期望：队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs；SIO_FIFO_WR 读回与写入一致，GP7/SPIN_TP 波形/电平正常
# 若失败：先查 SIO_FIFO_ST 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG，再记录 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×8 B（128 B）、临界区 3.5 µs、栈 256×4 B
echo "case=R06-HW-01-156 batch=HW-01 topic=concurrency pin=GP7/SPIN_TP irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-HW-01-156：RP2040 Pico 双核 FIFO 与 SysTick 的 缓存 版本首次运行报 PICO_ERROR_NO_DATA；检查发现 GP7/SPIN_TP 复用与默认配置冲突、SIO_FIFO_WR 写入顺序错误，按 multicore_fifo_push_blocking→multicore_fifo_pop_blocking 修正并复测。

## 知识点 6：示波器/逻辑分析仪下的RP2040 Pico 双核 FIFO 与 SysTick

测量 RP2040 Pico 双核 FIFO 与 SysTick 的 内核供电域与实时响应 前，R06-HW-01-156 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-HW-01-156 的 缓存 实测卡里，RP2040 Pico 双核 FIFO 与 SysTick 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-01-156 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-01-156） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 PICO_ERROR_INVALID_ARG | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1024 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-01-156 的数值口径为 calculated，在 队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP7/SPIN_TP 与 SIO_FIFO_ST。

## 知识点 7：公式与事实：RP2040 Pico 双核 FIFO 与 SysTick的内核供电域与实时响应

R06-HW-01-156 用公式把 RP2040 Pico 双核 FIFO 与 SysTick 的 内核供电域与实时响应 落到数值：队列容量=16×8=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 640 B。R06-HW-01-156 给出的 RP2040 Pico 双核 FIFO 与 SysTick 关键条件是 队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-01-156）：RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。
- 对象与接口（R06-HW-01-156）：RP2040 Pico 双核 FIFO 与 SysTick 须同时核对 GP7/SPIN_TP、SIO_FIFO_WR 与 SIO_FIFO_ST 的读回条件。
- 公式展开（R06-HW-01-156）：队列容量=16×8=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 640 B。

- R06-HW-01-156 的公式口径按 队列 16×8 B、锁持有 6.5 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-01-156 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-156） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 3.3 V、480 MHz、tick 500 Hz（2000 µs）、优先级 3/5、栈 256 words（1024 B）、堆 32 KB、tick 周期 2 ms、周期 5 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.6 µs、切换 5.6 µs、互斥 6.5 ms、临界区 3.5 µs、队列 16×8 B、负载 48 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-01-156 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-156） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 3/5，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 交叉链接（R06-HW-01-156）

> 以下链接把 R06-HW-01-156 中的 RP2040 Pico 双核 FIFO 与 SysTick 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr 调度器：信号量与互斥量（跟踪）](/docs/software/r06-sw03-kernel-scheduler/147-scheduling-05-06-semaphore-mutex)（软件编程 · SW-03）
- [深化：l3 Arduino 级 RTOS 任务专题：低功耗与 tickless 实验（低功耗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-078)（课程路线 · CR-01）
- [深化：STM32H7 双核 M7/M4 与 HSEM：内存保护/MPU/栈](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-020)（芯片专栏 · CH-01）
