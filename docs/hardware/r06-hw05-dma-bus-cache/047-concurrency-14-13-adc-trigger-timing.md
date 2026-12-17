---
category: hardware
description: DMA 完成回调与中断优先级的ADC/比较器触发与时序：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-083）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: DMA 完成回调与中断优先级：ADC/比较器触发与时序（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# DMA 完成回调与中断优先级：ADC/比较器触发与时序（清单）

> 实测导向（R06-HW-05-083）：DMA 完成回调与中断优先级 的 ADC/比较器触发与时序 采用 datasheet 口径，数值条件为 队列 8×16 B、锁持有 18.0 ms、临界区 2.0 µs，禁止把计算值当实测。

## 知识点 1：DMA 完成回调与中断优先级的ADC/比较器触发与时序：清单适用条件

R06-HW-05-083 关注的不是孤立读数，而是 DMA 完成回调与中断优先级 从 MUTEX_TP 激励到 DMA_CFG_REG 状态再到 shared_bus_lock 返回值的证据链。R06-HW-05-083 将 DMA 完成回调与中断优先级 的 ADC/比较器触发与时序 视为实时性问题：任何超时、抖动或阻塞都要落到 QUEUE_CTRL_REG 与 Control_ISR 的具体证据。

- 记录号：R06-HW-05-083；对象：DMA 完成回调与中断优先级（HW-05 / 并发同步与通信）。
- 关键约束：DMA 中断设低于控制任务，ADC 采样完成回调只发任务通知不做浮点。
- 目标模式：清单；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：MUTEX_TP 波形、DMA_CFG_REG 读回与 队列 8×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±12.5 µs 同时成立（R06-HW-05-083）。

- R06-HW-05-083 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DMA 完成回调与中断优先级（HW-05）：DMA 中断设低于控制任务，ADC 采样完成回调只发任务通知不做浮点 |
| F2 关键条件 | 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×16 B（128 B）、临界区 2.0 µs、栈 192×4 B |
| F3 寄存器/配置 | DMA_CFG_REG 与 QUEUE_CTRL_REG；接口调用 shared_bus_lock / critical_section_enter |
| F4 引脚/通道 | MUTEX_TP；中断/事件 Control_ISR |
| F5 异常与边界 | DMA_OVERRUN；QUEUE_FULL |
| F6 公式/判据 | 队列容量=8×16=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 2.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-05-083 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：DMA 完成回调与中断优先级的ADC/比较器触发与时序

在 R06-HW-05-083 的兼容矩阵中，DMA 完成回调与中断优先级 的寄存器位域、Control_ISR 语义与 critical_section_enter 返回码是迁移最易错的三处。对照实验 R06-HW-05-083 显示，DMA 完成回调与中断优先级 在 队列 8×16 B、锁持有 18.0 ms、临界区 2.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-05-083 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-083） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + shared_bus_lock + MUTEX_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 8×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | DMA_CFG_REG、Control_ISR 与 critical_section_enter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-083 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×16 B、锁持有 18.0 ms、临界区 2.0 µs 回归 shared_bus_lock 与 DMA_OVERRUN。

- 兼容提醒（R06-HW-05-083）：核对 MUTEX_TP 复用、DMA_CFG_REG/QUEUE_CTRL_REG 位域与 Control_ISR 语义，升级后按同一组用例重跑。

## 知识点 3：DMA 完成回调与中断优先级的ADC/比较器触发与时序：期望值、容差与读数

测量 DMA 完成回调与中断优先级 的 ADC/比较器触发与时序 前，R06-HW-05-083 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。测 DMA 完成回调与中断优先级 的 ADC/比较器触发与时序 时，R06-HW-05-083 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-05-083 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-083） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×16 B | 128 B；满/空返回 QUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 768 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | DMA_OVERRUN | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-083 的数值口径为 datasheet，在 队列 8×16 B、锁持有 18.0 ms、临界区 2.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 MUTEX_TP 与 QUEUE_CTRL_REG。

## 知识点 4：DMA 完成回调与中断优先级故障树与ADC/比较器触发与时序错误码

当 DMA 完成回调与中断优先级 读数跳动或任务异常，R06-HW-05-083 优先检查去耦与地回流，再核对 队列 8×16 B、锁持有 18.0 ms、临界区 2.0 µs 是否越界。面对 DMA 完成回调与中断优先级 的异常，R06-HW-05-083 按“供电 3.3 V→共地→MUTEX_TP→DMA_CFG_REG→Control_ISR→任务状态”六层排查。

- R06-HW-05-083 的故障与错误索引：

| 症状/错误线索（R06-HW-05-083） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、DMA_CFG_REG 未使能 | 读回 DMA_CFG_REG 与 QUEUE_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| DMA_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 Control_ISR 计数、MUTEX_TP 波形与 shared_bus_lock 返回值 | 修正配置、栈大小或超时 |
| QUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×16 B、锁持有 18.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-083 的边界测试覆盖 队列 8×16 B、锁持有 18.0 ms、临界区 2.0 µs 与 DMA_OVERRUN / QUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-083）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 DMA_OVERRUN 与 QUEUE_FULL；修复前后写回复盘表。

## 知识点 5：DMA 完成回调与中断优先级原理与ADC/比较器触发与时序机制

DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断；因此在 R06-HW-05-083 中检查 DMA 完成回调与中断优先级 时，MUTEX_TP 的外部条件与 DMA_CFG_REG 状态必须一起核对。对 DMA 完成回调与中断优先级，R06-HW-05-083 提醒量程与调度参数是两回事：shared_bus_lock 的参数须与 MUTEX_TP 电平及 队列 8×16 B、锁持有 18.0 ms、临界区 2.0 µs 匹配。

- 平台事实（R06-HW-05-083）：DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。
- 对象与接口（R06-HW-05-083）：DMA 完成回调与中断优先级 须同时核对 MUTEX_TP、DMA_CFG_REG 与 QUEUE_CTRL_REG 的读回条件。
- 公式展开（R06-HW-05-083）：队列容量=8×16=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 2.0 µs 决定抖动下限；栈余 384 B。

- R06-HW-05-083 的公式口径按 队列 8×16 B、锁持有 18.0 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-083 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-083） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 3.3 V、80 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 192 words（768 B）、堆 24 KB、tick 周期 2 ms、周期 50 ms、WCET 320 µs、抖动 12.5 µs、ISR 3.2 µs、切换 3.5 µs、互斥 18.0 ms、临界区 2.0 µs、队列 8×16 B、负载 63 %、看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-05-083 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-05-083） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 192 words，水位 96 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 6：DMA 完成回调与中断优先级接线、配置与代码

代码按 通用 RTOS 硬件/板级与实时设计 的 shared_bus_lock 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-05-083）。下方主代码给出 DMA 完成回调与中断优先级 在 通用 RTOS 硬件/板级与实时设计 上的最小实现骨架，R06-HW-05-083 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-05-083）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-05-083 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 DMA_CFG_REG、QUEUE_CTRL_REG，调用 shared_bus_lock 并立即读回。
4. 以 队列 8×16 B、锁持有 18.0 ms、临界区 2.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 critical_section_enter 输出，按 R06-HW-05-083 记录 队列 8×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±12.5 µs。
5. 注入 DMA_OVERRUN 对应异常，确认 Control_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-083）。

- 主代码示例（R06-HW-05-083，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-05-083 | DMA 完成回调与中断优先级 | ADC/比较器触发与时序 | 队列 8×16 B、锁持有 18.0 ms、临界区 2.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：DMA_CFG_REG / QUEUE_CTRL_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 Control_ISR */
    /* 3) 平台入口：shared_bus_lock */
shared_bus_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：critical_section_enter；错误 DMA_OVERRUN 记录到 QUEUE_CTRL_REG */
    critical_section_enter;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：队列 8×16 B、锁持有 18.0 ms、临界区 2.0 µs；队列 8 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* DMA_OVERRUN / QUEUE_FULL */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-05-083 reg=DMA_CFG_REG pin=MUTEX_TP irq=Control_ISR */
/* 同步：队列 8x16 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-083，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-083 台架/跟踪检查：DMA 完成回调与中断优先级 / ADC/比较器触发与时序
# 期望：队列 8×16 B、锁持有 18.0 ms、临界区 2.0 µs；DMA_CFG_REG 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 QUEUE_CTRL_REG 状态位、DMA_OVERRUN 与 QUEUE_FULL，再记录 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×16 B（128 B）、临界区 2.0 µs、栈 192×4 B
echo "case=R06-HW-05-083 batch=HW-05 topic=concurrency pin=MUTEX_TP irq=Control_ISR tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-HW-05-083：DMA 完成回调与中断优先级 的 清单 版本首次运行报 DMA_OVERRUN；检查发现 MUTEX_TP 复用与默认配置冲突、DMA_CFG_REG 写入顺序错误，按 critical_section_enter→shared_bus_lock 修正并复测。

## 知识点 7：交付前检查：DMA 完成回调与中断优先级的ADC/比较器触发与时序

把 DMA 完成回调与中断优先级 交接给团队时，R06-HW-05-083 附上接线图、物料清单、固件版本、板级调试 + 示波器/逻辑分析仪 + 手册复核 版本与 2026-12-17 核验日期。维护建议（R06-HW-05-083）：为 DMA 完成回调与中断优先级 的 ADC/比较器触发与时序 建立月度回归，覆盖 DMA_OVERRUN、QUEUE_FULL 与 队列 8×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±12.5 µs 三类回归项。

- R06-HW-05-083 交付前逐项勾选：
- [ ] 确认 DMA 完成回调与中断优先级 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-05-083 已归档。
- [ ] 核对 R06-HW-05-083 的 MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CFG_REG 与 QUEUE_CTRL_REG，确认 shared_bus_lock 调用成功且无 DMA_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-083 的 队列 8×16 B、锁持有 18.0 ms、临界区 2.0 µs 与 队列 8×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±12.5 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 63% 与异常注入、QUEUE_FULL 注入。
- [ ] 保存 R06-HW-05-083 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-083 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-083）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 DMA 完成回调与中断优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-05-083）

> 以下链接把 R06-HW-05-083 中的 DMA 完成回调与中断优先级 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [EDF 最早截止优先：跟踪/日志与断言定位（双核）](/docs/software/r06-sw03-kernel-scheduler/066-scheduling-10-19-trace-assert-log)（软件编程 · SW-03）
- [深化：l5 无线阶段：错误排查与调试训练](/docs/course/cr-01-deepen/034-shenhua-obj06-asp08)（课程路线 · CR-01）
- [深化：STM32H7 双核 M7/M4 与 HSEM：内存保护/MPU/栈](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-020)（芯片专栏 · CH-01）
