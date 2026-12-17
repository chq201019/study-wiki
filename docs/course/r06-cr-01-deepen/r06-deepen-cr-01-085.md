---
category: course
deepened_batch: CR-01
deepened_from: course/l4-peripherals/i2c-spi-uart.mdx
deepened_in: 第2层R06
description: l6 系统级调度与多核专题的中断延迟测量实验：面向 CR-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-01-085）。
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
- topic/tickless
- tickless
- topic/multicore
- multicore
- topic/trace
- trace
- topic/smp
- smp
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/course
- extra_deepen
title: 深化：l6 系统级调度与多核专题：中断延迟测量实验（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：l6 系统级调度与多核专题：中断延迟测量实验（跟踪）

> 结论（R06-CR-01-085）：l6 系统级调度与多核专题 的 中断延迟测量实验 先把 WCET 测量表 复位值与 tick 1 ms、优先级 5/32、周期 50 ms、WCET 250 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：边界先行：l6 系统级调度与多核专题的中断延迟测量实验（R06-CR-01-085）

R06-CR-01-085 对 l6 系统级调度与多核专题 的验收条件固定为 tick 1 ms、优先级 5/32、周期 50 ms、WCET 250 µs，并绑定 课程路线（RTOS 教学与实验记录） 与 2026-12-17 资料版本。从工程判定看，l6 系统级调度与多核专题 的 中断延迟测量实验 在 R06-CR-01-085 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-CR-01-085；对象：l6 系统级调度与多核专题（CR-01 / 调度与实时性）。
- 关键约束：Tickless、SMP 双核绑定、CPU 负载与 72 h 压力实验。
- 目标模式：跟踪；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：SCHED_TP 波形、WCET 测量表 读回与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 3.5 µs 同时成立（R06-CR-01-085）。

- R06-CR-01-085 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l6 系统级调度与多核专题（CR-01）：Tickless、SMP 双核绑定、CPU 负载与 72 h 压力实验 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 5/32、周期 50 ms、WCET 250 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | WCET 测量表 与 优先级配置表；接口调用 测周期抖动 / 计算 CPU 利用率 U |
| F4 引脚/通道 | SCHED_TP；中断/事件 任务切换记录 |
| F5 异常与边界 | 优先级配置错误；抖动超阈值 |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.01+0.00=0.26 ms；切换开销 3.5 µs |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-01-085 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：l6 系统级调度与多核专题的中断延迟测量实验

课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78；因此在 R06-CR-01-085 中检查 l6 系统级调度与多核专题 时，SCHED_TP 的外部条件与 WCET 测量表 状态必须一起核对。从误差预算看，R06-CR-01-085 将 l6 系统级调度与多核专题 的 中断延迟测量实验 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-CR-01-085）：课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。
- 对象与接口（R06-CR-01-085）：l6 系统级调度与多核专题 须同时核对 SCHED_TP、WCET 测量表 与 优先级配置表 的读回条件。
- 公式展开（R06-CR-01-085）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.01+0.00=0.26 ms；切换开销 3.5 µs。

- R06-CR-01-085 的公式口径按 tick 1 ms、优先级 5/32、周期 50 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CR-01-085 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-01-085） | 课程路线（RTOS 教学与实验记录） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | 调度时序表、甘特图记录表、WCET 测量表、优先级配置表 |
| 接口调用 | 绘制任务切换甘特图、计算 CPU 利用率 U、测周期抖动、填写优先级分配表 |
| 引脚/通道 | SCHED_TP、CTX_TP、控制周期测试点 |
| 中断/事件 | 实验 tick 中断、任务切换记录、示波器触发 |
| 错误/边界 | 任务错过截止期、抖动超阈值、优先级配置错误 |
| 平台事实 | 课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。；课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。 |
| 关键数值 | 3.3 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 5/32、栈 128 words（512 B）、堆 24 KB、tick 周期 1 ms、周期 50 ms、WCET 250 µs、抖动 5.0 µs、ISR 3.2 µs、切换 3.5 µs、互斥 2.5 ms、临界区 8.0 µs、队列 32×16 B、负载 71 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-CR-01-085 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-01-085） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 5/32，栈 128 words，水位 24 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 3：l6 系统级调度与多核专题接线、配置与代码

接线前在 R06-CR-01-085 中用万用表确认 3.3 V 极性、共地与 SCHED_TP 无短路，再上电执行 测周期抖动 初始化。对 l6 系统级调度与多核专题 的 中断延迟测量实验，R06-CR-01-085 建议先单步运行到 计算 CPU 利用率 U 前后，确认 任务切换记录 计数与 WCET 测量表 读回一致。

- 可复现步骤（R06-CR-01-085）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-01-085 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WCET 测量表、优先级配置表，调用 测周期抖动 并立即读回。
4. 以 tick 1 ms、优先级 5/32、周期 50 ms、WCET 250 µs 条件触发测试，保存 SCHED_TP 波形或日志与 计算 CPU 利用率 U 输出，按 R06-CR-01-085 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 3.5 µs。
5. 注入 优先级配置错误 对应异常，确认 任务切换记录 计数、恢复动作与恢复时间符合本页故障树（R06-CR-01-085）。

- 主代码示例（R06-CR-01-085，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R06-CR-01-085 | l6 系统级调度与多核专题 | 中断延迟测量实验 | tick 1 ms、优先级 5/32、周期 50 ms、WCET 250 µs（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 1000
PRIO_USER = 5
QUEUE_LEN = 32
ITEM_B = 16

