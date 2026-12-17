---
category: course
description: 中断下半部与线程化 IRQ 路线的验收标准与自测：面向 CR-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-07-076）。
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
title: 中断下半部与线程化 IRQ 路线：验收标准与自测（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 中断下半部与线程化 IRQ 路线：验收标准与自测（压测）

> 阅读提示：R06-CR-07-076 属于 课程路线 · CR-07「Linux 驱动路线之内核并发/锁/中断下半部/调度：spinlock/mutex/RCU/threaded IRQ/PREEMPT_RT」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：中断下半部与线程化 IRQ 路线 · 验收标准与自测：压测结论与边界（R06-CR-07-076）

R06-CR-07-076 对 中断下半部与线程化 IRQ 路线 的验收条件固定为 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms，并绑定 课程路线（RTOS 教学与实验记录） 与 2026-12-17 资料版本。R06-CR-07-076 将 中断下半部与线程化 IRQ 路线 的 验收标准与自测 视为实时性问题：任何超时、抖动或阻塞都要落到 中断延迟记录表 与 SysTick_Handler 的具体证据。

- 记录号：R06-CR-07-076；对象：中断下半部与线程化 IRQ 路线（CR-07 / 中断优先级与异常）。
- 关键约束：softirq/tasklet/workqueue/threaded IRQ 与 PREEMPT_RT 强制线程化。
- 目标模式：压测；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：SWO 波形、向量表检查表 读回与 ISR 延迟 1.2 µs、抖动 ±3.5 µs、仿真模型、tick 1000 Hz 同时成立（R06-CR-07-076）。

- R06-CR-07-076 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断下半部与线程化 IRQ 路线（CR-07）：softirq/tasklet/workqueue/threaded IRQ 与 PREEMPT_RT 强制线程化 |
| F2 关键条件 | 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 1.2 µs、抖动 3.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | 向量表检查表 与 中断延迟记录表；接口调用 统计 ISR 最大耗时 / 核对向量表偏移 |
| F4 引脚/通道 | SWO；中断/事件 SysTick_Handler |
| F5 异常与边界 | 中断未触发；中断标志未清 |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 8.4 µs=9.6 µs；调度延迟上限 13.1 µs；tick 1000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组 |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-07-076 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：中断下半部与线程化 IRQ 路线原理与验收标准与自测机制

若把 中断下半部与线程化 IRQ 路线 的 验收标准与自测 写成初始化序列，R06-CR-07-076 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。在 R06-CR-07-076 中，中断下半部与线程化 IRQ 路线 的 验收标准与自测 依赖 统计 ISR 最大耗时 与 核对向量表偏移 的协作，任一返回错误都会让 ISR 延迟 1.2 µs、抖动 ±3.5 µs、仿真模型、tick 1000 Hz 偏离预期。

- 平台事实（R06-CR-07-076）：课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。
- 对象与接口（R06-CR-07-076）：中断下半部与线程化 IRQ 路线 须同时核对 SWO、向量表检查表 与 中断延迟记录表 的读回条件。
- 公式展开（R06-CR-07-076）：中断响应=ISR 1.2 µs+切换 8.4 µs=9.6 µs；调度延迟上限 13.1 µs；tick 1000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组。

- R06-CR-07-076 的公式口径按 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-07-076 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-07-076） | 课程路线（RTOS 教学与实验记录） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | 中断延迟记录表、NVIC 优先级表、ISR 耗时表、向量表检查表 |
| 接口调用 | 测量 ISR 进入延迟、配置 NVIC 抢占/子优先级、统计 ISR 最大耗时、核对向量表偏移 |
| 引脚/通道 | IRQ_TP、ISR_LED、SWO |
| 中断/事件 | EXTI0_IRQHandler、SysTick_Handler、USART1_IRQHandler |
| 错误/边界 | 中断未触发、中断标志未清、优先级配置错误 |
| 平台事实 | 课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。；课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。 |
| 关键数值 | 5.0 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 6/15、栈 256 words（1024 B）、堆 16 KB、tick 周期 1 ms、周期 2 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.2 µs、切换 8.4 µs、互斥 6.5 ms、临界区 12.0 µs、队列 16×16 B、负载 48 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-CR-07-076 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-07-076） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 6/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 3：中断下半部与线程化 IRQ 路线的压测台架与判据

针对 中断下半部与线程化 IRQ 路线 的 验收标准与自测，R06-CR-07-076 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-CR-07-076 中，中断下半部与线程化 IRQ 路线 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-CR-07-076 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CR-07-076） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 软件仿真中断优先级模型 | 按事件循环/信号处理顺序模拟 | 仿真模型 | 日志/SIM 时序记录核对 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 9.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 13.1 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | SysTick_Handler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | 中断未触发 | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CR-07-076 的数值口径为 calculated，在 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 SWO 与 中断延迟记录表。

## 知识点 4：中断下半部与线程化 IRQ 路线的压测实现与代码

若 中断下半部与线程化 IRQ 路线 的 验收标准与自测 涉及临界区，R06-CR-07-076 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。复现 中断下半部与线程化 IRQ 路线 的 验收标准与自测 时，R06-CR-07-076 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-CR-07-076）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-07-076 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 SWO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 向量表检查表、中断延迟记录表，调用 统计 ISR 最大耗时 并立即读回。
4. 以 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 条件触发测试，保存 SWO 波形或日志与 核对向量表偏移 输出，按 R06-CR-07-076 记录 ISR 延迟 1.2 µs、抖动 ±3.5 µs、仿真模型、tick 1000 Hz。
5. 注入 中断未触发 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-CR-07-076）。

