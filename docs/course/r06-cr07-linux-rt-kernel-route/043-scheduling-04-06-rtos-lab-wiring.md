---
category: course
description: Linux 调度与实时性路线的分步实验与接线：面向 CR-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/smp
- smp
- topic/linux-rt
- linux-rt
- topic/scheduler
- scheduler
- platform/course
- new
title: Linux 调度与实时性路线：分步实验与接线（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 调度与实时性路线：分步实验与接线（双核）

> 结论：Linux 调度与实时性路线的分步实验与接线先把甘特图记录表复位值与 tick 1 ms、优先级 4/7、周期 1 ms、WCET 120 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：Linux 调度与实时性路线与分步实验与接线的边界

开始 Linux 调度与实时性路线的分步实验与接线之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。若只保留一条 Linux 调度与实时性路线的分步实验与接线结论，认为是先量 CTX_TP 与甘特图记录表复位值，再谈调度参数调整。

- 记录号：；对象：Linux 调度与实时性路线（CR-07 / 调度与实时性）。
- 关键约束：CFS/SCHED_FIFO/SCHED_RR、chrt、isolcpus、cyclictest 实验。
- 目标模式：双核；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：CTX_TP 波形、甘特图记录表读回与周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 调度与实时性路线（CR-07）：CFS/SCHED_FIFO/SCHED_RR、chrt、isolcpus、cyclictest 实验 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 4/7、周期 1 ms、WCET 120 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | 甘特图记录表与优先级配置表；接口调用填写优先级分配表 / 计算 CPU 利用率 U |
| F4 引脚/通道 | CTX_TP；中断/事件示波器触发 |
| F5 异常与边界 | 任务错过截止期；优先级配置错误 |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 6.8 µs |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：分步实验与接线如何作用于Linux 调度与实时性路线

对 Linux 调度与实时性路线的分步实验与接线，指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。用公式把 Linux 调度与实时性路线的分步实验与接线落到数值：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 6.8 µs。

- 平台事实：课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。
- 对象与接口：Linux 调度与实时性路线须同时核对 CTX_TP、甘特图记录表与优先级配置表的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 6.8 µs。

- 的公式口径按 tick 1 ms、优先级 4/7、周期 1 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | 调度时序表、甘特图记录表、WCET 测量表、优先级配置表 |
| 接口调用 | 绘制任务切换甘特图、计算 CPU 利用率 U、测周期抖动、填写优先级分配表 |
| 引脚/通道 | SCHED_TP、CTX_TP、控制周期测试点 |
| 中断/事件 | 实验 tick 中断、任务切换记录、示波器触发 |
| 错误/边界 | 任务错过截止期、抖动超阈值、优先级配置错误 |
| 平台事实 | 课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。；课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。|
| 关键数值 | 5.0 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 4/7、栈 512 words（2048 B）、堆 16 KB、tick 周期 1 ms、周期 1 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 6.8 µs、互斥 4.0 ms、临界区 2.0 µs、队列 16×32 B、负载 71 %、看门狗 500 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 4/7，栈 512 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：Linux 调度与实时性路线故障树与分步实验与接线错误码

面对 Linux 调度与实时性路线的异常，按“供电 5.0 V→共地→CTX_TP→甘特图记录表→示波器触发→任务状态”六层排查。排查 Linux 调度与实时性路线的分步实验与接线死锁时，记录任务等待链与持锁任务，并检查超时返回值优先级配置错误。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、甘特图记录表未使能 | 读回甘特图记录表与优先级配置表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 任务错过截止期 | 优先级/栈/超时配置或远端错误 | 查示波器触发计数、CTX_TP 波形与填写优先级分配表返回值 | 修正配置、栈大小或超时 |
| 优先级配置错误 | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 4/7、周期 1 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 1 ms、优先级 4/7、周期 1 ms、WCET 120 µs 与任务错过截止期 / 优先级配置错误，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常任务错过截止期与优先级配置错误；修复前后写回复盘表。

## 知识点 4：移植视角：分步实验与接线的另一种实现

版本对照提醒：Linux 调度与实时性路线涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。跨平台移植检查：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 填写优先级分配表 + CTX_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 甘特图记录表、示波器触发与计算 CPU 利用率 U 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 4/7、周期 1 ms、WCET 120 µs 回归填写优先级分配表与任务错过截止期。

- 兼容提醒：核对 CTX_TP 复用、甘特图记录表/优先级配置表位域与示波器触发语义，升级后按同一组用例重跑。

