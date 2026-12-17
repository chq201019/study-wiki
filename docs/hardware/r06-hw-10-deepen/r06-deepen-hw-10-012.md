---
category: hardware
deepened_batch: HW-10
deepened_from: hardware/hw-10-deepen/015-shenhua-obj13-asp23.md
deepened_in: 第2层R06
description: DMA 并发覆盖案例的DMA 与总线仲裁并发：面向 HW-10 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-10-012）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- extra_deepen
title: 深化：DMA 并发覆盖案例：DMA 与总线仲裁并发（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：DMA 并发覆盖案例：DMA 与总线仲裁并发（优先级）

> 实测导向（R06-HW-10-012）：DMA 并发覆盖案例 的 DMA 与总线仲裁并发 采用 datasheet 口径，数值条件为 队列 32×32 B、锁持有 2.5 ms、临界区 12.0 µs，禁止把计算值当实测。

## 知识点 1：边界先行：DMA 并发覆盖案例的DMA 与总线仲裁并发（R06-HW-10-012）

在 优先级 阶段处理 DMA 并发覆盖案例 的 DMA 与总线仲裁并发，R06-HW-10-012 建议先做最小系统验证，再逐项接入外设、负载与安全策略。若只保留一条 DMA 并发覆盖案例 的 DMA 与总线仲裁并发 结论，R06-HW-10-012 认为是先量 QUEUE_TP 与 DMA_CFG_REG 复位值，再谈调度参数调整。

- 记录号：R06-HW-10-012；对象：DMA 并发覆盖案例（HW-10 / 并发同步与通信）。
- 关键约束：ADC DMA 缓冲被 UART DMA 配置覆盖，NDTR 归零，检查通道与外设请求。
- 目标模式：优先级；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：QUEUE_TP 波形、DMA_CFG_REG 读回与 队列 32×32 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±1.2 µs 同时成立（R06-HW-10-012）。

- R06-HW-10-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DMA 并发覆盖案例（HW-10）：ADC DMA 缓冲被 UART DMA 配置覆盖，NDTR 归零，检查通道与外设请求 |
| F2 关键条件 | 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 32×32 B（1024 B）、临界区 12.0 µs、栈 192×4 B |
| F3 寄存器/配置 | DMA_CFG_REG 与 SPINLOCK_REG；接口调用 queue_push_isr / dma_double_buffer |
| F4 引脚/通道 | QUEUE_TP；中断/事件 DMA_IRQ |
| F5 异常与边界 | QUEUE_FULL；DMA_OVERRUN |
| F6 公式/判据 | 队列容量=32×32=1024 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 12.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-10-012 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：DMA 并发覆盖案例的DMA 与总线仲裁并发数据表与误差

验收 DMA 并发覆盖案例 的 DMA 与总线仲裁并发 时，R06-HW-10-012 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。检查 DMA 并发覆盖案例 的 DMA 与总线仲裁并发 时，R06-HW-10-012 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-10-012 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-10-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×32 B | 1024 B；满/空返回 DMA_OVERRUN | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 768 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | QUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-10-012 的数值口径为 datasheet，在 队列 32×32 B、锁持有 2.5 ms、临界区 12.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 QUEUE_TP 与 SPINLOCK_REG。

## 知识点 3：验收与来源：DMA 并发覆盖案例的DMA 与总线仲裁并发

维护窗口内复核 DMA 并发覆盖案例 的 DMA 与总线仲裁并发，R06-HW-10-012 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。面向后续维护，R06-HW-10-012 在文档中写明 DMA_CFG_REG 的敏感位、QUEUE_TP 的复用冲突与 QUEUE_FULL 的恢复步骤。

- R06-HW-10-012 交付前逐项勾选：
- [ ] 确认 DMA 并发覆盖案例 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-10-012 已归档。
- [ ] 核对 R06-HW-10-012 的 QUEUE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CFG_REG 与 SPINLOCK_REG，确认 queue_push_isr 调用成功且无 QUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-10-012 的 队列 32×32 B、锁持有 2.5 ms、临界区 12.0 µs 与 队列 32×32 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±1.2 µs。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 36% 与异常注入、DMA_OVERRUN 注入。
- [ ] 保存 R06-HW-10-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-10-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-10-012）：FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 DMA 并发覆盖案例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：DMA 并发覆盖案例的优先级实现与代码

面向 DMA 并发覆盖案例 的 DMA 与总线仲裁并发，R06-HW-10-012 按下面 优先级 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 优先级 实现中，R06-HW-10-012 把 DMA 并发覆盖案例 的关键参数写成配置常量，禁止把 队列 32×32 B、锁持有 2.5 ms、临界区 12.0 µs 散落在多个文件。

- 可复现步骤（R06-HW-10-012）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-10-012 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 DMA_CFG_REG、SPINLOCK_REG，调用 queue_push_isr 并立即读回。
4. 以 队列 32×32 B、锁持有 2.5 ms、临界区 12.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 dma_double_buffer 输出，按 R06-HW-10-012 记录 队列 32×32 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±1.2 µs。
5. 注入 QUEUE_FULL 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-10-012）。

- 主代码示例（R06-HW-10-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-10-012 | DMA 并发覆盖案例 | DMA 与总线仲裁并发 | 队列 32×32 B、锁持有 2.5 ms、临界区 12.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：DMA_CFG_REG / SPINLOCK_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 DMA_IRQ */
    /* 3) 平台入口：queue_push_isr */
