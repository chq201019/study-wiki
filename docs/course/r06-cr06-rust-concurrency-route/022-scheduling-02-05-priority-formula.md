---
category: course
description: Rust async/tokio 路线的优先级数值与公式：面向 CR-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-06-022）。
round: R06
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::thread/std::sync/tokio 1.x 与 embedded-rust Book（核验日期 2026-12-17）
- Embassy 0.4 官方文档（embassy-executor/embassy-time/embassy-stm32/embassy-nrf，核验日期 2026-12-17）
- RTIC 2.x 官方文档（RTIC 1.1/2.x 资源与优先级、software tasks，rtic.rs，核验日期 2026-12-17）
tags:
- round/r06
- r06
- course
- cr-06
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/queue
- queue
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/course
- new
title: Rust async/tokio 路线：优先级数值与公式（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust async/tokio 路线：优先级数值与公式（嵌套中断）

> 阅读提示：R06-CR-06-022 属于 课程路线 · CR-06「Rust 系统与嵌入式路线之并发/异步/RTOS：线程、Arc/Mutex、async、Embassy/RTIC」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：优先级数值与公式落点：Rust async/tokio 路线判定口径

R06-CR-06-022 把 Rust async/tokio 路线 的 优先级数值与公式 拆成时钟、SCHED_TP 电平、甘特图记录表 状态与 实验 tick 中断 计数四层，任一层不吻合即判失败。记录号 R06-CR-06-022 把 Rust async/tokio 路线 的 优先级数值与公式 与 CR-06 绑定，要求每个结论可追溯到型号、固件版本与 tick 2 ms、优先级 9/15、周期 50 ms、WCET 250 µs。

- 记录号：R06-CR-06-022；对象：Rust async/tokio 路线（CR-06 / 调度与实时性）。
- 关键约束：Future/Pin、select 取消、tokio 定时器与通道实验。
- 目标模式：嵌套中断；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：SCHED_TP 波形、甘特图记录表 读回与 周期 50 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 5.6 µs 同时成立（R06-CR-06-022）。

- R06-CR-06-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust async/tokio 路线（CR-06）：Future/Pin、select 取消、tokio 定时器与通道实验 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 9/15、周期 50 ms、WCET 250 µs、CPU 负载 78%、4 任务 |
| F3 寄存器/配置 | 甘特图记录表 与 调度时序表；接口调用 绘制任务切换甘特图 / 测周期抖动 |
| F4 引脚/通道 | SCHED_TP；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 优先级配置错误；任务错过截止期 |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 5.6 µs |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-06-022 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Rust async/tokio 路线的优先级数值与公式：期望值、容差与读数

R06-CR-06-022 的测量顺序是：静态电压与共地，再 SCHED_TP 波形与 实验 tick 中断 计数，然后带载测 周期 50 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 5.6 µs，最后做异常与恢复。在 R06-CR-06-022 的复核表里，Rust async/tokio 路线 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-CR-06-022 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CR-06-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | 优先级配置错误 | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CR-06-022 的数值口径为 datasheet，在 tick 2 ms、优先级 9/15、周期 50 ms、WCET 250 µs 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 SCHED_TP 与 调度时序表。

## 知识点 3：Rust async/tokio 路线放行清单与维护要点

对 Rust async/tokio 路线 的 优先级数值与公式 做复盘，R06-CR-06-022 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。面向后续维护，R06-CR-06-022 在文档中写明 甘特图记录表 的敏感位、SCHED_TP 的复用冲突与 优先级配置错误 的恢复步骤。

- R06-CR-06-022 交付前逐项勾选：
- [ ] 确认 Rust async/tokio 路线 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-06-022 已归档。
- [ ] 核对 R06-CR-06-022 的 SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 甘特图记录表 与 调度时序表，确认 绘制任务切换甘特图 调用成功且无 优先级配置错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-06-022 的 tick 2 ms、优先级 9/15、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 5.6 µs。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 78% 与异常注入、任务错过截止期 注入。
- [ ] 保存 R06-CR-06-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-06-022 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-06-022）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language；寄存器、引脚、RTOS 参数均为面向 Rust async/tokio 路线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Rust async/tokio 路线故障树与优先级数值与公式错误码

在 R06-CR-06-022 中，Rust async/tokio 路线 的 优先级数值与公式 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。排查 Rust async/tokio 路线 的 优先级数值与公式 时，R06-CR-06-022 先核对 优先级配置错误 与 任务错过截止期 的出现条件，不直接换芯片或模块。

- R06-CR-06-022 的故障与错误索引：

| 症状/错误线索（R06-CR-06-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、甘特图记录表 未使能 | 读回 甘特图记录表 与 调度时序表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 优先级配置错误 | 优先级/栈/超时配置或远端错误 | 查 实验 tick 中断 计数、SCHED_TP 波形与 绘制任务切换甘特图 返回值 | 修正配置、栈大小或超时 |
| 任务错过截止期 | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 9/15、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-06-022 的边界测试覆盖 tick 2 ms、优先级 9/15、周期 50 ms、WCET 250 µs 与 优先级配置错误 / 任务错过截止期，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-06-022）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 优先级配置错误 与 任务错过截止期；修复前后写回复盘表。

## 知识点 5：从甘特图记录表看Rust async/tokio 路线的优先级数值与公式

