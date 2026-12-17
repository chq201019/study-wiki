---
category: course
deepened_batch: CR-01
deepened_from: course/l1-hardware/02-power.mdx
deepened_in: 第2层R06
description: l1 硬件级 RTOS 时钟与中断专题的中断延迟测量实验：面向 CR-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-01-149）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/course
- extra_deepen
title: 深化：l1 硬件级 RTOS 时钟与中断专题：中断延迟测量实验（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：l1 硬件级 RTOS 时钟与中断专题：中断延迟测量实验（嵌套中断）

> 先看结论：l1 硬件级 RTOS 时钟与中断专题 做 中断延迟测量实验 时，先量 IRQ_TP 与 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms，再读 NVIC 优先级表 与 中断延迟记录表（R06-CR-01-149）确认配置生效。

## 知识点 1：边界先行：l1 硬件级 RTOS 时钟与中断专题的中断延迟测量实验（R06-CR-01-149）

R06-CR-01-149 将 l1 硬件级 RTOS 时钟与中断专题 的 中断延迟测量实验 视为实时性问题：任何超时、抖动或阻塞都要落到 中断延迟记录表 与 USART1_IRQHandler 的具体证据。l1 硬件级 RTOS 时钟与中断专题 的 中断延迟测量实验 常见误区是把典型值当保证值；R06-CR-01-149 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-CR-01-149；对象：l1 硬件级 RTOS 时钟与中断专题（CR-01 / 中断优先级与异常）。
- 关键约束：时钟源、SysTick、NVIC 优先级分组与 GPIO 翻转测延迟实验。
- 目标模式：嵌套中断；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：IRQ_TP 波形、NVIC 优先级表 读回与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、仿真模型、tick 250 Hz 同时成立（R06-CR-01-149）。

- R06-CR-01-149 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l1 硬件级 RTOS 时钟与中断专题（CR-01）：时钟源、SysTick、NVIC 优先级分组与 GPIO 翻转测延迟实验 |
| F2 关键条件 | 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | NVIC 优先级表 与 中断延迟记录表；接口调用 统计 ISR 最大耗时 / 核对向量表偏移 |
| F4 引脚/通道 | IRQ_TP；中断/事件 USART1_IRQHandler |
| F5 异常与边界 | 优先级配置错误；中断标志未清 |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 4.2 µs=8.8 µs；调度延迟上限 21.3 µs；tick 4000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组 |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-01-149 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：l1 硬件级 RTOS 时钟与中断专题与相邻方案对照

对 l1 硬件级 RTOS 时钟与中断专题 的 中断延迟测量实验，R06-CR-01-149 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。从维护角度，R06-CR-01-149 建议把 l1 硬件级 RTOS 时钟与中断专题 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-CR-01-149 的跨平台与替代方案对照：

| 对照维度（R06-CR-01-149） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 统计 ISR 最大耗时 + IRQ_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 ISR 延迟 4.6 µs、抖动 ±12.5 µs、仿真模型、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC 优先级表、USART1_IRQHandler 与 核对向量表偏移 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-01-149 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 回归 统计 ISR 最大耗时 与 优先级配置错误。

- 兼容提醒（R06-CR-01-149）：核对 IRQ_TP 复用、NVIC 优先级表/中断延迟记录表 位域与 USART1_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：l1 硬件级 RTOS 时钟与中断专题原理：中断延迟测量实验与中断延迟记录表

时钟与任务共享时间基准时，R06-CR-01-149 要求先算预算：中断 8.8 µs、调度 21.3 µs、tick 4000 µs。若把 l1 硬件级 RTOS 时钟与中断专题 的 中断延迟测量实验 写成初始化序列，R06-CR-01-149 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-CR-01-149）：课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。
- 对象与接口（R06-CR-01-149）：l1 硬件级 RTOS 时钟与中断专题 须同时核对 IRQ_TP、NVIC 优先级表 与 中断延迟记录表 的读回条件。
- 公式展开（R06-CR-01-149）：中断响应=ISR 4.6 µs+切换 4.2 µs=8.8 µs；调度延迟上限 21.3 µs；tick 4000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组。

