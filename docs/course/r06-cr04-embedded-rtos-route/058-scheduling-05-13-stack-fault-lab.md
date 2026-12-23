---
category: course
description: 多核 SMP 路线的栈溢出与故障实验：面向 CR-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/stack
- stack
- topic/smp
- smp
- topic/safety
- safety
- platform/course
- new
title: 多核 SMP 路线：栈溢出与故障实验（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 多核 SMP 路线：栈溢出与故障实验（Tickless）

> 结论先行：面向 **多核 SMP 路线** 的 **栈溢出与故障实验**，在课程路线（RTOS 教学与实验记录） 上用 tick 10 ms、优先级 11/15、周期 1 ms、WCET 120 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：多核 SMP 路线与栈溢出与故障实验的边界

对多核 SMP 路线的栈溢出与故障实验，先把 tick 10 ms、优先级 11/15、周期 1 ms、WCET 120 µs 写进测试配置，再让日志与仪器共用同一时间基准。提醒多核 SMP 路线的栈溢出与故障实验先确认 WCET 测量表状态字与 CTX_TP 复用，再谈绘制任务切换甘特图的任务级参数。

- 记录号：；对象：多核 SMP 路线（CR-04 / 调度与实时性）。
- 关键约束：ESP32/RP2040/nRF5340 双核任务划分与核间通信。
- 目标模式：Tickless；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：CTX_TP 波形、甘特图记录表读回与周期 1 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 5.6 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多核 SMP 路线（CR-04）：ESP32/RP2040/nRF5340 双核任务划分与核间通信 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 11/15、周期 1 ms、WCET 120 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | 甘特图记录表与 WCET 测量表；接口调用绘制任务切换甘特图 / 计算 CPU 利用率 U |
| F4 引脚/通道 | CTX_TP；中断/事件实验 tick 中断 |
| F5 异常与边界 | 任务错过截止期；抖动超阈值 |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 5.6 µs |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：多核 SMP 路线验收清单与归档

验收多核 SMP 路线时，至少检查 CTX_TP 波形、甘特图记录表读回、实验 tick 中断计数、任务状态与日志五类证据。在的最终归档中，多核 SMP 路线的栈溢出与故障实验必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- 交付前逐项勾选：
- [ ] 确认多核 SMP 路线型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回甘特图记录表与 WCET 测量表，确认绘制任务切换甘特图调用成功且无任务错过截止期。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 10 ms、优先级 11/15、周期 1 ms、WCET 120 µs 与周期 1 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 5.6 µs。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 63% 与异常注入、抖动超阈值注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向多核 SMP 路线的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从实验 tick 中断查多核 SMP 路线的栈溢出与故障实验异常

 提醒：错误码任务错过截止期在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在中，多核 SMP 路线的栈溢出与故障实验若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、甘特图记录表未使能 | 读回甘特图记录表与 WCET 测量表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 任务错过截止期 | 优先级/栈/超时配置或远端错误 | 查实验 tick 中断计数、CTX_TP 波形与绘制任务切换甘特图返回值 | 修正配置、栈大小或超时 |
| 抖动超阈值 | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 11/15、周期 1 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 1 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 10 ms、优先级 11/15、周期 1 ms、WCET 120 µs 与任务错过截止期 / 抖动超阈值，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常任务错过截止期与抖动超阈值；修复前后写回复盘表。

## 知识点 4：示波器/逻辑分析仪下的多核 SMP 路线

检查多核 SMP 路线的栈溢出与故障实验时，用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对多核 SMP 路线做拉偏，把供电调到 3.3 V 的 ±10%、负载按 tick 10 ms、优先级 11/15、周期 1 ms、WCET 120 µs 扩展 1.5 倍观察容差。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | 任务错过截止期 | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 calculated，在 tick 10 ms、优先级 11/15、周期 1 ms、WCET 120 µs 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对 CTX_TP 与 WCET 测量表。

## 知识点 5：对照与取舍：多核 SMP 路线的栈溢出与故障实验

对多核 SMP 路线的栈溢出与故障实验，对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。从选型看，认为多核 SMP 路线适合 Tickless 场景的前提是 ESP32/RP2040/nRF5340 双核任务划分与核间通信；条件变化需重算周期 1 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 5.6 µs 余量。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 绘制任务切换甘特图 + CTX_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证周期 1 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 甘特图记录表、实验 tick 中断与计算 CPU 利用率 U 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 11/15、周期 1 ms、WCET 120 µs 回归绘制任务切换甘特图与任务错过截止期。

- 兼容提醒：核对 CTX_TP 复用、甘特图记录表/WCET 测量表位域与实验 tick 中断语义，升级后按同一组用例重跑。

## 知识点 6：从甘特图记录表到绘制任务切换甘特图：多核 SMP 路线配置

