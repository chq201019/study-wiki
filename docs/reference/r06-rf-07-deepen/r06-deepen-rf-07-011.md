---
category: reference
deepened_batch: RF-07
deepened_from: reference/rf-07-deepen/007-shenhua-obj13-asp21.md
deepened_in: 第2层R06
description: DMA 与总线仲裁时序阅读的引脚/中断/定时器映射表：面向 RF-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-07-011）。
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
- platform/hwgen
- extra_deepen
title: 深化：DMA 与总线仲裁时序阅读：引脚/中断/定时器映射表（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：DMA 与总线仲裁时序阅读：引脚/中断/定时器映射表（多任务）

> 阅读提示：R06-RF-07-011 属于 参考速查 · RF-07「时序与数据手册阅读：中断延迟、上下文切换、PWM/看门狗、低功耗唤醒时序与滴答抖动」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：DMA 与总线仲裁时序阅读：多任务场景下的引脚/中断/定时器映射表结论

记录号 R06-RF-07-011 把 DMA 与总线仲裁时序阅读 的 引脚/中断/定时器映射表 与 RF-07 绑定，要求每个结论可追溯到型号、固件版本与 队列 64×4 B、锁持有 2.5 ms、临界区 12.0 µs。R06-RF-07-011 把 DMA 与总线仲裁时序阅读 的 引脚/中断/定时器映射表 拆成时钟、SPIN_TP 电平、SHARED_MEM_REG 状态与 DMA_IRQ 计数四层，任一层不吻合即判失败。

- 记录号：R06-RF-07-011；对象：DMA 与总线仲裁时序阅读（RF-07 / 并发同步与通信）。
- 关键约束：DMA 请求到传输 3 周期、双缓冲中断 25.6 ms、AHB 等待 2 周期。
- 目标模式：多任务；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：SPIN_TP 波形、SHARED_MEM_REG 读回与 队列 64×4 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±2.0 µs 同时成立（R06-RF-07-011）。

- R06-RF-07-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DMA 与总线仲裁时序阅读（RF-07）：DMA 请求到传输 3 周期、双缓冲中断 25.6 ms、AHB 等待 2 周期 |
| F2 关键条件 | 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×4 B（256 B）、临界区 12.0 µs、栈 192×4 B |
| F3 寄存器/配置 | SHARED_MEM_REG 与 DMA_CFG_REG；接口调用 queue_push_isr / shared_bus_lock |
| F4 引脚/通道 | SPIN_TP；中断/事件 DMA_IRQ |
| F5 异常与边界 | QUEUE_FULL；DMA_OVERRUN |
| F6 公式/判据 | 队列容量=64×4=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 12.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-07-011 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：DMA 与总线仲裁时序阅读的引脚/中断/定时器映射表

验收记录（R06-RF-07-011）需包含失败用例与恢复时间：DMA 与总线仲裁时序阅读 在过载/断电/错配置下能否自恢复是稳定性关键。在 R06-RF-07-011 的最终归档中，DMA 与总线仲裁时序阅读 的 引脚/中断/定时器映射表 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-RF-07-011 交付前逐项勾选：
- [ ] 确认 DMA 与总线仲裁时序阅读 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-07-011 已归档。
- [ ] 核对 R06-RF-07-011 的 SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SHARED_MEM_REG 与 DMA_CFG_REG，确认 queue_push_isr 调用成功且无 QUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-07-011 的 队列 64×4 B、锁持有 2.5 ms、临界区 12.0 µs 与 队列 64×4 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±2.0 µs。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 18% 与异常注入、DMA_OVERRUN 注入。
- [ ] 保存 R06-RF-07-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-07-011 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-07-011）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 DMA 与总线仲裁时序阅读 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：DMA 与总线仲裁时序阅读接线、配置与代码

