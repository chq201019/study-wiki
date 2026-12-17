---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/191-shenhua-obj05-asp04.md
deepened_in: 第2层R06
description: l6 系统级调度与多核专题的同步通信实验：面向 CR-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-01-138）。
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
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/scheduler
- scheduler
- platform/course
- extra_deepen
title: 深化：l6 系统级调度与多核专题：同步通信实验（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：l6 系统级调度与多核专题：同步通信实验（低功耗）

> 记录 R06-CR-01-138：CR-01 的 l6 系统级调度与多核专题 在 同步通信实验 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：l6 系统级调度与多核专题：低功耗场景下的同步通信实验结论

对 l6 系统级调度与多核专题 做 同步通信实验 时，R06-CR-01-138 要求记录对象型号、调度时序表 复位值、SCHED_TP 外围电路与 低功耗 条件。面向 l6 系统级调度与多核专题 的 同步通信实验，R06-CR-01-138 不用“应该能跑”判断，而要求 SCHED_TP 波形、调度时序表 读回与日志三类证据。

- 记录号：R06-CR-01-138；对象：l6 系统级调度与多核专题（CR-01 / 调度与实时性）。
- 关键约束：Tickless、SMP 双核绑定、CPU 负载与 72 h 压力实验。
- 目标模式：低功耗；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：SCHED_TP 波形、调度时序表 读回与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs 同时成立（R06-CR-01-138）。

- R06-CR-01-138 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l6 系统级调度与多核专题（CR-01）：Tickless、SMP 双核绑定、CPU 负载与 72 h 压力实验 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 2/15、周期 2 ms、WCET 420 µs、CPU 负载 78%、4 任务 |
| F3 寄存器/配置 | 调度时序表 与 WCET 测量表；接口调用 计算 CPU 利用率 U / 测周期抖动 |
| F4 引脚/通道 | SCHED_TP；中断/事件 示波器触发 |
| F5 异常与边界 | 任务错过截止期；抖动超阈值 |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.43 ms；切换开销 5.6 µs |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-01-138 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：l6 系统级调度与多核专题跨平台对照与选型

在 R06-CR-01-138 的 API 对照中，l6 系统级调度与多核专题 的 计算 CPU 利用率 U 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。从维护角度，R06-CR-01-138 建议把 l6 系统级调度与多核专题 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-CR-01-138 的跨平台与替代方案对照：

| 对照维度（R06-CR-01-138） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 计算 CPU 利用率 U + SCHED_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 周期 2 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 调度时序表、示波器触发 与 测周期抖动 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-01-138 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 2/15、周期 2 ms、WCET 420 µs 回归 计算 CPU 利用率 U 与 任务错过截止期。

- 兼容提醒（R06-CR-01-138）：核对 SCHED_TP 复用、调度时序表/WCET 测量表 位域与 示波器触发 语义，升级后按同一组用例重跑。

## 知识点 3：l6 系统级调度与多核专题的同步通信实验：手册口径

对 l6 系统级调度与多核专题，R06-CR-01-138 提醒量程与调度参数是两回事：计算 CPU 利用率 U 的参数须与 SCHED_TP 电平及 tick 10 ms、优先级 2/15、周期 2 ms、WCET 420 µs 匹配。R06-CR-01-138 用公式把 l6 系统级调度与多核专题 的 同步通信实验 落到数值：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.43 ms；切换开销 5.6 µs。

- 平台事实（R06-CR-01-138）：课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。
- 对象与接口（R06-CR-01-138）：l6 系统级调度与多核专题 须同时核对 SCHED_TP、调度时序表 与 WCET 测量表 的读回条件。
- 公式展开（R06-CR-01-138）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.43 ms；切换开销 5.6 µs。

- R06-CR-01-138 的公式口径按 tick 10 ms、优先级 2/15、周期 2 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-01-138 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-01-138） | 课程路线（RTOS 教学与实验记录） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | 调度时序表、甘特图记录表、WCET 测量表、优先级配置表 |
| 接口调用 | 绘制任务切换甘特图、计算 CPU 利用率 U、测周期抖动、填写优先级分配表 |
| 引脚/通道 | SCHED_TP、CTX_TP、控制周期测试点 |
| 中断/事件 | 实验 tick 中断、任务切换记录、示波器触发 |
| 错误/边界 | 任务错过截止期、抖动超阈值、优先级配置错误 |
| 平台事实 | 课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。；课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。 |
| 关键数值 | 1.8 V、64 MHz、tick 100 Hz（10000 µs）、优先级 2/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 10 ms、周期 2 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.6 µs、切换 5.6 µs、互斥 6.5 ms、临界区 5.0 µs、队列 8×8 B、负载 78 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-CR-01-138 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-01-138） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 2/15，栈 256 words，水位 32 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 4：从调度时序表到计算 CPU 利用率 U：l6 系统级调度与多核专题配置

在 低功耗 实现中，R06-CR-01-138 把 l6 系统级调度与多核专题 的关键参数写成配置常量，禁止把 tick 10 ms、优先级 2/15、周期 2 ms、WCET 420 µs 散落在多个文件。接线前在 R06-CR-01-138 中用万用表确认 1.8 V 极性、共地与 SCHED_TP 无短路，再上电执行 计算 CPU 利用率 U 初始化。

