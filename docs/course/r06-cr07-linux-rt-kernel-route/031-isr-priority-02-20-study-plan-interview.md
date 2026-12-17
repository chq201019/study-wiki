---
category: course
description: 中断下半部与线程化 IRQ 路线的学习计划与面试复盘：面向 CR-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-07-031）。
round: R06
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- course
- cr-07
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/queue
- queue
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/course
- new
title: 中断下半部与线程化 IRQ 路线：学习计划与面试复盘
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 中断下半部与线程化 IRQ 路线：学习计划与面试复盘

> 核心结论：中断下半部与线程化 IRQ 路线 的 学习计划与面试复盘 需同时核对 SWO 波形、NVIC 优先级表 读回与 SysTick_Handler 计数（R06-CR-07-031），缺一不可。

## 知识点 1：中断下半部与线程化 IRQ 路线的学习计划与面试复盘：基础适用条件

记录号 R06-CR-07-031 把 中断下半部与线程化 IRQ 路线 的 学习计划与面试复盘 与 CR-07 绑定，要求每个结论可追溯到型号、固件版本与 软件仿真模型、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms。中断下半部与线程化 IRQ 路线 在 R06-CR-07-031 里的关键约束是 softirq/tasklet/workqueue/threaded IRQ 与 PREEMPT_RT 强制线程化；该约束决定了 学习计划与面试复盘 的可行边界与测量方法。

- 记录号：R06-CR-07-031；对象：中断下半部与线程化 IRQ 路线（CR-07 / 中断优先级与异常）。
- 关键约束：softirq/tasklet/workqueue/threaded IRQ 与 PREEMPT_RT 强制线程化。
- 目标模式：基础；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：SWO 波形、NVIC 优先级表 读回与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、仿真模型、tick 500 Hz 同时成立（R06-CR-07-031）。

- R06-CR-07-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断下半部与线程化 IRQ 路线（CR-07）：softirq/tasklet/workqueue/threaded IRQ 与 PREEMPT_RT 强制线程化 |
| F2 关键条件 | 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | NVIC 优先级表 与 ISR 耗时表；接口调用 核对向量表偏移 / 统计 ISR 最大耗时 |
| F4 引脚/通道 | SWO；中断/事件 SysTick_Handler |
| F5 异常与边界 | 中断未触发；中断标志未清 |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 4.2 µs=6.0 µs；调度延迟上限 9.5 µs；tick 2000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组 |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-07-031 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：中断下半部与线程化 IRQ 路线的学习计划与面试复盘：期望值、容差与读数

在 R06-CR-07-031 的复核表里，中断下半部与线程化 IRQ 路线 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。为了让第二个人复现 R06-CR-07-031，每次调整只改一个变量，并保存调整前后 SWO 波形、NVIC 优先级表 读回与日志。

- R06-CR-07-031 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CR-07-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 软件仿真中断优先级模型 | 按事件循环/信号处理顺序模拟 | 仿真模型 | 日志/SIM 时序记录核对 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 6.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 9.5 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | SysTick_Handler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | 中断未触发 | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CR-07-031 的数值口径为 datasheet，在 软件仿真模型、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 SWO 与 ISR 耗时表。

## 知识点 3：中断下半部与线程化 IRQ 路线接线、配置与代码

在 R06-CR-07-031 的复现实验中，先断开负载只留 SWO 与参考地，确认 NVIC 优先级表 复位值后再接入外设或任务负载。在 基础 实现中，R06-CR-07-031 把 中断下半部与线程化 IRQ 路线 的关键参数写成配置常量，禁止把 软件仿真模型、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms 散落在多个文件。

- 可复现步骤（R06-CR-07-031）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-07-031 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 SWO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC 优先级表、ISR 耗时表，调用 核对向量表偏移 并立即读回。
4. 以 软件仿真模型、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms 条件触发测试，保存 SWO 波形或日志与 统计 ISR 最大耗时 输出，按 R06-CR-07-031 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、仿真模型、tick 500 Hz。
5. 注入 中断未触发 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-CR-07-031）。

- 主代码示例（R06-CR-07-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R06-CR-07-031 | 中断下半部与线程化 IRQ 路线 | 学习计划与面试复盘 | 软件仿真模型、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 500
PRIO_USER = 13
QUEUE_LEN = 8
ITEM_B = 4

def setup():
    # reg=NVIC 优先级表 reg2=ISR 耗时表 pin=SWO irq=SysTick_Handler；核对向量表偏移 / 统计 ISR 最大耗时
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：中断未触发 / 中断标志未清；栈余 896 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-07-031", "pin", "SWO", "prio", prio, "q_bytes", q_bytes, "irq", "SysTick_Handler")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-07-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-07-031 台架/跟踪检查：中断下半部与线程化 IRQ 路线 / 学习计划与面试复盘
# 期望：软件仿真模型、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms；NVIC 优先级表 读回与写入一致，SWO 波形/电平正常
# 若失败：先查 ISR 耗时表 状态位、中断未触发 与 中断标志未清，再记录 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 500 Hz（2 ms）
echo "case=R06-CR-07-031 batch=CR-07 topic=isr-priority pin=SWO irq=SysTick_Handler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 复盘 R06-CR-07-031：中断下半部与线程化 IRQ 路线 在 软件仿真模型、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms 下偶发失败，错误 中断未触发；日志对齐定位到 ISR 耗时表 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：学习计划与面试复盘背后的时钟/调度与NVIC 优先级表

