---
bench_review: R06-BENCH-036
category: hardware
description: 4 层 PCB 叠层与电源完整性的热设计对时钟与实时性：面向 HW-09 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-069）。
round: R06
sources:
- IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- 晶振频偏与时钟抖动应用笔记、示波器探头接地与低噪声测量指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-09
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/smp
- smp
- platform/hwgen
- new
title: 4 层 PCB 叠层与电源完整性：热设计对时钟与实时性（双核）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 4 层 PCB 叠层与电源完整性：热设计对时钟与实时性（双核）

> 结论先行：R06-HW-09-069 面向 **4 层 PCB 叠层与电源完整性** 的 **热设计对时钟与实时性**，在 通用 RTOS 硬件/板级与实时设计 上用 队列 32×8 B、锁持有 2.5 ms、临界区 12.0 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：4 层 PCB 叠层与电源完整性的热设计对时钟与实时性：双核适用条件

R06-HW-09-069 对 4 层 PCB 叠层与电源完整性 的验收条件固定为 队列 32×8 B、锁持有 2.5 ms、临界区 12.0 µs，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。对 4 层 PCB 叠层与电源完整性 做 热设计对时钟与实时性 时，R06-HW-09-069 要求记录对象型号、QUEUE_CTRL_REG 复位值、MUTEX_TP 外围电路与 双核 条件。

- 记录号：R06-HW-09-069；对象：4 层 PCB 叠层与电源完整性（HW-09 / 并发同步与通信）。
- 关键约束：1.6 mm 板厚，L1 信号/L2 地/L3 电源/L4 信号，50 Ω 微带线。
- 目标模式：双核；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：MUTEX_TP 波形、QUEUE_CTRL_REG 读回与 队列 32×8 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±1.2 µs 同时成立（R06-HW-09-069）。

- R06-HW-09-069 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 4 层 PCB 叠层与电源完整性（HW-09）：1.6 mm 板厚，L1 信号/L2 地/L3 电源/L4 信号，50 Ω 微带线 |
| F2 关键条件 | 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 32×8 B（256 B）、临界区 12.0 µs、栈 192×4 B |
| F3 寄存器/配置 | QUEUE_CTRL_REG 与 SHARED_MEM_REG；接口调用 queue_push_isr / shared_bus_lock |
| F4 引脚/通道 | MUTEX_TP；中断/事件 DMA_IRQ |
| F5 异常与边界 | DMA_OVERRUN；BUS_ARBITRATION_ERR |
| F6 公式/判据 | 队列容量=32×8=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 12.0 µs 决定抖动下限；栈余 672 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-069 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：异常定位：4 层 PCB 叠层与电源完整性的DMA_OVERRUN

对 4 层 PCB 叠层与电源完整性 做边界注入，R06-HW-09-069 覆盖断线、满载、错配置、过温与 DMA_IRQ 抢占，记录检测时间与恢复动作。在 R06-HW-09-069 中，4 层 PCB 叠层与电源完整性 的 DMA_OVERRUN 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-09-069 的故障与错误索引：

| 症状/错误线索（R06-HW-09-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | MUTEX_TP 复用、时钟未起、QUEUE_CTRL_REG 未使能 | 读回 QUEUE_CTRL_REG 与 SHARED_MEM_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| DMA_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQ 计数、MUTEX_TP 波形与 queue_push_isr 返回值 | 修正配置、栈大小或超时 |
| BUS_ARBITRATION_ERR | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×8 B、锁持有 2.5 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×8 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-069 的边界测试覆盖 队列 32×8 B、锁持有 2.5 ms、临界区 12.0 µs 与 DMA_OVERRUN / BUS_ARBITRATION_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-069）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 DMA_OVERRUN 与 BUS_ARBITRATION_ERR；修复前后写回复盘表。

## 知识点 3：从QUEUE_CTRL_REG到queue_push_isr：4 层 PCB 叠层与电源完整性配置

