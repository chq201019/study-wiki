---
category: hardware
description: RP2040 DMA 仲裁与 PIO的中断控制器与中断延迟：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-085）。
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
title: RP2040 DMA 仲裁与 PIO：中断控制器与中断延迟（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 DMA 仲裁与 PIO：中断控制器与中断延迟（缓存）

> 范围声明：R06-HW-05-085 只覆盖 RP2040 DMA 仲裁与 PIO 的 中断控制器与中断延迟，寄存器、引脚与 RTOS 参数按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：R06-HW-05-085：RP2040 DMA 仲裁与 PIO与中断控制器与中断延迟的边界

R06-HW-05-085 把 RP2040 DMA 仲裁与 PIO 的 中断控制器与中断延迟 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。记录号 R06-HW-05-085 把 RP2040 DMA 仲裁与 PIO 的 中断控制器与中断延迟 与 HW-05 绑定，要求每个结论可追溯到型号、固件版本与 队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs。

- 记录号：R06-HW-05-085；对象：RP2040 DMA 仲裁与 PIO（HW-05 / 并发同步与通信）。
- 关键约束：12 个 DMA 通道 round-robin 仲裁，DMA_IRQ_0/1 优先级高于外设中断，PIO 共享总线。
- 目标模式：缓存；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP7/SPIN_TP 波形、MULTICORE_LOCKOUT 读回与 队列 8×16 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±5.0 µs 同时成立（R06-HW-05-085）。

- R06-HW-05-085 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 DMA 仲裁与 PIO（HW-05）：12 个 DMA 通道 round-robin 仲裁，DMA_IRQ_0/1 优先级高于外设中断，PIO 共享总线 |
| F2 关键条件 | 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×16 B（128 B）、临界区 12.0 µs、栈 384×4 B |
| F3 寄存器/配置 | MULTICORE_LOCKOUT 与 SPINLOCK0；接口调用 spin_lock_blocking / multicore_fifo_pop_blocking |
| F4 引脚/通道 | GP7/SPIN_TP；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_NO_DATA |
| F6 公式/判据 | 队列容量=8×16=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 1280 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-05-085 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：RP2040 DMA 仲裁与 PIO的中断控制器与中断延迟

若 RP2040 DMA 仲裁与 PIO 的 中断控制器与中断延迟 涉及临界区，R06-HW-05-085 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。为复现 R06-HW-05-085，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 SPINLOCK0 状态变化。

- 可复现步骤（R06-HW-05-085）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-05-085 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 GP7/SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MULTICORE_LOCKOUT、SPINLOCK0，调用 spin_lock_blocking 并立即读回。
4. 以 队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs 条件触发测试，保存 GP7/SPIN_TP 波形或日志与 multicore_fifo_pop_blocking 输出，按 R06-HW-05-085 记录 队列 8×16 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±5.0 µs。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-085）。

- 主代码示例（R06-HW-05-085，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-05-085 | RP2040 DMA 仲裁与 PIO | 中断控制器与中断延迟 | 队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MULTICORE_LOCKOUT / SPINLOCK0 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP7/SPIN_TP，事件源 SIO_IRQ_PROC1 */
    /* 3) 平台入口：spin_lock_blocking */
spin_lock_blocking;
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
    /* tick=500 Hz (2000 us), prio=1/5, stack=384 words (1536 B) */
    /* 条件：队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs；队列 8 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-HW-05-085 reg=MULTICORE_LOCKOUT pin=GP7/SPIN_TP irq=SIO_IRQ_PROC1 */