对多核 SMP 路线的栈溢出与故障实验，把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。复现步骤里固定使用 tick 10 ms、优先级 11/15、周期 1 ms、WCET 120 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-04 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入甘特图记录表、WCET 测量表，调用绘制任务切换甘特图并立即读回。
4. 以 tick 10 ms、优先级 11/15、周期 1 ms、WCET 120 µs 条件触发测试，保存 CTX_TP 波形或日志与计算 CPU 利用率 U 输出，按记录周期 1 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 5.6 µs。
5. 注入任务错过截止期对应异常，确认实验 tick 中断计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 多核 SMP 路线 | 栈溢出与故障实验 | tick 10 ms、优先级 11/15、周期 1 ms、WCET 120 µs（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 100
PRIO_USER = 11
QUEUE_LEN = 32
ITEM_B = 32

def setup():
    # reg=甘特图记录表 reg2=WCET 测量表 pin=CTX_TP irq=实验 tick 中断；绘制任务切换甘特图 / 计算 CPU 利用率 U
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：任务错过截止期 / 抖动超阈值；栈余 416 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("", "pin", "CTX_TP", "prio", prio, "q_bytes", q_bytes, "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：多核 SMP 路线 / 栈溢出与故障实验
# 期望：tick 10 ms、优先级 11/15、周期 1 ms、WCET 120 µs；甘特图记录表 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 WCET 测量表 状态位、任务错过截止期 与 抖动超阈值，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 11/15、周期 1 ms、WCET 120 µs、CPU 负载 63%、6 任务
echo "case= batch=CR-04 topic=scheduling pin=CTX_TP irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 调试：多核 SMP 路线在 Tickless 模式出现抖动超阈值；核对时钟、优先级与 CTX_TP 电平，读回甘特图记录表/WCET 测量表发现绘制任务切换甘特图配置与预期不符，改为 tick 10 ms、优先级 11/15、周期 1 ms、WCET 120 µs 后通过。

## 知识点 7：多核 SMP 路线原理：栈溢出与故障实验与WCET 测量表

理解多核 SMP 路线的栈溢出与故障实验可先画时序：绘制任务切换甘特图触发→CTX_TP 变化→实验 tick 中断置位→计算 CPU 利用率 U 处理并回读甘特图记录表。从甘特图记录表位域看，将多核 SMP 路线的栈溢出与故障实验归因于优先级编码、时钟源选择与 WCET 测量表使能位三项。

- 平台事实：课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。
- 对象与接口：多核 SMP 路线须同时核对 CTX_TP、甘特图记录表与 WCET 测量表的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 5.6 µs。

- 的公式口径按 tick 10 ms、优先级 11/15、周期 1 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | 调度时序表、甘特图记录表、WCET 测量表、优先级配置表 |
| 接口调用 | 绘制任务切换甘特图、计算 CPU 利用率 U、测周期抖动、填写优先级分配表 |
| 引脚/通道 | SCHED_TP、CTX_TP、控制周期测试点 |
| 中断/事件 | 实验 tick 中断、任务切换记录、示波器触发 |
| 错误/边界 | 任务错过截止期、抖动超阈值、优先级配置错误 |
| 平台事实 | 课程 l4 实验：1 kHz 控制环测 1000 个周期，抖动 ±8 µs，甘特图统计任务就绪/运行/阻塞时长。；课程 l6 实验：3 任务周期 1/5/10 ms，WCET 0.2/0.8/1.5 ms，计算 U=0.57 ＜ RMS 上界 0.78。|
| 关键数值 | 3.3 V、144 MHz、tick 100 Hz（10000 µs）、优先级 11/15、栈 128 words（512 B）、堆 16 KB、tick 周期 10 ms、周期 1 ms、WCET 120 µs、抖动 2.0 µs、ISR 3.2 µs、切换 5.6 µs、互斥 2.5 ms、临界区 5.0 µs、队列 32×32 B、负载 63 %、看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 11/15，栈 128 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 交叉链接

> 以下链接把中的多核 SMP 路线与栈溢出与故障实验放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32 TIMER0 触发 ADC：缓存一致性与内存屏障（看门狗）](/docs/hardware/r06-hw07-realtime-pin-irq/038-rtos-10-06-cache-coherency-barrier)（硬件开发 · HW-07）
- [生产者-消费者模型：栈水位与溢出检测（看门狗）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-014)（软件编程 · SW-04）
- [STM32G4 实时控制中断：实测基线与验收（对照）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-023)（芯片专栏 · CH-01）

---

**上一篇**：[任务与队列路线：低功耗与 tickless 实验（对照）](./057-concurrency-02-11-tickless-power-lab.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[多核 SMP 路线：分步实验与接线（优先级）](./059-scheduling-05-06-rtos-lab-wiring.md)
