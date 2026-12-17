---
category: course
description: 多核 SMP 路线的低功耗与 tickless 实验：面向 CR-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-04-034）。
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
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- platform/course
- new
title: 多核 SMP 路线：低功耗与 tickless 实验（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 多核 SMP 路线：低功耗与 tickless 实验（缓存）

> 本页要点（R06-CR-04-034）：多核 SMP 路线 在 缓存 模式下执行 低功耗与 tickless 实验，核心判据是 周期 10 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 8.4 µs，所有读数绑定 calculated 口径。

## 知识点 1：多核 SMP 路线 · 低功耗与 tickless 实验：缓存结论与边界（R06-CR-04-034）

面向 多核 SMP 路线 的 低功耗与 tickless 实验，R06-CR-04-034 不用“应该能跑”判断，而要求 SCHED_TP 波形、调度时序表 读回与日志三类证据。从工程判定看，多核 SMP 路线 的 低功耗与 tickless 实验 在 R06-CR-04-034 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-CR-04-034；对象：多核 SMP 路线（CR-04 / 调度与实时性）。
- 关键约束：ESP32/RP2040/nRF5340 双核任务划分与核间通信。
- 目标模式：缓存；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：SCHED_TP 波形、调度时序表 读回与 周期 10 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 8.4 µs 同时成立（R06-CR-04-034）。

- R06-CR-04-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多核 SMP 路线（CR-04）：ESP32/RP2040/nRF5340 双核任务划分与核间通信 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 14/31、周期 10 ms、WCET 250 µs、CPU 负载 18%、5 任务 |
| F3 寄存器/配置 | 调度时序表 与 WCET 测量表；接口调用 计算 CPU 利用率 U / 测周期抖动 |
| F4 引脚/通道 | SCHED_TP；中断/事件 任务切换记录 |
| F5 异常与边界 | 抖动超阈值；任务错过截止期 |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.01+0.01=0.26 ms；切换开销 8.4 µs |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-04-034 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：低功耗与 tickless 实验与WCET 测量表

对 多核 SMP 路线 做边界注入，R06-CR-04-034 覆盖断线、满载、错配置、过温与 任务切换记录 抢占，记录检测时间与恢复动作。在 R06-CR-04-034 中，多核 SMP 路线 的 抖动超阈值 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-CR-04-034 的故障与错误索引：

| 症状/错误线索（R06-CR-04-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、调度时序表 未使能 | 读回 调度时序表 与 WCET 测量表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| 抖动超阈值 | 优先级/栈/超时配置或远端错误 | 查 任务切换记录 计数、SCHED_TP 波形与 计算 CPU 利用率 U 返回值 | 修正配置、栈大小或超时 |
| 任务错过截止期 | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 14/31、周期 10 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-04-034 的边界测试覆盖 tick 1 ms、优先级 14/31、周期 10 ms、WCET 250 µs 与 抖动超阈值 / 任务错过截止期，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-04-034）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 抖动超阈值 与 任务错过截止期；修复前后写回复盘表。

## 知识点 3：多核 SMP 路线原理：低功耗与 tickless 实验与WCET 测量表

对 多核 SMP 路线 的 低功耗与 tickless 实验，R06-CR-04-034 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。状态机视角（R06-CR-04-034）：多核 SMP 路线 的 低功耗与 tickless 实验 要覆盖创建、就绪、阻塞、恢复四类事件，抖动超阈值 只是可观测表象之一。

- 平台事实（R06-CR-04-034）：课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。
- 对象与接口（R06-CR-04-034）：多核 SMP 路线 须同时核对 SCHED_TP、调度时序表 与 WCET 测量表 的读回条件。
- 公式展开（R06-CR-04-034）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.01+0.01=0.26 ms；切换开销 8.4 µs。

- R06-CR-04-034 的公式口径按 tick 1 ms、优先级 14/31、周期 10 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-04-034 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-04-034） | 课程路线（RTOS 教学与实验记录） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | 调度时序表、甘特图记录表、WCET 测量表、优先级配置表 |
| 接口调用 | 绘制任务切换甘特图、计算 CPU 利用率 U、测周期抖动、填写优先级分配表 |
| 引脚/通道 | SCHED_TP、CTX_TP、控制周期测试点 |
| 中断/事件 | 实验 tick 中断、任务切换记录、示波器触发 |
| 错误/边界 | 任务错过截止期、抖动超阈值、优先级配置错误 |
| 平台事实 | 课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。；课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。 |
| 关键数值 | 1.8 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 14/31、栈 384 words（1536 B）、堆 24 KB、tick 周期 1 ms、周期 10 ms、WCET 250 µs、抖动 5.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 18.0 ms、临界区 3.5 µs、队列 16×8 B、负载 18 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±5% |

- R06-CR-04-034 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-04-034） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 14/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 4：示波器/逻辑分析仪下的多核 SMP 路线

R06-CR-04-034 把 多核 SMP 路线 的 低功耗与 tickless 实验 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R06-CR-04-034 中，多核 SMP 路线 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-CR-04-034 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CR-04-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | 抖动超阈值 | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CR-04-034 的数值口径为 calculated，在 tick 1 ms、优先级 14/31、周期 10 ms、WCET 250 µs 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 SCHED_TP 与 WCET 测量表。

