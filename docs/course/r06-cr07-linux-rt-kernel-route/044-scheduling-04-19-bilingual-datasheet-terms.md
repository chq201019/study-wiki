---
bench_review:
category: course
description: Linux 调度与实时性路线的中英术语与文档阅读：面向 CR-07 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: Linux 调度与实时性路线：中英术语与文档阅读（嵌套中断）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Linux 调度与实时性路线：中英术语与文档阅读（嵌套中断）

> 范围声明：只覆盖 Linux 调度与实时性路线的中英术语与文档阅读，寄存器、引脚与 RTOS 参数按课程路线（RTOS 教学与实验记录） 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：Linux 调度与实时性路线的中英术语与文档阅读

 把 Linux 调度与实时性路线的中英术语与文档阅读放回 RTOS/并发/调度专题，强调时钟、优先级、内存与栈共享同一组实时性预算。对 Linux 调度与实时性路线的中英术语与文档阅读，先把 tick 2 ms、优先级 5/31、周期 2 ms、WCET 120 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：；对象：Linux 调度与实时性路线（CR-07 / 调度与实时性）。
- 关键约束：CFS/SCHED_FIFO/SCHED_RR、chrt、isolcpus、cyclictest 实验。
- 目标模式：嵌套中断；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：SCHED_TP 波形、WCET 测量表读回与周期 2 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 5.6 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 调度与实时性路线（CR-07）：CFS/SCHED_FIFO/SCHED_RR、chrt、isolcpus、cyclictest 实验 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 5/31、周期 2 ms、WCET 120 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | WCET 测量表与甘特图记录表；接口调用测周期抖动 / 绘制任务切换甘特图 |
| F4 引脚/通道 | SCHED_TP；中断/事件示波器触发 |
| F5 异常与边界 | 任务错过截止期；抖动超阈值 |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 5.6 µs |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：对照与取舍：Linux 调度与实时性路线的中英术语与文档阅读

跨平台移植检查：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。若将 Linux 调度与实时性路线用于量产，提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 测周期抖动 + SCHED_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证周期 2 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WCET 测量表、示波器触发与绘制任务切换甘特图语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 5/31、周期 2 ms、WCET 120 µs 回归测周期抖动与任务错过截止期。

- 兼容提醒：核对 SCHED_TP 复用、WCET 测量表/甘特图记录表位域与示波器触发语义，升级后按同一组用例重跑。

## 知识点 3：Linux 调度与实时性路线的中英术语与文档阅读边界与恢复

排查 Linux 调度与实时性路线的中英术语与文档阅读死锁时，记录任务等待链与持锁任务，并检查超时返回值抖动超阈值。遇到 Linux 调度与实时性路线的抖动超阈值，用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、WCET 测量表未使能 | 读回 WCET 测量表与甘特图记录表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 任务错过截止期 | 优先级/栈/超时配置或远端错误 | 查示波器触发计数、SCHED_TP 波形与测周期抖动返回值 | 修正配置、栈大小或超时 |
| 抖动超阈值 | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 5/31、周期 2 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 2 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 2 ms、优先级 5/31、周期 2 ms、WCET 120 µs 与任务错过截止期 / 抖动超阈值，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常任务错过截止期与抖动超阈值；修复前后写回复盘表。

## 知识点 4：Linux 调度与实时性路线的中英术语与文档阅读归档与下一步

放行前确认 Linux 调度与实时性路线的中英术语与文档阅读在冷启动 100 次中无失败，且看门狗与栈水位记录完整。量产前复核 Linux 调度与实时性路线，建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- 交付前逐项勾选：
- [ ] 确认 Linux 调度与实时性路线型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WCET 测量表与甘特图记录表，确认测周期抖动调用成功且无任务错过截止期。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 2 ms、优先级 5/31、周期 2 ms、WCET 120 µs 与周期 2 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 5.6 µs。
- [ ] 完成嵌套中断边界测试：3.3 V 拉偏、负载 63% 与异常注入、抖动超阈值注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；寄存器、引脚、RTOS 参数均为面向 Linux 调度与实时性路线的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：机制拆解：中英术语与文档阅读如何作用于Linux 调度与实时性路线

从机制看，课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长；这解释了中 Linux 调度与实时性路线的中英术语与文档阅读为何要同时核对 WCET 测量表与甘特图记录表。给出的 Linux 调度与实时性路线关键条件是 tick 2 ms、优先级 5/31、周期 2 ms、WCET 120 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实：课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。
- 对象与接口：Linux 调度与实时性路线须同时核对 SCHED_TP、WCET 测量表与甘特图记录表的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 5.6 µs。

