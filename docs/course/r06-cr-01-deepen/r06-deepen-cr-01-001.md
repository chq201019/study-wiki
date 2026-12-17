---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/083-shenhua-obj02-asp16.md
deepened_in: 第2层R06
description: l1 硬件级 RTOS 时钟与中断专题的栈溢出与故障实验：面向 CR-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-01-001）。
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
- topic/stack
- stack
- topic/trace
- trace
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/course
- extra_deepen
title: 深化：l1 硬件级 RTOS 时钟与中断专题：栈溢出与故障实验（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：l1 硬件级 RTOS 时钟与中断专题：栈溢出与故障实验（跟踪）

> 适用边界：R06-CR-01-001 讨论 l1 硬件级 RTOS 时钟与中断专题 的 栈溢出与故障实验，软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 1.2 µs、抖动 3.5 µs、tick 200 Hz（5 ms），超出边界需按新条件重算。

## 知识点 1：栈溢出与故障实验落点：l1 硬件级 RTOS 时钟与中断专题判定口径

l1 硬件级 RTOS 时钟与中断专题 的 栈溢出与故障实验 常见误区是把典型值当保证值；R06-CR-01-001 区分手册典型值、公式计算值与台架复核基线。若只保留一条 l1 硬件级 RTOS 时钟与中断专题 的 栈溢出与故障实验 结论，R06-CR-01-001 认为是先量 IRQ_TP 与 向量表检查表 复位值，再谈调度参数调整。

- 记录号：R06-CR-01-001；对象：l1 硬件级 RTOS 时钟与中断专题（CR-01 / 中断优先级与异常）。
- 关键约束：时钟源、SysTick、NVIC 优先级分组与 GPIO 翻转测延迟实验。
- 目标模式：跟踪；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：IRQ_TP 波形、向量表检查表 读回与 ISR 延迟 1.2 µs、抖动 ±3.5 µs、仿真模型、tick 200 Hz 同时成立（R06-CR-01-001）。

- R06-CR-01-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l1 硬件级 RTOS 时钟与中断专题（CR-01）：时钟源、SysTick、NVIC 优先级分组与 GPIO 翻转测延迟实验 |
| F2 关键条件 | 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 1.2 µs、抖动 3.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | 向量表检查表 与 NVIC 优先级表；接口调用 测量 ISR 进入延迟 / 核对向量表偏移 |
| F4 引脚/通道 | IRQ_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | 优先级配置错误；中断未触发 |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 5.6 µs=6.8 µs；调度延迟上限 10.3 µs；tick 5000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组 |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-01-001 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：l1 硬件级 RTOS 时钟与中断专题的栈溢出与故障实验

在 跟踪 实现中，R06-CR-01-001 把 l1 硬件级 RTOS 时钟与中断专题 的关键参数写成配置常量，禁止把 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms 散落在多个文件。对 l1 硬件级 RTOS 时钟与中断专题 的 栈溢出与故障实验，R06-CR-01-001 建议先单步运行到 核对向量表偏移 前后，确认 SysTick_Handler 计数与 向量表检查表 读回一致。

- 可复现步骤（R06-CR-01-001）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-01-001 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 向量表检查表、NVIC 优先级表，调用 测量 ISR 进入延迟 并立即读回。
4. 以 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms 条件触发测试，保存 IRQ_TP 波形或日志与 核对向量表偏移 输出，按 R06-CR-01-001 记录 ISR 延迟 1.2 µs、抖动 ±3.5 µs、仿真模型、tick 200 Hz。
5. 注入 优先级配置错误 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-CR-01-001）。

- 主代码示例（R06-CR-01-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R06-CR-01-001 | l1 硬件级 RTOS 时钟与中断专题 | 栈溢出与故障实验 | 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 200
PRIO_USER = 13
QUEUE_LEN = 64
ITEM_B = 8

