---
category: course
description: 中断下半部与线程化 IRQ 路线的调度时序与甘特图：面向 CR-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-07-045）。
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
- topic/scheduler
- scheduler
- platform/course
- new
title: 中断下半部与线程化 IRQ 路线：调度时序与甘特图
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 中断下半部与线程化 IRQ 路线：调度时序与甘特图

> 先看结论：中断下半部与线程化 IRQ 路线 做 调度时序与甘特图 时，先量 SWO 与 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms，再读 NVIC 优先级表 与 ISR 耗时表（R06-CR-07-045）确认配置生效。

## 知识点 1：中断下半部与线程化 IRQ 路线：基础场景下的调度时序与甘特图结论

把 中断下半部与线程化 IRQ 路线 用于 基础 场景前，R06-CR-07-045 先界定边界：软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms，且 softirq/tasklet/workqueue/threaded IRQ 与 PREEMPT_RT 强制线程化。开始 中断下半部与线程化 IRQ 路线 的 调度时序与甘特图 之前，R06-CR-07-045 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-CR-07-045；对象：中断下半部与线程化 IRQ 路线（CR-07 / 中断优先级与异常）。
- 关键约束：softirq/tasklet/workqueue/threaded IRQ 与 PREEMPT_RT 强制线程化。
- 目标模式：基础；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：SWO 波形、NVIC 优先级表 读回与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、仿真模型、tick 250 Hz 同时成立（R06-CR-07-045）。

- R06-CR-07-045 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断下半部与线程化 IRQ 路线（CR-07）：softirq/tasklet/workqueue/threaded IRQ 与 PREEMPT_RT 强制线程化 |
| F2 关键条件 | 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | NVIC 优先级表 与 ISR 耗时表；接口调用 核对向量表偏移 / 测量 ISR 进入延迟 |
| F4 引脚/通道 | SWO；中断/事件 USART1_IRQHandler |
| F5 异常与边界 | 优先级配置错误；中断未触发 |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 3.5 µs=8.1 µs；调度延迟上限 20.6 µs；tick 4000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组 |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-07-045 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：中断下半部与线程化 IRQ 路线的基础证据链与复盘（R06-CR-07-045）

面向后续维护，R06-CR-07-045 在文档中写明 NVIC 优先级表 的敏感位、SWO 的复用冲突与 优先级配置错误 的恢复步骤。验收记录（R06-CR-07-045）需包含失败用例与恢复时间：中断下半部与线程化 IRQ 路线 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-CR-07-045 交付前逐项勾选：
- [ ] 确认 中断下半部与线程化 IRQ 路线 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-07-045 已归档。
- [ ] 核对 R06-CR-07-045 的 SWO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC 优先级表 与 ISR 耗时表，确认 核对向量表偏移 调用成功且无 优先级配置错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-07-045 的 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、仿真模型、tick 250 Hz。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 71% 与异常注入、中断未触发 注入。
- [ ] 保存 R06-CR-07-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-07-045 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-07-045）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；寄存器、引脚、RTOS 参数均为面向 中断下半部与线程化 IRQ 路线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：中断下半部与线程化 IRQ 路线在延迟、功耗与负载间的权衡

在 课程路线（RTOS 教学与实验记录） 与相邻平台之间移植 中断下半部与线程化 IRQ 路线 时，R06-CR-07-045 先对齐时钟/优先级与接口电平，再迁移 核对向量表偏移 调用。在 R06-CR-07-045 的资源预算中，中断下半部与线程化 IRQ 路线 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-CR-07-045 的跨平台与替代方案对照：

| 对照维度（R06-CR-07-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 核对向量表偏移 + SWO | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 ISR 延迟 4.6 µs、抖动 ±12.5 µs、仿真模型、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC 优先级表、USART1_IRQHandler 与 测量 ISR 进入延迟 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-07-045 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 回归 核对向量表偏移 与 优先级配置错误。

- 兼容提醒（R06-CR-07-045）：核对 SWO 复用、NVIC 优先级表/ISR 耗时表 位域与 USART1_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：中断下半部与线程化 IRQ 路线的优先级配置错误

对 中断下半部与线程化 IRQ 路线 的 调度时序与甘特图 看门狗复位，R06-CR-07-045 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R06-CR-07-045 中，中断下半部与线程化 IRQ 路线 的 优先级配置错误 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-CR-07-045 的故障与错误索引：

| 症状/错误线索（R06-CR-07-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SWO 复用、时钟未起、NVIC 优先级表 未使能 | 读回 NVIC 优先级表 与 ISR 耗时表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 优先级配置错误 | 优先级/栈/超时配置或远端错误 | 查 USART1_IRQHandler 计数、SWO 波形与 核对向量表偏移 返回值 | 修正配置、栈大小或超时 |
| 中断未触发 | 负载过高/互斥竞争/时序抖动 | 记录 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±12.5 µs、仿真模型、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-07-045 的边界测试覆盖 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 与 优先级配置错误 / 中断未触发，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-07-045）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 优先级配置错误 与 中断未触发；修复前后写回复盘表。

## 知识点 5：公式与事实：中断下半部与线程化 IRQ 路线的调度时序与甘特图

对 中断下半部与线程化 IRQ 路线，R06-CR-07-045 提醒量程与调度参数是两回事：核对向量表偏移 的参数须与 SWO 电平及 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 匹配。R06-CR-07-045 强调 中断下半部与线程化 IRQ 路线 的 调度时序与甘特图 存在共享资源竞争：SWO、NVIC 优先级表 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-CR-07-045）：课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。
- 对象与接口（R06-CR-07-045）：中断下半部与线程化 IRQ 路线 须同时核对 SWO、NVIC 优先级表 与 ISR 耗时表 的读回条件。
- 公式展开（R06-CR-07-045）：中断响应=ISR 4.6 µs+切换 3.5 µs=8.1 µs；调度延迟上限 20.6 µs；tick 4000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组。

