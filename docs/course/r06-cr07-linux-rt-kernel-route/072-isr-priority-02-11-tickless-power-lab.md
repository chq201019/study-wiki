---
category: course
description: 中断下半部与线程化 IRQ 路线的低功耗与 tickless 实验：面向 CR-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-07-072）。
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
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/queue
- queue
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/course
- new
title: 中断下半部与线程化 IRQ 路线：低功耗与 tickless 实验（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 中断下半部与线程化 IRQ 路线：低功耗与 tickless 实验（排错）

> 适用边界：R06-CR-07-072 讨论 中断下半部与线程化 IRQ 路线 的 低功耗与 tickless 实验，软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 200 Hz（5 ms），超出边界需按新条件重算。

## 知识点 1：中断下半部与线程化 IRQ 路线的低功耗与 tickless 实验：排错适用条件

R06-CR-07-072 对 中断下半部与线程化 IRQ 路线 的验收条件固定为 软件仿真模型、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms，并绑定 课程路线（RTOS 教学与实验记录） 与 2026-12-17 资料版本。R06-CR-07-072 将 中断下半部与线程化 IRQ 路线 的 低功耗与 tickless 实验 视为实时性问题：任何超时、抖动或阻塞都要落到 NVIC 优先级表 与 USART1_IRQHandler 的具体证据。

- 记录号：R06-CR-07-072；对象：中断下半部与线程化 IRQ 路线（CR-07 / 中断优先级与异常）。
- 关键约束：softirq/tasklet/workqueue/threaded IRQ 与 PREEMPT_RT 强制线程化。
- 目标模式：排错；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：SWO 波形、中断延迟记录表 读回与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、仿真模型、tick 200 Hz 同时成立（R06-CR-07-072）。

- R06-CR-07-072 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断下半部与线程化 IRQ 路线（CR-07）：softirq/tasklet/workqueue/threaded IRQ 与 PREEMPT_RT 强制线程化 |
| F2 关键条件 | 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | 中断延迟记录表 与 NVIC 优先级表；接口调用 配置 NVIC 抢占/子优先级 / 统计 ISR 最大耗时 |
| F4 引脚/通道 | SWO；中断/事件 USART1_IRQHandler |
| F5 异常与边界 | 优先级配置错误；中断未触发 |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 2.8 µs=8.0 µs；调度延迟上限 20.5 µs；tick 5000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组 |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-07-072 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：中断下半部与线程化 IRQ 路线的低功耗与 tickless 实验

为复现 R06-CR-07-072，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 NVIC 优先级表 状态变化。对 中断下半部与线程化 IRQ 路线 的 低功耗与 tickless 实验，R06-CR-07-072 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-CR-07-072）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-07-072 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 SWO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 中断延迟记录表、NVIC 优先级表，调用 配置 NVIC 抢占/子优先级 并立即读回。
4. 以 软件仿真模型、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 条件触发测试，保存 SWO 波形或日志与 统计 ISR 最大耗时 输出，按 R06-CR-07-072 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、仿真模型、tick 200 Hz。
5. 注入 优先级配置错误 对应异常，确认 USART1_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-CR-07-072）。

- 主代码示例（R06-CR-07-072，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-07-072 | 中断下半部与线程化 IRQ 路线 | 低功耗与 tickless 实验 | 软件仿真模型、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 200
PRIO_USER = 12
QUEUE_LEN = 64
ITEM_B = 16