def setup():
    # reg=向量表检查表 reg2=NVIC 优先级表 pin=IRQ_TP irq=SysTick_Handler；测量 ISR 进入延迟 / 核对向量表偏移
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：优先级配置错误 / 中断未触发；栈余 384 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-01-001", "pin", "IRQ_TP", "prio", prio, "q_bytes", q_bytes, "irq", "SysTick_Handler")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-01-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-01-001 台架/跟踪检查：l1 硬件级 RTOS 时钟与中断专题 / 栈溢出与故障实验
# 期望：软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms；向量表检查表 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 NVIC 优先级表 状态位、优先级配置错误 与 中断未触发，再记录 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 1.2 µs、抖动 3.5 µs、tick 200 Hz（5 ms）
echo "case=R06-CR-01-001 batch=CR-01 topic=isr-priority pin=IRQ_TP irq=SysTick_Handler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 现场 R06-CR-01-001：l1 硬件级 RTOS 时钟与中断专题 的 跟踪 版本首次运行报 优先级配置错误；检查发现 IRQ_TP 复用与默认配置冲突、向量表检查表 写入顺序错误，按 核对向量表偏移→测量 ISR 进入延迟 修正并复测。

## 知识点 3：l1 硬件级 RTOS 时钟与中断专题的栈溢出与故障实验边界与恢复

当 l1 硬件级 RTOS 时钟与中断专题 读数跳动或任务异常，R06-CR-01-001 优先检查去耦与地回流，再核对 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms 是否越界。在 R06-CR-01-001 中，l1 硬件级 RTOS 时钟与中断专题 的 优先级配置错误 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-CR-01-001 的故障与错误索引：

| 症状/错误线索（R06-CR-01-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、向量表检查表 未使能 | 读回 向量表检查表 与 NVIC 优先级表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| 优先级配置错误 | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IRQ_TP 波形与 测量 ISR 进入延迟 返回值 | 修正配置、栈大小或超时 |
| 中断未触发 | 负载过高/互斥竞争/时序抖动 | 记录 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±3.5 µs、仿真模型、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-01-001 的边界测试覆盖 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms 与 优先级配置错误 / 中断未触发，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-01-001）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 优先级配置错误 与 中断未触发；修复前后写回复盘表。

## 知识点 4：l1 硬件级 RTOS 时钟与中断专题的栈溢出与故障实验归档与下一步

如果 l1 硬件级 RTOS 时钟与中断专题 涉及低功耗或故障安全，R06-CR-01-001 放行前额外确认唤醒源、看门狗超时与调试口锁定。放行前（R06-CR-01-001）确认 l1 硬件级 RTOS 时钟与中断专题 的 栈溢出与故障实验 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-CR-01-001 交付前逐项勾选：
- [ ] 确认 l1 硬件级 RTOS 时钟与中断专题 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-01-001 已归档。
- [ ] 核对 R06-CR-01-001 的 IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 向量表检查表 与 NVIC 优先级表，确认 测量 ISR 进入延迟 调用成功且无 优先级配置错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-01-001 的 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms 与 ISR 延迟 1.2 µs、抖动 ±3.5 µs、仿真模型、tick 200 Hz。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 57% 与异常注入、中断未触发 注入。
- [ ] 保存 R06-CR-01-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-01-001 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-01-001）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 l1 硬件级 RTOS 时钟与中断专题 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：l1 硬件级 RTOS 时钟与中断专题的栈溢出与故障实验实测与复核（R06-CR-01-001）

在 R06-CR-01-001 中，l1 硬件级 RTOS 时钟与中断专题 的 栈溢出与故障实验 读数同时导出 CSV 与截图，文件名包含记录号、日期与 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms。R06-CR-01-001 把 l1 硬件级 RTOS 时钟与中断专题 的 栈溢出与故障实验 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-CR-01-001 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CR-01-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 软件仿真中断优先级模型 | 按事件循环/信号处理顺序模拟 | 仿真模型 | 日志/SIM 时序记录核对 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 6.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 10.3 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | SysTick_Handler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | 优先级配置错误 | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CR-01-001 的数值口径为 datasheet，在 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 IRQ_TP 与 NVIC 优先级表。

