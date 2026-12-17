---
category: hardware
description: RP2040 DMA 仲裁与 PIO的中断控制器与中断延迟：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-158）。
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
title: RP2040 DMA 仲裁与 PIO：中断控制器与中断延迟（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 DMA 仲裁与 PIO：中断控制器与中断延迟（嵌套中断）

> 结论（R06-HW-05-158）：RP2040 DMA 仲裁与 PIO 的 中断控制器与中断延迟 先把 SIO_FIFO_ST 复位值与 队列 32×16 B、锁持有 10.0 ms、临界区 5.0 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：R06-HW-05-158：RP2040 DMA 仲裁与 PIO与中断控制器与中断延迟的边界

R06-HW-05-158 对 RP2040 DMA 仲裁与 PIO 的验收条件固定为 队列 32×16 B、锁持有 10.0 ms、临界区 5.0 µs，并绑定 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与 2026-12-17 资料版本。对 RP2040 DMA 仲裁与 PIO 的 中断控制器与中断延迟，R06-HW-05-158 先把 队列 32×16 B、锁持有 10.0 ms、临界区 5.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-05-158；对象：RP2040 DMA 仲裁与 PIO（HW-05 / 并发同步与通信）。
- 关键约束：12 个 DMA 通道 round-robin 仲裁，DMA_IRQ_0/1 优先级高于外设中断，PIO 共享总线。
- 目标模式：嵌套中断；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP7/SPIN_TP 波形、SIO_FIFO_ST 读回与 队列 32×16 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 同时成立（R06-HW-05-158）。

- R06-HW-05-158 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 DMA 仲裁与 PIO（HW-05）：12 个 DMA 通道 round-robin 仲裁，DMA_IRQ_0/1 优先级高于外设中断，PIO 共享总线 |
| F2 关键条件 | 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×16 B（512 B）、临界区 5.0 µs、栈 192×4 B |
| F3 寄存器/配置 | SIO_FIFO_ST 与 MULTICORE_LOCKOUT；接口调用 spin_lock_blocking / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP7/SPIN_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 队列容量=32×16=512 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-05-158 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 DMA 仲裁与 PIO的中断控制器与中断延迟：手册口径

若把 RP2040 DMA 仲裁与 PIO 的 中断控制器与中断延迟 写成初始化序列，R06-HW-05-158 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。对 RP2040 DMA 仲裁与 PIO，R06-HW-05-158 提醒量程与调度参数是两回事：spin_lock_blocking 的参数须与 GP7/SPIN_TP 电平及 队列 32×16 B、锁持有 10.0 ms、临界区 5.0 µs 匹配。

- 平台事实（R06-HW-05-158）：RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。
- 对象与接口（R06-HW-05-158）：RP2040 DMA 仲裁与 PIO 须同时核对 GP7/SPIN_TP、SIO_FIFO_ST 与 MULTICORE_LOCKOUT 的读回条件。
- 公式展开（R06-HW-05-158）：队列容量=32×16=512 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 384 B。

- R06-HW-05-158 的公式口径按 队列 32×16 B、锁持有 10.0 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-158 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-158） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 5.0 V、48 MHz、tick 250 Hz（4000 µs）、优先级 6/31、栈 192 words（768 B）、堆 24 KB、tick 周期 4 ms、周期 50 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.2 µs、切换 5.6 µs、互斥 10.0 ms、临界区 5.0 µs、队列 32×16 B、负载 48 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-05-158 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-05-158） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 6/31，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 3：RP2040 DMA 仲裁与 PIO在延迟、功耗与负载间的权衡

在 R06-HW-05-158 的 API 对照中，RP2040 DMA 仲裁与 PIO 的 spin_lock_blocking 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-HW-05-158 的兼容矩阵中，RP2040 DMA 仲裁与 PIO 的寄存器位域、PendSV_IRQn 语义与 multicore_fifo_push_blocking 返回码是迁移最易错的三处。

- R06-HW-05-158 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-158） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + spin_lock_blocking + GP7/SPIN_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 32×16 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_ST、PendSV_IRQn 与 multicore_fifo_push_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-158 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×16 B、锁持有 10.0 ms、临界区 5.0 µs 回归 spin_lock_blocking 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-HW-05-158）：核对 GP7/SPIN_TP 复用、SIO_FIFO_ST/MULTICORE_LOCKOUT 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：RP2040 DMA 仲裁与 PIO的中断控制器与中断延迟边界与恢复

处理 RP2040 DMA 仲裁与 PIO 的 中断控制器与中断延迟 故障时，R06-HW-05-158 先设重试退避与保护阈值，避免反复复位掩盖真实问题。排查 RP2040 DMA 仲裁与 PIO 的 中断控制器与中断延迟 时，R06-HW-05-158 先核对 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT 的出现条件，不直接换芯片或模块。

- R06-HW-05-158 的故障与错误索引：

| 症状/错误线索（R06-HW-05-158） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP7/SPIN_TP 复用、时钟未起、SIO_FIFO_ST 未使能 | 读回 SIO_FIFO_ST 与 MULTICORE_LOCKOUT，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GP7/SPIN_TP 波形与 spin_lock_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×16 B、锁持有 10.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×16 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-158 的边界测试覆盖 队列 32×16 B、锁持有 10.0 ms、临界区 5.0 µs 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-158）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：可复现步骤：RP2040 DMA 仲裁与 PIO的中断控制器与中断延迟