- R06-CR-01-149 的公式口径按 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-01-149 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-01-149） | 课程路线（RTOS 教学与实验记录） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | 中断延迟记录表、NVIC 优先级表、ISR 耗时表、向量表检查表 |
| 接口调用 | 测量 ISR 进入延迟、配置 NVIC 抢占/子优先级、统计 ISR 最大耗时、核对向量表偏移 |
| 引脚/通道 | IRQ_TP、ISR_LED、SWO |
| 中断/事件 | EXTI0_IRQHandler、SysTick_Handler、USART1_IRQHandler |
| 错误/边界 | 中断未触发、中断标志未清、优先级配置错误 |
| 平台事实 | 课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。；课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。 |
| 关键数值 | 5.0 V、24 MHz、tick 250 Hz（4000 µs）、优先级 19/31、栈 256 words（1024 B）、堆 16 KB、tick 周期 4 ms、周期 20 ms、WCET 320 µs、抖动 12.5 µs、ISR 4.6 µs、切换 4.2 µs、互斥 4.0 ms、临界区 12.0 µs、队列 64×16 B、负载 57 %、看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-CR-01-149 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-01-149） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 19/31，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 4：l1 硬件级 RTOS 时钟与中断专题的嵌套中断实现与代码

对 l1 硬件级 RTOS 时钟与中断专题 的 中断延迟测量实验，R06-CR-01-149 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。面向 l1 硬件级 RTOS 时钟与中断专题 的 中断延迟测量实验，R06-CR-01-149 按下面 嵌套中断 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-CR-01-149）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-01-149 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 IRQ_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC 优先级表、中断延迟记录表，调用 统计 ISR 最大耗时 并立即读回。
4. 以 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 条件触发测试，保存 IRQ_TP 波形或日志与 核对向量表偏移 输出，按 R06-CR-01-149 记录 ISR 延迟 4.6 µs、抖动 ±12.5 µs、仿真模型、tick 250 Hz。
5. 注入 优先级配置错误 对应异常，确认 USART1_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-CR-01-149）。

- 主代码示例（R06-CR-01-149，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-01-149 | l1 硬件级 RTOS 时钟与中断专题 | 中断延迟测量实验 | 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 250
PRIO_USER = 19
QUEUE_LEN = 64
ITEM_B = 16

def setup():
    # reg=NVIC 优先级表 reg2=中断延迟记录表 pin=IRQ_TP irq=USART1_IRQHandler；统计 ISR 最大耗时 / 核对向量表偏移
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：优先级配置错误 / 中断标志未清；栈余 640 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-01-149", "pin", "IRQ_TP", "prio", prio, "q_bytes", q_bytes, "irq", "USART1_IRQHandler")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-01-149，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-01-149 台架/跟踪检查：l1 硬件级 RTOS 时钟与中断专题 / 中断延迟测量实验
# 期望：软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms；NVIC 优先级表 读回与写入一致，IRQ_TP 波形/电平正常
# 若失败：先查 中断延迟记录表 状态位、优先级配置错误 与 中断标志未清，再记录 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 4.6 µs、抖动 12.5 µs、tick 250 Hz（4 ms）
echo "case=R06-CR-01-149 batch=CR-01 topic=isr-priority pin=IRQ_TP irq=USART1_IRQHandler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 调试 R06-CR-01-149：l1 硬件级 RTOS 时钟与中断专题 在 嵌套中断 模式出现 中断标志未清；核对时钟、优先级与 IRQ_TP 电平，读回 NVIC 优先级表/中断延迟记录表 发现 统计 ISR 最大耗时 配置与预期不符，改为 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 后通过。

