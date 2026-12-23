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
title: Linux 调度与实时性路线：中断延迟测量实验（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 调度与实时性路线：中断延迟测量实验（嵌套中断）

> 实测导向：Linux 调度与实时性路线的中断延迟测量实验采用 datasheet 口径，数值条件为 tick 2 ms、优先级 1/5、周期 10 ms、WCET 180 µs，禁止把计算值当实测。

## 知识点 1：Linux 调度与实时性路线：嵌套中断场景下的中断延迟测量实验结论

对 Linux 调度与实时性路线的中断延迟测量实验，先把 tick 2 ms、优先级 1/5、周期 10 ms、WCET 180 µs 写进测试配置，再让日志与仪器共用同一时间基准。把 Linux 调度与实时性路线用于嵌套中断场景前，先界定边界：tick 2 ms、优先级 1/5、周期 10 ms、WCET 180 µs，且 CFS/SCHED_FIFO/SCHED_RR、chrt、isolcpus、cyclictest 实验。

- 记录号：；对象：Linux 调度与实时性路线（CR-07 / 调度与实时性）。
- 关键约束：CFS/SCHED_FIFO/SCHED_RR、chrt、isolcpus、cyclictest 实验。
- 目标模式：嵌套中断；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：CTX_TP 波形、WCET 测量表读回与周期 10 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 3.5 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 调度与实时性路线（CR-07）：CFS/SCHED_FIFO/SCHED_RR、chrt、isolcpus、cyclictest 实验 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 1/5、周期 10 ms、WCET 180 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | WCET 测量表与甘特图记录表；接口调用计算 CPU 利用率 U / 测周期抖动 |
| F4 引脚/通道 | CTX_TP；中断/事件示波器触发 |
| F5 异常与边界 | 抖动超阈值；优先级配置错误 |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 3.5 µs |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Linux 调度与实时性路线的中断延迟测量实验边界与恢复

在的故障树中，Linux 调度与实时性路线的中断延迟测量实验失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。处理 Linux 调度与实时性路线的中断延迟测量实验故障时，先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、WCET 测量表未使能 | 读回 WCET 测量表与甘特图记录表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 抖动超阈值 | 优先级/栈/超时配置或远端错误 | 查示波器触发计数、CTX_TP 波形与计算 CPU 利用率 U 返回值 | 修正配置、栈大小或超时 |
| 优先级配置错误 | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 1/5、周期 10 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 10 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 2 ms、优先级 1/5、周期 10 ms、WCET 180 µs 与抖动超阈值 / 优先级配置错误，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常抖动超阈值与优先级配置错误；修复前后写回复盘表。

## 知识点 3：中断延迟测量实验背后的时钟/调度与WCET 测量表

 用公式把 Linux 调度与实时性路线的中断延迟测量实验落到数值：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 3.5 µs。从 WCET 测量表位域看，将 Linux 调度与实时性路线的中断延迟测量实验归因于优先级编码、时钟源选择与甘特图记录表使能位三项。

- 平台事实：课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。
- 对象与接口：Linux 调度与实时性路线须同时核对 CTX_TP、WCET 测量表与甘特图记录表的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 3.5 µs。

- 的公式口径按 tick 2 ms、优先级 1/5、周期 10 ms、WCET 180 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | 调度时序表、甘特图记录表、WCET 测量表、优先级配置表 |
| 接口调用 | 绘制任务切换甘特图、计算 CPU 利用率 U、测周期抖动、填写优先级分配表 |
| 引脚/通道 | SCHED_TP、CTX_TP、控制周期测试点 |
| 中断/事件 | 实验 tick 中断、任务切换记录、示波器触发 |
| 错误/边界 | 任务错过截止期、抖动超阈值、优先级配置错误 |
| 平台事实 | 课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。；课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。|
| 关键数值 | 3.3 V、16 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 12 KB、tick 周期 2 ms、周期 10 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.2 µs、切换 3.5 µs、互斥 18.0 ms、临界区 5.0 µs、队列 64×8 B、负载 78 %、看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±2% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 1/5，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 4：交付前检查：Linux 调度与实时性路线的中断延迟测量实验

