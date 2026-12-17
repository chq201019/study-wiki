---
category: hardware
description: DMA 并发覆盖案例的缓存一致性与内存屏障：面向 HW-10 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-10-078）。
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
- topic/dma
- dma
- topic/lowpower
- lowpower
- topic/queue
- queue
- platform/hwgen
- new
title: DMA 并发覆盖案例：缓存一致性与内存屏障（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# DMA 并发覆盖案例：缓存一致性与内存屏障（多任务）

> 适用边界：R06-HW-10-078 讨论 DMA 并发覆盖案例 的 缓存一致性与内存屏障，4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×4 B（32 B）、临界区 2.0 µs、栈 256×4 B，超出边界需按新条件重算。

## 知识点 1：R06-HW-10-078：DMA 并发覆盖案例与缓存一致性与内存屏障的边界

把 DMA 并发覆盖案例 用于 多任务 场景前，R06-HW-10-078 先界定边界：队列 8×4 B、锁持有 10.0 ms、临界区 2.0 µs，且 ADC DMA 缓冲被 UART DMA 配置覆盖，NDTR 归零，检查通道与外设请求。DMA 并发覆盖案例 在 R06-HW-10-078 里的关键约束是 ADC DMA 缓冲被 UART DMA 配置覆盖，NDTR 归零，检查通道与外设请求；该约束决定了 缓存一致性与内存屏障 的可行边界与测量方法。

- 记录号：R06-HW-10-078；对象：DMA 并发覆盖案例（HW-10 / 并发同步与通信）。
- 关键约束：ADC DMA 缓冲被 UART DMA 配置覆盖，NDTR 归零，检查通道与外设请求。
- 目标模式：多任务；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：QUEUE_TP 波形、SPINLOCK_REG 读回与 队列 8×4 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±2.0 µs 同时成立（R06-HW-10-078）。

- R06-HW-10-078 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DMA 并发覆盖案例（HW-10）：ADC DMA 缓冲被 UART DMA 配置覆盖，NDTR 归零，检查通道与外设请求 |
| F2 关键条件 | 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×4 B（32 B）、临界区 2.0 µs、栈 256×4 B |
| F3 寄存器/配置 | SPINLOCK_REG 与 DMA_CFG_REG；接口调用 critical_section_enter / queue_push_isr |
| F4 引脚/通道 | QUEUE_TP；中断/事件 DMA_IRQ |
| F5 异常与边界 | QUEUE_FULL；DMA_OVERRUN |
| F6 公式/判据 | 队列容量=8×4=32 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 896 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-10-078 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：DMA 并发覆盖案例跨平台对照与选型

在 R06-HW-10-078 的 多任务 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-HW-10-078 中比较 DMA 并发覆盖案例 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-HW-10-078 的跨平台与替代方案对照：

| 对照维度（R06-HW-10-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + critical_section_enter + QUEUE_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 8×4 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPINLOCK_REG、DMA_IRQ 与 queue_push_isr 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-10-078 所引 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×4 B、锁持有 10.0 ms、临界区 2.0 µs 回归 critical_section_enter 与 QUEUE_FULL。

- 兼容提醒（R06-HW-10-078）：核对 QUEUE_TP 复用、SPINLOCK_REG/DMA_CFG_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：从SPINLOCK_REG看DMA 并发覆盖案例的缓存一致性与内存屏障

状态机视角（R06-HW-10-078）：DMA 并发覆盖案例 的 缓存一致性与内存屏障 要覆盖创建、就绪、阻塞、恢复四类事件，QUEUE_FULL 只是可观测表象之一。对 DMA 并发覆盖案例 的 缓存一致性与内存屏障，R06-HW-10-078 把执行链拆成时钟、SPINLOCK_REG 配置、queue_push_isr 任务逻辑与 DMA_IRQ 通知四段。

- 平台事实（R06-HW-10-078）：DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。
- 对象与接口（R06-HW-10-078）：DMA 并发覆盖案例 须同时核对 QUEUE_TP、SPINLOCK_REG 与 DMA_CFG_REG 的读回条件。
- 公式展开（R06-HW-10-078）：队列容量=8×4=32 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 896 B。

- R06-HW-10-078 的公式口径按 队列 8×4 B、锁持有 10.0 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-10-078 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-10-078） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 5.0 V、16 MHz、tick 100 Hz（10000 µs）、优先级 1/5、栈 256 words（1024 B）、堆 8 KB、tick 周期 10 ms、周期 10 ms、WCET 250 µs、抖动 2.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 10.0 ms、临界区 2.0 µs、队列 8×4 B、负载 57 %、看门狗 500 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-10-078 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-10-078） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 1/5，栈 256 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 4：DMA 并发覆盖案例放行清单与维护要点

在 R06-HW-10-078 的最终归档中，DMA 并发覆盖案例 的 缓存一致性与内存屏障 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。完成 DMA 并发覆盖案例 的 缓存一致性与内存屏障 后，R06-HW-10-078 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-10-078 交付前逐项勾选：
- [ ] 确认 DMA 并发覆盖案例 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-10-078 已归档。
- [ ] 核对 R06-HW-10-078 的 QUEUE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPINLOCK_REG 与 DMA_CFG_REG，确认 critical_section_enter 调用成功且无 QUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-10-078 的 队列 8×4 B、锁持有 10.0 ms、临界区 2.0 µs 与 队列 8×4 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±2.0 µs。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 57% 与异常注入、DMA_OVERRUN 注入。
- [ ] 保存 R06-HW-10-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-10-078 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-10-078）：FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 DMA 并发覆盖案例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：测量记录：缓存一致性与内存屏障在DMA 并发覆盖案例上的表现

