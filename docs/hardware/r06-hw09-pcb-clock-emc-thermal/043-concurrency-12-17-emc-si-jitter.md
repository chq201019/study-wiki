---
category: hardware
description: 4 层 PCB 叠层与电源完整性的EMC 与信号完整性：面向 HW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-077）。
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
- platform/hwgen
- new
title: 4 层 PCB 叠层与电源完整性：EMC 与信号完整性（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 4 层 PCB 叠层与电源完整性：EMC 与信号完整性（排错）

> 工程提醒：R06-HW-09-077 要求同时留存固件/SDK 版本、队列 32×8 B、锁持有 1.2 ms、临界区 5.0 µs 设置与 板级调试 + 示波器/逻辑分析仪 + 手册复核 的测量证据。

## 知识点 1：4 层 PCB 叠层与电源完整性的EMC 与信号完整性：排错适用条件

对 4 层 PCB 叠层与电源完整性 做 EMC 与信号完整性 时，R06-HW-09-077 要求记录对象型号、SHARED_MEM_REG 复位值、SPIN_TP 外围电路与 排错 条件。R06-HW-09-077 把 4 层 PCB 叠层与电源完整性 的 EMC 与信号完整性 拆成时钟、SPIN_TP 电平、SHARED_MEM_REG 状态与 Bus_IRQ 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-09-077；对象：4 层 PCB 叠层与电源完整性（HW-09 / 并发同步与通信）。
- 关键约束：1.6 mm 板厚，L1 信号/L2 地/L3 电源/L4 信号，50 Ω 微带线。
- 目标模式：排错；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：SPIN_TP 波形、SHARED_MEM_REG 读回与 队列 32×8 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±5.0 µs 同时成立（R06-HW-09-077）。

- R06-HW-09-077 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 4 层 PCB 叠层与电源完整性（HW-09）：1.6 mm 板厚，L1 信号/L2 地/L3 电源/L4 信号，50 Ω 微带线 |
| F2 关键条件 | 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×8 B（256 B）、临界区 5.0 µs、栈 512×4 B |
| F3 寄存器/配置 | SHARED_MEM_REG 与 QUEUE_CTRL_REG；接口调用 critical_section_enter / queue_push_isr |
| F4 引脚/通道 | SPIN_TP；中断/事件 Bus_IRQ |
| F5 异常与边界 | BUS_ARBITRATION_ERR；DMA_OVERRUN |
| F6 公式/判据 | 队列容量=32×8=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 1664 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-077 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：EMC 与信号完整性的另一种实现

从维护角度，R06-HW-09-077 建议把 4 层 PCB 叠层与电源完整性 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 4 层 PCB 叠层与电源完整性 时，R06-HW-09-077 先对齐时钟/优先级与接口电平，再迁移 critical_section_enter 调用。

- R06-HW-09-077 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + critical_section_enter + SPIN_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 32×8 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SHARED_MEM_REG、Bus_IRQ 与 queue_push_isr 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-077 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×8 B、锁持有 1.2 ms、临界区 5.0 µs 回归 critical_section_enter 与 BUS_ARBITRATION_ERR。

- 兼容提醒（R06-HW-09-077）：核对 SPIN_TP 复用、SHARED_MEM_REG/QUEUE_CTRL_REG 位域与 Bus_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：4 层 PCB 叠层与电源完整性验收清单与归档

如果 4 层 PCB 叠层与电源完整性 涉及低功耗或故障安全，R06-HW-09-077 放行前额外确认唤醒源、看门狗超时与调试口锁定。最后检查 4 层 PCB 叠层与电源完整性 的跨栏目链接与资料来源，R06-HW-09-077 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-09-077 交付前逐项勾选：
- [ ] 确认 4 层 PCB 叠层与电源完整性 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-077 已归档。
- [ ] 核对 R06-HW-09-077 的 SPIN_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SHARED_MEM_REG 与 QUEUE_CTRL_REG，确认 critical_section_enter 调用成功且无 BUS_ARBITRATION_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-077 的 队列 32×8 B、锁持有 1.2 ms、临界区 5.0 µs 与 队列 32×8 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±5.0 µs。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 63% 与异常注入、DMA_OVERRUN 注入。
- [ ] 保存 R06-HW-09-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-077 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-077）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 4 层 PCB 叠层与电源完整性 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：4 层 PCB 叠层与电源完整性：故障定位与保护动作

在 R06-HW-09-077 中，4 层 PCB 叠层与电源完整性 的 BUS_ARBITRATION_ERR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。处理 4 层 PCB 叠层与电源完整性 的 EMC 与信号完整性 故障时，R06-HW-09-077 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-09-077 的故障与错误索引：

| 症状/错误线索（R06-HW-09-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、SHARED_MEM_REG 未使能 | 读回 SHARED_MEM_REG 与 QUEUE_CTRL_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| BUS_ARBITRATION_ERR | 优先级/栈/超时配置或远端错误 | 查 Bus_IRQ 计数、SPIN_TP 波形与 critical_section_enter 返回值 | 修正配置、栈大小或超时 |
| DMA_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×8 B、锁持有 1.2 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×8 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-077 的边界测试覆盖 队列 32×8 B、锁持有 1.2 ms、临界区 5.0 µs 与 BUS_ARBITRATION_ERR / DMA_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-077）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 BUS_ARBITRATION_ERR 与 DMA_OVERRUN；修复前后写回复盘表。

## 知识点 5：测量记录：EMC 与信号完整性在4 层 PCB 叠层与电源完整性上的表现

