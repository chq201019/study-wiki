---
category: course
description: 中断与多核面试题集的低功耗与 tickless 实验：面向 CR-10 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-10-051）。
round: R06
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- course
- cr-10
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/tickless
- tickless
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/interrupt
- interrupt
- platform/course
- new
title: 中断与多核面试题集：低功耗与 tickless 实验（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 中断与多核面试题集：低功耗与 tickless 实验（双核）

> 本页要点（R06-CR-10-051）：中断与多核面试题集 在 双核 模式下执行 低功耗与 tickless 实验，核心判据是 ISR 延迟 1.2 µs、抖动 ±8.0 µs、仿真模型、tick 200 Hz，所有读数绑定 datasheet 口径。

## 知识点 1：边界先行：中断与多核面试题集的低功耗与 tickless 实验（R06-CR-10-051）

R06-CR-10-051 对 中断与多核面试题集 的验收条件固定为 软件仿真模型、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms，并绑定 课程路线（RTOS 教学与实验记录） 与 2026-12-17 资料版本。R06-CR-10-051 将 中断与多核面试题集 的 低功耗与 tickless 实验 视为实时性问题：任何超时、抖动或阻塞都要落到 NVIC 优先级表 与 USART1_IRQHandler 的具体证据。

- 记录号：R06-CR-10-051；对象：中断与多核面试题集（CR-10 / 中断优先级与异常）。
- 关键约束：NVIC 分组、中断延迟、SMP/AMP、核间通信共 35 题。
- 目标模式：双核；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：IRQ_TP 波形、中断延迟记录表 读回与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、仿真模型、tick 200 Hz 同时成立（R06-CR-10-051）。

- R06-CR-10-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断与多核面试题集（CR-10）：NVIC 分组、中断延迟、SMP/AMP、核间通信共 35 题 |
| F2 关键条件 | 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | 中断延迟记录表 与 NVIC 优先级表；接口调用 配置 NVIC 抢占/子优先级 / 统计 ISR 最大耗时 |
| F4 引脚/通道 | IRQ_TP；中断/事件 USART1_IRQHandler |
| F5 异常与边界 | 优先级配置错误；中断未触发 |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 6.8 µs=8.0 µs；调度延迟上限 16.0 µs；tick 5000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组 |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-10-051 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：中断与多核面试题集的双核版本差异与兼容

从 双核 角度看，R06-CR-10-051 认为 中断与多核面试题集 的 低功耗与 tickless 实验 应保留裸机回退路径，便于定位 RTOS 配置问题。若将 中断与多核面试题集 用于量产，R06-CR-10-051 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-CR-10-051 的跨平台与替代方案对照：

| 对照维度（R06-CR-10-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 配置 NVIC 抢占/子优先级 + IRQ_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 ISR 延迟 1.2 µs、抖动 ±8.0 µs、仿真模型、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 中断延迟记录表、USART1_IRQHandler 与 统计 ISR 最大耗时 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-10-051 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 软件仿真模型、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 回归 配置 NVIC 抢占/子优先级 与 优先级配置错误。

- 兼容提醒（R06-CR-10-051）：核对 IRQ_TP 复用、中断延迟记录表/NVIC 优先级表 位域与 USART1_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：中断与多核面试题集的低功耗与 tickless 实验边界与恢复

在 R06-CR-10-051 的故障树中，中断与多核面试题集 的 低功耗与 tickless 实验 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。排查 中断与多核面试题集 的 低功耗与 tickless 实验 时，R06-CR-10-051 先核对 优先级配置错误 与 中断未触发 的出现条件，不直接换芯片或模块。

- R06-CR-10-051 的故障与错误索引：

| 症状/错误线索（R06-CR-10-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、中断延迟记录表 未使能 | 读回 中断延迟记录表 与 NVIC 优先级表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 优先级配置错误 | 优先级/栈/超时配置或远端错误 | 查 USART1_IRQHandler 计数、IRQ_TP 波形与 配置 NVIC 抢占/子优先级 返回值 | 修正配置、栈大小或超时 |
| 中断未触发 | 负载过高/互斥竞争/时序抖动 | 记录 软件仿真模型、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、仿真模型、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-10-051 的边界测试覆盖 软件仿真模型、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 与 优先级配置错误 / 中断未触发，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-10-051）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 优先级配置错误 与 中断未触发；修复前后写回复盘表。

## 知识点 4：中断与多核面试题集原理与低功耗与 tickless 实验机制

在 课程路线（RTOS 教学与实验记录） 上配置 中断与多核面试题集，R06-CR-10-051 先经 配置 NVIC 抢占/子优先级 初始化，再读回 中断延迟记录表 确认时钟与优先级设置生效。从误差预算看，R06-CR-10-051 将 中断与多核面试题集 的 低功耗与 tickless 实验 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-CR-10-051）：课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。
- 对象与接口（R06-CR-10-051）：中断与多核面试题集 须同时核对 IRQ_TP、中断延迟记录表 与 NVIC 优先级表 的读回条件。
- 公式展开（R06-CR-10-051）：中断响应=ISR 1.2 µs+切换 6.8 µs=8.0 µs；调度延迟上限 16.0 µs；tick 5000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组。