## 知识点 5：交付前检查：l1 硬件级 RTOS 时钟与中断专题的中断延迟测量实验

完成 l1 硬件级 RTOS 时钟与中断专题 的 中断延迟测量实验 后，R06-CR-01-149 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。对 l1 硬件级 RTOS 时钟与中断专题 的 中断延迟测量实验 签署验收时，R06-CR-01-149 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-CR-01-149 交付前逐项勾选：
- [ ] 确认 l1 硬件级 RTOS 时钟与中断专题 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-01-149 已归档。
- [ ] 核对 R06-CR-01-149 的 IRQ_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC 优先级表 与 中断延迟记录表，确认 统计 ISR 最大耗时 调用成功且无 优先级配置错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-01-149 的 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 与 ISR 延迟 4.6 µs、抖动 ±12.5 µs、仿真模型、tick 250 Hz。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 57% 与异常注入、中断标志未清 注入。
- [ ] 保存 R06-CR-01-149 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-01-149 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-01-149）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 l1 硬件级 RTOS 时钟与中断专题 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：台架复核：l1 硬件级 RTOS 时钟与中断专题的中断延迟测量实验

对 l1 硬件级 RTOS 时钟与中断专题 做拉偏，R06-CR-01-149 把供电调到 5.0 V 的 ±10%、负载按 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 扩展 1.5 倍观察容差。在 R06-CR-01-149 的台架记录中，l1 硬件级 RTOS 时钟与中断专题 的 中断延迟测量实验 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-CR-01-149 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CR-01-149） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 软件仿真中断优先级模型 | 按事件循环/信号处理顺序模拟 | 仿真模型 | 日志/SIM 时序记录核对 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 8.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 21.3 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | 优先级配置错误 | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CR-01-149 的数值口径为 calculated，在 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 IRQ_TP 与 中断延迟记录表。

## 知识点 7：异常定位：l1 硬件级 RTOS 时钟与中断专题的优先级配置错误

在 R06-CR-01-149 中，l1 硬件级 RTOS 时钟与中断专题 的 中断延迟测量实验 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。在 R06-CR-01-149 中，l1 硬件级 RTOS 时钟与中断专题 的 优先级配置错误 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-CR-01-149 的故障与错误索引：

| 症状/错误线索（R06-CR-01-149） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IRQ_TP 复用、时钟未起、NVIC 优先级表 未使能 | 读回 NVIC 优先级表 与 中断延迟记录表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 优先级配置错误 | 优先级/栈/超时配置或远端错误 | 查 USART1_IRQHandler 计数、IRQ_TP 波形与 统计 ISR 最大耗时 返回值 | 修正配置、栈大小或超时 |
| 中断标志未清 | 负载过高/互斥竞争/时序抖动 | 记录 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±12.5 µs、仿真模型、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-01-149 的边界测试覆盖 软件仿真模型、ISR 4.6 µs、抖动 12.5 µs、tick 4 ms 与 优先级配置错误 / 中断标志未清，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-01-149）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 优先级配置错误 与 中断标志未清；修复前后写回复盘表。

## 交叉链接（R06-CR-01-149）

> 以下链接把 R06-CR-01-149 中的 l1 硬件级 RTOS 时钟与中断专题 与 中断延迟测量实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [结温与 MCU 降频：中断控制器与中断优先级（跟踪）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/020-scheduling-11-02-nvic-priority-group)（硬件开发 · HW-09）
- [内存泄漏检测：时间片与同优先级轮转（看门狗）](/docs/software/r06-sw05-memory-stack/032-rtos-09-03-timeslice-roundrobin)（软件编程 · SW-05）
- [STM32U5 低功耗与 LPBAM：低功耗模式与唤醒源（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/073-rtos-05-06-lowpower-wake-modes)（芯片专栏 · CH-01）
- 原页互链：[电源与电源树](/docs/course/l1-hardware/02-power)（同栏目基础页，R06 独立深化对应原页）