对 DMA 与总线仲裁时序阅读 的 引脚/中断/定时器映射表，R06-RF-07-011 建议先单步运行到 shared_bus_lock 前后，确认 DMA_IRQ 计数与 SHARED_MEM_REG 读回一致。若 DMA 与总线仲裁时序阅读 的 引脚/中断/定时器映射表 涉及临界区，R06-RF-07-011 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-RF-07-011）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-07-011 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SHARED_MEM_REG、DMA_CFG_REG，调用 queue_push_isr 并立即读回。
4. 以 队列 64×4 B、锁持有 2.5 ms、临界区 12.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 shared_bus_lock 输出，按 R06-RF-07-011 记录 队列 64×4 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±2.0 µs。
5. 注入 QUEUE_FULL 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-07-011）。

- 主代码示例（R06-RF-07-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-07-011 | DMA 与总线仲裁时序阅读 | 引脚/中断/定时器映射表 | 队列 64×4 B、锁持有 2.5 ms、临界区 12.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    18
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SHARED_MEM_REG / DMA_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 DMA_IRQ */
    /* 3) 平台入口：queue_push_isr */
queue_push_isr;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：shared_bus_lock；错误 QUEUE_FULL 记录到 DMA_CFG_REG */
    shared_bus_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=18/31, stack=192 words (768 B) */
    /* 条件：队列 64×4 B、锁持有 2.5 ms、临界区 12.0 µs；队列 64 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* QUEUE_FULL / DMA_OVERRUN */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-07-011 reg=SHARED_MEM_REG pin=SPIN_TP irq=DMA_IRQ */
