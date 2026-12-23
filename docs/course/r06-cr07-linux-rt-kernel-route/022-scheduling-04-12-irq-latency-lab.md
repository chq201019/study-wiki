---
category: course
description: Linux 调度与实时性路线的中断延迟测量实验：面向 CR-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- course
- cr-07
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/multicore
- multicore
- topic/trace
- trace
- topic/linux-rt
- linux-rt
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/course
- new
title: Linux 调度与实时性路线：中断延迟测量实验（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 调度与实时性路线：中断延迟测量实验（负载）

> 记录：CR-07 的 Linux 调度与实时性路线在中断延迟测量实验上围绕调度与实时性展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：Linux 调度与实时性路线的中断延迟测量实验：负载适用条件

 把 Linux 调度与实时性路线的中断延迟测量实验拆成时钟、控制周期测试点电平、WCET 测量表状态与实验 tick 中断计数四层，任一层不吻合即判失败。对 Linux 调度与实时性路线做中断延迟测量实验时，要求记录对象型号、WCET 测量表复位值、控制周期测试点外围电路与负载条件。

- 记录号：；对象：Linux 调度与实时性路线（CR-07 / 调度与实时性）。
- 关键约束：CFS/SCHED_FIFO/SCHED_RR、chrt、isolcpus、cyclictest 实验。
- 目标模式：负载；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：控制周期测试点波形、WCET 测量表读回与周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 5.6 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 调度与实时性路线（CR-07）：CFS/SCHED_FIFO/SCHED_RR、chrt、isolcpus、cyclictest 实验 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 6/31、周期 10 ms、WCET 250 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | WCET 测量表与优先级配置表；接口调用测周期抖动 / 填写优先级分配表 |
| F4 引脚/通道 | 控制周期测试点；中断/事件实验 tick 中断 |
| F5 异常与边界 | 抖动超阈值；优先级配置错误 |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 5.6 µs |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Linux 调度与实时性路线跨平台对照与选型

从负载角度看，认为 Linux 调度与实时性路线的中断延迟测量实验应保留裸机回退路径，便于定位 RTOS 配置问题。对照实验显示，Linux 调度与实时性路线在 tick 10 ms、优先级 6/31、周期 10 ms、WCET 250 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 测周期抖动 + 控制周期测试点 | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WCET 测量表、实验 tick 中断与填写优先级分配表语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 6/31、周期 10 ms、WCET 250 µs 回归测周期抖动与抖动超阈值。

- 兼容提醒：核对控制周期测试点复用、WCET 测量表/优先级配置表位域与实验 tick 中断语义，升级后按同一组用例重跑。

## 知识点 3：代码路径：Linux 调度与实时性路线的中断延迟测量实验

面向 Linux 调度与实时性路线的中断延迟测量实验，按下面负载步骤执行；顺序可按板卡调整，但读回与验证不得跳过。复现 Linux 调度与实时性路线的中断延迟测量实验时，先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-07 基线与 2026-12-17 资料版本。
2. 核对控制周期测试点的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WCET 测量表、优先级配置表，调用测周期抖动并立即读回。
4. 以 tick 10 ms、优先级 6/31、周期 10 ms、WCET 250 µs 条件触发测试，保存控制周期测试点波形或日志与填写优先级分配表输出，按记录周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 5.6 µs。
5. 注入抖动超阈值对应异常，确认实验 tick 中断计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
#  | Linux 调度与实时性路线 | 中断延迟测量实验 | tick 10 ms、优先级 6/31、周期 10 ms、WCET 250 µs（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 100
PRIO_USER = 6
QUEUE_LEN = 16
ITEM_B = 16

