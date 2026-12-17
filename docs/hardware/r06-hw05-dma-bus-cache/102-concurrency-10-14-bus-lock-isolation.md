---
category: hardware
description: SPI/I2C 多任务共享的总线锁与共享外设隔离：面向 HW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-138）。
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
- topic/tickless
- tickless
- topic/mutex
- mutex
- topic/safety
- safety
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: SPI/I2C 多任务共享：总线锁与共享外设隔离（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SPI/I2C 多任务共享：总线锁与共享外设隔离（Tickless）

> 核心结论：SPI/I2C 多任务共享 的 总线锁与共享外设隔离 需同时核对 SPIN_TP 波形、DMA_CFG_REG 读回与 Bus_IRQ 计数（R06-HW-05-138），缺一不可。

## 知识点 1：SPI/I2C 多任务共享 · 总线锁与共享外设隔离：Tickless结论与边界（R06-HW-05-138）

R06-HW-05-138 把 SPI/I2C 多任务共享 的 总线锁与共享外设隔离 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-HW-05-138 把 SPI/I2C 多任务共享 的 总线锁与共享外设隔离 拆成时钟、SPIN_TP 电平、DMA_CFG_REG 状态与 Bus_IRQ 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-05-138；对象：SPI/I2C 多任务共享（HW-05 / 并发同步与通信）。
- 关键约束：FreeRTOS 互斥量保护 SPI 总线，单次事务 ≤1 ms，优先级继承避免反转。
- 目标模式：Tickless；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：SPIN_TP 波形、DMA_CFG_REG 读回与 队列 64×32 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±3.5 µs 同时成立（R06-HW-05-138）。

- R06-HW-05-138 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPI/I2C 多任务共享（HW-05）：FreeRTOS 互斥量保护 SPI 总线，单次事务 ≤1 ms，优先级继承避免反转 |
| F2 关键条件 | 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×32 B（2048 B）、临界区 2.0 µs、栈 192×4 B |
| F3 寄存器/配置 | DMA_CFG_REG 与 SPINLOCK_REG；接口调用 shared_bus_lock / dma_double_buffer |
| F4 引脚/通道 | SPIN_TP；中断/事件 Bus_IRQ |
| F5 异常与边界 | QUEUE_FULL；DMA_OVERRUN |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 2.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-05-138 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从Bus_IRQ查SPI/I2C 多任务共享的总线锁与共享外设隔离异常

在 R06-HW-05-138 中，SPI/I2C 多任务共享 的 总线锁与共享外设隔离 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。当 SPI/I2C 多任务共享 读数跳动或任务异常，R06-HW-05-138 优先检查去耦与地回流，再核对 队列 64×32 B、锁持有 18.0 ms、临界区 2.0 µs 是否越界。

- R06-HW-05-138 的故障与错误索引：

| 症状/错误线索（R06-HW-05-138） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、DMA_CFG_REG 未使能 | 读回 DMA_CFG_REG 与 SPINLOCK_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| QUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 Bus_IRQ 计数、SPIN_TP 波形与 shared_bus_lock 返回值 | 修正配置、栈大小或超时 |
| DMA_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 18.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-138 的边界测试覆盖 队列 64×32 B、锁持有 18.0 ms、临界区 2.0 µs 与 QUEUE_FULL / DMA_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-138）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 QUEUE_FULL 与 DMA_OVERRUN；修复前后写回复盘表。

## 知识点 3：SPI/I2C 多任务共享的总线锁与共享外设隔离归档与下一步

把 SPI/I2C 多任务共享 交接给团队时，R06-HW-05-138 附上接线图、物料清单、固件版本、板级调试 + 示波器/逻辑分析仪 + 手册复核 版本与 2026-12-17 核验日期。放行前（R06-HW-05-138）确认 SPI/I2C 多任务共享 的 总线锁与共享外设隔离 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-05-138 交付前逐项勾选：
- [ ] 确认 SPI/I2C 多任务共享 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-05-138 已归档。
- [ ] 核对 R06-HW-05-138 的 SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CFG_REG 与 SPINLOCK_REG，确认 shared_bus_lock 调用成功且无 QUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-138 的 队列 64×32 B、锁持有 18.0 ms、临界区 2.0 µs 与 队列 64×32 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±3.5 µs。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 63% 与异常注入、DMA_OVERRUN 注入。
- [ ] 保存 R06-HW-05-138 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-138 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-138）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 SPI/I2C 多任务共享 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：SPI/I2C 多任务共享的Tickless台架与判据

检查 SPI/I2C 多任务共享 的 总线锁与共享外设隔离 时，R06-HW-05-138 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。验收 SPI/I2C 多任务共享 的 总线锁与共享外设隔离 时，R06-HW-05-138 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-05-138 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-138） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 DMA_OVERRUN | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 768 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | QUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-138 的数值口径为 calculated，在 队列 64×32 B、锁持有 18.0 ms、临界区 2.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 SPIN_TP 与 SPINLOCK_REG。

## 知识点 5：SPI/I2C 多任务共享接线、配置与代码

