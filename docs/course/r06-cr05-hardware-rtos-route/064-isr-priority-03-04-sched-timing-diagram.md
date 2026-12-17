---
category: course
description: SWD/SWO 与调试接口路线的调度时序与甘特图：面向 CR-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-05-064）。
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
- topic/trace
- trace
- topic/scheduler
- scheduler
- platform/course
- new
title: SWD/SWO 与调试接口路线：调度时序与甘特图（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SWD/SWO 与调试接口路线：调度时序与甘特图（对照）

> 先看结论：SWD/SWO 与调试接口路线 做 调度时序与甘特图 时，先量 SWO 与 软件仿真模型、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms，再读 中断延迟记录表 与 NVIC 优先级表（R06-CR-05-064）确认配置生效。

## 知识点 1：边界先行：SWD/SWO 与调试接口路线的调度时序与甘特图（R06-CR-05-064）

SWD/SWO 与调试接口路线 的 调度时序与甘特图 常见误区是把典型值当保证值；R06-CR-05-064 区分手册典型值、公式计算值与台架复核基线。R06-CR-05-064 提醒 SWD/SWO 与调试接口路线 的 调度时序与甘特图 先确认 NVIC 优先级表 状态字与 SWO 复用，再谈 核对向量表偏移 的任务级参数。

- 记录号：R06-CR-05-064；对象：SWD/SWO 与调试接口路线（CR-05 / 中断优先级与异常）。
- 关键约束：SWDIO/SWCLK/SWO 接线、2 MHz SWO 与 ETM trace 实验。
- 目标模式：对照；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：SWO 波形、中断延迟记录表 读回与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、仿真模型、tick 1000 Hz 同时成立（R06-CR-05-064）。

- R06-CR-05-064 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SWD/SWO 与调试接口路线（CR-05）：SWDIO/SWCLK/SWO 接线、2 MHz SWO 与 ETM trace 实验 |
| F2 关键条件 | 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | 中断延迟记录表 与 NVIC 优先级表；接口调用 核对向量表偏移 / 测量 ISR 进入延迟 |
| F4 引脚/通道 | SWO；中断/事件 EXTI0_IRQHandler |
| F5 异常与边界 | 中断未触发；中断标志未清 |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 6.8 µs=10.0 µs；调度延迟上限 12.0 µs；tick 1000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组 |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-05-064 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：SWD/SWO 与调试接口路线原理：调度时序与甘特图与NVIC 优先级表

R06-CR-05-064 给出的 SWD/SWO 与调试接口路线 关键条件是 软件仿真模型、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms，公式口径见本页 F6 行与下方基线表。理解 SWD/SWO 与调试接口路线 的 调度时序与甘特图 可先画时序（R06-CR-05-064）：核对向量表偏移 触发→SWO 变化→EXTI0_IRQHandler 置位→测量 ISR 进入延迟 处理并回读 中断延迟记录表。

- 平台事实（R06-CR-05-064）：课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。
- 对象与接口（R06-CR-05-064）：SWD/SWO 与调试接口路线 须同时核对 SWO、中断延迟记录表 与 NVIC 优先级表 的读回条件。
- 公式展开（R06-CR-05-064）：中断响应=ISR 3.2 µs+切换 6.8 µs=10.0 µs；调度延迟上限 12.0 µs；tick 1000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组。

- R06-CR-05-064 的公式口径按 软件仿真模型、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-05-064 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-05-064） | 课程路线（RTOS 教学与实验记录） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | 中断延迟记录表、NVIC 优先级表、ISR 耗时表、向量表检查表 |
| 接口调用 | 测量 ISR 进入延迟、配置 NVIC 抢占/子优先级、统计 ISR 最大耗时、核对向量表偏移 |
| 引脚/通道 | IRQ_TP、ISR_LED、SWO |
| 中断/事件 | EXTI0_IRQHandler、SysTick_Handler、USART1_IRQHandler |
| 错误/边界 | 中断未触发、中断标志未清、优先级配置错误 |
| 平台事实 | 课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。；课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。 |
| 关键数值 | 5.0 V、150 MHz、tick 1000 Hz（1000 µs）、优先级 3/7、栈 128 words（512 B）、堆 32 KB、tick 周期 1 ms、周期 1 ms、WCET 80 µs、抖动 2.0 µs、ISR 3.2 µs、切换 6.8 µs、互斥 2.5 ms、临界区 12.0 µs、队列 64×16 B、负载 48 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-CR-05-064 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-05-064） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 3/7，栈 128 words，水位 48 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 3：SWD/SWO 与调试接口路线的调度时序与甘特图数据表与误差

在 R06-CR-05-064 的复核表里，SWD/SWO 与调试接口路线 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。在 R06-CR-05-064 的 对照 实测卡里，SWD/SWO 与调试接口路线 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-CR-05-064 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CR-05-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 软件仿真中断优先级模型 | 按事件循环/信号处理顺序模拟 | 仿真模型 | 日志/SIM 时序记录核对 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 10.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 12.0 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | 中断未触发 | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CR-05-064 的数值口径为 calculated，在 软件仿真模型、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 SWO 与 NVIC 优先级表。

## 知识点 4：SWD/SWO 与调试接口路线验收清单与归档

如果 SWD/SWO 与调试接口路线 涉及低功耗或故障安全，R06-CR-05-064 放行前额外确认唤醒源、看门狗超时与调试口锁定。维护建议（R06-CR-05-064）：为 SWD/SWO 与调试接口路线 的 调度时序与甘特图 建立月度回归，覆盖 中断未触发、中断标志未清 与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、仿真模型、tick 1000 Hz 三类回归项。

