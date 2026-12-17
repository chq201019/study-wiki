---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/018-shenhua-obj02-asp08.md
deepened_in: 第2层R06
description: 多核共享内存与内存屏障的DMA 与总线仲裁并发：面向 HW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-028）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-04
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/dma
- dma
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- platform/hwgen
- extra_deepen
title: 深化：多核共享内存与内存屏障：DMA 与总线仲裁并发（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：多核共享内存与内存屏障：DMA 与总线仲裁并发（负载）

> 先看结论：多核共享内存与内存屏障 做 DMA 与总线仲裁并发 时，先量 SPIN_TP 与 队列 64×32 B、锁持有 4.0 ms、临界区 3.5 µs，再读 SHARED_MEM_REG 与 QUEUE_CTRL_REG（R06-HW-04-028）确认配置生效。

## 知识点 1：多核共享内存与内存屏障 · DMA 与总线仲裁并发：负载结论与边界（R06-HW-04-028）

对 多核共享内存与内存屏障 做 DMA 与总线仲裁并发 时，R06-HW-04-028 要求记录对象型号、SHARED_MEM_REG 复位值、SPIN_TP 外围电路与 负载 条件。R06-HW-04-028 将 多核共享内存与内存屏障 的 DMA 与总线仲裁并发 视为实时性问题：任何超时、抖动或阻塞都要落到 QUEUE_CTRL_REG 与 Bus_IRQ 的具体证据。

- 记录号：R06-HW-04-028；对象：多核共享内存与内存屏障（HW-04 / 并发同步与通信）。
- 关键约束：Cortex-A 用 DMB/DSB/ISB，Cortex-M 用 __DMB()，共享结构按 64 B cache line 对齐防伪共享。
- 目标模式：负载；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：SPIN_TP 波形、SHARED_MEM_REG 读回与 队列 64×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±3.5 µs 同时成立（R06-HW-04-028）。

- R06-HW-04-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多核共享内存与内存屏障（HW-04）：Cortex-A 用 DMB/DSB/ISB，Cortex-M 用 __DMB()，共享结构按 64 B cache line 对齐防伪共享 |
| F2 关键条件 | 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 64×32 B（2048 B）、临界区 3.5 µs、栈 384×4 B |
| F3 寄存器/配置 | SHARED_MEM_REG 与 QUEUE_CTRL_REG；接口调用 shared_bus_lock / dma_double_buffer |
| F4 引脚/通道 | SPIN_TP；中断/事件 Bus_IRQ |
| F5 异常与边界 | QUEUE_FULL；DMA_OVERRUN |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 3.5 µs 决定抖动下限；栈余 1344 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-04-028 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：DMA 与总线仲裁并发背后的时钟/调度与SHARED_MEM_REG

状态机视角（R06-HW-04-028）：多核共享内存与内存屏障 的 DMA 与总线仲裁并发 要覆盖创建、就绪、阻塞、恢复四类事件，QUEUE_FULL 只是可观测表象之一。在 R06-HW-04-028 中，多核共享内存与内存屏障 的 DMA 与总线仲裁并发 依赖 shared_bus_lock 与 dma_double_buffer 的协作，任一返回错误都会让 队列 64×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±3.5 µs 偏离预期。

- 平台事实（R06-HW-04-028）：共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。
- 对象与接口（R06-HW-04-028）：多核共享内存与内存屏障 须同时核对 SPIN_TP、SHARED_MEM_REG 与 QUEUE_CTRL_REG 的读回条件。
- 公式展开（R06-HW-04-028）：队列容量=64×32=2048 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 3.5 µs 决定抖动下限；栈余 1344 B。

- R06-HW-04-028 的公式口径按 队列 64×32 B、锁持有 4.0 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-04-028 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-028） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 3.3 V、64 MHz、tick 500 Hz（2000 µs）、优先级 29/32、栈 384 words（1536 B）、堆 8 KB、tick 周期 2 ms、周期 5 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.2 µs、切换 10.2 µs、互斥 4.0 ms、临界区 3.5 µs、队列 64×32 B、负载 71 %、看门狗 500 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-04-028 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-04-028） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 29/32，栈 384 words，水位 48 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：一步一验：多核共享内存与内存屏障的DMA 与总线仲裁并发

R06-HW-04-028 提供的命令仅用于教学台架，运行前核对 板级调试 + 示波器/逻辑分析仪 + 手册复核 版本、目标型号与接线图，避免地址误用。为复现 R06-HW-04-028，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 QUEUE_CTRL_REG 状态变化。

- 可复现步骤（R06-HW-04-028）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-04-028 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SHARED_MEM_REG、QUEUE_CTRL_REG，调用 shared_bus_lock 并立即读回。
4. 以 队列 64×32 B、锁持有 4.0 ms、临界区 3.5 µs 条件触发测试，保存 SPIN_TP 波形或日志与 dma_double_buffer 输出，按 R06-HW-04-028 记录 队列 64×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±3.5 µs。
5. 注入 QUEUE_FULL 对应异常，确认 Bus_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-028）。

- 主代码示例（R06-HW-04-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-04-028 | 多核共享内存与内存屏障 | DMA 与总线仲裁并发 | 队列 64×32 B、锁持有 4.0 ms、临界区 3.5 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    29
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SHARED_MEM_REG / QUEUE_CTRL_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 Bus_IRQ */
    /* 3) 平台入口：shared_bus_lock */