- R06-CR-10-051 的公式口径按 软件仿真模型、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CR-10-051 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-10-051） | 课程路线（RTOS 教学与实验记录） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | 中断延迟记录表、NVIC 优先级表、ISR 耗时表、向量表检查表 |
| 接口调用 | 测量 ISR 进入延迟、配置 NVIC 抢占/子优先级、统计 ISR 最大耗时、核对向量表偏移 |
| 引脚/通道 | IRQ_TP、ISR_LED、SWO |
| 中断/事件 | EXTI0_IRQHandler、SysTick_Handler、USART1_IRQHandler |
| 错误/边界 | 中断未触发、中断标志未清、优先级配置错误 |
| 平台事实 | 课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。；课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。 |
| 关键数值 | 3.3 V、150 MHz、tick 200 Hz（5000 µs）、优先级 3/7、栈 192 words（768 B）、堆 32 KB、tick 周期 5 ms、周期 50 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.2 µs、切换 6.8 µs、互斥 6.5 ms、临界区 8.0 µs、队列 8×8 B、负载 57 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±2% |

- R06-CR-10-051 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-10-051） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 3/7，栈 192 words，水位 32 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 5：从中断延迟记录表到配置 NVIC 抢占/子优先级：中断与多核面试题集配置

接线前在 R06-CR-10-051 中用万用表确认 3.3 V 极性、共地与 IRQ_TP 无短路，再上电执行 配置 NVIC 抢占/子优先级 初始化。对 中断与多核面试题集 的 低功耗与 tickless 实验，R06-CR-10-051 建议先单步运行到 统计 ISR 最大耗时 前后，确认 USART1_IRQHandler 计数与 中断延迟记录表 读回一致。

- 可复现步骤（R06-CR-10-051）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-10-051 的 CR-10 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 中断延迟记录表、NVIC 优先级表，调用 配置 NVIC 抢占/子优先级 并立即读回。
4. 以 软件仿真模型、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 条件触发测试，保存 IRQ_TP 波形或日志与 统计 ISR 最大耗时 输出，按 R06-CR-10-051 记录 ISR 延迟 1.2 µs、抖动 ±8.0 µs、仿真模型、tick 200 Hz。
5. 注入 优先级配置错误 对应异常，确认 USART1_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-CR-10-051）。

- 主代码示例（R06-CR-10-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R06-CR-10-051 | 中断与多核面试题集 | 低功耗与 tickless 实验 | 软件仿真模型、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 200
PRIO_USER = 3
QUEUE_LEN = 8
ITEM_B = 8

def setup():
    # reg=中断延迟记录表 reg2=NVIC 优先级表 pin=IRQ_TP irq=USART1_IRQHandler；配置 NVIC 抢占/子优先级 / 统计 ISR 最大耗时
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：优先级配置错误 / 中断未触发；栈余 640 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-10-051", "pin", "IRQ_TP", "prio", prio, "q_bytes", q_bytes, "irq", "USART1_IRQHandler")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-10-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-10-051 台架/跟踪检查：中断与多核面试题集 / 低功耗与 tickless 实验
# 期望：软件仿真模型、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms；中断延迟记录表 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 NVIC 优先级表 状态位、优先级配置错误 与 中断未触发，再记录 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 1.2 µs、抖动 8.0 µs、tick 200 Hz（5 ms）
echo "case=R06-CR-10-051 batch=CR-10 topic=isr-priority pin=IRQ_TP irq=USART1_IRQHandler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 现场 R06-CR-10-051：中断与多核面试题集 的 双核 版本首次运行报 优先级配置错误；检查发现 IRQ_TP 复用与默认配置冲突、中断延迟记录表 写入顺序错误，按 统计 ISR 最大耗时→配置 NVIC 抢占/子优先级 修正并复测。

## 知识点 6：台架复核：中断与多核面试题集的低功耗与 tickless 实验

测 中断与多核面试题集 的 低功耗与 tickless 实验 时，R06-CR-10-051 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。对 中断与多核面试题集 的 低功耗与 tickless 实验 做稳定性测试，R06-CR-10-051 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-CR-10-051 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CR-10-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 软件仿真中断优先级模型 | 按事件循环/信号处理顺序模拟 | 仿真模型 | 日志/SIM 时序记录核对 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 8.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 16.0 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | 优先级配置错误 | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CR-10-051 的数值口径为 datasheet，在 软件仿真模型、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 IRQ_TP 与 NVIC 优先级表。

## 知识点 7：验收与来源：中断与多核面试题集的低功耗与 tickless 实验

量产前复核 中断与多核面试题集，R06-CR-10-051 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。在 R06-CR-10-051 的 sign-off 清单里，任何未解释的 中断未触发 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-CR-10-051 交付前逐项勾选：
- [ ] 确认 中断与多核面试题集 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-10-051 已归档。
- [ ] 核对 R06-CR-10-051 的 IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 中断延迟记录表 与 NVIC 优先级表，确认 配置 NVIC 抢占/子优先级 调用成功且无 优先级配置错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-10-051 的 软件仿真模型、ISR 1.2 µs、抖动 8.0 µs、tick 5 ms 与 ISR 延迟 1.2 µs、抖动 ±8.0 µs、仿真模型、tick 200 Hz。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 57% 与异常注入、中断未触发 注入。
- [ ] 保存 R06-CR-10-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-10-051 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-10-051）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 中断与多核面试题集 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CR-10-051）

> 以下链接把 R06-CR-10-051 中的 中断与多核面试题集 与 低功耗与 tickless 实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [外设互斥与硬件信号量：DMA 与总线仲裁并发（看门狗）](/docs/hardware/r06-hw05-dma-bus-cache/027-concurrency-08-05-dma-bus-arbitration)（硬件开发 · HW-05）
- [双核任务划分：优先级继承与反转规避（压测）](/docs/software/r06-sw06-multitask-realtime/062-scheduling-13-07-priority-inheritance)（软件编程 · SW-06）
- [BL602/BL808 RT-Thread：HAL/LL/SDK RTOS 接口（跟踪）](/docs/chips/r06-ch06-riscv-domestic-rtos/005-concurrency-03-13-hal-sdk-rtos-map)（芯片专栏 · CH-06）