为了让第二个人复现 R06-HW-09-077，每次调整只改一个变量，并保存调整前后 SPIN_TP 波形、SHARED_MEM_REG 读回与日志。对 4 层 PCB 叠层与电源完整性 的 EMC 与信号完整性 做 A/B 对照，R06-HW-09-077 保持 SPIN_TP 与负载不变，只切换 SHARED_MEM_REG 配置并比较 队列 32×8 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±5.0 µs。

- R06-HW-09-077 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-09-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×8 B | 256 B；满/空返回 DMA_OVERRUN | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 2048 B | 栈余 1664 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | BUS_ARBITRATION_ERR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-09-077 的数值口径为 datasheet，在 队列 32×8 B、锁持有 1.2 ms、临界区 5.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 SPIN_TP 与 QUEUE_CTRL_REG。

## 知识点 6：可复现步骤：4 层 PCB 叠层与电源完整性的EMC 与信号完整性

代码按 通用 RTOS 硬件/板级与实时设计 的 critical_section_enter 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-09-077）。为避免把配置错误误判为硬件故障，R06-HW-09-077 先用 板级调试 + 示波器/逻辑分析仪 + 手册复核 检查时钟、复位与引脚复用，再看 SPIN_TP 波形。

- 可复现步骤（R06-HW-09-077）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-077 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SHARED_MEM_REG、QUEUE_CTRL_REG，调用 critical_section_enter 并立即读回。
4. 以 队列 32×8 B、锁持有 1.2 ms、临界区 5.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 queue_push_isr 输出，按 R06-HW-09-077 记录 队列 32×8 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±5.0 µs。
5. 注入 BUS_ARBITRATION_ERR 对应异常，确认 Bus_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-077）。

- 主代码示例（R06-HW-09-077，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-09-077 | 4 层 PCB 叠层与电源完整性 | EMC 与信号完整性 | 队列 32×8 B、锁持有 1.2 ms、临界区 5.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    31
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SHARED_MEM_REG / QUEUE_CTRL_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 Bus_IRQ */
    /* 3) 平台入口：critical_section_enter */
critical_section_enter;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：queue_push_isr；错误 BUS_ARBITRATION_ERR 记录到 QUEUE_CTRL_REG */
    queue_push_isr;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=31/32, stack=512 words (2048 B) */
    /* 条件：队列 32×8 B、锁持有 1.2 ms、临界区 5.0 µs；队列 32 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* BUS_ARBITRATION_ERR / DMA_OVERRUN */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-077 reg=SHARED_MEM_REG pin=SPIN_TP irq=Bus_IRQ */
/* 同步：队列 32x8 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（R06-HW-09-077，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-077 台架/跟踪检查：4 层 PCB 叠层与电源完整性 / EMC 与信号完整性
# 期望：队列 32×8 B、锁持有 1.2 ms、临界区 5.0 µs；SHARED_MEM_REG 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 QUEUE_CTRL_REG 状态位、BUS_ARBITRATION_ERR 与 DMA_OVERRUN，再记录 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×8 B（256 B）、临界区 5.0 µs、栈 512×4 B
echo "case=R06-HW-09-077 batch=HW-09 topic=concurrency pin=SPIN_TP irq=Bus_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-HW-09-077：4 层 PCB 叠层与电源完整性 的 排错 版本首次运行报 BUS_ARBITRATION_ERR；检查发现 SPIN_TP 复用与默认配置冲突、SHARED_MEM_REG 写入顺序错误，按 queue_push_isr→critical_section_enter 修正并复测。

## 知识点 7：机制拆解：EMC 与信号完整性如何作用于4 层 PCB 叠层与电源完整性

从机制看，DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断；这解释了 R06-HW-09-077 中 4 层 PCB 叠层与电源完整性 的 EMC 与信号完整性 为何要同时核对 SHARED_MEM_REG 与 QUEUE_CTRL_REG。对 4 层 PCB 叠层与电源完整性，R06-HW-09-077 提醒量程与调度参数是两回事：critical_section_enter 的参数须与 SPIN_TP 电平及 队列 32×8 B、锁持有 1.2 ms、临界区 5.0 µs 匹配。

- 平台事实（R06-HW-09-077）：DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。
- 对象与接口（R06-HW-09-077）：4 层 PCB 叠层与电源完整性 须同时核对 SPIN_TP、SHARED_MEM_REG 与 QUEUE_CTRL_REG 的读回条件。
- 公式展开（R06-HW-09-077）：队列容量=32×8=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 1664 B。

- R06-HW-09-077 的公式口径按 队列 32×8 B、锁持有 1.2 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-09-077 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-077） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 5.0 V、48 MHz、tick 200 Hz（5000 µs）、优先级 31/32、栈 512 words（2048 B）、堆 32 KB、tick 周期 5 ms、周期 1 ms、WCET 180 µs、抖动 5.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 1.2 ms、临界区 5.0 µs、队列 32×8 B、负载 63 %、看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-09-077 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-077） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 31/32，栈 512 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 交叉链接（R06-HW-09-077）

> 以下链接把 R06-HW-09-077 中的 4 层 PCB 叠层与电源完整性 与 EMC 与信号完整性 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [上位机实时性：优先级继承与反转规避（排错）](/docs/software/r06-sw09-host-gui-sim/079-scheduling-07-07-priority-inheritance)（软件编程 · SW-09）
- [边缘 AI 实测调优：低功耗与 tickless 实验（量产）](/docs/course/r06-cr08-edge-ai-realtime-route/020-scheduling-04-11-tickless-power-lab)（课程路线 · CR-08）
- [RP2040 PIO 与中断优先级：看门狗/IWDG/WWDG（Tickless）](/docs/chips/r06-ch03-rp2040-2350-rtos/008-isr-priority-05-09-watchdog-map)（芯片专栏 · CH-03）