- R06-CR-07-045 的公式口径按 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-07-045 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-07-045） | 课程路线（RTOS 教学与实验记录） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | 中断延迟记录表、NVIC 优先级表、ISR 耗时表、向量表检查表 |
| 接口调用 | 测量 ISR 进入延迟、配置 NVIC 抢占/子优先级、统计 ISR 最大耗时、核对向量表偏移 |
| 引脚/通道 | IRQ_TP、ISR_LED、SWO |
| 中断/事件 | EXTI0_IRQHandler、SysTick_Handler、USART1_IRQHandler |
| 错误/边界 | 中断未触发、中断标志未清、优先级配置错误 |
| 平台事实 | 课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。；课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。 |
| 关键数值 | 3.3 V、480 MHz、tick 250 Hz（4000 µs）、优先级 25/31、栈 192 words（768 B）、堆 32 KB、tick 周期 4 ms、周期 20 ms、WCET 320 µs、抖动 12.5 µs、ISR 4.6 µs、切换 3.5 µs、互斥 2.5 ms、临界区 3.5 µs、队列 8×32 B、负载 71 %、看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-CR-07-045 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-07-045） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 25/31，栈 192 words，水位 48 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 6：从NVIC 优先级表到核对向量表偏移：中断下半部与线程化 IRQ 路线配置

在 R06-CR-07-045 的复现实验中，先断开负载只留 SWO 与参考地，确认 NVIC 优先级表 复位值后再接入外设或任务负载。在 基础 实现中，R06-CR-07-045 把 中断下半部与线程化 IRQ 路线 的关键参数写成配置常量，禁止把 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 散落在多个文件。

- 可复现步骤（R06-CR-07-045）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-07-045 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 SWO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC 优先级表、ISR 耗时表，调用 核对向量表偏移 并立即读回。
4. 以 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 条件触发测试，保存 SWO 波形或日志与 测量 ISR 进入延迟 输出，按 R06-CR-07-045 记录 ISR 延迟 4.6 µs、抖动 ±12.5 µs、仿真模型、tick 250 Hz。
5. 注入 优先级配置错误 对应异常，确认 USART1_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-CR-07-045）。

- 主代码示例（R06-CR-07-045，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-07-045 | 中断下半部与线程化 IRQ 路线 | 调度时序与甘特图 | 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 250
PRIO_USER = 25
QUEUE_LEN = 8
ITEM_B = 32

def setup():
    # reg=NVIC 优先级表 reg2=ISR 耗时表 pin=SWO irq=USART1_IRQHandler；核对向量表偏移 / 测量 ISR 进入延迟
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：优先级配置错误 / 中断未触发；栈余 576 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-07-045", "pin", "SWO", "prio", prio, "q_bytes", q_bytes, "irq", "USART1_IRQHandler")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-07-045，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-07-045 台架/跟踪检查：中断下半部与线程化 IRQ 路线 / 调度时序与甘特图
# 期望：软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms；NVIC 优先级表 读回与写入一致，SWO 波形/电平正常
# 若失败：先查 ISR 耗时表 状态位、优先级配置错误 与 中断未触发，再记录 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 250 Hz（4 ms）
echo "case=R06-CR-07-045 batch=CR-07 topic=isr-priority pin=SWO irq=USART1_IRQHandler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 案例 R06-CR-07-045：基础 验证中 中断下半部与线程化 IRQ 路线 触发“优先级配置错误”；现场先量 3.3 V 与 SWO，再用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 观察 USART1_IRQHandler 与日志，读回 NVIC 优先级表 发现配置位未生效，修正后恢复 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms。

## 知识点 7：台架复核：中断下半部与线程化 IRQ 路线的调度时序与甘特图

R06-CR-07-045 的测量顺序是：静态电压与共地，再 SWO 波形与 USART1_IRQHandler 计数，然后带载测 ISR 延迟 4.6 µs、抖动 ±12.5 µs、仿真模型、tick 250 Hz，最后做异常与恢复。针对 中断下半部与线程化 IRQ 路线 的 调度时序与甘特图，R06-CR-07-045 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-CR-07-045 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CR-07-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 软件仿真中断优先级模型 | 按事件循环/信号处理顺序模拟 | 仿真模型 | 日志/SIM 时序记录核对 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 8.1 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 20.6 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | 优先级配置错误 | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CR-07-045 的数值口径为 calculated，在 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 SWO 与 ISR 耗时表。

## 交叉链接（R06-CR-07-045）

> 以下链接把 R06-CR-07-045 中的 中断下半部与线程化 IRQ 路线 与 调度时序与甘特图 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 DK 应用核/网络核 IPC：内核供电域与实时响应（对照）](/docs/hardware/r06-hw01-rtos-board-intro/041-concurrency-07-01-core-power-domain)（硬件开发 · HW-01）
- [RT-Thread 线程与邮箱：优先级继承与反转规避（量产）](/docs/software/r06-sw01-rtos-programming/007-rtos-kernel-10-07-priority-inheritance)（软件编程 · SW-01）
- [RP2040 alarm 与定时器：勘误与实时性限制（压测）](/docs/chips/r06-ch03-rp2040-2350-rtos/019-rtos-04-19-errata-rt-limits)（芯片专栏 · CH-03）
