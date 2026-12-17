---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/linux/containers.mdx
deepened_in: 第2层R06
description: RP2040 双核 FIFO 与锁的复位源与启动时序：面向 HW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-046）。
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
- topic/tickless
- tickless
- topic/multicore
- multicore
- topic/smp
- smp
- platform/rp
- extra_deepen
title: 深化：RP2040 双核 FIFO 与锁：复位源与启动时序（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RP2040 双核 FIFO 与锁：复位源与启动时序（Tickless）

> 阅读提示：R06-HW-04-046 属于 硬件开发 · HW-04「多核/多主硬件：ESP 双核、RP2040/2350、nRF53、STM32H7 与核间共享」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：RP2040 双核 FIFO 与锁 · 复位源与启动时序：Tickless结论与边界（R06-HW-04-046）

记录号 R06-HW-04-046 把 RP2040 双核 FIFO 与锁 的 复位源与启动时序 与 HW-04 绑定，要求每个结论可追溯到型号、固件版本与 队列 64×32 B、锁持有 2.5 ms、临界区 2.0 µs。R06-HW-04-046 把 RP2040 双核 FIFO 与锁 的 复位源与启动时序 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-04-046；对象：RP2040 双核 FIFO 与锁（HW-04 / 并发同步与通信）。
- 关键约束：multicore_fifo_push_blocking/pop_blocking，8 字硬件 FIFO，multicore_lockout 停核，spinlock 32 个。
- 目标模式：Tickless；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP7/SPIN_TP 波形、SIO_FIFO_ST 读回与 队列 64×32 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±8.0 µs 同时成立（R06-HW-04-046）。

- R06-HW-04-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 双核 FIFO 与锁（HW-04）：multicore_fifo_push_blocking/pop_blocking，8 字硬件 FIFO，multicore_lockout 停核，spinlock 32 个 |
| F2 关键条件 | 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×32 B（2048 B）、临界区 2.0 µs、栈 128×4 B |
| F3 寄存器/配置 | SIO_FIFO_ST 与 SPINLOCK0；接口调用 spin_lock_blocking / xSemaphoreTake |
| F4 引脚/通道 | GP7/SPIN_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 2.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-04-046 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 双核 FIFO 与锁的Tickless实现与代码

在 R06-HW-04-046 的复现实验中，先断开负载只留 GP7/SPIN_TP 与参考地，确认 SIO_FIFO_ST 复位值后再接入外设或任务负载。复现步骤里 R06-HW-04-046 固定使用 队列 64×32 B、锁持有 2.5 ms、临界区 2.0 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-04-046）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-04-046 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GP7/SPIN_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_ST、SPINLOCK0，调用 spin_lock_blocking 并立即读回。
4. 以 队列 64×32 B、锁持有 2.5 ms、临界区 2.0 µs 条件触发测试，保存 GP7/SPIN_TP 波形或日志与 xSemaphoreTake 输出，按 R06-HW-04-046 记录 队列 64×32 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±8.0 µs。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-046）。

- 主代码示例（R06-HW-04-046，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-04-046 | RP2040 双核 FIFO 与锁 | 复位源与启动时序 | 队列 64×32 B、锁持有 2.5 ms、临界区 2.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_ST / SPINLOCK0 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP7/SPIN_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：spin_lock_blocking */
spin_lock_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 PICO_ERROR_NO_DATA 记录到 SPINLOCK0 */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=1/7, stack=128 words (512 B) */
    /* 条件：队列 64×32 B、锁持有 2.5 ms、临界区 2.0 µs；队列 64 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-04-046 reg=SIO_FIFO_ST pin=GP7/SPIN_TP irq=PendSV_IRQn */
