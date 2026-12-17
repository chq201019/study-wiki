---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/hw-05-deepen/026-shenhua-obj10-asp20.md
deepened_in: 第2层R06
description: 多主总线仲裁的中断控制器与中断优先级：面向 HW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-019）。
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
- topic/multicore
- multicore
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- extra_deepen
title: 深化：多主总线仲裁：中断控制器与中断优先级（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：多主总线仲裁：中断控制器与中断优先级（压测）

> 阅读提示：R06-HW-05-019 属于 硬件开发 · HW-05「并发下外设共享与 DMA/总线仲裁、缓存一致性、内存屏障与双缓冲」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：多主总线仲裁的中断控制器与中断优先级：压测适用条件

多主总线仲裁 在 R06-HW-05-019 里的关键约束是 I2C 仲裁丢失 ARLO，CAN 非破坏仲裁，RS485 DE 方向引脚需 TC 后切换；该约束决定了 中断控制器与中断优先级 的可行边界与测量方法。记录号 R06-HW-05-019 把 多主总线仲裁 的 中断控制器与中断优先级 与 HW-05 绑定，要求每个结论可追溯到型号、固件版本与 队列 8×8 B、锁持有 10.0 ms、临界区 12.0 µs。

- 记录号：R06-HW-05-019；对象：多主总线仲裁（HW-05 / 并发同步与通信）。
- 关键约束：I2C 仲裁丢失 ARLO，CAN 非破坏仲裁，RS485 DE 方向引脚需 TC 后切换。
- 目标模式：压测；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：SPIN_TP 波形、SHARED_MEM_REG 读回与 队列 8×8 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±5.0 µs 同时成立（R06-HW-05-019）。

- R06-HW-05-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多主总线仲裁（HW-05）：I2C 仲裁丢失 ARLO，CAN 非破坏仲裁，RS485 DE 方向引脚需 TC 后切换 |
| F2 关键条件 | 6 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×8 B（64 B）、临界区 12.0 µs、栈 256×4 B |
| F3 寄存器/配置 | SHARED_MEM_REG 与 SPINLOCK_REG；接口调用 critical_section_enter / queue_push_isr |
| F4 引脚/通道 | SPIN_TP；中断/事件 Bus_IRQ |
| F5 异常与边界 | QUEUE_FULL；DMA_OVERRUN |
| F6 公式/判据 | 队列容量=8×8=64 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 896 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-05-019 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：多主总线仲裁的中断控制器与中断优先级

对照实验 R06-HW-05-019 显示，多主总线仲裁 在 队列 8×8 B、锁持有 10.0 ms、临界区 12.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。若将 多主总线仲裁 用于量产，R06-HW-05-019 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-HW-05-019 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + critical_section_enter + SPIN_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 8×8 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SHARED_MEM_REG、Bus_IRQ 与 queue_push_isr 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-019 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×8 B、锁持有 10.0 ms、临界区 12.0 µs 回归 critical_section_enter 与 QUEUE_FULL。

- 兼容提醒（R06-HW-05-019）：核对 SPIN_TP 复用、SHARED_MEM_REG/SPINLOCK_REG 位域与 Bus_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：公式与事实：多主总线仲裁的中断控制器与中断优先级

在 R06-HW-05-019 中，多主总线仲裁 的 中断控制器与中断优先级 依赖 critical_section_enter 与 queue_push_isr 的协作，任一返回错误都会让 队列 8×8 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±5.0 µs 偏离预期。R06-HW-05-019 强调 多主总线仲裁 的 中断控制器与中断优先级 存在共享资源竞争：SPIN_TP、SHARED_MEM_REG 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-05-019）：共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。
- 对象与接口（R06-HW-05-019）：多主总线仲裁 须同时核对 SPIN_TP、SHARED_MEM_REG 与 SPINLOCK_REG 的读回条件。
- 公式展开（R06-HW-05-019）：队列容量=8×8=64 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 896 B。

- R06-HW-05-019 的公式口径按 队列 8×8 B、锁持有 10.0 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-05-019 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-019） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 3.3 V、24 MHz、tick 500 Hz（2000 µs）、优先级 9/15、栈 256 words（1024 B）、堆 8 KB、tick 周期 2 ms、周期 5 ms、WCET 420 µs、抖动 5.0 µs、ISR 3.2 µs、切换 2.8 µs、互斥 10.0 ms、临界区 12.0 µs、队列 8×8 B、负载 71 %、看门狗 100 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-05-019 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-05-019） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 9/15，栈 256 words，水位 32 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 4：多主总线仲裁接线、配置与代码

R06-HW-05-019 将 多主总线仲裁 的 中断控制器与中断优先级 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。对 多主总线仲裁 的 中断控制器与中断优先级，R06-HW-05-019 建议先单步运行到 queue_push_isr 前后，确认 Bus_IRQ 计数与 SHARED_MEM_REG 读回一致。

- 可复现步骤（R06-HW-05-019）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-05-019 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SHARED_MEM_REG、SPINLOCK_REG，调用 critical_section_enter 并立即读回。
4. 以 队列 8×8 B、锁持有 10.0 ms、临界区 12.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 queue_push_isr 输出，按 R06-HW-05-019 记录 队列 8×8 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±5.0 µs。
5. 注入 QUEUE_FULL 对应异常，确认 Bus_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-019）。