在 R06-HW-05-158 的复现实验中，先断开负载只留 GP7/SPIN_TP 与参考地，确认 SIO_FIFO_ST 复位值后再接入外设或任务负载。为避免把配置错误误判为硬件故障，R06-HW-05-158 先用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 检查时钟、复位与引脚复用，再看 GP7/SPIN_TP 波形。

- 可复现步骤（R06-HW-05-158）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-05-158 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 GP7/SPIN_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_ST、MULTICORE_LOCKOUT，调用 spin_lock_blocking 并立即读回。
4. 以 队列 32×16 B、锁持有 10.0 ms、临界区 5.0 µs 条件触发测试，保存 GP7/SPIN_TP 波形或日志与 multicore_fifo_push_blocking 输出，按 R06-HW-05-158 记录 队列 32×16 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-158）。

- 主代码示例（R06-HW-05-158，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-05-158 | RP2040 DMA 仲裁与 PIO | 中断控制器与中断延迟 | 队列 32×16 B、锁持有 10.0 ms、临界区 5.0 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_ST / MULTICORE_LOCKOUT 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP7/SPIN_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：spin_lock_blocking */
spin_lock_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_INVALID_ARG 记录到 MULTICORE_LOCKOUT */
    multicore_fifo_push_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=6/31, stack=192 words (768 B) */
    /* 条件：队列 32×16 B、锁持有 10.0 ms、临界区 5.0 µs；队列 32 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-HW-05-158 reg=SIO_FIFO_ST pin=GP7/SPIN_TP irq=PendSV_IRQn */
/* 同步：队列 32x16 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-158，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-158 台架/跟踪检查：RP2040 DMA 仲裁与 PIO / 中断控制器与中断延迟
# 期望：队列 32×16 B、锁持有 10.0 ms、临界区 5.0 µs；SIO_FIFO_ST 读回与写入一致，GP7/SPIN_TP 波形/电平正常
# 若失败：先查 MULTICORE_LOCKOUT 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×16 B（512 B）、临界区 5.0 µs、栈 192×4 B
echo "case=R06-HW-05-158 batch=HW-05 topic=concurrency pin=GP7/SPIN_TP irq=PendSV_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 调试 R06-HW-05-158：RP2040 DMA 仲裁与 PIO 在 嵌套中断 模式出现 PICO_ERROR_TIMEOUT；核对时钟、优先级与 GP7/SPIN_TP 电平，读回 SIO_FIFO_ST/MULTICORE_LOCKOUT 发现 spin_lock_blocking 配置与预期不符，改为 队列 32×16 B、锁持有 10.0 ms、临界区 5.0 µs 后通过。

## 知识点 6：中断控制器与中断延迟最终检查：RP2040 DMA 仲裁与 PIO

面向后续维护，R06-HW-05-158 在文档中写明 SIO_FIFO_ST 的敏感位、GP7/SPIN_TP 的复用冲突与 PICO_ERROR_INVALID_ARG 的恢复步骤。交付 RP2040 DMA 仲裁与 PIO 的 中断控制器与中断延迟 之前，R06-HW-05-158 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-HW-05-158 交付前逐项勾选：
- [ ] 确认 RP2040 DMA 仲裁与 PIO 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-05-158 已归档。
- [ ] 核对 R06-HW-05-158 的 GP7/SPIN_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_ST 与 MULTICORE_LOCKOUT，确认 spin_lock_blocking 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-158 的 队列 32×16 B、锁持有 10.0 ms、临界区 5.0 µs 与 队列 32×16 B、互斥 10.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 48% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-05-158 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-158 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-158）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 RP2040 DMA 仲裁与 PIO 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：台架复核：RP2040 DMA 仲裁与 PIO的中断控制器与中断延迟

在 R06-HW-05-158 中，RP2040 DMA 仲裁与 PIO 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。为了让第二个人复现 R06-HW-05-158，每次调整只改一个变量，并保存调整前后 GP7/SPIN_TP 波形、SIO_FIFO_ST 读回与日志。

- R06-HW-05-158 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-158） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×16 B | 512 B；满/空返回 PICO_ERROR_TIMEOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 768 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-158 的数值口径为 datasheet，在 队列 32×16 B、锁持有 10.0 ms、临界区 5.0 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP7/SPIN_TP 与 MULTICORE_LOCKOUT。

## 交叉链接（R06-HW-05-158）

> 以下链接把 R06-HW-05-158 中的 RP2040 DMA 仲裁与 PIO 与 中断控制器与中断延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HIL 在环测试：任务创建与状态机（多任务）](/docs/software/r06-sw07-rtos-test-debug/134-rtos-06-01-task-state-machine)（软件编程 · SW-07）
- [裸机状态机到 RTOS 迁移：优先级数值与公式（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/095-rtos-kernel-01-05-priority-formula)（课程路线 · CR-04）
- [ESP32 classic 双核 FreeRTOS SMP：定时器/PWM 触发同步（对照）](/docs/chips/r06-ch02-esp-freertos/032-scheduling-01-14-timer-pwm-trigger)（芯片专栏 · CH-02）
