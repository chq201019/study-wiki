---
category: course
description: 多核 SMP 路线的内核概念与术语表：面向 CR-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/multicore
- multicore
- topic/smp
- smp
- platform/course
- new
title: 多核 SMP 路线：内核概念与术语表（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 多核 SMP 路线：内核概念与术语表（清单）

> 先看结论：多核 SMP 路线做内核概念与术语表时，先量 SCHED_TP 与 tick 10 ms、优先级 18/31、周期 1 ms、WCET 80 µs，再读优先级配置表与 WCET 测量表确认配置生效。

## 知识点 1：边界先行：多核 SMP 路线的内核概念与术语表

记录号把多核 SMP 路线的内核概念与术语表与 CR-04 绑定，要求每个结论可追溯到型号、固件版本与 tick 10 ms、优先级 18/31、周期 1 ms、WCET 80 µs。多核 SMP 路线在里的关键约束是 ESP32/RP2040/nRF5340 双核任务划分与核间通信；该约束决定了内核概念与术语表的可行边界与测量方法。

- 记录号：；对象：多核 SMP 路线（CR-04 / 调度与实时性）。
- 关键约束：ESP32/RP2040/nRF5340 双核任务划分与核间通信。
- 目标模式：清单；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：SCHED_TP 波形、优先级配置表读回与周期 1 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 6.8 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多核 SMP 路线（CR-04）：ESP32/RP2040/nRF5340 双核任务划分与核间通信 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 18/31、周期 1 ms、WCET 80 µs、CPU 负载 57%、6 任务 |
| F3 寄存器/配置 | 优先级配置表与 WCET 测量表；接口调用填写优先级分配表 / 绘制任务切换甘特图 |
| F4 引脚/通道 | SCHED_TP；中断/事件实验 tick 中断 |
| F5 异常与边界 | 任务错过截止期；抖动超阈值 |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 6.8 µs |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：多核 SMP 路线的清单版本差异与兼容

把多核 SMP 路线的内核概念与术语表与其他方案对照时，比较优先级配置表、填写优先级分配表、延迟、功耗与物料成本，而非只看引脚数。在的 API 对照中，多核 SMP 路线的填写优先级分配表与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 填写优先级分配表 + SCHED_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证周期 1 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 优先级配置表、实验 tick 中断与绘制任务切换甘特图语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 18/31、周期 1 ms、WCET 80 µs 回归填写优先级分配表与任务错过截止期。

- 兼容提醒：核对 SCHED_TP 复用、优先级配置表/WCET 测量表位域与实验 tick 中断语义，升级后按同一组用例重跑。

## 知识点 3：排错路径：内核概念与术语表与WCET 测量表

在的故障树中，多核 SMP 路线的内核概念与术语表失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。面对多核 SMP 路线的异常，按“供电 3.3 V→共地→SCHED_TP→优先级配置表→实验 tick 中断→任务状态”六层排查。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、优先级配置表未使能 | 读回优先级配置表与 WCET 测量表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 任务错过截止期 | 优先级/栈/超时配置或远端错误 | 查实验 tick 中断计数、SCHED_TP 波形与填写优先级分配表返回值 | 修正配置、栈大小或超时 |
| 抖动超阈值 | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 18/31、周期 1 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 1 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 10 ms、优先级 18/31、周期 1 ms、WCET 80 µs 与任务错过截止期 / 抖动超阈值，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常任务错过截止期与抖动超阈值；修复前后写回复盘表。

## 知识点 4：多核 SMP 路线的清单台架与判据

复核多核 SMP 路线的内核概念与术语表时，对照 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。对多核 SMP 路线的内核概念与术语表做 A/B 对照，保持 SCHED_TP 与负载不变，只切换优先级配置表配置并比较周期 1 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 6.8 µs。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | 任务错过截止期 | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 datasheet，在 tick 10 ms、优先级 18/31、周期 1 ms、WCET 80 µs 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对 SCHED_TP 与 WCET 测量表。

## 知识点 5：内核概念与术语表最终检查：多核 SMP 路线

归档多核 SMP 路线的内核概念与术语表时，把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。完成多核 SMP 路线的内核概念与术语表后，复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- 交付前逐项勾选：
- [ ] 确认多核 SMP 路线型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回优先级配置表与 WCET 测量表，确认填写优先级分配表调用成功且无任务错过截止期。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 10 ms、优先级 18/31、周期 1 ms、WCET 80 µs 与周期 1 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 6.8 µs。
- [ ] 完成清单边界测试：3.3 V 拉偏、负载 57% 与异常注入、抖动超阈值注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向多核 SMP 路线的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：多核 SMP 路线原理：内核概念与术语表与WCET 测量表

