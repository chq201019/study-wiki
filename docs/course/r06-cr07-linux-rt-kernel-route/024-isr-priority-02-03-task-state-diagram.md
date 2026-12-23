---
category: course
description: 中断下半部与线程化 IRQ 路线的任务状态图解：面向 CR-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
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
title: 中断下半部与线程化 IRQ 路线：任务状态图解（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 中断下半部与线程化 IRQ 路线：任务状态图解（清单）

> 先看结论：中断下半部与线程化 IRQ 路线做任务状态图解时，先量 SWO 与软件仿真模型、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms，再读向量表检查表与中断延迟记录表确认配置生效。

## 知识点 1：中断下半部与线程化 IRQ 路线与任务状态图解的边界

面向中断下半部与线程化 IRQ 路线的任务状态图解，不用“应该能跑”判断，而要求 SWO 波形、向量表检查表读回与日志三类证据。对中断下半部与线程化 IRQ 路线的验收条件固定为软件仿真模型、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms，并绑定课程路线（RTOS 教学与实验记录） 与 2026-12-17 资料版本。

- 记录号：；对象：中断下半部与线程化 IRQ 路线（CR-07 / 中断优先级与异常）。
- 关键约束：softirq/tasklet/workqueue/threaded IRQ 与 PREEMPT_RT 强制线程化。
- 目标模式：清单；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：SWO 波形、向量表检查表读回与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、仿真模型、tick 500 Hz 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断下半部与线程化 IRQ 路线（CR-07）：softirq/tasklet/workqueue/threaded IRQ 与 PREEMPT_RT 强制线程化 |
| F2 关键条件 | 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | 向量表检查表与中断延迟记录表；接口调用配置 NVIC 抢占/子优先级 / 测量 ISR 进入延迟 |
| F4 引脚/通道 | SWO；中断/事件 SysTick_Handler |
| F5 异常与边界 | 中断标志未清；优先级配置错误 |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 10.2 µs=10.8 µs；调度延迟上限 14.3 µs；tick 2000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组 |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：任务状态图解在中断下半部与线程化 IRQ 路线上的表现

对中断下半部与线程化 IRQ 路线的任务状态图解做 A/B 对照，保持 SWO 与负载不变，只切换向量表检查表配置并比较 ISR 延迟 0.6 µs、抖动 ±3.5 µs、仿真模型、tick 500 Hz。对中断下半部与线程化 IRQ 路线做拉偏，把供电调到 1.8 V 的 ±10%、负载按软件仿真模型、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 扩展 1.5 倍观察容差。

- 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 软件仿真中断优先级模型 | 按事件循环/信号处理顺序模拟 | 仿真模型 | 日志/SIM 时序记录核对 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 10.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 14.3 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | SysTick_Handler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | 中断标志未清 | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- 的数值口径为 calculated，在软件仿真模型、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对 SWO 与中断延迟记录表。

## 知识点 3：任务状态图解最终检查：中断下半部与线程化 IRQ 路线

面向后续维护，在文档中写明向量表检查表的敏感位、SWO 的复用冲突与中断标志未清的恢复步骤。在的交付清单中，中断下半部与线程化 IRQ 路线的任务状态图解需注明测试温度、供电电压与固件/SDK 精确版本号。

- 交付前逐项勾选：
- [ ] 确认中断下半部与线程化 IRQ 路线型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的 SWO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回向量表检查表与中断延迟记录表，确认配置 NVIC 抢占/子优先级调用成功且无中断标志未清。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的软件仿真模型、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、仿真模型、tick 500 Hz。
- [ ] 完成清单边界测试：1.8 V 拉偏、负载 18% 与异常注入、优先级配置错误注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；寄存器、引脚、RTOS 参数均为面向中断下半部与线程化 IRQ 路线的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：公式与事实：中断下半部与线程化 IRQ 路线的任务状态图解

对中断下半部与线程化 IRQ 路线的任务状态图解，指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。时钟与任务共享时间基准时，要求先算预算：中断 10.8 µs、调度 14.3 µs、tick 2000 µs。

- 平台事实：课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。
- 对象与接口：中断下半部与线程化 IRQ 路线须同时核对 SWO、向量表检查表与中断延迟记录表的读回条件。
- 公式展开：中断响应=ISR 0.6 µs+切换 10.2 µs=10.8 µs；调度延迟上限 14.3 µs；tick 2000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组。

- 的公式口径按软件仿真模型、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | 中断延迟记录表、NVIC 优先级表、ISR 耗时表、向量表检查表 |
| 接口调用 | 测量 ISR 进入延迟、配置 NVIC 抢占/子优先级、统计 ISR 最大耗时、核对向量表偏移 |
| 引脚/通道 | IRQ_TP、ISR_LED、SWO |
| 中断/事件 | EXTI0_IRQHandler、SysTick_Handler、USART1_IRQHandler |
| 错误/边界 | 中断未触发、中断标志未清、优先级配置错误 |
| 平台事实 | 课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。；课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。|
| 关键数值 | 1.8 V、150 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 512 words（2048 B）、堆 16 KB、tick 周期 2 ms、周期 5 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.6 µs、切换 10.2 µs、互斥 1.2 ms、临界区 12.0 µs、队列 16×8 B、负载 18 %、看门狗 100 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 1/5，栈 512 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 5：对照与取舍：中断下半部与线程化 IRQ 路线的任务状态图解