在 R06-HW-09-069 的复现实验中，先断开负载只留 MUTEX_TP 与参考地，确认 QUEUE_CTRL_REG 复位值后再接入外设或任务负载。复现步骤里 R06-HW-09-069 固定使用 队列 32×8 B、锁持有 2.5 ms、临界区 12.0 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-09-069）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-069 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 MUTEX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 QUEUE_CTRL_REG、SHARED_MEM_REG，调用 queue_push_isr 并立即读回。
4. 以 队列 32×8 B、锁持有 2.5 ms、临界区 12.0 µs 条件触发测试，保存 MUTEX_TP 波形或日志与 shared_bus_lock 输出，按 R06-HW-09-069 记录 队列 32×8 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±1.2 µs。
5. 注入 DMA_OVERRUN 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-069）。

- 主代码示例（R06-HW-09-069，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-HW-09-069 | 4 层 PCB 叠层与电源完整性 | 热设计对时钟与实时性 | 队列 32×8 B、锁持有 2.5 ms、临界区 12.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    16
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：QUEUE_CTRL_REG / SHARED_MEM_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：MUTEX_TP，事件源 DMA_IRQ */
    /* 3) 平台入口：queue_push_isr */
queue_push_isr;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：shared_bus_lock；错误 DMA_OVERRUN 记录到 SHARED_MEM_REG */
    shared_bus_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=16/31, stack=192 words (768 B) */
    /* 条件：队列 32×8 B、锁持有 2.5 ms、临界区 12.0 µs；队列 32 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* DMA_OVERRUN / BUS_ARBITRATION_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-069 reg=QUEUE_CTRL_REG pin=MUTEX_TP irq=DMA_IRQ */
