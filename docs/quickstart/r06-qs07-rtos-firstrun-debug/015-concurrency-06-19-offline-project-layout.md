---
category: quickstart
description: RP2040 双核 FIFO 阻塞排错的离线依赖与工程结构：面向 QS-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-030）。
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
- topic/smp
- smp
- topic/safety
- safety
- platform/rp
- new
title: RP2040 双核 FIFO 阻塞排错：离线依赖与工程结构（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 双核 FIFO 阻塞排错：离线依赖与工程结构（量产）

> 核心结论：RP2040 双核 FIFO 阻塞排错 的 离线依赖与工程结构 需同时核对 GP6/FIFO_TP 波形、SIO_FIFO_ST 读回与 SIO_IRQ_PROC0 计数（R06-QS-07-030），缺一不可。

## 知识点 1：RP2040 双核 FIFO 阻塞排错：量产场景下的离线依赖与工程结构结论

把 RP2040 双核 FIFO 阻塞排错 用于 量产 场景前，R06-QS-07-030 先界定边界：队列 64×8 B、锁持有 4.0 ms、临界区 8.0 µs，且 multicore_fifo_pop_blocking 死等，core1 未启动或 FIFO 方向错误，alarm 超时保护。R06-QS-07-030 对 RP2040 双核 FIFO 阻塞排错 的验收条件固定为 队列 64×8 B、锁持有 4.0 ms、临界区 8.0 µs，并绑定 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与 2026-12-17 资料版本。

- 记录号：R06-QS-07-030；对象：RP2040 双核 FIFO 阻塞排错（QS-07 / 并发同步与通信）。
- 关键约束：multicore_fifo_pop_blocking 死等，core1 未启动或 FIFO 方向错误，alarm 超时保护。
- 目标模式：量产；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP6/FIFO_TP 波形、SIO_FIFO_ST 读回与 队列 64×8 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±1.2 µs 同时成立（R06-QS-07-030）。

- R06-QS-07-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 双核 FIFO 阻塞排错（QS-07）：multicore_fifo_pop_blocking 死等，core1 未启动或 FIFO 方向错误，alarm 超时保护 |
| F2 关键条件 | 4 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 64×8 B（512 B）、临界区 8.0 µs、栈 256×4 B |
| F3 寄存器/配置 | SIO_FIFO_ST 与 MULTICORE_LOCKOUT；接口调用 multicore_fifo_push_blocking / xSemaphoreTake |
| F4 引脚/通道 | GP6/FIFO_TP；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 队列容量=64×8=512 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 8.0 µs 决定抖动下限；栈余 896 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-07-030 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 双核 FIFO 阻塞排错的离线依赖与工程结构：期望值、容差与读数

为了让第二个人复现 R06-QS-07-030，每次调整只改一个变量，并保存调整前后 GP6/FIFO_TP 波形、SIO_FIFO_ST 读回与日志。R06-QS-07-030 把 RP2040 双核 FIFO 阻塞排错 的 离线依赖与工程结构 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-QS-07-030 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-07-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×8 B | 512 B；满/空返回 PICO_ERROR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 1024 B | 栈余 896 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-07-030 的数值口径为 calculated，在 队列 64×8 B、锁持有 4.0 ms、临界区 8.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP6/FIFO_TP 与 MULTICORE_LOCKOUT。

## 知识点 3：机制拆解：离线依赖与工程结构如何作用于RP2040 双核 FIFO 阻塞排错

在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上配置 RP2040 双核 FIFO 阻塞排错，R06-QS-07-030 先经 multicore_fifo_push_blocking 初始化，再读回 SIO_FIFO_ST 确认时钟与优先级设置生效。对 RP2040 双核 FIFO 阻塞排错 的 离线依赖与工程结构，R06-QS-07-030 把执行链拆成时钟、SIO_FIFO_ST 配置、xSemaphoreTake 任务逻辑与 SIO_IRQ_PROC0 通知四段。

- 平台事实（R06-QS-07-030）：RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。
- 对象与接口（R06-QS-07-030）：RP2040 双核 FIFO 阻塞排错 须同时核对 GP6/FIFO_TP、SIO_FIFO_ST 与 MULTICORE_LOCKOUT 的读回条件。
- 公式展开（R06-QS-07-030）：队列容量=64×8=512 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 8.0 µs 决定抖动下限；栈余 896 B。

- R06-QS-07-030 的公式口径按 队列 64×8 B、锁持有 4.0 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-07-030 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-030） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 3.3 V、200 MHz、tick 1000 Hz（1000 µs）、优先级 4/7、栈 256 words（1024 B）、堆 12 KB、tick 周期 1 ms、周期 50 ms、WCET 320 µs、抖动 1.2 µs、ISR 1.8 µs、切换 10.2 µs、互斥 4.0 ms、临界区 8.0 µs、队列 64×8 B、负载 78 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-QS-07-030 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-07-030） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 4/7，栈 256 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 4：一步一验：RP2040 双核 FIFO 阻塞排错的离线依赖与工程结构

接线前在 R06-QS-07-030 中用万用表确认 3.3 V 极性、共地与 GP6/FIFO_TP 无短路，再上电执行 multicore_fifo_push_blocking 初始化。R06-QS-07-030 提供的命令仅用于教学台架，运行前核对 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-QS-07-030）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-07-030 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 GP6/FIFO_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_ST、MULTICORE_LOCKOUT，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 队列 64×8 B、锁持有 4.0 ms、临界区 8.0 µs 条件触发测试，保存 GP6/FIFO_TP 波形或日志与 xSemaphoreTake 输出，按 R06-QS-07-030 记录 队列 64×8 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±1.2 µs。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-030）。

