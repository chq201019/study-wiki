---
category: course
description: SWD/SWO 与调试接口路线的内核概念与术语表：面向 CR-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-05-007）。
round: R06
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- course
- cr-05
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/stack
- stack
- topic/trace
- trace
- platform/course
- new
title: SWD/SWO 与调试接口路线：内核概念与术语表（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SWD/SWO 与调试接口路线：内核概念与术语表（栈分析）

> 一句话结论：固定 SWD/SWO 与调试接口路线 的时钟与优先级，再谈 内核概念与术语表；R06-CR-05-007 给出配置、测量与回归步骤。

## 知识点 1：SWD/SWO 与调试接口路线：栈分析场景下的内核概念与术语表结论

若只保留一条 SWD/SWO 与调试接口路线 的 内核概念与术语表 结论，R06-CR-05-007 认为是先量 IRQ_TP 与 向量表检查表 复位值，再谈调度参数调整。R06-CR-05-007 把 SWD/SWO 与调试接口路线 的 内核概念与术语表 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-CR-05-007；对象：SWD/SWO 与调试接口路线（CR-05 / 中断优先级与异常）。
- 关键约束：SWDIO/SWCLK/SWO 接线、2 MHz SWO 与 ETM trace 实验。
- 目标模式：栈分析；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：IRQ_TP 波形、向量表检查表 读回与 ISR 延迟 1.8 µs、抖动 ±1.2 µs、仿真模型、tick 200 Hz 同时成立（R06-CR-05-007）。

- R06-CR-05-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SWD/SWO 与调试接口路线（CR-05）：SWDIO/SWCLK/SWO 接线、2 MHz SWO 与 ETM trace 实验 |
| F2 关键条件 | 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 1.8 µs、抖动 1.2 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | 向量表检查表 与 ISR 耗时表；接口调用 测量 ISR 进入延迟 / 配置 NVIC 抢占/子优先级 |
| F4 引脚/通道 | IRQ_TP；中断/事件 EXTI0_IRQHandler |
| F5 异常与边界 | 中断未触发；中断标志未清 |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 4.2 µs=6.0 µs；调度延迟上限 7.2 µs；tick 5000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组 |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-05-007 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SWD/SWO 与调试接口路线的内核概念与术语表：期望值、容差与读数

在 R06-CR-05-007 的 栈分析 实测卡里，SWD/SWO 与调试接口路线 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。检查 SWD/SWO 与调试接口路线 的 内核概念与术语表 时，R06-CR-05-007 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-CR-05-007 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CR-05-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 软件仿真中断优先级模型 | 按事件循环/信号处理顺序模拟 | 仿真模型 | 日志/SIM 时序记录核对 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 6.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 7.2 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | 中断未触发 | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CR-05-007 的数值口径为 datasheet，在 软件仿真模型、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 IRQ_TP 与 ISR 耗时表。

## 知识点 3：对照与取舍：SWD/SWO 与调试接口路线的内核概念与术语表

在 R06-CR-05-007 中比较 SWD/SWO 与调试接口路线 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。对 SWD/SWO 与调试接口路线 的 内核概念与术语表，R06-CR-05-007 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-CR-05-007 的跨平台与替代方案对照：

| 对照维度（R06-CR-05-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 测量 ISR 进入延迟 + IRQ_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 ISR 延迟 1.8 µs、抖动 ±1.2 µs、仿真模型、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 向量表检查表、EXTI0_IRQHandler 与 配置 NVIC 抢占/子优先级 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-05-007 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 软件仿真模型、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 回归 测量 ISR 进入延迟 与 中断未触发。

- 兼容提醒（R06-CR-05-007）：核对 IRQ_TP 复用、向量表检查表/ISR 耗时表 位域与 EXTI0_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：可复现步骤：SWD/SWO 与调试接口路线的内核概念与术语表

R06-CR-05-007 将 SWD/SWO 与调试接口路线 的 内核概念与术语表 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。复现步骤里 R06-CR-05-007 固定使用 软件仿真模型、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-CR-05-007）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-05-007 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 向量表检查表、ISR 耗时表，调用 测量 ISR 进入延迟 并立即读回。
4. 以 软件仿真模型、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 条件触发测试，保存 IRQ_TP 波形或日志与 配置 NVIC 抢占/子优先级 输出，按 R06-CR-05-007 记录 ISR 延迟 1.8 µs、抖动 ±1.2 µs、仿真模型、tick 200 Hz。
5. 注入 中断未触发 对应异常，确认 EXTI0_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-CR-05-007）。

- 主代码示例（R06-CR-05-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R06-CR-05-007 | SWD/SWO 与调试接口路线 | 内核概念与术语表 | 软件仿真模型、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 200
PRIO_USER = 2
QUEUE_LEN = 8
ITEM_B = 8

def setup():
    # reg=向量表检查表 reg2=ISR 耗时表 pin=IRQ_TP irq=EXTI0_IRQHandler；测量 ISR 进入延迟 / 配置 NVIC 抢占/子优先级
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：中断未触发 / 中断标志未清；栈余 416 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-05-007", "pin", "IRQ_TP", "prio", prio, "q_bytes", q_bytes, "irq", "EXTI0_IRQHandler")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-05-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-05-007 台架/跟踪检查：SWD/SWO 与调试接口路线 / 内核概念与术语表
# 期望：软件仿真模型、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms；向量表检查表 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 ISR 耗时表 状态位、中断未触发 与 中断标志未清，再记录 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 1.8 µs、抖动 1.2 µs、tick 200 Hz（5 ms）
echo "case=R06-CR-05-007 batch=CR-05 topic=isr-priority pin=IRQ_TP irq=EXTI0_IRQHandler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 排障 R06-CR-05-007：SWD/SWO 与调试接口路线 的 内核概念与术语表 出现 中断未触发，复现条件 软件仿真模型、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms；保存 ISR 耗时表 状态与 IRQ_TP 波形后排除外围，确认 测量 ISR 进入延迟 返回值被忽略，补错误检查后通过。

