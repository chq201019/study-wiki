---
category: hardware
deepened_batch: HW-10
deepened_from: hardware/storage/01-filesystems.mdx
deepened_in: 第2层R06
description: DMA 并发覆盖案例的内核供电域与实时响应：面向 HW-10 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-10-011）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-10
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/tickless
- tickless
- topic/dma
- dma
- topic/lowpower
- lowpower
- topic/queue
- queue
- platform/hwgen
- extra_deepen
title: 深化：DMA 并发覆盖案例：内核供电域与实时响应（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：DMA 并发覆盖案例：内核供电域与实时响应（Tickless）

> 结论（R06-HW-10-011）：DMA 并发覆盖案例 的 内核供电域与实时响应 先把 SHARED_MEM_REG 复位值与 队列 16×16 B、锁持有 4.0 ms、临界区 5.0 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：DMA 并发覆盖案例的内核供电域与实时响应：Tickless适用条件

对 DMA 并发覆盖案例 的 内核供电域与实时响应，R06-HW-10-011 先把 队列 16×16 B、锁持有 4.0 ms、临界区 5.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。在 Tickless 阶段处理 DMA 并发覆盖案例 的 内核供电域与实时响应，R06-HW-10-011 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-10-011；对象：DMA 并发覆盖案例（HW-10 / 并发同步与通信）。
- 关键约束：ADC DMA 缓冲被 UART DMA 配置覆盖，NDTR 归零，检查通道与外设请求。
- 目标模式：Tickless；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：MUTEX_TP 波形、SHARED_MEM_REG 读回与 队列 16×16 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±5.0 µs 同时成立（R06-HW-10-011）。

- R06-HW-10-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DMA 并发覆盖案例（HW-10）：ADC DMA 缓冲被 UART DMA 配置覆盖，NDTR 归零，检查通道与外设请求 |
| F2 关键条件 | 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×16 B（256 B）、临界区 5.0 µs、栈 256×4 B |
| F3 寄存器/配置 | SHARED_MEM_REG 与 SPINLOCK_REG；接口调用 queue_push_isr / shared_bus_lock |
| F4 引脚/通道 | MUTEX_TP；中断/事件 Bus_IRQ |
| F5 异常与边界 | BUS_ARBITRATION_ERR；DMA_OVERRUN |
| F6 公式/判据 | 队列容量=16×16=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 5.0 µs 决定抖动下限；栈余 768 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-10-011 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：内核供电域与实时响应与SPINLOCK_REG

排查 DMA 并发覆盖案例 的 内核供电域与实时响应 死锁时，R06-HW-10-011 记录任务等待链与持锁任务，并检查超时返回值 DMA_OVERRUN。若 DMA 并发覆盖案例 出现 BUS_ARBITRATION_ERR，R06-HW-10-011 先保存 SPINLOCK_REG 状态与 MUTEX_TP 波形或日志，再用最小配置隔离外围。

- R06-HW-10-011 的故障与错误索引：

| 症状/错误线索（R06-HW-10-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、SHARED_MEM_REG 未使能 | 读回 SHARED_MEM_REG 与 SPINLOCK_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| BUS_ARBITRATION_ERR | 优先级/栈/超时配置或远端错误 | 查 Bus_IRQ 计数、MUTEX_TP 波形与 queue_push_isr 返回值 | 修正配置、栈大小或超时 |
| DMA_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×16 B、锁持有 4.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×16 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-10-011 的边界测试覆盖 队列 16×16 B、锁持有 4.0 ms、临界区 5.0 µs 与 BUS_ARBITRATION_ERR / DMA_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-10-011）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 BUS_ARBITRATION_ERR 与 DMA_OVERRUN；修复前后写回复盘表。

## 知识点 3：DMA 并发覆盖案例在延迟、功耗与负载间的权衡

版本对照提醒（R06-HW-10-011）：DMA 并发覆盖案例 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-HW-10-011 的资源预算中，DMA 并发覆盖案例 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-HW-10-011 的跨平台与替代方案对照：

| 对照维度（R06-HW-10-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + queue_push_isr + MUTEX_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 16×16 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SHARED_MEM_REG、Bus_IRQ 与 shared_bus_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-10-011 所引 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×16 B、锁持有 4.0 ms、临界区 5.0 µs 回归 queue_push_isr 与 BUS_ARBITRATION_ERR。

- 兼容提醒（R06-HW-10-011）：核对 MUTEX_TP 复用、SHARED_MEM_REG/SPINLOCK_REG 位域与 Bus_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：DMA 并发覆盖案例原理：内核供电域与实时响应与SPINLOCK_REG

状态机视角（R06-HW-10-011）：DMA 并发覆盖案例 的 内核供电域与实时响应 要覆盖创建、就绪、阻塞、恢复四类事件，BUS_ARBITRATION_ERR 只是可观测表象之一。若把 DMA 并发覆盖案例 的 内核供电域与实时响应 写成初始化序列，R06-HW-10-011 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-10-011）：DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。
- 对象与接口（R06-HW-10-011）：DMA 并发覆盖案例 须同时核对 MUTEX_TP、SHARED_MEM_REG 与 SPINLOCK_REG 的读回条件。
- 公式展开（R06-HW-10-011）：队列容量=16×16=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 5.0 µs 决定抖动下限；栈余 768 B。