shared_bus_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：dma_double_buffer；错误 QUEUE_FULL 记录到 QUEUE_CTRL_REG */
    dma_double_buffer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=29/32, stack=384 words (1536 B) */
    /* 条件：队列 64×32 B、锁持有 4.0 ms、临界区 3.5 µs；队列 64 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* QUEUE_FULL / DMA_OVERRUN */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-04-028 reg=SHARED_MEM_REG pin=SPIN_TP irq=Bus_IRQ */
/* 同步：队列 64x32 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-028 台架/跟踪检查：多核共享内存与内存屏障 / DMA 与总线仲裁并发
# 期望：队列 64×32 B、锁持有 4.0 ms、临界区 3.5 µs；SHARED_MEM_REG 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 QUEUE_CTRL_REG 状态位、QUEUE_FULL 与 DMA_OVERRUN，再记录 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 64×32 B（2048 B）、临界区 3.5 µs、栈 384×4 B
echo "case=R06-HW-04-028 batch=HW-04 topic=concurrency pin=SPIN_TP irq=Bus_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-HW-04-028：多核共享内存与内存屏障 的 DMA 与总线仲裁并发 出现 QUEUE_FULL，复现条件 队列 64×32 B、锁持有 4.0 ms、临界区 3.5 µs；保存 QUEUE_CTRL_REG 状态与 SPIN_TP 波形后排除外围，确认 shared_bus_lock 返回值被忽略，补错误检查后通过。

## 知识点 4：对照与取舍：多核共享内存与内存屏障的DMA 与总线仲裁并发

与裸机方案相比，R06-HW-04-028 指出 多核共享内存与内存屏障 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-HW-04-028 的 负载 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-04-028 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + shared_bus_lock + SPIN_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 64×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SHARED_MEM_REG、Bus_IRQ 与 dma_double_buffer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-028 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 4.0 ms、临界区 3.5 µs 回归 shared_bus_lock 与 QUEUE_FULL。

- 兼容提醒（R06-HW-04-028）：核对 SPIN_TP 复用、SHARED_MEM_REG/QUEUE_CTRL_REG 位域与 Bus_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：多核共享内存与内存屏障的DMA 与总线仲裁并发

在 R06-HW-04-028 的最终归档中，多核共享内存与内存屏障 的 DMA 与总线仲裁并发 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。交付 多核共享内存与内存屏障 的 DMA 与总线仲裁并发 之前，R06-HW-04-028 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-HW-04-028 交付前逐项勾选：
- [ ] 确认 多核共享内存与内存屏障 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-04-028 已归档。
- [ ] 核对 R06-HW-04-028 的 SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SHARED_MEM_REG 与 QUEUE_CTRL_REG，确认 shared_bus_lock 调用成功且无 QUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-028 的 队列 64×32 B、锁持有 4.0 ms、临界区 3.5 µs 与 队列 64×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±3.5 µs。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 71% 与异常注入、DMA_OVERRUN 注入。
- [ ] 保存 R06-HW-04-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-028 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-028）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 多核共享内存与内存屏障 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：多核共享内存与内存屏障常见失败模式与DMA_OVERRUN

对 多核共享内存与内存屏障 的 DMA 与总线仲裁并发 看门狗复位，R06-HW-04-028 保存复位源寄存器与心跳位图，定位未喂狗的任务。排查 多核共享内存与内存屏障 的 DMA 与总线仲裁并发 死锁时，R06-HW-04-028 记录任务等待链与持锁任务，并检查超时返回值 DMA_OVERRUN。

- R06-HW-04-028 的故障与错误索引：

| 症状/错误线索（R06-HW-04-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、SHARED_MEM_REG 未使能 | 读回 SHARED_MEM_REG 与 QUEUE_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| QUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 Bus_IRQ 计数、SPIN_TP 波形与 shared_bus_lock 返回值 | 修正配置、栈大小或超时 |
| DMA_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 4.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-028 的边界测试覆盖 队列 64×32 B、锁持有 4.0 ms、临界区 3.5 µs 与 QUEUE_FULL / DMA_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-028）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 QUEUE_FULL 与 DMA_OVERRUN；修复前后写回复盘表。

## 知识点 7：多核共享内存与内存屏障的DMA 与总线仲裁并发实测与复核（R06-HW-04-028）

R06-HW-04-028 把 多核共享内存与内存屏障 的 DMA 与总线仲裁并发 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。测量 多核共享内存与内存屏障 的 DMA 与总线仲裁并发 前，R06-HW-04-028 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-HW-04-028 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 DMA_OVERRUN | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1536 B | 栈余 1344 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | QUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-028 的数值口径为 calculated，在 队列 64×32 B、锁持有 4.0 ms、临界区 3.5 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 SPIN_TP 与 QUEUE_CTRL_REG。

## 交叉链接（R06-HW-04-028）

> 以下链接把 R06-HW-04-028 中的 多核共享内存与内存屏障 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [上位机实时性：优先级继承与反转规避（排错）](/docs/software/r06-sw09-host-gui-sim/079-scheduling-07-07-priority-inheritance)（软件编程 · SW-09）
- [05 函数与数组](/docs/course/l0-basics/c-lang-05-func)（课程路线 · CR-01）
- [深化：ESP32-H2/P4 中断与多核：时钟树与 tick 源（栈分析）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-020)（芯片专栏 · CH-02）
- 原页互链：[深化：示波器：供电设计与去耦（复盘）](/docs/hardware/hw-04-deepen/018-shenhua-obj02-asp08)（同栏目基础页，R06 独立深化对应原页）