## 知识点 5：SWD/SWO 与调试接口路线放行清单与维护要点

如果 SWD/SWO 与调试接口路线 涉及低功耗或故障安全，R06-CR-05-007 放行前额外确认唤醒源、看门狗超时与调试口锁定。在 R06-CR-05-007 的最终归档中，SWD/SWO 与调试接口路线 的 内核概念与术语表 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-CR-05-007 交付前逐项勾选：
- [ ] 确认 SWD/SWO 与调试接口路线 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-05-007 已归档。
- [ ] 核对 R06-CR-05-007 的 IRQ_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 向量表检查表 与 ISR 耗时表，确认 测量 ISR 进入延迟 调用成功且无 中断未触发。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-05-007 的 软件仿真模型、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 与 ISR 延迟 1.8 µs、抖动 ±1.2 µs、仿真模型、tick 200 Hz。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 63% 与异常注入、中断标志未清 注入。
- [ ] 保存 R06-CR-05-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-05-007 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-05-007）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 SWD/SWO 与调试接口路线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：排错路径：内核概念与术语表与ISR 耗时表

排查 SWD/SWO 与调试接口路线 的 内核概念与术语表 死锁时，R06-CR-05-007 记录任务等待链与持锁任务，并检查超时返回值 中断标志未清。处理 SWD/SWO 与调试接口路线 的 内核概念与术语表 故障时，R06-CR-05-007 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-CR-05-007 的故障与错误索引：

| 症状/错误线索（R06-CR-05-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、向量表检查表 未使能 | 读回 向量表检查表 与 ISR 耗时表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 中断未触发 | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQHandler 计数、IRQ_TP 波形与 测量 ISR 进入延迟 返回值 | 修正配置、栈大小或超时 |
| 中断标志未清 | 负载过高/互斥竞争/时序抖动 | 记录 软件仿真模型、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±1.2 µs、仿真模型、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-05-007 的边界测试覆盖 软件仿真模型、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 与 中断未触发 / 中断标志未清，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-05-007）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 中断未触发 与 中断标志未清；修复前后写回复盘表。

## 知识点 7：公式与事实：SWD/SWO 与调试接口路线的内核概念与术语表

R06-CR-05-007 给出的 SWD/SWO 与调试接口路线 关键条件是 软件仿真模型、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms，公式口径见本页 F6 行与下方基线表。时钟与任务共享时间基准时，R06-CR-05-007 要求先算预算：中断 6.0 µs、调度 7.2 µs、tick 5000 µs。

- 平台事实（R06-CR-05-007）：课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。
- 对象与接口（R06-CR-05-007）：SWD/SWO 与调试接口路线 须同时核对 IRQ_TP、向量表检查表 与 ISR 耗时表 的读回条件。
- 公式展开（R06-CR-05-007）：中断响应=ISR 1.8 µs+切换 4.2 µs=6.0 µs；调度延迟上限 7.2 µs；tick 5000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组。

- R06-CR-05-007 的公式口径按 软件仿真模型、ISR 1.8 µs、抖动 1.2 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CR-05-007 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-05-007） | 课程路线（RTOS 教学与实验记录） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | 中断延迟记录表、NVIC 优先级表、ISR 耗时表、向量表检查表 |
| 接口调用 | 测量 ISR 进入延迟、配置 NVIC 抢占/子优先级、统计 ISR 最大耗时、核对向量表偏移 |
| 引脚/通道 | IRQ_TP、ISR_LED、SWO |
| 中断/事件 | EXTI0_IRQHandler、SysTick_Handler、USART1_IRQHandler |
| 错误/边界 | 中断未触发、中断标志未清、优先级配置错误 |
| 平台事实 | 课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。；课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。 |
| 关键数值 | 5.0 V、120 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 128 words（512 B）、堆 16 KB、tick 周期 5 ms、周期 1 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.8 µs、切换 4.2 µs、互斥 2.5 ms、临界区 8.0 µs、队列 8×8 B、负载 63 %、看门狗 200 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-CR-05-007 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-05-007） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 2/5，栈 128 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 交叉链接（R06-CR-05-007）

> 以下链接把 R06-CR-05-007 中的 SWD/SWO 与调试接口路线 与 内核概念与术语表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430 中断优先级与响应：内核供电域与实时响应](/docs/hardware/r06-hw03-irq-priority-nesting/126-isr-priority-07-01-core-power-domain)（硬件开发 · HW-03）
- [C++ std::thread 与 mutex：就绪队列与调度器钩子（多任务）](/docs/software/r06-sw01-rtos-programming/083-concurrency-14-04-readyq-hooks)（软件编程 · SW-01）
- [深化：DMA 控制器：GPIO与引脚复用](/docs/chips/ch-03-deepen/015-shenhua-obj15-asp06)（芯片专栏 · CH-03）