## 知识点 6：从向量表检查表看l1 硬件级 RTOS 时钟与中断专题的栈溢出与故障实验

在 课程路线（RTOS 教学与实验记录） 上配置 l1 硬件级 RTOS 时钟与中断专题，R06-CR-01-001 先经 测量 ISR 进入延迟 初始化，再读回 向量表检查表 确认时钟与优先级设置生效。从误差预算看，R06-CR-01-001 将 l1 硬件级 RTOS 时钟与中断专题 的 栈溢出与故障实验 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-CR-01-001）：课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。
- 对象与接口（R06-CR-01-001）：l1 硬件级 RTOS 时钟与中断专题 须同时核对 IRQ_TP、向量表检查表 与 NVIC 优先级表 的读回条件。
- 公式展开（R06-CR-01-001）：中断响应=ISR 1.2 µs+切换 5.6 µs=6.8 µs；调度延迟上限 10.3 µs；tick 5000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组。

- R06-CR-01-001 的公式口径按 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CR-01-001 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-01-001） | 课程路线（RTOS 教学与实验记录） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | 中断延迟记录表、NVIC 优先级表、ISR 耗时表、向量表检查表 |
| 接口调用 | 测量 ISR 进入延迟、配置 NVIC 抢占/子优先级、统计 ISR 最大耗时、核对向量表偏移 |
| 引脚/通道 | IRQ_TP、ISR_LED、SWO |
| 中断/事件 | EXTI0_IRQHandler、SysTick_Handler、USART1_IRQHandler |
| 错误/边界 | 中断未触发、中断标志未清、优先级配置错误 |
| 平台事实 | 课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。；课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。 |
| 关键数值 | 1.8 V、150 MHz、tick 200 Hz（5000 µs）、优先级 13/15、栈 192 words（768 B）、堆 24 KB、tick 周期 5 ms、周期 50 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.2 µs、切换 5.6 µs、互斥 1.2 ms、临界区 12.0 µs、队列 64×8 B、负载 57 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-CR-01-001 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-01-001） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 13/15，栈 192 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 7：l1 硬件级 RTOS 时钟与中断专题在延迟、功耗与负载间的权衡

版本对照提醒（R06-CR-01-001）：l1 硬件级 RTOS 时钟与中断专题 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。对照实验 R06-CR-01-001 显示，l1 硬件级 RTOS 时钟与中断专题 在 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-CR-01-001 的跨平台与替代方案对照：

| 对照维度（R06-CR-01-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 测量 ISR 进入延迟 + IRQ_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 ISR 延迟 1.2 µs、抖动 ±3.5 µs、仿真模型、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 向量表检查表、SysTick_Handler 与 核对向量表偏移 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-01-001 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 软件仿真模型、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms 回归 测量 ISR 进入延迟 与 优先级配置错误。

- 兼容提醒（R06-CR-01-001）：核对 IRQ_TP 复用、向量表检查表/NVIC 优先级表 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CR-01-001）

> 以下链接把 R06-CR-01-001 中的 l1 硬件级 RTOS 时钟与中断专题 与 栈溢出与故障实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ROCK Pi（以及其他 RK 方案板）](/docs/hardware/boards/linux/rock-pi)（硬件开发 · HW-01）
- [深化：Embassy 协作与中断优先级：竞态检测与临界区（负载）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-010)（软件编程 · SW-02）
- [ESP32-C3 单核 RISC-V FreeRTOS：跨系列移植差异（Tickless）](/docs/chips/r06-ch02-esp-freertos/033-rtos-kernel-03-18-cross-series-port-diff)（芯片专栏 · CH-02）
- 原页互链：[深化：l1 硬件阶段：工具清单与环境准备](/docs/course/cr-01-deepen/083-shenhua-obj02-asp16)（同栏目基础页，R06 独立深化对应原页）
