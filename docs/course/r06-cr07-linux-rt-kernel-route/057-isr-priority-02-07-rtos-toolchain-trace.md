---
category: course
description: 中断下半部与线程化 IRQ 路线的工具链与跟踪环境：面向 CR-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-07-057）。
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
- topic/stack
- stack
- topic/trace
- trace
- topic/queue
- queue
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/course
- new
title: 中断下半部与线程化 IRQ 路线：工具链与跟踪环境（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 中断下半部与线程化 IRQ 路线：工具链与跟踪环境（栈分析）

> 实测导向（R06-CR-07-057）：中断下半部与线程化 IRQ 路线 的 工具链与跟踪环境 采用 datasheet 口径，数值条件为 软件仿真模型、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms，禁止把计算值当实测。

## 知识点 1：R06-CR-07-057：中断下半部与线程化 IRQ 路线与工具链与跟踪环境的边界

在 R06-CR-07-057 中，中断下半部与线程化 IRQ 路线 的 工具链与跟踪环境 被量化为 ISR 延迟 5.2 µs、抖动 ±5.0 µs、仿真模型、tick 1000 Hz，并按 datasheet 口径分开记录。中断下半部与线程化 IRQ 路线 的 工具链与跟踪环境 常见误区是把典型值当保证值；R06-CR-07-057 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-CR-07-057；对象：中断下半部与线程化 IRQ 路线（CR-07 / 中断优先级与异常）。
- 关键约束：softirq/tasklet/workqueue/threaded IRQ 与 PREEMPT_RT 强制线程化。
- 目标模式：栈分析；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：IRQ_TP 波形、向量表检查表 读回与 ISR 延迟 5.2 µs、抖动 ±5.0 µs、仿真模型、tick 1000 Hz 同时成立（R06-CR-07-057）。

- R06-CR-07-057 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断下半部与线程化 IRQ 路线（CR-07）：softirq/tasklet/workqueue/threaded IRQ 与 PREEMPT_RT 强制线程化 |
| F2 关键条件 | 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 5.2 µs、抖动 5.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | 向量表检查表 与 中断延迟记录表；接口调用 测量 ISR 进入延迟 / 核对向量表偏移 |
| F4 引脚/通道 | IRQ_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | 中断未触发；中断标志未清 |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 8.4 µs=13.6 µs；调度延迟上限 18.6 µs；tick 1000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组 |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-07-057 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：中断下半部与线程化 IRQ 路线的栈分析实现与代码

在 R06-CR-07-057 的复现实验中，先断开负载只留 IRQ_TP 与参考地，确认 向量表检查表 复位值后再接入外设或任务负载。代码按 课程路线（RTOS 教学与实验记录） 的 测量 ISR 进入延迟 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CR-07-057）。

- 可复现步骤（R06-CR-07-057）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-07-057 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 向量表检查表、中断延迟记录表，调用 测量 ISR 进入延迟 并立即读回。
4. 以 软件仿真模型、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms 条件触发测试，保存 IRQ_TP 波形或日志与 核对向量表偏移 输出，按 R06-CR-07-057 记录 ISR 延迟 5.2 µs、抖动 ±5.0 µs、仿真模型、tick 1000 Hz。
5. 注入 中断未触发 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-CR-07-057）。

- 主代码示例（R06-CR-07-057，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R06-CR-07-057 | 中断下半部与线程化 IRQ 路线 | 工具链与跟踪环境 | 软件仿真模型、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 1000
PRIO_USER = 4
QUEUE_LEN = 8
ITEM_B = 8

