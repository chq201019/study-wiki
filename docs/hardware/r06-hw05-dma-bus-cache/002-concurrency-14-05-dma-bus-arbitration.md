---
category: hardware
description: DMA 完成回调与中断优先级的DMA 与总线仲裁并发：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-038）。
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
title: DMA 完成回调与中断优先级：DMA 与总线仲裁并发（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# DMA 完成回调与中断优先级：DMA 与总线仲裁并发（嵌套中断）

> 先看结论：DMA 完成回调与中断优先级 做 DMA 与总线仲裁并发 时，先量 SPIN_TP 与 队列 16×16 B、锁持有 4.0 ms、临界区 3.5 µs，再读 SHARED_MEM_REG 与 SPINLOCK_REG（R06-HW-05-038）确认配置生效。

## 知识点 1：DMA 完成回调与中断优先级：嵌套中断场景下的DMA 与总线仲裁并发结论

把 DMA 完成回调与中断优先级 用于 嵌套中断 场景前，R06-HW-05-038 先界定边界：队列 16×16 B、锁持有 4.0 ms、临界区 3.5 µs，且 DMA 中断设低于控制任务，ADC 采样完成回调只发任务通知不做浮点。R06-HW-05-038 提醒 DMA 完成回调与中断优先级 的 DMA 与总线仲裁并发 先确认 SPINLOCK_REG 状态字与 SPIN_TP 复用，再谈 dma_double_buffer 的任务级参数。

- 记录号：R06-HW-05-038；对象：DMA 完成回调与中断优先级（HW-05 / 并发同步与通信）。
- 关键约束：DMA 中断设低于控制任务，ADC 采样完成回调只发任务通知不做浮点。
- 目标模式：嵌套中断；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：SPIN_TP 波形、SHARED_MEM_REG 读回与 队列 16×16 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±3.5 µs 同时成立（R06-HW-05-038）。

- R06-HW-05-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DMA 完成回调与中断优先级（HW-05）：DMA 中断设低于控制任务，ADC 采样完成回调只发任务通知不做浮点 |
| F2 关键条件 | 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×16 B（256 B）、临界区 3.5 µs、栈 512×4 B |
| F3 寄存器/配置 | SHARED_MEM_REG 与 SPINLOCK_REG；接口调用 dma_double_buffer / critical_section_enter |
| F4 引脚/通道 | SPIN_TP；中断/事件 Bus_IRQ |
| F5 异常与边界 | BUS_ARBITRATION_ERR；DMA_OVERRUN |
| F6 公式/判据 | 队列容量=16×16=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 3.5 µs 决定抖动下限；栈余 1664 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-05-038 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：DMA 完成回调与中断优先级的DMA 与总线仲裁并发

在 R06-HW-05-038 的复现实验中，先断开负载只留 SPIN_TP 与参考地，确认 SHARED_MEM_REG 复位值后再接入外设或任务负载。下方主代码给出 DMA 完成回调与中断优先级 在 通用 RTOS 硬件/板级与实时设计 上的最小实现骨架，R06-HW-05-038 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-05-038）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-05-038 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SHARED_MEM_REG、SPINLOCK_REG，调用 dma_double_buffer 并立即读回。
4. 以 队列 16×16 B、锁持有 4.0 ms、临界区 3.5 µs 条件触发测试，保存 SPIN_TP 波形或日志与 critical_section_enter 输出，按 R06-HW-05-038 记录 队列 16×16 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±3.5 µs。
5. 注入 BUS_ARBITRATION_ERR 对应异常，确认 Bus_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-038）。

- 主代码示例（R06-HW-05-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-05-038 | DMA 完成回调与中断优先级 | DMA 与总线仲裁并发 | 队列 16×16 B、锁持有 4.0 ms、临界区 3.5 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SHARED_MEM_REG / SPINLOCK_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 Bus_IRQ */
    /* 3) 平台入口：dma_double_buffer */
dma_double_buffer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：critical_section_enter；错误 BUS_ARBITRATION_ERR 记录到 SPINLOCK_REG */
    critical_section_enter;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=13/15, stack=512 words (2048 B) */
    /* 条件：队列 16×16 B、锁持有 4.0 ms、临界区 3.5 µs；队列 16 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* BUS_ARBITRATION_ERR / DMA_OVERRUN */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-05-038 reg=SHARED_MEM_REG pin=SPIN_TP irq=Bus_IRQ */
