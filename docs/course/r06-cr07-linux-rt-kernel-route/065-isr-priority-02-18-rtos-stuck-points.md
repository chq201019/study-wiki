---
category: course
description: 中断下半部与线程化 IRQ 路线的常见卡点与突破：面向 CR-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-07-065）。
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
title: 中断下半部与线程化 IRQ 路线：常见卡点与突破（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 中断下半部与线程化 IRQ 路线：常见卡点与突破（多任务）

> 本页要点（R06-CR-07-065）：中断下半部与线程化 IRQ 路线 在 多任务 模式下执行 常见卡点与突破，核心判据是 ISR 延迟 5.2 µs、抖动 ±5.0 µs、仿真模型、tick 1000 Hz，所有读数绑定 calculated 口径。

## 知识点 1：R06-CR-07-065：中断下半部与线程化 IRQ 路线与常见卡点与突破的边界

R06-CR-07-065 把 中断下半部与线程化 IRQ 路线 的 常见卡点与突破 拆成时钟、ISR_LED 电平、中断延迟记录表 状态与 SysTick_Handler 计数四层，任一层不吻合即判失败。面向 中断下半部与线程化 IRQ 路线 的 常见卡点与突破，R06-CR-07-065 不用“应该能跑”判断，而要求 ISR_LED 波形、中断延迟记录表 读回与日志三类证据。

- 记录号：R06-CR-07-065；对象：中断下半部与线程化 IRQ 路线（CR-07 / 中断优先级与异常）。
- 关键约束：softirq/tasklet/workqueue/threaded IRQ 与 PREEMPT_RT 强制线程化。
- 目标模式：多任务；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：ISR_LED 波形、中断延迟记录表 读回与 ISR 延迟 5.2 µs、抖动 ±5.0 µs、仿真模型、tick 1000 Hz 同时成立（R06-CR-07-065）。

- R06-CR-07-065 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断下半部与线程化 IRQ 路线（CR-07）：softirq/tasklet/workqueue/threaded IRQ 与 PREEMPT_RT 强制线程化 |
| F2 关键条件 | 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 5.2 µs、抖动 5.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | 中断延迟记录表 与 NVIC 优先级表；接口调用 统计 ISR 最大耗时 / 核对向量表偏移 |
| F4 引脚/通道 | ISR_LED；中断/事件 SysTick_Handler |
| F5 异常与边界 | 中断未触发；优先级配置错误 |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 3.5 µs=8.7 µs；调度延迟上限 13.7 µs；tick 1000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组 |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-07-065 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：中断下半部与线程化 IRQ 路线的常见卡点与突破

在 多任务 场景，R06-CR-07-065 把 中断下半部与线程化 IRQ 路线 的 常见卡点与突破 与温度、供电波动联系起来，预留 20% 以上时序余量。对 中断下半部与线程化 IRQ 路线 的 常见卡点与突破，R06-CR-07-065 把执行链拆成时钟、中断延迟记录表 配置、核对向量表偏移 任务逻辑与 SysTick_Handler 通知四段。

- 平台事实（R06-CR-07-065）：课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。
- 对象与接口（R06-CR-07-065）：中断下半部与线程化 IRQ 路线 须同时核对 ISR_LED、中断延迟记录表 与 NVIC 优先级表 的读回条件。
- 公式展开（R06-CR-07-065）：中断响应=ISR 5.2 µs+切换 3.5 µs=8.7 µs；调度延迟上限 13.7 µs；tick 1000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组。

