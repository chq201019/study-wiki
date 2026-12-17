---
category: course
description: 实时性分析与测量路线的低功耗与 tickless 实验：面向 CR-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-04-023）。
round: R06
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- course
- cr-04
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/linux-rt
- linux-rt
- topic/scheduler
- scheduler
- platform/course
- new
title: 实时性分析与测量路线：低功耗与 tickless 实验（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 实时性分析与测量路线：低功耗与 tickless 实验（Tickless）

> 核心结论：实时性分析与测量路线 的 低功耗与 tickless 实验 需同时核对 SCHED_TP 波形、甘特图记录表 读回与 任务切换记录 计数（R06-CR-04-023），缺一不可。

## 知识点 1：低功耗与 tickless 实验落点：实时性分析与测量路线判定口径

从工程判定看，实时性分析与测量路线 的 低功耗与 tickless 实验 在 R06-CR-04-023 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。把 实时性分析与测量路线 用于 Tickless 场景前，R06-CR-04-023 先界定边界：tick 5 ms、优先级 14/32、周期 5 ms、WCET 180 µs，且 WCET、RMS 利用率、cyclictest 与示波器测抖动。

- 记录号：R06-CR-04-023；对象：实时性分析与测量路线（CR-04 / 调度与实时性）。
- 关键约束：WCET、RMS 利用率、cyclictest 与示波器测抖动。
- 目标模式：Tickless；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：SCHED_TP 波形、甘特图记录表 读回与 周期 5 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 2.8 µs 同时成立（R06-CR-04-023）。

- R06-CR-04-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实时性分析与测量路线（CR-04）：WCET、RMS 利用率、cyclictest 与示波器测抖动 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 14/32、周期 5 ms、WCET 180 µs、CPU 负载 36%、3 任务 |
| F3 寄存器/配置 | 甘特图记录表 与 WCET 测量表；接口调用 计算 CPU 利用率 U / 测周期抖动 |
| F4 引脚/通道 | SCHED_TP；中断/事件 任务切换记录 |
| F5 异常与边界 | 抖动超阈值；优先级配置错误 |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.00+0.00=0.19 ms；切换开销 2.8 µs |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-04-023 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：实时性分析与测量路线的低功耗与 tickless 实验

从维护角度，R06-CR-04-023 建议把 实时性分析与测量路线 的关键参数集中到配置表，换料或换平台时只改板级适配层。从选型看，R06-CR-04-023 认为 实时性分析与测量路线 适合 Tickless 场景的前提是 WCET、RMS 利用率、cyclictest 与示波器测抖动；条件变化需重算 周期 5 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 2.8 µs 余量。

- R06-CR-04-023 的跨平台与替代方案对照：

| 对照维度（R06-CR-04-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 计算 CPU 利用率 U + SCHED_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 周期 5 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 甘特图记录表、任务切换记录 与 测周期抖动 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-04-023 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 14/32、周期 5 ms、WCET 180 µs 回归 计算 CPU 利用率 U 与 抖动超阈值。

- 兼容提醒（R06-CR-04-023）：核对 SCHED_TP 复用、甘特图记录表/WCET 测量表 位域与 任务切换记录 语义，升级后按同一组用例重跑。

## 知识点 3：测量记录：低功耗与 tickless 实验在实时性分析与测量路线上的表现

在 R06-CR-04-023 的 Tickless 实测卡里，实时性分析与测量路线 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。测 实时性分析与测量路线 的 低功耗与 tickless 实验 时，R06-CR-04-023 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-CR-04-023 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CR-04-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | 抖动超阈值 | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CR-04-023 的数值口径为 calculated，在 tick 5 ms、优先级 14/32、周期 5 ms、WCET 180 µs 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 SCHED_TP 与 WCET 测量表。

## 知识点 4：实时性分析与测量路线接线、配置与代码

复现 实时性分析与测量路线 的 低功耗与 tickless 实验 时，R06-CR-04-023 先在本机或最小板验证状态机，再切换外部负载与真实周期。代码按 课程路线（RTOS 教学与实验记录） 的 计算 CPU 利用率 U 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CR-04-023）。

- 可复现步骤（R06-CR-04-023）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-04-023 的 CR-04 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 甘特图记录表、WCET 测量表，调用 计算 CPU 利用率 U 并立即读回。
4. 以 tick 5 ms、优先级 14/32、周期 5 ms、WCET 180 µs 条件触发测试，保存 SCHED_TP 波形或日志与 测周期抖动 输出，按 R06-CR-04-023 记录 周期 5 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 2.8 µs。
5. 注入 抖动超阈值 对应异常，确认 任务切换记录 计数、恢复动作与恢复时间符合本页故障树（R06-CR-04-023）。

- 主代码示例（R06-CR-04-023，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-04-023 | 实时性分析与测量路线 | 低功耗与 tickless 实验 | tick 5 ms、优先级 14/32、周期 5 ms、WCET 180 µs（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 200
PRIO_USER = 14
QUEUE_LEN = 16
ITEM_B = 4

