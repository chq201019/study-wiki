---
category: course
description: 中断下半部与线程化 IRQ 路线的中英术语与文档阅读：面向 CR-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: 中断下半部与线程化 IRQ 路线：中英术语与文档阅读（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 中断下半部与线程化 IRQ 路线：中英术语与文档阅读（负载）

> 记录：CR-07 的中断下半部与线程化 IRQ 路线在中英术语与文档阅读上围绕中断优先级与异常展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：中英术语与文档阅读落点：中断下半部与线程化 IRQ 路线判定口径

对中断下半部与线程化 IRQ 路线的中英术语与文档阅读，先把软件仿真模型、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 写进测试配置，再让日志与仪器共用同一时间基准。在负载阶段处理中断下半部与线程化 IRQ 路线的中英术语与文档阅读，建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：；对象：中断下半部与线程化 IRQ 路线（CR-07 / 中断优先级与异常）。
- 关键约束：softirq/tasklet/workqueue/threaded IRQ 与 PREEMPT_RT 强制线程化。
- 目标模式：负载；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：SWO 波形、中断延迟记录表读回与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、仿真模型、tick 250 Hz 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断下半部与线程化 IRQ 路线（CR-07）：softirq/tasklet/workqueue/threaded IRQ 与 PREEMPT_RT 强制线程化 |
| F2 关键条件 | 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | 中断延迟记录表与向量表检查表；接口调用核对向量表偏移 / 测量 ISR 进入延迟 |
| F4 引脚/通道 | SWO；中断/事件 EXTI0_IRQHandler |
| F5 异常与边界 | 中断未触发；中断标志未清 |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 2.8 µs=8.0 µs；调度延迟上限 10.0 µs；tick 4000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组 |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：中断下半部与线程化 IRQ 路线的中英术语与文档阅读边界与恢复

当中断下半部与线程化 IRQ 路线读数跳动或任务异常，优先检查去耦与地回流，再核对软件仿真模型、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 是否越界。对中断下半部与线程化 IRQ 路线做边界注入，覆盖断线、满载、错配置、过温与 EXTI0_IRQHandler 抢占，记录检测时间与恢复动作。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SWO 复用、时钟未起、中断延迟记录表未使能 | 读回中断延迟记录表与向量表检查表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 中断未触发 | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQHandler 计数、SWO 波形与核对向量表偏移返回值 | 修正配置、栈大小或超时 |
| 中断标志未清 | 负载过高/互斥竞争/时序抖动 | 记录软件仿真模型、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、仿真模型、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖软件仿真模型、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 与中断未触发 / 中断标志未清，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常中断未触发与中断标志未清；修复前后写回复盘表。

## 知识点 3：中断下半部与线程化 IRQ 路线的负载证据链与复盘

最后检查中断下半部与线程化 IRQ 路线的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明与当前页面一致。交付中断下半部与线程化 IRQ 路线的中英术语与文档阅读之前，要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- 交付前逐项勾选：
- [ ] 确认中断下半部与线程化 IRQ 路线型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的 SWO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回中断延迟记录表与向量表检查表，确认核对向量表偏移调用成功且无中断未触发。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的软件仿真模型、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、仿真模型、tick 250 Hz。
- [ ] 完成负载边界测试：3.3 V 拉偏、负载 18% 与异常注入、中断标志未清注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；寄存器、引脚、RTOS 参数均为面向中断下半部与线程化 IRQ 路线的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：机制拆解：中英术语与文档阅读如何作用于中断下半部与线程化 IRQ 路线

在负载场景，把中断下半部与线程化 IRQ 路线的中英术语与文档阅读与温度、供电波动联系起来，预留 20% 以上时序余量。时钟与任务共享时间基准时，要求先算预算：中断 8.0 µs、调度 10.0 µs、tick 4000 µs。

- 平台事实：课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。
- 对象与接口：中断下半部与线程化 IRQ 路线须同时核对 SWO、中断延迟记录表与向量表检查表的读回条件。
- 公式展开：中断响应=ISR 5.2 µs+切换 2.8 µs=8.0 µs；调度延迟上限 10.0 µs；tick 4000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组。

- 的公式口径按软件仿真模型、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | 中断延迟记录表、NVIC 优先级表、ISR 耗时表、向量表检查表 |
| 接口调用 | 测量 ISR 进入延迟、配置 NVIC 抢占/子优先级、统计 ISR 最大耗时、核对向量表偏移 |
| 引脚/通道 | IRQ_TP、ISR_LED、SWO |
| 中断/事件 | EXTI0_IRQHandler、SysTick_Handler、USART1_IRQHandler |
| 错误/边界 | 中断未触发、中断标志未清、优先级配置错误 |
| 平台事实 | 课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。；课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。|
| 关键数值 | 3.3 V、133 MHz、tick 250 Hz（4000 µs）、优先级 20/31、栈 256 words（1024 B）、堆 24 KB、tick 周期 4 ms、周期 2 ms、WCET 320 µs、抖动 2.0 µs、ISR 5.2 µs、切换 2.8 µs、互斥 1.2 ms、临界区 2.0 µs、队列 32×8 B、负载 18 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 20/31，栈 256 words，水位 24 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 5：中断下半部与线程化 IRQ 路线的负载实现与代码