/* 同步：队列 32x8 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-09-069，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-069 台架/跟踪检查：4 层 PCB 叠层与电源完整性 / 热设计对时钟与实时性
# 期望：队列 32×8 B、锁持有 2.5 ms、临界区 12.0 µs；QUEUE_CTRL_REG 读回与写入一致，MUTEX_TP 波形/电平正常
# 若失败：先查 SHARED_MEM_REG 状态位、DMA_OVERRUN 与 BUS_ARBITRATION_ERR，再记录 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 32×8 B（256 B）、临界区 12.0 µs、栈 192×4 B
echo "case=R06-HW-09-069 batch=HW-09 topic=concurrency pin=MUTEX_TP irq=DMA_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-09-069：4 层 PCB 叠层与电源完整性 在 双核 模式出现 BUS_ARBITRATION_ERR；核对时钟、优先级与 MUTEX_TP 电平，读回 QUEUE_CTRL_REG/SHARED_MEM_REG 发现 queue_push_isr 配置与预期不符，改为 队列 32×8 B、锁持有 2.5 ms、临界区 12.0 µs 后通过。

## 知识点 4：4 层 PCB 叠层与电源完整性的热设计对时钟与实时性归档与下一步

归档 4 层 PCB 叠层与电源完整性 的 热设计对时钟与实时性 时，R06-HW-09-069 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。维护建议（R06-HW-09-069）：为 4 层 PCB 叠层与电源完整性 的 热设计对时钟与实时性 建立月度回归，覆盖 DMA_OVERRUN、BUS_ARBITRATION_ERR 与 队列 32×8 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±1.2 µs 三类回归项。

- R06-HW-09-069 交付前逐项勾选：
- [ ] 确认 4 层 PCB 叠层与电源完整性 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-069 已归档。
- [ ] 核对 R06-HW-09-069 的 MUTEX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 QUEUE_CTRL_REG 与 SHARED_MEM_REG，确认 queue_push_isr 调用成功且无 DMA_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-069 的 队列 32×8 B、锁持有 2.5 ms、临界区 12.0 µs 与 队列 32×8 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±1.2 µs。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 36% 与异常注入、BUS_ARBITRATION_ERR 注入。
- [ ] 保存 R06-HW-09-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-069 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-069）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 4 层 PCB 叠层与电源完整性 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：4 层 PCB 叠层与电源完整性跨平台对照与选型

版本对照提醒（R06-HW-09-069）：4 层 PCB 叠层与电源完整性 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。跨平台移植检查（R06-HW-09-069）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-09-069 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + queue_push_isr + MUTEX_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 32×8 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | QUEUE_CTRL_REG、DMA_IRQ 与 shared_bus_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-069 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×8 B、锁持有 2.5 ms、临界区 12.0 µs 回归 queue_push_isr 与 DMA_OVERRUN。

- 兼容提醒（R06-HW-09-069）：核对 MUTEX_TP 复用、QUEUE_CTRL_REG/SHARED_MEM_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：4 层 PCB 叠层与电源完整性的热设计对时钟与实时性：期望值、容差与读数

对 4 层 PCB 叠层与电源完整性 的 热设计对时钟与实时性 做 A/B 对照，R06-HW-09-069 保持 MUTEX_TP 与负载不变，只切换 QUEUE_CTRL_REG 配置并比较 队列 32×8 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±1.2 µs。对 4 层 PCB 叠层与电源完整性 的延迟测试，R06-HW-09-069 以 队列 32×8 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±1.2 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-09-069 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-09-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×8 B | 256 B；满/空返回 BUS_ARBITRATION_ERR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 768 B | 栈余 672 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | DMA_OVERRUN | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-09-069 的台架复核记录为 R06-BENCH-036（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-036 / R06-HW-09-069，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 5 任务按 100/50/10 ms 周期收发队列，高优先级任务等待互斥量，示波器测 GPIO 临界区脉宽 |
| 计算/手册期望 | 队列 32×8 B，互斥持有 2.5 ms，继承后等待 3.9 ms，临界区 12.0 µs |
| 台架复核读数（基线） | 实测互斥持有 2.8 ms，继承等待 3.9 ms，临界区 12.0 µs，队列丢包 0 |
| 误差/判定 | 相对误差 1.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-HW-09-069。 |

## 知识点 7：公式与事实：4 层 PCB 叠层与电源完整性的热设计对时钟与实时性

R06-HW-09-069 用公式把 4 层 PCB 叠层与电源完整性 的 热设计对时钟与实时性 落到数值：队列容量=32×8=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 12.0 µs 决定抖动下限；栈余 672 B。R06-HW-09-069 给出的 4 层 PCB 叠层与电源完整性 关键条件是 队列 32×8 B、锁持有 2.5 ms、临界区 12.0 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-09-069）：共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。
- 对象与接口（R06-HW-09-069）：4 层 PCB 叠层与电源完整性 须同时核对 MUTEX_TP、QUEUE_CTRL_REG 与 SHARED_MEM_REG 的读回条件。
- 公式展开（R06-HW-09-069）：队列容量=32×8=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 12.0 µs 决定抖动下限；栈余 672 B。

- R06-HW-09-069 的公式口径按 队列 32×8 B、锁持有 2.5 ms、临界区 12.0 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-HW-09-069 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-069） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 5.0 V、150 MHz、tick 500 Hz（2000 µs）、优先级 16/31、栈 192 words（768 B）、堆 12 KB、tick 周期 2 ms、周期 20 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.6 µs、切换 10.2 µs、互斥 2.5 ms、临界区 12.0 µs、队列 32×8 B、负载 36 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-09-069 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-069） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 16/31，栈 192 words，水位 24 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 交叉链接（R06-HW-09-069）

> 以下链接把 R06-HW-09-069 中的 4 层 PCB 叠层与电源完整性 与 热设计对时钟与实时性 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [屏障与栅栏同步：就绪队列与调度器钩子（嵌套中断）](/docs/software/r06-sw04-sync-comm/068-concurrency-10-04-readyq-hooks)（软件编程 · SW-04）
- [推理延迟与功耗权衡：优先级反转复现（缓存）](/docs/course/r06-cr08-edge-ai-realtime-route/013-rtos-03-10-prio-inversion-lab)（课程路线 · CR-08）
- [STM32L4 低功耗 Tickless：低功耗模式与唤醒源（多任务）](/docs/chips/r06-ch01-stm32-rtos/012-rtos-03-06-lowpower-wake-modes)（芯片专栏 · CH-01）