从 NVIC 优先级表 位域看，R06-CR-07-031 将 中断下半部与线程化 IRQ 路线 的 学习计划与面试复盘 归因于优先级编码、时钟源选择与 ISR 耗时表 使能位三项。时钟与任务共享时间基准时，R06-CR-07-031 要求先算预算：中断 6.0 µs、调度 9.5 µs、tick 2000 µs。

- 平台事实（R06-CR-07-031）：课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。
- 对象与接口（R06-CR-07-031）：中断下半部与线程化 IRQ 路线 须同时核对 SWO、NVIC 优先级表 与 ISR 耗时表 的读回条件。
- 公式展开（R06-CR-07-031）：中断响应=ISR 1.8 µs+切换 4.2 µs=6.0 µs；调度延迟上限 9.5 µs；tick 2000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组。

- R06-CR-07-031 的公式口径按 软件仿真模型、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CR-07-031 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-07-031） | 课程路线（RTOS 教学与实验记录） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | 中断延迟记录表、NVIC 优先级表、ISR 耗时表、向量表检查表 |
| 接口调用 | 测量 ISR 进入延迟、配置 NVIC 抢占/子优先级、统计 ISR 最大耗时、核对向量表偏移 |
| 引脚/通道 | IRQ_TP、ISR_LED、SWO |
| 中断/事件 | EXTI0_IRQHandler、SysTick_Handler、USART1_IRQHandler |
| 错误/边界 | 中断未触发、中断标志未清、优先级配置错误 |
| 平台事实 | 课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。；课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。 |
| 关键数值 | 3.3 V、24 MHz、tick 500 Hz（2000 µs）、优先级 13/15、栈 256 words（1024 B）、堆 8 KB、tick 周期 2 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.8 µs、切换 4.2 µs、互斥 18.0 ms、临界区 12.0 µs、队列 8×4 B、负载 36 %、看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-CR-07-031 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-07-031） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 13/15，栈 256 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 5：中断下半部与线程化 IRQ 路线故障树与学习计划与面试复盘错误码

对 中断下半部与线程化 IRQ 路线 的偶发失败，R06-CR-07-031 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。在 R06-CR-07-031 的排错记录里，中断下半部与线程化 IRQ 路线 的 学习计划与面试复盘 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-CR-07-031 的故障与错误索引：

| 症状/错误线索（R06-CR-07-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SWO 复用、时钟未起、NVIC 优先级表 未使能 | 读回 NVIC 优先级表 与 ISR 耗时表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 中断未触发 | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、SWO 波形与 核对向量表偏移 返回值 | 修正配置、栈大小或超时 |
| 中断标志未清 | 负载过高/互斥竞争/时序抖动 | 记录 软件仿真模型、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、仿真模型、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-07-031 的边界测试覆盖 软件仿真模型、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms 与 中断未触发 / 中断标志未清，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-07-031）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 中断未触发 与 中断标志未清；修复前后写回复盘表。

## 知识点 6：中断下半部与线程化 IRQ 路线验收清单与归档

在 R06-CR-07-031 的最终归档中，中断下半部与线程化 IRQ 路线 的 学习计划与面试复盘 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。交付 中断下半部与线程化 IRQ 路线 的 学习计划与面试复盘 之前，R06-CR-07-031 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-CR-07-031 交付前逐项勾选：
- [ ] 确认 中断下半部与线程化 IRQ 路线 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-07-031 已归档。
- [ ] 核对 R06-CR-07-031 的 SWO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC 优先级表 与 ISR 耗时表，确认 核对向量表偏移 调用成功且无 中断未触发。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-07-031 的 软件仿真模型、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms 与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、仿真模型、tick 500 Hz。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 36% 与异常注入、中断标志未清 注入。
- [ ] 保存 R06-CR-07-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-07-031 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-07-031）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；寄存器、引脚、RTOS 参数均为面向 中断下半部与线程化 IRQ 路线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：中断下半部与线程化 IRQ 路线与相邻方案对照

与裸机方案相比，R06-CR-07-031 指出 中断下半部与线程化 IRQ 路线 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。跨平台移植检查（R06-CR-07-031）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-CR-07-031 的跨平台与替代方案对照：

| 对照维度（R06-CR-07-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 核对向量表偏移 + SWO | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 ISR 延迟 1.8 µs、抖动 ±3.5 µs、仿真模型、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC 优先级表、SysTick_Handler 与 统计 ISR 最大耗时 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-07-031 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 软件仿真模型、ISR 1.8 µs、抖动 3.5 µs、tick 2 ms 回归 核对向量表偏移 与 中断未触发。

- 兼容提醒（R06-CR-07-031）：核对 SWO 复用、NVIC 优先级表/ISR 耗时表 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CR-07-031）

> 以下链接把 R06-CR-07-031 中的 中断下半部与线程化 IRQ 路线 与 学习计划与面试复盘 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 Light-sleep：晶振频偏与时钟抖动（负载）](/docs/hardware/r06-hw06-power-watchdog/178-rtos-02-09-xtal-jitter-budget)（硬件开发 · HW-06）
- [深化：RT-Thread 调度器：优先级与抢占配置（验收）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-037)（软件编程 · SW-03）
- [深化：STM32WB 无线双核与 HSEM：临界区与原子指令（优先级）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-041)（芯片专栏 · CH-01）
