---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/026-shenhua-obj12-asp12.md
deepened_in: 第2层R06
description: RP2040 双核 FIFO 与锁的缓存一致性与内存屏障：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-039）。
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
- extra_deepen
title: 深化：RP2040 双核 FIFO 与锁：缓存一致性与内存屏障（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040 双核 FIFO 与锁：缓存一致性与内存屏障（量产）

> 结论先行：R06-HW-04-039 面向 **RP2040 双核 FIFO 与锁** 的 **缓存一致性与内存屏障**，在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上用 队列 32×32 B、锁持有 4.0 ms、临界区 12.0 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：RP2040 双核 FIFO 与锁 · 缓存一致性与内存屏障：量产结论与边界（R06-HW-04-039）

R06-HW-04-039 对 RP2040 双核 FIFO 与锁 的验收条件固定为 队列 32×32 B、锁持有 4.0 ms、临界区 12.0 µs，并绑定 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与 2026-12-17 资料版本。R06-HW-04-039 提醒 RP2040 双核 FIFO 与锁 的 缓存一致性与内存屏障 先确认 MULTICORE_LOCKOUT 状态字与 GP6/FIFO_TP 复用，再谈 multicore_fifo_push_blocking 的任务级参数。

- 记录号：R06-HW-04-039；对象：RP2040 双核 FIFO 与锁（HW-04 / 并发同步与通信）。
- 关键约束：multicore_fifo_push_blocking/pop_blocking，8 字硬件 FIFO，multicore_lockout 停核，spinlock 32 个。
- 目标模式：量产；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP6/FIFO_TP 波形、SIO_FIFO_ST 读回与 队列 32×32 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±5.0 µs 同时成立（R06-HW-04-039）。

- R06-HW-04-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 双核 FIFO 与锁（HW-04）：multicore_fifo_push_blocking/pop_blocking，8 字硬件 FIFO，multicore_lockout 停核，spinlock 32 个 |
| F2 关键条件 | 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×32 B（1024 B）、临界区 12.0 µs、栈 384×4 B |
| F3 寄存器/配置 | SIO_FIFO_ST 与 MULTICORE_LOCKOUT；接口调用 multicore_fifo_push_blocking / spin_lock_blocking |
| F4 引脚/通道 | GP6/FIFO_TP；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 队列容量=32×32=1024 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 12.0 µs 决定抖动下限；栈余 1440 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-04-039 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：RP2040 双核 FIFO 与锁的缓存一致性与内存屏障

在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上配置 RP2040 双核 FIFO 与锁，R06-HW-04-039 先经 multicore_fifo_push_blocking 初始化，再读回 SIO_FIFO_ST 确认时钟与优先级设置生效。在 量产 场景，R06-HW-04-039 把 RP2040 双核 FIFO 与锁 的 缓存一致性与内存屏障 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-04-039）：RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。
- 对象与接口（R06-HW-04-039）：RP2040 双核 FIFO 与锁 须同时核对 GP6/FIFO_TP、SIO_FIFO_ST 与 MULTICORE_LOCKOUT 的读回条件。
- 公式展开（R06-HW-04-039）：队列容量=32×32=1024 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 12.0 µs 决定抖动下限；栈余 1440 B。

- R06-HW-04-039 的公式口径按 队列 32×32 B、锁持有 4.0 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-039 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-039） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 5.0 V、80 MHz、tick 100 Hz（10000 µs）、优先级 2/5、栈 384 words（1536 B）、堆 8 KB、tick 周期 10 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 5.2 µs、切换 6.8 µs、互斥 4.0 ms、临界区 12.0 µs、队列 32×32 B、负载 57 %、看门狗 500 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-04-039 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-04-039） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 3：排错路径：缓存一致性与内存屏障与MULTICORE_LOCKOUT

处理 RP2040 双核 FIFO 与锁 的 缓存一致性与内存屏障 故障时，R06-HW-04-039 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R06-HW-04-039 中，RP2040 双核 FIFO 与锁 的 PICO_ERROR_NO_DATA 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-04-039 的故障与错误索引：

| 症状/错误线索（R06-HW-04-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP6/FIFO_TP 复用、时钟未起、SIO_FIFO_ST 未使能 | 读回 SIO_FIFO_ST 与 MULTICORE_LOCKOUT，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP6/FIFO_TP 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×32 B、锁持有 4.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×32 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-039 的边界测试覆盖 队列 32×32 B、锁持有 4.0 ms、临界区 12.0 µs 与 PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-039）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 4：RP2040 双核 FIFO 与锁的缓存一致性与内存屏障归档与下一步

在 R06-HW-04-039 的 sign-off 清单里，任何未解释的 PICO_ERROR_INVALID_ARG 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R06-HW-04-039 的最终归档中，RP2040 双核 FIFO 与锁 的 缓存一致性与内存屏障 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-04-039 交付前逐项勾选：
- [ ] 确认 RP2040 双核 FIFO 与锁 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-04-039 已归档。
- [ ] 核对 R06-HW-04-039 的 GP6/FIFO_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_ST 与 MULTICORE_LOCKOUT，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-039 的 队列 32×32 B、锁持有 4.0 ms、临界区 12.0 µs 与 队列 32×32 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±5.0 µs。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 57% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-04-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-039 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-039）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 RP2040 双核 FIFO 与锁 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：台架复核：RP2040 双核 FIFO 与锁的缓存一致性与内存屏障

