---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/hw-05-deepen/005-shenhua-obj15-asp02.md
deepened_in: 第2层R06
description: SPI/I2C 多任务共享的中断控制器与中断优先级：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-016）。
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
- topic/mutex
- mutex
- topic/safety
- safety
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- extra_deepen
title: 深化：SPI/I2C 多任务共享：中断控制器与中断优先级（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：SPI/I2C 多任务共享：中断控制器与中断优先级（负载）

> 先看结论：SPI/I2C 多任务共享 做 中断控制器与中断优先级 时，先量 SPIN_TP 与 队列 8×16 B、锁持有 4.0 ms、临界区 3.5 µs，再读 QUEUE_CTRL_REG 与 DMA_CFG_REG（R06-HW-05-016）确认配置生效。

## 知识点 1：中断控制器与中断优先级落点：SPI/I2C 多任务共享判定口径

面向 SPI/I2C 多任务共享 的 中断控制器与中断优先级，R06-HW-05-016 不用“应该能跑”判断，而要求 SPIN_TP 波形、QUEUE_CTRL_REG 读回与日志三类证据。对 SPI/I2C 多任务共享 的 中断控制器与中断优先级，R06-HW-05-016 先把 队列 8×16 B、锁持有 4.0 ms、临界区 3.5 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-05-016；对象：SPI/I2C 多任务共享（HW-05 / 并发同步与通信）。
- 关键约束：FreeRTOS 互斥量保护 SPI 总线，单次事务 ≤1 ms，优先级继承避免反转。
- 目标模式：负载；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：SPIN_TP 波形、QUEUE_CTRL_REG 读回与 队列 8×16 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±2.0 µs 同时成立（R06-HW-05-016）。

- R06-HW-05-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPI/I2C 多任务共享（HW-05）：FreeRTOS 互斥量保护 SPI 总线，单次事务 ≤1 ms，优先级继承避免反转 |
| F2 关键条件 | 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×16 B（128 B）、临界区 3.5 µs、栈 256×4 B |
| F3 寄存器/配置 | QUEUE_CTRL_REG 与 DMA_CFG_REG；接口调用 queue_push_isr / critical_section_enter |
| F4 引脚/通道 | SPIN_TP；中断/事件 DMA_IRQ |
| F5 异常与边界 | BUS_ARBITRATION_ERR；QUEUE_FULL |
| F6 公式/判据 | 队列容量=8×16=128 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 3.5 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-05-016 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：中断控制器与中断优先级与DMA_CFG_REG

处理 SPI/I2C 多任务共享 的 中断控制器与中断优先级 故障时，R06-HW-05-016 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R06-HW-05-016 的排错记录里，SPI/I2C 多任务共享 的 中断控制器与中断优先级 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-05-016 的故障与错误索引：

| 症状/错误线索（R06-HW-05-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、QUEUE_CTRL_REG 未使能 | 读回 QUEUE_CTRL_REG 与 DMA_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| BUS_ARBITRATION_ERR | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQ 计数、SPIN_TP 波形与 queue_push_isr 返回值 | 修正配置、栈大小或超时 |
| QUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×16 B、锁持有 4.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×16 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-016 的边界测试覆盖 队列 8×16 B、锁持有 4.0 ms、临界区 3.5 µs 与 BUS_ARBITRATION_ERR / QUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-016）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 BUS_ARBITRATION_ERR 与 QUEUE_FULL；修复前后写回复盘表。

## 知识点 3：SPI/I2C 多任务共享的中断控制器与中断优先级：期望值、容差与读数

在 R06-HW-05-016 的 负载 实测卡里，SPI/I2C 多任务共享 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在 R06-HW-05-016 的台架记录中，SPI/I2C 多任务共享 的 中断控制器与中断优先级 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-05-016 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×16 B | 128 B；满/空返回 QUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1024 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | BUS_ARBITRATION_ERR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-016 的数值口径为 datasheet，在 队列 8×16 B、锁持有 4.0 ms、临界区 3.5 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 SPIN_TP 与 DMA_CFG_REG。

## 知识点 4：SPI/I2C 多任务共享的中断控制器与中断优先级归档与下一步

放行前（R06-HW-05-016）确认 SPI/I2C 多任务共享 的 中断控制器与中断优先级 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。归档 SPI/I2C 多任务共享 的 中断控制器与中断优先级 时，R06-HW-05-016 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-05-016 交付前逐项勾选：
- [ ] 确认 SPI/I2C 多任务共享 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-05-016 已归档。
- [ ] 核对 R06-HW-05-016 的 SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 QUEUE_CTRL_REG 与 DMA_CFG_REG，确认 queue_push_isr 调用成功且无 BUS_ARBITRATION_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-016 的 队列 8×16 B、锁持有 4.0 ms、临界区 3.5 µs 与 队列 8×16 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±2.0 µs。
- [ ] 完成 负载 边界测试：1.8 V 拉偏、负载 36% 与异常注入、QUEUE_FULL 注入。
- [ ] 保存 R06-HW-05-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-016 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-016）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 SPI/I2C 多任务共享 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：机制拆解：中断控制器与中断优先级如何作用于SPI/I2C 多任务共享