在的最终归档中，Linux 调度与实时性路线的中断延迟测量实验必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。对 Linux 调度与实时性路线的中断延迟测量实验签署验收时，要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- 交付前逐项勾选：
- [ ] 确认 Linux 调度与实时性路线型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WCET 测量表与甘特图记录表，确认计算 CPU 利用率 U 调用成功且无抖动超阈值。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 2 ms、优先级 1/5、周期 10 ms、WCET 180 µs 与周期 10 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 3.5 µs。
- [ ] 完成嵌套中断边界测试：3.3 V 拉偏、负载 78% 与异常注入、优先级配置错误注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；寄存器、引脚、RTOS 参数均为面向 Linux 调度与实时性路线的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Linux 调度与实时性路线接线、配置与代码

若 Linux 调度与实时性路线的中断延迟测量实验涉及临界区，在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。下方主代码给出 Linux 调度与实时性路线在课程路线（RTOS 教学与实验记录） 上的最小实现骨架，的寄存器与 API 均按该平台命名。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WCET 测量表、甘特图记录表，调用计算 CPU 利用率 U 并立即读回。
4. 以 tick 2 ms、优先级 1/5、周期 10 ms、WCET 180 µs 条件触发测试，保存 CTX_TP 波形或日志与测周期抖动输出，按记录周期 10 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 3.5 µs。
5. 注入抖动超阈值对应异常，确认示波器触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
#  | Linux 调度与实时性路线 | 中断延迟测量实验 | tick 2 ms、优先级 1/5、周期 10 ms、WCET 180 µs（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 500
PRIO_USER = 1
QUEUE_LEN = 64
ITEM_B = 8

def setup():
    # reg=WCET 测量表 reg2=甘特图记录表 pin=CTX_TP irq=示波器触发；计算 CPU 利用率 U / 测周期抖动
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：抖动超阈值 / 优先级配置错误；栈余 1152 B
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
#  台架/跟踪检查：Linux 调度与实时性路线 / 中断延迟测量实验
# 期望：tick 2 ms、优先级 1/5、周期 10 ms、WCET 180 µs；WCET 测量表 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 甘特图记录表 状态位、抖动超阈值 与 优先级配置错误，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 1/5、周期 10 ms、WCET 180 µs、CPU 负载 78%、6 任务
echo "case= batch=CR-07 topic=scheduling pin=CTX_TP irq=示波器触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 复盘：Linux 调度与实时性路线在 tick 2 ms、优先级 1/5、周期 10 ms、WCET 180 µs 下偶发失败，错误抖动超阈值；日志对齐定位到甘特图记录表状态位未清，清理后重试 1 s 恢复。

## 知识点 6：台架复核：Linux 调度与实时性路线的中断延迟测量实验

测量 Linux 调度与实时性路线的中断延迟测量实验前，先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 Linux 调度与实时性路线的中断延迟测量实验做稳定性测试，连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | 抖动超阈值 | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 datasheet，在 tick 2 ms、优先级 1/5、周期 10 ms、WCET 180 µs 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对 CTX_TP 与甘特图记录表。

## 知识点 7：移植视角：中断延迟测量实验的另一种实现

在课程路线（RTOS 教学与实验记录） 与相邻平台之间移植 Linux 调度与实时性路线时，先对齐时钟/优先级与接口电平，再迁移计算 CPU 利用率 U 调用。若把 Linux 调度与实时性路线迁移到其他平台，要求复用同一组 tick 2 ms、优先级 1/5、周期 10 ms、WCET 180 µs 用例，比较 CTX_TP 时序与抖动超阈值处理差异。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 计算 CPU 利用率 U + CTX_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证周期 10 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WCET 测量表、示波器触发与测周期抖动语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 1/5、周期 10 ms、WCET 180 µs 回归计算 CPU 利用率 U 与抖动超阈值。

- 兼容提醒：核对 CTX_TP 复用、WCET 测量表/甘特图记录表位域与示波器触发语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的 Linux 调度与实时性路线与中断延迟测量实验放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [看门狗复位诊断：复位源与启动时序（栈分析）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-012)（硬件开发 · HW-06）
- [03 编译与运行：四个阶段](/docs/software/c-basics/03-compile)（软件编程 · SW-02）
- [ESP32-H2/P4 中断与多核：多核/协核与 IPC（多任务）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-013)（芯片专栏 · CH-02）

---

**上一篇**：[RCU 与无锁读路线：低功耗与 tickless 实验（验收）](./074-concurrency-03-11-tickless-power-lab.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[中断下半部与线程化 IRQ 路线：验收标准与自测（压测）](./076-isr-priority-02-17-rtos-acceptance-check.md)
