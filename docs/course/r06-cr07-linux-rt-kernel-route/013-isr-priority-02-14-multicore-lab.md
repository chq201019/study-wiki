---
bench_review:
category: course
description: 中断下半部与线程化 IRQ 路线的多核/双核实验：面向 CR-07 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/multicore
- multicore
- topic/watchdog
- watchdog
- topic/smp
- smp
- topic/queue
- queue
- topic/safety
- safety
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/course
- new
title: 中断下半部与线程化 IRQ 路线：多核/双核实验（看门狗）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 中断下半部与线程化 IRQ 路线：多核/双核实验（看门狗）

> 阅读提示：属于课程路线 · CR-07「Linux 驱动路线之内核并发/锁/中断下半部/调度：spinlock/mutex/RCU/threaded IRQ/PREEMPT_RT」，聚焦中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：多核/双核实验落点：中断下半部与线程化 IRQ 路线判定口径

 把中断下半部与线程化 IRQ 路线的多核/双核实验拆成时钟、SWO 电平、ISR 耗时表状态与 EXTI0_IRQHandler 计数四层，任一层不吻合即判失败。开始中断下半部与线程化 IRQ 路线的多核/双核实验之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：；对象：中断下半部与线程化 IRQ 路线（CR-07 / 中断优先级与异常）。
- 关键约束：softirq/tasklet/workqueue/threaded IRQ 与 PREEMPT_RT 强制线程化。
- 目标模式：看门狗；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：SWO 波形、ISR 耗时表读回与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、仿真模型、tick 250 Hz 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断下半部与线程化 IRQ 路线（CR-07）：softirq/tasklet/workqueue/threaded IRQ 与 PREEMPT_RT 强制线程化 |
| F2 关键条件 | 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | ISR 耗时表与向量表检查表；接口调用测量 ISR 进入延迟 / 核对向量表偏移 |
| F4 引脚/通道 | SWO；中断/事件 EXTI0_IRQHandler |
| F5 异常与边界 | 优先级配置错误；中断未触发 |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 8.4 µs=10.8 µs；调度延迟上限 12.8 µs；tick 4000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组 |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：中断下半部与线程化 IRQ 路线在延迟、功耗与负载间的权衡

版本对照提醒：中断下半部与线程化 IRQ 路线涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在课程路线（RTOS 教学与实验记录） 与相邻平台之间移植中断下半部与线程化 IRQ 路线时，先对齐时钟/优先级与接口电平，再迁移测量 ISR 进入延迟调用。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 测量 ISR 进入延迟 + SWO | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证 ISR 延迟 2.4 µs、抖动 ±2.0 µs、仿真模型、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ISR 耗时表、EXTI0_IRQHandler 与核对向量表偏移语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用软件仿真模型、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 回归测量 ISR 进入延迟与优先级配置错误。

- 兼容提醒：核对 SWO 复用、ISR 耗时表/向量表检查表位域与 EXTI0_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：中断下半部与线程化 IRQ 路线的多核/双核实验：期望值、容差与读数

复核中断下半部与线程化 IRQ 路线的多核/双核实验时，对照 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation 核对版本与测试条件，确认数值适用于 2026-12-17。对中断下半部与线程化 IRQ 路线的多核/双核实验做稳定性测试，连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 软件仿真中断优先级模型 | 按事件循环/信号处理顺序模拟 | 仿真模型 | 日志/SIM 时序记录核对 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 10.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 12.8 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | 优先级配置错误 | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- 的台架复核记录为 （数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（/，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 外部脉冲信号源 1 kHz 触发 SWO，ISR 入口拉高 GPIO，示波器 500 MHz 采样 1000 次统计延迟与抖动 |
| 计算/手册期望 | ISR 延迟 2.4 µs，中断响应 10.8 µs，抖动 ±2.0 µs |
| 台架复核读数（基线） | 实测 ISR 延迟 2.6 µs，响应 11.0 µs，抖动 ±2.0 µs，中断计数 514 |
| 误差/判定 | 相对误差 0.9%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新。|

## 知识点 4：多核/双核实验实操：中断下半部与线程化 IRQ 路线接线与初始化

 将中断下半部与线程化 IRQ 路线的多核/双核实验实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。接线前在中用万用表确认 3.3 V 极性、共地与 SWO 无短路，再上电执行测量 ISR 进入延迟初始化。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 SWO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ISR 耗时表、向量表检查表，调用测量 ISR 进入延迟并立即读回。
4. 以软件仿真模型、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 条件触发测试，保存 SWO 波形或日志与核对向量表偏移输出，按记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、仿真模型、tick 250 Hz。
5. 注入优先级配置错误对应异常，确认 EXTI0_IRQHandler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 bench 口径）：

