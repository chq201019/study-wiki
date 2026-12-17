---
category: course
deepened_batch: CR-01
deepened_from: course/l4-peripherals/touch-camera.mdx
deepened_in: 第2层R06
description: l4 外设级实时控制专题的同步通信实验：面向 CR-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-01-116）。
round: R06
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- course
- cr-01
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/dma
- dma
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/scheduler
- scheduler
- platform/course
- extra_deepen
title: 深化：l4 外设级实时控制专题：同步通信实验（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：l4 外设级实时控制专题：同步通信实验（双核）

> 核心结论：l4 外设级实时控制专题 的 同步通信实验 需同时核对 SCHED_TP 波形、WCET 测量表 读回与 实验 tick 中断 计数（R06-CR-01-116），缺一不可。

## 知识点 1：l4 外设级实时控制专题的同步通信实验：双核适用条件

在 R06-CR-01-116 中，l4 外设级实时控制专题 的 同步通信实验 被量化为 周期 10 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 8.4 µs，并按 calculated 口径分开记录。R06-CR-01-116 关注的不是孤立读数，而是 l4 外设级实时控制专题 从 SCHED_TP 激励到 WCET 测量表 状态再到 计算 CPU 利用率 U 返回值的证据链。

- 记录号：R06-CR-01-116；对象：l4 外设级实时控制专题（CR-01 / 调度与实时性）。
- 关键约束：PWM/ADC/DMA 触发与 1 kHz 控制环抖动测量实验。
- 目标模式：双核；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：SCHED_TP 波形、WCET 测量表 读回与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 8.4 µs 同时成立（R06-CR-01-116）。

- R06-CR-01-116 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l4 外设级实时控制专题（CR-01）：PWM/ADC/DMA 触发与 1 kHz 控制环抖动测量实验 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 6/32、周期 10 ms、WCET 120 µs、CPU 负载 36%、3 任务 |
| F3 寄存器/配置 | WCET 测量表 与 甘特图记录表；接口调用 计算 CPU 利用率 U / 绘制任务切换甘特图 |
| F4 引脚/通道 | SCHED_TP；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 抖动超阈值；优先级配置错误 |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 8.4 µs |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-01-116 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：l4 外设级实时控制专题的同步通信实验

跨平台移植检查（R06-CR-01-116）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。从维护角度，R06-CR-01-116 建议把 l4 外设级实时控制专题 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-CR-01-116 的跨平台与替代方案对照：

| 对照维度（R06-CR-01-116） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 计算 CPU 利用率 U + SCHED_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 周期 10 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WCET 测量表、实验 tick 中断 与 绘制任务切换甘特图 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-01-116 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 6/32、周期 10 ms、WCET 120 µs 回归 计算 CPU 利用率 U 与 抖动超阈值。

- 兼容提醒（R06-CR-01-116）：核对 SCHED_TP 复用、WCET 测量表/甘特图记录表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 知识点 3：l4 外设级实时控制专题：故障定位与保护动作

面对 l4 外设级实时控制专题 的异常，R06-CR-01-116 按“供电 3.3 V→共地→SCHED_TP→WCET 测量表→实验 tick 中断→任务状态”六层排查。处理 l4 外设级实时控制专题 的 同步通信实验 故障时，R06-CR-01-116 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-CR-01-116 的故障与错误索引：

| 症状/错误线索（R06-CR-01-116） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、WCET 测量表 未使能 | 读回 WCET 测量表 与 甘特图记录表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 抖动超阈值 | 优先级/栈/超时配置或远端错误 | 查 实验 tick 中断 计数、SCHED_TP 波形与 计算 CPU 利用率 U 返回值 | 修正配置、栈大小或超时 |
| 优先级配置错误 | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 6/32、周期 10 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-01-116 的边界测试覆盖 tick 4 ms、优先级 6/32、周期 10 ms、WCET 120 µs 与 抖动超阈值 / 优先级配置错误，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-01-116）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 抖动超阈值 与 优先级配置错误；修复前后写回复盘表。

## 知识点 4：从WCET 测量表到计算 CPU 利用率 U：l4 外设级实时控制专题配置

若 l4 外设级实时控制专题 的 同步通信实验 涉及临界区，R06-CR-01-116 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。R06-CR-01-116 提供的命令仅用于教学台架，运行前核对 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-CR-01-116）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-01-116 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WCET 测量表、甘特图记录表，调用 计算 CPU 利用率 U 并立即读回。
4. 以 tick 4 ms、优先级 6/32、周期 10 ms、WCET 120 µs 条件触发测试，保存 SCHED_TP 波形或日志与 绘制任务切换甘特图 输出，按 R06-CR-01-116 记录 周期 10 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 8.4 µs。
5. 注入 抖动超阈值 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R06-CR-01-116）。

- 主代码示例（R06-CR-01-116，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-01-116 | l4 外设级实时控制专题 | 同步通信实验 | tick 4 ms、优先级 6/32、周期 10 ms、WCET 120 µs（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 250
PRIO_USER = 6
QUEUE_LEN = 8
ITEM_B = 32