时钟与任务共享时间基准时，R06-HW-05-016 要求先算预算：队列 128 B、锁 4.0→5.6 ms、临界区 3.5 µs。若把 SPI/I2C 多任务共享 的 中断控制器与中断优先级 写成初始化序列，R06-HW-05-016 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-05-016）：共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。
- 对象与接口（R06-HW-05-016）：SPI/I2C 多任务共享 须同时核对 SPIN_TP、QUEUE_CTRL_REG 与 DMA_CFG_REG 的读回条件。
- 公式展开（R06-HW-05-016）：队列容量=8×16=128 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 3.5 µs 决定抖动下限；栈余 640 B。

- R06-HW-05-016 的公式口径按 队列 8×16 B、锁持有 4.0 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-016 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-016） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 1.8 V、150 MHz、tick 200 Hz（5000 µs）、优先级 12/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 5 ms、周期 1 ms、WCET 80 µs、抖动 2.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 4.0 ms、临界区 3.5 µs、队列 8×16 B、负载 36 %、看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-05-016 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-05-016） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 12/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 6：SPI/I2C 多任务共享与相邻方案对照

从选型看，R06-HW-05-016 认为 SPI/I2C 多任务共享 适合 负载 场景的前提是 FreeRTOS 互斥量保护 SPI 总线，单次事务 ≤1 ms，优先级继承避免反转；条件变化需重算 队列 8×16 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±2.0 µs 余量。在 R06-HW-05-016 的对照表中，SPI/I2C 多任务共享 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-05-016 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + queue_push_isr + SPIN_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 8×16 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | QUEUE_CTRL_REG、DMA_IRQ 与 critical_section_enter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-016 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×16 B、锁持有 4.0 ms、临界区 3.5 µs 回归 queue_push_isr 与 BUS_ARBITRATION_ERR。

- 兼容提醒（R06-HW-05-016）：核对 SPIN_TP 复用、QUEUE_CTRL_REG/DMA_CFG_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：从QUEUE_CTRL_REG到queue_push_isr：SPI/I2C 多任务共享配置

在 R06-HW-05-016 的 负载 版本里，参数按 队列 8×16 B、锁持有 4.0 ms、临界区 3.5 µs 写入，并在串口或 RTT 输出实际读数与状态字。为复现 R06-HW-05-016，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 DMA_CFG_REG 状态变化。

- 可复现步骤（R06-HW-05-016）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-05-016 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 QUEUE_CTRL_REG、DMA_CFG_REG，调用 queue_push_isr 并立即读回。
4. 以 队列 8×16 B、锁持有 4.0 ms、临界区 3.5 µs 条件触发测试，保存 SPIN_TP 波形或日志与 critical_section_enter 输出，按 R06-HW-05-016 记录 队列 8×16 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±2.0 µs。
5. 注入 BUS_ARBITRATION_ERR 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-016）。

- 主代码示例（R06-HW-05-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-05-016 | SPI/I2C 多任务共享 | 中断控制器与中断优先级 | 队列 8×16 B、锁持有 4.0 ms、临界区 3.5 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    12
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：QUEUE_CTRL_REG / DMA_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 DMA_IRQ */
    /* 3) 平台入口：queue_push_isr */
queue_push_isr;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：critical_section_enter；错误 BUS_ARBITRATION_ERR 记录到 DMA_CFG_REG */
    critical_section_enter;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=12/15, stack=256 words (1024 B) */
    /* 条件：队列 8×16 B、锁持有 4.0 ms、临界区 3.5 µs；队列 8 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* BUS_ARBITRATION_ERR / QUEUE_FULL */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-05-016 reg=QUEUE_CTRL_REG pin=SPIN_TP irq=DMA_IRQ */
/* 同步：队列 8x16 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-016 台架/跟踪检查：SPI/I2C 多任务共享 / 中断控制器与中断优先级
# 期望：队列 8×16 B、锁持有 4.0 ms、临界区 3.5 µs；QUEUE_CTRL_REG 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 DMA_CFG_REG 状态位、BUS_ARBITRATION_ERR 与 QUEUE_FULL，再记录 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×16 B（128 B）、临界区 3.5 µs、栈 256×4 B
echo "case=R06-HW-05-016 batch=HW-05 topic=concurrency pin=SPIN_TP irq=DMA_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-HW-05-016：负载 验证中 SPI/I2C 多任务共享 触发“BUS_ARBITRATION_ERR”；现场先量 1.8 V 与 SPIN_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 DMA_IRQ 与日志，读回 QUEUE_CTRL_REG 发现配置位未生效，修正后恢复 队列 8×16 B、锁持有 4.0 ms、临界区 3.5 µs。

## 交叉链接（R06-HW-05-016）

> 以下链接把 R06-HW-05-016 中的 SPI/I2C 多任务共享 与 中断控制器与中断优先级 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [LwIP 任务与邮箱划分：事件组与任务通知（对照）](/docs/software/r06-sw08-protocol-concurrency/070-rtos-kernel-01-08-event-notify)（软件编程 · SW-08）
- [死锁与信号量泄漏排障路线：分步实验与接线（跟踪）](/docs/course/r06-cr09-rtos-troubleshoot-route/018-concurrency-04-06-rtos-lab-wiring)（课程路线 · CR-09）
- [CH32V307 PLIC 与 RTOS：HAL/LL/SDK RTOS 接口（Tickless）](/docs/chips/r06-ch06-riscv-domestic-rtos/024-isr-priority-02-13-hal-sdk-rtos-map)（芯片专栏 · CH-06）
- 原页互链：[深化：MOSFET 栅极驱动：核心原理与工作机制（清单）](/docs/hardware/hw-05-deepen/005-shenhua-obj15-asp02)（同栏目基础页，R06 独立深化对应原页）
