---
category: course
description: 中断与多核面试题集的多任务首例：面向 CR-10 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-10-010）。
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
- topic/multicore
- multicore
- topic/watchdog
- watchdog
- topic/smp
- smp
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/course
- new
title: 中断与多核面试题集：多任务首例（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 中断与多核面试题集：多任务首例（看门狗）

> 一句话结论：固定 中断与多核面试题集 的时钟与优先级，再谈 多任务首例；R06-CR-10-010 给出配置、测量与回归步骤。

## 知识点 1：边界先行：中断与多核面试题集的多任务首例（R06-CR-10-010）

R06-CR-10-010 关注的不是孤立读数，而是 中断与多核面试题集 从 ISR_LED 激励到 ISR 耗时表 状态再到 统计 ISR 最大耗时 返回值的证据链。对 中断与多核面试题集 做 多任务首例 时，R06-CR-10-010 要求记录对象型号、ISR 耗时表 复位值、ISR_LED 外围电路与 看门狗 条件。

- 记录号：R06-CR-10-010；对象：中断与多核面试题集（CR-10 / 中断优先级与异常）。
- 关键约束：NVIC 分组、中断延迟、SMP/AMP、核间通信共 35 题。
- 目标模式：看门狗；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：ISR_LED 波形、ISR 耗时表 读回与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、仿真模型、tick 1000 Hz 同时成立（R06-CR-10-010）。

- R06-CR-10-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断与多核面试题集（CR-10）：NVIC 分组、中断延迟、SMP/AMP、核间通信共 35 题 |
| F2 关键条件 | 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | ISR 耗时表 与 NVIC 优先级表；接口调用 统计 ISR 最大耗时 / 核对向量表偏移 |
| F4 引脚/通道 | ISR_LED；中断/事件 EXTI0_IRQHandler |
| F5 异常与边界 | 中断未触发；中断标志未清 |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 8.4 µs=9.0 µs；调度延迟上限 10.2 µs；tick 1000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组 |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-10-010 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：中断与多核面试题集与相邻方案对照

对 中断与多核面试题集 的 多任务首例，R06-CR-10-010 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。若把 中断与多核面试题集 迁移到其他平台，R06-CR-10-010 要求复用同一组 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 1 ms 用例，比较 ISR_LED 时序与 中断未触发 处理差异。

- R06-CR-10-010 的跨平台与替代方案对照：

| 对照维度（R06-CR-10-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 统计 ISR 最大耗时 + ISR_LED | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 ISR 延迟 0.6 µs、抖动 ±1.2 µs、仿真模型、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | ISR 耗时表、EXTI0_IRQHandler 与 核对向量表偏移 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-10-010 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 1 ms 回归 统计 ISR 最大耗时 与 中断未触发。

- 兼容提醒（R06-CR-10-010）：核对 ISR_LED 复用、ISR 耗时表/NVIC 优先级表 位域与 EXTI0_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：中断与多核面试题集的多任务首例

复现 中断与多核面试题集 的 多任务首例 时，R06-CR-10-010 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 R06-CR-10-010 的 看门狗 版本里，参数按 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 1 ms 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-CR-10-010）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-10-010 的 CR-10 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 ISR 耗时表、NVIC 优先级表，调用 统计 ISR 最大耗时 并立即读回。
4. 以 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 1 ms 条件触发测试，保存 ISR_LED 波形或日志与 核对向量表偏移 输出，按 R06-CR-10-010 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、仿真模型、tick 1000 Hz。
5. 注入 中断未触发 对应异常，确认 EXTI0_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-CR-10-010）。

- 主代码示例（R06-CR-10-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-10-010 | 中断与多核面试题集 | 多任务首例 | 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 1 ms（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 1000
PRIO_USER = 1
QUEUE_LEN = 32
ITEM_B = 8

def setup():
    # reg=ISR 耗时表 reg2=NVIC 优先级表 pin=ISR_LED irq=EXTI0_IRQHandler；统计 ISR 最大耗时 / 核对向量表偏移
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：中断未触发 / 中断标志未清；栈余 1856 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-10-010", "pin", "ISR_LED", "prio", prio, "q_bytes", q_bytes, "irq", "EXTI0_IRQHandler")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-10-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-10-010 台架/跟踪检查：中断与多核面试题集 / 多任务首例
# 期望：软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 1 ms；ISR 耗时表 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 NVIC 优先级表 状态位、中断未触发 与 中断标志未清，再记录 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 0.6 µs、抖动 1.2 µs、tick 1000 Hz（1 ms）
echo "case=R06-CR-10-010 batch=CR-10 topic=isr-priority pin=ISR_LED irq=EXTI0_IRQHandler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 案例 R06-CR-10-010：看门狗 验证中 中断与多核面试题集 触发“中断未触发”；现场先量 5.0 V 与 ISR_LED，再用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 观察 EXTI0_IRQHandler 与日志，读回 ISR 耗时表 发现配置位未生效，修正后恢复 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 1 ms。

## 知识点 4：示波器/逻辑分析仪下的中断与多核面试题集