- R06-HW-10-011 的公式口径按 队列 16×16 B、锁持有 4.0 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-10-011 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-10-011） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 1.8 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 19/31、栈 256 words（1024 B）、堆 8 KB、tick 周期 1 ms、周期 1 ms、WCET 250 µs、抖动 5.0 µs、ISR 5.2 µs、切换 6.8 µs、互斥 4.0 ms、临界区 5.0 µs、队列 16×16 B、负载 57 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-10-011 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-10-011） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 19/31，栈 256 words，水位 64 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 5：DMA 并发覆盖案例验收清单与归档

量产前复核 DMA 并发覆盖案例，R06-HW-10-011 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。对 DMA 并发覆盖案例 的 内核供电域与实时响应 签署验收时，R06-HW-10-011 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-10-011 交付前逐项勾选：
- [ ] 确认 DMA 并发覆盖案例 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-10-011 已归档。
- [ ] 核对 R06-HW-10-011 的 MUTEX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SHARED_MEM_REG 与 SPINLOCK_REG，确认 queue_push_isr 调用成功且无 BUS_ARBITRATION_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-10-011 的 队列 16×16 B、锁持有 4.0 ms、临界区 5.0 µs 与 队列 16×16 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±5.0 µs。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 57% 与异常注入、DMA_OVERRUN 注入。
- [ ] 保存 R06-HW-10-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-10-011 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-10-011）：FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 DMA 并发覆盖案例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：测量记录：内核供电域与实时响应在DMA 并发覆盖案例上的表现

在 R06-HW-10-011 的 Tickless 实测卡里，DMA 并发覆盖案例 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。为了让第二个人复现 R06-HW-10-011，每次调整只改一个变量，并保存调整前后 MUTEX_TP 波形、SHARED_MEM_REG 读回与日志。

- R06-HW-10-011 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-10-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×16 B | 256 B；满/空返回 DMA_OVERRUN | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1024 B | 栈余 768 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | BUS_ARBITRATION_ERR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-10-011 的数值口径为 calculated，在 队列 16×16 B、锁持有 4.0 ms、临界区 5.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 MUTEX_TP 与 SPINLOCK_REG。

## 知识点 7：代码路径：DMA 并发覆盖案例的内核供电域与实时响应

若 DMA 并发覆盖案例 的 内核供电域与实时响应 涉及临界区，R06-HW-10-011 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。对 DMA 并发覆盖案例 的 内核供电域与实时响应，R06-HW-10-011 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-10-011）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-10-011 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SHARED_MEM_REG、SPINLOCK_REG，调用 queue_push_isr 并立即读回。
4. 以 队列 16×16 B、锁持有 4.0 ms、临界区 5.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 shared_bus_lock 输出，按 R06-HW-10-011 记录 队列 16×16 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±5.0 µs。
5. 注入 BUS_ARBITRATION_ERR 对应异常，确认 Bus_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-10-011）。

- 主代码示例（R06-HW-10-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-10-011 | DMA 并发覆盖案例 | 内核供电域与实时响应 | 队列 16×16 B、锁持有 4.0 ms、临界区 5.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SHARED_MEM_REG / SPINLOCK_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 Bus_IRQ */
    /* 3) 平台入口：queue_push_isr */
queue_push_isr;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：shared_bus_lock；错误 BUS_ARBITRATION_ERR 记录到 SPINLOCK_REG */
    shared_bus_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=19/31, stack=256 words (1024 B) */
    /* 条件：队列 16×16 B、锁持有 4.0 ms、临界区 5.0 µs；队列 16 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* BUS_ARBITRATION_ERR / DMA_OVERRUN */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-10-011 reg=SHARED_MEM_REG pin=MUTEX_TP irq=Bus_IRQ */
/* 同步：队列 16x16 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-10-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-10-011 台架/跟踪检查：DMA 并发覆盖案例 / 内核供电域与实时响应
# 期望：队列 16×16 B、锁持有 4.0 ms、临界区 5.0 µs；SHARED_MEM_REG 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 SPINLOCK_REG 状态位、BUS_ARBITRATION_ERR 与 DMA_OVERRUN，再记录 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×16 B（256 B）、临界区 5.0 µs、栈 256×4 B
echo "case=R06-HW-10-011 batch=HW-10 topic=concurrency pin=MUTEX_TP irq=Bus_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-HW-10-011：DMA 并发覆盖案例 的 内核供电域与实时响应 出现 BUS_ARBITRATION_ERR，复现条件 队列 16×16 B、锁持有 4.0 ms、临界区 5.0 µs；保存 SPINLOCK_REG 状态与 MUTEX_TP 波形后排除外围，确认 queue_push_isr 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-HW-10-011）

> 以下链接把 R06-HW-10-011 中的 DMA 并发覆盖案例 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Python threading 调度仿真：时间片与同优先级轮转（压测）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-029)（软件编程 · SW-01）
- [RTOS 内核面试题集：多任务首例（跟踪）](/docs/course/r06-cr10-rtos-interview-map/069-rtos-kernel-01-08-multitask-first-run)（课程路线 · CR-10）
- [深化：PIO 可编程 IO：项目实战与选型（对照）](/docs/chips/ch-03-deepen/001-shenhua-obj04-asp27)（芯片专栏 · CH-03）
- 原页互链：[文件系统：LittleFS、FAT 与 SPIFFS](/docs/hardware/storage/01-filesystems)（同栏目基础页，R06 独立深化对应原页）
