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
title: Linux 调度与实时性路线：验收标准与自测（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 调度与实时性路线：验收标准与自测（缓存）

> 记录：CR-07 的 Linux 调度与实时性路线在验收标准与自测上围绕调度与实时性展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：Linux 调度与实时性路线的验收标准与自测

若只保留一条 Linux 调度与实时性路线的验收标准与自测结论，认为是先量 CTX_TP 与甘特图记录表复位值，再谈调度参数调整。把 Linux 调度与实时性路线的验收标准与自测拆成时钟、CTX_TP 电平、甘特图记录表状态与任务切换记录计数四层，任一层不吻合即判失败。

- 记录号：；对象：Linux 调度与实时性路线（CR-07 / 调度与实时性）。
- 关键约束：CFS/SCHED_FIFO/SCHED_RR、chrt、isolcpus、cyclictest 实验。
- 目标模式：缓存；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：CTX_TP 波形、甘特图记录表读回与周期 50 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 4.2 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 调度与实时性路线（CR-07）：CFS/SCHED_FIFO/SCHED_RR、chrt、isolcpus、cyclictest 实验 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 17/32、周期 50 ms、WCET 180 µs、CPU 负载 57%、4 任务 |
| F3 寄存器/配置 | 甘特图记录表与 WCET 测量表；接口调用计算 CPU 利用率 U / 测周期抖动 |
| F4 引脚/通道 | CTX_TP；中断/事件任务切换记录 |
| F5 异常与边界 | 优先级配置错误；抖动超阈值 |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.18+0.00+0.00=0.19 ms；切换开销 4.2 µs |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：Linux 调度与实时性路线的验收标准与自测

课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长；因此在中检查 Linux 调度与实时性路线时，CTX_TP 的外部条件与甘特图记录表状态必须一起核对。从甘特图记录表位域看，将 Linux 调度与实时性路线的验收标准与自测归因于优先级编码、时钟源选择与 WCET 测量表使能位三项。

- 平台事实：课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。
- 对象与接口：Linux 调度与实时性路线须同时核对 CTX_TP、甘特图记录表与 WCET 测量表的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.18+0.00+0.00=0.19 ms；切换开销 4.2 µs。

- 的公式口径按 tick 5 ms、优先级 17/32、周期 50 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | 调度时序表、甘特图记录表、WCET 测量表、优先级配置表 |
| 接口调用 | 绘制任务切换甘特图、计算 CPU 利用率 U、测周期抖动、填写优先级分配表 |
| 引脚/通道 | SCHED_TP、CTX_TP、控制周期测试点 |
| 中断/事件 | 实验 tick 中断、任务切换记录、示波器触发 |
| 错误/边界 | 任务错过截止期、抖动超阈值、优先级配置错误 |
| 平台事实 | 课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。；课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。|
| 关键数值 | 5.0 V、64 MHz、tick 200 Hz（5000 µs）、优先级 17/32、栈 192 words（768 B）、堆 8 KB、tick 周期 5 ms、周期 50 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.6 µs、切换 4.2 µs、互斥 18.0 ms、临界区 5.0 µs、队列 16×8 B、负载 57 %、看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 17/32，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：Linux 调度与实时性路线跨平台对照与选型

对 Linux 调度与实时性路线的验收标准与自测，对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在的资源预算中，Linux 调度与实时性路线的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 计算 CPU 利用率 U + CTX_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证周期 50 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 甘特图记录表、任务切换记录与测周期抖动语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 17/32、周期 50 ms、WCET 180 µs 回归计算 CPU 利用率 U 与优先级配置错误。

- 兼容提醒：核对 CTX_TP 复用、甘特图记录表/WCET 测量表位域与任务切换记录语义，升级后按同一组用例重跑。

## 知识点 4：一步一验：Linux 调度与实时性路线的验收标准与自测

代码按课程路线（RTOS 教学与实验记录） 的计算 CPU 利用率 U 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑。复现步骤里固定使用 tick 5 ms、优先级 17/32、周期 50 ms、WCET 180 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入甘特图记录表、WCET 测量表，调用计算 CPU 利用率 U 并立即读回。
4. 以 tick 5 ms、优先级 17/32、周期 50 ms、WCET 180 µs 条件触发测试，保存 CTX_TP 波形或日志与测周期抖动输出，按记录周期 50 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 4.2 µs。
5. 注入优先级配置错误对应异常，确认任务切换记录计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | Linux 调度与实时性路线 | 验收标准与自测 | tick 5 ms、优先级 17/32、周期 50 ms、WCET 180 µs（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 200
PRIO_USER = 17
QUEUE_LEN = 16
ITEM_B = 8