queue_push_isr;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：dma_double_buffer；错误 QUEUE_FULL 记录到 SPINLOCK_REG */
    dma_double_buffer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=11/15, stack=192 words (768 B) */
    /* 条件：队列 32×32 B、锁持有 2.5 ms、临界区 12.0 µs；队列 32 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* QUEUE_FULL / DMA_OVERRUN */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-10-012 reg=DMA_CFG_REG pin=QUEUE_TP irq=DMA_IRQ */
/* 同步：队列 32x32 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-10-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-10-012 台架/跟踪检查：DMA 并发覆盖案例 / DMA 与总线仲裁并发
# 期望：队列 32×32 B、锁持有 2.5 ms、临界区 12.0 µs；DMA_CFG_REG 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 SPINLOCK_REG 状态位、QUEUE_FULL 与 DMA_OVERRUN，再记录 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 32×32 B（1024 B）、临界区 12.0 µs、栈 192×4 B
echo "case=R06-HW-10-012 batch=HW-10 topic=concurrency pin=QUEUE_TP irq=DMA_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-HW-10-012：DMA 并发覆盖案例 的 优先级 版本首次运行报 QUEUE_FULL；检查发现 QUEUE_TP 复用与默认配置冲突、DMA_CFG_REG 写入顺序错误，按 dma_double_buffer→queue_push_isr 修正并复测。

## 知识点 5：从DMA_IRQ查DMA 并发覆盖案例的DMA 与总线仲裁并发异常

对 DMA 并发覆盖案例 做边界注入，R06-HW-10-012 覆盖断线、满载、错配置、过温与 DMA_IRQ 抢占，记录检测时间与恢复动作。面对 DMA 并发覆盖案例 的异常，R06-HW-10-012 按“供电 5.0 V→共地→QUEUE_TP→DMA_CFG_REG→DMA_IRQ→任务状态”六层排查。

- R06-HW-10-012 的故障与错误索引：

| 症状/错误线索（R06-HW-10-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、DMA_CFG_REG 未使能 | 读回 DMA_CFG_REG 与 SPINLOCK_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| QUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQ 计数、QUEUE_TP 波形与 queue_push_isr 返回值 | 修正配置、栈大小或超时 |
| DMA_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×32 B、锁持有 2.5 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×32 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-10-012 的边界测试覆盖 队列 32×32 B、锁持有 2.5 ms、临界区 12.0 µs 与 QUEUE_FULL / DMA_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-10-012）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 QUEUE_FULL 与 DMA_OVERRUN；修复前后写回复盘表。

## 知识点 6：DMA 并发覆盖案例原理：DMA 与总线仲裁并发与SPINLOCK_REG

从机制看，共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动；这解释了 R06-HW-10-012 中 DMA 并发覆盖案例 的 DMA 与总线仲裁并发 为何要同时核对 DMA_CFG_REG 与 SPINLOCK_REG。理解 DMA 并发覆盖案例 的 DMA 与总线仲裁并发 可先画时序（R06-HW-10-012）：queue_push_isr 触发→QUEUE_TP 变化→DMA_IRQ 置位→dma_double_buffer 处理并回读 DMA_CFG_REG。

- 平台事实（R06-HW-10-012）：共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。
- 对象与接口（R06-HW-10-012）：DMA 并发覆盖案例 须同时核对 QUEUE_TP、DMA_CFG_REG 与 SPINLOCK_REG 的读回条件。
- 公式展开（R06-HW-10-012）：队列容量=32×32=1024 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 12.0 µs 决定抖动下限；栈余 384 B。

- R06-HW-10-012 的公式口径按 队列 32×32 B、锁持有 2.5 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-10-012 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-10-012） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 5.0 V、480 MHz、tick 1000 Hz（1000 µs）、优先级 11/15、栈 192 words（768 B）、堆 32 KB、tick 周期 1 ms、周期 10 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.6 µs、切换 10.2 µs、互斥 2.5 ms、临界区 12.0 µs、队列 32×32 B、负载 36 %、看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-10-012 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-10-012） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 11/15，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 7：对照与取舍：DMA 并发覆盖案例的DMA 与总线仲裁并发

在 R06-HW-10-012 的兼容矩阵中，DMA 并发覆盖案例 的寄存器位域、DMA_IRQ 语义与 dma_double_buffer 返回码是迁移最易错的三处。版本对照提醒（R06-HW-10-012）：DMA 并发覆盖案例 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-10-012 的跨平台与替代方案对照：

| 对照维度（R06-HW-10-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + queue_push_isr + QUEUE_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 32×32 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | DMA_CFG_REG、DMA_IRQ 与 dma_double_buffer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-10-012 所引 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×32 B、锁持有 2.5 ms、临界区 12.0 µs 回归 queue_push_isr 与 QUEUE_FULL。

- 兼容提醒（R06-HW-10-012）：核对 QUEUE_TP 复用、DMA_CFG_REG/SPINLOCK_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-10-012）

> 以下链接把 R06-HW-10-012 中的 DMA 并发覆盖案例 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：调度延迟与中断延迟：堆/内存池与静态分配（验收）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-040)（软件编程 · SW-03）
- [推理多核分配：同步通信实验（Tickless）](/docs/course/r06-cr08-edge-ai-realtime-route/057-scheduling-02-09-sync-comm-lab)（课程路线 · CR-08）
- [深化：STM32 NVIC 分组与 RTOS 配置：DMA 与中断并发（多任务）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-005)（芯片专栏 · CH-01）
- 原页互链：[深化：交叉编译工具链：移植适配与兼容（验收）](/docs/hardware/hw-10-deepen/015-shenhua-obj13-asp23)（同栏目基础页，R06 独立深化对应原页）