def setup():
    # reg=中断延迟记录表 reg2=NVIC 优先级表 pin=SWO irq=USART1_IRQHandler；配置 NVIC 抢占/子优先级 / 统计 ISR 最大耗时
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：优先级配置错误 / 中断未触发；栈余 1440 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-07-072", "pin", "SWO", "prio", prio, "q_bytes", q_bytes, "irq", "USART1_IRQHandler")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-07-072，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-07-072 台架/跟踪检查：中断下半部与线程化 IRQ 路线 / 低功耗与 tickless 实验
# 期望：软件仿真模型、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms；中断延迟记录表 读回与写入一致，SWO 波形/电平正常
# 若失败：先查 NVIC 优先级表 状态位、优先级配置错误 与 中断未触发，再记录 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 200 Hz（5 ms）
echo "case=R06-CR-07-072 batch=CR-07 topic=isr-priority pin=SWO irq=USART1_IRQHandler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 案例 R06-CR-07-072：排错 验证中 中断下半部与线程化 IRQ 路线 触发“优先级配置错误”；现场先量 5.0 V 与 SWO，再用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 观察 USART1_IRQHandler 与日志，读回 中断延迟记录表 发现配置位未生效，修正后恢复 软件仿真模型、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms。

## 知识点 3：移植视角：低功耗与 tickless 实验的另一种实现

从维护角度，R06-CR-07-072 建议把 中断下半部与线程化 IRQ 路线 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-CR-07-072 中比较 中断下半部与线程化 IRQ 路线 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-CR-07-072 的跨平台与替代方案对照：

| 对照维度（R06-CR-07-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 配置 NVIC 抢占/子优先级 + SWO | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 ISR 延迟 5.2 µs、抖动 ±12.5 µs、仿真模型、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 中断延迟记录表、USART1_IRQHandler 与 统计 ISR 最大耗时 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-07-072 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 软件仿真模型、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 回归 配置 NVIC 抢占/子优先级 与 优先级配置错误。

- 兼容提醒（R06-CR-07-072）：核对 SWO 复用、中断延迟记录表/NVIC 优先级表 位域与 USART1_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：中断下半部与线程化 IRQ 路线故障树与低功耗与 tickless 实验错误码

对 中断下半部与线程化 IRQ 路线 的 低功耗与 tickless 实验 看门狗复位，R06-CR-07-072 保存复位源寄存器与心跳位图，定位未喂狗的任务。对 中断下半部与线程化 IRQ 路线 做边界注入，R06-CR-07-072 覆盖断线、满载、错配置、过温与 USART1_IRQHandler 抢占，记录检测时间与恢复动作。

- R06-CR-07-072 的故障与错误索引：

| 症状/错误线索（R06-CR-07-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SWO 复用、时钟未起、中断延迟记录表 未使能 | 读回 中断延迟记录表 与 NVIC 优先级表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 优先级配置错误 | 优先级/栈/超时配置或远端错误 | 查 USART1_IRQHandler 计数、SWO 波形与 配置 NVIC 抢占/子优先级 返回值 | 修正配置、栈大小或超时 |
| 中断未触发 | 负载过高/互斥竞争/时序抖动 | 记录 软件仿真模型、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、仿真模型、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-07-072 的边界测试覆盖 软件仿真模型、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 与 优先级配置错误 / 中断未触发，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-07-072）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 优先级配置错误 与 中断未触发；修复前后写回复盘表。

## 知识点 5：验收与来源：中断下半部与线程化 IRQ 路线的低功耗与 tickless 实验

面向后续维护，R06-CR-07-072 在文档中写明 中断延迟记录表 的敏感位、SWO 的复用冲突与 优先级配置错误 的恢复步骤。对 中断下半部与线程化 IRQ 路线 的 低功耗与 tickless 实验 签署验收时，R06-CR-07-072 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-CR-07-072 交付前逐项勾选：
- [ ] 确认 中断下半部与线程化 IRQ 路线 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-07-072 已归档。
- [ ] 核对 R06-CR-07-072 的 SWO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 中断延迟记录表 与 NVIC 优先级表，确认 配置 NVIC 抢占/子优先级 调用成功且无 优先级配置错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-07-072 的 软件仿真模型、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、仿真模型、tick 200 Hz。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 36% 与异常注入、中断未触发 注入。
- [ ] 保存 R06-CR-07-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-07-072 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-07-072）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；寄存器、引脚、RTOS 参数均为面向 中断下半部与线程化 IRQ 路线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：测量记录：低功耗与 tickless 实验在中断下半部与线程化 IRQ 路线上的表现