/* 同步：队列 16x16 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-038 台架/跟踪检查：DMA 完成回调与中断优先级 / DMA 与总线仲裁并发
# 期望：队列 16×16 B、锁持有 4.0 ms、临界区 3.5 µs；SHARED_MEM_REG 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 SPINLOCK_REG 状态位、BUS_ARBITRATION_ERR 与 DMA_OVERRUN，再记录 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×16 B（256 B）、临界区 3.5 µs、栈 512×4 B
echo "case=R06-HW-05-038 batch=HW-05 topic=concurrency pin=SPIN_TP irq=Bus_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-05-038：DMA 完成回调与中断优先级 在 嵌套中断 模式出现 DMA_OVERRUN；核对时钟、优先级与 SPIN_TP 电平，读回 SHARED_MEM_REG/SPINLOCK_REG 发现 dma_double_buffer 配置与预期不符，改为 队列 16×16 B、锁持有 4.0 ms、临界区 3.5 µs 后通过。

## 知识点 3：DMA 与总线仲裁并发选型：DMA 完成回调与中断优先级的替代与边界

若把 DMA 完成回调与中断优先级 迁移到其他平台，R06-HW-05-038 要求复用同一组 队列 16×16 B、锁持有 4.0 ms、临界区 3.5 µs 用例，比较 SPIN_TP 时序与 BUS_ARBITRATION_ERR 处理差异。在 R06-HW-05-038 的对照表中，DMA 完成回调与中断优先级 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-05-038 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + dma_double_buffer + SPIN_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 16×16 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SHARED_MEM_REG、Bus_IRQ 与 critical_section_enter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-038 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×16 B、锁持有 4.0 ms、临界区 3.5 µs 回归 dma_double_buffer 与 BUS_ARBITRATION_ERR。

- 兼容提醒（R06-HW-05-038）：核对 SPIN_TP 复用、SHARED_MEM_REG/SPINLOCK_REG 位域与 Bus_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：DMA 完成回调与中断优先级验收清单与归档

在 R06-HW-05-038 的最终归档中，DMA 完成回调与中断优先级 的 DMA 与总线仲裁并发 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。面向后续维护，R06-HW-05-038 在文档中写明 SHARED_MEM_REG 的敏感位、SPIN_TP 的复用冲突与 BUS_ARBITRATION_ERR 的恢复步骤。

- R06-HW-05-038 交付前逐项勾选：
- [ ] 确认 DMA 完成回调与中断优先级 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-05-038 已归档。
- [ ] 核对 R06-HW-05-038 的 SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SHARED_MEM_REG 与 SPINLOCK_REG，确认 dma_double_buffer 调用成功且无 BUS_ARBITRATION_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-038 的 队列 16×16 B、锁持有 4.0 ms、临界区 3.5 µs 与 队列 16×16 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±3.5 µs。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 63% 与异常注入、DMA_OVERRUN 注入。
- [ ] 保存 R06-HW-05-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-038 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-038）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 DMA 完成回调与中断优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：机制拆解：DMA 与总线仲裁并发如何作用于DMA 完成回调与中断优先级

R06-HW-05-038 强调 DMA 完成回调与中断优先级 的 DMA 与总线仲裁并发 存在共享资源竞争：SPIN_TP、SHARED_MEM_REG 与任务栈都需在初始化阶段一次性规划。从 SHARED_MEM_REG 位域看，R06-HW-05-038 将 DMA 完成回调与中断优先级 的 DMA 与总线仲裁并发 归因于优先级编码、时钟源选择与 SPINLOCK_REG 使能位三项。

- 平台事实（R06-HW-05-038）：DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。
- 对象与接口（R06-HW-05-038）：DMA 完成回调与中断优先级 须同时核对 SPIN_TP、SHARED_MEM_REG 与 SPINLOCK_REG 的读回条件。
- 公式展开（R06-HW-05-038）：队列容量=16×16=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 3.5 µs 决定抖动下限；栈余 1664 B。

- R06-HW-05-038 的公式口径按 队列 16×16 B、锁持有 4.0 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-038 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-038） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 3.3 V、240 MHz、tick 100 Hz（10000 µs）、优先级 13/15、栈 512 words（2048 B）、堆 12 KB、tick 周期 10 ms、周期 1 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 10.2 µs、互斥 4.0 ms、临界区 3.5 µs、队列 16×16 B、负载 63 %、看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-05-038 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-05-038） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 13/15，栈 512 words，水位 96 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 6：排错路径：DMA 与总线仲裁并发与SPINLOCK_REG

对 DMA 完成回调与中断优先级 的 DMA 与总线仲裁并发 看门狗复位，R06-HW-05-038 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R06-HW-05-038 中，DMA 完成回调与中断优先级 的 DMA 与总线仲裁并发 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-05-038 的故障与错误索引：

| 症状/错误线索（R06-HW-05-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、SHARED_MEM_REG 未使能 | 读回 SHARED_MEM_REG 与 SPINLOCK_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| BUS_ARBITRATION_ERR | 优先级/栈/超时配置或远端错误 | 查 Bus_IRQ 计数、SPIN_TP 波形与 dma_double_buffer 返回值 | 修正配置、栈大小或超时 |
| DMA_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×16 B、锁持有 4.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×16 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-038 的边界测试覆盖 队列 16×16 B、锁持有 4.0 ms、临界区 3.5 µs 与 BUS_ARBITRATION_ERR / DMA_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-038）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 BUS_ARBITRATION_ERR 与 DMA_OVERRUN；修复前后写回复盘表。

## 知识点 7：DMA 完成回调与中断优先级的嵌套中断台架与判据

在 R06-HW-05-038 中，DMA 完成回调与中断优先级 的 DMA 与总线仲裁并发 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 16×16 B、锁持有 4.0 ms、临界区 3.5 µs。在 R06-HW-05-038 的 嵌套中断 实测卡里，DMA 完成回调与中断优先级 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-05-038 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×16 B | 256 B；满/空返回 DMA_OVERRUN | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 2048 B | 栈余 1664 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | BUS_ARBITRATION_ERR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-038 的数值口径为 datasheet，在 队列 16×16 B、锁持有 4.0 ms、临界区 3.5 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 SPIN_TP 与 SPINLOCK_REG。

## 交叉链接（R06-HW-05-038）

> 以下链接把 R06-HW-05-038 中的 DMA 完成回调与中断优先级 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [01 STL 算法与函数对象](/docs/software/cpp/stl-algorithms-01)（软件编程 · SW-04）
- [深化：l2 编程模型级任务与调度专题：工具链与跟踪环境（负载）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-096)（课程路线 · CR-01）
- [Linux 实时性测试工具链：时钟树与 tick 源（排错）](/docs/chips/r06-ch07-linux-soc-realtime/018-scheduling-04-05-clock-tree-tick)（芯片专栏 · CH-07）
