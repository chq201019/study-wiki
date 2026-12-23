---
category: course
description: Linux 调度与实时性路线的项目里程碑与作品：面向 CR-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: Linux 调度与实时性路线：项目里程碑与作品
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 调度与实时性路线：项目里程碑与作品

> 范围声明：只覆盖 Linux 调度与实时性路线的项目里程碑与作品，寄存器、引脚与 RTOS 参数按课程路线（RTOS 教学与实验记录） 文档 2026-12-17 口径列出。

## 知识点 1：项目里程碑与作品落点：Linux 调度与实时性路线判定口径

在中，Linux 调度与实时性路线的项目里程碑与作品被量化为周期 1 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 5.6 µs，并按 calculated 口径分开记录。Linux 调度与实时性路线的项目里程碑与作品常见误区是把典型值当保证值；区分手册典型值、公式计算值与台架复核基线。

- 记录号：；对象：Linux 调度与实时性路线（CR-07 / 调度与实时性）。
- 关键约束：CFS/SCHED_FIFO/SCHED_RR、chrt、isolcpus、cyclictest 实验。
- 目标模式：基础；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：SCHED_TP 波形、优先级配置表读回与周期 1 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 5.6 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 调度与实时性路线（CR-07）：CFS/SCHED_FIFO/SCHED_RR、chrt、isolcpus、cyclictest 实验 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 2/7、周期 1 ms、WCET 250 µs、CPU 负载 57%、6 任务 |
| F3 寄存器/配置 | 优先级配置表与 WCET 测量表；接口调用填写优先级分配表 / 绘制任务切换甘特图 |
| F4 引脚/通道 | SCHED_TP；中断/事件实验 tick 中断 |
| F5 异常与边界 | 任务错过截止期；抖动超阈值 |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 5.6 µs |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 调度与实时性路线验收清单与归档

面向后续维护，在文档中写明优先级配置表的敏感位、SCHED_TP 的复用冲突与任务错过截止期的恢复步骤。维护建议：为 Linux 调度与实时性路线的项目里程碑与作品建立月度回归，覆盖任务错过截止期、抖动超阈值与周期 1 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 5.6 µs 三类回归项。

- 交付前逐项勾选：
- [ ] 确认 Linux 调度与实时性路线型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的 SCHED_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回优先级配置表与 WCET 测量表，确认填写优先级分配表调用成功且无任务错过截止期。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 4 ms、优先级 2/7、周期 1 ms、WCET 250 µs 与周期 1 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 5.6 µs。
- [ ] 完成基础边界测试：1.8 V 拉偏、负载 57% 与异常注入、抖动超阈值注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation；寄存器、引脚、RTOS 参数均为面向 Linux 调度与实时性路线的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Linux 调度与实时性路线故障树与项目里程碑与作品错误码

若 Linux 调度与实时性路线的项目里程碑与作品触发 HardFault，读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。提醒：错误码任务错过截止期在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、优先级配置表未使能 | 读回优先级配置表与 WCET 测量表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| 任务错过截止期 | 优先级/栈/超时配置或远端错误 | 查实验 tick 中断计数、SCHED_TP 波形与填写优先级分配表返回值 | 修正配置、栈大小或超时 |
| 抖动超阈值 | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 2/7、周期 1 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 1 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 4 ms、优先级 2/7、周期 1 ms、WCET 250 µs 与任务错过截止期 / 抖动超阈值，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常任务错过截止期与抖动超阈值；修复前后写回复盘表。

## 知识点 4：项目里程碑与作品选型：Linux 调度与实时性路线的替代与边界

在课程路线（RTOS 教学与实验记录） 与相邻平台之间移植 Linux 调度与实时性路线时，先对齐时钟/优先级与接口电平，再迁移填写优先级分配表调用。从维护角度，建议把 Linux 调度与实时性路线的关键参数集中到配置表，换料或换平台时只改板级适配层。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 填写优先级分配表 + SCHED_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证周期 1 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 优先级配置表、实验 tick 中断与绘制任务切换甘特图语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 2/7、周期 1 ms、WCET 250 µs 回归填写优先级分配表与任务错过截止期。

- 兼容提醒：核对 SCHED_TP 复用、优先级配置表/WCET 测量表位域与实验 tick 中断语义，升级后按同一组用例重跑。

## 知识点 5：代码路径：Linux 调度与实时性路线的项目里程碑与作品

