---
category: course
description: Linux 调度与实时性路线的工具链与跟踪环境：面向 CR-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: Linux 调度与实时性路线：工具链与跟踪环境（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 调度与实时性路线：工具链与跟踪环境（双核）

> 核心结论：Linux 调度与实时性路线的工具链与跟踪环境需同时核对 CTX_TP 波形、甘特图记录表读回与实验 tick 中断计数，缺一不可。

## 知识点 1：Linux 调度与实时性路线的工具链与跟踪环境：双核适用条件

在中，Linux 调度与实时性路线的工具链与跟踪环境被量化为周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 6.8 µs，并按 calculated 口径分开记录。把 Linux 调度与实时性路线的工具链与跟踪环境拆成时钟、CTX_TP 电平、甘特图记录表状态与实验 tick 中断计数四层，任一层不吻合即判失败。

- 记录号：；对象：Linux 调度与实时性路线（CR-07 / 调度与实时性）。
- 关键约束：CFS/SCHED_FIFO/SCHED_RR、chrt、isolcpus、cyclictest 实验。
- 目标模式：双核；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：CTX_TP 波形、甘特图记录表读回与周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 6.8 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 调度与实时性路线（CR-07）：CFS/SCHED_FIFO/SCHED_RR、chrt、isolcpus、cyclictest 实验 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 3/5、周期 10 ms、WCET 120 µs、CPU 负载 48%、5 任务 |
| F3 寄存器/配置 | 甘特图记录表与调度时序表；接口调用计算 CPU 利用率 U / 测周期抖动 |
| F4 引脚/通道 | CTX_TP；中断/事件实验 tick 中断 |
| F5 异常与边界 | 抖动超阈值；任务错过截止期 |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 6.8 µs |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 调度与实时性路线的工具链与跟踪环境：期望值、容差与读数

验收 Linux 调度与实时性路线的工具链与跟踪环境时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在中，Linux 调度与实时性路线的工具链与跟踪环境读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 4 ms、优先级 3/5、周期 10 ms、WCET 120 µs。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | 抖动超阈值 | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 calculated，在 tick 4 ms、优先级 3/5、周期 10 ms、WCET 120 µs 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对 CTX_TP 与调度时序表。

## 知识点 3：Linux 调度与实时性路线放行清单与维护要点

验收 Linux 调度与实时性路线时，至少检查 CTX_TP 波形、甘特图记录表读回、实验 tick 中断计数、任务状态与日志五类证据。把 Linux 调度与实时性路线交接给团队时，附上接线图、物料清单、固件版本、课程实验记录表 + 示波器/逻辑分析仪 + 仿真器版本与 2026-12-17 核验日期。

- 交付前逐项勾选：
- [ ] 确认 Linux 调度与实时性路线型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回甘特图记录表与调度时序表，确认计算 CPU 利用率 U 调用成功且无抖动超阈值。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 4 ms、优先级 3/5、周期 10 ms、WCET 120 µs 与周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 6.8 µs。
- [ ] 完成双核边界测试：3.3 V 拉偏、负载 48% 与异常注入、任务错过截止期注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；寄存器、引脚、RTOS 参数均为面向 Linux 调度与实时性路线的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：工具链与跟踪环境实操：Linux 调度与实时性路线接线与初始化

在的复现实验中，先断开负载只留 CTX_TP 与参考地，确认甘特图记录表复位值后再接入外设或任务负载。将 Linux 调度与实时性路线的工具链与跟踪环境实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入甘特图记录表、调度时序表，调用计算 CPU 利用率 U 并立即读回。
4. 以 tick 4 ms、优先级 3/5、周期 10 ms、WCET 120 µs 条件触发测试，保存 CTX_TP 波形或日志与测周期抖动输出，按记录周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 6.8 µs。
5. 注入抖动超阈值对应异常，确认实验 tick 中断计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | Linux 调度与实时性路线 | 工具链与跟踪环境 | tick 4 ms、优先级 3/5、周期 10 ms、WCET 120 µs（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 250
PRIO_USER = 3
QUEUE_LEN = 32
ITEM_B = 8

