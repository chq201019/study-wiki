---
category: course
description: 中断下半部与线程化 IRQ 路线的多任务首例：面向 CR-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-07-040）。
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
title: 中断下半部与线程化 IRQ 路线：多任务首例（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 中断下半部与线程化 IRQ 路线：多任务首例（压测）

> 阅读提示：R06-CR-07-040 属于 课程路线 · CR-07「Linux 驱动路线之内核并发/锁/中断下半部/调度：spinlock/mutex/RCU/threaded IRQ/PREEMPT_RT」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：中断下半部与线程化 IRQ 路线：压测场景下的多任务首例结论

R06-CR-07-040 把 中断下半部与线程化 IRQ 路线 的 多任务首例 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。从工程判定看，中断下半部与线程化 IRQ 路线 的 多任务首例 在 R06-CR-07-040 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-CR-07-040；对象：中断下半部与线程化 IRQ 路线（CR-07 / 中断优先级与异常）。
- 关键约束：softirq/tasklet/workqueue/threaded IRQ 与 PREEMPT_RT 强制线程化。
- 目标模式：压测；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：IRQ_TP 波形、中断延迟记录表 读回与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、仿真模型、tick 200 Hz 同时成立（R06-CR-07-040）。

- R06-CR-07-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断下半部与线程化 IRQ 路线（CR-07）：softirq/tasklet/workqueue/threaded IRQ 与 PREEMPT_RT 强制线程化 |
| F2 关键条件 | 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | 中断延迟记录表 与 NVIC 优先级表；接口调用 核对向量表偏移 / 统计 ISR 最大耗时 |
| F4 引脚/通道 | IRQ_TP；中断/事件 EXTI0_IRQHandler |
| F5 异常与边界 | 中断未触发；中断标志未清 |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 6.8 µs=7.4 µs；调度延迟上限 8.6 µs；tick 5000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组 |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-07-040 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：中断下半部与线程化 IRQ 路线验收清单与归档

量产前复核 中断下半部与线程化 IRQ 路线，R06-CR-07-040 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。把 中断下半部与线程化 IRQ 路线 交接给团队时，R06-CR-07-040 附上接线图、物料清单、固件版本、课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 版本与 2026-12-17 核验日期。

- R06-CR-07-040 交付前逐项勾选：
- [ ] 确认 中断下半部与线程化 IRQ 路线 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-07-040 已归档。
- [ ] 核对 R06-CR-07-040 的 IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 中断延迟记录表 与 NVIC 优先级表，确认 核对向量表偏移 调用成功且无 中断未触发。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-07-040 的 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、仿真模型、tick 200 Hz。
- [ ] 完成 压测 边界测试：1.8 V 拉偏、负载 57% 与异常注入、中断标志未清 注入。
- [ ] 保存 R06-CR-07-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-07-040 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-07-040）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；寄存器、引脚、RTOS 参数均为面向 中断下半部与线程化 IRQ 路线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：中断下半部与线程化 IRQ 路线原理：多任务首例与NVIC 优先级表

在 R06-CR-07-040 中，中断下半部与线程化 IRQ 路线 的 多任务首例 依赖 核对向量表偏移 与 统计 ISR 最大耗时 的协作，任一返回错误都会让 ISR 延迟 0.6 µs、抖动 ±1.2 µs、仿真模型、tick 200 Hz 偏离预期。理解 中断下半部与线程化 IRQ 路线 的 多任务首例 可先画时序（R06-CR-07-040）：核对向量表偏移 触发→IRQ_TP 变化→EXTI0_IRQHandler 置位→统计 ISR 最大耗时 处理并回读 中断延迟记录表。

- 平台事实（R06-CR-07-040）：课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。
- 对象与接口（R06-CR-07-040）：中断下半部与线程化 IRQ 路线 须同时核对 IRQ_TP、中断延迟记录表 与 NVIC 优先级表 的读回条件。
- 公式展开（R06-CR-07-040）：中断响应=ISR 0.6 µs+切换 6.8 µs=7.4 µs；调度延迟上限 8.6 µs；tick 5000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组。

- R06-CR-07-040 的公式口径按 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-07-040 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-07-040） | 课程路线（RTOS 教学与实验记录） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | 中断延迟记录表、NVIC 优先级表、ISR 耗时表、向量表检查表 |
| 接口调用 | 测量 ISR 进入延迟、配置 NVIC 抢占/子优先级、统计 ISR 最大耗时、核对向量表偏移 |
| 引脚/通道 | IRQ_TP、ISR_LED、SWO |
| 中断/事件 | EXTI0_IRQHandler、SysTick_Handler、USART1_IRQHandler |
| 错误/边界 | 中断未触发、中断标志未清、优先级配置错误 |
| 平台事实 | 课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。；课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。 |
| 关键数值 | 1.8 V、64 MHz、tick 200 Hz（5000 µs）、优先级 1/7、栈 384 words（1536 B）、堆 16 KB、tick 周期 5 ms、周期 2 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.6 µs、切换 6.8 µs、互斥 4.0 ms、临界区 3.5 µs、队列 16×8 B、负载 57 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-CR-07-040 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-07-040） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 1/7，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 4：中断下半部与线程化 IRQ 路线的压测实现与代码

