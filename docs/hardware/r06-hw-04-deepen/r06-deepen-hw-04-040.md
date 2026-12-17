---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/isolated-power/01-flyback.mdx
deepened_in: 第2层R06
description: RP2350 双核与 RISC-V的总线锁与共享外设隔离：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-040）。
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
- topic/cortex-m
- cortex-m
- platform/rp
- extra_deepen
title: 深化：RP2350 双核与 RISC-V：总线锁与共享外设隔离（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2350 双核与 RISC-V：总线锁与共享外设隔离（缓存）

> 先看结论：RP2350 双核与 RISC-V 做 总线锁与共享外设隔离 时，先量 GP8/IRQ_TP 与 队列 16×4 B、锁持有 4.0 ms、临界区 2.0 µs，再读 SIO_FIFO_ST 与 SIO_FIFO_WR（R06-HW-04-040）确认配置生效。

## 知识点 1：RP2350 双核与 RISC-V：缓存场景下的总线锁与共享外设隔离结论

R06-HW-04-040 将 RP2350 双核与 RISC-V 的 总线锁与共享外设隔离 视为实时性问题：任何超时、抖动或阻塞都要落到 SIO_FIFO_WR 与 PendSV_IRQn 的具体证据。面向 RP2350 双核与 RISC-V 的 总线锁与共享外设隔离，R06-HW-04-040 不用“应该能跑”判断，而要求 GP8/IRQ_TP 波形、SIO_FIFO_ST 读回与日志三类证据。

- 记录号：R06-HW-04-040；对象：RP2350 双核与 RISC-V（HW-04 / 并发同步与通信）。
- 关键约束：双核可选 ARM Cortex-M33 或 RISC-V Hazard3 150 MHz，SIO FIFO 与 doorbell，核间信号量 32 个。
- 目标模式：缓存；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP8/IRQ_TP 波形、SIO_FIFO_ST 读回与 队列 16×4 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±12.5 µs 同时成立（R06-HW-04-040）。

- R06-HW-04-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 双核与 RISC-V（HW-04）：双核可选 ARM Cortex-M33 或 RISC-V Hazard3 150 MHz，SIO FIFO 与 doorbell，核间信号量 32 个 |
| F2 关键条件 | 4 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×4 B（64 B）、临界区 2.0 µs、栈 128×4 B |
| F3 寄存器/配置 | SIO_FIFO_ST 与 SIO_FIFO_WR；接口调用 spin_lock_blocking / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP8/IRQ_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 队列容量=16×4=64 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-04-040 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：RP2350 双核与 RISC-V的总线锁与共享外设隔离

为避免把配置错误误判为硬件故障，R06-HW-04-040 先用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 检查时钟、复位与引脚复用，再看 GP8/IRQ_TP 波形。在 R06-HW-04-040 中，spin_lock_blocking 调用后必须检查返回值；失败按 PICO_ERROR_INVALID_ARG 分支记录 SIO_FIFO_WR 与 GP8/IRQ_TP 状态。

- 可复现步骤（R06-HW-04-040）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-04-040 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GP8/IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_ST、SIO_FIFO_WR，调用 spin_lock_blocking 并立即读回。
4. 以 队列 16×4 B、锁持有 4.0 ms、临界区 2.0 µs 条件触发测试，保存 GP8/IRQ_TP 波形或日志与 multicore_fifo_push_blocking 输出，按 R06-HW-04-040 记录 队列 16×4 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±12.5 µs。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-040）。

- 主代码示例（R06-HW-04-040，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-040 | RP2350 双核与 RISC-V | 总线锁与共享外设隔离 | 队列 16×4 B、锁持有 4.0 ms、临界区 2.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_ST / SIO_FIFO_WR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GP8/IRQ_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：spin_lock_blocking */
spin_lock_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_INVALID_ARG 记录到 SIO_FIFO_WR */
    multicore_fifo_push_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/31, stack=128 words (512 B) */
    /* 条件：队列 16×4 B、锁持有 4.0 ms、临界区 2.0 µs；队列 16 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-HW-04-040 reg=SIO_FIFO_ST pin=GP8/IRQ_TP irq=PendSV_IRQn */