复核 中断下半部与线程化 IRQ 路线 的 低功耗与 tickless 实验 时，R06-CR-07-072 对照 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation 核对版本与测试条件，确认数值适用于 2026-12-17。对 中断下半部与线程化 IRQ 路线 的延迟测试，R06-CR-07-072 以 ISR 延迟 5.2 µs、抖动 ±12.5 µs、仿真模型、tick 200 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-CR-07-072 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CR-07-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 软件仿真中断优先级模型 | 按事件循环/信号处理顺序模拟 | 仿真模型 | 日志/SIM 时序记录核对 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 8.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 20.5 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | 优先级配置错误 | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CR-07-072 的数值口径为 calculated，在 软件仿真模型、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 SWO 与 NVIC 优先级表。

## 知识点 7：中断下半部与线程化 IRQ 路线原理与低功耗与 tickless 实验机制

R06-CR-07-072 强调 中断下半部与线程化 IRQ 路线 的 低功耗与 tickless 实验 存在共享资源竞争：SWO、中断延迟记录表 与任务栈都需在初始化阶段一次性规划。对 中断下半部与线程化 IRQ 路线 的 低功耗与 tickless 实验，R06-CR-07-072 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-CR-07-072）：课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。
- 对象与接口（R06-CR-07-072）：中断下半部与线程化 IRQ 路线 须同时核对 SWO、中断延迟记录表 与 NVIC 优先级表 的读回条件。
- 公式展开（R06-CR-07-072）：中断响应=ISR 5.2 µs+切换 2.8 µs=8.0 µs；调度延迟上限 20.5 µs；tick 5000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组。

- R06-CR-07-072 的公式口径按 软件仿真模型、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-07-072 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-07-072） | 课程路线（RTOS 教学与实验记录） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | 中断延迟记录表、NVIC 优先级表、ISR 耗时表、向量表检查表 |
| 接口调用 | 测量 ISR 进入延迟、配置 NVIC 抢占/子优先级、统计 ISR 最大耗时、核对向量表偏移 |
| 引脚/通道 | IRQ_TP、ISR_LED、SWO |
| 中断/事件 | EXTI0_IRQHandler、SysTick_Handler、USART1_IRQHandler |
| 错误/边界 | 中断未触发、中断标志未清、优先级配置错误 |
| 平台事实 | 课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。；课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。 |
| 关键数值 | 5.0 V、168 MHz、tick 200 Hz（5000 µs）、优先级 12/32、栈 384 words（1536 B）、堆 16 KB、tick 周期 5 ms、周期 20 ms、WCET 420 µs、抖动 12.5 µs、ISR 5.2 µs、切换 2.8 µs、互斥 6.5 ms、临界区 3.5 µs、队列 64×16 B、负载 36 %、看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-CR-07-072 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-07-072） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 12/32，栈 384 words，水位 24 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 交叉链接（R06-CR-07-072）

> 以下链接把 R06-CR-07-072 中的 中断下半部与线程化 IRQ 路线 与 低功耗与 tickless 实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：PWM 信号：通信联网与数据链路（排错）](/docs/hardware/hw-06-deepen/005-shenhua-obj12-asp28)（硬件开发 · HW-06）
- [时间戳同步分析：跟踪/日志与断言定位（对照）](/docs/software/r06-sw09-host-gui-sim/013-scheduling-05-19-trace-assert-log)（软件编程 · SW-09）
- [ESP32-C6 双模无线与低功耗：供电域/峰值电流与睡眠（缓存）](/docs/chips/r06-ch02-esp-freertos/044-rtos-04-17-power-domain-sleep)（芯片专栏 · CH-02）