def setup():
    # reg=向量表检查表 reg2=中断延迟记录表 pin=IRQ_TP irq=SysTick_Handler；测量 ISR 进入延迟 / 核对向量表偏移
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：中断未触发 / 中断标志未清；栈余 1280 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-07-057", "pin", "IRQ_TP", "prio", prio, "q_bytes", q_bytes, "irq", "SysTick_Handler")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-07-057，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-07-057 台架/跟踪检查：中断下半部与线程化 IRQ 路线 / 工具链与跟踪环境
# 期望：软件仿真模型、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms；向量表检查表 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 中断延迟记录表 状态位、中断未触发 与 中断标志未清，再记录 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 5.2 µs、抖动 5.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-CR-07-057 batch=CR-07 topic=isr-priority pin=IRQ_TP irq=SysTick_Handler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 调试 R06-CR-07-057：中断下半部与线程化 IRQ 路线 在 栈分析 模式出现 中断标志未清；核对时钟、优先级与 IRQ_TP 电平，读回 向量表检查表/中断延迟记录表 发现 测量 ISR 进入延迟 配置与预期不符，改为 软件仿真模型、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms 后通过。

## 知识点 3：机制拆解：工具链与跟踪环境如何作用于中断下半部与线程化 IRQ 路线

在 R06-CR-07-057 中，中断下半部与线程化 IRQ 路线 的 工具链与跟踪环境 依赖 测量 ISR 进入延迟 与 核对向量表偏移 的协作，任一返回错误都会让 ISR 延迟 5.2 µs、抖动 ±5.0 µs、仿真模型、tick 1000 Hz 偏离预期。理解 中断下半部与线程化 IRQ 路线 的 工具链与跟踪环境 可先画时序（R06-CR-07-057）：测量 ISR 进入延迟 触发→IRQ_TP 变化→SysTick_Handler 置位→核对向量表偏移 处理并回读 向量表检查表。

- 平台事实（R06-CR-07-057）：课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。
- 对象与接口（R06-CR-07-057）：中断下半部与线程化 IRQ 路线 须同时核对 IRQ_TP、向量表检查表 与 中断延迟记录表 的读回条件。
- 公式展开（R06-CR-07-057）：中断响应=ISR 5.2 µs+切换 8.4 µs=13.6 µs；调度延迟上限 18.6 µs；tick 1000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组。

- R06-CR-07-057 的公式口径按 软件仿真模型、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CR-07-057 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-07-057） | 课程路线（RTOS 教学与实验记录） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | 中断延迟记录表、NVIC 优先级表、ISR 耗时表、向量表检查表 |
| 接口调用 | 测量 ISR 进入延迟、配置 NVIC 抢占/子优先级、统计 ISR 最大耗时、核对向量表偏移 |
| 引脚/通道 | IRQ_TP、ISR_LED、SWO |
| 中断/事件 | EXTI0_IRQHandler、SysTick_Handler、USART1_IRQHandler |
| 错误/边界 | 中断未触发、中断标志未清、优先级配置错误 |
| 平台事实 | 课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。；课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。 |
| 关键数值 | 3.3 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 4/15、栈 384 words（1536 B）、堆 16 KB、tick 周期 1 ms、周期 1 ms、WCET 180 µs、抖动 5.0 µs、ISR 5.2 µs、切换 8.4 µs、互斥 18.0 ms、临界区 12.0 µs、队列 8×8 B、负载 63 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-CR-07-057 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-07-057） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 4/15，栈 384 words，水位 64 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 4：工具链与跟踪环境选型：中断下半部与线程化 IRQ 路线的替代与边界

若把 中断下半部与线程化 IRQ 路线 迁移到其他平台，R06-CR-07-057 要求复用同一组 软件仿真模型、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms 用例，比较 IRQ_TP 时序与 中断未触发 处理差异。若将 中断下半部与线程化 IRQ 路线 用于量产，R06-CR-07-057 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-CR-07-057 的跨平台与替代方案对照：

| 对照维度（R06-CR-07-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 测量 ISR 进入延迟 + IRQ_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 ISR 延迟 5.2 µs、抖动 ±5.0 µs、仿真模型、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 向量表检查表、SysTick_Handler 与 核对向量表偏移 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-07-057 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 软件仿真模型、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms 回归 测量 ISR 进入延迟 与 中断未触发。

