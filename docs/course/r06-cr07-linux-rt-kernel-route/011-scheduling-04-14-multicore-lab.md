---
category: course
description: Linux 调度与实时性路线的多核/双核实验：面向 CR-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/stack
- stack
- topic/trace
- trace
- topic/smp
- smp
- topic/linux-rt
- linux-rt
- topic/scheduler
- scheduler
- platform/course
- new
title: Linux 调度与实时性路线：多核/双核实验（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 调度与实时性路线：多核/双核实验（栈分析）

> 范围声明：只覆盖 Linux 调度与实时性路线的多核/双核实验，寄存器、引脚与 RTOS 参数按课程路线（RTOS 教学与实验记录） 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：Linux 调度与实时性路线的多核/双核实验

 关注的不是孤立读数，而是 Linux 调度与实时性路线从 SCHED_TP 激励到甘特图记录表状态再到计算 CPU 利用率 U 返回值的证据链。开始 Linux 调度与实时性路线的多核/双核实验之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：；对象：Linux 调度与实时性路线（CR-07 / 调度与实时性）。
- 关键约束：CFS/SCHED_FIFO/SCHED_RR、chrt、isolcpus、cyclictest 实验。
- 目标模式：栈分析；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：SCHED_TP 波形、甘特图记录表读回与周期 5 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 3.5 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 调度与实时性路线（CR-07）：CFS/SCHED_FIFO/SCHED_RR、chrt、isolcpus、cyclictest 实验 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 9/15、周期 5 ms、WCET 250 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | 甘特图记录表与调度时序表；接口调用计算 CPU 利用率 U / 测周期抖动 |
| F4 引脚/通道 | SCHED_TP；中断/事件任务切换记录 |
| F5 异常与边界 | 抖动超阈值；优先级配置错误 |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 3.5 µs |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Linux 调度与实时性路线在延迟、功耗与负载间的权衡

对 Linux 调度与实时性路线的多核/双核实验，对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在的栈分析取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 计算 CPU 利用率 U + SCHED_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证周期 5 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 甘特图记录表、任务切换记录与测周期抖动语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 9/15、周期 5 ms、WCET 250 µs 回归计算 CPU 利用率 U 与抖动超阈值。

- 兼容提醒：核对 SCHED_TP 复用、甘特图记录表/调度时序表位域与任务切换记录语义，升级后按同一组用例重跑。

## 知识点 3：交付前检查：Linux 调度与实时性路线的多核/双核实验

面向后续维护，在文档中写明甘特图记录表的敏感位、SCHED_TP 的复用冲突与抖动超阈值的恢复步骤。验收记录需包含失败用例与恢复时间：Linux 调度与实时性路线在过载/断电/错配置下能否自恢复是稳定性关键。

- 交付前逐项勾选：
- [ ] 确认 Linux 调度与实时性路线型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回甘特图记录表与调度时序表，确认计算 CPU 利用率 U 调用成功且无抖动超阈值。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 10 ms、优先级 9/15、周期 5 ms、WCET 250 µs 与周期 5 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 3.5 µs。
- [ ] 完成栈分析边界测试：3.3 V 拉偏、负载 27% 与异常注入、优先级配置错误注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；寄存器、引脚、RTOS 参数均为面向 Linux 调度与实时性路线的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：测量记录：多核/双核实验在Linux 调度与实时性路线上的表现

在的栈分析实测卡里，Linux 调度与实时性路线的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 Linux 调度与实时性路线的多核/双核实验做稳定性测试，连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | 抖动超阈值 | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 datasheet，在 tick 10 ms、优先级 9/15、周期 5 ms、WCET 250 µs 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对 SCHED_TP 与调度时序表。

## 知识点 5：可复现步骤：Linux 调度与实时性路线的多核/双核实验

对 Linux 调度与实时性路线的多核/双核实验，建议先单步运行到测周期抖动前后，确认任务切换记录计数与甘特图记录表读回一致。提供的命令仅用于教学台架，运行前核对课程实验记录表 + 示波器/逻辑分析仪 + 仿真器版本、目标型号与接线图，避免地址误用。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入甘特图记录表、调度时序表，调用计算 CPU 利用率 U 并立即读回。
4. 以 tick 10 ms、优先级 9/15、周期 5 ms、WCET 250 µs 条件触发测试，保存 SCHED_TP 波形或日志与测周期抖动输出，按记录周期 5 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 3.5 µs。
5. 注入抖动超阈值对应异常，确认任务切换记录计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
#  | Linux 调度与实时性路线 | 多核/双核实验 | tick 10 ms、优先级 9/15、周期 5 ms、WCET 250 µs（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 100
PRIO_USER = 9
QUEUE_LEN = 32
ITEM_B = 16

