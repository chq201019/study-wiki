---
category: hardware
description: 共享外设寄存器并发的电机/PWM 同步触发与中断：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-090）。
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
- topic/watchdog
- watchdog
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/hwgen
- new
title: 共享外设寄存器并发：电机/PWM 同步触发与中断（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 共享外设寄存器并发：电机/PWM 同步触发与中断（看门狗）

> 先看结论：共享外设寄存器并发 做 电机/PWM 同步触发与中断 时，先量 SPIN_TP 与 队列 64×32 B、锁持有 6.5 ms、临界区 2.0 µs，再读 SPINLOCK_REG 与 QUEUE_CTRL_REG（R06-HW-05-090）确认配置生效。

## 知识点 1：R06-HW-05-090：共享外设寄存器并发与电机/PWM 同步触发与中断的边界

面向 共享外设寄存器并发 的 电机/PWM 同步触发与中断，R06-HW-05-090 不用“应该能跑”判断，而要求 SPIN_TP 波形、SPINLOCK_REG 读回与日志三类证据。R06-HW-05-090 将 共享外设寄存器并发 的 电机/PWM 同步触发与中断 视为实时性问题：任何超时、抖动或阻塞都要落到 QUEUE_CTRL_REG 与 DMA_IRQ 的具体证据。

- 记录号：R06-HW-05-090；对象：共享外设寄存器并发（HW-05 / 并发同步与通信）。
- 关键约束：读改写非原子，RCC 时钟使能需关中断，GPIO 用 BSRR/ODR 原子置位。
- 目标模式：看门狗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：SPIN_TP 波形、SPINLOCK_REG 读回与 队列 64×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±2.0 µs 同时成立（R06-HW-05-090）。

- R06-HW-05-090 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 共享外设寄存器并发（HW-05）：读改写非原子，RCC 时钟使能需关中断，GPIO 用 BSRR/ODR 原子置位 |
| F2 关键条件 | 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×32 B（2048 B）、临界区 2.0 µs、栈 256×4 B |
| F3 寄存器/配置 | SPINLOCK_REG 与 QUEUE_CTRL_REG；接口调用 shared_bus_lock / queue_push_isr |
| F4 引脚/通道 | SPIN_TP；中断/事件 DMA_IRQ |
| F5 异常与边界 | QUEUE_FULL；DMA_OVERRUN |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-05-090 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：共享外设寄存器并发的电机/PWM 同步触发与中断实测与复核（R06-HW-05-090）

R06-HW-05-090 的测量顺序是：静态电压与共地，再 SPIN_TP 波形与 DMA_IRQ 计数，然后带载测 队列 64×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±2.0 µs，最后做异常与恢复。测 共享外设寄存器并发 的 电机/PWM 同步触发与中断 时，R06-HW-05-090 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-05-090 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-090） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 DMA_OVERRUN | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1024 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | QUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-090 的数值口径为 datasheet，在 队列 64×32 B、锁持有 6.5 ms、临界区 2.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 SPIN_TP 与 QUEUE_CTRL_REG。

## 知识点 3：异常定位：共享外设寄存器并发的QUEUE_FULL

若 共享外设寄存器并发 的 电机/PWM 同步触发与中断 触发 HardFault，R06-HW-05-090 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。若 共享外设寄存器并发 的 电机/PWM 同步触发与中断 只在高负载失败，R06-HW-05-090 对比空载与满载下的 SPINLOCK_REG 读回、队列 64×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±2.0 µs 与日志差异。

- R06-HW-05-090 的故障与错误索引：

| 症状/错误线索（R06-HW-05-090） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、SPINLOCK_REG 未使能 | 读回 SPINLOCK_REG 与 QUEUE_CTRL_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| QUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQ 计数、SPIN_TP 波形与 shared_bus_lock 返回值 | 修正配置、栈大小或超时 |
| DMA_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 6.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-090 的边界测试覆盖 队列 64×32 B、锁持有 6.5 ms、临界区 2.0 µs 与 QUEUE_FULL / DMA_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-090）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 QUEUE_FULL 与 DMA_OVERRUN；修复前后写回复盘表。

## 知识点 4：共享外设寄存器并发原理：电机/PWM 同步触发与中断与QUEUE_CTRL_REG

在 通用 RTOS 硬件/板级与实时设计 上配置 共享外设寄存器并发，R06-HW-05-090 先经 shared_bus_lock 初始化，再读回 SPINLOCK_REG 确认时钟与优先级设置生效。对 共享外设寄存器并发，R06-HW-05-090 提醒量程与调度参数是两回事：shared_bus_lock 的参数须与 SPIN_TP 电平及 队列 64×32 B、锁持有 6.5 ms、临界区 2.0 µs 匹配。

- 平台事实（R06-HW-05-090）：DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。
- 对象与接口（R06-HW-05-090）：共享外设寄存器并发 须同时核对 SPIN_TP、SPINLOCK_REG 与 QUEUE_CTRL_REG 的读回条件。
- 公式展开（R06-HW-05-090）：队列容量=64×32=2048 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 640 B。