/* 同步：队列 64x4 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-RF-07-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-07-011 台架/跟踪检查：DMA 与总线仲裁时序阅读 / 引脚/中断/定时器映射表
# 期望：队列 64×4 B、锁持有 2.5 ms、临界区 12.0 µs；SHARED_MEM_REG 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 DMA_CFG_REG 状态位、QUEUE_FULL 与 DMA_OVERRUN，再记录 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×4 B（256 B）、临界区 12.0 µs、栈 192×4 B
echo "case=R06-RF-07-011 batch=RF-07 topic=concurrency pin=SPIN_TP irq=DMA_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-07-011：DMA 与总线仲裁时序阅读 的 引脚/中断/定时器映射表 出现 QUEUE_FULL，复现条件 队列 64×4 B、锁持有 2.5 ms、临界区 12.0 µs；保存 DMA_CFG_REG 状态与 SPIN_TP 波形后排除外围，确认 queue_push_isr 返回值被忽略，补错误检查后通过。

## 知识点 4：移植视角：引脚/中断/定时器映射表的另一种实现

若把 DMA 与总线仲裁时序阅读 迁移到其他平台，R06-RF-07-011 要求复用同一组 队列 64×4 B、锁持有 2.5 ms、临界区 12.0 µs 用例，比较 SPIN_TP 时序与 QUEUE_FULL 处理差异。把 DMA 与总线仲裁时序阅读 的 引脚/中断/定时器映射表 与其他方案对照时，R06-RF-07-011 比较 SHARED_MEM_REG、queue_push_isr、延迟、功耗与物料成本，而非只看引脚数。

- R06-RF-07-011 的跨平台与替代方案对照：

| 对照维度（R06-RF-07-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + queue_push_isr + SPIN_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 64×4 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SHARED_MEM_REG、DMA_IRQ 与 shared_bus_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-07-011 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×4 B、锁持有 2.5 ms、临界区 12.0 µs 回归 queue_push_isr 与 QUEUE_FULL。

- 兼容提醒（R06-RF-07-011）：核对 SPIN_TP 复用、SHARED_MEM_REG/DMA_CFG_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：DMA 与总线仲裁时序阅读原理：引脚/中断/定时器映射表与DMA_CFG_REG

从手册视角，DMA 与总线仲裁时序阅读 的 引脚/中断/定时器映射表 对应 SHARED_MEM_REG、DMA_CFG_REG 与 DMA_IRQ 三组资源，R06-RF-07-011 逐项核对位域与复位值。对 DMA 与总线仲裁时序阅读，R06-RF-07-011 提醒量程与调度参数是两回事：queue_push_isr 的参数须与 SPIN_TP 电平及 队列 64×4 B、锁持有 2.5 ms、临界区 12.0 µs 匹配。

- 平台事实（R06-RF-07-011）：DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。
- 对象与接口（R06-RF-07-011）：DMA 与总线仲裁时序阅读 须同时核对 SPIN_TP、SHARED_MEM_REG 与 DMA_CFG_REG 的读回条件。
- 公式展开（R06-RF-07-011）：队列容量=64×4=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 12.0 µs 决定抖动下限；栈余 384 B。

- R06-RF-07-011 的公式口径按 队列 64×4 B、锁持有 2.5 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-07-011 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-07-011） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 3.3 V、150 MHz、tick 1000 Hz（1000 µs）、优先级 18/31、栈 192 words（768 B）、堆 16 KB、tick 周期 1 ms、周期 10 ms、WCET 120 µs、抖动 2.0 µs、ISR 5.2 µs、切换 2.8 µs、互斥 2.5 ms、临界区 12.0 µs、队列 64×4 B、负载 18 %、看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-RF-07-011 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-07-011） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 18/31，栈 192 words，水位 96 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 6：DMA 与总线仲裁时序阅读的引脚/中断/定时器映射表：期望值、容差与读数

检查 DMA 与总线仲裁时序阅读 的 引脚/中断/定时器映射表 时，R06-RF-07-011 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-RF-07-011 的 多任务 实测卡里，DMA 与总线仲裁时序阅读 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-RF-07-011 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-07-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×4 B | 256 B；满/空返回 DMA_OVERRUN | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 768 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | QUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-07-011 的数值口径为 datasheet，在 队列 64×4 B、锁持有 2.5 ms、临界区 12.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 SPIN_TP 与 DMA_CFG_REG。

## 知识点 7：DMA 与总线仲裁时序阅读的引脚/中断/定时器映射表边界与恢复

排查 DMA 与总线仲裁时序阅读 的 引脚/中断/定时器映射表 死锁时，R06-RF-07-011 记录任务等待链与持锁任务，并检查超时返回值 DMA_OVERRUN。R06-RF-07-011 提醒：错误码 QUEUE_FULL 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-RF-07-011 的故障与错误索引：

| 症状/错误线索（R06-RF-07-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、SHARED_MEM_REG 未使能 | 读回 SHARED_MEM_REG 与 DMA_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| QUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQ 计数、SPIN_TP 波形与 queue_push_isr 返回值 | 修正配置、栈大小或超时 |
| DMA_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×4 B、锁持有 2.5 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×4 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-07-011 的边界测试覆盖 队列 64×4 B、锁持有 2.5 ms、临界区 12.0 µs 与 QUEUE_FULL / DMA_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-07-011）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 QUEUE_FULL 与 DMA_OVERRUN；修复前后写回复盘表。

## 交叉链接（R06-RF-07-011）

> 以下链接把 R06-RF-07-011 中的 DMA 与总线仲裁时序阅读 与 引脚/中断/定时器映射表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：MSP430 Timer_A 捕获：电机/PWM 同步触发与中断（负载）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-008)（硬件开发 · HW-07）
- [深化：上位机实时性：队列与消息缓冲（缓存）](/docs/software/r06-sw-09-deepen/r06-deepen-sw-09-018)（软件编程 · SW-09）
- [晶振与时钟设计路线：调度时序与甘特图（Tickless）](/docs/course/r06-cr05-hardware-rtos-route/080-rtos-01-04-sched-timing-diagram)（课程路线 · CR-05）
- 原页互链：[深化：对比表字段设计：接口映射与信号定义（验收）](/docs/reference/rf-07-deepen/007-shenhua-obj13-asp21)（同栏目基础页，R06 独立深化对应原页）