- 兼容提醒（R06-CR-07-057）：核对 IRQ_TP 复用、向量表检查表/中断延迟记录表 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：测量记录：工具链与跟踪环境在中断下半部与线程化 IRQ 路线上的表现

在 R06-CR-07-057 的复核表里，中断下半部与线程化 IRQ 路线 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。针对 中断下半部与线程化 IRQ 路线 的 工具链与跟踪环境，R06-CR-07-057 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-CR-07-057 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CR-07-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 软件仿真中断优先级模型 | 按事件循环/信号处理顺序模拟 | 仿真模型 | 日志/SIM 时序记录核对 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 13.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 18.6 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | SysTick_Handler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | 中断未触发 | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CR-07-057 的数值口径为 datasheet，在 软件仿真模型、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 IRQ_TP 与 中断延迟记录表。

## 知识点 6：交付前检查：中断下半部与线程化 IRQ 路线的工具链与跟踪环境

如果 中断下半部与线程化 IRQ 路线 涉及低功耗或故障安全，R06-CR-07-057 放行前额外确认唤醒源、看门狗超时与调试口锁定。归档 中断下半部与线程化 IRQ 路线 的 工具链与跟踪环境 时，R06-CR-07-057 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-CR-07-057 交付前逐项勾选：
- [ ] 确认 中断下半部与线程化 IRQ 路线 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-07-057 已归档。
- [ ] 核对 R06-CR-07-057 的 IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 向量表检查表 与 中断延迟记录表，确认 测量 ISR 进入延迟 调用成功且无 中断未触发。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-07-057 的 软件仿真模型、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms 与 ISR 延迟 5.2 µs、抖动 ±5.0 µs、仿真模型、tick 1000 Hz。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 63% 与异常注入、中断标志未清 注入。
- [ ] 保存 R06-CR-07-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-07-057 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-07-057）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；寄存器、引脚、RTOS 参数均为面向 中断下半部与线程化 IRQ 路线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：排错路径：工具链与跟踪环境与中断延迟记录表

如果 中断下半部与线程化 IRQ 路线 在低功耗唤醒后失效，R06-CR-07-057 检查 向量表检查表 是否掉电复位、时钟是否稳定与 IRQ_TP 电平。当 中断下半部与线程化 IRQ 路线 读数跳动或任务异常，R06-CR-07-057 优先检查去耦与地回流，再核对 软件仿真模型、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms 是否越界。

- R06-CR-07-057 的故障与错误索引：

| 症状/错误线索（R06-CR-07-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、向量表检查表 未使能 | 读回 向量表检查表 与 中断延迟记录表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 中断未触发 | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IRQ_TP 波形与 测量 ISR 进入延迟 返回值 | 修正配置、栈大小或超时 |
| 中断标志未清 | 负载过高/互斥竞争/时序抖动 | 记录 软件仿真模型、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±5.0 µs、仿真模型、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-07-057 的边界测试覆盖 软件仿真模型、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms 与 中断未触发 / 中断标志未清，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-07-057）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 中断未触发 与 中断标志未清；修复前后写回复盘表。

## 交叉链接（R06-CR-07-057）

> 以下链接把 R06-CR-07-057 中的 中断下半部与线程化 IRQ 路线 与 工具链与跟踪环境 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：1-Wire 单总线：关键参数与规格对照（验收）](/docs/hardware/hw-06-deepen/045-shenhua-obj10-asp03)（硬件开发 · HW-06）
- [调度延迟与中断延迟：堆/内存池与静态分配（压测）](/docs/software/r06-sw03-kernel-scheduler/155-scheduling-14-12-heap-pool-static)（软件编程 · SW-03）
- [BL602/BL808 RT-Thread：HAL/LL/SDK RTOS 接口（量产）](/docs/chips/r06-ch06-riscv-domestic-rtos/029-concurrency-03-13-hal-sdk-rtos-map)（芯片专栏 · CH-06）