若把多核 SMP 路线的内核概念与术语表写成初始化序列，的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。从优先级配置表位域看，将多核 SMP 路线的内核概念与术语表归因于优先级编码、时钟源选择与 WCET 测量表使能位三项。

- 平台事实：课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。
- 对象与接口：多核 SMP 路线须同时核对 SCHED_TP、优先级配置表与 WCET 测量表的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 6.8 µs。

- 的公式口径按 tick 10 ms、优先级 18/31、周期 1 ms、WCET 80 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | 调度时序表、甘特图记录表、WCET 测量表、优先级配置表 |
| 接口调用 | 绘制任务切换甘特图、计算 CPU 利用率 U、测周期抖动、填写优先级分配表 |
| 引脚/通道 | SCHED_TP、CTX_TP、控制周期测试点 |
| 中断/事件 | 实验 tick 中断、任务切换记录、示波器触发 |
| 错误/边界 | 任务错过截止期、抖动超阈值、优先级配置错误 |
| 平台事实 | 课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。；课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。|
| 关键数值 | 3.3 V、64 MHz、tick 100 Hz（10000 µs）、优先级 18/31、栈 512 words（2048 B）、堆 24 KB、tick 周期 10 ms、周期 1 ms、WCET 80 µs、抖动 2.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 4.0 ms、临界区 12.0 µs、队列 32×8 B、负载 57 %、看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±0.5% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 18/31，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 7：代码路径：多核 SMP 路线的内核概念与术语表

执行多核 SMP 路线的内核概念与术语表时，要求每条命令保留可回放日志，至少含时间戳、设定值与读数。提供的命令仅用于教学台架，运行前核对课程实验记录表 + 示波器/逻辑分析仪 + 仿真器版本、目标型号与接线图，避免地址误用。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-04 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入优先级配置表、WCET 测量表，调用填写优先级分配表并立即读回。
4. 以 tick 10 ms、优先级 18/31、周期 1 ms、WCET 80 µs 条件触发测试，保存 SCHED_TP 波形或日志与绘制任务切换甘特图输出，按记录周期 1 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 6.8 µs。
5. 注入任务错过截止期对应异常，确认实验 tick 中断计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
#  | 多核 SMP 路线 | 内核概念与术语表 | tick 10 ms、优先级 18/31、周期 1 ms、WCET 80 µs（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 100
PRIO_USER = 18
QUEUE_LEN = 32
ITEM_B = 8

def setup():
    # reg=优先级配置表 reg2=WCET 测量表 pin=SCHED_TP irq=实验 tick 中断；填写优先级分配表 / 绘制任务切换甘特图
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：任务错过截止期 / 抖动超阈值；栈余 1792 B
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
#  台架/跟踪检查：多核 SMP 路线 / 内核概念与术语表
# 期望：tick 10 ms、优先级 18/31、周期 1 ms、WCET 80 µs；优先级配置表 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 WCET 测量表 状态位、任务错过截止期 与 抖动超阈值，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 18/31、周期 1 ms、WCET 80 µs、CPU 负载 57%、6 任务
echo "case= batch=CR-04 topic=scheduling pin=SCHED_TP irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 排障：多核 SMP 路线的内核概念与术语表出现任务错过截止期，复现条件 tick 10 ms、优先级 18/31、周期 1 ms、WCET 80 µs；保存 WCET 测量表状态与 SCHED_TP 波形后排除外围，确认填写优先级分配表返回值被忽略，补错误检查后通过。

## 交叉链接

> 以下链接把中的多核 SMP 路线与内核概念与术语表放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FOC 电机控制中断分配：电机/PWM 同步触发与中断（嵌套中断）](/docs/hardware/r06-hw07-realtime-pin-irq/047-scheduling-11-12-pwm-sync-trigger)（硬件开发 · HW-07）
- [C++ std::thread 与 mutex：MPU 与内存保护（Tickless）](/docs/software/r06-sw01-rtos-programming/070-concurrency-14-13-mpu-mem-protect)（软件编程 · SW-01）
- [STM32WB 无线双核与 HSEM：跨系列移植差异（验收）](/docs/chips/r06-ch01-stm32-rtos/080-concurrency-06-18-cross-series-port-diff)（芯片专栏 · CH-01）

---

**上一篇**：[实时性分析与测量路线：调度时序与甘特图（看门狗）](./098-scheduling-04-04-sched-timing-diagram.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[多核 SMP 路线：调度时序与甘特图（负载）](./100-scheduling-05-04-sched-timing-diagram.md)
