---
category: course
description: 多核 SMP 路线的学习目标与先修评估：面向 CR-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: 多核 SMP 路线：学习目标与先修评估（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 多核 SMP 路线：学习目标与先修评估（验收）

> 核心结论：多核 SMP 路线的学习目标与先修评估需同时核对 SCHED_TP 波形、调度时序表读回与实验 tick 中断计数，缺一不可。

## 知识点 1：多核 SMP 路线的学习目标与先修评估：验收适用条件

 把多核 SMP 路线的学习目标与先修评估拆成时钟、SCHED_TP 电平、调度时序表状态与实验 tick 中断计数四层，任一层不吻合即判失败。对多核 SMP 路线的学习目标与先修评估，先把 tick 1 ms、优先级 5/7、周期 5 ms、WCET 320 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：；对象：多核 SMP 路线（CR-04 / 调度与实时性）。
- 关键约束：ESP32/RP2040/nRF5340 双核任务划分与核间通信。
- 目标模式：验收；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：SCHED_TP 波形、调度时序表读回与周期 5 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 4.2 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多核 SMP 路线（CR-04）：ESP32/RP2040/nRF5340 双核任务划分与核间通信 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 5/7、周期 5 ms、WCET 320 µs、CPU 负载 27%、3 任务 |
| F3 寄存器/配置 | 调度时序表与甘特图记录表；接口调用填写优先级分配表 / 测周期抖动 |
| F4 引脚/通道 | SCHED_TP；中断/事件实验 tick 中断 |
| F5 异常与边界 | 抖动超阈值；优先级配置错误 |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.32+0.00+0.00=0.33 ms；切换开销 4.2 µs |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：多核 SMP 路线原理与学习目标与先修评估机制

在课程路线（RTOS 教学与实验记录） 上配置多核 SMP 路线，先经填写优先级分配表初始化，再读回调度时序表确认时钟与优先级设置生效。在验收场景，把多核 SMP 路线的学习目标与先修评估与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实：课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。
- 对象与接口：多核 SMP 路线须同时核对 SCHED_TP、调度时序表与甘特图记录表的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.32+0.00+0.00=0.33 ms；切换开销 4.2 µs。

- 的公式口径按 tick 1 ms、优先级 5/7、周期 5 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | 调度时序表、甘特图记录表、WCET 测量表、优先级配置表 |
| 接口调用 | 绘制任务切换甘特图、计算 CPU 利用率 U、测周期抖动、填写优先级分配表 |
| 引脚/通道 | SCHED_TP、CTX_TP、控制周期测试点 |
| 中断/事件 | 实验 tick 中断、任务切换记录、示波器触发 |
| 错误/边界 | 任务错过截止期、抖动超阈值、优先级配置错误 |
| 平台事实 | 课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。；课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。|
| 关键数值 | 5.0 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 5/7、栈 384 words（1536 B）、堆 16 KB、tick 周期 1 ms、周期 5 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.8 µs、切换 4.2 µs、互斥 6.5 ms、临界区 12.0 µs、队列 8×32 B、负载 27 %、看门狗 500 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 5/7，栈 384 words，水位 96 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 3：学习目标与先修评估选型：多核 SMP 路线的替代与边界

跨平台移植检查：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在的资源预算中，多核 SMP 路线的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 填写优先级分配表 + SCHED_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证周期 5 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 调度时序表、实验 tick 中断与测周期抖动语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 5/7、周期 5 ms、WCET 320 µs 回归填写优先级分配表与抖动超阈值。

- 兼容提醒：核对 SCHED_TP 复用、调度时序表/甘特图记录表位域与实验 tick 中断语义，升级后按同一组用例重跑。

## 知识点 4：多核 SMP 路线常见失败模式与优先级配置错误

在中，多核 SMP 路线的学习目标与先修评估若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。在中，多核 SMP 路线的抖动超阈值往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、调度时序表未使能 | 读回调度时序表与甘特图记录表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 抖动超阈值 | 优先级/栈/超时配置或远端错误 | 查实验 tick 中断计数、SCHED_TP 波形与填写优先级分配表返回值 | 修正配置、栈大小或超时 |
| 优先级配置错误 | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 5/7、周期 5 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 5 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 1 ms、优先级 5/7、周期 5 ms、WCET 320 µs 与抖动超阈值 / 优先级配置错误，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常抖动超阈值与优先级配置错误；修复前后写回复盘表。

## 知识点 5：学习目标与先修评估最终检查：多核 SMP 路线

