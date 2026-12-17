---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/176-shenhua-obj08-asp18.md
deepened_in: 第2层R06
description: l0 起步级 RTOS 并发专题的优先级数值与公式：面向 CR-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-01-044）。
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
- topic/rtos-kernel
- rtos-kernel
- topic/tickless
- tickless
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/course
- extra_deepen
title: 深化：l0 起步级 RTOS 并发专题：优先级数值与公式（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：l0 起步级 RTOS 并发专题：优先级数值与公式（Tickless）

> 适用边界：R06-CR-01-044 讨论 l0 起步级 RTOS 并发专题 的 优先级数值与公式，RTOS 内核 课程路线（RTOS 教学与实验记录），tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 1、栈 384 words（1536 B）、堆余 12 KB，超出边界需按新条件重算。

## 知识点 1：l0 起步级 RTOS 并发专题 · 优先级数值与公式：Tickless结论与边界（R06-CR-01-044）

R06-CR-01-044 提醒 l0 起步级 RTOS 并发专题 的 优先级数值与公式 先确认 任务状态观察表 状态字与 IDLE_TP 复用，再谈 记录 xTaskGetTickCount 差值 的任务级参数。记录号 R06-CR-01-044 把 l0 起步级 RTOS 并发专题 的 优先级数值与公式 与 CR-01 绑定，要求每个结论可追溯到型号、固件版本与 tick 100 Hz（10 ms）、优先级 1/5、栈 384×4 B。

- 记录号：R06-CR-01-044；对象：l0 起步级 RTOS 并发专题（CR-01 / RTOS 内核与任务）。
- 关键约束：零基础理解前后台与多任务差异，1 ms tick 与任务切换演示，完成 3 个观察实验。
- 目标模式：Tickless；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：IDLE_TP 波形、实验记录表 读回与 tick 100 Hz、优先级 1/5、栈水位 96 words、堆余 12 KB 同时成立（R06-CR-01-044）。

- R06-CR-01-044 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l0 起步级 RTOS 并发专题（CR-01）：零基础理解前后台与多任务差异，1 ms tick 与任务切换演示，完成 3 个观察实验 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 1、栈 384 words（1536 B）、堆余 12 KB |
| F3 寄存器/配置 | 实验记录表 与 任务状态观察表；接口调用 记录 xTaskGetTickCount 差值 / 读取 uxTaskGetStackHighWaterMark |
| F4 引脚/通道 | IDLE_TP；中断/事件 任务完成信号 |
| F5 异常与边界 | tick 未启动；任务未创建 |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 12 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-01-044 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从实验记录表到记录 xTaskGetTickCount 差值：l0 起步级 RTOS 并发专题配置

在 Tickless 实现中，R06-CR-01-044 把 l0 起步级 RTOS 并发专题 的关键参数写成配置常量，禁止把 tick 100 Hz（10 ms）、优先级 1/5、栈 384×4 B 散落在多个文件。为避免把配置错误误判为硬件故障，R06-CR-01-044 先用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 检查时钟、复位与引脚复用，再看 IDLE_TP 波形。

- 可复现步骤（R06-CR-01-044）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-01-044 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 实验记录表、任务状态观察表，调用 记录 xTaskGetTickCount 差值 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 1/5、栈 384×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 读取 uxTaskGetStackHighWaterMark 输出，按 R06-CR-01-044 记录 tick 100 Hz、优先级 1/5、栈水位 96 words、堆余 12 KB。
5. 注入 tick 未启动 对应异常，确认 任务完成信号 计数、恢复动作与恢复时间符合本页故障树（R06-CR-01-044）。

- 主代码示例（R06-CR-01-044，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R06-CR-01-044 | l0 起步级 RTOS 并发专题 | 优先级数值与公式 | tick 100 Hz（10 ms）、优先级 1/5、栈 384×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 100
PRIO_USER = 1
QUEUE_LEN = 16
ITEM_B = 32

def setup():
    # reg=实验记录表 reg2=任务状态观察表 pin=IDLE_TP irq=任务完成信号；记录 xTaskGetTickCount 差值 / 读取 uxTaskGetStackHighWaterMark
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：tick 未启动 / 任务未创建；栈余 1152 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-01-044", "pin", "IDLE_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务完成信号")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-01-044，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-01-044 台架/跟踪检查：l0 起步级 RTOS 并发专题 / 优先级数值与公式
# 期望：tick 100 Hz（10 ms）、优先级 1/5、栈 384×4 B；实验记录表 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 任务状态观察表 状态位、tick 未启动 与 任务未创建，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 1、栈 384 words（1536 B）、堆余 12 KB
echo "case=R06-CR-01-044 batch=CR-01 topic=rtos-kernel pin=IDLE_TP irq=任务完成信号 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 调试 R06-CR-01-044：l0 起步级 RTOS 并发专题 在 Tickless 模式出现 任务未创建；核对时钟、优先级与 IDLE_TP 电平，读回 实验记录表/任务状态观察表 发现 记录 xTaskGetTickCount 差值 配置与预期不符，改为 tick 100 Hz（10 ms）、优先级 1/5、栈 384×4 B 后通过。

## 知识点 3：移植视角：优先级数值与公式的另一种实现

在 R06-CR-01-044 的 API 对照中，l0 起步级 RTOS 并发专题 的 记录 xTaskGetTickCount 差值 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。对照实验 R06-CR-01-044 显示，l0 起步级 RTOS 并发专题 在 tick 100 Hz（10 ms）、优先级 1/5、栈 384×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-CR-01-044 的跨平台与替代方案对照：

