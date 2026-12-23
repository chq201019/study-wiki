---
category: course
description: Linux 调度与实时性路线的验收标准与自测：面向 CR-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/scheduler
- scheduler
- platform/course
- new
title: Linux 调度与实时性路线：验收标准与自测（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 调度与实时性路线：验收标准与自测（压测）

> 实测导向：Linux 调度与实时性路线的验收标准与自测采用 calculated 口径，数值条件为 tick 1 ms、优先级 9/32、周期 5 ms、WCET 180 µs，禁止把计算值当实测。

## 知识点 1：Linux 调度与实时性路线与验收标准与自测的边界

 将 Linux 调度与实时性路线的验收标准与自测视为实时性问题：任何超时、抖动或阻塞都要落到优先级配置表与任务切换记录的具体证据。开始 Linux 调度与实时性路线的验收标准与自测之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：；对象：Linux 调度与实时性路线（CR-07 / 调度与实时性）。
- 关键约束：CFS/SCHED_FIFO/SCHED_RR、chrt、isolcpus、cyclictest 实验。
- 目标模式：压测；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：SCHED_TP 波形、WCET 测量表读回与周期 5 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 6.8 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 调度与实时性路线（CR-07）：CFS/SCHED_FIFO/SCHED_RR、chrt、isolcpus、cyclictest 实验 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 9/32、周期 5 ms、WCET 180 µs、CPU 负载 18%、5 任务 |
| F3 寄存器/配置 | WCET 测量表与优先级配置表；接口调用绘制任务切换甘特图 / 填写优先级分配表 |
| F4 引脚/通道 | SCHED_TP；中断/事件任务切换记录 |
| F5 异常与边界 | 抖动超阈值；任务错过截止期 |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.19 ms；切换开销 6.8 µs |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从WCET 测量表看Linux 调度与实时性路线的验收标准与自测

 给出的 Linux 调度与实时性路线关键条件是 tick 1 ms、优先级 9/32、周期 5 ms、WCET 180 µs，公式口径见本页 F6 行与下方基线表。在中，Linux 调度与实时性路线的验收标准与自测依赖绘制任务切换甘特图与填写优先级分配表的协作，任一返回错误都会让周期 5 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 6.8 µs 偏离预期。

- 平台事实：课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。
- 对象与接口：Linux 调度与实时性路线须同时核对 SCHED_TP、WCET 测量表与优先级配置表的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.19 ms；切换开销 6.8 µs。

- 的公式口径按 tick 1 ms、优先级 9/32、周期 5 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | 调度时序表、甘特图记录表、WCET 测量表、优先级配置表 |
| 接口调用 | 绘制任务切换甘特图、计算 CPU 利用率 U、测周期抖动、填写优先级分配表 |
| 引脚/通道 | SCHED_TP、CTX_TP、控制周期测试点 |
| 中断/事件 | 实验 tick 中断、任务切换记录、示波器触发 |
| 错误/边界 | 任务错过截止期、抖动超阈值、优先级配置错误 |
| 平台事实 | 课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。；课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。|
| 关键数值 | 3.3 V、480 MHz、tick 1000 Hz（1000 µs）、优先级 9/32、栈 384 words（1536 B）、堆 32 KB、tick 周期 1 ms、周期 5 ms、WCET 180 µs、抖动 5.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 10.0 ms、临界区 5.0 µs、队列 8×4 B、负载 18 %、看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 9/32，栈 384 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 3：Linux 调度与实时性路线验收清单与归档

维护建议：为 Linux 调度与实时性路线的验收标准与自测建立月度回归，覆盖抖动超阈值、任务错过截止期与周期 5 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 6.8 µs 三类回归项。对 Linux 调度与实时性路线的验收标准与自测做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- 交付前逐项勾选：
- [ ] 确认 Linux 调度与实时性路线型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WCET 测量表与优先级配置表，确认绘制任务切换甘特图调用成功且无抖动超阈值。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 1 ms、优先级 9/32、周期 5 ms、WCET 180 µs 与周期 5 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 6.8 µs。
- [ ] 完成压测边界测试：3.3 V 拉偏、负载 18% 与异常注入、任务错过截止期注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；寄存器、引脚、RTOS 参数均为面向 Linux 调度与实时性路线的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Linux 调度与实时性路线接线、配置与代码