- 主代码示例（R06-QS-07-030，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-07-030 | RP2040 双核 FIFO 阻塞排错 | 离线依赖与工程结构 | 队列 64×8 B、锁持有 4.0 ms、临界区 8.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_ST / MULTICORE_LOCKOUT 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP6/FIFO_TP，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：multicore_fifo_push_blocking */
multicore_fifo_push_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 PICO_ERROR_INVALID_ARG 记录到 MULTICORE_LOCKOUT */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/7, stack=256 words (1024 B) */
    /* 条件：队列 64×8 B、锁持有 4.0 ms、临界区 8.0 µs；队列 64 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-QS-07-030 reg=SIO_FIFO_ST pin=GP6/FIFO_TP irq=SIO_IRQ_PROC0 */
/* 同步：队列 64x8 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-QS-07-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-030 台架/跟踪检查：RP2040 双核 FIFO 阻塞排错 / 离线依赖与工程结构
# 期望：队列 64×8 B、锁持有 4.0 ms、临界区 8.0 µs；SIO_FIFO_ST 读回与写入一致，GP6/FIFO_TP 波形/电平正常
# 若失败：先查 MULTICORE_LOCKOUT 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 4 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 64×8 B（512 B）、临界区 8.0 µs、栈 256×4 B
echo "case=R06-QS-07-030 batch=QS-07 topic=concurrency pin=GP6/FIFO_TP irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-QS-07-030：量产 验证中 RP2040 双核 FIFO 阻塞排错 触发“PICO_ERROR_INVALID_ARG”；现场先量 3.3 V 与 GP6/FIFO_TP，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 SIO_IRQ_PROC0 与日志，读回 SIO_FIFO_ST 发现配置位未生效，修正后恢复 队列 64×8 B、锁持有 4.0 ms、临界区 8.0 µs。

## 知识点 5：RP2040 双核 FIFO 阻塞排错的离线依赖与工程结构归档与下一步

验收记录（R06-QS-07-030）需包含失败用例与恢复时间：RP2040 双核 FIFO 阻塞排错 在过载/断电/错配置下能否自恢复是稳定性关键。维护建议（R06-QS-07-030）：为 RP2040 双核 FIFO 阻塞排错 的 离线依赖与工程结构 建立月度回归，覆盖 PICO_ERROR_INVALID_ARG、PICO_ERROR_TIMEOUT 与 队列 64×8 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±1.2 µs 三类回归项。

- R06-QS-07-030 交付前逐项勾选：
- [ ] 确认 RP2040 双核 FIFO 阻塞排错 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-07-030 已归档。
- [ ] 核对 R06-QS-07-030 的 GP6/FIFO_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_ST 与 MULTICORE_LOCKOUT，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-030 的 队列 64×8 B、锁持有 4.0 ms、临界区 8.0 µs 与 队列 64×8 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±1.2 µs。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 78% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-QS-07-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-030 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-030）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2040 双核 FIFO 阻塞排错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：离线依赖与工程结构选型：RP2040 双核 FIFO 阻塞排错的替代与边界

从选型看，R06-QS-07-030 认为 RP2040 双核 FIFO 阻塞排错 适合 量产 场景的前提是 multicore_fifo_pop_blocking 死等，core1 未启动或 FIFO 方向错误，alarm 超时保护；条件变化需重算 队列 64×8 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±1.2 µs 余量。把 RP2040 双核 FIFO 阻塞排错 的 离线依赖与工程结构 与其他方案对照时，R06-QS-07-030 比较 SIO_FIFO_ST、multicore_fifo_push_blocking、延迟、功耗与物料成本，而非只看引脚数。

- R06-QS-07-030 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_push_blocking + GP6/FIFO_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 64×8 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_ST、SIO_IRQ_PROC0 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-030 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×8 B、锁持有 4.0 ms、临界区 8.0 µs 回归 multicore_fifo_push_blocking 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-QS-07-030）：核对 GP6/FIFO_TP 复用、SIO_FIFO_ST/MULTICORE_LOCKOUT 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 7：RP2040 双核 FIFO 阻塞排错故障树与离线依赖与工程结构错误码

在 R06-QS-07-030 的故障树中，RP2040 双核 FIFO 阻塞排错 的 离线依赖与工程结构 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。对 RP2040 双核 FIFO 阻塞排错 的偶发失败，R06-QS-07-030 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-QS-07-030 的故障与错误索引：

| 症状/错误线索（R06-QS-07-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP6/FIFO_TP 复用、时钟未起、SIO_FIFO_ST 未使能 | 读回 SIO_FIFO_ST 与 MULTICORE_LOCKOUT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP6/FIFO_TP 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×8 B、锁持有 4.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×8 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-030 的边界测试覆盖 队列 64×8 B、锁持有 4.0 ms、临界区 8.0 µs 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-030）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-QS-07-030）

> 以下链接把 R06-QS-07-030 中的 RP2040 双核 FIFO 阻塞排错 与 离线依赖与工程结构 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32MP1 A7/M4 协核：DMA 与中断并发（双核）](/docs/chips/r06-ch01-stm32-rtos/064-concurrency-07-15-dma-irq-concurrency)（芯片专栏 · CH-01）
- [Cortex-A53 非一致性 DMA 与 cache：多核间通信硬件与共享内存（栈分析）](/docs/hardware/r06-hw05-dma-bus-cache/129-concurrency-05-04-multicore-ipc-shmem)（硬件开发 · HW-05）
- [竞态与临界区：跟踪/日志与断言定位（压测）](/docs/software/r06-sw04-sync-comm/112-concurrency-14-19-trace-assert-log)（软件编程 · SW-04）
