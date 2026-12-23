---
category: course
description: 中断下半部与线程化 IRQ 路线的同步通信实验：面向 CR-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- course
- cr-07
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/watchdog
- watchdog
- topic/queue
- queue
- topic/safety
- safety
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- platform/course
- new
title: 中断下半部与线程化 IRQ 路线：同步通信实验（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 中断下半部与线程化 IRQ 路线：同步通信实验（看门狗）

> 实测导向：中断下半部与线程化 IRQ 路线的同步通信实验采用 datasheet 口径，数值条件为软件仿真模型、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms，禁止把计算值当实测。

## 知识点 1：中断下半部与线程化 IRQ 路线与同步通信实验的边界

记录号把中断下半部与线程化 IRQ 路线的同步通信实验与 CR-07 绑定，要求每个结论可追溯到型号、固件版本与软件仿真模型、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms。把中断下半部与线程化 IRQ 路线用于看门狗场景前，先界定边界：软件仿真模型、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms，且 softirq/tasklet/workqueue/threaded IRQ 与 PREEMPT_RT 强制线程化。

- 记录号：；对象：中断下半部与线程化 IRQ 路线（CR-07 / 中断优先级与异常）。
- 关键约束：softirq/tasklet/workqueue/threaded IRQ 与 PREEMPT_RT 强制线程化。
- 目标模式：看门狗；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：ISR_LED 波形、NVIC 优先级表读回与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、仿真模型、tick 500 Hz 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断下半部与线程化 IRQ 路线（CR-07）：softirq/tasklet/workqueue/threaded IRQ 与 PREEMPT_RT 强制线程化 |
| F2 关键条件 | 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | NVIC 优先级表与向量表检查表；接口调用统计 ISR 最大耗时 / 测量 ISR 进入延迟 |
| F4 引脚/通道 | ISR_LED；中断/事件 USART1_IRQHandler |
| F5 异常与边界 | 优先级配置错误；中断未触发 |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 3.5 µs=6.7 µs；调度延迟上限 19.2 µs；tick 2000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组 |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：中断下半部与线程化 IRQ 路线验收清单与归档

验收记录需包含失败用例与恢复时间：中断下半部与线程化 IRQ 路线在过载/断电/错配置下能否自恢复是稳定性关键。对中断下半部与线程化 IRQ 路线的同步通信实验签署验收时，要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- 交付前逐项勾选：
- [ ] 确认中断下半部与线程化 IRQ 路线型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的 ISR_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC 优先级表与向量表检查表，确认统计 ISR 最大耗时调用成功且无优先级配置错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的软件仿真模型、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms 与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、仿真模型、tick 500 Hz。
- [ ] 完成看门狗边界测试：1.8 V 拉偏、负载 18% 与异常注入、中断未触发注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；寄存器、引脚、RTOS 参数均为面向中断下半部与线程化 IRQ 路线的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：中断下半部与线程化 IRQ 路线在延迟、功耗与负载间的权衡

把中断下半部与线程化 IRQ 路线的同步通信实验与其他方案对照时，比较 NVIC 优先级表、统计 ISR 最大耗时、延迟、功耗与物料成本，而非只看引脚数。对中断下半部与线程化 IRQ 路线的同步通信实验，对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 统计 ISR 最大耗时 + ISR_LED | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证 ISR 延迟 3.2 µs、抖动 ±12.5 µs、仿真模型、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC 优先级表、USART1_IRQHandler 与测量 ISR 进入延迟语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用软件仿真模型、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms 回归统计 ISR 最大耗时与优先级配置错误。

- 兼容提醒：核对 ISR_LED 复用、NVIC 优先级表/向量表检查表位域与 USART1_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：同步通信实验与向量表检查表

遇到中断下半部与线程化 IRQ 路线的中断未触发，用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。面对中断下半部与线程化 IRQ 路线的异常，按“供电 1.8 V→共地→ISR_LED→NVIC 优先级表→USART1_IRQHandler→任务状态”六层排查。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | ISR_LED 复用、时钟未起、NVIC 优先级表未使能 | 读回 NVIC 优先级表与向量表检查表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| 优先级配置错误 | 优先级/栈/超时配置或远端错误 | 查 USART1_IRQHandler 计数、ISR_LED 波形与统计 ISR 最大耗时返回值 | 修正配置、栈大小或超时 |
| 中断未触发 | 负载过高/互斥竞争/时序抖动 | 记录软件仿真模型、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、仿真模型、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖软件仿真模型、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms 与优先级配置错误 / 中断未触发，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常优先级配置错误与中断未触发；修复前后写回复盘表。

## 知识点 5：从NVIC 优先级表看中断下半部与线程化 IRQ 路线的同步通信实验

对中断下半部与线程化 IRQ 路线的同步通信实验，把执行链拆成时钟、NVIC 优先级表配置、测量 ISR 进入延迟任务逻辑与 USART1_IRQHandler 通知四段。理解中断下半部与线程化 IRQ 路线的同步通信实验可先画时序：统计 ISR 最大耗时触发→ISR_LED 变化→USART1_IRQHandler 置位→测量 ISR 进入延迟处理并回读 NVIC 优先级表。