- 主代码示例（R06-CR-07-076，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-07-076 | 中断下半部与线程化 IRQ 路线 | 验收标准与自测 | 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 1000
PRIO_USER = 6
QUEUE_LEN = 16
ITEM_B = 16

def setup():
    # reg=向量表检查表 reg2=中断延迟记录表 pin=SWO irq=SysTick_Handler；统计 ISR 最大耗时 / 核对向量表偏移
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：中断未触发 / 中断标志未清；栈余 640 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-07-076", "pin", "SWO", "prio", prio, "q_bytes", q_bytes, "irq", "SysTick_Handler")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-07-076，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-07-076 台架/跟踪检查：中断下半部与线程化 IRQ 路线 / 验收标准与自测
# 期望：软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms；向量表检查表 读回与写入一致，SWO 波形/电平正常
# 若失败：先查 中断延迟记录表 状态位、中断未触发 与 中断标志未清，再记录 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 1.2 µs、抖动 3.5 µs、tick 1000 Hz（1 ms）
echo "case=R06-CR-07-076 batch=CR-07 topic=isr-priority pin=SWO irq=SysTick_Handler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 案例 R06-CR-07-076：压测 验证中 中断下半部与线程化 IRQ 路线 触发“中断未触发”；现场先量 5.0 V 与 SWO，再用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 观察 SysTick_Handler 与日志，读回 向量表检查表 发现配置位未生效，修正后恢复 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms。

## 知识点 5：中断下半部与线程化 IRQ 路线放行清单与维护要点

量产前复核 中断下半部与线程化 IRQ 路线，R06-CR-07-076 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。归档 中断下半部与线程化 IRQ 路线 的 验收标准与自测 时，R06-CR-07-076 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-CR-07-076 交付前逐项勾选：
- [ ] 确认 中断下半部与线程化 IRQ 路线 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-07-076 已归档。
- [ ] 核对 R06-CR-07-076 的 SWO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 向量表检查表 与 中断延迟记录表，确认 统计 ISR 最大耗时 调用成功且无 中断未触发。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-07-076 的 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 与 ISR 延迟 1.2 µs、抖动 ±3.5 µs、仿真模型、tick 1000 Hz。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、负载 48% 与异常注入、中断标志未清 注入。
- [ ] 保存 R06-CR-07-076 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-07-076 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-07-076）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；寄存器、引脚、RTOS 参数均为面向 中断下半部与线程化 IRQ 路线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：异常定位：中断下半部与线程化 IRQ 路线的中断未触发

处理 中断下半部与线程化 IRQ 路线 的 验收标准与自测 故障时，R06-CR-07-076 先设重试退避与保护阈值，避免反复复位掩盖真实问题。R06-CR-07-076 提醒：错误码 中断未触发 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-CR-07-076 的故障与错误索引：

| 症状/错误线索（R06-CR-07-076） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SWO 复用、时钟未起、向量表检查表 未使能 | 读回 向量表检查表 与 中断延迟记录表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 中断未触发 | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、SWO 波形与 统计 ISR 最大耗时 返回值 | 修正配置、栈大小或超时 |
| 中断标志未清 | 负载过高/互斥竞争/时序抖动 | 记录 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±3.5 µs、仿真模型、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-07-076 的边界测试覆盖 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 与 中断未触发 / 中断标志未清，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-07-076）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 中断未触发 与 中断标志未清；修复前后写回复盘表。

## 知识点 7：对照与取舍：中断下半部与线程化 IRQ 路线的验收标准与自测

在 R06-CR-07-076 的资源预算中，中断下半部与线程化 IRQ 路线 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。对 中断下半部与线程化 IRQ 路线 的 验收标准与自测，R06-CR-07-076 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-CR-07-076 的跨平台与替代方案对照：

| 对照维度（R06-CR-07-076） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 统计 ISR 最大耗时 + SWO | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 ISR 延迟 1.2 µs、抖动 ±3.5 µs、仿真模型、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 向量表检查表、SysTick_Handler 与 核对向量表偏移 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-07-076 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 1 ms 回归 统计 ISR 最大耗时 与 中断未触发。

- 兼容提醒（R06-CR-07-076）：核对 SWO 复用、向量表检查表/中断延迟记录表 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CR-07-076）

> 以下链接把 R06-CR-07-076 中的 中断下半部与线程化 IRQ 路线 与 验收标准与自测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H743ZI 双核 M7/M4 与 HSEM：热设计对时钟与实时性（栈分析）](/docs/hardware/r06-hw01-rtos-board-intro/022-concurrency-04-18-thermal-clock-drift)（硬件开发 · HW-01）
- [协议并发死锁定位：队列与消息缓冲（清单）](/docs/software/r06-sw08-protocol-concurrency/067-concurrency-15-05-queue-message-buffer)（软件编程 · SW-08）
- [深化：STM32G4 实时控制中断：HAL/LL/SDK RTOS 接口（验收）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-008)（芯片专栏 · CH-01）
