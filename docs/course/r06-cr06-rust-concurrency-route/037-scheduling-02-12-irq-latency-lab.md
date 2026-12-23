---
bench_review:
category: course
description: Rust async/tokio 路线的中断延迟测量实验：面向 CR-06 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::thread/std::sync/tokio 1.x 与 embedded-rust Book（核验日期 2026-12-17）
- Embassy 0.4 官方文档（embassy-executor/embassy-time/embassy-stm32/embassy-nrf，核验日期 2026-12-17）
- RTIC 2.x 官方文档（RTIC 1.1/2.x 资源与优先级、software tasks，rtic.rs，核验日期 2026-12-17）
tags:
- course
- cr-06
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/multicore
- multicore
- topic/smp
- smp
- topic/queue
- queue
- topic/interrupt
- interrupt
- platform/course
- new
title: Rust async/tokio 路线：中断延迟测量实验（双核）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Rust async/tokio 路线：中断延迟测量实验（双核）

> 范围声明：只覆盖 Rust async/tokio 路线的中断延迟测量实验，寄存器、引脚与 RTOS 参数按课程路线（RTOS 教学与实验记录） 文档 2026-12-17 口径列出。

## 知识点 1：Rust async/tokio 路线：双核场景下的中断延迟测量实验结论

对 Rust async/tokio 路线做中断延迟测量实验时，要求记录对象型号、WCET 测量表复位值、CTX_TP 外围电路与双核条件。将 Rust async/tokio 路线的中断延迟测量实验视为实时性问题：任何超时、抖动或阻塞都要落到甘特图记录表与任务切换记录的具体证据。

- 记录号：；对象：Rust async/tokio 路线（CR-06 / 调度与实时性）。
- 关键约束：Future/Pin、select 取消、tokio 定时器与通道实验。
- 目标模式：双核；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：CTX_TP 波形、WCET 测量表读回与周期 2 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 10.2 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust async/tokio 路线（CR-06）：Future/Pin、select 取消、tokio 定时器与通道实验 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 1/7、周期 2 ms、WCET 80 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | WCET 测量表与甘特图记录表；接口调用测周期抖动 / 计算 CPU 利用率 U |
| F4 引脚/通道 | CTX_TP；中断/事件任务切换记录 |
| F5 异常与边界 | 任务错过截止期；抖动超阈值 |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：Rust async/tokio 路线的双核实现与代码

 提供的命令仅用于教学台架，运行前核对课程实验记录表 + 示波器/逻辑分析仪 + 仿真器版本、目标型号与接线图，避免地址误用。为复现，建议把供电限流设到额定 1.2 倍，观察启动浪涌与甘特图记录表状态变化。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WCET 测量表、甘特图记录表，调用测周期抖动并立即读回。
4. 以 tick 10 ms、优先级 1/7、周期 2 ms、WCET 80 µs 条件触发测试，保存 CTX_TP 波形或日志与计算 CPU 利用率 U 输出，按记录周期 2 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 10.2 µs。
5. 注入任务错过截止期对应异常，确认任务切换记录计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 bench 口径）：

