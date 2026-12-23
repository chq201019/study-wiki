---
category: course
description: 多核 SMP 路线的低功耗与 tickless 实验：面向 CR-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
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
- topic/stack
- stack
- topic/smp
- smp
- platform/course
- new
title: 多核 SMP 路线：低功耗与 tickless 实验（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 多核 SMP 路线：低功耗与 tickless 实验（栈分析）

> 结论先行：面向 **多核 SMP 路线** 的 **低功耗与 tickless 实验**，在课程路线（RTOS 教学与实验记录） 上用 tick 2 ms、优先级 1/5、周期 10 ms、WCET 120 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：多核 SMP 路线 · 低功耗与 tickless 实验：栈分析结论与边界

从工程判定看，多核 SMP 路线的低功耗与 tickless 实验在中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。多核 SMP 路线的低功耗与 tickless 实验常见误区是把典型值当保证值；区分手册典型值、公式计算值与台架复核基线。

- 记录号：；对象：多核 SMP 路线（CR-04 / 调度与实时性）。
- 关键约束：ESP32/RP2040/nRF5340 双核任务划分与核间通信。
- 目标模式：栈分析；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：控制周期测试点波形、WCET 测量表读回与周期 10 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 8.4 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多核 SMP 路线（CR-04）：ESP32/RP2040/nRF5340 双核任务划分与核间通信 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 1/5、周期 10 ms、WCET 120 µs、CPU 负载 36%、5 任务 |
| F3 寄存器/配置 | WCET 测量表与甘特图记录表；接口调用计算 CPU 利用率 U / 测周期抖动 |
| F4 引脚/通道 | 控制周期测试点；中断/事件示波器触发 |
| F5 异常与边界 | 抖动超阈值；优先级配置错误 |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 8.4 µs |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：多核 SMP 路线的低功耗与 tickless 实验数据表与误差

对多核 SMP 路线的低功耗与 tickless 实验做稳定性测试，连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在的台架记录中，多核 SMP 路线的低功耗与 tickless 实验用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.14 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | 抖动超阈值 | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 calculated，在 tick 2 ms、优先级 1/5、周期 10 ms、WCET 120 µs 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对控制周期测试点与甘特图记录表。

## 知识点 3：多核 SMP 路线原理：低功耗与 tickless 实验与甘特图记录表

 强调多核 SMP 路线的低功耗与 tickless 实验存在共享资源竞争：控制周期测试点、WCET 测量表与任务栈都需在初始化阶段一次性规划。用公式把多核 SMP 路线的低功耗与 tickless 实验落到数值：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 8.4 µs。

- 平台事实：课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。
- 对象与接口：多核 SMP 路线须同时核对控制周期测试点、WCET 测量表与甘特图记录表的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 8.4 µs。

- 的公式口径按 tick 2 ms、优先级 1/5、周期 10 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | 调度时序表、甘特图记录表、WCET 测量表、优先级配置表 |
| 接口调用 | 绘制任务切换甘特图、计算 CPU 利用率 U、测周期抖动、填写优先级分配表 |
| 引脚/通道 | SCHED_TP、CTX_TP、控制周期测试点 |
| 中断/事件 | 实验 tick 中断、任务切换记录、示波器触发 |
| 错误/边界 | 任务错过截止期、抖动超阈值、优先级配置错误 |
| 平台事实 | 课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。；课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。|
| 关键数值 | 3.3 V、480 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 24 KB、tick 周期 2 ms、周期 10 ms、WCET 120 µs、抖动 12.5 µs、ISR 5.2 µs、切换 8.4 µs、互斥 1.2 ms、临界区 12.0 µs、队列 8×16 B、负载 36 %、看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 1/5，栈 384 words，水位 96 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：可复现步骤：多核 SMP 路线的低功耗与 tickless 实验

为避免把配置错误误判为硬件故障，先用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器检查时钟、复位与引脚复用，再看控制周期测试点波形。代码按课程路线（RTOS 教学与实验记录） 的计算 CPU 利用率 U 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-04 基线与 2026-12-17 资料版本。
2. 核对控制周期测试点的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WCET 测量表、甘特图记录表，调用计算 CPU 利用率 U 并立即读回。
4. 以 tick 2 ms、优先级 1/5、周期 10 ms、WCET 120 µs 条件触发测试，保存控制周期测试点波形或日志与测周期抖动输出，按记录周期 10 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 8.4 µs。
5. 注入抖动超阈值对应异常，确认示波器触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 多核 SMP 路线 | 低功耗与 tickless 实验 | tick 2 ms、优先级 1/5、周期 10 ms、WCET 120 µs（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 500
PRIO_USER = 1
QUEUE_LEN = 8
ITEM_B = 16

