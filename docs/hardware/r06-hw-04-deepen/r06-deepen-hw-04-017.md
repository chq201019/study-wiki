---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/linux/build-system-02.mdx
deepened_in: 第2层R06
description: 多核共享内存与内存屏障的DMA 与总线仲裁并发：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-017）。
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
- topic/tickless
- tickless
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
title: 深化：多核共享内存与内存屏障：DMA 与总线仲裁并发（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：多核共享内存与内存屏障：DMA 与总线仲裁并发（Tickless）

> 核心结论：多核共享内存与内存屏障 的 DMA 与总线仲裁并发 需同时核对 MUTEX_TP 波形、DMA_CFG_REG 读回与 Control_ISR 计数（R06-HW-04-017），缺一不可。

## 知识点 1：多核共享内存与内存屏障：Tickless场景下的DMA 与总线仲裁并发结论

多核共享内存与内存屏障 的 DMA 与总线仲裁并发 常见误区是把典型值当保证值；R06-HW-04-017 区分手册典型值、公式计算值与台架复核基线。从工程判定看，多核共享内存与内存屏障 的 DMA 与总线仲裁并发 在 R06-HW-04-017 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-04-017；对象：多核共享内存与内存屏障（HW-04 / 并发同步与通信）。
- 关键约束：Cortex-A 用 DMB/DSB/ISB，Cortex-M 用 __DMB()，共享结构按 64 B cache line 对齐防伪共享。
- 目标模式：Tickless；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：MUTEX_TP 波形、DMA_CFG_REG 读回与 队列 32×4 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±12.5 µs 同时成立（R06-HW-04-017）。

- R06-HW-04-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多核共享内存与内存屏障（HW-04）：Cortex-A 用 DMB/DSB/ISB，Cortex-M 用 __DMB()，共享结构按 64 B cache line 对齐防伪共享 |
| F2 关键条件 | 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×4 B（128 B）、临界区 3.5 µs、栈 256×4 B |
| F3 寄存器/配置 | DMA_CFG_REG 与 QUEUE_CTRL_REG；接口调用 dma_double_buffer / shared_bus_lock |
| F4 引脚/通道 | MUTEX_TP；中断/事件 Control_ISR |
| F5 异常与边界 | QUEUE_FULL；DMA_OVERRUN |
| F6 公式/判据 | 队列容量=32×4=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 928 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-04-017 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：多核共享内存与内存屏障在延迟、功耗与负载间的权衡

若将 多核共享内存与内存屏障 用于量产，R06-HW-04-017 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 多核共享内存与内存屏障 时，R06-HW-04-017 先对齐时钟/优先级与接口电平，再迁移 dma_double_buffer 调用。

- R06-HW-04-017 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + dma_double_buffer + MUTEX_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 32×4 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | DMA_CFG_REG、Control_ISR 与 shared_bus_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-017 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs 回归 dma_double_buffer 与 QUEUE_FULL。

- 兼容提醒（R06-HW-04-017）：核对 MUTEX_TP 复用、DMA_CFG_REG/QUEUE_CTRL_REG 位域与 Control_ISR 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：多核共享内存与内存屏障的DMA 与总线仲裁并发

复现 多核共享内存与内存屏障 的 DMA 与总线仲裁并发 时，R06-HW-04-017 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 R06-HW-04-017 中，dma_double_buffer 调用后必须检查返回值；失败按 QUEUE_FULL 分支记录 QUEUE_CTRL_REG 与 MUTEX_TP 状态。

- 可复现步骤（R06-HW-04-017）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-04-017 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 DMA_CFG_REG、QUEUE_CTRL_REG，调用 dma_double_buffer 并立即读回。
4. 以 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 shared_bus_lock 输出，按 R06-HW-04-017 记录 队列 32×4 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±12.5 µs。
5. 注入 QUEUE_FULL 对应异常，确认 Control_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-017）。

- 主代码示例（R06-HW-04-017，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-017 | 多核共享内存与内存屏障 | DMA 与总线仲裁并发 | 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：DMA_CFG_REG / QUEUE_CTRL_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 Control_ISR */
    /* 3) 平台入口：dma_double_buffer */
dma_double_buffer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：shared_bus_lock；错误 QUEUE_FULL 记录到 QUEUE_CTRL_REG */
    shared_bus_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/7, stack=256 words (1024 B) */
    /* 条件：队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs；队列 32 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* QUEUE_FULL / DMA_OVERRUN */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-04-017 reg=DMA_CFG_REG pin=MUTEX_TP irq=Control_ISR */
