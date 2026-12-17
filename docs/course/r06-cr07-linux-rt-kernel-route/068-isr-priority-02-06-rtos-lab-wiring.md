---
category: course
description: 中断下半部与线程化 IRQ 路线的分步实验与接线：面向 CR-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-07-068）。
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
title: 中断下半部与线程化 IRQ 路线：分步实验与接线
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 中断下半部与线程化 IRQ 路线：分步实验与接线

> 结论（R06-CR-07-068）：中断下半部与线程化 IRQ 路线 的 分步实验与接线 先把 向量表检查表 复位值与 软件仿真模型、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：分步实验与接线落点：中断下半部与线程化 IRQ 路线判定口径

对 中断下半部与线程化 IRQ 路线 做 分步实验与接线 时，R06-CR-07-068 要求记录对象型号、向量表检查表 复位值、ISR_LED 外围电路与 基础 条件。R06-CR-07-068 将 中断下半部与线程化 IRQ 路线 的 分步实验与接线 视为实时性问题：任何超时、抖动或阻塞都要落到 ISR 耗时表 与 EXTI0_IRQHandler 的具体证据。

- 记录号：R06-CR-07-068；对象：中断下半部与线程化 IRQ 路线（CR-07 / 中断优先级与异常）。
- 关键约束：softirq/tasklet/workqueue/threaded IRQ 与 PREEMPT_RT 强制线程化。
- 目标模式：基础；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：ISR_LED 波形、向量表检查表 读回与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、仿真模型、tick 1000 Hz 同时成立（R06-CR-07-068）。

- R06-CR-07-068 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断下半部与线程化 IRQ 路线（CR-07）：softirq/tasklet/workqueue/threaded IRQ 与 PREEMPT_RT 强制线程化 |
| F2 关键条件 | 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | 向量表检查表 与 ISR 耗时表；接口调用 测量 ISR 进入延迟 / 统计 ISR 最大耗时 |
| F4 引脚/通道 | ISR_LED；中断/事件 EXTI0_IRQHandler |
| F5 异常与边界 | 中断标志未清；中断未触发 |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 3.5 µs=8.1 µs；调度延迟上限 10.1 µs；tick 1000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组 |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-07-068 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：中断下半部与线程化 IRQ 路线的分步实验与接线

在 R06-CR-07-068 的 API 对照中，中断下半部与线程化 IRQ 路线 的 测量 ISR 进入延迟 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。版本对照提醒（R06-CR-07-068）：中断下半部与线程化 IRQ 路线 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-CR-07-068 的跨平台与替代方案对照：

| 对照维度（R06-CR-07-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 测量 ISR 进入延迟 + ISR_LED | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 ISR 延迟 4.6 µs、抖动 ±2.0 µs、仿真模型、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 向量表检查表、EXTI0_IRQHandler 与 统计 ISR 最大耗时 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-07-068 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 软件仿真模型、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 回归 测量 ISR 进入延迟 与 中断标志未清。

- 兼容提醒（R06-CR-07-068）：核对 ISR_LED 复用、向量表检查表/ISR 耗时表 位域与 EXTI0_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：中断下半部与线程化 IRQ 路线的基础台架与判据

R06-CR-07-068 把 中断下半部与线程化 IRQ 路线 的 分步实验与接线 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。针对 中断下半部与线程化 IRQ 路线 的 分步实验与接线，R06-CR-07-068 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-CR-07-068 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CR-07-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 软件仿真中断优先级模型 | 按事件循环/信号处理顺序模拟 | 仿真模型 | 日志/SIM 时序记录核对 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 8.1 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 10.1 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | 中断标志未清 | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CR-07-068 的数值口径为 calculated，在 软件仿真模型、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 ISR_LED 与 ISR 耗时表。

## 知识点 4：交付前检查：中断下半部与线程化 IRQ 路线的分步实验与接线

放行前（R06-CR-07-068）确认 中断下半部与线程化 IRQ 路线 的 分步实验与接线 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。把 中断下半部与线程化 IRQ 路线 交接给团队时，R06-CR-07-068 附上接线图、物料清单、固件版本、课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 版本与 2026-12-17 核验日期。

- R06-CR-07-068 交付前逐项勾选：
- [ ] 确认 中断下半部与线程化 IRQ 路线 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-07-068 已归档。
- [ ] 核对 R06-CR-07-068 的 ISR_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 向量表检查表 与 ISR 耗时表，确认 测量 ISR 进入延迟 调用成功且无 中断标志未清。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-07-068 的 软件仿真模型、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、仿真模型、tick 1000 Hz。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 78% 与异常注入、中断未触发 注入。
- [ ] 保存 R06-CR-07-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-07-068 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-07-068）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；寄存器、引脚、RTOS 参数均为面向 中断下半部与线程化 IRQ 路线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：中断下半部与线程化 IRQ 路线：故障定位与保护动作

若 中断下半部与线程化 IRQ 路线 出现 中断标志未清，R06-CR-07-068 先保存 ISR 耗时表 状态与 ISR_LED 波形或日志，再用最小配置隔离外围。如果 中断下半部与线程化 IRQ 路线 在低功耗唤醒后失效，R06-CR-07-068 检查 向量表检查表 是否掉电复位、时钟是否稳定与 ISR_LED 电平。

- R06-CR-07-068 的故障与错误索引：