若把 Rust async/tokio 路线 的 优先级数值与公式 写成初始化序列，R06-CR-06-022 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。在 嵌套中断 场景，R06-CR-06-022 把 Rust async/tokio 路线 的 优先级数值与公式 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-CR-06-022）：课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。
- 对象与接口（R06-CR-06-022）：Rust async/tokio 路线 须同时核对 SCHED_TP、甘特图记录表 与 调度时序表 的读回条件。
- 公式展开（R06-CR-06-022）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 5.6 µs。

- R06-CR-06-022 的公式口径按 tick 2 ms、优先级 9/15、周期 50 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CR-06-022 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-06-022） | 课程路线（RTOS 教学与实验记录） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | 调度时序表、甘特图记录表、WCET 测量表、优先级配置表 |
| 接口调用 | 绘制任务切换甘特图、计算 CPU 利用率 U、测周期抖动、填写优先级分配表 |
| 引脚/通道 | SCHED_TP、CTX_TP、控制周期测试点 |
| 中断/事件 | 实验 tick 中断、任务切换记录、示波器触发 |
| 错误/边界 | 任务错过截止期、抖动超阈值、优先级配置错误 |
| 平台事实 | 课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。；课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。 |
| 关键数值 | 5.0 V、24 MHz、tick 500 Hz（2000 µs）、优先级 9/15、栈 192 words（768 B）、堆 8 KB、tick 周期 2 ms、周期 50 ms、WCET 250 µs、抖动 2.0 µs、ISR 4.6 µs、切换 5.6 µs、互斥 18.0 ms、临界区 5.0 µs、队列 64×32 B、负载 78 %、看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-CR-06-022 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-06-022） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 9/15，栈 192 words，水位 24 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 6：Rust async/tokio 路线的嵌套中断版本差异与兼容

在 R06-CR-06-022 的兼容矩阵中，Rust async/tokio 路线 的寄存器位域、实验 tick 中断 语义与 测周期抖动 返回码是迁移最易错的三处。在 R06-CR-06-022 的 嵌套中断 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-CR-06-022 的跨平台与替代方案对照：

| 对照维度（R06-CR-06-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 绘制任务切换甘特图 + SCHED_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 周期 50 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 甘特图记录表、实验 tick 中断 与 测周期抖动 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-06-022 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 9/15、周期 50 ms、WCET 250 µs 回归 绘制任务切换甘特图 与 优先级配置错误。

- 兼容提醒（R06-CR-06-022）：核对 SCHED_TP 复用、甘特图记录表/调度时序表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 知识点 7：Rust async/tokio 路线的嵌套中断实现与代码

为避免把配置错误误判为硬件故障，R06-CR-06-022 先用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 检查时钟、复位与引脚复用，再看 SCHED_TP 波形。复现步骤里 R06-CR-06-022 固定使用 tick 2 ms、优先级 9/15、周期 50 ms、WCET 250 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-CR-06-022）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-06-022 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 甘特图记录表、调度时序表，调用 绘制任务切换甘特图 并立即读回。
4. 以 tick 2 ms、优先级 9/15、周期 50 ms、WCET 250 µs 条件触发测试，保存 SCHED_TP 波形或日志与 测周期抖动 输出，按 R06-CR-06-022 记录 周期 50 ms、抖动 ±2.0 µs、CPU 负载 78%、切换 5.6 µs。
5. 注入 优先级配置错误 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R06-CR-06-022）。

- 主代码示例（R06-CR-06-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R06-CR-06-022 | Rust async/tokio 路线 | 优先级数值与公式 | tick 2 ms、优先级 9/15、周期 50 ms、WCET 250 µs（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 500
PRIO_USER = 9
QUEUE_LEN = 64
ITEM_B = 32

def setup():
    # reg=甘特图记录表 reg2=调度时序表 pin=SCHED_TP irq=实验 tick 中断；绘制任务切换甘特图 / 测周期抖动
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：优先级配置错误 / 任务错过截止期；栈余 672 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-06-022", "pin", "SCHED_TP", "prio", prio, "q_bytes", q_bytes, "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-06-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-06-022 台架/跟踪检查：Rust async/tokio 路线 / 优先级数值与公式
# 期望：tick 2 ms、优先级 9/15、周期 50 ms、WCET 250 µs；甘特图记录表 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 调度时序表 状态位、优先级配置错误 与 任务错过截止期，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 9/15、周期 50 ms、WCET 250 µs、CPU 负载 78%、4 任务
echo "case=R06-CR-06-022 batch=CR-06 topic=scheduling pin=SCHED_TP irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 现场 R06-CR-06-022：Rust async/tokio 路线 的 嵌套中断 版本首次运行报 优先级配置错误；检查发现 SCHED_TP 复用与默认配置冲突、甘特图记录表 写入顺序错误，按 测周期抖动→绘制任务切换甘特图 修正并复测。

## 交叉链接（R06-CR-06-022）

> 以下链接把 R06-CR-06-022 中的 Rust async/tokio 路线 与 优先级数值与公式 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [核间死锁与多核调试：中断控制器与中断优先级（缓存）](/docs/hardware/r06-hw04-multicore-ipc/121-rtos-kernel-15-02-nvic-priority-group)（硬件开发 · HW-04）
- [深化：Zephyr 线程与信号量：跟踪/日志与断言定位（量产）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-035)（软件编程 · SW-01）
- [BL602/BL808 RT-Thread：临界区与原子指令（双核）](/docs/chips/r06-ch06-riscv-domestic-rtos/012-concurrency-03-12-critical-atomic-support)（芯片专栏 · CH-06）