下方主代码给出中断下半部与线程化 IRQ 路线在课程路线（RTOS 教学与实验记录） 上的最小实现骨架，的寄存器与 API 均按该平台命名。复现中断下半部与线程化 IRQ 路线的中英术语与文档阅读时，先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 SWO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入中断延迟记录表、向量表检查表，调用核对向量表偏移并立即读回。
4. 以软件仿真模型、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 条件触发测试，保存 SWO 波形或日志与测量 ISR 进入延迟输出，按记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、仿真模型、tick 250 Hz。
5. 注入中断未触发对应异常，确认 EXTI0_IRQHandler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 中断下半部与线程化 IRQ 路线 | 中英术语与文档阅读 | 软件仿真模型、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 250
PRIO_USER = 20
QUEUE_LEN = 32
ITEM_B = 8

def setup():
    # reg=中断延迟记录表 reg2=向量表检查表 pin=SWO irq=EXTI0_IRQHandler；核对向量表偏移 / 测量 ISR 进入延迟
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：中断未触发 / 中断标志未清；栈余 928 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("", "pin", "SWO", "prio", prio, "q_bytes", q_bytes, "irq", "EXTI0_IRQHandler")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：中断下半部与线程化 IRQ 路线 / 中英术语与文档阅读
# 期望：软件仿真模型、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms；中断延迟记录表 读回与写入一致，SWO 波形/电平正常
# 若失败：先查 向量表检查表 状态位、中断未触发 与 中断标志未清，再记录 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 250 Hz（4 ms）
echo "case= batch=CR-07 topic=isr-priority pin=SWO irq=EXTI0_IRQHandler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 案例：负载验证中中断下半部与线程化 IRQ 路线触发“中断未触发”；现场先量 3.3 V 与 SWO，再用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器观察 EXTI0_IRQHandler 与日志，读回中断延迟记录表发现配置位未生效，修正后恢复软件仿真模型、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms。

## 知识点 6：中断下半部与线程化 IRQ 路线的负载台架与判据

在的台架记录中，中断下半部与线程化 IRQ 路线的中英术语与文档阅读用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。把中断下半部与线程化 IRQ 路线的中英术语与文档阅读实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 软件仿真中断优先级模型 | 按事件循环/信号处理顺序模拟 | 仿真模型 | 日志/SIM 时序记录核对 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 8.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 10.0 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | 中断未触发 | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- 的数值口径为 calculated，在软件仿真模型、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对 SWO 与向量表检查表。

## 知识点 7：中英术语与文档阅读选型：中断下半部与线程化 IRQ 路线的替代与边界

若把中断下半部与线程化 IRQ 路线迁移到其他平台，要求复用同一组软件仿真模型、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 用例，比较 SWO 时序与中断未触发处理差异。版本对照提醒：中断下半部与线程化 IRQ 路线涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 核对向量表偏移 + SWO | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证 ISR 延迟 5.2 µs、抖动 ±2.0 µs、仿真模型、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 中断延迟记录表、EXTI0_IRQHandler 与测量 ISR 进入延迟语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用软件仿真模型、ISR 5.2 µs、抖动 2.0 µs、tick 4 ms 回归核对向量表偏移与中断未触发。

- 兼容提醒：核对 SWO 复用、中断延迟记录表/向量表检查表位域与 EXTI0_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的中断下半部与线程化 IRQ 路线与中英术语与文档阅读放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 GIC SPI/PPI 与线程化中断：引脚复用与中断引脚分配（Tickless）](/docs/hardware/r06-hw03-irq-priority-nesting/015-isr-priority-11-11-pinmux-irq-map)（硬件开发 · HW-03）
- [裸机前后台迁移到 RTOS：队列与消息缓冲（缓存）](/docs/software/r06-sw01-rtos-programming/046-rtos-kernel-15-05-queue-message-buffer)（软件编程 · SW-01）
- [GD32F4 FreeRTOS 移植：时钟树与 tick 源（双核）](/docs/chips/r06-ch06-riscv-domestic-rtos/032-rtos-kernel-01-05-clock-tree-tick)（芯片专栏 · CH-06）

---

**上一篇**：[内核锁与并发路线：工具链与跟踪环境（Tickless）](./032-concurrency-01-07-rtos-toolchain-trace.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[内核锁与并发路线：中英术语与文档阅读（多任务）](./034-concurrency-01-19-bilingual-datasheet-terms.md)