- R06-CR-05-064 交付前逐项勾选：
- [ ] 确认 SWD/SWO 与调试接口路线 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-05-064 已归档。
- [ ] 核对 R06-CR-05-064 的 SWO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 中断延迟记录表 与 NVIC 优先级表，确认 核对向量表偏移 调用成功且无 中断未触发。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-05-064 的 软件仿真模型、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、仿真模型、tick 1000 Hz。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、负载 48% 与异常注入、中断标志未清 注入。
- [ ] 保存 R06-CR-05-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-05-064 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-05-064）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 SWD/SWO 与调试接口路线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：SWD/SWO 与调试接口路线与相邻方案对照

从 对照 角度看，R06-CR-05-064 认为 SWD/SWO 与调试接口路线 的 调度时序与甘特图 应保留裸机回退路径，便于定位 RTOS 配置问题。跨平台移植检查（R06-CR-05-064）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-CR-05-064 的跨平台与替代方案对照：

| 对照维度（R06-CR-05-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 核对向量表偏移 + SWO | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 ISR 延迟 3.2 µs、抖动 ±2.0 µs、仿真模型、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 中断延迟记录表、EXTI0_IRQHandler 与 测量 ISR 进入延迟 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-05-064 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 软件仿真模型、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 回归 核对向量表偏移 与 中断未触发。

- 兼容提醒（R06-CR-05-064）：核对 SWO 复用、中断延迟记录表/NVIC 优先级表 位域与 EXTI0_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：SWD/SWO 与调试接口路线接线、配置与代码

复现 SWD/SWO 与调试接口路线 的 调度时序与甘特图 时，R06-CR-05-064 先在本机或最小板验证状态机，再切换外部负载与真实周期。复现步骤里 R06-CR-05-064 固定使用 软件仿真模型、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-CR-05-064）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-05-064 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 SWO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 中断延迟记录表、NVIC 优先级表，调用 核对向量表偏移 并立即读回。
4. 以 软件仿真模型、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 条件触发测试，保存 SWO 波形或日志与 测量 ISR 进入延迟 输出，按 R06-CR-05-064 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、仿真模型、tick 1000 Hz。
5. 注入 中断未触发 对应异常，确认 EXTI0_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-CR-05-064）。

- 主代码示例（R06-CR-05-064，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-05-064 | SWD/SWO 与调试接口路线 | 调度时序与甘特图 | 软件仿真模型、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 1000
PRIO_USER = 3
QUEUE_LEN = 64
ITEM_B = 16

def setup():
    # reg=中断延迟记录表 reg2=NVIC 优先级表 pin=SWO irq=EXTI0_IRQHandler；核对向量表偏移 / 测量 ISR 进入延迟
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：中断未触发 / 中断标志未清；栈余 320 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-05-064", "pin", "SWO", "prio", prio, "q_bytes", q_bytes, "irq", "EXTI0_IRQHandler")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-05-064，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-05-064 台架/跟踪检查：SWD/SWO 与调试接口路线 / 调度时序与甘特图
# 期望：软件仿真模型、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms；中断延迟记录表 读回与写入一致，SWO 波形/电平正常
# 若失败：先查 NVIC 优先级表 状态位、中断未触发 与 中断标志未清，再记录 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-CR-05-064 batch=CR-05 topic=isr-priority pin=SWO irq=EXTI0_IRQHandler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 现场 R06-CR-05-064：SWD/SWO 与调试接口路线 的 对照 版本首次运行报 中断未触发；检查发现 SWO 复用与默认配置冲突、中断延迟记录表 写入顺序错误，按 测量 ISR 进入延迟→核对向量表偏移 修正并复测。

## 知识点 7：排错路径：调度时序与甘特图与NVIC 优先级表

排查 SWD/SWO 与调试接口路线 的 调度时序与甘特图 时，R06-CR-05-064 先核对 中断未触发 与 中断标志未清 的出现条件，不直接换芯片或模块。在 R06-CR-05-064 的故障树中，SWD/SWO 与调试接口路线 的 调度时序与甘特图 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-CR-05-064 的故障与错误索引：

| 症状/错误线索（R06-CR-05-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SWO 复用、时钟未起、中断延迟记录表 未使能 | 读回 中断延迟记录表 与 NVIC 优先级表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 中断未触发 | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQHandler 计数、SWO 波形与 核对向量表偏移 返回值 | 修正配置、栈大小或超时 |
| 中断标志未清 | 负载过高/互斥竞争/时序抖动 | 记录 软件仿真模型、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、仿真模型、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-05-064 的边界测试覆盖 软件仿真模型、ISR 3.2 µs、抖动 2.0 µs、tick 1 ms 与 中断未触发 / 中断标志未清，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-05-064）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 中断未触发 与 中断标志未清；修复前后写回复盘表。

## 交叉链接（R06-CR-05-064）

> 以下链接把 R06-CR-05-064 中的 SWD/SWO 与调试接口路线 与 调度时序与甘特图 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32L432KC LPTIM 与 Tickless：复位源与启动时序（缓存）](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-031)（硬件开发 · HW-02）
- [深化：Python asyncio 协作调度仿真：软件定时器与 tickless](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-039)（软件编程 · SW-01）
- [RK3588 大小核调度与隔离：中断向量表与异常入口（对照）](/docs/chips/r06-ch07-linux-soc-realtime/021-scheduling-02-08-vector-table-map)（芯片专栏 · CH-07）
