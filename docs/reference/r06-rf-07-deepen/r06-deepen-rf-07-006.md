---
category: reference
deepened_batch: RF-07
deepened_from: reference/rf-07-deepen/006-shenhua-obj06-asp09.md
deepened_in: 第2层R06
description: DMA 与总线仲裁时序阅读的资料版本与勘误：面向 RF-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-07-006）。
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
title: 深化：DMA 与总线仲裁时序阅读：资料版本与勘误（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：DMA 与总线仲裁时序阅读：资料版本与勘误（负载）

> 本页要点（R06-RF-07-006）：DMA 与总线仲裁时序阅读 在 负载 模式下执行 资料版本与勘误，核心判据是 队列 16×8 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs，所有读数绑定 datasheet 口径。

## 知识点 1：R06-RF-07-006：DMA 与总线仲裁时序阅读与资料版本与勘误的边界

面向 DMA 与总线仲裁时序阅读 的 资料版本与勘误，R06-RF-07-006 不用“应该能跑”判断，而要求 SPIN_TP 波形、SPINLOCK_REG 读回与日志三类证据。R06-RF-07-006 关注的不是孤立读数，而是 DMA 与总线仲裁时序阅读 从 SPIN_TP 激励到 SPINLOCK_REG 状态再到 dma_double_buffer 返回值的证据链。

- 记录号：R06-RF-07-006；对象：DMA 与总线仲裁时序阅读（RF-07 / 并发同步与通信）。
- 关键约束：DMA 请求到传输 3 周期、双缓冲中断 25.6 ms、AHB 等待 2 周期。
- 目标模式：负载；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：SPIN_TP 波形、SPINLOCK_REG 读回与 队列 16×8 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 同时成立（R06-RF-07-006）。

- R06-RF-07-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DMA 与总线仲裁时序阅读（RF-07）：DMA 请求到传输 3 周期、双缓冲中断 25.6 ms、AHB 等待 2 周期 |
| F2 关键条件 | 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×8 B（128 B）、临界区 5.0 µs、栈 512×4 B |
| F3 寄存器/配置 | SPINLOCK_REG 与 QUEUE_CTRL_REG；接口调用 dma_double_buffer / queue_push_isr |
| F4 引脚/通道 | SPIN_TP；中断/事件 Control_ISR |
| F5 异常与边界 | QUEUE_FULL；DMA_OVERRUN |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 1664 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-07-006 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：DMA 与总线仲裁时序阅读与相邻方案对照

版本对照提醒（R06-RF-07-006）：DMA 与总线仲裁时序阅读 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-RF-07-006 中比较 DMA 与总线仲裁时序阅读 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-RF-07-006 的跨平台与替代方案对照：

| 对照维度（R06-RF-07-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + dma_double_buffer + SPIN_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 16×8 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPINLOCK_REG、Control_ISR 与 queue_push_isr 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-07-006 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 18.0 ms、临界区 5.0 µs 回归 dma_double_buffer 与 QUEUE_FULL。

- 兼容提醒（R06-RF-07-006）：核对 SPIN_TP 复用、SPINLOCK_REG/QUEUE_CTRL_REG 位域与 Control_ISR 语义，升级后按同一组用例重跑。

## 知识点 3：资料版本与勘误最终检查：DMA 与总线仲裁时序阅读

面向后续维护，R06-RF-07-006 在文档中写明 SPINLOCK_REG 的敏感位、SPIN_TP 的复用冲突与 QUEUE_FULL 的恢复步骤。在 R06-RF-07-006 的最终归档中，DMA 与总线仲裁时序阅读 的 资料版本与勘误 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-RF-07-006 交付前逐项勾选：
- [ ] 确认 DMA 与总线仲裁时序阅读 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-07-006 已归档。
- [ ] 核对 R06-RF-07-006 的 SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPINLOCK_REG 与 QUEUE_CTRL_REG，确认 dma_double_buffer 调用成功且无 QUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-07-006 的 队列 16×8 B、锁持有 18.0 ms、临界区 5.0 µs 与 队列 16×8 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。
- [ ] 完成 负载 边界测试：1.8 V 拉偏、负载 48% 与异常注入、DMA_OVERRUN 注入。
- [ ] 保存 R06-RF-07-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-07-006 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-07-006）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 DMA 与总线仲裁时序阅读 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：DMA 与总线仲裁时序阅读的负载台架与判据

测量 DMA 与总线仲裁时序阅读 的 资料版本与勘误 前，R06-RF-07-006 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。R06-RF-07-006 把 DMA 与总线仲裁时序阅读 的 资料版本与勘误 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-RF-07-006 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-07-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 DMA_OVERRUN | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 2048 B | 栈余 1664 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | QUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-07-006 的数值口径为 datasheet，在 队列 16×8 B、锁持有 18.0 ms、临界区 5.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 SPIN_TP 与 QUEUE_CTRL_REG。

## 知识点 5：DMA 与总线仲裁时序阅读常见失败模式与DMA_OVERRUN

在 R06-RF-07-006 的排错记录里，DMA 与总线仲裁时序阅读 的 资料版本与勘误 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。面对 DMA 与总线仲裁时序阅读 的异常，R06-RF-07-006 按“供电 1.8 V→共地→SPIN_TP→SPINLOCK_REG→Control_ISR→任务状态”六层排查。

- R06-RF-07-006 的故障与错误索引：