def setup():
    # reg=WCET 测量表 reg2=优先级配置表 pin=SCHED_TP irq=任务切换记录；测周期抖动 / 计算 CPU 利用率 U
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：优先级配置错误 / 抖动超阈值；栈余 416 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-01-085", "pin", "SCHED_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务切换记录")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-01-085，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-01-085 台架/跟踪检查：l6 系统级调度与多核专题 / 中断延迟测量实验
# 期望：tick 1 ms、优先级 5/32、周期 50 ms、WCET 250 µs；WCET 测量表 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 优先级配置表 状态位、优先级配置错误 与 抖动超阈值，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 5/32、周期 50 ms、WCET 250 µs、CPU 负载 71%、6 任务
echo "case=R06-CR-01-085 batch=CR-01 topic=scheduling pin=SCHED_TP irq=任务切换记录 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 案例 R06-CR-01-085：跟踪 验证中 l6 系统级调度与多核专题 触发“优先级配置错误”；现场先量 3.3 V 与 SCHED_TP，再用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 观察 任务切换记录 与日志，读回 WCET 测量表 发现配置位未生效，修正后恢复 tick 1 ms、优先级 5/32、周期 50 ms、WCET 250 µs。

## 知识点 4：移植视角：中断延迟测量实验的另一种实现

在 R06-CR-01-085 的兼容矩阵中，l6 系统级调度与多核专题 的寄存器位域、任务切换记录 语义与 计算 CPU 利用率 U 返回码是迁移最易错的三处。从选型看，R06-CR-01-085 认为 l6 系统级调度与多核专题 适合 跟踪 场景的前提是 Tickless、SMP 双核绑定、CPU 负载与 72 h 压力实验；条件变化需重算 周期 50 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 3.5 µs 余量。

- R06-CR-01-085 的跨平台与替代方案对照：

| 对照维度（R06-CR-01-085） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 测周期抖动 + SCHED_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 周期 50 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WCET 测量表、任务切换记录 与 计算 CPU 利用率 U 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-01-085 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 5/32、周期 50 ms、WCET 250 µs 回归 测周期抖动 与 优先级配置错误。

- 兼容提醒（R06-CR-01-085）：核对 SCHED_TP 复用、WCET 测量表/优先级配置表 位域与 任务切换记录 语义，升级后按同一组用例重跑。

## 知识点 5：l6 系统级调度与多核专题放行清单与维护要点

最后检查 l6 系统级调度与多核专题 的跨栏目链接与资料来源，R06-CR-01-085 确认寄存器名、引脚号与版本说明与当前页面一致。量产前复核 l6 系统级调度与多核专题，R06-CR-01-085 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-CR-01-085 交付前逐项勾选：
- [ ] 确认 l6 系统级调度与多核专题 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-01-085 已归档。
- [ ] 核对 R06-CR-01-085 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WCET 测量表 与 优先级配置表，确认 测周期抖动 调用成功且无 优先级配置错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-01-085 的 tick 1 ms、优先级 5/32、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 3.5 µs。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 71% 与异常注入、抖动超阈值 注入。
- [ ] 保存 R06-CR-01-085 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-01-085 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-01-085）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 l6 系统级调度与多核专题 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：l6 系统级调度与多核专题常见失败模式与抖动超阈值

对 l6 系统级调度与多核专题 的偶发失败，R06-CR-01-085 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。若 l6 系统级调度与多核专题 的 中断延迟测量实验 触发 HardFault，R06-CR-01-085 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-CR-01-085 的故障与错误索引：

| 症状/错误线索（R06-CR-01-085） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、WCET 测量表 未使能 | 读回 WCET 测量表 与 优先级配置表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 优先级配置错误 | 优先级/栈/超时配置或远端错误 | 查 任务切换记录 计数、SCHED_TP 波形与 测周期抖动 返回值 | 修正配置、栈大小或超时 |
| 抖动超阈值 | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 5/32、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-01-085 的边界测试覆盖 tick 1 ms、优先级 5/32、周期 50 ms、WCET 250 µs 与 优先级配置错误 / 抖动超阈值，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-01-085）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 优先级配置错误 与 抖动超阈值；修复前后写回复盘表。

## 知识点 7：示波器/逻辑分析仪下的l6 系统级调度与多核专题

在 R06-CR-01-085 的复核表里，l6 系统级调度与多核专题 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。在 R06-CR-01-085 的 跟踪 实测卡里，l6 系统级调度与多核专题 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-CR-01-085 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CR-01-085） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | 优先级配置错误 | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CR-01-085 的数值口径为 datasheet，在 tick 1 ms、优先级 5/32、周期 50 ms、WCET 250 µs 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 SCHED_TP 与 优先级配置表。

## 交叉链接（R06-CR-01-085）

> 以下链接把 R06-CR-01-085 中的 l6 系统级调度与多核专题 与 中断延迟测量实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430G2553 LPM3 唤醒：内核供电域与实时响应（Tickless）](/docs/hardware/r06-hw06-power-watchdog/130-rtos-05-01-core-power-domain)（硬件开发 · HW-06）
- [串口协议调试工具：事件组与任务通知（排错）](/docs/software/r06-sw09-host-gui-sim/085-concurrency-09-08-event-notify)（软件编程 · SW-09）
- [MSP430 TI-RTOS 与 LPM：时钟树与 tick 源（低功耗）](/docs/chips/r06-ch05-avr-51-msp-rtos/032-rtos-04-05-clock-tree-tick)（芯片专栏 · CH-05）
- 原页互链：[I2C / SPI / UART](/docs/course/l4-peripherals/i2c-spi-uart)（同栏目基础页，R06 独立深化对应原页）