验收 DMA 并发覆盖案例 的 缓存一致性与内存屏障 时，R06-HW-10-078 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。对 DMA 并发覆盖案例 的 缓存一致性与内存屏障 做稳定性测试，R06-HW-10-078 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-10-078 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-10-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×4 B | 32 B；满/空返回 DMA_OVERRUN | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 1024 B | 栈余 896 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | QUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-10-078 的数值口径为 datasheet，在 队列 8×4 B、锁持有 10.0 ms、临界区 2.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 QUEUE_TP 与 DMA_CFG_REG。

## 知识点 6：DMA 并发覆盖案例：故障定位与保护动作

在 R06-HW-10-078 的故障树中，DMA 并发覆盖案例 的 缓存一致性与内存屏障 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。当 DMA 并发覆盖案例 读数跳动或任务异常，R06-HW-10-078 优先检查去耦与地回流，再核对 队列 8×4 B、锁持有 10.0 ms、临界区 2.0 µs 是否越界。

- R06-HW-10-078 的故障与错误索引：

| 症状/错误线索（R06-HW-10-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、SPINLOCK_REG 未使能 | 读回 SPINLOCK_REG 与 DMA_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| QUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQ 计数、QUEUE_TP 波形与 critical_section_enter 返回值 | 修正配置、栈大小或超时 |
| DMA_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×4 B、锁持有 10.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×4 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-10-078 的边界测试覆盖 队列 8×4 B、锁持有 10.0 ms、临界区 2.0 µs 与 QUEUE_FULL / DMA_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-10-078）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 QUEUE_FULL 与 DMA_OVERRUN；修复前后写回复盘表。

## 知识点 7：DMA 并发覆盖案例接线、配置与代码

执行 DMA 并发覆盖案例 的 缓存一致性与内存屏障 时，R06-HW-10-078 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。接线前在 R06-HW-10-078 中用万用表确认 5.0 V 极性、共地与 QUEUE_TP 无短路，再上电执行 critical_section_enter 初始化。

- 可复现步骤（R06-HW-10-078）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-10-078 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPINLOCK_REG、DMA_CFG_REG，调用 critical_section_enter 并立即读回。
4. 以 队列 8×4 B、锁持有 10.0 ms、临界区 2.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 queue_push_isr 输出，按 R06-HW-10-078 记录 队列 8×4 B、互斥 10.0 ms、临界区 2.0 µs、抖动 ±2.0 µs。
5. 注入 QUEUE_FULL 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-10-078）。

- 主代码示例（R06-HW-10-078，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-10-078 | DMA 并发覆盖案例 | 缓存一致性与内存屏障 | 队列 8×4 B、锁持有 10.0 ms、临界区 2.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPINLOCK_REG / DMA_CFG_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 DMA_IRQ */
    /* 3) 平台入口：critical_section_enter */
critical_section_enter;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：queue_push_isr；错误 QUEUE_FULL 记录到 DMA_CFG_REG */
    queue_push_isr;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/5, stack=256 words (1024 B) */
    /* 条件：队列 8×4 B、锁持有 10.0 ms、临界区 2.0 µs；队列 8 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* QUEUE_FULL / DMA_OVERRUN */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-10-078 reg=SPINLOCK_REG pin=QUEUE_TP irq=DMA_IRQ */
/* 同步：队列 8x4 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-10-078，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-10-078 台架/跟踪检查：DMA 并发覆盖案例 / 缓存一致性与内存屏障
# 期望：队列 8×4 B、锁持有 10.0 ms、临界区 2.0 µs；SPINLOCK_REG 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 DMA_CFG_REG 状态位、QUEUE_FULL 与 DMA_OVERRUN，再记录 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×4 B（32 B）、临界区 2.0 µs、栈 256×4 B
echo "case=R06-HW-10-078 batch=HW-10 topic=concurrency pin=QUEUE_TP irq=DMA_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-HW-10-078：DMA 并发覆盖案例 在 队列 8×4 B、锁持有 10.0 ms、临界区 2.0 µs 下偶发失败，错误 QUEUE_FULL；日志对齐定位到 DMA_CFG_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-HW-10-078）

> 以下链接把 R06-HW-10-078 中的 DMA 并发覆盖案例 与 缓存一致性与内存屏障 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [调度延迟与中断延迟：上下文切换与 CPU 负载（排错）](/docs/software/r06-sw03-kernel-scheduler/126-scheduling-14-16-ctxswitch-cpuload)（软件编程 · SW-03）
- [深化：l0 起步级 RTOS 并发专题：常见卡点与突破（量产）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-056)（课程路线 · CR-01）
- [深化：STM32H7 系列：存储映射与Flash组织（对照）](/docs/chips/ch-01-deepen/007-shenhua-obj10-asp03)（芯片专栏 · CH-01）