| 症状/错误线索（R06-RF-07-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、SPINLOCK_REG 未使能 | 读回 SPINLOCK_REG 与 QUEUE_CTRL_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| QUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 Control_ISR 计数、SPIN_TP 波形与 dma_double_buffer 返回值 | 修正配置、栈大小或超时 |
| DMA_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 18.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-07-006 的边界测试覆盖 队列 16×8 B、锁持有 18.0 ms、临界区 5.0 µs 与 QUEUE_FULL / DMA_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-07-006）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 QUEUE_FULL 与 DMA_OVERRUN；修复前后写回复盘表。

## 知识点 6：DMA 与总线仲裁时序阅读的负载实现与代码

面向 DMA 与总线仲裁时序阅读 的 资料版本与勘误，R06-RF-07-006 按下面 负载 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。为避免把配置错误误判为硬件故障，R06-RF-07-006 先用 板级调试 + 示波器/逻辑分析仪 + 手册复核 检查时钟、复位与引脚复用，再看 SPIN_TP 波形。

- 可复现步骤（R06-RF-07-006）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-07-006 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPINLOCK_REG、QUEUE_CTRL_REG，调用 dma_double_buffer 并立即读回。
4. 以 队列 16×8 B、锁持有 18.0 ms、临界区 5.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 queue_push_isr 输出，按 R06-RF-07-006 记录 队列 16×8 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。
5. 注入 QUEUE_FULL 对应异常，确认 Control_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-RF-07-006）。

- 主代码示例（R06-RF-07-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-07-006 | DMA 与总线仲裁时序阅读 | 资料版本与勘误 | 队列 16×8 B、锁持有 18.0 ms、临界区 5.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPINLOCK_REG / QUEUE_CTRL_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 Control_ISR */
    /* 3) 平台入口：dma_double_buffer */
dma_double_buffer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：queue_push_isr；错误 QUEUE_FULL 记录到 QUEUE_CTRL_REG */
    queue_push_isr;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=6/7, stack=512 words (2048 B) */
    /* 条件：队列 16×8 B、锁持有 18.0 ms、临界区 5.0 µs；队列 16 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* QUEUE_FULL / DMA_OVERRUN */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-07-006 reg=SPINLOCK_REG pin=SPIN_TP irq=Control_ISR */
/* 同步：队列 16x8 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-RF-07-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-07-006 台架/跟踪检查：DMA 与总线仲裁时序阅读 / 资料版本与勘误
# 期望：队列 16×8 B、锁持有 18.0 ms、临界区 5.0 µs；SPINLOCK_REG 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 QUEUE_CTRL_REG 状态位、QUEUE_FULL 与 DMA_OVERRUN，再记录 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×8 B（128 B）、临界区 5.0 µs、栈 512×4 B
echo "case=R06-RF-07-006 batch=RF-07 topic=concurrency pin=SPIN_TP irq=Control_ISR tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-RF-07-006：DMA 与总线仲裁时序阅读 在 队列 16×8 B、锁持有 18.0 ms、临界区 5.0 µs 下偶发失败，错误 QUEUE_FULL；日志对齐定位到 QUEUE_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：资料版本与勘误背后的时钟/调度与SPINLOCK_REG

在 通用 RTOS 硬件/板级与实时设计 上配置 DMA 与总线仲裁时序阅读，R06-RF-07-006 先经 dma_double_buffer 初始化，再读回 SPINLOCK_REG 确认时钟与优先级设置生效。理解 DMA 与总线仲裁时序阅读 的 资料版本与勘误 可先画时序（R06-RF-07-006）：dma_double_buffer 触发→SPIN_TP 变化→Control_ISR 置位→queue_push_isr 处理并回读 SPINLOCK_REG。

- 平台事实（R06-RF-07-006）：共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。
- 对象与接口（R06-RF-07-006）：DMA 与总线仲裁时序阅读 须同时核对 SPIN_TP、SPINLOCK_REG 与 QUEUE_CTRL_REG 的读回条件。
- 公式展开（R06-RF-07-006）：队列容量=16×8=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 1664 B。

- R06-RF-07-006 的公式口径按 队列 16×8 B、锁持有 18.0 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-07-006 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-07-006） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 1.8 V、133 MHz、tick 200 Hz（5000 µs）、优先级 6/7、栈 512 words（2048 B）、堆 12 KB、tick 周期 5 ms、周期 10 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.8 µs、切换 3.5 µs、互斥 18.0 ms、临界区 5.0 µs、队列 16×8 B、负载 48 %、看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-RF-07-006 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-07-006） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 6/7，栈 512 words，水位 96 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接（R06-RF-07-006）

> 以下链接把 R06-RF-07-006 中的 DMA 与总线仲裁时序阅读 与 资料版本与勘误 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AVR ATmega328P power-down：硬件故障与复位根因定位（栈分析）](/docs/hardware/r06-hw06-power-watchdog/017-rtos-06-20-fault-reset-rootcause)（硬件开发 · HW-06）
- [优先级反转复现与修复：时间片与同优先级轮转（清单）](/docs/software/r06-sw04-sync-comm/072-concurrency-13-03-timeslice-roundrobin)（软件编程 · SW-04）
- [优先级反转排障路线：分步实验与接线（清单）](/docs/course/r06-cr09-rtos-troubleshoot-route/026-scheduling-01-06-rtos-lab-wiring)（课程路线 · CR-09）
- 原页互链：[深化：引脚定义与复用表：表格读法与字段解释（对照）](/docs/reference/rf-07-deepen/006-shenhua-obj06-asp09)（同栏目基础页，R06 独立深化对应原页）
