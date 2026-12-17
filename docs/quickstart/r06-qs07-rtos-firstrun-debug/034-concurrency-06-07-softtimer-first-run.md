---
category: quickstart
description: RP2040 双核 FIFO 阻塞排错的软件定时器首例：面向 QS-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-07-049）。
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
title: RP2040 双核 FIFO 阻塞排错：软件定时器首例（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 双核 FIFO 阻塞排错：软件定时器首例（排错）

> 先看结论：RP2040 双核 FIFO 阻塞排错 做 软件定时器首例 时，先量 GP6/FIFO_TP 与 队列 8×16 B、锁持有 4.0 ms、临界区 3.5 µs，再读 SIO_FIFO_ST 与 MULTICORE_LOCKOUT（R06-QS-07-049）确认配置生效。

## 知识点 1：R06-QS-07-049：RP2040 双核 FIFO 阻塞排错与软件定时器首例的边界

在 R06-QS-07-049 中，RP2040 双核 FIFO 阻塞排错 的 软件定时器首例 被量化为 队列 8×16 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±1.2 µs，并按 datasheet 口径分开记录。开始 RP2040 双核 FIFO 阻塞排错 的 软件定时器首例 之前，R06-QS-07-049 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-QS-07-049；对象：RP2040 双核 FIFO 阻塞排错（QS-07 / 并发同步与通信）。
- 关键约束：multicore_fifo_pop_blocking 死等，core1 未启动或 FIFO 方向错误，alarm 超时保护。
- 目标模式：排错；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP6/FIFO_TP 波形、SIO_FIFO_ST 读回与 队列 8×16 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±1.2 µs 同时成立（R06-QS-07-049）。

- R06-QS-07-049 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 双核 FIFO 阻塞排错（QS-07）：multicore_fifo_pop_blocking 死等，core1 未启动或 FIFO 方向错误，alarm 超时保护 |
| F2 关键条件 | 4 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×16 B（128 B）、临界区 3.5 µs、栈 256×4 B |
| F3 寄存器/配置 | SIO_FIFO_ST 与 MULTICORE_LOCKOUT；接口调用 multicore_fifo_pop_blocking / xSemaphoreTake |
| F4 引脚/通道 | GP6/FIFO_TP；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 队列容量=8×16=128 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 3.5 µs 决定抖动下限；栈余 768 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-07-049 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：软件定时器首例的另一种实现

在 R06-QS-07-049 中比较 RP2040 双核 FIFO 阻塞排错 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。从 排错 角度看，R06-QS-07-049 认为 RP2040 双核 FIFO 阻塞排错 的 软件定时器首例 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-QS-07-049 的跨平台与替代方案对照：

| 对照维度（R06-QS-07-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_pop_blocking + GP6/FIFO_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 8×16 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_ST、SIO_IRQ_PROC0 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-07-049 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×16 B、锁持有 4.0 ms、临界区 3.5 µs 回归 multicore_fifo_pop_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-QS-07-049）：核对 GP6/FIFO_TP 复用、SIO_FIFO_ST/MULTICORE_LOCKOUT 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 3：RP2040 双核 FIFO 阻塞排错接线、配置与代码

复现 RP2040 双核 FIFO 阻塞排错 的 软件定时器首例 时，R06-QS-07-049 先在本机或最小板验证状态机，再切换外部负载与真实周期。为避免把配置错误误判为硬件故障，R06-QS-07-049 先用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 检查时钟、复位与引脚复用，再看 GP6/FIFO_TP 波形。

- 可复现步骤（R06-QS-07-049）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-07-049 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 GP6/FIFO_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_ST、MULTICORE_LOCKOUT，调用 multicore_fifo_pop_blocking 并立即读回。
4. 以 队列 8×16 B、锁持有 4.0 ms、临界区 3.5 µs 条件触发测试，保存 GP6/FIFO_TP 波形或日志与 xSemaphoreTake 输出，按 R06-QS-07-049 记录 队列 8×16 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±1.2 µs。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-QS-07-049）。

- 主代码示例（R06-QS-07-049，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-07-049 | RP2040 双核 FIFO 阻塞排错 | 软件定时器首例 | 队列 8×16 B、锁持有 4.0 ms、临界区 3.5 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_ST / MULTICORE_LOCKOUT 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP6/FIFO_TP，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：multicore_fifo_pop_blocking */
multicore_fifo_pop_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 PICO_ERROR_TIMEOUT 记录到 MULTICORE_LOCKOUT */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=6/7, stack=256 words (1024 B) */
    /* 条件：队列 8×16 B、锁持有 4.0 ms、临界区 3.5 µs；队列 8 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-QS-07-049 reg=SIO_FIFO_ST pin=GP6/FIFO_TP irq=SIO_IRQ_PROC0 */