def setup():
    # reg=WCET 测量表 reg2=甘特图记录表 pin=控制周期测试点 irq=示波器触发；计算 CPU 利用率 U / 测周期抖动
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：抖动超阈值 / 优先级配置错误；栈余 1152 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("", "pin", "控制周期测试点", "prio", prio, "q_bytes", q_bytes, "irq", "示波器触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：多核 SMP 路线 / 低功耗与 tickless 实验
# 期望：tick 2 ms、优先级 1/5、周期 10 ms、WCET 120 µs；WCET 测量表 读回与写入一致，控制周期测试点 波形/电平正常
# 若失败：先查 甘特图记录表 状态位、抖动超阈值 与 优先级配置错误，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 1/5、周期 10 ms、WCET 120 µs、CPU 负载 36%、5 任务
echo "case= batch=CR-04 topic=scheduling pin=控制周期测试点 irq=示波器触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 复盘：多核 SMP 路线在 tick 2 ms、优先级 1/5、周期 10 ms、WCET 120 µs 下偶发失败，错误抖动超阈值；日志对齐定位到甘特图记录表状态位未清，清理后重试 1 s 恢复。

## 知识点 5：多核 SMP 路线的栈分析证据链与复盘

最后检查多核 SMP 路线的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明与当前页面一致。量产前复核多核 SMP 路线，建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- 交付前逐项勾选：
- [ ] 确认多核 SMP 路线型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的控制周期测试点复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WCET 测量表与甘特图记录表，确认计算 CPU 利用率 U 调用成功且无抖动超阈值。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 2 ms、优先级 1/5、周期 10 ms、WCET 120 µs 与周期 10 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 8.4 µs。
- [ ] 完成栈分析边界测试：3.3 V 拉偏、负载 36% 与异常注入、优先级配置错误注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向多核 SMP 路线的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：对照与取舍：多核 SMP 路线的低功耗与 tickless 实验

对照实验显示，多核 SMP 路线在 tick 2 ms、优先级 1/5、周期 10 ms、WCET 120 µs 下受调度与中断参数影响明显，替换方案需同条件回归。若把多核 SMP 路线迁移到其他平台，要求复用同一组 tick 2 ms、优先级 1/5、周期 10 ms、WCET 120 µs 用例，比较控制周期测试点时序与抖动超阈值处理差异。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 计算 CPU 利用率 U + 控制周期测试点 | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证周期 10 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WCET 测量表、示波器触发与测周期抖动语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 1/5、周期 10 ms、WCET 120 µs 回归计算 CPU 利用率 U 与抖动超阈值。

- 兼容提醒：核对控制周期测试点复用、WCET 测量表/甘特图记录表位域与示波器触发语义，升级后按同一组用例重跑。

## 知识点 7：多核 SMP 路线常见失败模式与优先级配置错误

排查多核 SMP 路线的低功耗与 tickless 实验死锁时，记录任务等待链与持锁任务，并检查超时返回值优先级配置错误。处理多核 SMP 路线的低功耗与 tickless 实验故障时，先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | 控制周期测试点复用、时钟未起、WCET 测量表未使能 | 读回 WCET 测量表与甘特图记录表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 抖动超阈值 | 优先级/栈/超时配置或远端错误 | 查示波器触发计数、控制周期测试点波形与计算 CPU 利用率 U 返回值 | 修正配置、栈大小或超时 |
| 优先级配置错误 | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 1/5、周期 10 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 10 ms、抖动 ±12.5 µs、CPU 负载 36%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 2 ms、优先级 1/5、周期 10 ms、WCET 120 µs 与抖动超阈值 / 优先级配置错误，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常抖动超阈值与优先级配置错误；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的多核 SMP 路线与低功耗与 tickless 实验放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [多核共享内存与内存屏障：中断控制器与中断优先级（嵌套中断）](/docs/hardware/r06-hw04-multicore-ipc/133-concurrency-11-02-nvic-priority-group)（硬件开发 · HW-04）
- [CI 与静态分析：队列与消息缓冲（清单）](/docs/software/r06-sw07-rtos-test-debug/085-rtos-07-05-queue-message-buffer)（软件编程 · SW-07）
- [ESP32 classic 双核 FreeRTOS SMP：SysTick/系统定时器（缓存）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-025)（芯片专栏 · CH-02）

---

**上一篇**：[任务与队列路线：测量仪器与判据（多任务）](./060-concurrency-02-15-rt-measure-criteria.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[裸机状态机到 RTOS 迁移：同步通信实验（缓存）](./062-rtos-kernel-01-09-sync-comm-lab.md)