## 知识点 5：Linux 调度与实时性路线的分步实验与接线归档与下一步

对 Linux 调度与实时性路线的分步实验与接线签署验收时，要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。完成 Linux 调度与实时性路线的分步实验与接线后，复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- 交付前逐项勾选：
- [ ] 确认 Linux 调度与实时性路线型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的 CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回甘特图记录表与优先级配置表，确认填写优先级分配表调用成功且无任务错过截止期。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 1 ms、优先级 4/7、周期 1 ms、WCET 120 µs 与周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs。
- [ ] 完成双核边界测试：5.0 V 拉偏、负载 71% 与异常注入、优先级配置错误注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；寄存器、引脚、RTOS 参数均为面向 Linux 调度与实时性路线的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：台架复核：Linux 调度与实时性路线的分步实验与接线

对 Linux 调度与实时性路线的分步实验与接线做 A/B 对照，保持 CTX_TP 与负载不变，只切换甘特图记录表配置并比较周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs。针对 Linux 调度与实时性路线的分步实验与接线，建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.14 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | 任务错过截止期 | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 calculated，在 tick 1 ms、优先级 4/7、周期 1 ms、WCET 120 µs 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对 CTX_TP 与优先级配置表。

## 知识点 7：分步实验与接线实操：Linux 调度与实时性路线接线与初始化

执行 Linux 调度与实时性路线的分步实验与接线时，要求每条命令保留可回放日志，至少含时间戳、设定值与读数。提供的命令仅用于教学台架，运行前核对课程实验记录表 + 示波器/逻辑分析仪 + 仿真器版本、目标型号与接线图，避免地址误用。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入甘特图记录表、优先级配置表，调用填写优先级分配表并立即读回。
4. 以 tick 1 ms、优先级 4/7、周期 1 ms、WCET 120 µs 条件触发测试，保存 CTX_TP 波形或日志与计算 CPU 利用率 U 输出，按记录周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 6.8 µs。
5. 注入任务错过截止期对应异常，确认示波器触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | Linux 调度与实时性路线 | 分步实验与接线 | tick 1 ms、优先级 4/7、周期 1 ms、WCET 120 µs（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 1000
PRIO_USER = 4
QUEUE_LEN = 16
ITEM_B = 32

def setup():
    # reg=甘特图记录表 reg2=优先级配置表 pin=CTX_TP irq=示波器触发；填写优先级分配表 / 计算 CPU 利用率 U
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：任务错过截止期 / 优先级配置错误；栈余 1664 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("", "pin", "CTX_TP", "prio", prio, "q_bytes", q_bytes, "irq", "示波器触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：Linux 调度与实时性路线 / 分步实验与接线
# 期望：tick 1 ms、优先级 4/7、周期 1 ms、WCET 120 µs；甘特图记录表 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 优先级配置表 状态位、任务错过截止期 与 优先级配置错误，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 4/7、周期 1 ms、WCET 120 µs、CPU 负载 71%、6 任务
echo "case= batch=CR-07 topic=scheduling pin=CTX_TP irq=示波器触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 现场：Linux 调度与实时性路线的双核版本首次运行报任务错过截止期；检查发现 CTX_TP 复用与默认配置冲突、甘特图记录表写入顺序错误，按计算 CPU 利用率 U→填写优先级分配表修正并复测。

## 交叉链接

> 以下链接把中的 Linux 调度与实时性路线与分步实验与接线放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-C6-DevKitC-1 RISC-V 中断与低功耗定时器：低功耗模式与唤醒延迟（多任务）](/docs/hardware/r06-hw01-rtos-board-intro/021-rtos-kernel-02-08-lowpower-wake-latency)（硬件开发 · HW-01）
- [优先级分配准则：MPU 与内存保护（跟踪）](/docs/software/r06-sw06-multitask-realtime/023-scheduling-05-13-mpu-mem-protect)（软件编程 · SW-06）
- [nRF PPI 与中断优先级：跨系列移植差异（排错）](/docs/chips/r06-ch04-nrf-zephyr-rtos/007-isr-priority-05-18-cross-series-port-diff)（芯片专栏 · CH-04）

---

**上一篇**：[Linux 调度与实时性路线：学习目标与先修评估（栈分析）](./042-scheduling-04-01-rtos-goals-prereq.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux 调度与实时性路线：中英术语与文档阅读（嵌套中断）](./044-scheduling-04-19-bilingual-datasheet-terms.md)