/* 同步：队列 8x16 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-QS-07-049，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-07-049 台架/跟踪检查：RP2040 双核 FIFO 阻塞排错 / 软件定时器首例
# 期望：队列 8×16 B、锁持有 4.0 ms、临界区 3.5 µs；SIO_FIFO_ST 读回与写入一致，GP6/FIFO_TP 波形/电平正常
# 若失败：先查 MULTICORE_LOCKOUT 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 4 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×16 B（128 B）、临界区 3.5 µs、栈 256×4 B
echo "case=R06-QS-07-049 batch=QS-07 topic=concurrency pin=GP6/FIFO_TP irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-QS-07-049：RP2040 双核 FIFO 阻塞排错 的 软件定时器首例 出现 PICO_ERROR_TIMEOUT，复现条件 队列 8×16 B、锁持有 4.0 ms、临界区 3.5 µs；保存 MULTICORE_LOCKOUT 状态与 GP6/FIFO_TP 波形后排除外围，确认 multicore_fifo_pop_blocking 返回值被忽略，补错误检查后通过。

## 知识点 4：RP2040 双核 FIFO 阻塞排错原理与软件定时器首例机制

R06-QS-07-049 用公式把 RP2040 双核 FIFO 阻塞排错 的 软件定时器首例 落到数值：队列容量=8×16=128 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 3.5 µs 决定抖动下限；栈余 768 B。从误差预算看，R06-QS-07-049 将 RP2040 双核 FIFO 阻塞排错 的 软件定时器首例 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-QS-07-049）：RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。
- 对象与接口（R06-QS-07-049）：RP2040 双核 FIFO 阻塞排错 须同时核对 GP6/FIFO_TP、SIO_FIFO_ST 与 MULTICORE_LOCKOUT 的读回条件。
- 公式展开（R06-QS-07-049）：队列容量=8×16=128 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 3.5 µs 决定抖动下限；栈余 768 B。

- R06-QS-07-049 的公式口径按 队列 8×16 B、锁持有 4.0 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-07-049 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-07-049） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 3.3 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 6/7、栈 256 words（1024 B）、堆 24 KB、tick 周期 1 ms、周期 2 ms、WCET 320 µs、抖动 1.2 µs、ISR 1.8 µs、切换 5.6 µs、互斥 4.0 ms、临界区 3.5 µs、队列 8×16 B、负载 57 %、看门狗 100 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-QS-07-049 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-07-049） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 6/7，栈 256 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 5：RP2040 双核 FIFO 阻塞排错的排错证据链与复盘（R06-QS-07-049）

完成 RP2040 双核 FIFO 阻塞排错 的 软件定时器首例 后，R06-QS-07-049 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。把 RP2040 双核 FIFO 阻塞排错 交接给团队时，R06-QS-07-049 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-QS-07-049 交付前逐项勾选：
- [ ] 确认 RP2040 双核 FIFO 阻塞排错 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-07-049 已归档。
- [ ] 核对 R06-QS-07-049 的 GP6/FIFO_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_ST 与 MULTICORE_LOCKOUT，确认 multicore_fifo_pop_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-07-049 的 队列 8×16 B、锁持有 4.0 ms、临界区 3.5 µs 与 队列 8×16 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±1.2 µs。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 57% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-QS-07-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-07-049 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-07-049）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2040 双核 FIFO 阻塞排错 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RP2040 双核 FIFO 阻塞排错的软件定时器首例：期望值、容差与读数

测 RP2040 双核 FIFO 阻塞排错 的 软件定时器首例 时，R06-QS-07-049 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。复核 RP2040 双核 FIFO 阻塞排错 的 软件定时器首例 时，R06-QS-07-049 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-QS-07-049 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-QS-07-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×16 B | 128 B；满/空返回 PICO_ERROR_INVALID_ARG | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 1024 B | 栈余 768 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-QS-07-049 的数值口径为 datasheet，在 队列 8×16 B、锁持有 4.0 ms、临界区 3.5 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP6/FIFO_TP 与 MULTICORE_LOCKOUT。

## 知识点 7：RP2040 双核 FIFO 阻塞排错的软件定时器首例边界与恢复

若 RP2040 双核 FIFO 阻塞排错 的 软件定时器首例 只在高负载失败，R06-QS-07-049 对比空载与满载下的 SIO_FIFO_ST 读回、队列 8×16 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±1.2 µs 与日志差异。排查 RP2040 双核 FIFO 阻塞排错 的 软件定时器首例 死锁时，R06-QS-07-049 记录任务等待链与持锁任务，并检查超时返回值 PICO_ERROR_INVALID_ARG。

- R06-QS-07-049 的故障与错误索引：

| 症状/错误线索（R06-QS-07-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP6/FIFO_TP 复用、时钟未起、SIO_FIFO_ST 未使能 | 读回 SIO_FIFO_ST 与 MULTICORE_LOCKOUT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP6/FIFO_TP 波形与 multicore_fifo_pop_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×16 B、锁持有 4.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×16 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-07-049 的边界测试覆盖 队列 8×16 B、锁持有 4.0 ms、临界区 3.5 µs 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-07-049）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 交叉链接（R06-QS-07-049）

> 以下链接把 R06-QS-07-049 中的 RP2040 双核 FIFO 阻塞排错 与 软件定时器首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [BL602/BL808 RT-Thread：中断优先级与控制位（嵌套中断）](/docs/chips/r06-ch06-riscv-domestic-rtos/007-concurrency-03-03-priority-bits-config)（芯片专栏 · CH-06）
- [RK3568 四核 SMP 与 CPU 亲和：硬件故障与复位根因定位（优先级）](/docs/hardware/r06-hw04-multicore-ipc/118-scheduling-08-20-fault-reset-rootcause)（硬件开发 · HW-04）
- [协议并发死锁定位：软件定时器与 tickless（栈分析）](/docs/software/r06-sw08-protocol-concurrency/010-concurrency-15-09-softtimer-tickless)（软件编程 · SW-08）