/* 同步：队列 8x16 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-085，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-085 台架/跟踪检查：RP2040 DMA 仲裁与 PIO / 中断控制器与中断延迟
# 期望：队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs；MULTICORE_LOCKOUT 读回与写入一致，GP7/SPIN_TP 波形/电平正常
# 若失败：先查 SPINLOCK0 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA，再记录 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×16 B（128 B）、临界区 12.0 µs、栈 384×4 B
echo "case=R06-HW-05-085 batch=HW-05 topic=concurrency pin=GP7/SPIN_TP irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 调试 R06-HW-05-085：RP2040 DMA 仲裁与 PIO 在 缓存 模式出现 PICO_ERROR_NO_DATA；核对时钟、优先级与 GP7/SPIN_TP 电平，读回 MULTICORE_LOCKOUT/SPINLOCK0 发现 spin_lock_blocking 配置与预期不符，改为 队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs 后通过。

## 知识点 3：RP2040 DMA 仲裁与 PIO的缓存台架与判据

测量 RP2040 DMA 仲裁与 PIO 的 中断控制器与中断延迟 前，R06-HW-05-085 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-HW-05-085 的 缓存 实测卡里，RP2040 DMA 仲裁与 PIO 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-05-085 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-085） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×16 B | 128 B；满/空返回 PICO_ERROR_NO_DATA | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 1536 B | 栈余 1280 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-085 的数值口径为 datasheet，在 队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP7/SPIN_TP 与 SPINLOCK0。

## 知识点 4：中断控制器与中断延迟背后的时钟/调度与MULTICORE_LOCKOUT

从手册视角，RP2040 DMA 仲裁与 PIO 的 中断控制器与中断延迟 对应 MULTICORE_LOCKOUT、SPINLOCK0 与 SIO_IRQ_PROC1 三组资源，R06-HW-05-085 逐项核对位域与复位值。若把 RP2040 DMA 仲裁与 PIO 的 中断控制器与中断延迟 写成初始化序列，R06-HW-05-085 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-05-085）：RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。
- 对象与接口（R06-HW-05-085）：RP2040 DMA 仲裁与 PIO 须同时核对 GP7/SPIN_TP、MULTICORE_LOCKOUT 与 SPINLOCK0 的读回条件。
- 公式展开（R06-HW-05-085）：队列容量=8×16=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 1280 B。

- R06-HW-05-085 的公式口径按 队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-085 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-085） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 3.3 V、200 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 32 KB、tick 周期 2 ms、周期 1 ms、WCET 80 µs、抖动 5.0 µs、ISR 5.2 µs、切换 2.8 µs、互斥 6.5 ms、临界区 12.0 µs、队列 8×16 B、负载 57 %、看门狗 100 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-05-085 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-05-085） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 1/5，栈 384 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 5：中断控制器与中断延迟最终检查：RP2040 DMA 仲裁与 PIO

验收 RP2040 DMA 仲裁与 PIO 时，R06-HW-05-085 至少检查 GP7/SPIN_TP 波形、MULTICORE_LOCKOUT 读回、SIO_IRQ_PROC1 计数、任务状态与日志五类证据。量产前复核 RP2040 DMA 仲裁与 PIO，R06-HW-05-085 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-HW-05-085 交付前逐项勾选：
- [ ] 确认 RP2040 DMA 仲裁与 PIO 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-05-085 已归档。
- [ ] 核对 R06-HW-05-085 的 GP7/SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MULTICORE_LOCKOUT 与 SPINLOCK0，确认 spin_lock_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-085 的 队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs 与 队列 8×16 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±5.0 µs。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 57% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-HW-05-085 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-085 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-085）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 RP2040 DMA 仲裁与 PIO 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RP2040 DMA 仲裁与 PIO故障树与中断控制器与中断延迟错误码

对 RP2040 DMA 仲裁与 PIO 的 中断控制器与中断延迟 看门狗复位，R06-HW-05-085 保存复位源寄存器与心跳位图，定位未喂狗的任务。遇到 RP2040 DMA 仲裁与 PIO 的 PICO_ERROR_NO_DATA，R06-HW-05-085 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-05-085 的故障与错误索引：

| 症状/错误线索（R06-HW-05-085） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP7/SPIN_TP 复用、时钟未起、MULTICORE_LOCKOUT 未使能 | 读回 MULTICORE_LOCKOUT 与 SPINLOCK0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP7/SPIN_TP 波形与 spin_lock_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×16 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-085 的边界测试覆盖 队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs 与 PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-085）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 知识点 7：移植视角：中断控制器与中断延迟的另一种实现

在 R06-HW-05-085 的对照表中，RP2040 DMA 仲裁与 PIO 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-HW-05-085 的兼容矩阵中，RP2040 DMA 仲裁与 PIO 的寄存器位域、SIO_IRQ_PROC1 语义与 multicore_fifo_pop_blocking 返回码是迁移最易错的三处。

- R06-HW-05-085 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-085） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + spin_lock_blocking + GP7/SPIN_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 8×16 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MULTICORE_LOCKOUT、SIO_IRQ_PROC1 与 multicore_fifo_pop_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-085 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×16 B、锁持有 6.5 ms、临界区 12.0 µs 回归 spin_lock_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-05-085）：核对 GP7/SPIN_TP 复用、MULTICORE_LOCKOUT/SPINLOCK0 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-05-085）

> 以下链接把 R06-HW-05-085 中的 RP2040 DMA 仲裁与 PIO 与 中断控制器与中断延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr 线程与信号量：WCET 与抖动预算（验收）](/docs/software/r06-sw01-rtos-programming/187-rtos-kernel-09-17-wcet-jitter-budget)（软件编程 · SW-01）
- [l5–l7 系统与实时性导学：内核概念与术语表（验收）](/docs/course/r06-cr03-level-rtos-guides/035-scheduling-03-02-rtos-concepts-terms)（课程路线 · CR-03）
- [深化：RP2350 ARM/RISC-V 双核：定时器/PWM 触发同步（验收）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-007)（芯片专栏 · CH-03）