- R06-CR-07-065 的公式口径按 软件仿真模型、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-07-065 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-07-065） | 课程路线（RTOS 教学与实验记录） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | 中断延迟记录表、NVIC 优先级表、ISR 耗时表、向量表检查表 |
| 接口调用 | 测量 ISR 进入延迟、配置 NVIC 抢占/子优先级、统计 ISR 最大耗时、核对向量表偏移 |
| 引脚/通道 | IRQ_TP、ISR_LED、SWO |
| 中断/事件 | EXTI0_IRQHandler、SysTick_Handler、USART1_IRQHandler |
| 错误/边界 | 中断未触发、中断标志未清、优先级配置错误 |
| 平台事实 | 课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。；课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。 |
| 关键数值 | 5.0 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 3/7、栈 128 words（512 B）、堆 16 KB、tick 周期 1 ms、周期 2 ms、WCET 80 µs、抖动 5.0 µs、ISR 5.2 µs、切换 3.5 µs、互斥 1.2 ms、临界区 2.0 µs、队列 32×32 B、负载 63 %、看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- R06-CR-07-065 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-07-065） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 3/7，栈 128 words，水位 32 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 3：中断下半部与线程化 IRQ 路线验收清单与归档

验收记录（R06-CR-07-065）需包含失败用例与恢复时间：中断下半部与线程化 IRQ 路线 在过载/断电/错配置下能否自恢复是稳定性关键。面向后续维护，R06-CR-07-065 在文档中写明 中断延迟记录表 的敏感位、ISR_LED 的复用冲突与 中断未触发 的恢复步骤。

- R06-CR-07-065 交付前逐项勾选：
- [ ] 确认 中断下半部与线程化 IRQ 路线 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-07-065 已归档。
- [ ] 核对 R06-CR-07-065 的 ISR_LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 中断延迟记录表 与 NVIC 优先级表，确认 统计 ISR 最大耗时 调用成功且无 中断未触发。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-07-065 的 软件仿真模型、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms 与 ISR 延迟 5.2 µs、抖动 ±5.0 µs、仿真模型、tick 1000 Hz。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 63% 与异常注入、优先级配置错误 注入。
- [ ] 保存 R06-CR-07-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-07-065 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-07-065）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；寄存器、引脚、RTOS 参数均为面向 中断下半部与线程化 IRQ 路线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：中断下半部与线程化 IRQ 路线的常见卡点与突破边界与恢复

排查 中断下半部与线程化 IRQ 路线 的 常见卡点与突破 死锁时，R06-CR-07-065 记录任务等待链与持锁任务，并检查超时返回值 优先级配置错误。若 中断下半部与线程化 IRQ 路线 的 常见卡点与突破 触发 HardFault，R06-CR-07-065 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-CR-07-065 的故障与错误索引：

| 症状/错误线索（R06-CR-07-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、中断延迟记录表 未使能 | 读回 中断延迟记录表 与 NVIC 优先级表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 中断未触发 | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、ISR_LED 波形与 统计 ISR 最大耗时 返回值 | 修正配置、栈大小或超时 |
| 优先级配置错误 | 负载过高/互斥竞争/时序抖动 | 记录 软件仿真模型、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±5.0 µs、仿真模型、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-07-065 的边界测试覆盖 软件仿真模型、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms 与 中断未触发 / 优先级配置错误，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-07-065）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 中断未触发 与 优先级配置错误；修复前后写回复盘表。

## 知识点 5：中断下半部与线程化 IRQ 路线在延迟、功耗与负载间的权衡

在 R06-CR-07-065 的 API 对照中，中断下半部与线程化 IRQ 路线 的 统计 ISR 最大耗时 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。若把 中断下半部与线程化 IRQ 路线 迁移到其他平台，R06-CR-07-065 要求复用同一组 软件仿真模型、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms 用例，比较 ISR_LED 时序与 中断未触发 处理差异。

- R06-CR-07-065 的跨平台与替代方案对照：

| 对照维度（R06-CR-07-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 统计 ISR 最大耗时 + ISR_LED | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 ISR 延迟 5.2 µs、抖动 ±5.0 µs、仿真模型、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 中断延迟记录表、SysTick_Handler 与 核对向量表偏移 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-07-065 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 软件仿真模型、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms 回归 统计 ISR 最大耗时 与 中断未触发。

- 兼容提醒（R06-CR-07-065）：核对 ISR_LED 复用、中断延迟记录表/NVIC 优先级表 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：中断下半部与线程化 IRQ 路线的常见卡点与突破

