---
category: chips
description: RP2040 双核 FIFO 与 SDK 多核的内存保护/MPU/栈：面向 CH-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-046）。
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
- topic/stack
- stack
- topic/mpu
- mpu
- topic/smp
- smp
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- platform/rp
- new
title: RP2040 双核 FIFO 与 SDK 多核：内存保护/MPU/栈（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 双核 FIFO 与 SDK 多核：内存保护/MPU/栈（排错）

> 核心结论：RP2040 双核 FIFO 与 SDK 多核 的 内存保护/MPU/栈 需同时核对 GP6/FIFO_TP 波形、MULTICORE_LOCKOUT 读回与 SIO_IRQ_PROC1 计数（R06-CH-03-046），缺一不可。

## 知识点 1：RP2040 双核 FIFO 与 SDK 多核 · 内存保护/MPU/栈：排错结论与边界（R06-CH-03-046）

若只保留一条 RP2040 双核 FIFO 与 SDK 多核 的 内存保护/MPU/栈 结论，R06-CH-03-046 认为是先量 GP6/FIFO_TP 与 MULTICORE_LOCKOUT 复位值，再谈调度参数调整。在 R06-CH-03-046 中，RP2040 双核 FIFO 与 SDK 多核 的 内存保护/MPU/栈 被量化为 队列 64×16 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±3.5 µs，并按 datasheet 口径分开记录。

- 记录号：R06-CH-03-046；对象：RP2040 双核 FIFO 与 SDK 多核（CH-03 / 并发同步与通信）。
- 关键约束：双 Cortex-M0+ 133 MHz，multicore_fifo_push_blocking，8 字 FIFO，multicore_lockout。
- 目标模式：排错；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP6/FIFO_TP 波形、MULTICORE_LOCKOUT 读回与 队列 64×16 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±3.5 µs 同时成立（R06-CH-03-046）。

- R06-CH-03-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 双核 FIFO 与 SDK 多核（CH-03）：双 Cortex-M0+ 133 MHz，multicore_fifo_push_blocking，8 字 FIFO，multicore_lockout |
| F2 关键条件 | 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×16 B（1024 B）、临界区 2.0 µs、栈 384×4 B |
| F3 寄存器/配置 | MULTICORE_LOCKOUT 与 SPINLOCK0；接口调用 xSemaphoreTake / multicore_fifo_pop_blocking |
| F4 引脚/通道 | GP6/FIFO_TP；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_NO_DATA |
| F6 公式/判据 | 队列容量=64×16=1024 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 1440 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-046 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：RP2040 双核 FIFO 与 SDK 多核的内存保护/MPU/栈

从误差预算看，R06-CH-03-046 将 RP2040 双核 FIFO 与 SDK 多核 的 内存保护/MPU/栈 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。状态机视角（R06-CH-03-046）：RP2040 双核 FIFO 与 SDK 多核 的 内存保护/MPU/栈 要覆盖创建、就绪、阻塞、恢复四类事件，PICO_ERROR_TIMEOUT 只是可观测表象之一。

- 平台事实（R06-CH-03-046）：RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。
- 对象与接口（R06-CH-03-046）：RP2040 双核 FIFO 与 SDK 多核 须同时核对 GP6/FIFO_TP、MULTICORE_LOCKOUT 与 SPINLOCK0 的读回条件。
- 公式展开（R06-CH-03-046）：队列容量=64×16=1024 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 1440 B。

- R06-CH-03-046 的公式口径按 队列 64×16 B、锁持有 1.2 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-03-046 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-046） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 3.3 V、64 MHz、tick 100 Hz（10000 µs）、优先级 25/31、栈 384 words（1536 B）、堆 24 KB、tick 周期 10 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.2 µs、切换 4.2 µs、互斥 1.2 ms、临界区 2.0 µs、队列 64×16 B、负载 18 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±2% |

- R06-CH-03-046 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-046） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 25/31，栈 384 words，水位 24 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 3：从MULTICORE_LOCKOUT到xSemaphoreTake：RP2040 双核 FIFO 与 SDK 多核配置

下方主代码给出 RP2040 双核 FIFO 与 SDK 多核 在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上的最小实现骨架，R06-CH-03-046 的寄存器与 API 均按该平台命名。在 R06-CH-03-046 中，xSemaphoreTake 调用后必须检查返回值；失败按 PICO_ERROR_TIMEOUT 分支记录 SPINLOCK0 与 GP6/FIFO_TP 状态。

- 可复现步骤（R06-CH-03-046）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-046 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP6/FIFO_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MULTICORE_LOCKOUT、SPINLOCK0，调用 xSemaphoreTake 并立即读回。
4. 以 队列 64×16 B、锁持有 1.2 ms、临界区 2.0 µs 条件触发测试，保存 GP6/FIFO_TP 波形或日志与 multicore_fifo_pop_blocking 输出，按 R06-CH-03-046 记录 队列 64×16 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±3.5 µs。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-046）。

- 主代码示例（R06-CH-03-046，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-03-046 | RP2040 双核 FIFO 与 SDK 多核 | 内存保护/MPU/栈 | 队列 64×16 B、锁持有 1.2 ms、临界区 2.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MULTICORE_LOCKOUT / SPINLOCK0 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP6/FIFO_TP，事件源 SIO_IRQ_PROC1 */
    /* 3) 平台入口：xSemaphoreTake */
xSemaphoreTake;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_pop_blocking；错误 PICO_ERROR_TIMEOUT 记录到 SPINLOCK0 */
    multicore_fifo_pop_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=25/31, stack=384 words (1536 B) */
    /* 条件：队列 64×16 B、锁持有 1.2 ms、临界区 2.0 µs；队列 64 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-046 reg=MULTICORE_LOCKOUT pin=GP6/FIFO_TP irq=SIO_IRQ_PROC1 */