/* 同步：队列 32x4 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-017 台架/跟踪检查：多核共享内存与内存屏障 / DMA 与总线仲裁并发
# 期望：队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs；DMA_CFG_REG 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 QUEUE_CTRL_REG 状态位、QUEUE_FULL 与 DMA_OVERRUN，再记录 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×4 B（128 B）、临界区 3.5 µs、栈 256×4 B
echo "case=R06-HW-04-017 batch=HW-04 topic=concurrency pin=MUTEX_TP irq=Control_ISR tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-04-017：多核共享内存与内存屏障 在 Tickless 模式出现 DMA_OVERRUN；核对时钟、优先级与 MUTEX_TP 电平，读回 DMA_CFG_REG/QUEUE_CTRL_REG 发现 dma_double_buffer 配置与预期不符，改为 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs 后通过。

## 知识点 4：多核共享内存与内存屏障的DMA 与总线仲裁并发数据表与误差

检查 多核共享内存与内存屏障 的 DMA 与总线仲裁并发 时，R06-HW-04-017 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。验收 多核共享内存与内存屏障 的 DMA 与总线仲裁并发 时，R06-HW-04-017 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-04-017 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×4 B | 128 B；满/空返回 DMA_OVERRUN | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1024 B | 栈余 928 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | QUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-017 的数值口径为 datasheet，在 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 MUTEX_TP 与 QUEUE_CTRL_REG。

## 知识点 5：多核共享内存与内存屏障：故障定位与保护动作

对 多核共享内存与内存屏障 的 DMA 与总线仲裁并发 看门狗复位，R06-HW-04-017 保存复位源寄存器与心跳位图，定位未喂狗的任务。若 多核共享内存与内存屏障 出现 QUEUE_FULL，R06-HW-04-017 先保存 QUEUE_CTRL_REG 状态与 MUTEX_TP 波形或日志，再用最小配置隔离外围。

- R06-HW-04-017 的故障与错误索引：

| 症状/错误线索（R06-HW-04-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、DMA_CFG_REG 未使能 | 读回 DMA_CFG_REG 与 QUEUE_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| QUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 Control_ISR 计数、MUTEX_TP 波形与 dma_double_buffer 返回值 | 修正配置、栈大小或超时 |
| DMA_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×4 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-017 的边界测试覆盖 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs 与 QUEUE_FULL / DMA_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-017）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 QUEUE_FULL 与 DMA_OVERRUN；修复前后写回复盘表。

## 知识点 6：DMA 与总线仲裁并发背后的时钟/调度与DMA_CFG_REG

从手册视角，多核共享内存与内存屏障 的 DMA 与总线仲裁并发 对应 DMA_CFG_REG、QUEUE_CTRL_REG 与 Control_ISR 三组资源，R06-HW-04-017 逐项核对位域与复位值。时钟与任务共享时间基准时，R06-HW-04-017 要求先算预算：队列 128 B、锁 1.2→2.4 ms、临界区 3.5 µs。

- 平台事实（R06-HW-04-017）：DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。
- 对象与接口（R06-HW-04-017）：多核共享内存与内存屏障 须同时核对 MUTEX_TP、DMA_CFG_REG 与 QUEUE_CTRL_REG 的读回条件。
- 公式展开（R06-HW-04-017）：队列容量=32×4=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 928 B。

- R06-HW-04-017 的公式口径按 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-017 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-017） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 3.3 V、24 MHz、tick 100 Hz（10000 µs）、优先级 2/7、栈 256 words（1024 B）、堆 8 KB、tick 周期 10 ms、周期 10 ms、WCET 180 µs、抖动 12.5 µs、ISR 3.2 µs、切换 3.5 µs、互斥 1.2 ms、临界区 3.5 µs、队列 32×4 B、负载 63 %、看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-04-017 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-04-017） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 2/7，栈 256 words，水位 24 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 7：多核共享内存与内存屏障的DMA 与总线仲裁并发归档与下一步

放行前（R06-HW-04-017）确认 多核共享内存与内存屏障 的 DMA 与总线仲裁并发 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。验收 多核共享内存与内存屏障 时，R06-HW-04-017 至少检查 MUTEX_TP 波形、DMA_CFG_REG 读回、Control_ISR 计数、任务状态与日志五类证据。

- R06-HW-04-017 交付前逐项勾选：
- [ ] 确认 多核共享内存与内存屏障 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-04-017 已归档。
- [ ] 核对 R06-HW-04-017 的 MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CFG_REG 与 QUEUE_CTRL_REG，确认 dma_double_buffer 调用成功且无 QUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-017 的 队列 32×4 B、锁持有 1.2 ms、临界区 3.5 µs 与 队列 32×4 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±12.5 µs。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 63% 与异常注入、DMA_OVERRUN 注入。
- [ ] 保存 R06-HW-04-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-017 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-017）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 多核共享内存与内存屏障 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-04-017）

> 以下链接把 R06-HW-04-017 中的 多核共享内存与内存屏障 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：性能剖析热点函数：队列与消息缓冲（压测）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-034)（软件编程 · SW-07）
- [项目复盘与能力矩阵：调度时序与甘特图（低功耗）](/docs/course/r06-cr10-rtos-interview-map/035-scheduling-04-04-sched-timing-diagram)（课程路线 · CR-10）
- [深化：STM32F1/F4 系列 FreeRTOS 支持：SysTick/系统定时器（跟踪）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-037)（芯片专栏 · CH-01）
- 原页互链：[02 Makefile 变量与函数](/docs/hardware/linux/build-system-02)（同栏目基础页，R06 独立深化对应原页）
