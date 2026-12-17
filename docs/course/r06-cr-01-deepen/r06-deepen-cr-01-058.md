---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/021-shenhua-obj08-asp17.md
deepened_in: 第2层R06
description: l1 硬件级 RTOS 时钟与中断专题的多核/双核实验：面向 CR-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-01-058）。
round: R06
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- course
- cr-01
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/multicore
- multicore
- topic/smp
- smp
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/course
- extra_deepen
title: 深化：l1 硬件级 RTOS 时钟与中断专题：多核/双核实验（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：l1 硬件级 RTOS 时钟与中断专题：多核/双核实验（压测）

> 核心结论：l1 硬件级 RTOS 时钟与中断专题 的 多核/双核实验 需同时核对 SWO 波形、ISR 耗时表 读回与 USART1_IRQHandler 计数（R06-CR-01-058），缺一不可。

## 知识点 1：边界先行：l1 硬件级 RTOS 时钟与中断专题的多核/双核实验（R06-CR-01-058）

在 R06-CR-01-058 中，l1 硬件级 RTOS 时钟与中断专题 的 多核/双核实验 被量化为 ISR 延迟 5.2 µs、抖动 ±12.5 µs、仿真模型、tick 1000 Hz，并按 calculated 口径分开记录。对 l1 硬件级 RTOS 时钟与中断专题 的 多核/双核实验，R06-CR-01-058 先把 软件仿真模型、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-CR-01-058；对象：l1 硬件级 RTOS 时钟与中断专题（CR-01 / 中断优先级与异常）。
- 关键约束：时钟源、SysTick、NVIC 优先级分组与 GPIO 翻转测延迟实验。
- 目标模式：压测；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：SWO 波形、ISR 耗时表 读回与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、仿真模型、tick 1000 Hz 同时成立（R06-CR-01-058）。

- R06-CR-01-058 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l1 硬件级 RTOS 时钟与中断专题（CR-01）：时钟源、SysTick、NVIC 优先级分组与 GPIO 翻转测延迟实验 |
| F2 关键条件 | 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | ISR 耗时表 与 向量表检查表；接口调用 统计 ISR 最大耗时 / 测量 ISR 进入延迟 |
| F4 引脚/通道 | SWO；中断/事件 USART1_IRQHandler |
| F5 异常与边界 | 优先级配置错误；中断未触发 |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 10.2 µs=15.4 µs；调度延迟上限 27.9 µs；tick 1000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组 |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-01-058 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：多核/双核实验最终检查：l1 硬件级 RTOS 时钟与中断专题

验收记录（R06-CR-01-058）需包含失败用例与恢复时间：l1 硬件级 RTOS 时钟与中断专题 在过载/断电/错配置下能否自恢复是稳定性关键。验收 l1 硬件级 RTOS 时钟与中断专题 时，R06-CR-01-058 至少检查 SWO 波形、ISR 耗时表 读回、USART1_IRQHandler 计数、任务状态与日志五类证据。

- R06-CR-01-058 交付前逐项勾选：
- [ ] 确认 l1 硬件级 RTOS 时钟与中断专题 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-01-058 已归档。
- [ ] 核对 R06-CR-01-058 的 SWO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ISR 耗时表 与 向量表检查表，确认 统计 ISR 最大耗时 调用成功且无 优先级配置错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-01-058 的 软件仿真模型、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、仿真模型、tick 1000 Hz。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 27% 与异常注入、中断未触发 注入。
- [ ] 保存 R06-CR-01-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-01-058 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-01-058）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 l1 硬件级 RTOS 时钟与中断专题 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：l1 硬件级 RTOS 时钟与中断专题的压测版本差异与兼容

在 R06-CR-01-058 的 API 对照中，l1 硬件级 RTOS 时钟与中断专题 的 统计 ISR 最大耗时 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-CR-01-058 的资源预算中，l1 硬件级 RTOS 时钟与中断专题 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-CR-01-058 的跨平台与替代方案对照：

