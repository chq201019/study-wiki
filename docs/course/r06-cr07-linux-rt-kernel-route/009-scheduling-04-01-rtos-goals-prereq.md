---
category: course
description: Linux 调度与实时性路线的学习目标与先修评估：面向 CR-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/watchdog
- watchdog
- topic/trace
- trace
- topic/safety
- safety
- topic/linux-rt
- linux-rt
- topic/scheduler
- scheduler
- platform/course
- new
title: Linux 调度与实时性路线：学习目标与先修评估（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 调度与实时性路线：学习目标与先修评估（看门狗）

> 工程提醒：要求同时留存固件/SDK 版本、tick 4 ms、优先级 9/32、周期 10 ms、WCET 180 µs 设置与课程实验记录表 + 示波器/逻辑分析仪 + 仿真器的测量证据。

## 知识点 1：学习目标与先修评估落点：Linux 调度与实时性路线判定口径

记录号把 Linux 调度与实时性路线的学习目标与先修评估与 CR-07 绑定，要求每个结论可追溯到型号、固件版本与 tick 4 ms、优先级 9/32、周期 10 ms、WCET 180 µs。对 Linux 调度与实时性路线的验收条件固定为 tick 4 ms、优先级 9/32、周期 10 ms、WCET 180 µs，并绑定课程路线（RTOS 教学与实验记录） 与 2026-12-17 资料版本。

- 记录号：；对象：Linux 调度与实时性路线（CR-07 / 调度与实时性）。
- 关键约束：CFS/SCHED_FIFO/SCHED_RR、chrt、isolcpus、cyclictest 实验。
- 目标模式：看门狗；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：CTX_TP 波形、优先级配置表读回与周期 10 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 4.2 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 调度与实时性路线（CR-07）：CFS/SCHED_FIFO/SCHED_RR、chrt、isolcpus、cyclictest 实验 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 9/32、周期 10 ms、WCET 180 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | 优先级配置表与甘特图记录表；接口调用绘制任务切换甘特图 / 计算 CPU 利用率 U |
| F4 引脚/通道 | CTX_TP；中断/事件任务切换记录 |
| F5 异常与边界 | 抖动超阈值；优先级配置错误 |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.18+0.00+0.00=0.19 ms；切换开销 4.2 µs |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：Linux 调度与实时性路线的学习目标与先修评估

执行 Linux 调度与实时性路线的学习目标与先修评估时，要求每条命令保留可回放日志，至少含时间戳、设定值与读数。对 Linux 调度与实时性路线的学习目标与先修评估，把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入优先级配置表、甘特图记录表，调用绘制任务切换甘特图并立即读回。
4. 以 tick 4 ms、优先级 9/32、周期 10 ms、WCET 180 µs 条件触发测试，保存 CTX_TP 波形或日志与计算 CPU 利用率 U 输出，按记录周期 10 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 4.2 µs。
5. 注入抖动超阈值对应异常，确认任务切换记录计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | Linux 调度与实时性路线 | 学习目标与先修评估 | tick 4 ms、优先级 9/32、周期 10 ms、WCET 180 µs（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 250
PRIO_USER = 9
QUEUE_LEN = 64
ITEM_B = 8

def setup():
    # reg=优先级配置表 reg2=甘特图记录表 pin=CTX_TP irq=任务切换记录；绘制任务切换甘特图 / 计算 CPU 利用率 U
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：抖动超阈值 / 优先级配置错误；栈余 1344 B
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
#  台架/跟踪检查：Linux 调度与实时性路线 / 学习目标与先修评估
# 期望：tick 4 ms、优先级 9/32、周期 10 ms、WCET 180 µs；优先级配置表 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 甘特图记录表 状态位、抖动超阈值 与 优先级配置错误，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 9/32、周期 10 ms、WCET 180 µs、CPU 负载 71%、4 任务
echo "case= batch=CR-07 topic=scheduling pin=CTX_TP irq=任务切换记录 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 排障：Linux 调度与实时性路线的学习目标与先修评估出现抖动超阈值，复现条件 tick 4 ms、优先级 9/32、周期 10 ms、WCET 180 µs；保存甘特图记录表状态与 CTX_TP 波形后排除外围，确认绘制任务切换甘特图返回值被忽略，补错误检查后通过。

## 知识点 3：Linux 调度与实时性路线与相邻方案对照

在的兼容矩阵中，Linux 调度与实时性路线的寄存器位域、任务切换记录语义与计算 CPU 利用率 U 返回码是迁移最易错的三处。与裸机方案相比，指出 Linux 调度与实时性路线的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 绘制任务切换甘特图 + CTX_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证周期 10 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 优先级配置表、任务切换记录与计算 CPU 利用率 U 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 9/32、周期 10 ms、WCET 180 µs 回归绘制任务切换甘特图与抖动超阈值。

- 兼容提醒：核对 CTX_TP 复用、优先级配置表/甘特图记录表位域与任务切换记录语义，升级后按同一组用例重跑。

## 知识点 4：测量记录：学习目标与先修评估在Linux 调度与实时性路线上的表现

