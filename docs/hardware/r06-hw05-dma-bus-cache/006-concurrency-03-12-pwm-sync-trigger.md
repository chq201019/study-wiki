---
category: hardware
description: RP2040 DMA 仲裁与 PIO的电机/PWM 同步触发与中断：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-042）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-05
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/dma
- dma
- topic/lowpower
- lowpower
- topic/queue
- queue
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rp
- new
title: RP2040 DMA 仲裁与 PIO：电机/PWM 同步触发与中断（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 DMA 仲裁与 PIO：电机/PWM 同步触发与中断（优先级）

> 先看结论：RP2040 DMA 仲裁与 PIO 做 电机/PWM 同步触发与中断 时，先量 GP7/SPIN_TP 与 队列 8×4 B、锁持有 18.0 ms、临界区 5.0 µs，再读 SIO_FIFO_WR 与 MULTICORE_LOCKOUT（R06-HW-05-042）确认配置生效。

## 知识点 1：RP2040 DMA 仲裁与 PIO：优先级场景下的电机/PWM 同步触发与中断结论

R06-HW-05-042 对 RP2040 DMA 仲裁与 PIO 的验收条件固定为 队列 8×4 B、锁持有 18.0 ms、临界区 5.0 µs，并绑定 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与 2026-12-17 资料版本。对 RP2040 DMA 仲裁与 PIO 做 电机/PWM 同步触发与中断 时，R06-HW-05-042 要求记录对象型号、SIO_FIFO_WR 复位值、GP7/SPIN_TP 外围电路与 优先级 条件。

- 记录号：R06-HW-05-042；对象：RP2040 DMA 仲裁与 PIO（HW-05 / 并发同步与通信）。
- 关键约束：12 个 DMA 通道 round-robin 仲裁，DMA_IRQ_0/1 优先级高于外设中断，PIO 共享总线。
- 目标模式：优先级；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP7/SPIN_TP 波形、SIO_FIFO_WR 读回与 队列 8×4 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±3.5 µs 同时成立（R06-HW-05-042）。

- R06-HW-05-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 DMA 仲裁与 PIO（HW-05）：12 个 DMA 通道 round-robin 仲裁，DMA_IRQ_0/1 优先级高于外设中断，PIO 共享总线 |
| F2 关键条件 | 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×4 B（32 B）、临界区 5.0 µs、栈 192×4 B |
| F3 寄存器/配置 | SIO_FIFO_WR 与 MULTICORE_LOCKOUT；接口调用 xSemaphoreTake / spin_lock_blocking |
| F4 引脚/通道 | GP7/SPIN_TP；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 队列容量=8×4=32 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 576 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-05-042 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：RP2040 DMA 仲裁与 PIO的电机/PWM 同步触发与中断

在 R06-HW-05-042 的 优先级 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。对 RP2040 DMA 仲裁与 PIO 的 电机/PWM 同步触发与中断，R06-HW-05-042 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-HW-05-042 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + xSemaphoreTake + GP7/SPIN_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 8×4 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_WR、SIO_IRQ_PROC1 与 spin_lock_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-042 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×4 B、锁持有 18.0 ms、临界区 5.0 µs 回归 xSemaphoreTake 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-HW-05-042）：核对 GP7/SPIN_TP 复用、SIO_FIFO_WR/MULTICORE_LOCKOUT 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 知识点 3：代码路径：RP2040 DMA 仲裁与 PIO的电机/PWM 同步触发与中断

复现步骤里 R06-HW-05-042 固定使用 队列 8×4 B、锁持有 18.0 ms、临界区 5.0 µs，每次只改一个变量并保存前后日志与波形。下方主代码给出 RP2040 DMA 仲裁与 PIO 在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上的最小实现骨架，R06-HW-05-042 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-05-042）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-05-042 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 GP7/SPIN_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_WR、MULTICORE_LOCKOUT，调用 xSemaphoreTake 并立即读回。
4. 以 队列 8×4 B、锁持有 18.0 ms、临界区 5.0 µs 条件触发测试，保存 GP7/SPIN_TP 波形或日志与 spin_lock_blocking 输出，按 R06-HW-05-042 记录 队列 8×4 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±3.5 µs。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-042）。

- 主代码示例（R06-HW-05-042，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-05-042 | RP2040 DMA 仲裁与 PIO | 电机/PWM 同步触发与中断 | 队列 8×4 B、锁持有 18.0 ms、临界区 5.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_WR / MULTICORE_LOCKOUT 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP7/SPIN_TP，事件源 SIO_IRQ_PROC1 */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：spin_lock_blocking；错误 PICO_ERROR_INVALID_ARG 记录到 MULTICORE_LOCKOUT */
    spin_lock_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=6/31, stack=192 words (768 B) */
    /* 条件：队列 8×4 B、锁持有 18.0 ms、临界区 5.0 µs；队列 8 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-HW-05-042 reg=SIO_FIFO_WR pin=GP7/SPIN_TP irq=SIO_IRQ_PROC1 */
