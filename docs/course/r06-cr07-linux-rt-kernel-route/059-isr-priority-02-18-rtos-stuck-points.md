---
category: course
description: 中断下半部与线程化 IRQ 路线的常见卡点与突破：面向 CR-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: 中断下半部与线程化 IRQ 路线：常见卡点与突破（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 中断下半部与线程化 IRQ 路线：常见卡点与突破（清单）

> 范围声明：只覆盖中断下半部与线程化 IRQ 路线的常见卡点与突破，寄存器、引脚与 RTOS 参数按课程路线（RTOS 教学与实验记录） 文档 2026-12-17 口径列出。

## 知识点 1：中断下半部与线程化 IRQ 路线的常见卡点与突破：清单适用条件

记录号把中断下半部与线程化 IRQ 路线的常见卡点与突破与 CR-07 绑定，要求每个结论可追溯到型号、固件版本与软件仿真模型、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms。把中断下半部与线程化 IRQ 路线用于清单场景前，先界定边界：软件仿真模型、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms，且 softirq/tasklet/workqueue/threaded IRQ 与 PREEMPT_RT 强制线程化。

- 记录号：；对象：中断下半部与线程化 IRQ 路线（CR-07 / 中断优先级与异常）。
- 关键约束：softirq/tasklet/workqueue/threaded IRQ 与 PREEMPT_RT 强制线程化。
- 目标模式：清单；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：IRQ_TP 波形、ISR 耗时表读回与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、仿真模型、tick 1000 Hz 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断下半部与线程化 IRQ 路线（CR-07）：softirq/tasklet/workqueue/threaded IRQ 与 PREEMPT_RT 强制线程化 |
| F2 关键条件 | 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | ISR 耗时表与向量表检查表；接口调用核对向量表偏移 / 配置 NVIC 抢占/子优先级 |
| F4 引脚/通道 | IRQ_TP；中断/事件 EXTI0_IRQHandler |
| F5 异常与边界 | 中断标志未清；优先级配置错误 |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 2.8 µs=7.4 µs；调度延迟上限 9.4 µs；tick 1000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组 |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：中断下半部与线程化 IRQ 路线的常见卡点与突破

从 ISR 耗时表位域看，将中断下半部与线程化 IRQ 路线的常见卡点与突破归因于优先级编码、时钟源选择与向量表检查表使能位三项。从误差预算看，将中断下半部与线程化 IRQ 路线的常见卡点与突破分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实：课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。
- 对象与接口：中断下半部与线程化 IRQ 路线须同时核对 IRQ_TP、ISR 耗时表与向量表检查表的读回条件。
- 公式展开：中断响应=ISR 4.6 µs+切换 2.8 µs=7.4 µs；调度延迟上限 9.4 µs；tick 1000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组。

- 的公式口径按软件仿真模型、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | 中断延迟记录表、NVIC 优先级表、ISR 耗时表、向量表检查表 |
| 接口调用 | 测量 ISR 进入延迟、配置 NVIC 抢占/子优先级、统计 ISR 最大耗时、核对向量表偏移 |
| 引脚/通道 | IRQ_TP、ISR_LED、SWO |
| 中断/事件 | EXTI0_IRQHandler、SysTick_Handler、USART1_IRQHandler |
| 错误/边界 | 中断未触发、中断标志未清、优先级配置错误 |
| 平台事实 | 课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。；课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。|
| 关键数值 | 3.3 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 15/32、栈 128 words（512 B）、堆 12 KB、tick 周期 1 ms、周期 10 ms、WCET 250 µs、抖动 2.0 µs、ISR 4.6 µs、切换 2.8 µs、互斥 2.5 ms、临界区 5.0 µs、队列 32×16 B、负载 48 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±5% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 15/32，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 3：中断下半部与线程化 IRQ 路线接线、配置与代码

 将中断下半部与线程化 IRQ 路线的常见卡点与突破实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。复现步骤里固定使用软件仿真模型、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms，每次只改一个变量并保存前后日志与波形。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ISR 耗时表、向量表检查表，调用核对向量表偏移并立即读回。
4. 以软件仿真模型、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 条件触发测试，保存 IRQ_TP 波形或日志与配置 NVIC 抢占/子优先级输出，按记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、仿真模型、tick 1000 Hz。
5. 注入中断标志未清对应异常，确认 EXTI0_IRQHandler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 中断下半部与线程化 IRQ 路线 | 常见卡点与突破 | 软件仿真模型、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 1000
PRIO_USER = 15
QUEUE_LEN = 32
ITEM_B = 16