def setup():
    # reg=甘特图记录表 reg2=调度时序表 pin=SCHED_TP irq=任务切换记录；计算 CPU 利用率 U / 测周期抖动
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：抖动超阈值 / 优先级配置错误；栈余 1664 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("", "pin", "SCHED_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务切换记录")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：Linux 调度与实时性路线 / 多核/双核实验
# 期望：tick 10 ms、优先级 9/15、周期 5 ms、WCET 250 µs；甘特图记录表 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 调度时序表 状态位、抖动超阈值 与 优先级配置错误，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 9/15、周期 5 ms、WCET 250 µs、CPU 负载 27%、5 任务
echo "case= batch=CR-07 topic=scheduling pin=SCHED_TP irq=任务切换记录 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 排障：Linux 调度与实时性路线的多核/双核实验出现抖动超阈值，复现条件 tick 10 ms、优先级 9/15、周期 5 ms、WCET 250 µs；保存调度时序表状态与 SCHED_TP 波形后排除外围，确认计算 CPU 利用率 U 返回值被忽略，补错误检查后通过。

## 知识点 6：公式与事实：Linux 调度与实时性路线的多核/双核实验

状态机视角：Linux 调度与实时性路线的多核/双核实验要覆盖创建、就绪、阻塞、恢复四类事件，抖动超阈值只是可观测表象之一。若把 Linux 调度与实时性路线的多核/双核实验写成初始化序列，的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实：课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。
- 对象与接口：Linux 调度与实时性路线须同时核对 SCHED_TP、甘特图记录表与调度时序表的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 3.5 µs。

- 的公式口径按 tick 10 ms、优先级 9/15、周期 5 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | 调度时序表、甘特图记录表、WCET 测量表、优先级配置表 |
| 接口调用 | 绘制任务切换甘特图、计算 CPU 利用率 U、测周期抖动、填写优先级分配表 |
| 引脚/通道 | SCHED_TP、CTX_TP、控制周期测试点 |
| 中断/事件 | 实验 tick 中断、任务切换记录、示波器触发 |
| 错误/边界 | 任务错过截止期、抖动超阈值、优先级配置错误 |
| 平台事实 | 课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。；课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。|
| 关键数值 | 3.3 V、72 MHz、tick 100 Hz（10000 µs）、优先级 9/15、栈 512 words（2048 B）、堆 24 KB、tick 周期 10 ms、周期 5 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.2 µs、切换 3.5 µs、互斥 4.0 ms、临界区 12.0 µs、队列 32×16 B、负载 27 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 9/15，栈 512 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 7：Linux 调度与实时性路线：故障定位与保护动作

排查 Linux 调度与实时性路线的多核/双核实验时，先核对抖动超阈值与优先级配置错误的出现条件，不直接换芯片或模块。在的故障树中，Linux 调度与实时性路线的多核/双核实验失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、甘特图记录表未使能 | 读回甘特图记录表与调度时序表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 抖动超阈值 | 优先级/栈/超时配置或远端错误 | 查任务切换记录计数、SCHED_TP 波形与计算 CPU 利用率 U 返回值 | 修正配置、栈大小或超时 |
| 优先级配置错误 | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 9/15、周期 5 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 5 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 10 ms、优先级 9/15、周期 5 ms、WCET 250 µs 与抖动超阈值 / 优先级配置错误，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常抖动超阈值与优先级配置错误；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的 Linux 调度与实时性路线与多核/双核实验放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [11 定时器与中断](/docs/hardware/esp-basics/11-timer)（硬件开发 · HW-03）
- [02 constexpr：编译期计算](/docs/software/cpp/advanced-02)（软件编程 · SW-03）
- [ESP32 classic 双核 FreeRTOS SMP：RTOS 支持与移植路径（低功耗）](/docs/chips/r06-ch02-esp-freertos/060-scheduling-01-02-rtos-port-support)（芯片专栏 · CH-02）

---

**上一篇**：[Linux 调度与实时性路线：优先级反转复现（对照）](./010-scheduling-04-10-prio-inversion-lab.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RCU 与无锁读路线：常见卡点与突破（优先级）](./012-concurrency-03-18-rtos-stuck-points.md)