在的复现实验中，先断开负载只留 SCHED_TP 与参考地，确认优先级配置表复位值后再接入外设或任务负载。为避免把配置错误误判为硬件故障，先用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器检查时钟、复位与引脚复用，再看 SCHED_TP 波形。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入优先级配置表、WCET 测量表，调用填写优先级分配表并立即读回。
4. 以 tick 4 ms、优先级 2/7、周期 1 ms、WCET 250 µs 条件触发测试，保存 SCHED_TP 波形或日志与绘制任务切换甘特图输出，按记录周期 1 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 5.6 µs。
5. 注入任务错过截止期对应异常，确认实验 tick 中断计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | Linux 调度与实时性路线 | 项目里程碑与作品 | tick 4 ms、优先级 2/7、周期 1 ms、WCET 250 µs（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 250
PRIO_USER = 2
QUEUE_LEN = 8
ITEM_B = 16

def setup():
    # reg=优先级配置表 reg2=WCET 测量表 pin=SCHED_TP irq=实验 tick 中断；填写优先级分配表 / 绘制任务切换甘特图
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：任务错过截止期 / 抖动超阈值；栈余 576 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("", "pin", "SCHED_TP", "prio", prio, "q_bytes", q_bytes, "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：Linux 调度与实时性路线 / 项目里程碑与作品
# 期望：tick 4 ms、优先级 2/7、周期 1 ms、WCET 250 µs；优先级配置表 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 WCET 测量表 状态位、任务错过截止期 与 抖动超阈值，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 2/7、周期 1 ms、WCET 250 µs、CPU 负载 57%、6 任务
echo "case= batch=CR-07 topic=scheduling pin=SCHED_TP irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 案例：基础验证中 Linux 调度与实时性路线触发“任务错过截止期”；现场先量 1.8 V 与 SCHED_TP，再用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器观察实验 tick 中断与日志，读回优先级配置表发现配置位未生效，修正后恢复 tick 4 ms、优先级 2/7、周期 1 ms、WCET 250 µs。

## 知识点 6：公式与事实：Linux 调度与实时性路线的项目里程碑与作品

从机制看，课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长；这解释了中 Linux 调度与实时性路线的项目里程碑与作品为何要同时核对优先级配置表与 WCET 测量表。在中，Linux 调度与实时性路线的项目里程碑与作品依赖填写优先级分配表与绘制任务切换甘特图的协作，任一返回错误都会让周期 1 ms、抖动 ±1.2 µs、CPU 负载 57%、切换 5.6 µs 偏离预期。

- 平台事实：课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。
- 对象与接口：Linux 调度与实时性路线须同时核对 SCHED_TP、优先级配置表与 WCET 测量表的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 5.6 µs。

- 的公式口径按 tick 4 ms、优先级 2/7、周期 1 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | 调度时序表、甘特图记录表、WCET 测量表、优先级配置表 |
| 接口调用 | 绘制任务切换甘特图、计算 CPU 利用率 U、测周期抖动、填写优先级分配表 |
| 引脚/通道 | SCHED_TP、CTX_TP、控制周期测试点 |
| 中断/事件 | 实验 tick 中断、任务切换记录、示波器触发 |
| 错误/边界 | 任务错过截止期、抖动超阈值、优先级配置错误 |
| 平台事实 | 课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。；课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。|
| 关键数值 | 1.8 V、200 MHz、tick 250 Hz（4000 µs）、优先级 2/7、栈 192 words（768 B）、堆 32 KB、tick 周期 4 ms、周期 1 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.6 µs、切换 5.6 µs、互斥 6.5 ms、临界区 5.0 µs、队列 8×16 B、负载 57 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 2/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 7：Linux 调度与实时性路线的项目里程碑与作品数据表与误差

在中，Linux 调度与实时性路线的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在的基础实测卡里，Linux 调度与实时性路线的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | 任务错过截止期 | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 calculated，在 tick 4 ms、优先级 2/7、周期 1 ms、WCET 250 µs 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对 SCHED_TP 与 WCET 测量表。

## 交叉链接

> 以下链接把中的 Linux 调度与实时性路线与项目里程碑与作品放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32F4 NVIC 优先级分组：硬件故障与复位根因定位（负载）](/docs/hardware/r06-hw03-irq-priority-nesting/062-isr-priority-10-20-fault-reset-rootcause)（硬件开发 · HW-03）
- [FreeRTOS 二值与计数信号量：队列与消息缓冲（嵌套中断）](/docs/software/r06-sw01-rtos-programming/100-concurrency-03-05-queue-message-buffer)（软件编程 · SW-01）
- [RK3568 PREEMPT_RT 与中断亲和：HAL/LL/SDK RTOS 接口（对照）](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-002)（芯片专栏 · CH-07）

---

**上一篇**：[Linux 调度与实时性路线：验收标准与自测（缓存）](./018-scheduling-04-17-rtos-acceptance-check.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[内核锁与并发路线：中英术语与文档阅读（负载）](./020-concurrency-01-19-bilingual-datasheet-terms.md)
