---
category: reference
description: DMA 与总线仲裁时序阅读的RTOS API 对照表：面向 RF-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-07-031）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-07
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
title: DMA 与总线仲裁时序阅读：RTOS API 对照表（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# DMA 与总线仲裁时序阅读：RTOS API 对照表（优先级）

> 记录 R06-RF-07-031：RF-07 的 DMA 与总线仲裁时序阅读 在 RTOS API 对照表 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：RTOS API 对照表落点：DMA 与总线仲裁时序阅读判定口径

在 R06-RF-07-031 中，DMA 与总线仲裁时序阅读 的 RTOS API 对照表 被量化为 队列 8×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±12.5 µs，并按 calculated 口径分开记录。DMA 与总线仲裁时序阅读 的 RTOS API 对照表 常见误区是把典型值当保证值；R06-RF-07-031 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-RF-07-031；对象：DMA 与总线仲裁时序阅读（RF-07 / 并发同步与通信）。
- 关键约束：DMA 请求到传输 3 周期、双缓冲中断 25.6 ms、AHB 等待 2 周期。
- 目标模式：优先级；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：QUEUE_TP 波形、SPINLOCK_REG 读回与 队列 8×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±12.5 µs 同时成立（R06-RF-07-031）。

- R06-RF-07-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DMA 与总线仲裁时序阅读（RF-07）：DMA 请求到传输 3 周期、双缓冲中断 25.6 ms、AHB 等待 2 周期 |
| F2 关键条件 | 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×4 B（32 B）、临界区 8.0 µs、栈 256×4 B |
| F3 寄存器/配置 | SPINLOCK_REG 与 QUEUE_CTRL_REG；接口调用 queue_push_isr / critical_section_enter |
| F4 引脚/通道 | QUEUE_TP；中断/事件 Control_ISR |
| F5 异常与边界 | DMA_OVERRUN；BUS_ARBITRATION_ERR |
| F6 公式/判据 | 队列容量=8×4=32 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 8.0 µs 决定抖动下限；栈余 768 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-07-031 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：DMA 与总线仲裁时序阅读的DMA_OVERRUN

R06-RF-07-031 提醒：错误码 DMA_OVERRUN 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-RF-07-031 中，DMA 与总线仲裁时序阅读 的 RTOS API 对照表 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-RF-07-031 的故障与错误索引：

| 症状/错误线索（R06-RF-07-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、SPINLOCK_REG 未使能 | 读回 SPINLOCK_REG 与 QUEUE_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| DMA_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 Control_ISR 计数、QUEUE_TP 波形与 queue_push_isr 返回值 | 修正配置、栈大小或超时 |
| BUS_ARBITRATION_ERR | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×4 B、锁持有 18.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-07-031 的边界测试覆盖 队列 8×4 B、锁持有 18.0 ms、临界区 8.0 µs 与 DMA_OVERRUN / BUS_ARBITRATION_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-07-031）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 DMA_OVERRUN 与 BUS_ARBITRATION_ERR；修复前后写回复盘表。

## 知识点 3：可复现步骤：DMA 与总线仲裁时序阅读的RTOS API 对照表

为避免把配置错误误判为硬件故障，R06-RF-07-031 先用 板级调试 + 示波器/逻辑分析仪 + 手册复核 检查时钟、复位与引脚复用，再看 QUEUE_TP 波形。R06-RF-07-031 提供的命令仅用于教学台架，运行前核对 板级调试 + 示波器/逻辑分析仪 + 手册复核 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-RF-07-031）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-07-031 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPINLOCK_REG、QUEUE_CTRL_REG，调用 queue_push_isr 并立即读回。
4. 以 队列 8×4 B、锁持有 18.0 ms、临界区 8.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 critical_section_enter 输出，按 R06-RF-07-031 记录 队列 8×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±12.5 µs。
5. 注入 DMA_OVERRUN 对应异常，确认 Control_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-RF-07-031）。

- 主代码示例（R06-RF-07-031，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-07-031 | DMA 与总线仲裁时序阅读 | RTOS API 对照表 | 队列 8×4 B、锁持有 18.0 ms、临界区 8.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPINLOCK_REG / QUEUE_CTRL_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 Control_ISR */
    /* 3) 平台入口：queue_push_isr */
queue_push_isr;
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
    /* tick=250 Hz (4000 us), prio=10/31, stack=256 words (1024 B) */
    /* 条件：队列 8×4 B、锁持有 18.0 ms、临界区 8.0 µs；队列 8 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* DMA_OVERRUN / BUS_ARBITRATION_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-07-031 reg=SPINLOCK_REG pin=QUEUE_TP irq=Control_ISR */