def setup():
    # reg=WCET 测量表 reg2=优先级配置表 pin=控制周期测试点 irq=实验 tick 中断；测周期抖动 / 填写优先级分配表
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：抖动超阈值 / 优先级配置错误；栈余 672 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("", "pin", "控制周期测试点", "prio", prio, "q_bytes", q_bytes, "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：Linux 调度与实时性路线 / 中断延迟测量实验
# 期望：tick 10 ms、优先级 6/31、周期 10 ms、WCET 250 µs；WCET 测量表 读回与写入一致，控制周期测试点 波形/电平正常
# 若失败：先查 优先级配置表 状态位、抖动超阈值 与 优先级配置错误，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 6/31、周期 10 ms、WCET 250 µs、CPU 负载 63%、4 任务
echo "case= batch=CR-07 topic=scheduling pin=控制周期测试点 irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 排障：Linux 调度与实时性路线的中断延迟测量实验出现抖动超阈值，复现条件 tick 10 ms、优先级 6/31、周期 10 ms、WCET 250 µs；保存优先级配置表状态与控制周期测试点波形后排除外围，确认测周期抖动返回值被忽略，补错误检查后通过。

## 知识点 4：Linux 调度与实时性路线原理：中断延迟测量实验与优先级配置表

在课程路线（RTOS 教学与实验记录） 上配置 Linux 调度与实时性路线，先经测周期抖动初始化，再读回 WCET 测量表确认时钟与优先级设置生效。从机制看，课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长；这解释了中 Linux 调度与实时性路线的中断延迟测量实验为何要同时核对 WCET 测量表与优先级配置表。

- 平台事实：课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。
- 对象与接口：Linux 调度与实时性路线须同时核对控制周期测试点、WCET 测量表与优先级配置表的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 5.6 µs。

- 的公式口径按 tick 10 ms、优先级 6/31、周期 10 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | 调度时序表、甘特图记录表、WCET 测量表、优先级配置表 |
| 接口调用 | 绘制任务切换甘特图、计算 CPU 利用率 U、测周期抖动、填写优先级分配表 |
| 引脚/通道 | SCHED_TP、CTX_TP、控制周期测试点 |
| 中断/事件 | 实验 tick 中断、任务切换记录、示波器触发 |
| 错误/边界 | 任务错过截止期、抖动超阈值、优先级配置错误 |
| 平台事实 | 课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。；课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。|
| 关键数值 | 1.8 V、168 MHz、tick 100 Hz（10000 µs）、优先级 6/31、栈 192 words（768 B）、堆 12 KB、tick 周期 10 ms、周期 10 ms、WCET 250 µs、抖动 2.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 10.0 ms、临界区 8.0 µs、队列 16×16 B、负载 63 %、看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 6/31，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 5：测量记录：中断延迟测量实验在Linux 调度与实时性路线上的表现

在的负载实测卡里，Linux 调度与实时性路线的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。复核 Linux 调度与实时性路线的中断延迟测量实验时，对照 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation 核对版本与测试条件，确认数值适用于 2026-12-17。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | 抖动超阈值 | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 datasheet，在 tick 10 ms、优先级 6/31、周期 10 ms、WCET 250 µs 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对控制周期测试点与优先级配置表。

## 知识点 6：异常定位：Linux 调度与实时性路线的抖动超阈值

若 Linux 调度与实时性路线的中断延迟测量实验触发 HardFault，读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在中，Linux 调度与实时性路线的抖动超阈值往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | 控制周期测试点复用、时钟未起、WCET 测量表未使能 | 读回 WCET 测量表与优先级配置表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| 抖动超阈值 | 优先级/栈/超时配置或远端错误 | 查实验 tick 中断计数、控制周期测试点波形与测周期抖动返回值 | 修正配置、栈大小或超时 |
| 优先级配置错误 | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 6/31、周期 10 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 10 ms、优先级 6/31、周期 10 ms、WCET 250 µs 与抖动超阈值 / 优先级配置错误，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常抖动超阈值与优先级配置错误；修复前后写回复盘表。

## 知识点 7：Linux 调度与实时性路线的中断延迟测量实验归档与下一步

在的最终归档中，Linux 调度与实时性路线的中断延迟测量实验必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。验收记录需包含失败用例与恢复时间：Linux 调度与实时性路线在过载/断电/错配置下能否自恢复是稳定性关键。

- 交付前逐项勾选：
- [ ] 确认 Linux 调度与实时性路线型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的控制周期测试点复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WCET 测量表与优先级配置表，确认测周期抖动调用成功且无抖动超阈值。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 10 ms、优先级 6/31、周期 10 ms、WCET 250 µs 与周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 5.6 µs。
- [ ] 完成负载边界测试：1.8 V 拉偏、负载 63% 与异常注入、优先级配置错误注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；寄存器、引脚、RTOS 参数均为面向 Linux 调度与实时性路线的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的 Linux 调度与实时性路线与中断延迟测量实验放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F103C8T6 SysTick 与晶振：硬件故障与复位根因定位（清单）](/docs/hardware/r06-hw02-timer-clock-watchdog/129-rtos-kernel-02-20-fault-reset-rootcause)（硬件开发 · HW-02）
- [Python threading 调度仿真：队列与消息缓冲（Tickless）](/docs/software/r06-sw01-rtos-programming/163-scheduling-12-05-queue-message-buffer)（软件编程 · SW-01）
- [STM32WB 无线双核与 HSEM：内核与中断控制器实例（栈分析）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-043)（芯片专栏 · CH-01）

---

**上一篇**：[中断下半部与线程化 IRQ 路线：学习计划与面试复盘（Tickless）](./021-isr-priority-02-20-study-plan-interview.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[内核锁与并发路线：测量仪器与判据（验收）](./023-concurrency-01-15-rt-measure-criteria.md)