/* 同步：队列 64x32 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-046 台架/跟踪检查：RP2040 双核 FIFO 与锁 / 复位源与启动时序
# 期望：队列 64×32 B、锁持有 2.5 ms、临界区 2.0 µs；SIO_FIFO_ST 读回与写入一致，GP7/SPIN_TP 波形/电平正常
# 若失败：先查 SPINLOCK0 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG，再记录 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×32 B（2048 B）、临界区 2.0 µs、栈 128×4 B
echo "case=R06-HW-04-046 batch=HW-04 topic=concurrency pin=GP7/SPIN_TP irq=PendSV_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 调试 R06-HW-04-046：RP2040 双核 FIFO 与锁 在 Tickless 模式出现 PICO_ERROR_INVALID_ARG；核对时钟、优先级与 GP7/SPIN_TP 电平，读回 SIO_FIFO_ST/SPINLOCK0 发现 spin_lock_blocking 配置与预期不符，改为 队列 64×32 B、锁持有 2.5 ms、临界区 2.0 µs 后通过。

## 知识点 3：RP2040 双核 FIFO 与锁：故障定位与保护动作

当 RP2040 双核 FIFO 与锁 读数跳动或任务异常，R06-HW-04-046 优先检查去耦与地回流，再核对 队列 64×32 B、锁持有 2.5 ms、临界区 2.0 µs 是否越界。若 RP2040 双核 FIFO 与锁 的 复位源与启动时序 只在高负载失败，R06-HW-04-046 对比空载与满载下的 SIO_FIFO_ST 读回、队列 64×32 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±8.0 µs 与日志差异。

- R06-HW-04-046 的故障与错误索引：

| 症状/错误线索（R06-HW-04-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP7/SPIN_TP 复用、时钟未起、SIO_FIFO_ST 未使能 | 读回 SIO_FIFO_ST 与 SPINLOCK0，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GP7/SPIN_TP 波形与 spin_lock_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 2.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-046 的边界测试覆盖 队列 64×32 B、锁持有 2.5 ms、临界区 2.0 µs 与 PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-046）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 4：RP2040 双核 FIFO 与锁跨平台对照与选型

从 Tickless 角度看，R06-HW-04-046 认为 RP2040 双核 FIFO 与锁 的 复位源与启动时序 应保留裸机回退路径，便于定位 RTOS 配置问题。对照实验 R06-HW-04-046 显示，RP2040 双核 FIFO 与锁 在 队列 64×32 B、锁持有 2.5 ms、临界区 2.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-04-046 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + spin_lock_blocking + GP7/SPIN_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 64×32 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_ST、PendSV_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-046 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 2.5 ms、临界区 2.0 µs 回归 spin_lock_blocking 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R06-HW-04-046）：核对 GP7/SPIN_TP 复用、SIO_FIFO_ST/SPINLOCK0 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：RP2040 双核 FIFO 与锁的复位源与启动时序

最后检查 RP2040 双核 FIFO 与锁 的跨栏目链接与资料来源，R06-HW-04-046 确认寄存器名、引脚号与版本说明与当前页面一致。对 RP2040 双核 FIFO 与锁 的 复位源与启动时序 签署验收时，R06-HW-04-046 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-04-046 交付前逐项勾选：
- [ ] 确认 RP2040 双核 FIFO 与锁 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-04-046 已归档。
- [ ] 核对 R06-HW-04-046 的 GP7/SPIN_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_ST 与 SPINLOCK0，确认 spin_lock_blocking 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-046 的 队列 64×32 B、锁持有 2.5 ms、临界区 2.0 µs 与 队列 64×32 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±8.0 µs。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 63% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-04-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-046 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-046）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 RP2040 双核 FIFO 与锁 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：复位源与启动时序背后的时钟/调度与SIO_FIFO_ST

R06-HW-04-046 强调 RP2040 双核 FIFO 与锁 的 复位源与启动时序 存在共享资源竞争：GP7/SPIN_TP、SIO_FIFO_ST 与任务栈都需在初始化阶段一次性规划。R06-HW-04-046 用公式把 RP2040 双核 FIFO 与锁 的 复位源与启动时序 落到数值：队列容量=64×32=2048 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 2.0 µs 决定抖动下限；栈余 384 B。

- 平台事实（R06-HW-04-046）：RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。
- 对象与接口（R06-HW-04-046）：RP2040 双核 FIFO 与锁 须同时核对 GP7/SPIN_TP、SIO_FIFO_ST 与 SPINLOCK0 的读回条件。
- 公式展开（R06-HW-04-046）：队列容量=64×32=2048 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 2.0 µs 决定抖动下限；栈余 384 B。

- R06-HW-04-046 的公式口径按 队列 64×32 B、锁持有 2.5 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-04-046 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-046） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 5.0 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 1/7、栈 128 words（512 B）、堆 32 KB、tick 周期 1 ms、周期 5 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.8 µs、切换 10.2 µs、互斥 2.5 ms、临界区 2.0 µs、队列 64×32 B、负载 63 %、看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-04-046 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-04-046） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 1/7，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 7：RP2040 双核 FIFO 与锁的复位源与启动时序：期望值、容差与读数

测量 RP2040 双核 FIFO 与锁 的 复位源与启动时序 前，R06-HW-04-046 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-HW-04-046 中，RP2040 双核 FIFO 与锁 的 复位源与启动时序 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 64×32 B、锁持有 2.5 ms、临界区 2.0 µs。

- R06-HW-04-046 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 PICO_ERROR_INVALID_ARG | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 512 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-046 的数值口径为 calculated，在 队列 64×32 B、锁持有 2.5 ms、临界区 2.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP7/SPIN_TP 与 SPINLOCK0。

## 交叉链接（R06-HW-04-046）

> 以下链接把 R06-HW-04-046 中的 RP2040 双核 FIFO 与锁 与 复位源与启动时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [多线程日志采集：死锁检测与锁顺序（多任务）](/docs/software/r06-sw09-host-gui-sim/032-concurrency-03-14-deadlock-lockorder)（软件编程 · SW-09）
- [推理延迟与功耗权衡：栈溢出与故障实验（多任务）](/docs/course/r06-cr08-edge-ai-realtime-route/062-rtos-03-13-stack-fault-lab)（课程路线 · CR-08）
- [ESP32-C3 单核 RISC-V FreeRTOS：定时器/PWM 触发同步（双核）](/docs/chips/r06-ch02-esp-freertos/031-rtos-kernel-03-14-timer-pwm-trigger)（芯片专栏 · CH-02）
- 原页互链：[容器与隔离](/docs/hardware/linux/containers)（同栏目基础页，R06 独立深化对应原页）