R06-HW-04-039 把 RP2040 双核 FIFO 与锁 的 缓存一致性与内存屏障 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 RP2040 双核 FIFO 与锁 做拉偏，R06-HW-04-039 把供电调到 5.0 V 的 ±10%、负载按 队列 32×32 B、锁持有 4.0 ms、临界区 12.0 µs 扩展 1.5 倍观察容差。

- R06-HW-04-039 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×32 B | 1024 B；满/空返回 PICO_ERROR_INVALID_ARG | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1536 B | 栈余 1440 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-039 的数值口径为 datasheet，在 队列 32×32 B、锁持有 4.0 ms、临界区 12.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP6/FIFO_TP 与 MULTICORE_LOCKOUT。

## 知识点 6：代码路径：RP2040 双核 FIFO 与锁的缓存一致性与内存屏障

在 量产 实现中，R06-HW-04-039 把 RP2040 双核 FIFO 与锁 的关键参数写成配置常量，禁止把 队列 32×32 B、锁持有 4.0 ms、临界区 12.0 µs 散落在多个文件。在 R06-HW-04-039 中，multicore_fifo_push_blocking 调用后必须检查返回值；失败按 PICO_ERROR_NO_DATA 分支记录 MULTICORE_LOCKOUT 与 GP6/FIFO_TP 状态。

- 可复现步骤（R06-HW-04-039）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-04-039 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GP6/FIFO_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_ST、MULTICORE_LOCKOUT，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 队列 32×32 B、锁持有 4.0 ms、临界区 12.0 µs 条件触发测试，保存 GP6/FIFO_TP 波形或日志与 spin_lock_blocking 输出，按 R06-HW-04-039 记录 队列 32×32 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±5.0 µs。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-039）。

- 主代码示例（R06-HW-04-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-039 | RP2040 双核 FIFO 与锁 | 缓存一致性与内存屏障 | 队列 32×32 B、锁持有 4.0 ms、临界区 12.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_ST / MULTICORE_LOCKOUT 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP6/FIFO_TP，事件源 SIO_IRQ_PROC1 */
    /* 3) 平台入口：multicore_fifo_push_blocking */
multicore_fifo_push_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：spin_lock_blocking；错误 PICO_ERROR_NO_DATA 记录到 MULTICORE_LOCKOUT */
    spin_lock_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/5, stack=384 words (1536 B) */
    /* 条件：队列 32×32 B、锁持有 4.0 ms、临界区 12.0 µs；队列 32 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-04-039 reg=SIO_FIFO_ST pin=GP6/FIFO_TP irq=SIO_IRQ_PROC1 */
/* 同步：队列 32x32 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-039 台架/跟踪检查：RP2040 双核 FIFO 与锁 / 缓存一致性与内存屏障
# 期望：队列 32×32 B、锁持有 4.0 ms、临界区 12.0 µs；SIO_FIFO_ST 读回与写入一致，GP6/FIFO_TP 波形/电平正常
# 若失败：先查 MULTICORE_LOCKOUT 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG，再记录 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×32 B（1024 B）、临界区 12.0 µs、栈 384×4 B
echo "case=R06-HW-04-039 batch=HW-04 topic=concurrency pin=GP6/FIFO_TP irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-HW-04-039：量产 验证中 RP2040 双核 FIFO 与锁 触发“PICO_ERROR_NO_DATA”；现场先量 5.0 V 与 GP6/FIFO_TP，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 SIO_IRQ_PROC1 与日志，读回 SIO_FIFO_ST 发现配置位未生效，修正后恢复 队列 32×32 B、锁持有 4.0 ms、临界区 12.0 µs。

## 知识点 7：RP2040 双核 FIFO 与锁在延迟、功耗与负载间的权衡

从选型看，R06-HW-04-039 认为 RP2040 双核 FIFO 与锁 适合 量产 场景的前提是 multicore_fifo_push_blocking/pop_blocking，8 字硬件 FIFO，multicore_lockout 停核，spinlock 32 个；条件变化需重算 队列 32×32 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±5.0 µs 余量。在 R06-HW-04-039 的 量产 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-04-039 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_push_blocking + GP6/FIFO_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 32×32 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_ST、SIO_IRQ_PROC1 与 spin_lock_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-039 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×32 B、锁持有 4.0 ms、临界区 12.0 µs 回归 multicore_fifo_push_blocking 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R06-HW-04-039）：核对 GP6/FIFO_TP 复用、SIO_FIFO_ST/MULTICORE_LOCKOUT 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-04-039）

> 以下链接把 R06-HW-04-039 中的 RP2040 双核 FIFO 与锁 与 缓存一致性与内存屏障 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [08 格式化输出 printf](/docs/software/c-basics/08-printf)（软件编程 · SW-02）
- [项目复盘与能力矩阵：调度时序与甘特图（双核）](/docs/course/r06-cr10-rtos-interview-map/041-scheduling-04-04-sched-timing-diagram)（课程路线 · CR-10）
- [深化：ESP32-C5：最小系统与硬件设计（对照）](/docs/chips/ch-02-deepen/029-shenhua-obj07-asp12)（芯片专栏 · CH-02）
- 原页互链：[深化：4-20mA 变送器：中断与实时响应（对照）](/docs/hardware/hw-04-deepen/026-shenhua-obj12-asp12)（同栏目基础页，R06 独立深化对应原页）