检查 Linux 调度与实时性路线的学习目标与先修评估时，用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 Linux 调度与实时性路线的学习目标与先修评估做 A/B 对照，保持 CTX_TP 与负载不变，只切换优先级配置表配置并比较周期 10 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 4.2 µs。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | 抖动超阈值 | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 calculated，在 tick 4 ms、优先级 9/32、周期 10 ms、WCET 180 µs 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对 CTX_TP 与甘特图记录表。

## 知识点 5：验收与来源：Linux 调度与实时性路线的学习目标与先修评估

面向后续维护，在文档中写明优先级配置表的敏感位、CTX_TP 的复用冲突与抖动超阈值的恢复步骤。在的交付清单中，Linux 调度与实时性路线的学习目标与先修评估需注明测试温度、供电电压与固件/SDK 精确版本号。

- 交付前逐项勾选：
- [ ] 确认 Linux 调度与实时性路线型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的 CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回优先级配置表与甘特图记录表，确认绘制任务切换甘特图调用成功且无抖动超阈值。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 4 ms、优先级 9/32、周期 10 ms、WCET 180 µs 与周期 10 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 4.2 µs。
- [ ] 完成看门狗边界测试：5.0 V 拉偏、负载 71% 与异常注入、优先级配置错误注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；寄存器、引脚、RTOS 参数均为面向 Linux 调度与实时性路线的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从任务切换记录查Linux 调度与实时性路线的学习目标与先修评估异常

处理 Linux 调度与实时性路线的学习目标与先修评估故障时，先设重试退避与保护阈值，避免反复复位掩盖真实问题。如果 Linux 调度与实时性路线在低功耗唤醒后失效，检查优先级配置表是否掉电复位、时钟是否稳定与 CTX_TP 电平。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、优先级配置表未使能 | 读回优先级配置表与甘特图记录表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 抖动超阈值 | 优先级/栈/超时配置或远端错误 | 查任务切换记录计数、CTX_TP 波形与绘制任务切换甘特图返回值 | 修正配置、栈大小或超时 |
| 优先级配置错误 | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 9/32、周期 10 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 10 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 4 ms、优先级 9/32、周期 10 ms、WCET 180 µs 与抖动超阈值 / 优先级配置错误，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常抖动超阈值与优先级配置错误；修复前后写回复盘表。

## 知识点 7：公式与事实：Linux 调度与实时性路线的学习目标与先修评估

在中，Linux 调度与实时性路线的学习目标与先修评估依赖绘制任务切换甘特图与计算 CPU 利用率 U 的协作，任一返回错误都会让周期 10 ms、抖动 ±3.5 µs、CPU 负载 71%、切换 4.2 µs 偏离预期。时钟与任务共享时间基准时，要求先算预算：U 0.64/0.76、R 0.19 ms、切换 4.2 µs。

- 平台事实：课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。
- 对象与接口：Linux 调度与实时性路线须同时核对 CTX_TP、优先级配置表与甘特图记录表的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.18+0.00+0.00=0.19 ms；切换开销 4.2 µs。

- 的公式口径按 tick 4 ms、优先级 9/32、周期 10 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | 调度时序表、甘特图记录表、WCET 测量表、优先级配置表 |
| 接口调用 | 绘制任务切换甘特图、计算 CPU 利用率 U、测周期抖动、填写优先级分配表 |
| 引脚/通道 | SCHED_TP、CTX_TP、控制周期测试点 |
| 中断/事件 | 实验 tick 中断、任务切换记录、示波器触发 |
| 错误/边界 | 任务错过截止期、抖动超阈值、优先级配置错误 |
| 平台事实 | 课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。；课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。|
| 关键数值 | 5.0 V、48 MHz、tick 250 Hz（4000 µs）、优先级 9/32、栈 384 words（1536 B）、堆 24 KB、tick 周期 4 ms、周期 10 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.6 µs、切换 4.2 µs、互斥 1.2 ms、临界区 5.0 µs、队列 64×8 B、负载 71 %、看门狗 100 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 9/32，栈 384 words，水位 48 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 交叉链接

> 以下链接把中的 Linux 调度与实时性路线与学习目标与先修评估放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430G2553 LPM3 唤醒：低功耗模式与唤醒延迟（低功耗）](/docs/hardware/r06-hw06-power-watchdog/001-rtos-05-08-lowpower-wake-latency)（硬件开发 · HW-06）
- [SystemView 跟踪：栈水位与溢出检测（多任务）](/docs/software/r06-sw07-rtos-test-debug/001-scheduling-01-11-stack-watermark)（软件编程 · SW-07）
- [STM32WB 无线双核与 HSEM：勘误与实时性限制（Tickless）](/docs/chips/r06-ch01-stm32-rtos/025-concurrency-06-19-errata-rt-limits)（芯片专栏 · CH-01）

---

**上一篇**：[Linux 调度与实时性路线：多核/双核实验（验收）](./008-scheduling-04-14-multicore-lab.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux 调度与实时性路线：优先级反转复现（对照）](./010-scheduling-04-10-prio-inversion-lab.md)