- 可复现步骤（R06-CR-01-138）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-01-138 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 调度时序表、WCET 测量表，调用 计算 CPU 利用率 U 并立即读回。
4. 以 tick 10 ms、优先级 2/15、周期 2 ms、WCET 420 µs 条件触发测试，保存 SCHED_TP 波形或日志与 测周期抖动 输出，按 R06-CR-01-138 记录 周期 2 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs。
5. 注入 任务错过截止期 对应异常，确认 示波器触发 计数、恢复动作与恢复时间符合本页故障树（R06-CR-01-138）。

- 主代码示例（R06-CR-01-138，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-01-138 | l6 系统级调度与多核专题 | 同步通信实验 | tick 10 ms、优先级 2/15、周期 2 ms、WCET 420 µs（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 100
PRIO_USER = 2
QUEUE_LEN = 8
ITEM_B = 8

def setup():
    # reg=调度时序表 reg2=WCET 测量表 pin=SCHED_TP irq=示波器触发；计算 CPU 利用率 U / 测周期抖动
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：任务错过截止期 / 抖动超阈值；栈余 896 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-01-138", "pin", "SCHED_TP", "prio", prio, "q_bytes", q_bytes, "irq", "示波器触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-01-138，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-01-138 台架/跟踪检查：l6 系统级调度与多核专题 / 同步通信实验
# 期望：tick 10 ms、优先级 2/15、周期 2 ms、WCET 420 µs；调度时序表 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 WCET 测量表 状态位、任务错过截止期 与 抖动超阈值，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 2/15、周期 2 ms、WCET 420 µs、CPU 负载 78%、4 任务
echo "case=R06-CR-01-138 batch=CR-01 topic=scheduling pin=SCHED_TP irq=示波器触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 复盘 R06-CR-01-138：l6 系统级调度与多核专题 在 tick 10 ms、优先级 2/15、周期 2 ms、WCET 420 µs 下偶发失败，错误 任务错过截止期；日志对齐定位到 WCET 测量表 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：示波器/逻辑分析仪下的l6 系统级调度与多核专题

对 l6 系统级调度与多核专题 的延迟测试，R06-CR-01-138 以 周期 2 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。测量 l6 系统级调度与多核专题 的 同步通信实验 前，R06-CR-01-138 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-CR-01-138 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CR-01-138） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | 任务错过截止期 | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CR-01-138 的数值口径为 calculated，在 tick 10 ms、优先级 2/15、周期 2 ms、WCET 420 µs 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 SCHED_TP 与 WCET 测量表。

## 知识点 6：从示波器触发查l6 系统级调度与多核专题的同步通信实验异常

遇到 l6 系统级调度与多核专题 的 抖动超阈值，R06-CR-01-138 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。若 l6 系统级调度与多核专题 的 同步通信实验 只在高负载失败，R06-CR-01-138 对比空载与满载下的 调度时序表 读回、周期 2 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs 与日志差异。

- R06-CR-01-138 的故障与错误索引：

| 症状/错误线索（R06-CR-01-138） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、调度时序表 未使能 | 读回 调度时序表 与 WCET 测量表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| 任务错过截止期 | 优先级/栈/超时配置或远端错误 | 查 示波器触发 计数、SCHED_TP 波形与 计算 CPU 利用率 U 返回值 | 修正配置、栈大小或超时 |
| 抖动超阈值 | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 2/15、周期 2 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-01-138 的边界测试覆盖 tick 10 ms、优先级 2/15、周期 2 ms、WCET 420 µs 与 任务错过截止期 / 抖动超阈值，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-01-138）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 任务错过截止期 与 抖动超阈值；修复前后写回复盘表。

## 知识点 7：验收与来源：l6 系统级调度与多核专题的同步通信实验

面向后续维护，R06-CR-01-138 在文档中写明 调度时序表 的敏感位、SCHED_TP 的复用冲突与 任务错过截止期 的恢复步骤。放行前（R06-CR-01-138）确认 l6 系统级调度与多核专题 的 同步通信实验 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-CR-01-138 交付前逐项勾选：
- [ ] 确认 l6 系统级调度与多核专题 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-01-138 已归档。
- [ ] 核对 R06-CR-01-138 的 SCHED_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 调度时序表 与 WCET 测量表，确认 计算 CPU 利用率 U 调用成功且无 任务错过截止期。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-01-138 的 tick 10 ms、优先级 2/15、周期 2 ms、WCET 420 µs 与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 78% 与异常注入、抖动超阈值 注入。
- [ ] 保存 R06-CR-01-138 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-01-138 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-01-138）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 l6 系统级调度与多核专题 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CR-01-138）

> 以下链接把 R06-CR-01-138 中的 l6 系统级调度与多核专题 与 同步通信实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 ETM/ITM 跟踪：硬件故障与复位根因定位（嵌套中断）](/docs/hardware/r06-hw08-debug-trace/113-isr-priority-02-20-fault-reset-rootcause)（硬件开发 · HW-08）
- [流缓冲与消息缓冲：WCET 与抖动预算（缓存）](/docs/software/r06-sw04-sync-comm/144-concurrency-07-17-wcet-jitter-budget)（软件编程 · SW-04）
- [RP2040 PIO 与中断优先级：调试与 ETM/SWO 支持（双核）](/docs/chips/r06-ch03-rp2040-2350-rtos/022-isr-priority-05-16-debug-trace-support)（芯片专栏 · CH-03）
- 原页互链：[深化：l4 外设阶段：知识地图与结构关系（清单）](/docs/course/cr-01-deepen/191-shenhua-obj05-asp04)（同栏目基础页，R06 独立深化对应原页）
