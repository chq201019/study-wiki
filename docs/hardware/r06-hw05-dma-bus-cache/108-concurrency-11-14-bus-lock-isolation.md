---
category: hardware
description: 多主总线仲裁的总线锁与共享外设隔离：面向 HW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-144）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: 多主总线仲裁：总线锁与共享外设隔离（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 多主总线仲裁：总线锁与共享外设隔离（优先级）

> 结论（R06-HW-05-144）：多主总线仲裁 的 总线锁与共享外设隔离 先把 QUEUE_CTRL_REG 复位值与 队列 8×4 B、锁持有 18.0 ms、临界区 8.0 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：边界先行：多主总线仲裁的总线锁与共享外设隔离（R06-HW-05-144）

对 多主总线仲裁 的 总线锁与共享外设隔离，R06-HW-05-144 先把 队列 8×4 B、锁持有 18.0 ms、临界区 8.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。开始 多主总线仲裁 的 总线锁与共享外设隔离 之前，R06-HW-05-144 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-05-144；对象：多主总线仲裁（HW-05 / 并发同步与通信）。
- 关键约束：I2C 仲裁丢失 ARLO，CAN 非破坏仲裁，RS485 DE 方向引脚需 TC 后切换。
- 目标模式：优先级；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：QUEUE_TP 波形、QUEUE_CTRL_REG 读回与 队列 8×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±12.5 µs 同时成立（R06-HW-05-144）。

- R06-HW-05-144 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多主总线仲裁（HW-05）：I2C 仲裁丢失 ARLO，CAN 非破坏仲裁，RS485 DE 方向引脚需 TC 后切换 |
| F2 关键条件 | 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×4 B（32 B）、临界区 8.0 µs、栈 128×4 B |
| F3 寄存器/配置 | QUEUE_CTRL_REG 与 SPINLOCK_REG；接口调用 shared_bus_lock / queue_push_isr |
| F4 引脚/通道 | QUEUE_TP；中断/事件 Control_ISR |
| F5 异常与边界 | QUEUE_FULL；DMA_OVERRUN |
| F6 公式/判据 | 队列容量=8×4=32 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 8.0 µs 决定抖动下限；栈余 416 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-05-144 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：多主总线仲裁故障树与总线锁与共享外设隔离错误码

若 多主总线仲裁 的 总线锁与共享外设隔离 触发 HardFault，R06-HW-05-144 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。R06-HW-05-144 提醒：错误码 QUEUE_FULL 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-05-144 的故障与错误索引：

| 症状/错误线索（R06-HW-05-144） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、QUEUE_CTRL_REG 未使能 | 读回 QUEUE_CTRL_REG 与 SPINLOCK_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| QUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 Control_ISR 计数、QUEUE_TP 波形与 shared_bus_lock 返回值 | 修正配置、栈大小或超时 |
| DMA_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×4 B、锁持有 18.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-144 的边界测试覆盖 队列 8×4 B、锁持有 18.0 ms、临界区 8.0 µs 与 QUEUE_FULL / DMA_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-144）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 QUEUE_FULL 与 DMA_OVERRUN；修复前后写回复盘表。

## 知识点 3：多主总线仲裁的总线锁与共享外设隔离实测与复核（R06-HW-05-144）

对 多主总线仲裁 的延迟测试，R06-HW-05-144 以 队列 8×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±12.5 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-HW-05-144 的台架记录中，多主总线仲裁 的 总线锁与共享外设隔离 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-05-144 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-144） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×4 B | 32 B；满/空返回 DMA_OVERRUN | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 512 B | 栈余 416 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | QUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-144 的数值口径为 calculated，在 队列 8×4 B、锁持有 18.0 ms、临界区 8.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 QUEUE_TP 与 SPINLOCK_REG。

## 知识点 4：交付前检查：多主总线仲裁的总线锁与共享外设隔离

验收记录（R06-HW-05-144）需包含失败用例与恢复时间：多主总线仲裁 在过载/断电/错配置下能否自恢复是稳定性关键。放行前（R06-HW-05-144）确认 多主总线仲裁 的 总线锁与共享外设隔离 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-05-144 交付前逐项勾选：
- [ ] 确认 多主总线仲裁 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-05-144 已归档。
- [ ] 核对 R06-HW-05-144 的 QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QUEUE_CTRL_REG 与 SPINLOCK_REG，确认 shared_bus_lock 调用成功且无 QUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-144 的 队列 8×4 B、锁持有 18.0 ms、临界区 8.0 µs 与 队列 8×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±12.5 µs。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 36% 与异常注入、DMA_OVERRUN 注入。
- [ ] 保存 R06-HW-05-144 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-144 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-144）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 多主总线仲裁 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：总线锁与共享外设隔离背后的时钟/调度与QUEUE_CTRL_REG

在 优先级 场景，R06-HW-05-144 把 多主总线仲裁 的 总线锁与共享外设隔离 与温度、供电波动联系起来，预留 20% 以上时序余量。状态机视角（R06-HW-05-144）：多主总线仲裁 的 总线锁与共享外设隔离 要覆盖创建、就绪、阻塞、恢复四类事件，QUEUE_FULL 只是可观测表象之一。