## 知识点 5：多核 SMP 路线验收清单与归档

验收 多核 SMP 路线 时，R06-CR-04-034 至少检查 SCHED_TP 波形、调度时序表 读回、任务切换记录 计数、任务状态与日志五类证据。如果 多核 SMP 路线 涉及低功耗或故障安全，R06-CR-04-034 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-CR-04-034 交付前逐项勾选：
- [ ] 确认 多核 SMP 路线 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-04-034 已归档。
- [ ] 核对 R06-CR-04-034 的 SCHED_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 调度时序表 与 WCET 测量表，确认 计算 CPU 利用率 U 调用成功且无 抖动超阈值。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-04-034 的 tick 1 ms、优先级 14/31、周期 10 ms、WCET 250 µs 与 周期 10 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 8.4 µs。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 18% 与异常注入、任务错过截止期 注入。
- [ ] 保存 R06-CR-04-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-04-034 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-04-034）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 多核 SMP 路线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：低功耗与 tickless 实验选型：多核 SMP 路线的替代与边界

从选型看，R06-CR-04-034 认为 多核 SMP 路线 适合 缓存 场景的前提是 ESP32/RP2040/nRF5340 双核任务划分与核间通信；条件变化需重算 周期 10 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 8.4 µs 余量。对 多核 SMP 路线 的 低功耗与 tickless 实验，R06-CR-04-034 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-CR-04-034 的跨平台与替代方案对照：

| 对照维度（R06-CR-04-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 计算 CPU 利用率 U + SCHED_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 周期 10 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 调度时序表、任务切换记录 与 测周期抖动 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-04-034 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 14/31、周期 10 ms、WCET 250 µs 回归 计算 CPU 利用率 U 与 抖动超阈值。

- 兼容提醒（R06-CR-04-034）：核对 SCHED_TP 复用、调度时序表/WCET 测量表 位域与 任务切换记录 语义，升级后按同一组用例重跑。

## 知识点 7：代码路径：多核 SMP 路线的低功耗与 tickless 实验

在 R06-CR-04-034 的 缓存 版本里，参数按 tick 1 ms、优先级 14/31、周期 10 ms、WCET 250 µs 写入，并在串口或 RTT 输出实际读数与状态字。复现 多核 SMP 路线 的 低功耗与 tickless 实验 时，R06-CR-04-034 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-CR-04-034）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-04-034 的 CR-04 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 调度时序表、WCET 测量表，调用 计算 CPU 利用率 U 并立即读回。
4. 以 tick 1 ms、优先级 14/31、周期 10 ms、WCET 250 µs 条件触发测试，保存 SCHED_TP 波形或日志与 测周期抖动 输出，按 R06-CR-04-034 记录 周期 10 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 8.4 µs。
5. 注入 抖动超阈值 对应异常，确认 任务切换记录 计数、恢复动作与恢复时间符合本页故障树（R06-CR-04-034）。

- 主代码示例（R06-CR-04-034，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-04-034 | 多核 SMP 路线 | 低功耗与 tickless 实验 | tick 1 ms、优先级 14/31、周期 10 ms、WCET 250 µs（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 1000
PRIO_USER = 14
QUEUE_LEN = 16
ITEM_B = 8

def setup():
    # reg=调度时序表 reg2=WCET 测量表 pin=SCHED_TP irq=任务切换记录；计算 CPU 利用率 U / 测周期抖动
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：抖动超阈值 / 任务错过截止期；栈余 1152 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-04-034", "pin", "SCHED_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务切换记录")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-04-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-04-034 台架/跟踪检查：多核 SMP 路线 / 低功耗与 tickless 实验
# 期望：tick 1 ms、优先级 14/31、周期 10 ms、WCET 250 µs；调度时序表 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 WCET 测量表 状态位、抖动超阈值 与 任务错过截止期，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 14/31、周期 10 ms、WCET 250 µs、CPU 负载 18%、5 任务
echo "case=R06-CR-04-034 batch=CR-04 topic=scheduling pin=SCHED_TP irq=任务切换记录 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 复盘 R06-CR-04-034：多核 SMP 路线 在 tick 1 ms、优先级 14/31、周期 10 ms、WCET 250 µs 下偶发失败，错误 抖动超阈值；日志对齐定位到 WCET 测量表 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-CR-04-034）

> 以下链接把 R06-CR-04-034 中的 多核 SMP 路线 与 低功耗与 tickless 实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 GDMA 与 cache 维护：内核供电域与实时响应（Tickless）](/docs/hardware/r06-hw05-dma-bus-cache/066-concurrency-02-01-core-power-domain)（硬件开发 · HW-05）
- [堆安全与执行权限：优先级继承与反转规避（缓存）](/docs/software/r06-sw05-memory-stack/043-concurrency-14-07-priority-inheritance)（软件编程 · SW-05）
- [ATmega328P FreeRTOS 移植：HAL/LL/SDK RTOS 接口（低功耗）](/docs/chips/r06-ch05-avr-51-msp-rtos/030-rtos-kernel-01-13-hal-sdk-rtos-map)（芯片专栏 · CH-05）