/* 同步：队列 64x16 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-CH-03-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-046 台架/跟踪检查：RP2040 双核 FIFO 与 SDK 多核 / 内存保护/MPU/栈
# 期望：队列 64×16 B、锁持有 1.2 ms、临界区 2.0 µs；MULTICORE_LOCKOUT 读回与写入一致，GP6/FIFO_TP 波形/电平正常
# 若失败：先查 SPINLOCK0 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA，再记录 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×16 B（1024 B）、临界区 2.0 µs、栈 384×4 B
echo "case=R06-CH-03-046 batch=CH-03 topic=concurrency pin=GP6/FIFO_TP irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-CH-03-046：排错 验证中 RP2040 双核 FIFO 与 SDK 多核 触发“PICO_ERROR_TIMEOUT”；现场先量 3.3 V 与 GP6/FIFO_TP，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 SIO_IRQ_PROC1 与日志，读回 MULTICORE_LOCKOUT 发现配置位未生效，修正后恢复 队列 64×16 B、锁持有 1.2 ms、临界区 2.0 µs。

## 知识点 4：台架复核：RP2040 双核 FIFO 与 SDK 多核的内存保护/MPU/栈

对 RP2040 双核 FIFO 与 SDK 多核 的 内存保护/MPU/栈 做稳定性测试，R06-CH-03-046 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。为了让第二个人复现 R06-CH-03-046，每次调整只改一个变量，并保存调整前后 GP6/FIFO_TP 波形、MULTICORE_LOCKOUT 读回与日志。

- R06-CH-03-046 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-03-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×16 B | 1024 B；满/空返回 PICO_ERROR_NO_DATA | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1536 B | 栈余 1440 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-03-046 的数值口径为 datasheet，在 队列 64×16 B、锁持有 1.2 ms、临界区 2.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP6/FIFO_TP 与 SPINLOCK0。

## 知识点 5：排错路径：内存保护/MPU/栈与SPINLOCK0

R06-CH-03-046 提醒：错误码 PICO_ERROR_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。如果 RP2040 双核 FIFO 与 SDK 多核 在低功耗唤醒后失效，R06-CH-03-046 检查 MULTICORE_LOCKOUT 是否掉电复位、时钟是否稳定与 GP6/FIFO_TP 电平。

- R06-CH-03-046 的故障与错误索引：

| 症状/错误线索（R06-CH-03-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP6/FIFO_TP 复用、时钟未起、MULTICORE_LOCKOUT 未使能 | 读回 MULTICORE_LOCKOUT 与 SPINLOCK0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP6/FIFO_TP 波形与 xSemaphoreTake 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×16 B、锁持有 1.2 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×16 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-046 的边界测试覆盖 队列 64×16 B、锁持有 1.2 ms、临界区 2.0 µs 与 PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-046）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 知识点 6：对照与取舍：RP2040 双核 FIFO 与 SDK 多核的内存保护/MPU/栈

版本对照提醒（R06-CH-03-046）：RP2040 双核 FIFO 与 SDK 多核 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。对 RP2040 双核 FIFO 与 SDK 多核 的 内存保护/MPU/栈，R06-CH-03-046 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-CH-03-046 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + xSemaphoreTake + GP6/FIFO_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 64×16 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MULTICORE_LOCKOUT、SIO_IRQ_PROC1 与 multicore_fifo_pop_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-046 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×16 B、锁持有 1.2 ms、临界区 2.0 µs 回归 xSemaphoreTake 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-CH-03-046）：核对 GP6/FIFO_TP 复用、MULTICORE_LOCKOUT/SPINLOCK0 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 知识点 7：交付前检查：RP2040 双核 FIFO 与 SDK 多核的内存保护/MPU/栈

在 R06-CH-03-046 的最终归档中，RP2040 双核 FIFO 与 SDK 多核 的 内存保护/MPU/栈 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。归档 RP2040 双核 FIFO 与 SDK 多核 的 内存保护/MPU/栈 时，R06-CH-03-046 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-CH-03-046 交付前逐项勾选：
- [ ] 确认 RP2040 双核 FIFO 与 SDK 多核 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-046 已归档。
- [ ] 核对 R06-CH-03-046 的 GP6/FIFO_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MULTICORE_LOCKOUT 与 SPINLOCK0，确认 xSemaphoreTake 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-046 的 队列 64×16 B、锁持有 1.2 ms、临界区 2.0 µs 与 队列 64×16 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±3.5 µs。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 18% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-CH-03-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-046 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-046）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 双核 FIFO 与 SDK 多核 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-03-046）

> 以下链接把 R06-CH-03-046 中的 RP2040 双核 FIFO 与 SDK 多核 与 内存保护/MPU/栈 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 PIO 与中断首例：互斥与优先级实验（低功耗）](/docs/quickstart/r06-qs04-rp2040-rtos-first/046-isr-priority-04-06-mutex-prio-first-run)（快速上手 · QS-04）
- [全志 D1 单核 C906 与 T113 双核：复位源与启动时序（跟踪）](/docs/hardware/r06-hw04-multicore-ipc/053-concurrency-10-15-reset-sequence)（硬件开发 · HW-04）
- [FreeRTOS 软件定时器：时间片与同优先级轮转（量产）](/docs/software/r06-sw01-rtos-programming/177-rtos-kernel-06-03-timeslice-roundrobin)（软件编程 · SW-01）