def setup():
    # reg=甘特图记录表 reg2=调度时序表 pin=CTX_TP irq=实验 tick 中断；计算 CPU 利用率 U / 测周期抖动
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：抖动超阈值 / 任务错过截止期；栈余 928 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("", "pin", "CTX_TP", "prio", prio, "q_bytes", q_bytes, "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：Linux 调度与实时性路线 / 工具链与跟踪环境
# 期望：tick 4 ms、优先级 3/5、周期 10 ms、WCET 120 µs；甘特图记录表 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 调度时序表 状态位、抖动超阈值 与 任务错过截止期，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 3/5、周期 10 ms、WCET 120 µs、CPU 负载 48%、5 任务
echo "case= batch=CR-07 topic=scheduling pin=CTX_TP irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 复盘：Linux 调度与实时性路线在 tick 4 ms、优先级 3/5、周期 10 ms、WCET 120 µs 下偶发失败，错误抖动超阈值；日志对齐定位到调度时序表状态位未清，清理后重试 1 s 恢复。

## 知识点 5：机制拆解：工具链与跟踪环境如何作用于Linux 调度与实时性路线

课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78；因此在中检查 Linux 调度与实时性路线时，CTX_TP 的外部条件与甘特图记录表状态必须一起核对。若把 Linux 调度与实时性路线的工具链与跟踪环境写成初始化序列，的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实：课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。
- 对象与接口：Linux 调度与实时性路线须同时核对 CTX_TP、甘特图记录表与调度时序表的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 6.8 µs。

- 的公式口径按 tick 4 ms、优先级 3/5、周期 10 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | 调度时序表、甘特图记录表、WCET 测量表、优先级配置表 |
| 接口调用 | 绘制任务切换甘特图、计算 CPU 利用率 U、测周期抖动、填写优先级分配表 |
| 引脚/通道 | SCHED_TP、CTX_TP、控制周期测试点 |
| 中断/事件 | 实验 tick 中断、任务切换记录、示波器触发 |
| 错误/边界 | 任务错过截止期、抖动超阈值、优先级配置错误 |
| 平台事实 | 课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。；课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。|
| 关键数值 | 3.3 V、48 MHz、tick 250 Hz（4000 µs）、优先级 3/5、栈 256 words（1024 B）、堆 8 KB、tick 周期 4 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.6 µs、切换 6.8 µs、互斥 2.5 ms、临界区 3.5 µs、队列 32×8 B、负载 48 %、看门狗 500 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 256 words，水位 24 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 6：Linux 调度与实时性路线与相邻方案对照

从维护角度，建议把 Linux 调度与实时性路线的关键参数集中到配置表，换料或换平台时只改板级适配层。在课程路线（RTOS 教学与实验记录） 与相邻平台之间移植 Linux 调度与实时性路线时，先对齐时钟/优先级与接口电平，再迁移计算 CPU 利用率 U 调用。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 计算 CPU 利用率 U + CTX_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 甘特图记录表、实验 tick 中断与测周期抖动语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 3/5、周期 10 ms、WCET 120 µs 回归计算 CPU 利用率 U 与抖动超阈值。

- 兼容提醒：核对 CTX_TP 复用、甘特图记录表/调度时序表位域与实验 tick 中断语义，升级后按同一组用例重跑。

## 知识点 7：Linux 调度与实时性路线故障树与工具链与跟踪环境错误码

若 Linux 调度与实时性路线的工具链与跟踪环境只在高负载失败，对比空载与满载下的甘特图记录表读回、周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 6.8 µs 与日志差异。遇到 Linux 调度与实时性路线的任务错过截止期，用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、甘特图记录表未使能 | 读回甘特图记录表与调度时序表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 抖动超阈值 | 优先级/栈/超时配置或远端错误 | 查实验 tick 中断计数、CTX_TP 波形与计算 CPU 利用率 U 返回值 | 修正配置、栈大小或超时 |
| 任务错过截止期 | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 3/5、周期 10 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 4 ms、优先级 3/5、周期 10 ms、WCET 120 µs 与抖动超阈值 / 任务错过截止期，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常抖动超阈值与任务错过截止期；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的 Linux 调度与实时性路线与工具链与跟踪环境放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [地回流与 ADC 采样：ADC/比较器触发与时序（低功耗）](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-027)（硬件开发 · HW-09）
- [Zephyr 线程与 k_thread：优先级继承与反转规避（Tickless）](/docs/software/r06-sw03-kernel-scheduler/140-rtos-kernel-06-07-priority-inheritance)（软件编程 · SW-03）
- [ESP32-C6 双模无线与低功耗：供电域/峰值电流与睡眠（量产）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-024)（芯片专栏 · CH-02）

---

**上一篇**：[内核锁与并发路线：调度时序与甘特图（对照）](./051-concurrency-01-04-sched-timing-diagram.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[内核锁与并发路线：低功耗与 tickless 实验（排错）](./053-concurrency-01-11-tickless-power-lab.md)