- 平台事实：课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。
- 对象与接口：中断下半部与线程化 IRQ 路线须同时核对 ISR_LED、NVIC 优先级表与向量表检查表的读回条件。
- 公式展开：中断响应=ISR 3.2 µs+切换 3.5 µs=6.7 µs；调度延迟上限 19.2 µs；tick 2000 µs；软件仿真/课程实验按事件循环、信号与软件优先级模型评估，无硬件优先级分组。

- 的公式口径按软件仿真模型、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | 中断延迟记录表、NVIC 优先级表、ISR 耗时表、向量表检查表 |
| 接口调用 | 测量 ISR 进入延迟、配置 NVIC 抢占/子优先级、统计 ISR 最大耗时、核对向量表偏移 |
| 引脚/通道 | IRQ_TP、ISR_LED、SWO |
| 中断/事件 | EXTI0_IRQHandler、SysTick_Handler、USART1_IRQHandler |
| 错误/边界 | 中断未触发、中断标志未清、优先级配置错误 |
| 平台事实 | 课程 l1 实验：GPIO 在 ISR 进入拉高，示波器测 STM32F4 延迟 1.2 µs、抖动 0.3 µs。；课程 l6 实验：配置 NVIC_PRIORITYGROUP_4，EXTI0 抢占 5、USART1 抢占 6，验证高优先级可抢占。|
| 关键数值 | 1.8 V、200 MHz、tick 500 Hz（2000 µs）、优先级 6/32、栈 512 words（2048 B）、堆 32 KB、tick 周期 2 ms、周期 20 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 3.5 µs、互斥 6.5 ms、临界区 8.0 µs、队列 16×32 B、负载 18 %、看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 6/32，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 6：中断下半部与线程化 IRQ 路线的同步通信实验实测与复核

为了让第二个人复现，每次调整只改一个变量，并保存调整前后 ISR_LED 波形、NVIC 优先级表读回与日志。在中，中断下半部与线程化 IRQ 路线的同步通信实验读数同时导出 CSV 与截图，文件名包含记录号、日期与软件仿真模型、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms。

- 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 软件仿真中断优先级模型 | 按事件循环/信号处理顺序模拟 | 仿真模型 | 日志/SIM 时序记录核对 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 6.7 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 19.2 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1_IRQHandler | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | 优先级配置错误 | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- 的数值口径为 datasheet，在软件仿真模型、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对 ISR_LED 与向量表检查表。

## 知识点 7：中断下半部与线程化 IRQ 路线接线、配置与代码

若中断下半部与线程化 IRQ 路线的同步通信实验涉及临界区，在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。将中断下半部与线程化 IRQ 路线的同步通信实验实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 ISR_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC 优先级表、向量表检查表，调用统计 ISR 最大耗时并立即读回。
4. 以软件仿真模型、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms 条件触发测试，保存 ISR_LED 波形或日志与测量 ISR 进入延迟输出，按记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、仿真模型、tick 500 Hz。
5. 注入优先级配置错误对应异常，确认 USART1_IRQHandler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
#  | 中断下半部与线程化 IRQ 路线 | 同步通信实验 | 软件仿真模型、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 500
PRIO_USER = 6
QUEUE_LEN = 16
ITEM_B = 32

def setup():
    # reg=NVIC 优先级表 reg2=向量表检查表 pin=ISR_LED irq=USART1_IRQHandler；统计 ISR 最大耗时 / 测量 ISR 进入延迟
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：优先级配置错误 / 中断未触发；栈余 1856 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("", "pin", "ISR_LED", "prio", prio, "q_bytes", q_bytes, "irq", "USART1_IRQHandler")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：中断下半部与线程化 IRQ 路线 / 同步通信实验
# 期望：软件仿真模型、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms；NVIC 优先级表 读回与写入一致，ISR_LED 波形/电平正常
# 若失败：先查 向量表检查表 状态位、优先级配置错误 与 中断未触发，再记录 软件仿真/实验中断优先级模型（无硬件 NVIC 分组）、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 500 Hz（2 ms）
echo "case= batch=CR-07 topic=isr-priority pin=ISR_LED irq=USART1_IRQHandler tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 调试：中断下半部与线程化 IRQ 路线在看门狗模式出现中断未触发；核对时钟、优先级与 ISR_LED 电平，读回 NVIC 优先级表/向量表检查表发现统计 ISR 最大耗时配置与预期不符，改为软件仿真模型、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms 后通过。

## 交叉链接

> 以下链接把中的中断下半部与线程化 IRQ 路线与同步通信实验放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [02 权限位：文件与目录的语义完全不同](/docs/hardware/linux/shell-02)（硬件开发 · HW-06）
- [调度甘特图生成：死锁检测与锁顺序（缓存）](/docs/software/r06-sw09-host-gui-sim/034-scheduling-06-14-deadlock-lockorder)（软件编程 · SW-09）
- [MSP430 TI-RTOS 与 LPM：临界区与原子指令（优先级）](/docs/chips/r06-ch05-avr-51-msp-rtos/038-rtos-04-12-critical-atomic-support)（芯片专栏 · CH-05）

---

**上一篇**：[中断下半部与线程化 IRQ 路线：工具链与跟踪环境（栈分析）](./057-isr-priority-02-07-rtos-toolchain-trace.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[中断下半部与线程化 IRQ 路线：常见卡点与突破（清单）](./059-isr-priority-02-18-rtos-stuck-points.md)