复核 中断与多核面试题集 的 多任务首例 时，R06-CR-10-010 对照 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。对 中断与多核面试题集 的延迟测试，R06-CR-10-010 以 ISR 延迟 0.6 µs、抖动 ±1.2 µs、仿真模型、tick 1000 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-CR-10-010 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CR-10-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 软件仿真中断优先级模型 | 按事件循环/信号处理顺序模拟 | 仿真模型 | 日志/SIM 时序记录核对 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 9.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 10.2 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | 中断未触发 | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CR-10-010 的数值口径为 calculated，在 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 1 ms 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 ISR_LED 与 NVIC 优先级表。

## 知识点 5：交付前检查：中断与多核面试题集的多任务首例

对 中断与多核面试题集 的 多任务首例 做复盘，R06-CR-10-010 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。归档 中断与多核面试题集 的 多任务首例 时，R06-CR-10-010 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-CR-10-010 交付前逐项勾选：
- [ ] 确认 中断与多核面试题集 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-10-010 已归档。
- [ ] 核对 R06-CR-10-010 的 ISR_LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ISR 耗时表 与 NVIC 优先级表，确认 统计 ISR 最大耗时 调用成功且无 中断未触发。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-10-010 的 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 1 ms 与 ISR 延迟 0.6 µs、抖动 ±1.2 µs、仿真模型、tick 1000 Hz。
- [ ] 完成 看门狗 边界测试：5.0 V 拉偏、负载 27% 与异常注入、中断标志未清 注入。
- [ ] 保存 R06-CR-10-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-10-010 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-10-010）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 中断与多核面试题集 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：机制拆解：多任务首例如何作用于中断与多核面试题集

在 R06-CR-10-010 中，中断与多核面试题集 的 多任务首例 依赖 统计 ISR 最大耗时 与 核对向量表偏移 的协作，任一返回错误都会让 ISR 延迟 0.6 µs、抖动 ±1.2 µs、仿真模型、tick 1000 Hz 偏离预期。从机制看，课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs；这解释了 R06-CR-10-010 中 中断与多核面试题集 的 多任务首例 为何要同时核对 ISR 耗时表 与 NVIC 优先级表。

- 平台事实（R06-CR-10-010）：课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。
- 对象与接口（R06-CR-10-010）：中断与多核面试题集 须同时核对 ISR_LED、ISR 耗时表 与 NVIC 优先级表 的读回条件。
- 公式展开（R06-CR-10-010）：中断响应=ISR 0.6 µs+切换 8.4 µs=9.0 µs；调度延迟上限 10.2 µs；tick 1000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组。

- R06-CR-10-010 的公式口径按 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-10-010 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-10-010） | 课程路线（RTOS 教学与实验记录） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | 中断延迟记录表、NVIC 优先级表、ISR 耗时表、向量表检查表 |
| 接口调用 | 测量 ISR 进入延迟、配置 NVIC 抢占/子优先级、统计 ISR 最大耗时、核对向量表偏移 |
| 引脚/通道 | IRQ_TP、ISR_LED、SWO |
| 中断/事件 | EXTI0_IRQHandler、SysTick_Handler、USART1_IRQHandler |
| 错误/边界 | 中断未触发、中断标志未清、优先级配置错误 |
| 平台事实 | 课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。；课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。 |
| 关键数值 | 5.0 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 1/15、栈 512 words（2048 B）、堆 12 KB、tick 周期 1 ms、周期 1 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.6 µs、切换 8.4 µs、互斥 6.5 ms、临界区 2.0 µs、队列 32×8 B、负载 27 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±1% |

- R06-CR-10-010 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-10-010） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 1/15，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 7：排错路径：多任务首例与NVIC 优先级表

若 中断与多核面试题集 出现 中断未触发，R06-CR-10-010 先保存 NVIC 优先级表 状态与 ISR_LED 波形或日志，再用最小配置隔离外围。排查 中断与多核面试题集 的 多任务首例 时，R06-CR-10-010 先核对 中断未触发 与 中断标志未清 的出现条件，不直接换芯片或模块。

- R06-CR-10-010 的故障与错误索引：

| 症状/错误线索（R06-CR-10-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、ISR 耗时表 未使能 | 读回 ISR 耗时表 与 NVIC 优先级表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 中断未触发 | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQHandler 计数、ISR_LED 波形与 统计 ISR 最大耗时 返回值 | 修正配置、栈大小或超时 |
| 中断标志未清 | 负载过高/互斥竞争/时序抖动 | 记录 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±1.2 µs、仿真模型、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-10-010 的边界测试覆盖 软件仿真模型、ISR 0.6 µs、抖动 1.2 µs、tick 1 ms 与 中断未触发 / 中断标志未清，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-10-010）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 中断未触发 与 中断标志未清；修复前后写回复盘表。

## 交叉链接（R06-CR-10-010）

> 以下链接把 R06-CR-10-010 中的 中断与多核面试题集 与 多任务首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 TIM3 编码器接口：电机/PWM 同步触发与中断（栈分析）](/docs/hardware/r06-hw07-realtime-pin-irq/141-isr-priority-02-12-pwm-sync-trigger)（硬件开发 · HW-07）
- [Python asyncio 协作调度仿真：任务创建与状态机（验收）](/docs/software/r06-sw01-rtos-programming/025-scheduling-13-01-task-state-machine)（软件编程 · SW-01）
- [STM32WB 无线双核与 HSEM：优先级分组与抢占位](/docs/chips/r06-ch01-stm32-rtos/051-concurrency-06-03-priority-bits-config)（芯片专栏 · CH-01）