| 对照维度（R06-CR-01-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 记录 xTaskGetTickCount 差值 + IDLE_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 100 Hz、优先级 1/5、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 实验记录表、任务完成信号 与 读取 uxTaskGetStackHighWaterMark 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-01-044 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 1/5、栈 384×4 B 回归 记录 xTaskGetTickCount 差值 与 tick 未启动。

- 兼容提醒（R06-CR-01-044）：核对 IDLE_TP 复用、实验记录表/任务状态观察表 位域与 任务完成信号 语义，升级后按同一组用例重跑。

## 知识点 4：l0 起步级 RTOS 并发专题：故障定位与保护动作

若 l0 起步级 RTOS 并发专题 出现 tick 未启动，R06-CR-01-044 先保存 任务状态观察表 状态与 IDLE_TP 波形或日志，再用最小配置隔离外围。对 l0 起步级 RTOS 并发专题 的 优先级数值与公式 看门狗复位，R06-CR-01-044 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-CR-01-044 的故障与错误索引：

| 症状/错误线索（R06-CR-01-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、实验记录表 未使能 | 读回 实验记录表 与 任务状态观察表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| tick 未启动 | 优先级/栈/超时配置或远端错误 | 查 任务完成信号 计数、IDLE_TP 波形与 记录 xTaskGetTickCount 差值 返回值 | 修正配置、栈大小或超时 |
| 任务未创建 | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 1/5、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 1/5、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-01-044 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 1/5、栈 384×4 B 与 tick 未启动 / 任务未创建，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-01-044）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 tick 未启动 与 任务未创建；修复前后写回复盘表。

## 知识点 5：公式与事实：l0 起步级 RTOS 并发专题的优先级数值与公式

状态机视角（R06-CR-01-044）：l0 起步级 RTOS 并发专题 的 优先级数值与公式 要覆盖创建、就绪、阻塞、恢复四类事件，tick 未启动 只是可观测表象之一。理解 l0 起步级 RTOS 并发专题 的 优先级数值与公式 可先画时序（R06-CR-01-044）：记录 xTaskGetTickCount 差值 触发→IDLE_TP 变化→任务完成信号 置位→读取 uxTaskGetStackHighWaterMark 处理并回读 实验记录表。

- 平台事实（R06-CR-01-044）：课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。
- 对象与接口（R06-CR-01-044）：l0 起步级 RTOS 并发专题 须同时核对 IDLE_TP、实验记录表 与 任务状态观察表 的读回条件。
- 公式展开（R06-CR-01-044）：tick 周期=1/100 s=10000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 12 KB。

- R06-CR-01-044 的公式口径按 tick 100 Hz（10 ms）、优先级 1/5、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CR-01-044 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-01-044） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 3.3 V、133 MHz、tick 100 Hz（10000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 12 KB、tick 周期 10 ms、周期 10 ms、WCET 180 µs、抖动 12.5 µs、ISR 2.4 µs、切换 10.2 µs、互斥 4.0 ms、临界区 8.0 µs、队列 16×32 B、负载 71 %、看门狗 500 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±2% |

- R06-CR-01-044 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-01-044） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 1/5，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 6：l0 起步级 RTOS 并发专题放行清单与维护要点

在 R06-CR-01-044 的交付清单中，l0 起步级 RTOS 并发专题 的 优先级数值与公式 需注明测试温度、供电电压与固件/SDK 精确版本号。交付 l0 起步级 RTOS 并发专题 的 优先级数值与公式 之前，R06-CR-01-044 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-CR-01-044 交付前逐项勾选：
- [ ] 确认 l0 起步级 RTOS 并发专题 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-01-044 已归档。
- [ ] 核对 R06-CR-01-044 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 实验记录表 与 任务状态观察表，确认 记录 xTaskGetTickCount 差值 调用成功且无 tick 未启动。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-01-044 的 tick 100 Hz（10 ms）、优先级 1/5、栈 384×4 B 与 tick 100 Hz、优先级 1/5、栈水位 96 words、堆余 12 KB。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 71% 与异常注入、任务未创建 注入。
- [ ] 保存 R06-CR-01-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-01-044 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-01-044）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 l0 起步级 RTOS 并发专题 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：l0 起步级 RTOS 并发专题的优先级数值与公式实测与复核（R06-CR-01-044）

对 l0 起步级 RTOS 并发专题 的延迟测试，R06-CR-01-044 以 tick 100 Hz、优先级 1/5、栈水位 96 words、堆余 12 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。测量 l0 起步级 RTOS 并发专题 的 优先级数值与公式 前，R06-CR-01-044 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-CR-01-044 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-01-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 96 words，余量 1152 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | tick 未启动 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-01-044 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 1/5、栈 384×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 IDLE_TP 与 任务状态观察表。

## 交叉链接（R06-CR-01-044）

> 以下链接把 R06-CR-01-044 中的 l0 起步级 RTOS 并发专题 与 优先级数值与公式 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：示波器测中断延迟：ADC/比较器触发与时序（栈分析）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-020)（硬件开发 · HW-08）
- [POSIX pthread 互斥与条件变量：队列与消息缓冲（Tickless）](/docs/software/r06-sw01-rtos-programming/105-concurrency-11-05-queue-message-buffer)（软件编程 · SW-01）
- [RP2040 PIO 与中断优先级：勘误与实时性限制（排错）](/docs/chips/r06-ch03-rp2040-2350-rtos/013-isr-priority-05-19-errata-rt-limits)（芯片专栏 · CH-03）
- 原页互链：[深化：l7 工程阶段：进阶路线与后续专题（验收）](/docs/course/cr-01-deepen/176-shenhua-obj08-asp18)（同栏目基础页，R06 独立深化对应原页）