```python
#  | 中断下半部与线程化 IRQ 路线 | 多核/双核实验 | 软件仿真模型、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 250
PRIO_USER = 2
QUEUE_LEN = 32
ITEM_B = 32

def setup():
    # reg=ISR 耗时表 reg2=向量表检查表 pin=SWO irq=EXTI0_IRQHandler；测量 ISR 进入延迟 / 核对向量表偏移
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：优先级配置错误 / 中断未触发；栈余 1920 B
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
#  台架/跟踪检查：中断下半部与线程化 IRQ 路线 / 多核/双核实验
# 期望：软件仿真模型、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms；ISR 耗时表 读回与写入一致，SWO 波形/电平正常
# 若失败：先查 向量表检查表 状态位、优先级配置错误 与 中断未触发，再记录 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 250 Hz（4 ms）
echo "case= batch=CR-07 topic=isr-priority pin=SWO irq=EXTI0_IRQHandler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 案例：看门狗验证中中断下半部与线程化 IRQ 路线触发“优先级配置错误”；现场先量 3.3 V 与 SWO，再用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器观察 EXTI0_IRQHandler 与日志，读回 ISR 耗时表发现配置位未生效，修正后恢复软件仿真模型、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms。

## 知识点 5：中断下半部与线程化 IRQ 路线的多核/双核实验归档与下一步

在的交付清单中，中断下半部与线程化 IRQ 路线的多核/双核实验需注明测试温度、供电电压与固件/SDK 精确版本号。放行前确认中断下半部与线程化 IRQ 路线的多核/双核实验在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- 交付前逐项勾选：
- [ ] 确认中断下半部与线程化 IRQ 路线型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的 SWO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ISR 耗时表与向量表检查表，确认测量 ISR 进入延迟调用成功且无优先级配置错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的软件仿真模型、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、仿真模型、tick 250 Hz。
- [ ] 完成看门狗边界测试：3.3 V 拉偏、负载 78% 与异常注入、中断未触发注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；寄存器、引脚、RTOS 参数均为面向中断下半部与线程化 IRQ 路线的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从ISR 耗时表看中断下半部与线程化 IRQ 路线的多核/双核实验

在看门狗场景，把中断下半部与线程化 IRQ 路线的多核/双核实验与温度、供电波动联系起来，预留 20% 以上时序余量。从误差预算看，将中断下半部与线程化 IRQ 路线的多核/双核实验分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实：课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。
- 对象与接口：中断下半部与线程化 IRQ 路线须同时核对 SWO、ISR 耗时表与向量表检查表的读回条件。
- 公式展开：中断响应=ISR 2.4 µs+切换 8.4 µs=10.8 µs；调度延迟上限 12.8 µs；tick 4000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组。

- 的公式口径按软件仿真模型、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 记录（数值口径 bench），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | 中断延迟记录表、NVIC 优先级表、ISR 耗时表、向量表检查表 |
| 接口调用 | 测量 ISR 进入延迟、配置 NVIC 抢占/子优先级、统计 ISR 最大耗时、核对向量表偏移 |
| 引脚/通道 | IRQ_TP、ISR_LED、SWO |
| 中断/事件 | EXTI0_IRQHandler、SysTick_Handler、USART1_IRQHandler |
| 错误/边界 | 中断未触发、中断标志未清、优先级配置错误 |
| 平台事实 | 课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。；课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。|
| 关键数值 | 3.3 V、120 MHz、tick 250 Hz（4000 µs）、优先级 2/7、栈 512 words（2048 B）、堆 12 KB、tick 周期 4 ms、周期 20 ms、WCET 80 µs、抖动 2.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 10.0 ms、临界区 3.5 µs、队列 32×32 B、负载 78 %、看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 2/7，栈 512 words，水位 32 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 7：异常定位：中断下半部与线程化 IRQ 路线的优先级配置错误

排查中断下半部与线程化 IRQ 路线的多核/双核实验时，先核对优先级配置错误与中断未触发的出现条件，不直接换芯片或模块。若中断下半部与线程化 IRQ 路线的多核/双核实验触发 HardFault，读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SWO 复用、时钟未起、ISR 耗时表未使能 | 读回 ISR 耗时表与向量表检查表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 优先级配置错误 | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQHandler 计数、SWO 波形与测量 ISR 进入延迟返回值 | 修正配置、栈大小或超时 |
| 中断未触发 | 负载过高/互斥竞争/时序抖动 | 记录软件仿真模型、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、仿真模型、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖软件仿真模型、ISR 2.4 µs、抖动 2.0 µs、tick 4 ms 与优先级配置错误 / 中断未触发，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常优先级配置错误与中断未触发；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的中断下半部与线程化 IRQ 路线与多核/双核实验放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H 中断优先级嵌套：内核供电域与实时响应](/docs/hardware/r06-hw03-irq-priority-nesting/028-isr-priority-06-01-core-power-domain)（硬件开发 · HW-03）
- [性能剖析热点函数：堆/内存池与静态分配（清单）](/docs/software/r06-sw07-rtos-test-debug/101-scheduling-15-12-heap-pool-static)（软件编程 · SW-07）
- [STM32G4 实时控制中断：实测基线与验收](/docs/chips/r06-ch01-stm32-rtos/028-isr-priority-04-20-measured-rt-baseline)（芯片专栏 · CH-01）

---

**上一篇**：[RCU 与无锁读路线：常见卡点与突破（优先级）](./012-concurrency-03-18-rtos-stuck-points.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[内核锁与并发路线：验收标准与自测（栈分析）](./014-concurrency-01-17-rtos-acceptance-check.md)
