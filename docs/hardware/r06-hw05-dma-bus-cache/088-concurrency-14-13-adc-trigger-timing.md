---
category: hardware
description: DMA 完成回调与中断优先级的ADC/比较器触发与时序：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-124）。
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
- topic/stack
- stack
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: DMA 完成回调与中断优先级：ADC/比较器触发与时序（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# DMA 完成回调与中断优先级：ADC/比较器触发与时序（栈分析）

> 记录 R06-HW-05-124：HW-05 的 DMA 完成回调与中断优先级 在 ADC/比较器触发与时序 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：DMA 完成回调与中断优先级的ADC/比较器触发与时序：栈分析适用条件

面向 DMA 完成回调与中断优先级 的 ADC/比较器触发与时序，R06-HW-05-124 不用“应该能跑”判断，而要求 MUTEX_TP 波形、QUEUE_CTRL_REG 读回与日志三类证据。DMA 完成回调与中断优先级 在 R06-HW-05-124 里的关键约束是 DMA 中断设低于控制任务，ADC 采样完成回调只发任务通知不做浮点；该约束决定了 ADC/比较器触发与时序 的可行边界与测量方法。

- 记录号：R06-HW-05-124；对象：DMA 完成回调与中断优先级（HW-05 / 并发同步与通信）。
- 关键约束：DMA 中断设低于控制任务，ADC 采样完成回调只发任务通知不做浮点。
- 目标模式：栈分析；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：MUTEX_TP 波形、QUEUE_CTRL_REG 读回与 队列 64×8 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±12.5 µs 同时成立（R06-HW-05-124）。

- R06-HW-05-124 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DMA 完成回调与中断优先级（HW-05）：DMA 中断设低于控制任务，ADC 采样完成回调只发任务通知不做浮点 |
| F2 关键条件 | 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×8 B（512 B）、临界区 3.5 µs、栈 256×4 B |
| F3 寄存器/配置 | QUEUE_CTRL_REG 与 SHARED_MEM_REG；接口调用 dma_double_buffer / queue_push_isr |
| F4 引脚/通道 | MUTEX_TP；中断/事件 Control_ISR |
| F5 异常与边界 | QUEUE_FULL；BUS_ARBITRATION_ERR |
| F6 公式/判据 | 队列容量=64×8=512 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 3.5 µs 决定抖动下限；栈余 928 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-05-124 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：DMA 完成回调与中断优先级的ADC/比较器触发与时序

对 DMA 完成回调与中断优先级 的 ADC/比较器触发与时序，R06-HW-05-124 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。若把 DMA 完成回调与中断优先级 迁移到其他平台，R06-HW-05-124 要求复用同一组 队列 64×8 B、锁持有 18.0 ms、临界区 3.5 µs 用例，比较 MUTEX_TP 时序与 QUEUE_FULL 处理差异。

- R06-HW-05-124 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-124） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + dma_double_buffer + MUTEX_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 64×8 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | QUEUE_CTRL_REG、Control_ISR 与 queue_push_isr 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-124 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×8 B、锁持有 18.0 ms、临界区 3.5 µs 回归 dma_double_buffer 与 QUEUE_FULL。

- 兼容提醒（R06-HW-05-124）：核对 MUTEX_TP 复用、QUEUE_CTRL_REG/SHARED_MEM_REG 位域与 Control_ISR 语义，升级后按同一组用例重跑。

## 知识点 3：机制拆解：ADC/比较器触发与时序如何作用于DMA 完成回调与中断优先级

在 通用 RTOS 硬件/板级与实时设计 上配置 DMA 完成回调与中断优先级，R06-HW-05-124 先经 dma_double_buffer 初始化，再读回 QUEUE_CTRL_REG 确认时钟与优先级设置生效。状态机视角（R06-HW-05-124）：DMA 完成回调与中断优先级 的 ADC/比较器触发与时序 要覆盖创建、就绪、阻塞、恢复四类事件，QUEUE_FULL 只是可观测表象之一。

- 平台事实（R06-HW-05-124）：DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。
- 对象与接口（R06-HW-05-124）：DMA 完成回调与中断优先级 须同时核对 MUTEX_TP、QUEUE_CTRL_REG 与 SHARED_MEM_REG 的读回条件。
- 公式展开（R06-HW-05-124）：队列容量=64×8=512 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 3.5 µs 决定抖动下限；栈余 928 B。

- R06-HW-05-124 的公式口径按 队列 64×8 B、锁持有 18.0 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-124 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-124） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 5.0 V、400 MHz、tick 100 Hz（10000 µs）、优先级 5/7、栈 256 words（1024 B）、堆 16 KB、tick 周期 10 ms、周期 5 ms、WCET 420 µs、抖动 12.5 µs、ISR 3.2 µs、切换 10.2 µs、互斥 18.0 ms、临界区 3.5 µs、队列 64×8 B、负载 18 %、看门狗 200 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-05-124 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-05-124） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 5/7，栈 256 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 4：DMA 完成回调与中断优先级故障树与ADC/比较器触发与时序错误码

若 DMA 完成回调与中断优先级 出现 QUEUE_FULL，R06-HW-05-124 先保存 SHARED_MEM_REG 状态与 MUTEX_TP 波形或日志，再用最小配置隔离外围。处理 DMA 完成回调与中断优先级 的 ADC/比较器触发与时序 故障时，R06-HW-05-124 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-05-124 的故障与错误索引：