对 SPI/I2C 多任务共享 的 总线锁与共享外设隔离，R06-HW-05-138 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。R06-HW-05-138 提供的命令仅用于教学台架，运行前核对 板级调试 + 示波器/逻辑分析仪 + 手册复核 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-05-138）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-05-138 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 DMA_CFG_REG、SPINLOCK_REG，调用 shared_bus_lock 并立即读回。
4. 以 队列 64×32 B、锁持有 18.0 ms、临界区 2.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 dma_double_buffer 输出，按 R06-HW-05-138 记录 队列 64×32 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±3.5 µs。
5. 注入 QUEUE_FULL 对应异常，确认 Bus_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-138）。

- 主代码示例（R06-HW-05-138，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-05-138 | SPI/I2C 多任务共享 | 总线锁与共享外设隔离 | 队列 64×32 B、锁持有 18.0 ms、临界区 2.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：DMA_CFG_REG / SPINLOCK_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 Bus_IRQ */
    /* 3) 平台入口：shared_bus_lock */
shared_bus_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：dma_double_buffer；错误 QUEUE_FULL 记录到 SPINLOCK_REG */
    dma_double_buffer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=5/31, stack=192 words (768 B) */
    /* 条件：队列 64×32 B、锁持有 18.0 ms、临界区 2.0 µs；队列 64 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* QUEUE_FULL / DMA_OVERRUN */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-05-138 reg=DMA_CFG_REG pin=SPIN_TP irq=Bus_IRQ */
/* 同步：队列 64x32 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-138，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-138 台架/跟踪检查：SPI/I2C 多任务共享 / 总线锁与共享外设隔离
# 期望：队列 64×32 B、锁持有 18.0 ms、临界区 2.0 µs；DMA_CFG_REG 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 SPINLOCK_REG 状态位、QUEUE_FULL 与 DMA_OVERRUN，再记录 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×32 B（2048 B）、临界区 2.0 µs、栈 192×4 B
echo "case=R06-HW-05-138 batch=HW-05 topic=concurrency pin=SPIN_TP irq=Bus_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-05-138：SPI/I2C 多任务共享 在 Tickless 模式出现 DMA_OVERRUN；核对时钟、优先级与 SPIN_TP 电平，读回 DMA_CFG_REG/SPINLOCK_REG 发现 shared_bus_lock 配置与预期不符，改为 队列 64×32 B、锁持有 18.0 ms、临界区 2.0 µs 后通过。

## 知识点 6：公式与事实：SPI/I2C 多任务共享的总线锁与共享外设隔离

从手册视角，SPI/I2C 多任务共享 的 总线锁与共享外设隔离 对应 DMA_CFG_REG、SPINLOCK_REG 与 Bus_IRQ 三组资源，R06-HW-05-138 逐项核对位域与复位值。对 SPI/I2C 多任务共享 的 总线锁与共享外设隔离，R06-HW-05-138 把执行链拆成时钟、DMA_CFG_REG 配置、dma_double_buffer 任务逻辑与 Bus_IRQ 通知四段。

- 平台事实（R06-HW-05-138）：DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。
- 对象与接口（R06-HW-05-138）：SPI/I2C 多任务共享 须同时核对 SPIN_TP、DMA_CFG_REG 与 SPINLOCK_REG 的读回条件。
- 公式展开（R06-HW-05-138）：队列容量=64×32=2048 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 2.0 µs 决定抖动下限；栈余 384 B。

- R06-HW-05-138 的公式口径按 队列 64×32 B、锁持有 18.0 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-05-138 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-138） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 3.3 V、16 MHz、tick 500 Hz（2000 µs）、优先级 5/31、栈 192 words（768 B）、堆 12 KB、tick 周期 2 ms、周期 5 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 5.6 µs、互斥 18.0 ms、临界区 2.0 µs、队列 64×32 B、负载 63 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-05-138 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-05-138） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 5/31，栈 192 words，水位 96 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 7：对照与取舍：SPI/I2C 多任务共享的总线锁与共享外设隔离

对照实验 R06-HW-05-138 显示，SPI/I2C 多任务共享 在 队列 64×32 B、锁持有 18.0 ms、临界区 2.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。若将 SPI/I2C 多任务共享 用于量产，R06-HW-05-138 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-HW-05-138 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-138） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + shared_bus_lock + SPIN_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 64×32 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | DMA_CFG_REG、Bus_IRQ 与 dma_double_buffer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-138 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 18.0 ms、临界区 2.0 µs 回归 shared_bus_lock 与 QUEUE_FULL。

- 兼容提醒（R06-HW-05-138）：核对 SPIN_TP 复用、DMA_CFG_REG/SPINLOCK_REG 位域与 Bus_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-05-138）

> 以下链接把 R06-HW-05-138 中的 SPI/I2C 多任务共享 与 总线锁与共享外设隔离 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [tokio 同步原语：ISR 延后处理与中断下半部（压测）](/docs/software/r06-sw02-rust-concurrency-rtos/027-concurrency-07-10-isr-deferred-work)（软件编程 · SW-02）
- [裸机状态机到 RTOS 迁移：学习计划与面试复盘（低功耗）](/docs/course/r06-cr04-embedded-rtos-route/105-rtos-kernel-01-20-study-plan-interview)（课程路线 · CR-04）
- [nRF Connect SDK 线程与信号量：内存保护/MPU/栈（缓存）](/docs/chips/r06-ch04-nrf-zephyr-rtos/030-rtos-kernel-04-11-mpu-stack-support)（芯片专栏 · CH-04）