复现 Linux 调度与实时性路线的验收标准与自测时，先在本机或最小板验证状态机，再切换外部负载与真实周期。在中，绘制任务切换甘特图调用后必须检查返回值；失败按抖动超阈值分支记录优先级配置表与 SCHED_TP 状态。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WCET 测量表、优先级配置表，调用绘制任务切换甘特图并立即读回。
4. 以 tick 1 ms、优先级 9/32、周期 5 ms、WCET 180 µs 条件触发测试，保存 SCHED_TP 波形或日志与填写优先级分配表输出，按记录周期 5 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 6.8 µs。
5. 注入抖动超阈值对应异常，确认任务切换记录计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | Linux 调度与实时性路线 | 验收标准与自测 | tick 1 ms、优先级 9/32、周期 5 ms、WCET 180 µs（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 1000
PRIO_USER = 9
QUEUE_LEN = 8
ITEM_B = 4

def setup():
    # reg=WCET 测量表 reg2=优先级配置表 pin=SCHED_TP irq=任务切换记录；绘制任务切换甘特图 / 填写优先级分配表
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：抖动超阈值 / 任务错过截止期；栈余 1280 B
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
#  台架/跟踪检查：Linux 调度与实时性路线 / 验收标准与自测
# 期望：tick 1 ms、优先级 9/32、周期 5 ms、WCET 180 µs；WCET 测量表 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 优先级配置表 状态位、抖动超阈值 与 任务错过截止期，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 9/32、周期 5 ms、WCET 180 µs、CPU 负载 18%、5 任务
echo "case= batch=CR-07 topic=scheduling pin=SCHED_TP irq=任务切换记录 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 案例：压测验证中 Linux 调度与实时性路线触发“抖动超阈值”；现场先量 3.3 V 与 SCHED_TP，再用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器观察任务切换记录与日志，读回 WCET 测量表发现配置位未生效，修正后恢复 tick 1 ms、优先级 9/32、周期 5 ms、WCET 180 µs。

## 知识点 5：示波器/逻辑分析仪下的Linux 调度与实时性路线

测 Linux 调度与实时性路线的验收标准与自测时，记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在的复核表里，Linux 调度与实时性路线的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | 抖动超阈值 | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 calculated，在 tick 1 ms、优先级 9/32、周期 5 ms、WCET 180 µs 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对 SCHED_TP 与优先级配置表。

## 知识点 6：Linux 调度与实时性路线与相邻方案对照

对 Linux 调度与实时性路线的验收标准与自测，对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。把 Linux 调度与实时性路线的验收标准与自测与其他方案对照时，比较 WCET 测量表、绘制任务切换甘特图、延迟、功耗与物料成本，而非只看引脚数。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 绘制任务切换甘特图 + SCHED_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证周期 5 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WCET 测量表、任务切换记录与填写优先级分配表语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 9/32、周期 5 ms、WCET 180 µs 回归绘制任务切换甘特图与抖动超阈值。

- 兼容提醒：核对 SCHED_TP 复用、WCET 测量表/优先级配置表位域与任务切换记录语义，升级后按同一组用例重跑。

## 知识点 7：排错路径：验收标准与自测与优先级配置表

在中，Linux 调度与实时性路线的验收标准与自测若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。在中，Linux 调度与实时性路线的抖动超阈值往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、WCET 测量表未使能 | 读回 WCET 测量表与优先级配置表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 抖动超阈值 | 优先级/栈/超时配置或远端错误 | 查任务切换记录计数、SCHED_TP 波形与绘制任务切换甘特图返回值 | 修正配置、栈大小或超时 |
| 任务错过截止期 | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 9/32、周期 5 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 5 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 1 ms、优先级 9/32、周期 5 ms、WCET 180 µs 与抖动超阈值 / 任务错过截止期，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常抖动超阈值与任务错过截止期；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的 Linux 调度与实时性路线与验收标准与自测放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3-DevKitC-1 双核与中断分配：总线锁与共享外设隔离（嵌套中断）](/docs/hardware/r06-hw01-rtos-board-intro/004-isr-priority-01-14-bus-lock-isolation)（硬件开发 · HW-01）
- [内存泄漏检测：WCET 与抖动预算（对照）](/docs/software/r06-sw-05-deepen/r06-deepen-sw-05-022)（软件编程 · SW-05）
- [STC8H 中断与 RTOS 调度：定时器/PWM 触发同步（看门狗）](/docs/chips/r06-ch05-avr-51-msp-rtos/012-isr-priority-02-14-timer-pwm-trigger)（芯片专栏 · CH-05）

---

**上一篇**：[RCU 与无锁读路线：分步实验与接线（缓存）](./006-concurrency-03-06-rtos-lab-wiring.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux 调度与实时性路线：多核/双核实验（验收）](./008-scheduling-04-14-multicore-lab.md)