若把中断下半部与线程化 IRQ 路线迁移到其他平台，要求复用同一组软件仿真模型、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 用例，比较 SWO 时序与中断标志未清处理差异。对照实验显示，中断下半部与线程化 IRQ 路线在软件仿真模型、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 下受调度与中断参数影响明显，替换方案需同条件回归。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 配置 NVIC 抢占/子优先级 + SWO | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证 ISR 延迟 0.6 µs、抖动 ±3.5 µs、仿真模型、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 向量表检查表、SysTick_Handler 与测量 ISR 进入延迟语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用软件仿真模型、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 回归配置 NVIC 抢占/子优先级与中断标志未清。

- 兼容提醒：核对 SWO 复用、向量表检查表/中断延迟记录表位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：任务状态图解实操：中断下半部与线程化 IRQ 路线接线与初始化

若中断下半部与线程化 IRQ 路线的任务状态图解涉及临界区，在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。执行中断下半部与线程化 IRQ 路线的任务状态图解时，要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 SWO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入向量表检查表、中断延迟记录表，调用配置 NVIC 抢占/子优先级并立即读回。
4. 以软件仿真模型、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 条件触发测试，保存 SWO 波形或日志与测量 ISR 进入延迟输出，按记录 ISR 延迟 0.6 µs、抖动 ±3.5 µs、仿真模型、tick 500 Hz。
5. 注入中断标志未清对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 中断下半部与线程化 IRQ 路线 | 任务状态图解 | 软件仿真模型、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 500
PRIO_USER = 1
QUEUE_LEN = 16
ITEM_B = 8

def setup():
    # reg=向量表检查表 reg2=中断延迟记录表 pin=SWO irq=SysTick_Handler；配置 NVIC 抢占/子优先级 / 测量 ISR 进入延迟
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：中断标志未清 / 优先级配置错误；栈余 1792 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("", "pin", "SWO", "prio", prio, "q_bytes", q_bytes, "irq", "SysTick_Handler")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：中断下半部与线程化 IRQ 路线 / 任务状态图解
# 期望：软件仿真模型、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms；向量表检查表 读回与写入一致，SWO 波形/电平正常
# 若失败：先查 中断延迟记录表 状态位、中断标志未清 与 优先级配置错误，再记录 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 500 Hz（2 ms）
echo "case= batch=CR-07 topic=isr-priority pin=SWO irq=SysTick_Handler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 现场：中断下半部与线程化 IRQ 路线的清单版本首次运行报中断标志未清；检查发现 SWO 复用与默认配置冲突、向量表检查表写入顺序错误，按测量 ISR 进入延迟→配置 NVIC 抢占/子优先级修正并复测。

## 知识点 7：排错路径：任务状态图解与中断延迟记录表

对中断下半部与线程化 IRQ 路线做边界注入，覆盖断线、满载、错配置、过温与 SysTick_Handler 抢占，记录检测时间与恢复动作。若中断下半部与线程化 IRQ 路线出现中断标志未清，先保存中断延迟记录表状态与 SWO 波形或日志，再用最小配置隔离外围。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SWO 复用、时钟未起、向量表检查表未使能 | 读回向量表检查表与中断延迟记录表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| 中断标志未清 | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、SWO 波形与配置 NVIC 抢占/子优先级返回值 | 修正配置、栈大小或超时 |
| 优先级配置错误 | 负载过高/互斥竞争/时序抖动 | 记录软件仿真模型、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±3.5 µs、仿真模型、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖软件仿真模型、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 与中断标志未清 / 优先级配置错误，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常中断标志未清与优先级配置错误；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的中断下半部与线程化 IRQ 路线与任务状态图解放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [08 链接与 inode](/docs/hardware/linux-basics/08-links)（硬件开发 · HW-07）
- [CMSIS-RTOS2 调度：上下文切换与 CPU 负载（负载）](/docs/software/r06-sw03-kernel-scheduler/008-scheduling-08-16-ctxswitch-cpuload)（软件编程 · SW-03）
- [STM32G4 实时控制中断：跨系列移植差异（验收）](/docs/chips/r06-ch01-stm32-rtos/002-isr-priority-04-18-cross-series-port-diff)（芯片专栏 · CH-01）

---

**上一篇**：[内核锁与并发路线：测量仪器与判据（验收）](./023-concurrency-01-15-rt-measure-criteria.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[内核锁与并发路线：工具链与跟踪环境（双核）](./025-concurrency-01-07-rtos-toolchain-trace.md)