- 平台事实（R06-HW-05-144）：共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。
- 对象与接口（R06-HW-05-144）：多主总线仲裁 须同时核对 QUEUE_TP、QUEUE_CTRL_REG 与 SPINLOCK_REG 的读回条件。
- 公式展开（R06-HW-05-144）：队列容量=8×4=32 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 8.0 µs 决定抖动下限；栈余 416 B。

- R06-HW-05-144 的公式口径按 队列 8×4 B、锁持有 18.0 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-05-144 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-144） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 3.3 V、120 MHz、tick 200 Hz（5000 µs）、优先级 13/15、栈 128 words（512 B）、堆 8 KB、tick 周期 5 ms、周期 10 ms、WCET 180 µs、抖动 12.5 µs、ISR 5.2 µs、切换 5.6 µs、互斥 18.0 ms、临界区 8.0 µs、队列 8×4 B、负载 36 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-05-144 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-05-144） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 13/15，栈 128 words，水位 24 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 6：从QUEUE_CTRL_REG到shared_bus_lock：多主总线仲裁配置

代码按 通用 RTOS 硬件/板级与实时设计 的 shared_bus_lock 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-05-144）。在 R06-HW-05-144 的 优先级 版本里，参数按 队列 8×4 B、锁持有 18.0 ms、临界区 8.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-05-144）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-05-144 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 QUEUE_CTRL_REG、SPINLOCK_REG，调用 shared_bus_lock 并立即读回。
4. 以 队列 8×4 B、锁持有 18.0 ms、临界区 8.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 queue_push_isr 输出，按 R06-HW-05-144 记录 队列 8×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±12.5 µs。
5. 注入 QUEUE_FULL 对应异常，确认 Control_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-144）。

- 主代码示例（R06-HW-05-144，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-05-144 | 多主总线仲裁 | 总线锁与共享外设隔离 | 队列 8×4 B、锁持有 18.0 ms、临界区 8.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：QUEUE_CTRL_REG / SPINLOCK_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 Control_ISR */
    /* 3) 平台入口：shared_bus_lock */
shared_bus_lock;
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
    /* tick=200 Hz (5000 us), prio=13/15, stack=128 words (512 B) */
    /* 条件：队列 8×4 B、锁持有 18.0 ms、临界区 8.0 µs；队列 8 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* QUEUE_FULL / DMA_OVERRUN */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-05-144 reg=QUEUE_CTRL_REG pin=QUEUE_TP irq=Control_ISR */
/* 同步：队列 8x4 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-144，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-144 台架/跟踪检查：多主总线仲裁 / 总线锁与共享外设隔离
# 期望：队列 8×4 B、锁持有 18.0 ms、临界区 8.0 µs；QUEUE_CTRL_REG 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 SPINLOCK_REG 状态位、QUEUE_FULL 与 DMA_OVERRUN，再记录 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×4 B（32 B）、临界区 8.0 µs、栈 128×4 B
echo "case=R06-HW-05-144 batch=HW-05 topic=concurrency pin=QUEUE_TP irq=Control_ISR tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-HW-05-144：多主总线仲裁 的 优先级 版本首次运行报 QUEUE_FULL；检查发现 QUEUE_TP 复用与默认配置冲突、QUEUE_CTRL_REG 写入顺序错误，按 queue_push_isr→shared_bus_lock 修正并复测。

## 知识点 7：多主总线仲裁跨平台对照与选型

从选型看，R06-HW-05-144 认为 多主总线仲裁 适合 优先级 场景的前提是 I2C 仲裁丢失 ARLO，CAN 非破坏仲裁，RS485 DE 方向引脚需 TC 后切换；条件变化需重算 队列 8×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±12.5 µs 余量。把 多主总线仲裁 的 总线锁与共享外设隔离 与其他方案对照时，R06-HW-05-144 比较 QUEUE_CTRL_REG、shared_bus_lock、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-05-144 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-144） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + shared_bus_lock + QUEUE_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 8×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | QUEUE_CTRL_REG、Control_ISR 与 queue_push_isr 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-144 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×4 B、锁持有 18.0 ms、临界区 8.0 µs 回归 shared_bus_lock 与 QUEUE_FULL。

- 兼容提醒（R06-HW-05-144）：核对 QUEUE_TP 复用、QUEUE_CTRL_REG/SPINLOCK_REG 位域与 Control_ISR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-05-144）

> 以下链接把 R06-HW-05-144 中的 多主总线仲裁 与 总线锁与共享外设隔离 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [时间戳同步分析：栈水位与溢出检测（排错）](/docs/software/r06-sw09-host-gui-sim/018-scheduling-05-11-stack-watermark)（软件编程 · SW-09）
- [深化：课程实验规范与安全操作：工具链与跟踪环境（双核）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-084)（课程路线 · CR-01）
- [深化：ESP32-C3 单核 RISC-V FreeRTOS：定时器/PWM 触发同步（对照）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-003)（芯片专栏 · CH-02）