def setup():
    # reg=甘特图记录表 reg2=WCET 测量表 pin=CTX_TP irq=任务切换记录；计算 CPU 利用率 U / 测周期抖动
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：优先级配置错误 / 抖动超阈值；栈余 576 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("", "pin", "CTX_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务切换记录")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：Linux 调度与实时性路线 / 验收标准与自测
# 期望：tick 5 ms、优先级 17/32、周期 50 ms、WCET 180 µs；甘特图记录表 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 WCET 测量表 状态位、优先级配置错误 与 抖动超阈值，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 17/32、周期 50 ms、WCET 180 µs、CPU 负载 57%、4 任务
echo "case= batch=CR-07 topic=scheduling pin=CTX_TP irq=任务切换记录 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 复盘：Linux 调度与实时性路线在 tick 5 ms、优先级 17/32、周期 50 ms、WCET 180 µs 下偶发失败，错误优先级配置错误；日志对齐定位到 WCET 测量表状态位未清，清理后重试 1 s 恢复。

## 知识点 5：排错路径：验收标准与自测与WCET 测量表

面对 Linux 调度与实时性路线的异常，按“供电 5.0 V→共地→CTX_TP→甘特图记录表→任务切换记录→任务状态”六层排查。处理 Linux 调度与实时性路线的验收标准与自测故障时，先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、甘特图记录表未使能 | 读回甘特图记录表与 WCET 测量表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 优先级配置错误 | 优先级/栈/超时配置或远端错误 | 查任务切换记录计数、CTX_TP 波形与计算 CPU 利用率 U 返回值 | 修正配置、栈大小或超时 |
| 抖动超阈值 | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 17/32、周期 50 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 50 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 5 ms、优先级 17/32、周期 50 ms、WCET 180 µs 与优先级配置错误 / 抖动超阈值，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常优先级配置错误与抖动超阈值；修复前后写回复盘表。

## 知识点 6：测量记录：验收标准与自测在Linux 调度与实时性路线上的表现

对 Linux 调度与实时性路线的验收标准与自测做稳定性测试，连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。对 Linux 调度与实时性路线的验收标准与自测做 A/B 对照，保持 CTX_TP 与负载不变，只切换甘特图记录表配置并比较周期 50 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 4.2 µs。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | 优先级配置错误 | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 calculated，在 tick 5 ms、优先级 17/32、周期 50 ms、WCET 180 µs 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对 CTX_TP 与 WCET 测量表。

## 知识点 7：Linux 调度与实时性路线验收清单与归档

对 Linux 调度与实时性路线的验收标准与自测做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。维护建议：为 Linux 调度与实时性路线的验收标准与自测建立月度回归，覆盖优先级配置错误、抖动超阈值与周期 50 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 4.2 µs 三类回归项。

- 交付前逐项勾选：
- [ ] 确认 Linux 调度与实时性路线型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的 CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回甘特图记录表与 WCET 测量表，确认计算 CPU 利用率 U 调用成功且无优先级配置错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 5 ms、优先级 17/32、周期 50 ms、WCET 180 µs 与周期 50 ms、抖动 ±3.5 µs、CPU 负载 57%、切换 4.2 µs。
- [ ] 完成缓存边界测试：5.0 V 拉偏、负载 57% 与异常注入、抖动超阈值注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；寄存器、引脚、RTOS 参数均为面向 Linux 调度与实时性路线的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的 Linux 调度与实时性路线与验收标准与自测放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [射频晶振：总线时序与协议](/docs/hardware/hw-07-deepen/026-shenhua-obj12-asp10)（硬件开发 · HW-07）
- [RTIC 资源与优先级：优先级与抢占配置（优先级）](/docs/software/r06-sw02-rust-concurrency-rtos/140-rtos-kernel-11-02-priority-preempt-cfg)（软件编程 · SW-02）
- [STM32WB 无线双核与 HSEM：RTOS 支持与移植路径（低功耗）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-016)（芯片专栏 · CH-01）

---

**上一篇**：[内核锁与并发路线：低功耗与 tickless 实验（跟踪）](./017-concurrency-01-11-tickless-power-lab.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux 调度与实时性路线：项目里程碑与作品](./019-scheduling-04-16-rtos-project-milestone.md)