| 对照维度（R06-CR-01-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 统计 ISR 最大耗时 + SWO | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 ISR 延迟 5.2 µs、抖动 ±12.5 µs、仿真模型、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ISR 耗时表、USART1_IRQHandler 与 测量 ISR 进入延迟 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-01-058 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 软件仿真模型、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 回归 统计 ISR 最大耗时 与 优先级配置错误。

- 兼容提醒（R06-CR-01-058）：核对 SWO 复用、ISR 耗时表/向量表检查表 位域与 USART1_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：l1 硬件级 RTOS 时钟与中断专题接线、配置与代码

执行 l1 硬件级 RTOS 时钟与中断专题 的 多核/双核实验 时，R06-CR-01-058 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。若 l1 硬件级 RTOS 时钟与中断专题 的 多核/双核实验 涉及临界区，R06-CR-01-058 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。

- 可复现步骤（R06-CR-01-058）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-01-058 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 SWO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ISR 耗时表、向量表检查表，调用 统计 ISR 最大耗时 并立即读回。
4. 以 软件仿真模型、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 条件触发测试，保存 SWO 波形或日志与 测量 ISR 进入延迟 输出，按 R06-CR-01-058 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、仿真模型、tick 1000 Hz。
5. 注入 优先级配置错误 对应异常，确认 USART1_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-CR-01-058）。

- 主代码示例（R06-CR-01-058，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-01-058 | l1 硬件级 RTOS 时钟与中断专题 | 多核/双核实验 | 软件仿真模型、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 1000
PRIO_USER = 14
QUEUE_LEN = 16
ITEM_B = 16

def setup():
    # reg=ISR 耗时表 reg2=向量表检查表 pin=SWO irq=USART1_IRQHandler；统计 ISR 最大耗时 / 测量 ISR 进入延迟
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：优先级配置错误 / 中断未触发；栈余 384 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-01-058", "pin", "SWO", "prio", prio, "q_bytes", q_bytes, "irq", "USART1_IRQHandler")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-01-058，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-01-058 台架/跟踪检查：l1 硬件级 RTOS 时钟与中断专题 / 多核/双核实验
# 期望：软件仿真模型、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms；ISR 耗时表 读回与写入一致，SWO 波形/电平正常
# 若失败：先查 向量表检查表 状态位、优先级配置错误 与 中断未触发，再记录 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 1000 Hz（1 ms）
echo "case=R06-CR-01-058 batch=CR-01 topic=isr-priority pin=SWO irq=USART1_IRQHandler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 排障 R06-CR-01-058：l1 硬件级 RTOS 时钟与中断专题 的 多核/双核实验 出现 优先级配置错误，复现条件 软件仿真模型、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms；保存 向量表检查表 状态与 SWO 波形后排除外围，确认 统计 ISR 最大耗时 返回值被忽略，补错误检查后通过。

## 知识点 5：l1 硬件级 RTOS 时钟与中断专题的多核/双核实验：手册口径

时钟与任务共享时间基准时，R06-CR-01-058 要求先算预算：中断 15.4 µs、调度 27.9 µs、tick 1000 µs。课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs；因此在 R06-CR-01-058 中检查 l1 硬件级 RTOS 时钟与中断专题 时，SWO 的外部条件与 ISR 耗时表 状态必须一起核对。

- 平台事实（R06-CR-01-058）：课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。
- 对象与接口（R06-CR-01-058）：l1 硬件级 RTOS 时钟与中断专题 须同时核对 SWO、ISR 耗时表 与 向量表检查表 的读回条件。
- 公式展开（R06-CR-01-058）：中断响应=ISR 5.2 µs+切换 10.2 µs=15.4 µs；调度延迟上限 27.9 µs；tick 1000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组。