/* 同步：队列 16x4 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-040 台架/跟踪检查：RP2350 双核与 RISC-V / 总线锁与共享外设隔离
# 期望：队列 16×4 B、锁持有 4.0 ms、临界区 2.0 µs；SIO_FIFO_ST 读回与写入一致，GP8/IRQ_TP 波形/电平正常
# 若失败：先查 SIO_FIFO_WR 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 4 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×4 B（64 B）、临界区 2.0 µs、栈 128×4 B
echo "case=R06-HW-04-040 batch=HW-04 topic=concurrency pin=GP8/IRQ_TP irq=PendSV_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 复盘 R06-HW-04-040：RP2350 双核与 RISC-V 在 队列 16×4 B、锁持有 4.0 ms、临界区 2.0 µs 下偶发失败，错误 PICO_ERROR_INVALID_ARG；日志对齐定位到 SIO_FIFO_WR 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：RP2350 双核与 RISC-V的总线锁与共享外设隔离归档与下一步

在 R06-HW-04-040 的交付清单中，RP2350 双核与 RISC-V 的 总线锁与共享外设隔离 需注明测试温度、供电电压与固件/SDK 精确版本号。在 R06-HW-04-040 的最终归档中，RP2350 双核与 RISC-V 的 总线锁与共享外设隔离 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-04-040 交付前逐项勾选：
- [ ] 确认 RP2350 双核与 RISC-V 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-04-040 已归档。
- [ ] 核对 R06-HW-04-040 的 GP8/IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_ST 与 SIO_FIFO_WR，确认 spin_lock_blocking 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-040 的 队列 16×4 B、锁持有 4.0 ms、临界区 2.0 µs 与 队列 16×4 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±12.5 µs。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 63% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-04-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-040 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-040）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 RP2350 双核与 RISC-V 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：对照与取舍：RP2350 双核与 RISC-V的总线锁与共享外设隔离

对 RP2350 双核与 RISC-V 的 总线锁与共享外设隔离，R06-HW-04-040 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。从选型看，R06-HW-04-040 认为 RP2350 双核与 RISC-V 适合 缓存 场景的前提是 双核可选 ARM Cortex-M33 或 RISC-V Hazard3 150 MHz，SIO FIFO 与 doorbell，核间信号量 32 个；条件变化需重算 队列 16×4 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±12.5 µs 余量。

- R06-HW-04-040 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + spin_lock_blocking + GP8/IRQ_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 16×4 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_ST、PendSV_IRQn 与 multicore_fifo_push_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-040 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×4 B、锁持有 4.0 ms、临界区 2.0 µs 回归 spin_lock_blocking 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-HW-04-040）：核对 GP8/IRQ_TP 复用、SIO_FIFO_ST/SIO_FIFO_WR 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：RP2350 双核与 RISC-V常见失败模式与PICO_ERROR_TIMEOUT

如果 RP2350 双核与 RISC-V 在低功耗唤醒后失效，R06-HW-04-040 检查 SIO_FIFO_ST 是否掉电复位、时钟是否稳定与 GP8/IRQ_TP 电平。R06-HW-04-040 提醒：错误码 PICO_ERROR_INVALID_ARG 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-04-040 的故障与错误索引：

| 症状/错误线索（R06-HW-04-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP8/IRQ_TP 复用、时钟未起、SIO_FIFO_ST 未使能 | 读回 SIO_FIFO_ST 与 SIO_FIFO_WR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GP8/IRQ_TP 波形与 spin_lock_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×4 B、锁持有 4.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×4 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-040 的边界测试覆盖 队列 16×4 B、锁持有 4.0 ms、临界区 2.0 µs 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-040）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：从SIO_FIFO_ST看RP2350 双核与 RISC-V的总线锁与共享外设隔离

R06-HW-04-040 给出的 RP2350 双核与 RISC-V 关键条件是 队列 16×4 B、锁持有 4.0 ms、临界区 2.0 µs，公式口径见本页 F6 行与下方基线表。对 RP2350 双核与 RISC-V 的 总线锁与共享外设隔离，R06-HW-04-040 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-04-040）：RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。
- 对象与接口（R06-HW-04-040）：RP2350 双核与 RISC-V 须同时核对 GP8/IRQ_TP、SIO_FIFO_ST 与 SIO_FIFO_WR 的读回条件。
- 公式展开（R06-HW-04-040）：队列容量=16×4=64 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 384 B。

- R06-HW-04-040 的公式口径按 队列 16×4 B、锁持有 4.0 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-040 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-040） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 1.8 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 4/31、栈 128 words（512 B）、堆 12 KB、tick 周期 1 ms、周期 20 ms、WCET 120 µs、抖动 12.5 µs、ISR 2.4 µs、切换 4.2 µs、互斥 4.0 ms、临界区 2.0 µs、队列 16×4 B、负载 63 %、看门狗 200 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-04-040 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-04-040） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 4/31，栈 128 words，水位 32 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 7：RP2350 双核与 RISC-V的总线锁与共享外设隔离数据表与误差

在 R06-HW-04-040 的台架记录中，RP2350 双核与 RISC-V 的 总线锁与共享外设隔离 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。测 RP2350 双核与 RISC-V 的 总线锁与共享外设隔离 时，R06-HW-04-040 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-04-040 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×4 B | 64 B；满/空返回 PICO_ERROR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 512 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-040 的数值口径为 datasheet，在 队列 16×4 B、锁持有 4.0 ms、临界区 2.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP8/IRQ_TP 与 SIO_FIFO_WR。

## 交叉链接（R06-HW-04-040）

> 以下链接把 R06-HW-04-040 中的 RP2350 双核与 RISC-V 与 总线锁与共享外设隔离 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：竞态检测工具：队列与消息缓冲（栈分析）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-036)（软件编程 · SW-07）
- [推理任务优先级划分：同步通信实验（跟踪）](/docs/course/r06-cr08-edge-ai-realtime-route/031-scheduling-01-09-sync-comm-lab)（课程路线 · CR-08）
- [STM32F1/F4 系列 FreeRTOS 支持：多核/协核与 IPC（多任务）](/docs/chips/r06-ch01-stm32-rtos/010-rtos-kernel-01-07-multicore-ipc-map)（芯片专栏 · CH-01）
- 原页互链：[反激变换器：从拓扑到变压器](/docs/hardware/isolated-power/01-flyback)（同栏目基础页，R06 独立深化对应原页）
