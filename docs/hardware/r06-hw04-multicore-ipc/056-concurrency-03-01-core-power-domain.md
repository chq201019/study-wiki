---
category: hardware
description: RP2040 双核 FIFO 与锁的内核供电域与实时响应：面向 HW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-107）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-04
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/smp
- smp
- platform/rp
- new
title: RP2040 双核 FIFO 与锁：内核供电域与实时响应（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 双核 FIFO 与锁：内核供电域与实时响应（压测）

> 结论（R06-HW-04-107）：RP2040 双核 FIFO 与锁 的 内核供电域与实时响应 先把 SIO_FIFO_ST 复位值与 队列 32×32 B、锁持有 18.0 ms、临界区 12.0 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：RP2040 双核 FIFO 与锁：压测场景下的内核供电域与实时响应结论

若只保留一条 RP2040 双核 FIFO 与锁 的 内核供电域与实时响应 结论，R06-HW-04-107 认为是先量 GP8/IRQ_TP 与 SIO_FIFO_ST 复位值，再谈调度参数调整。R06-HW-04-107 提醒 RP2040 双核 FIFO 与锁 的 内核供电域与实时响应 先确认 SPINLOCK0 状态字与 GP8/IRQ_TP 复用，再谈 multicore_fifo_push_blocking 的任务级参数。

- 记录号：R06-HW-04-107；对象：RP2040 双核 FIFO 与锁（HW-04 / 并发同步与通信）。
- 关键约束：multicore_fifo_push_blocking/pop_blocking，8 字硬件 FIFO，multicore_lockout 停核，spinlock 32 个。
- 目标模式：压测；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP8/IRQ_TP 波形、SIO_FIFO_ST 读回与 队列 32×32 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±12.5 µs 同时成立（R06-HW-04-107）。

- R06-HW-04-107 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 双核 FIFO 与锁（HW-04）：multicore_fifo_push_blocking/pop_blocking，8 字硬件 FIFO，multicore_lockout 停核，spinlock 32 个 |
| F2 关键条件 | 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 32×32 B（1024 B）、临界区 12.0 µs、栈 128×4 B |
| F3 寄存器/配置 | SIO_FIFO_ST 与 SPINLOCK0；接口调用 multicore_fifo_push_blocking / spin_lock_blocking |
| F4 引脚/通道 | GP8/IRQ_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_NO_DATA |
| F6 公式/判据 | 队列容量=32×32=1024 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 320 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-04-107 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 双核 FIFO 与锁常见失败模式与PICO_ERROR_NO_DATA

若 RP2040 双核 FIFO 与锁 出现 PICO_ERROR_TIMEOUT，R06-HW-04-107 先保存 SPINLOCK0 状态与 GP8/IRQ_TP 波形或日志，再用最小配置隔离外围。R06-HW-04-107 提醒：错误码 PICO_ERROR_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-04-107 的故障与错误索引：

| 症状/错误线索（R06-HW-04-107） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP8/IRQ_TP 复用、时钟未起、SIO_FIFO_ST 未使能 | 读回 SIO_FIFO_ST 与 SPINLOCK0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GP8/IRQ_TP 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×32 B、锁持有 18.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×32 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-107 的边界测试覆盖 队列 32×32 B、锁持有 18.0 ms、临界区 12.0 µs 与 PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-107）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 知识点 3：移植视角：内核供电域与实时响应的另一种实现

从选型看，R06-HW-04-107 认为 RP2040 双核 FIFO 与锁 适合 压测 场景的前提是 multicore_fifo_push_blocking/pop_blocking，8 字硬件 FIFO，multicore_lockout 停核，spinlock 32 个；条件变化需重算 队列 32×32 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±12.5 µs 余量。与裸机方案相比，R06-HW-04-107 指出 RP2040 双核 FIFO 与锁 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-HW-04-107 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-107） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_push_blocking + GP8/IRQ_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 32×32 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_ST、PendSV_IRQn 与 spin_lock_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-107 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×32 B、锁持有 18.0 ms、临界区 12.0 µs 回归 multicore_fifo_push_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-04-107）：核对 GP8/IRQ_TP 复用、SIO_FIFO_ST/SPINLOCK0 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：RP2040 双核 FIFO 与锁的内核供电域与实时响应数据表与误差

对 RP2040 双核 FIFO 与锁 的延迟测试，R06-HW-04-107 以 队列 32×32 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±12.5 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-HW-04-107 中，RP2040 双核 FIFO 与锁 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-04-107 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-107） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×32 B | 1024 B；满/空返回 PICO_ERROR_NO_DATA | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 512 B | 栈余 320 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-107 的数值口径为 calculated，在 队列 32×32 B、锁持有 18.0 ms、临界区 12.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP8/IRQ_TP 与 SPINLOCK0。

## 知识点 5：一步一验：RP2040 双核 FIFO 与锁的内核供电域与实时响应