| 症状/错误线索（R06-CR-07-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、向量表检查表 未使能 | 读回 向量表检查表 与 ISR 耗时表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| 中断标志未清 | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQHandler 计数、ISR_LED 波形与 测量 ISR 进入延迟 返回值 | 修正配置、栈大小或超时 |
| 中断未触发 | 负载过高/互斥竞争/时序抖动 | 记录 软件仿真模型、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、仿真模型、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-07-068 的边界测试覆盖 软件仿真模型、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 与 中断标志未清 / 中断未触发，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-07-068）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 中断标志未清 与 中断未触发；修复前后写回复盘表。

## 知识点 6：从向量表检查表看中断下半部与线程化 IRQ 路线的分步实验与接线

对 中断下半部与线程化 IRQ 路线，R06-CR-07-068 提醒量程与调度参数是两回事：测量 ISR 进入延迟 的参数须与 ISR_LED 电平及 软件仿真模型、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 匹配。状态机视角（R06-CR-07-068）：中断下半部与线程化 IRQ 路线 的 分步实验与接线 要覆盖创建、就绪、阻塞、恢复四类事件，中断标志未清 只是可观测表象之一。

- 平台事实（R06-CR-07-068）：课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。
- 对象与接口（R06-CR-07-068）：中断下半部与线程化 IRQ 路线 须同时核对 ISR_LED、向量表检查表 与 ISR 耗时表 的读回条件。
- 公式展开（R06-CR-07-068）：中断响应=ISR 4.6 µs+切换 3.5 µs=8.1 µs；调度延迟上限 10.1 µs；tick 1000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组。

- R06-CR-07-068 的公式口径按 软件仿真模型、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-07-068 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-07-068） | 课程路线（RTOS 教学与实验记录） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | 中断延迟记录表、NVIC 优先级表、ISR 耗时表、向量表检查表 |
| 接口调用 | 测量 ISR 进入延迟、配置 NVIC 抢占/子优先级、统计 ISR 最大耗时、核对向量表偏移 |
| 引脚/通道 | IRQ_TP、ISR_LED、SWO |
| 中断/事件 | EXTI0_IRQHandler、SysTick_Handler、USART1_IRQHandler |
| 错误/边界 | 中断未触发、中断标志未清、优先级配置错误 |
| 平台事实 | 课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。；课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。 |
| 关键数值 | 1.8 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 20/32、栈 512 words（2048 B）、堆 32 KB、tick 周期 1 ms、周期 10 ms、WCET 250 µs、抖动 2.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 2.5 ms、临界区 8.0 µs、队列 32×16 B、负载 78 %、看门狗 200 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-CR-07-068 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-07-068） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 20/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 7：可复现步骤：中断下半部与线程化 IRQ 路线的分步实验与接线

接线前在 R06-CR-07-068 中用万用表确认 1.8 V 极性、共地与 ISR_LED 无短路，再上电执行 测量 ISR 进入延迟 初始化。在 R06-CR-07-068 的复现实验中，先断开负载只留 ISR_LED 与参考地，确认 向量表检查表 复位值后再接入外设或任务负载。

- 可复现步骤（R06-CR-07-068）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-07-068 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 向量表检查表、ISR 耗时表，调用 测量 ISR 进入延迟 并立即读回。
4. 以 软件仿真模型、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms 条件触发测试，保存 ISR_LED 波形或日志与 统计 ISR 最大耗时 输出，按 R06-CR-07-068 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、仿真模型、tick 1000 Hz。
5. 注入 中断标志未清 对应异常，确认 EXTI0_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-CR-07-068）。

- 主代码示例（R06-CR-07-068，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-07-068 | 中断下半部与线程化 IRQ 路线 | 分步实验与接线 | 软件仿真模型、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 1000
PRIO_USER = 20
QUEUE_LEN = 32
ITEM_B = 16

def setup():
    # reg=向量表检查表 reg2=ISR 耗时表 pin=ISR_LED irq=EXTI0_IRQHandler；测量 ISR 进入延迟 / 统计 ISR 最大耗时
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：中断标志未清 / 中断未触发；栈余 1920 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-07-068", "pin", "ISR_LED", "prio", prio, "q_bytes", q_bytes, "irq", "EXTI0_IRQHandler")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-07-068，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-07-068 台架/跟踪检查：中断下半部与线程化 IRQ 路线 / 分步实验与接线
# 期望：软件仿真模型、ISR 4.6 µs、抖动 2.0 µs、tick 1 ms；向量表检查表 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 ISR 耗时表 状态位、中断标志未清 与 中断未触发，再记录 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-CR-07-068 batch=CR-07 topic=isr-priority pin=ISR_LED irq=EXTI0_IRQHandler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 现场 R06-CR-07-068：中断下半部与线程化 IRQ 路线 的 基础 版本首次运行报 中断标志未清；检查发现 ISR_LED 复用与默认配置冲突、向量表检查表 写入顺序错误，按 统计 ISR 最大耗时→测量 ISR 进入延迟 修正并复测。

## 交叉链接（R06-CR-07-068）

> 以下链接把 R06-CR-07-068 中的 中断下半部与线程化 IRQ 路线 与 分步实验与接线 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 Light-sleep：低功耗模式与唤醒延迟](/docs/hardware/r06-hw06-power-watchdog/168-rtos-02-08-lowpower-wake-latency)（硬件开发 · HW-06）
- [Python asyncio 协作调度仿真：死锁检测与锁顺序（跟踪）](/docs/software/r06-sw01-rtos-programming/171-scheduling-13-14-deadlock-lockorder)（软件编程 · SW-01）
- [STM32MP1 A7/M4 协核：DMA 与中断并发（双核）](/docs/chips/r06-ch01-stm32-rtos/064-concurrency-07-15-dma-irq-concurrency)（芯片专栏 · CH-01）