def setup():
    # reg=ISR 耗时表 reg2=向量表检查表 pin=IRQ_TP irq=EXTI0_IRQHandler；核对向量表偏移 / 配置 NVIC 抢占/子优先级
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：中断标志未清 / 优先级配置错误；栈余 320 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("", "pin", "IRQ_TP", "prio", prio, "q_bytes", q_bytes, "irq", "EXTI0_IRQHandler")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：中断下半部与线程化 IRQ 路线 / 常见卡点与突破
# 期望：软件仿真模型、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms；ISR 耗时表 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 向量表检查表 状态位、中断标志未清 与 优先级配置错误，再记录 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 1000 Hz（1 ms）
echo "case= batch=CR-07 topic=isr-priority pin=IRQ_TP irq=EXTI0_IRQHandler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 案例：清单验证中中断下半部与线程化 IRQ 路线触发“中断标志未清”；现场先量 3.3 V 与 IRQ_TP，再用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器观察 EXTI0_IRQHandler 与日志，读回 ISR 耗时表发现配置位未生效，修正后恢复软件仿真模型、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms。

## 知识点 4：中断下半部与线程化 IRQ 路线的常见卡点与突破数据表与误差

在的清单实测卡里，中断下半部与线程化 IRQ 路线的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。针对中断下半部与线程化 IRQ 路线的常见卡点与突破，建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 软件仿真中断优先级模型 | 按事件循环/信号处理顺序模拟 | 仿真模型 | 日志/SIM 时序记录核对 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 7.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 9.4 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | 中断标志未清 | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- 的数值口径为 calculated，在软件仿真模型、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对 IRQ_TP 与向量表检查表。

## 知识点 5：中断下半部与线程化 IRQ 路线常见失败模式与优先级配置错误

面对中断下半部与线程化 IRQ 路线的异常，按“供电 3.3 V→共地→IRQ_TP→ISR 耗时表→EXTI0_IRQHandler→任务状态”六层排查。提醒：错误码中断标志未清在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、ISR 耗时表未使能 | 读回 ISR 耗时表与向量表检查表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 中断标志未清 | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQHandler 计数、IRQ_TP 波形与核对向量表偏移返回值 | 修正配置、栈大小或超时 |
| 优先级配置错误 | 负载过高/互斥竞争/时序抖动 | 记录软件仿真模型、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、仿真模型、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖软件仿真模型、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 与中断标志未清 / 优先级配置错误，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常中断标志未清与优先级配置错误；修复前后写回复盘表。

## 知识点 6：验收与来源：中断下半部与线程化 IRQ 路线的常见卡点与突破

归档中断下半部与线程化 IRQ 路线的常见卡点与突破时，把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。放行前确认中断下半部与线程化 IRQ 路线的常见卡点与突破在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- 交付前逐项勾选：
- [ ] 确认中断下半部与线程化 IRQ 路线型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的 IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ISR 耗时表与向量表检查表，确认核对向量表偏移调用成功且无中断标志未清。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的软件仿真模型、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、仿真模型、tick 1000 Hz。
- [ ] 完成清单边界测试：3.3 V 拉偏、负载 48% 与异常注入、优先级配置错误注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；寄存器、引脚、RTOS 参数均为面向中断下半部与线程化 IRQ 路线的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：常见卡点与突破选型：中断下半部与线程化 IRQ 路线的替代与边界

从清单角度看，认为中断下半部与线程化 IRQ 路线的常见卡点与突破应保留裸机回退路径，便于定位 RTOS 配置问题。与裸机方案相比，指出中断下半部与线程化 IRQ 路线的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 核对向量表偏移 + IRQ_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证 ISR 延迟 4.6 µs、抖动 ±2.0 µs、仿真模型、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ISR 耗时表、EXTI0_IRQHandler 与配置 NVIC 抢占/子优先级语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用软件仿真模型、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 回归核对向量表偏移与中断标志未清。

- 兼容提醒：核对 IRQ_TP 复用、ISR 耗时表/向量表检查表位域与 EXTI0_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的中断下半部与线程化 IRQ 路线与常见卡点与突破放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [核间死锁与多核调试：晶振频偏与时钟抖动（嵌套中断）](/docs/hardware/r06-hw04-multicore-ipc/102-rtos-kernel-15-09-xtal-jitter-budget)（硬件开发 · HW-04）
- [二值信号量与中断通知：栈水位与溢出检测（优先级）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-005)（软件编程 · SW-04）
- [STM32WB 无线双核与 HSEM：定时器/PWM 触发同步（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/018-concurrency-06-14-timer-pwm-trigger)（芯片专栏 · CH-01）

---

**上一篇**：[中断下半部与线程化 IRQ 路线：同步通信实验（看门狗）](./058-isr-priority-02-09-sync-comm-lab.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RCU 与无锁读路线：项目里程碑与作品（清单）](./060-concurrency-03-16-rtos-project-milestone.md)