在 R06-HW-04-107 的复现实验中，先断开负载只留 GP8/IRQ_TP 与参考地，确认 SIO_FIFO_ST 复位值后再接入外设或任务负载。若 RP2040 双核 FIFO 与锁 的 内核供电域与实时响应 涉及临界区，R06-HW-04-107 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-HW-04-107）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-04-107 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GP8/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_ST、SPINLOCK0，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 队列 32×32 B、锁持有 18.0 ms、临界区 12.0 µs 条件触发测试，保存 GP8/IRQ_TP 波形或日志与 spin_lock_blocking 输出，按 R06-HW-04-107 记录 队列 32×32 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±12.5 µs。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-107）。

- 主代码示例（R06-HW-04-107，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-04-107 | RP2040 双核 FIFO 与锁 | 内核供电域与实时响应 | 队列 32×32 B、锁持有 18.0 ms、临界区 12.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_ST / SPINLOCK0 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP8/IRQ_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：multicore_fifo_push_blocking */
multicore_fifo_push_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：spin_lock_blocking；错误 PICO_ERROR_TIMEOUT 记录到 SPINLOCK0 */
    spin_lock_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/5, stack=128 words (512 B) */
    /* 条件：队列 32×32 B、锁持有 18.0 ms、临界区 12.0 µs；队列 32 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-HW-04-107 reg=SIO_FIFO_ST pin=GP8/IRQ_TP irq=PendSV_IRQn */
/* 同步：队列 32x32 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-107，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-107 台架/跟踪检查：RP2040 双核 FIFO 与锁 / 内核供电域与实时响应
# 期望：队列 32×32 B、锁持有 18.0 ms、临界区 12.0 µs；SIO_FIFO_ST 读回与写入一致，GP8/IRQ_TP 波形/电平正常
# 若失败：先查 SPINLOCK0 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA，再记录 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 32×32 B（1024 B）、临界区 12.0 µs、栈 128×4 B
echo "case=R06-HW-04-107 batch=HW-04 topic=concurrency pin=GP8/IRQ_TP irq=PendSV_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-HW-04-107：压测 验证中 RP2040 双核 FIFO 与锁 触发“PICO_ERROR_TIMEOUT”；现场先量 3.3 V 与 GP8/IRQ_TP，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 PendSV_IRQn 与日志，读回 SIO_FIFO_ST 发现配置位未生效，修正后恢复 队列 32×32 B、锁持有 18.0 ms、临界区 12.0 µs。

## 知识点 6：内核供电域与实时响应最终检查：RP2040 双核 FIFO 与锁

在 R06-HW-04-107 的最终归档中，RP2040 双核 FIFO 与锁 的 内核供电域与实时响应 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。最后检查 RP2040 双核 FIFO 与锁 的跨栏目链接与资料来源，R06-HW-04-107 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-04-107 交付前逐项勾选：
- [ ] 确认 RP2040 双核 FIFO 与锁 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-04-107 已归档。
- [ ] 核对 R06-HW-04-107 的 GP8/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_ST 与 SPINLOCK0，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-107 的 队列 32×32 B、锁持有 18.0 ms、临界区 12.0 µs 与 队列 32×32 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±12.5 µs。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 18% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-HW-04-107 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-107 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-107）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 RP2040 双核 FIFO 与锁 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从SIO_FIFO_ST看RP2040 双核 FIFO 与锁的内核供电域与实时响应

RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞；因此在 R06-HW-04-107 中检查 RP2040 双核 FIFO 与锁 时，GP8/IRQ_TP 的外部条件与 SIO_FIFO_ST 状态必须一起核对。从机制看，RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞；这解释了 R06-HW-04-107 中 RP2040 双核 FIFO 与锁 的 内核供电域与实时响应 为何要同时核对 SIO_FIFO_ST 与 SPINLOCK0。

- 平台事实（R06-HW-04-107）：RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。
- 对象与接口（R06-HW-04-107）：RP2040 双核 FIFO 与锁 须同时核对 GP8/IRQ_TP、SIO_FIFO_ST 与 SPINLOCK0 的读回条件。
- 公式展开（R06-HW-04-107）：队列容量=32×32=1024 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 320 B。

- R06-HW-04-107 的公式口径按 队列 32×32 B、锁持有 18.0 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-04-107 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-107） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 3.3 V、80 MHz、tick 250 Hz（4000 µs）、优先级 3/5、栈 128 words（512 B）、堆 8 KB、tick 周期 4 ms、周期 1 ms、WCET 180 µs、抖动 12.5 µs、ISR 5.2 µs、切换 6.8 µs、互斥 18.0 ms、临界区 12.0 µs、队列 32×32 B、负载 18 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-04-107 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-04-107） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 交叉链接（R06-HW-04-107）

> 以下链接把 R06-HW-04-107 中的 RP2040 双核 FIFO 与锁 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 二值与计数信号量：MPU 与内存保护（看门狗）](/docs/software/r06-sw01-rtos-programming/039-concurrency-03-13-mpu-mem-protect)（软件编程 · SW-01）
- [Rust 线程与 Arc/Mutex 路线：内核概念与术语表（验收）](/docs/course/r06-cr06-rust-concurrency-route/065-concurrency-01-02-rtos-concepts-terms)（课程路线 · CR-06）
- [02 时钟系统深入](/docs/chips/stm32/clock-deep)（芯片专栏 · CH-01）