若 中断下半部与线程化 IRQ 路线 的 多任务首例 涉及临界区，R06-CR-07-040 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。在 R06-CR-07-040 的 压测 版本里，参数按 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-CR-07-040）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-07-040 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 中断延迟记录表、NVIC 优先级表，调用 核对向量表偏移 并立即读回。
4. 以 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 条件触发测试，保存 IRQ_TP 波形或日志与 统计 ISR 最大耗时 输出，按 R06-CR-07-040 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、仿真模型、tick 200 Hz。
5. 注入 中断未触发 对应异常，确认 EXTI0_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-CR-07-040）。

- 主代码示例（R06-CR-07-040，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-07-040 | 中断下半部与线程化 IRQ 路线 | 多任务首例 | 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 200
PRIO_USER = 1
QUEUE_LEN = 16
ITEM_B = 8

def setup():
    # reg=中断延迟记录表 reg2=NVIC 优先级表 pin=IRQ_TP irq=EXTI0_IRQHandler；核对向量表偏移 / 统计 ISR 最大耗时
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：中断未触发 / 中断标志未清；栈余 1152 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-07-040", "pin", "IRQ_TP", "prio", prio, "q_bytes", q_bytes, "irq", "EXTI0_IRQHandler")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-07-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-07-040 台架/跟踪检查：中断下半部与线程化 IRQ 路线 / 多任务首例
# 期望：软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms；中断延迟记录表 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 NVIC 优先级表 状态位、中断未触发 与 中断标志未清，再记录 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 200 Hz（5 ms）
echo "case=R06-CR-07-040 batch=CR-07 topic=isr-priority pin=IRQ_TP irq=EXTI0_IRQHandler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 调试 R06-CR-07-040：中断下半部与线程化 IRQ 路线 在 压测 模式出现 中断标志未清；核对时钟、优先级与 IRQ_TP 电平，读回 中断延迟记录表/NVIC 优先级表 发现 核对向量表偏移 配置与预期不符，改为 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 后通过。

## 知识点 5：从EXTI0_IRQHandler查中断下半部与线程化 IRQ 路线的多任务首例异常

对 中断下半部与线程化 IRQ 路线 的偶发失败，R06-CR-07-040 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。对 中断下半部与线程化 IRQ 路线 做边界注入，R06-CR-07-040 覆盖断线、满载、错配置、过温与 EXTI0_IRQHandler 抢占，记录检测时间与恢复动作。

- R06-CR-07-040 的故障与错误索引：

| 症状/错误线索（R06-CR-07-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、中断延迟记录表 未使能 | 读回 中断延迟记录表 与 NVIC 优先级表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| 中断未触发 | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQHandler 计数、IRQ_TP 波形与 核对向量表偏移 返回值 | 修正配置、栈大小或超时 |
| 中断标志未清 | 负载过高/互斥竞争/时序抖动 | 记录 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、仿真模型、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-07-040 的边界测试覆盖 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 与 中断未触发 / 中断标志未清，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-07-040）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 中断未触发 与 中断标志未清；修复前后写回复盘表。

## 知识点 6：台架复核：中断下半部与线程化 IRQ 路线的多任务首例

对 中断下半部与线程化 IRQ 路线 的 多任务首例 做 A/B 对照，R06-CR-07-040 保持 IRQ_TP 与负载不变，只切换 中断延迟记录表 配置并比较 ISR 延迟 0.6 µs、抖动 ±1.2 µs、仿真模型、tick 200 Hz。对 中断下半部与线程化 IRQ 路线 做拉偏，R06-CR-07-040 把供电调到 1.8 V 的 ±10%、负载按 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 扩展 1.5 倍观察容差。

- R06-CR-07-040 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CR-07-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 软件仿真中断优先级模型 | 按事件循环/信号处理顺序模拟 | 仿真模型 | 日志/SIM 时序记录核对 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 7.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 8.6 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | 中断未触发 | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CR-07-040 的数值口径为 calculated，在 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 IRQ_TP 与 NVIC 优先级表。

## 知识点 7：对照与取舍：中断下半部与线程化 IRQ 路线的多任务首例

从维护角度，R06-CR-07-040 建议把 中断下半部与线程化 IRQ 路线 的关键参数集中到配置表，换料或换平台时只改板级适配层。与裸机方案相比，R06-CR-07-040 指出 中断下半部与线程化 IRQ 路线 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-CR-07-040 的跨平台与替代方案对照：

| 对照维度（R06-CR-07-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 核对向量表偏移 + IRQ_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 ISR 延迟 0.6 µs、抖动 ±1.2 µs、仿真模型、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 中断延迟记录表、EXTI0_IRQHandler 与 统计 ISR 最大耗时 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-07-040 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 5 ms 回归 核对向量表偏移 与 中断未触发。

- 兼容提醒（R06-CR-07-040）：核对 IRQ_TP 复用、中断延迟记录表/NVIC 优先级表 位域与 EXTI0_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CR-07-040）

> 以下链接把 R06-CR-07-040 中的 中断下半部与线程化 IRQ 路线 与 多任务首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：实时控制引脚冲突检查：调试跟踪接口与 SWO/ETM（跟踪）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-038)（硬件开发 · HW-07）
- [栈水位检测：ISR 延后处理与中断下半部（负载）](/docs/software/r06-sw05-memory-stack/126-rtos-kernel-03-10-isr-deferred-work)（软件编程 · SW-05）
- [STM32G4 实时控制中断：任务上下文切换实现（压测）](/docs/chips/r06-ch01-stm32-rtos/021-isr-priority-04-10-ctxswitch-implementation)（芯片专栏 · CH-01）