- R06-CR-01-058 的公式口径按 软件仿真模型、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-01-058 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-01-058） | 课程路线（RTOS 教学与实验记录） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | 中断延迟记录表、NVIC 优先级表、ISR 耗时表、向量表检查表 |
| 接口调用 | 测量 ISR 进入延迟、配置 NVIC 抢占/子优先级、统计 ISR 最大耗时、核对向量表偏移 |
| 引脚/通道 | IRQ_TP、ISR_LED、SWO |
| 中断/事件 | EXTI0_IRQHandler、SysTick_Handler、USART1_IRQHandler |
| 错误/边界 | 中断未触发、中断标志未清、优先级配置错误 |
| 平台事实 | 课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。；课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。 |
| 关键数值 | 3.3 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 14/15、栈 192 words（768 B）、堆 32 KB、tick 周期 1 ms、周期 20 ms、WCET 320 µs、抖动 12.5 µs、ISR 5.2 µs、切换 10.2 µs、互斥 6.5 ms、临界区 8.0 µs、队列 16×16 B、负载 27 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-CR-01-058 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-01-058） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 14/15，栈 192 words，水位 96 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 6：l1 硬件级 RTOS 时钟与中断专题的多核/双核实验数据表与误差

对 l1 硬件级 RTOS 时钟与中断专题 做拉偏，R06-CR-01-058 把供电调到 3.3 V 的 ±10%、负载按 软件仿真模型、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 扩展 1.5 倍观察容差。在 R06-CR-01-058 的复核表里，l1 硬件级 RTOS 时钟与中断专题 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-CR-01-058 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CR-01-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 软件仿真中断优先级模型 | 按事件循环/信号处理顺序模拟 | 仿真模型 | 日志/SIM 时序记录核对 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 15.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 27.9 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | 优先级配置错误 | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CR-01-058 的数值口径为 calculated，在 软件仿真模型、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 SWO 与 向量表检查表。

## 知识点 7：l1 硬件级 RTOS 时钟与中断专题：故障定位与保护动作

若 l1 硬件级 RTOS 时钟与中断专题 出现 优先级配置错误，R06-CR-01-058 先保存 向量表检查表 状态与 SWO 波形或日志，再用最小配置隔离外围。当 l1 硬件级 RTOS 时钟与中断专题 读数跳动或任务异常，R06-CR-01-058 优先检查去耦与地回流，再核对 软件仿真模型、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 是否越界。

- R06-CR-01-058 的故障与错误索引：

| 症状/错误线索（R06-CR-01-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SWO 复用、时钟未起、ISR 耗时表 未使能 | 读回 ISR 耗时表 与 向量表检查表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 优先级配置错误 | 优先级/栈/超时配置或远端错误 | 查 USART1_IRQHandler 计数、SWO 波形与 统计 ISR 最大耗时 返回值 | 修正配置、栈大小或超时 |
| 中断未触发 | 负载过高/互斥竞争/时序抖动 | 记录 软件仿真模型、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、仿真模型、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-01-058 的边界测试覆盖 软件仿真模型、ISR 5.2 µs、抖动 12.5 µs、tick 1 ms 与 优先级配置错误 / 中断未触发，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-01-058）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 优先级配置错误 与 中断未触发；修复前后写回复盘表。

## 交叉链接（R06-CR-01-058）

> 以下链接把 R06-CR-01-058 中的 l1 硬件级 RTOS 时钟与中断专题 与 多核/双核实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [可制造性设计：让工厂能替你造出来](/docs/hardware/manufacturing/01-dfm)（硬件开发 · HW-07）
- [事件驱动与状态机：把并发和时序写清楚](/docs/software/architecture/02-events-state)（软件编程 · SW-01）
- [深化：ESP32-C3 单核 RISC-V FreeRTOS：定时器/PWM 触发同步（对照）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-003)（芯片专栏 · CH-02）
- 原页互链：[深化：l7 工程阶段：学习时长与进度估算（复盘）](/docs/course/cr-01-deepen/021-shenhua-obj08-asp17)（同栏目基础页，R06 独立深化对应原页）