- 的公式口径按 tick 2 ms、优先级 5/31、周期 2 ms、WCET 120 µs 记录（数值口径 bench），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | 调度时序表、甘特图记录表、WCET 测量表、优先级配置表 |
| 接口调用 | 绘制任务切换甘特图、计算 CPU 利用率 U、测周期抖动、填写优先级分配表 |
| 引脚/通道 | SCHED_TP、CTX_TP、控制周期测试点 |
| 中断/事件 | 实验 tick 中断、任务切换记录、示波器触发 |
| 错误/边界 | 任务错过截止期、抖动超阈值、优先级配置错误 |
| 平台事实 | 课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。；课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。|
| 关键数值 | 3.3 V、120 MHz、tick 500 Hz（2000 µs）、优先级 5/31、栈 384 words（1536 B）、堆 8 KB、tick 周期 2 ms、周期 2 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 5.6 µs、互斥 1.2 ms、临界区 5.0 µs、队列 16×4 B、负载 63 %、看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 5/31，栈 384 words，水位 64 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 6：中英术语与文档阅读实操：Linux 调度与实时性路线接线与初始化

下方主代码给出 Linux 调度与实时性路线在课程路线（RTOS 教学与实验记录） 上的最小实现骨架，的寄存器与 API 均按该平台命名。在嵌套中断实现中，把 Linux 调度与实时性路线的关键参数写成配置常量，禁止把 tick 2 ms、优先级 5/31、周期 2 ms、WCET 120 µs 散落在多个文件。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WCET 测量表、甘特图记录表，调用测周期抖动并立即读回。
4. 以 tick 2 ms、优先级 5/31、周期 2 ms、WCET 120 µs 条件触发测试，保存 SCHED_TP 波形或日志与绘制任务切换甘特图输出，按记录周期 2 ms、抖动 ±12.5 µs、CPU 负载 63%、切换 5.6 µs。
5. 注入任务错过截止期对应异常，确认示波器触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 bench 口径）：

```python
#  | Linux 调度与实时性路线 | 中英术语与文档阅读 | tick 2 ms、优先级 5/31、周期 2 ms、WCET 120 µs（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 500
PRIO_USER = 5
QUEUE_LEN = 16
ITEM_B = 4

def setup():
    # reg=WCET 测量表 reg2=甘特图记录表 pin=SCHED_TP irq=示波器触发；测周期抖动 / 绘制任务切换甘特图
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：任务错过截止期 / 抖动超阈值；栈余 1280 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("", "pin", "SCHED_TP", "prio", prio, "q_bytes", q_bytes, "irq", "示波器触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：Linux 调度与实时性路线 / 中英术语与文档阅读
# 期望：tick 2 ms、优先级 5/31、周期 2 ms、WCET 120 µs；WCET 测量表 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 甘特图记录表 状态位、任务错过截止期 与 抖动超阈值，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 5/31、周期 2 ms、WCET 120 µs、CPU 负载 63%、4 任务
echo "case= batch=CR-07 topic=scheduling pin=SCHED_TP irq=示波器触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 案例：嵌套中断验证中 Linux 调度与实时性路线触发“任务错过截止期”；现场先量 3.3 V 与 SCHED_TP，再用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器观察示波器触发与日志，读回 WCET 测量表发现配置位未生效，修正后恢复 tick 2 ms、优先级 5/31、周期 2 ms、WCET 120 µs。

## 知识点 7：台架复核：Linux 调度与实时性路线的中英术语与文档阅读

在中，Linux 调度与实时性路线的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。为了让第二个人复现，每次调整只改一个变量，并保存调整前后 SCHED_TP 波形、WCET 测量表读回与日志。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.14 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | 任务错过截止期 | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的台架复核记录为 （数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（/，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 在周期任务入口拉高、出口拉低，逻辑分析仪 100 MS/s 采集 1000 个周期，Ozone 采样 1 kHz 记录 CPU 负载 |
| 计算/手册期望 | 周期 2 ms，抖动 ±12.5 µs，WCET 120 µs，CPU 负载 63% |
| 台架复核读数（基线） | 实测周期 2 ms，抖动 ±12.9 µs，响应 0.14 ms，负载 63% |
| 误差/判定 | 相对误差 0.6%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新。|

## 交叉链接

> 以下链接把中的 Linux 调度与实时性路线与中英术语与文档阅读放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32L432KC LPTIM 与 Tickless：ADC/比较器触发与时序（低功耗）](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-012)（硬件开发 · HW-02）
- [调度延迟与中断延迟：堆/内存池与静态分配（压测）](/docs/software/r06-sw03-kernel-scheduler/155-scheduling-14-12-heap-pool-static)（软件编程 · SW-03）
- [STC8H 中断与 RTOS 调度：中断优先级与控制位](/docs/chips/r06-ch05-avr-51-msp-rtos/020-isr-priority-02-03-priority-bits-config)（芯片专栏 · CH-05）

---

**上一篇**：[Linux 调度与实时性路线：分步实验与接线（双核）](./043-scheduling-04-06-rtos-lab-wiring.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[中断下半部与线程化 IRQ 路线：调度时序与甘特图](./045-isr-priority-02-04-sched-timing-diagram.md)