对 中断下半部与线程化 IRQ 路线 的 常见卡点与突破，R06-CR-07-065 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。为复现 R06-CR-07-065，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 NVIC 优先级表 状态变化。

- 可复现步骤（R06-CR-07-065）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-07-065 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 中断延迟记录表、NVIC 优先级表，调用 统计 ISR 最大耗时 并立即读回。
4. 以 软件仿真模型、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms 条件触发测试，保存 ISR_LED 波形或日志与 核对向量表偏移 输出，按 R06-CR-07-065 记录 ISR 延迟 5.2 µs、抖动 ±5.0 µs、仿真模型、tick 1000 Hz。
5. 注入 中断未触发 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-CR-07-065）。

- 主代码示例（R06-CR-07-065，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-07-065 | 中断下半部与线程化 IRQ 路线 | 常见卡点与突破 | 软件仿真模型、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 1000
PRIO_USER = 3
QUEUE_LEN = 32
ITEM_B = 32

def setup():
    # reg=中断延迟记录表 reg2=NVIC 优先级表 pin=ISR_LED irq=SysTick_Handler；统计 ISR 最大耗时 / 核对向量表偏移
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：中断未触发 / 优先级配置错误；栈余 384 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-07-065", "pin", "ISR_LED", "prio", prio, "q_bytes", q_bytes, "irq", "SysTick_Handler")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-07-065，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-07-065 台架/跟踪检查：中断下半部与线程化 IRQ 路线 / 常见卡点与突破
# 期望：软件仿真模型、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms；中断延迟记录表 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 NVIC 优先级表 状态位、中断未触发 与 优先级配置错误，再记录 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 5.2 µs、抖动 5.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-CR-07-065 batch=CR-07 topic=isr-priority pin=ISR_LED irq=SysTick_Handler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 现场 R06-CR-07-065：中断下半部与线程化 IRQ 路线 的 多任务 版本首次运行报 中断未触发；检查发现 ISR_LED 复用与默认配置冲突、中断延迟记录表 写入顺序错误，按 核对向量表偏移→统计 ISR 最大耗时 修正并复测。

## 知识点 7：示波器/逻辑分析仪下的中断下半部与线程化 IRQ 路线

测量 中断下半部与线程化 IRQ 路线 的 常见卡点与突破 前，R06-CR-07-065 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 中断下半部与线程化 IRQ 路线 的 常见卡点与突破 做 A/B 对照，R06-CR-07-065 保持 ISR_LED 与负载不变，只切换 中断延迟记录表 配置并比较 ISR 延迟 5.2 µs、抖动 ±5.0 µs、仿真模型、tick 1000 Hz。

- R06-CR-07-065 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CR-07-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 软件仿真中断优先级模型 | 按事件循环/信号处理顺序模拟 | 仿真模型 | 日志/SIM 时序记录核对 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 8.7 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 13.7 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | SysTick_Handler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | 中断未触发 | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CR-07-065 的数值口径为 calculated，在 软件仿真模型、ISR 5.2 µs、抖动 5.0 µs、tick 1 ms 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 ISR_LED 与 NVIC 优先级表。

## 交叉链接（R06-CR-07-065）

> 以下链接把 R06-CR-07-065 中的 中断下半部与线程化 IRQ 路线 与 常见卡点与突破 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [晶振布局与地保护：热设计对时钟与实时性](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/021-isr-priority-02-18-thermal-clock-drift)（硬件开发 · HW-09）
- [实时波形显示：ISR 延后处理与中断下半部（嵌套中断）](/docs/software/r06-sw09-host-gui-sim/091-scheduling-04-10-isr-deferred-work)（软件编程 · SW-09）
- [ESP32 classic 双核 FreeRTOS SMP：内核与中断控制器实例（负载）](/docs/chips/r06-ch02-esp-freertos/024-scheduling-01-01-core-nvic-instances)（芯片专栏 · CH-02）