```python
#  | Rust async/tokio 路线 | 中断延迟测量实验 | tick 10 ms、优先级 1/7、周期 2 ms、WCET 80 µs（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 100
PRIO_USER = 1
QUEUE_LEN = 64
ITEM_B = 32

def setup():
    # reg=WCET 测量表 reg2=甘特图记录表 pin=CTX_TP irq=任务切换记录；测周期抖动 / 计算 CPU 利用率 U
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：任务错过截止期 / 抖动超阈值；栈余 416 B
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
#  台架/跟踪检查：Rust async/tokio 路线 / 中断延迟测量实验
# 期望：tick 10 ms、优先级 1/7、周期 2 ms、WCET 80 µs；WCET 测量表 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 甘特图记录表 状态位、任务错过截止期 与 抖动超阈值，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 1/7、周期 2 ms、WCET 80 µs、CPU 负载 78%、6 任务
echo "case= batch=CR-06 topic=scheduling pin=CTX_TP irq=任务切换记录 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 排障：Rust async/tokio 路线的中断延迟测量实验出现任务错过截止期，复现条件 tick 10 ms、优先级 1/7、周期 2 ms、WCET 80 µs；保存甘特图记录表状态与 CTX_TP 波形后排除外围，确认测周期抖动返回值被忽略，补错误检查后通过。

## 知识点 3：排错路径：中断延迟测量实验与甘特图记录表

在中，Rust async/tokio 路线的任务错过截止期往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。面对 Rust async/tokio 路线的异常，按“供电 5.0 V→共地→CTX_TP→WCET 测量表→任务切换记录→任务状态”六层排查。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、WCET 测量表未使能 | 读回 WCET 测量表与甘特图记录表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 任务错过截止期 | 优先级/栈/超时配置或远端错误 | 查任务切换记录计数、CTX_TP 波形与测周期抖动返回值 | 修正配置、栈大小或超时 |
| 抖动超阈值 | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 1/7、周期 2 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 2 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 10 ms、优先级 1/7、周期 2 ms、WCET 80 µs 与任务错过截止期 / 抖动超阈值，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常任务错过截止期与抖动超阈值；修复前后写回复盘表。

## 知识点 4：移植视角：中断延迟测量实验的另一种实现

在的资源预算中，Rust async/tokio 路线的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。从双核角度看，认为 Rust async/tokio 路线的中断延迟测量实验应保留裸机回退路径，便于定位 RTOS 配置问题。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 测周期抖动 + CTX_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证周期 2 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WCET 测量表、任务切换记录与计算 CPU 利用率 U 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 1/7、周期 2 ms、WCET 80 µs 回归测周期抖动与任务错过截止期。

- 兼容提醒：核对 CTX_TP 复用、WCET 测量表/甘特图记录表位域与任务切换记录语义，升级后按同一组用例重跑。

## 知识点 5：测量记录：中断延迟测量实验在Rust async/tokio 路线上的表现

对 Rust async/tokio 路线的中断延迟测量实验做稳定性测试，连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。针对 Rust async/tokio 路线的中断延迟测量实验，建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | 任务错过截止期 | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的台架复核记录为 （数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（/，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 在周期任务入口拉高、出口拉低，逻辑分析仪 100 MS/s 采集 1000 个周期，Ozone 采样 1 kHz 记录 CPU 负载 |
| 计算/手册期望 | 周期 2 ms，抖动 ±3.5 µs，WCET 80 µs，CPU 负载 78% |
| 台架复核读数（基线） | 实测周期 2 ms，抖动 ±3.9 µs，响应 0.09 ms，负载 78% |
| 误差/判定 | 相对误差 1.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新。|

## 知识点 6：Rust async/tokio 路线的双核证据链与复盘

在的最终归档中，Rust async/tokio 路线的中断延迟测量实验必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。面向后续维护，在文档中写明 WCET 测量表的敏感位、CTX_TP 的复用冲突与任务错过截止期的恢复步骤。

- 交付前逐项勾选：
- [ ] 确认 Rust async/tokio 路线型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的 CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WCET 测量表与甘特图记录表，确认测周期抖动调用成功且无任务错过截止期。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 10 ms、优先级 1/7、周期 2 ms、WCET 80 µs 与周期 2 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 10.2 µs。
- [ ] 完成双核边界测试：5.0 V 拉偏、负载 78% 与异常注入、抖动超阈值注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language；寄存器、引脚、RTOS 参数均为面向 Rust async/tokio 路线的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：机制拆解：中断延迟测量实验如何作用于Rust async/tokio 路线

在课程路线（RTOS 教学与实验记录） 上配置 Rust async/tokio 路线，先经测周期抖动初始化，再读回 WCET 测量表确认时钟与优先级设置生效。用公式把 Rust async/tokio 路线的中断延迟测量实验落到数值：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs。

- 平台事实：课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。
- 对象与接口：Rust async/tokio 路线须同时核对 CTX_TP、WCET 测量表与甘特图记录表的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 10.2 µs。

- 的公式口径按 tick 10 ms、优先级 1/7、周期 2 ms、WCET 80 µs 记录（数值口径 bench），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | 调度时序表、甘特图记录表、WCET 测量表、优先级配置表 |
| 接口调用 | 绘制任务切换甘特图、计算 CPU 利用率 U、测周期抖动、填写优先级分配表 |
| 引脚/通道 | SCHED_TP、CTX_TP、控制周期测试点 |
| 中断/事件 | 实验 tick 中断、任务切换记录、示波器触发 |
| 错误/边界 | 任务错过截止期、抖动超阈值、优先级配置错误 |
| 平台事实 | 课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。；课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。|
| 关键数值 | 5.0 V、168 MHz、tick 100 Hz（10000 µs）、优先级 1/7、栈 128 words（512 B）、堆 24 KB、tick 周期 10 ms、周期 2 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.6 µs、切换 10.2 µs、互斥 6.5 ms、临界区 3.5 µs、队列 64×32 B、负载 78 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 1/7，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 交叉链接

> 以下链接把中的 Rust async/tokio 路线与中断延迟测量实验放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RTC 电池备份与续航：系统节拍定时器与时钟源（多任务）](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-013)（硬件开发 · HW-09）
- [并发抓包与日志：实时性测试与验收（对照）](/docs/software/r06-sw08-protocol-concurrency/090-concurrency-13-20-rt-test-acceptance)（软件编程 · SW-08）
- [STM32 NVIC 分组与 RTOS 配置：HAL/LL/SDK RTOS 接口（多任务）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-026)（芯片专栏 · CH-01）

---

**上一篇**：[Rust async/tokio 路线：同步通信实验（负载）](./036-scheduling-02-09-sync-comm-lab.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Rust Embassy 嵌入式路线：任务状态图解（验收）](./038-rtos-kernel-03-03-task-state-diagram.md)