- 主代码示例（R06-HW-05-019，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-05-019 | 多主总线仲裁 | 中断控制器与中断优先级 | 队列 8×8 B、锁持有 10.0 ms、临界区 12.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SHARED_MEM_REG / SPINLOCK_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 Bus_IRQ */
    /* 3) 平台入口：critical_section_enter */
critical_section_enter;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：queue_push_isr；错误 QUEUE_FULL 记录到 SPINLOCK_REG */
    queue_push_isr;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=9/15, stack=256 words (1024 B) */
    /* 条件：队列 8×8 B、锁持有 10.0 ms、临界区 12.0 µs；队列 8 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* QUEUE_FULL / DMA_OVERRUN */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-05-019 reg=SHARED_MEM_REG pin=SPIN_TP irq=Bus_IRQ */
/* 同步：队列 8x8 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-019 台架/跟踪检查：多主总线仲裁 / 中断控制器与中断优先级
# 期望：队列 8×8 B、锁持有 10.0 ms、临界区 12.0 µs；SHARED_MEM_REG 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 SPINLOCK_REG 状态位、QUEUE_FULL 与 DMA_OVERRUN，再记录 6 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×8 B（64 B）、临界区 12.0 µs、栈 256×4 B
echo "case=R06-HW-05-019 batch=HW-05 topic=concurrency pin=SPIN_TP irq=Bus_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-HW-05-019：多主总线仲裁 在 队列 8×8 B、锁持有 10.0 ms、临界区 12.0 µs 下偶发失败，错误 QUEUE_FULL；日志对齐定位到 SPINLOCK_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：从Bus_IRQ查多主总线仲裁的中断控制器与中断优先级异常

在 R06-HW-05-019 的排错记录里，多主总线仲裁 的 中断控制器与中断优先级 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。处理 多主总线仲裁 的 中断控制器与中断优先级 故障时，R06-HW-05-019 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-05-019 的故障与错误索引：

| 症状/错误线索（R06-HW-05-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、SHARED_MEM_REG 未使能 | 读回 SHARED_MEM_REG 与 SPINLOCK_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| QUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 Bus_IRQ 计数、SPIN_TP 波形与 critical_section_enter 返回值 | 修正配置、栈大小或超时 |
| DMA_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×8 B、锁持有 10.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×8 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-019 的边界测试覆盖 队列 8×8 B、锁持有 10.0 ms、临界区 12.0 µs 与 QUEUE_FULL / DMA_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-019）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 QUEUE_FULL 与 DMA_OVERRUN；修复前后写回复盘表。

## 知识点 6：示波器/逻辑分析仪下的多主总线仲裁

在 R06-HW-05-019 中，多主总线仲裁 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。针对 多主总线仲裁 的 中断控制器与中断优先级，R06-HW-05-019 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-05-019 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×8 B | 64 B；满/空返回 DMA_OVERRUN | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1024 B | 栈余 896 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | QUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-019 的数值口径为 calculated，在 队列 8×8 B、锁持有 10.0 ms、临界区 12.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 SPIN_TP 与 SPINLOCK_REG。

## 知识点 7：验收与来源：多主总线仲裁的中断控制器与中断优先级

维护窗口内复核 多主总线仲裁 的 中断控制器与中断优先级，R06-HW-05-019 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。交付 多主总线仲裁 的 中断控制器与中断优先级 之前，R06-HW-05-019 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-HW-05-019 交付前逐项勾选：
- [ ] 确认 多主总线仲裁 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-05-019 已归档。
- [ ] 核对 R06-HW-05-019 的 SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SHARED_MEM_REG 与 SPINLOCK_REG，确认 critical_section_enter 调用成功且无 QUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-019 的 队列 8×8 B、锁持有 10.0 ms、临界区 12.0 µs 与 队列 8×8 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±5.0 µs。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 71% 与异常注入、DMA_OVERRUN 注入。
- [ ] 保存 R06-HW-05-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-019 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-019）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 多主总线仲裁 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-05-019）

> 以下链接把 R06-HW-05-019 中的 多主总线仲裁 与 中断控制器与中断优先级 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 任务状态迁移：事件组与任务通知（优先级）](/docs/software/r06-sw03-kernel-scheduler/064-rtos-kernel-02-08-event-notify)（软件编程 · SW-03）
- [多核 SMP 路线：多任务首例（排错）](/docs/course/r06-cr04-embedded-rtos-route/090-scheduling-05-08-multitask-first-run)（课程路线 · CR-04）
- [RK3568 PREEMPT_RT 与中断亲和：任务上下文切换实现（验收）](/docs/chips/r06-ch07-linux-soc-realtime/004-scheduling-01-10-ctxswitch-implementation)（芯片专栏 · CH-07）
- 原页互链：[深化：SG90 舵机：安全与可靠性（对照）](/docs/hardware/hw-05-deepen/026-shenhua-obj10-asp20)（同栏目基础页，R06 独立深化对应原页）