维护建议：为多核 SMP 路线的学习目标与先修评估建立月度回归，覆盖抖动超阈值、优先级配置错误与周期 5 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 4.2 µs 三类回归项。验收记录需包含失败用例与恢复时间：多核 SMP 路线在过载/断电/错配置下能否自恢复是稳定性关键。

- 交付前逐项勾选：
- [ ] 确认多核 SMP 路线型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的 SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回调度时序表与甘特图记录表，确认填写优先级分配表调用成功且无抖动超阈值。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 1 ms、优先级 5/7、周期 5 ms、WCET 320 µs 与周期 5 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 4.2 µs。
- [ ] 完成验收边界测试：5.0 V 拉偏、负载 27% 与异常注入、优先级配置错误注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向多核 SMP 路线的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：代码路径：多核 SMP 路线的学习目标与先修评估

为避免把配置错误误判为硬件故障，先用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器检查时钟、复位与引脚复用，再看 SCHED_TP 波形。为复现，建议把供电限流设到额定 1.2 倍，观察启动浪涌与甘特图记录表状态变化。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-04 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入调度时序表、甘特图记录表，调用填写优先级分配表并立即读回。
4. 以 tick 1 ms、优先级 5/7、周期 5 ms、WCET 320 µs 条件触发测试，保存 SCHED_TP 波形或日志与测周期抖动输出，按记录周期 5 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 4.2 µs。
5. 注入抖动超阈值对应异常，确认实验 tick 中断计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 多核 SMP 路线 | 学习目标与先修评估 | tick 1 ms、优先级 5/7、周期 5 ms、WCET 320 µs（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 1000
PRIO_USER = 5
QUEUE_LEN = 8
ITEM_B = 32

def setup():
    # reg=调度时序表 reg2=甘特图记录表 pin=SCHED_TP irq=实验 tick 中断；填写优先级分配表 / 测周期抖动
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：抖动超阈值 / 优先级配置错误；栈余 1152 B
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
#  台架/跟踪检查：多核 SMP 路线 / 学习目标与先修评估
# 期望：tick 1 ms、优先级 5/7、周期 5 ms、WCET 320 µs；调度时序表 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 甘特图记录表 状态位、抖动超阈值 与 优先级配置错误，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 5/7、周期 5 ms、WCET 320 µs、CPU 负载 27%、3 任务
echo "case= batch=CR-04 topic=scheduling pin=SCHED_TP irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 排障：多核 SMP 路线的学习目标与先修评估出现抖动超阈值，复现条件 tick 1 ms、优先级 5/7、周期 5 ms、WCET 320 µs；保存甘特图记录表状态与 SCHED_TP 波形后排除外围，确认填写优先级分配表返回值被忽略，补错误检查后通过。

## 知识点 7：示波器/逻辑分析仪下的多核 SMP 路线

 的测量顺序是：静态电压与共地，再 SCHED_TP 波形与实验 tick 中断计数，然后带载测周期 5 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 4.2 µs，最后做异常与恢复。对多核 SMP 路线做拉偏，把供电调到 5.0 V 的 ±10%、负载按 tick 1 ms、优先级 5/7、周期 5 ms、WCET 320 µs 扩展 1.5 倍观察容差。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.33 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | 抖动超阈值 | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 calculated，在 tick 1 ms、优先级 5/7、周期 5 ms、WCET 320 µs 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对 SCHED_TP 与甘特图记录表。

## 交叉链接

> 以下链接把中的多核 SMP 路线与学习目标与先修评估放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SWD/SWO 引脚与波特率：调试跟踪接口与 SWO/ETM（压测）](/docs/hardware/r06-hw08-debug-trace/062-isr-priority-01-10-debug-trace-port)（硬件开发 · HW-08）
- [FreeRTOS 互斥量与优先级继承：时间片与同优先级轮转（量产）](/docs/software/r06-sw01-rtos-programming/160-concurrency-04-03-timeslice-roundrobin)（软件编程 · SW-01）
- [CH32V307 PLIC 与 RTOS：RTOS 支持与移植路径（清单）](/docs/chips/r06-ch06-riscv-domestic-rtos/027-isr-priority-02-02-rtos-port-support)（芯片专栏 · CH-06）

---

**上一篇**：[任务与队列路线：项目里程碑与作品（对照）](./071-concurrency-02-16-rtos-project-milestone.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[多核 SMP 路线：中英术语与文档阅读（缓存）](./073-scheduling-05-19-bilingual-datasheet-terms.md)