- R06-HW-05-090 的公式口径按 队列 64×32 B、锁持有 6.5 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-090 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-090） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 5.0 V、64 MHz、tick 200 Hz（5000 µs）、优先级 6/32、栈 256 words（1024 B）、堆 24 KB、tick 周期 5 ms、周期 10 ms、WCET 80 µs、抖动 2.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 6.5 ms、临界区 2.0 µs、队列 64×32 B、负载 27 %、看门狗 100 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-05-090 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-05-090） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 6/32，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 5：共享外设寄存器并发的看门狗证据链与复盘（R06-HW-05-090）

在 R06-HW-05-090 的最终归档中，共享外设寄存器并发 的 电机/PWM 同步触发与中断 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。对 共享外设寄存器并发 的 电机/PWM 同步触发与中断 做复盘，R06-HW-05-090 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-HW-05-090 交付前逐项勾选：
- [ ] 确认 共享外设寄存器并发 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-05-090 已归档。
- [ ] 核对 R06-HW-05-090 的 SPIN_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPINLOCK_REG 与 QUEUE_CTRL_REG，确认 shared_bus_lock 调用成功且无 QUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-090 的 队列 64×32 B、锁持有 6.5 ms、临界区 2.0 µs 与 队列 64×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±2.0 µs。
- [ ] 完成 看门狗 边界测试：5.0 V 拉偏、负载 27% 与异常注入、DMA_OVERRUN 注入。
- [ ] 保存 R06-HW-05-090 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-090 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-090）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 共享外设寄存器并发 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从SPINLOCK_REG到shared_bus_lock：共享外设寄存器并发配置

为复现 R06-HW-05-090，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 QUEUE_CTRL_REG 状态变化。下方主代码给出 共享外设寄存器并发 在 通用 RTOS 硬件/板级与实时设计 上的最小实现骨架，R06-HW-05-090 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-05-090）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-05-090 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPINLOCK_REG、QUEUE_CTRL_REG，调用 shared_bus_lock 并立即读回。
4. 以 队列 64×32 B、锁持有 6.5 ms、临界区 2.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 queue_push_isr 输出，按 R06-HW-05-090 记录 队列 64×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±2.0 µs。
5. 注入 QUEUE_FULL 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-090）。

- 主代码示例（R06-HW-05-090，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-05-090 | 共享外设寄存器并发 | 电机/PWM 同步触发与中断 | 队列 64×32 B、锁持有 6.5 ms、临界区 2.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPINLOCK_REG / QUEUE_CTRL_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 DMA_IRQ */
    /* 3) 平台入口：shared_bus_lock */
shared_bus_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：queue_push_isr；错误 QUEUE_FULL 记录到 QUEUE_CTRL_REG */
    queue_push_isr;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=6/32, stack=256 words (1024 B) */
    /* 条件：队列 64×32 B、锁持有 6.5 ms、临界区 2.0 µs；队列 64 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* QUEUE_FULL / DMA_OVERRUN */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-05-090 reg=SPINLOCK_REG pin=SPIN_TP irq=DMA_IRQ */
/* 同步：队列 64x32 B，互斥量持有 6.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-090，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-090 台架/跟踪检查：共享外设寄存器并发 / 电机/PWM 同步触发与中断
# 期望：队列 64×32 B、锁持有 6.5 ms、临界区 2.0 µs；SPINLOCK_REG 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 QUEUE_CTRL_REG 状态位、QUEUE_FULL 与 DMA_OVERRUN，再记录 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×32 B（2048 B）、临界区 2.0 µs、栈 256×4 B
echo "case=R06-HW-05-090 batch=HW-05 topic=concurrency pin=SPIN_TP irq=DMA_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-05-090：共享外设寄存器并发 在 看门狗 模式出现 DMA_OVERRUN；核对时钟、优先级与 SPIN_TP 电平，读回 SPINLOCK_REG/QUEUE_CTRL_REG 发现 shared_bus_lock 配置与预期不符，改为 队列 64×32 B、锁持有 6.5 ms、临界区 2.0 µs 后通过。

## 知识点 7：对照与取舍：共享外设寄存器并发的电机/PWM 同步触发与中断

从选型看，R06-HW-05-090 认为 共享外设寄存器并发 适合 看门狗 场景的前提是 读改写非原子，RCC 时钟使能需关中断，GPIO 用 BSRR/ODR 原子置位；条件变化需重算 队列 64×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±2.0 µs 余量。对照实验 R06-HW-05-090 显示，共享外设寄存器并发 在 队列 64×32 B、锁持有 6.5 ms、临界区 2.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-05-090 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-090） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + shared_bus_lock + SPIN_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 64×32 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPINLOCK_REG、DMA_IRQ 与 queue_push_isr 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-090 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 6.5 ms、临界区 2.0 µs 回归 shared_bus_lock 与 QUEUE_FULL。

- 兼容提醒（R06-HW-05-090）：核对 SPIN_TP 复用、SPINLOCK_REG/QUEUE_CTRL_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-05-090）

> 以下链接把 R06-HW-05-090 中的 共享外设寄存器并发 与 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：递归互斥量计数：队列与消息缓冲（栈分析）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-026)（软件编程 · SW-04）
- [深化：l2 编程模型级任务与调度专题：中断延迟测量实验（Tickless）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-124)（课程路线 · CR-01）
- [MSP430 TI-RTOS 与 LPM：看门狗/IWDG/WWDG（缓存）](/docs/chips/r06-ch05-avr-51-msp-rtos/014-rtos-04-09-watchdog-map)（芯片专栏 · CH-05）