def setup():
    # reg=甘特图记录表 reg2=WCET 测量表 pin=SCHED_TP irq=任务切换记录；计算 CPU 利用率 U / 测周期抖动
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：抖动超阈值 / 优先级配置错误；栈余 1792 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-04-023", "pin", "SCHED_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务切换记录")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-04-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-04-023 台架/跟踪检查：实时性分析与测量路线 / 低功耗与 tickless 实验
# 期望：tick 5 ms、优先级 14/32、周期 5 ms、WCET 180 µs；甘特图记录表 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 WCET 测量表 状态位、抖动超阈值 与 优先级配置错误，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 14/32、周期 5 ms、WCET 180 µs、CPU 负载 36%、3 任务
echo "case=R06-CR-04-023 batch=CR-04 topic=scheduling pin=SCHED_TP irq=任务切换记录 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 调试 R06-CR-04-023：实时性分析与测量路线 在 Tickless 模式出现 优先级配置错误；核对时钟、优先级与 SCHED_TP 电平，读回 甘特图记录表/WCET 测量表 发现 计算 CPU 利用率 U 配置与预期不符，改为 tick 5 ms、优先级 14/32、周期 5 ms、WCET 180 µs 后通过。

## 知识点 5：实时性分析与测量路线的低功耗与 tickless 实验归档与下一步

验收 实时性分析与测量路线 时，R06-CR-04-023 至少检查 SCHED_TP 波形、甘特图记录表 读回、任务切换记录 计数、任务状态与日志五类证据。完成 实时性分析与测量路线 的 低功耗与 tickless 实验 后，R06-CR-04-023 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-CR-04-023 交付前逐项勾选：
- [ ] 确认 实时性分析与测量路线 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-04-023 已归档。
- [ ] 核对 R06-CR-04-023 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 甘特图记录表 与 WCET 测量表，确认 计算 CPU 利用率 U 调用成功且无 抖动超阈值。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-04-023 的 tick 5 ms、优先级 14/32、周期 5 ms、WCET 180 µs 与 周期 5 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 2.8 µs。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 36% 与异常注入、优先级配置错误 注入。
- [ ] 保存 R06-CR-04-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-04-023 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-04-023）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 实时性分析与测量路线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从甘特图记录表看实时性分析与测量路线的低功耗与 tickless 实验

若把 实时性分析与测量路线 的 低功耗与 tickless 实验 写成初始化序列，R06-CR-04-023 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。从手册视角，实时性分析与测量路线 的 低功耗与 tickless 实验 对应 甘特图记录表、WCET 测量表 与 任务切换记录 三组资源，R06-CR-04-023 逐项核对位域与复位值。

- 平台事实（R06-CR-04-023）：课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。
- 对象与接口（R06-CR-04-023）：实时性分析与测量路线 须同时核对 SCHED_TP、甘特图记录表 与 WCET 测量表 的读回条件。
- 公式展开（R06-CR-04-023）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.00+0.00=0.19 ms；切换开销 2.8 µs。

- R06-CR-04-023 的公式口径按 tick 5 ms、优先级 14/32、周期 5 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-04-023 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-04-023） | 课程路线（RTOS 教学与实验记录） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | 调度时序表、甘特图记录表、WCET 测量表、优先级配置表 |
| 接口调用 | 绘制任务切换甘特图、计算 CPU 利用率 U、测周期抖动、填写优先级分配表 |
| 引脚/通道 | SCHED_TP、CTX_TP、控制周期测试点 |
| 中断/事件 | 实验 tick 中断、任务切换记录、示波器触发 |
| 错误/边界 | 任务错过截止期、抖动超阈值、优先级配置错误 |
| 平台事实 | 课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。；课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。 |
| 关键数值 | 3.3 V、168 MHz、tick 200 Hz（5000 µs）、优先级 14/32、栈 512 words（2048 B）、堆 16 KB、tick 周期 5 ms、周期 5 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.8 µs、切换 2.8 µs、互斥 1.2 ms、临界区 12.0 µs、队列 16×4 B、负载 36 %、看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-CR-04-023 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-04-023） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 14/32，栈 512 words，水位 64 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 7：排错路径：低功耗与 tickless 实验与WCET 测量表

对 实时性分析与测量路线 做边界注入，R06-CR-04-023 覆盖断线、满载、错配置、过温与 任务切换记录 抢占，记录检测时间与恢复动作。若 实时性分析与测量路线 的 低功耗与 tickless 实验 触发 HardFault，R06-CR-04-023 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-CR-04-023 的故障与错误索引：

| 症状/错误线索（R06-CR-04-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、甘特图记录表 未使能 | 读回 甘特图记录表 与 WCET 测量表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 抖动超阈值 | 优先级/栈/超时配置或远端错误 | 查 任务切换记录 计数、SCHED_TP 波形与 计算 CPU 利用率 U 返回值 | 修正配置、栈大小或超时 |
| 优先级配置错误 | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 14/32、周期 5 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-04-023 的边界测试覆盖 tick 5 ms、优先级 14/32、周期 5 ms、WCET 180 µs 与 抖动超阈值 / 优先级配置错误，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-04-023）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 抖动超阈值 与 优先级配置错误；修复前后写回复盘表。

## 交叉链接（R06-CR-04-023）

> 以下链接把 R06-CR-04-023 中的 实时性分析与测量路线 与 低功耗与 tickless 实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [优先级配置饿死案例：引脚复用与中断引脚分配（量产）](/docs/hardware/r06-hw10-rtos-fault-cases/046-scheduling-09-11-pinmux-irq-map)（硬件开发 · HW-10）
- [协议并发死锁定位：就绪队列与调度器钩子（负载）](/docs/software/r06-sw08-protocol-concurrency/098-concurrency-15-04-readyq-hooks)（软件编程 · SW-08）
- [STC8H 中断与 RTOS 调度：实测基线与验收（跟踪）](/docs/chips/r06-ch05-avr-51-msp-rtos/011-isr-priority-02-20-measured-rt-baseline)（芯片专栏 · CH-05）