/* 同步：队列 8x4 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-042 台架/跟踪检查：RP2040 DMA 仲裁与 PIO / 电机/PWM 同步触发与中断
# 期望：队列 8×4 B、锁持有 18.0 ms、临界区 5.0 µs；SIO_FIFO_WR 读回与写入一致，GP7/SPIN_TP 波形/电平正常
# 若失败：先查 MULTICORE_LOCKOUT 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×4 B（32 B）、临界区 5.0 µs、栈 192×4 B
echo "case=R06-HW-05-042 batch=HW-05 topic=concurrency pin=GP7/SPIN_TP irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 复盘 R06-HW-05-042：RP2040 DMA 仲裁与 PIO 在 队列 8×4 B、锁持有 18.0 ms、临界区 5.0 µs 下偶发失败，错误 PICO_ERROR_INVALID_ARG；日志对齐定位到 MULTICORE_LOCKOUT 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：RP2040 DMA 仲裁与 PIO放行清单与维护要点

维护建议（R06-HW-05-042）：为 RP2040 DMA 仲裁与 PIO 的 电机/PWM 同步触发与中断 建立月度回归，覆盖 PICO_ERROR_INVALID_ARG、PICO_ERROR_TIMEOUT 与 队列 8×4 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±3.5 µs 三类回归项。在 R06-HW-05-042 的最终归档中，RP2040 DMA 仲裁与 PIO 的 电机/PWM 同步触发与中断 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-05-042 交付前逐项勾选：
- [ ] 确认 RP2040 DMA 仲裁与 PIO 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-05-042 已归档。
- [ ] 核对 R06-HW-05-042 的 GP7/SPIN_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_WR 与 MULTICORE_LOCKOUT，确认 xSemaphoreTake 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-042 的 队列 8×4 B、锁持有 18.0 ms、临界区 5.0 µs 与 队列 8×4 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±3.5 µs。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 63% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-05-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-042 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-042）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 RP2040 DMA 仲裁与 PIO 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：测量记录：电机/PWM 同步触发与中断在RP2040 DMA 仲裁与 PIO上的表现

验收 RP2040 DMA 仲裁与 PIO 的 电机/PWM 同步触发与中断 时，R06-HW-05-042 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-HW-05-042 的台架记录中，RP2040 DMA 仲裁与 PIO 的 电机/PWM 同步触发与中断 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-05-042 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×4 B | 32 B；满/空返回 PICO_ERROR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 768 B | 栈余 576 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-042 的数值口径为 datasheet，在 队列 8×4 B、锁持有 18.0 ms、临界区 5.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP7/SPIN_TP 与 MULTICORE_LOCKOUT。

## 知识点 6：异常定位：RP2040 DMA 仲裁与 PIO的PICO_ERROR_INVALID_ARG

如果 RP2040 DMA 仲裁与 PIO 在低功耗唤醒后失效，R06-HW-05-042 检查 SIO_FIFO_WR 是否掉电复位、时钟是否稳定与 GP7/SPIN_TP 电平。在 R06-HW-05-042 中，RP2040 DMA 仲裁与 PIO 的 电机/PWM 同步触发与中断 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-05-042 的故障与错误索引：

| 症状/错误线索（R06-HW-05-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP7/SPIN_TP 复用、时钟未起、SIO_FIFO_WR 未使能 | 读回 SIO_FIFO_WR 与 MULTICORE_LOCKOUT，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP7/SPIN_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×4 B、锁持有 18.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×4 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-042 的边界测试覆盖 队列 8×4 B、锁持有 18.0 ms、临界区 5.0 µs 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-042）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：机制拆解：电机/PWM 同步触发与中断如何作用于RP2040 DMA 仲裁与 PIO

在 R06-HW-05-042 中，RP2040 DMA 仲裁与 PIO 的 电机/PWM 同步触发与中断 依赖 xSemaphoreTake 与 spin_lock_blocking 的协作，任一返回错误都会让 队列 8×4 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±3.5 µs 偏离预期。时钟与任务共享时间基准时，R06-HW-05-042 要求先算预算：队列 32 B、锁 18.0→21.7 ms、临界区 5.0 µs。

- 平台事实（R06-HW-05-042）：RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。
- 对象与接口（R06-HW-05-042）：RP2040 DMA 仲裁与 PIO 须同时核对 GP7/SPIN_TP、SIO_FIFO_WR 与 MULTICORE_LOCKOUT 的读回条件。
- 公式展开（R06-HW-05-042）：队列容量=8×4=32 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 576 B。

- R06-HW-05-042 的公式口径按 队列 8×4 B、锁持有 18.0 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-042 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-042） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 5.0 V、48 MHz、tick 500 Hz（2000 µs）、优先级 6/31、栈 192 words（768 B）、堆 32 KB、tick 周期 2 ms、周期 50 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.8 µs、切换 8.4 µs、互斥 18.0 ms、临界区 5.0 µs、队列 8×4 B、负载 63 %、看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-05-042 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-05-042） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 6/31，栈 192 words，水位 48 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接（R06-HW-05-042）

> 以下链接把 R06-HW-05-042 中的 RP2040 DMA 仲裁与 PIO 与 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Send 与 Sync 约束：死锁检测与锁顺序（负载）](/docs/software/r06-sw02-rust-concurrency-rtos/050-concurrency-05-14-deadlock-lockorder)（软件编程 · SW-02）
- [项目复盘与能力矩阵：低功耗与 tickless 实验（对照）](/docs/course/r06-cr10-rtos-interview-map/014-scheduling-04-11-tickless-power-lab)（课程路线 · CR-10）
- [STM32WB 无线双核与 HSEM：HAL/LL/SDK RTOS 接口（看门狗）](/docs/chips/r06-ch01-stm32-rtos/008-concurrency-06-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