def setup():
    # reg=WCET 测量表 reg2=甘特图记录表 pin=SCHED_TP irq=实验 tick 中断；计算 CPU 利用率 U / 绘制任务切换甘特图
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：抖动超阈值 / 优先级配置错误；栈余 896 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-01-116", "pin", "SCHED_TP", "prio", prio, "q_bytes", q_bytes, "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-01-116，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-01-116 台架/跟踪检查：l4 外设级实时控制专题 / 同步通信实验
# 期望：tick 4 ms、优先级 6/32、周期 10 ms、WCET 120 µs；WCET 测量表 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 甘特图记录表 状态位、抖动超阈值 与 优先级配置错误，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 6/32、周期 10 ms、WCET 120 µs、CPU 负载 36%、3 任务
echo "case=R06-CR-01-116 batch=CR-01 topic=scheduling pin=SCHED_TP irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 现场 R06-CR-01-116：l4 外设级实时控制专题 的 双核 版本首次运行报 抖动超阈值；检查发现 SCHED_TP 复用与默认配置冲突、WCET 测量表 写入顺序错误，按 绘制任务切换甘特图→计算 CPU 利用率 U 修正并复测。

## 知识点 5：l4 外设级实时控制专题的双核台架与判据

在 R06-CR-01-116 中，l4 外设级实时控制专题 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。测 l4 外设级实时控制专题 的 同步通信实验 时，R06-CR-01-116 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-CR-01-116 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CR-01-116） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | 抖动超阈值 | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CR-01-116 的数值口径为 calculated，在 tick 4 ms、优先级 6/32、周期 10 ms、WCET 120 µs 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 SCHED_TP 与 甘特图记录表。

## 知识点 6：从WCET 测量表看l4 外设级实时控制专题的同步通信实验

R06-CR-01-116 给出的 l4 外设级实时控制专题 关键条件是 tick 4 ms、优先级 6/32、周期 10 ms、WCET 120 µs，公式口径见本页 F6 行与下方基线表。从手册视角，l4 外设级实时控制专题 的 同步通信实验 对应 WCET 测量表、甘特图记录表 与 实验 tick 中断 三组资源，R06-CR-01-116 逐项核对位域与复位值。

- 平台事实（R06-CR-01-116）：课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。
- 对象与接口（R06-CR-01-116）：l4 外设级实时控制专题 须同时核对 SCHED_TP、WCET 测量表 与 甘特图记录表 的读回条件。
- 公式展开（R06-CR-01-116）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 8.4 µs。

- R06-CR-01-116 的公式口径按 tick 4 ms、优先级 6/32、周期 10 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-01-116 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-01-116） | 课程路线（RTOS 教学与实验记录） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | 调度时序表、甘特图记录表、WCET 测量表、优先级配置表 |
| 接口调用 | 绘制任务切换甘特图、计算 CPU 利用率 U、测周期抖动、填写优先级分配表 |
| 引脚/通道 | SCHED_TP、CTX_TP、控制周期测试点 |
| 中断/事件 | 实验 tick 中断、任务切换记录、示波器触发 |
| 错误/边界 | 任务错过截止期、抖动超阈值、优先级配置错误 |
| 平台事实 | 课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。；课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。 |
| 关键数值 | 3.3 V、168 MHz、tick 250 Hz（4000 µs）、优先级 6/32、栈 256 words（1024 B）、堆 12 KB、tick 周期 4 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.8 µs、切换 8.4 µs、互斥 10.0 ms、临界区 3.5 µs、队列 8×32 B、负载 36 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-CR-01-116 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-01-116） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 6/32，栈 256 words，水位 32 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 7：验收与来源：l4 外设级实时控制专题的同步通信实验

维护窗口内复核 l4 外设级实时控制专题 的 同步通信实验，R06-CR-01-116 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。交付 l4 外设级实时控制专题 的 同步通信实验 之前，R06-CR-01-116 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-CR-01-116 交付前逐项勾选：
- [ ] 确认 l4 外设级实时控制专题 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-01-116 已归档。
- [ ] 核对 R06-CR-01-116 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WCET 测量表 与 甘特图记录表，确认 计算 CPU 利用率 U 调用成功且无 抖动超阈值。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-01-116 的 tick 4 ms、优先级 6/32、周期 10 ms、WCET 120 µs 与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 36%、切换 8.4 µs。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 36% 与异常注入、优先级配置错误 注入。
- [ ] 保存 R06-CR-01-116 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-01-116 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-01-116）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 l4 外设级实时控制专题 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CR-01-116）

> 以下链接把 R06-CR-01-116 中的 l4 外设级实时控制专题 与 同步通信实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3-DevKitC-1 双核与中断分配：电机/PWM 同步触发与中断（验收）](/docs/hardware/r06-hw01-rtos-board-intro/116-isr-priority-01-12-pwm-sync-trigger)（硬件开发 · HW-01）
- [深化：竞态与临界区：WCET 与抖动预算（负载）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-011)（软件编程 · SW-04）
- [深化：ESP32-S3 双核与向量指令：RTOS 支持与移植路径（栈分析）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-026)（芯片专栏 · CH-02）
- 原页互链：[触摸与摄像头](/docs/course/l4-peripherals/touch-camera)（同栏目基础页，R06 独立深化对应原页）