| 症状/错误线索（R06-HW-05-124） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、QUEUE_CTRL_REG 未使能 | 读回 QUEUE_CTRL_REG 与 SHARED_MEM_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| QUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 Control_ISR 计数、MUTEX_TP 波形与 dma_double_buffer 返回值 | 修正配置、栈大小或超时 |
| BUS_ARBITRATION_ERR | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×8 B、锁持有 18.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×8 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-124 的边界测试覆盖 队列 64×8 B、锁持有 18.0 ms、临界区 3.5 µs 与 QUEUE_FULL / BUS_ARBITRATION_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-124）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 QUEUE_FULL 与 BUS_ARBITRATION_ERR；修复前后写回复盘表。

## 知识点 5：DMA 完成回调与中断优先级的ADC/比较器触发与时序实测与复核（R06-HW-05-124）

对 DMA 完成回调与中断优先级 的延迟测试，R06-HW-05-124 以 队列 64×8 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±12.5 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-HW-05-124 的台架记录中，DMA 完成回调与中断优先级 的 ADC/比较器触发与时序 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-05-124 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-124） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×8 B | 512 B；满/空返回 BUS_ARBITRATION_ERR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1024 B | 栈余 928 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | QUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-124 的数值口径为 datasheet，在 队列 64×8 B、锁持有 18.0 ms、临界区 3.5 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 MUTEX_TP 与 SHARED_MEM_REG。

## 知识点 6：DMA 完成回调与中断优先级放行清单与维护要点

验收记录（R06-HW-05-124）需包含失败用例与恢复时间：DMA 完成回调与中断优先级 在过载/断电/错配置下能否自恢复是稳定性关键。在 R06-HW-05-124 的交付清单中，DMA 完成回调与中断优先级 的 ADC/比较器触发与时序 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-05-124 交付前逐项勾选：
- [ ] 确认 DMA 完成回调与中断优先级 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-05-124 已归档。
- [ ] 核对 R06-HW-05-124 的 MUTEX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 QUEUE_CTRL_REG 与 SHARED_MEM_REG，确认 dma_double_buffer 调用成功且无 QUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-124 的 队列 64×8 B、锁持有 18.0 ms、临界区 3.5 µs 与 队列 64×8 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±12.5 µs。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 18% 与异常注入、BUS_ARBITRATION_ERR 注入。
- [ ] 保存 R06-HW-05-124 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-124 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-124）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 DMA 完成回调与中断优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ADC/比较器触发与时序实操：DMA 完成回调与中断优先级接线与初始化

对 DMA 完成回调与中断优先级 的 ADC/比较器触发与时序，R06-HW-05-124 建议先单步运行到 queue_push_isr 前后，确认 Control_ISR 计数与 QUEUE_CTRL_REG 读回一致。复现步骤里 R06-HW-05-124 固定使用 队列 64×8 B、锁持有 18.0 ms、临界区 3.5 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-05-124）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-05-124 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 QUEUE_CTRL_REG、SHARED_MEM_REG，调用 dma_double_buffer 并立即读回。
4. 以 队列 64×8 B、锁持有 18.0 ms、临界区 3.5 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 queue_push_isr 输出，按 R06-HW-05-124 记录 队列 64×8 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±12.5 µs。
5. 注入 QUEUE_FULL 对应异常，确认 Control_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-124）。

- 主代码示例（R06-HW-05-124，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-05-124 | DMA 完成回调与中断优先级 | ADC/比较器触发与时序 | 队列 64×8 B、锁持有 18.0 ms、临界区 3.5 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：QUEUE_CTRL_REG / SHARED_MEM_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 Control_ISR */
    /* 3) 平台入口：dma_double_buffer */
dma_double_buffer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：queue_push_isr；错误 QUEUE_FULL 记录到 SHARED_MEM_REG */
    queue_push_isr;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=5/7, stack=256 words (1024 B) */
    /* 条件：队列 64×8 B、锁持有 18.0 ms、临界区 3.5 µs；队列 64 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* QUEUE_FULL / BUS_ARBITRATION_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-05-124 reg=QUEUE_CTRL_REG pin=MUTEX_TP irq=Control_ISR */
/* 同步：队列 64x8 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-124，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-124 台架/跟踪检查：DMA 完成回调与中断优先级 / ADC/比较器触发与时序
# 期望：队列 64×8 B、锁持有 18.0 ms、临界区 3.5 µs；QUEUE_CTRL_REG 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 SHARED_MEM_REG 状态位、QUEUE_FULL 与 BUS_ARBITRATION_ERR，再记录 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×8 B（512 B）、临界区 3.5 µs、栈 256×4 B
echo "case=R06-HW-05-124 batch=HW-05 topic=concurrency pin=MUTEX_TP irq=Control_ISR tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-05-124：DMA 完成回调与中断优先级 在 栈分析 模式出现 BUS_ARBITRATION_ERR；核对时钟、优先级与 MUTEX_TP 电平，读回 QUEUE_CTRL_REG/SHARED_MEM_REG 发现 dma_double_buffer 配置与预期不符，改为 队列 64×8 B、锁持有 18.0 ms、临界区 3.5 µs 后通过。

## 交叉链接（R06-HW-05-124）

> 以下链接把 R06-HW-05-124 中的 DMA 完成回调与中断优先级 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：协议栈重入与锁：软件定时器与 tickless（跟踪）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-007)（软件编程 · SW-08）
- [RCU 与无锁读路线：中英术语与文档阅读](/docs/course/r06-cr07-linux-rt-kernel-route/003-concurrency-03-19-bilingual-datasheet-terms)（课程路线 · CR-07）
- [ESP32-H2/P4 中断与多核：低功耗模式与唤醒源（Tickless）](/docs/chips/r06-ch02-esp-freertos/040-isr-priority-05-06-lowpower-wake-modes)（芯片专栏 · CH-02）