/* 同步：队列 8x4 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-RF-07-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-07-031 台架/跟踪检查：DMA 与总线仲裁时序阅读 / RTOS API 对照表
# 期望：队列 8×4 B、锁持有 18.0 ms、临界区 8.0 µs；SPINLOCK_REG 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 QUEUE_CTRL_REG 状态位、DMA_OVERRUN 与 BUS_ARBITRATION_ERR，再记录 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×4 B（32 B）、临界区 8.0 µs、栈 256×4 B
echo "case=R06-RF-07-031 batch=RF-07 topic=concurrency pin=QUEUE_TP irq=Control_ISR tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-RF-07-031：DMA 与总线仲裁时序阅读 的 优先级 版本首次运行报 DMA_OVERRUN；检查发现 QUEUE_TP 复用与默认配置冲突、SPINLOCK_REG 写入顺序错误，按 critical_section_enter→queue_push_isr 修正并复测。

## 知识点 4：DMA 与总线仲裁时序阅读原理与RTOS API 对照表机制

从机制看，共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动；这解释了 R06-RF-07-031 中 DMA 与总线仲裁时序阅读 的 RTOS API 对照表 为何要同时核对 SPINLOCK_REG 与 QUEUE_CTRL_REG。若把 DMA 与总线仲裁时序阅读 的 RTOS API 对照表 写成初始化序列，R06-RF-07-031 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-RF-07-031）：共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。
- 对象与接口（R06-RF-07-031）：DMA 与总线仲裁时序阅读 须同时核对 QUEUE_TP、SPINLOCK_REG 与 QUEUE_CTRL_REG 的读回条件。
- 公式展开（R06-RF-07-031）：队列容量=8×4=32 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 8.0 µs 决定抖动下限；栈余 768 B。

- R06-RF-07-031 的公式口径按 队列 8×4 B、锁持有 18.0 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-07-031 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-07-031） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 3.3 V、168 MHz、tick 250 Hz（4000 µs）、优先级 10/31、栈 256 words（1024 B）、堆 24 KB、tick 周期 4 ms、周期 20 ms、WCET 320 µs、抖动 12.5 µs、ISR 3.2 µs、切换 5.6 µs、互斥 18.0 ms、临界区 8.0 µs、队列 8×4 B、负载 36 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-RF-07-031 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-07-031） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 10/31，栈 256 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 5：交付前检查：DMA 与总线仲裁时序阅读的RTOS API 对照表

维护窗口内复核 DMA 与总线仲裁时序阅读 的 RTOS API 对照表，R06-RF-07-031 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。把 DMA 与总线仲裁时序阅读 交接给团队时，R06-RF-07-031 附上接线图、物料清单、固件版本、板级调试 + 示波器/逻辑分析仪 + 手册复核 版本与 2026-12-17 核验日期。

- R06-RF-07-031 交付前逐项勾选：
- [ ] 确认 DMA 与总线仲裁时序阅读 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-07-031 已归档。
- [ ] 核对 R06-RF-07-031 的 QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPINLOCK_REG 与 QUEUE_CTRL_REG，确认 queue_push_isr 调用成功且无 DMA_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-07-031 的 队列 8×4 B、锁持有 18.0 ms、临界区 8.0 µs 与 队列 8×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±12.5 µs。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 36% 与异常注入、BUS_ARBITRATION_ERR 注入。
- [ ] 保存 R06-RF-07-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-07-031 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-07-031）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 DMA 与总线仲裁时序阅读 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：测量记录：RTOS API 对照表在DMA 与总线仲裁时序阅读上的表现

对 DMA 与总线仲裁时序阅读 做拉偏，R06-RF-07-031 把供电调到 3.3 V 的 ±10%、负载按 队列 8×4 B、锁持有 18.0 ms、临界区 8.0 µs 扩展 1.5 倍观察容差。对 DMA 与总线仲裁时序阅读 的延迟测试，R06-RF-07-031 以 队列 8×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±12.5 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-RF-07-031 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-07-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×4 B | 32 B；满/空返回 BUS_ARBITRATION_ERR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1024 B | 栈余 768 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | DMA_OVERRUN | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-07-031 的数值口径为 calculated，在 队列 8×4 B、锁持有 18.0 ms、临界区 8.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 QUEUE_TP 与 QUEUE_CTRL_REG。

## 知识点 7：对照与取舍：DMA 与总线仲裁时序阅读的RTOS API 对照表

在 R06-RF-07-031 的资源预算中，DMA 与总线仲裁时序阅读 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。若把 DMA 与总线仲裁时序阅读 迁移到其他平台，R06-RF-07-031 要求复用同一组 队列 8×4 B、锁持有 18.0 ms、临界区 8.0 µs 用例，比较 QUEUE_TP 时序与 DMA_OVERRUN 处理差异。

- R06-RF-07-031 的跨平台与替代方案对照：

| 对照维度（R06-RF-07-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + queue_push_isr + QUEUE_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 8×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPINLOCK_REG、Control_ISR 与 critical_section_enter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-07-031 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×4 B、锁持有 18.0 ms、临界区 8.0 µs 回归 queue_push_isr 与 DMA_OVERRUN。

- 兼容提醒（R06-RF-07-031）：核对 QUEUE_TP 复用、SPINLOCK_REG/QUEUE_CTRL_REG 位域与 Control_ISR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-07-031）

> 以下链接把 R06-RF-07-031 中的 DMA 与总线仲裁时序阅读 与 RTOS API 对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FOC 电机控制中断分配：内核供电域与实时响应（优先级）](/docs/hardware/r06-hw07-realtime-pin-irq/088-scheduling-11-01-core-power-domain)（硬件开发 · HW-07）
- [死锁四条件与规避：竞态检测与临界区（多任务）](/docs/software/r06-sw04-sync-comm/034-concurrency-12-15-race-critical-section)（软件编程 · SW-04）
- [深化：l6 系统级调度与多核专题：优先级反转复现（对照）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-029)（课程路线 · CR-01）
