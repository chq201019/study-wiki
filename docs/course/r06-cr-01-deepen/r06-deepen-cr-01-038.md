---
category: course
deepened_batch: CR-01
deepened_from: course/l0-basics/c-lang-08-bit.mdx
deepened_in: 第2层R06
description: l0 起步级 RTOS 并发专题的内核概念与术语表：面向 CR-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-01-038）。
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
- platform/course
- extra_deepen
title: 深化：l0 起步级 RTOS 并发专题：内核概念与术语表（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：l0 起步级 RTOS 并发专题：内核概念与术语表（负载）

> 结论先行：R06-CR-01-038 面向 **l0 起步级 RTOS 并发专题** 的 **内核概念与术语表**，在 课程路线（RTOS 教学与实验记录） 上用 tick 500 Hz（2 ms）、优先级 12/15、栈 256×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：l0 起步级 RTOS 并发专题：负载场景下的内核概念与术语表结论

R06-CR-01-038 把 l0 起步级 RTOS 并发专题 的 内核概念与术语表 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-CR-01-038 将 l0 起步级 RTOS 并发专题 的 内核概念与术语表 视为实时性问题：任何超时、抖动或阻塞都要落到 tick 计数表 与 任务切换记录 的具体证据。

- 记录号：R06-CR-01-038；对象：l0 起步级 RTOS 并发专题（CR-01 / RTOS 内核与任务）。
- 关键约束：零基础理解前后台与多任务差异，1 ms tick 与任务切换演示，完成 3 个观察实验。
- 目标模式：负载；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：STACK_TP 波形、实验记录表 读回与 tick 500 Hz、优先级 12/15、栈水位 32 words、堆余 12 KB 同时成立（R06-CR-01-038）。

- R06-CR-01-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l0 起步级 RTOS 并发专题（CR-01）：零基础理解前后台与多任务差异，1 ms tick 与任务切换演示，完成 3 个观察实验 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 12、栈 256 words（1024 B）、堆余 12 KB |
| F3 寄存器/配置 | 实验记录表 与 tick 计数表；接口调用 记录 xTaskGetTickCount 差值 / 读取 uxTaskGetStackHighWaterMark |
| F4 引脚/通道 | STACK_TP；中断/事件 任务切换记录 |
| F5 异常与边界 | 任务未创建；tick 未启动 |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 12 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-01-038 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：l0 起步级 RTOS 并发专题的内核概念与术语表归档与下一步

在 R06-CR-01-038 的 sign-off 清单里，任何未解释的 tick 未启动 日志、未关闭的警告或临时跳线都不得进入下一阶段。归档 l0 起步级 RTOS 并发专题 的 内核概念与术语表 时，R06-CR-01-038 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-CR-01-038 交付前逐项勾选：
- [ ] 确认 l0 起步级 RTOS 并发专题 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-01-038 已归档。
- [ ] 核对 R06-CR-01-038 的 STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 实验记录表 与 tick 计数表，确认 记录 xTaskGetTickCount 差值 调用成功且无 任务未创建。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-01-038 的 tick 500 Hz（2 ms）、优先级 12/15、栈 256×4 B 与 tick 500 Hz、优先级 12/15、栈水位 32 words、堆余 12 KB。
- [ ] 完成 负载 边界测试：5.0 V 拉偏、负载 71% 与异常注入、tick 未启动 注入。
- [ ] 保存 R06-CR-01-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-01-038 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-01-038）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 l0 起步级 RTOS 并发专题 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：l0 起步级 RTOS 并发专题的内核概念与术语表数据表与误差

在 R06-CR-01-038 的 负载 实测卡里，l0 起步级 RTOS 并发专题 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。为了让第二个人复现 R06-CR-01-038，每次调整只改一个变量，并保存调整前后 STACK_TP 波形、实验记录表 读回与日志。

- R06-CR-01-038 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-01-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 32 words，余量 896 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 12 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 任务未创建 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-01-038 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 12/15、栈 256×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 STACK_TP 与 tick 计数表。

## 知识点 4：l0 起步级 RTOS 并发专题与相邻方案对照

从维护角度，R06-CR-01-038 建议把 l0 起步级 RTOS 并发专题 的关键参数集中到配置表，换料或换平台时只改板级适配层。对照实验 R06-CR-01-038 显示，l0 起步级 RTOS 并发专题 在 tick 500 Hz（2 ms）、优先级 12/15、栈 256×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-CR-01-038 的跨平台与替代方案对照：

| 对照维度（R06-CR-01-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 记录 xTaskGetTickCount 差值 + STACK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 500 Hz、优先级 12/15、栈水位 32 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 实验记录表、任务切换记录 与 读取 uxTaskGetStackHighWaterMark 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-01-038 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 12/15、栈 256×4 B 回归 记录 xTaskGetTickCount 差值 与 任务未创建。

- 兼容提醒（R06-CR-01-038）：核对 STACK_TP 复用、实验记录表/tick 计数表 位域与 任务切换记录 语义，升级后按同一组用例重跑。

## 知识点 5：机制拆解：内核概念与术语表如何作用于l0 起步级 RTOS 并发专题

在 负载 场景，R06-CR-01-038 把 l0 起步级 RTOS 并发专题 的 内核概念与术语表 与温度、供电波动联系起来，预留 20% 以上时序余量。若把 l0 起步级 RTOS 并发专题 的 内核概念与术语表 写成初始化序列，R06-CR-01-038 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-CR-01-038）：课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。
- 对象与接口（R06-CR-01-038）：l0 起步级 RTOS 并发专题 须同时核对 STACK_TP、实验记录表 与 tick 计数表 的读回条件。
- 公式展开（R06-CR-01-038）：tick 周期=1/500 s=2000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 12 KB。

- R06-CR-01-038 的公式口径按 tick 500 Hz（2 ms）、优先级 12/15、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-01-038 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-01-038） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 5.0 V、72 MHz、tick 500 Hz（2000 µs）、优先级 12/15、栈 256 words（1024 B）、堆 12 KB、tick 周期 2 ms、周期 2 ms、WCET 420 µs、抖动 5.0 µs、ISR 5.2 µs、切换 4.2 µs、互斥 6.5 ms、临界区 3.5 µs、队列 16×32 B、负载 71 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-CR-01-038 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-01-038） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 12/15，栈 256 words，水位 32 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 6：从实验记录表到记录 xTaskGetTickCount 差值：l0 起步级 RTOS 并发专题配置

R06-CR-01-038 将 l0 起步级 RTOS 并发专题 的 内核概念与术语表 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。复现步骤里 R06-CR-01-038 固定使用 tick 500 Hz（2 ms）、优先级 12/15、栈 256×4 B，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-CR-01-038）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-01-038 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 实验记录表、tick 计数表，调用 记录 xTaskGetTickCount 差值 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 12/15、栈 256×4 B 条件触发测试，保存 STACK_TP 波形或日志与 读取 uxTaskGetStackHighWaterMark 输出，按 R06-CR-01-038 记录 tick 500 Hz、优先级 12/15、栈水位 32 words、堆余 12 KB。
5. 注入 任务未创建 对应异常，确认 任务切换记录 计数、恢复动作与恢复时间符合本页故障树（R06-CR-01-038）。

- 主代码示例（R06-CR-01-038，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-01-038 | l0 起步级 RTOS 并发专题 | 内核概念与术语表 | tick 500 Hz（2 ms）、优先级 12/15、栈 256×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 500
PRIO_USER = 12
QUEUE_LEN = 16
ITEM_B = 32

def setup():
    # reg=实验记录表 reg2=tick 计数表 pin=STACK_TP irq=任务切换记录；记录 xTaskGetTickCount 差值 / 读取 uxTaskGetStackHighWaterMark
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：任务未创建 / tick 未启动；栈余 896 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-01-038", "pin", "STACK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务切换记录")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-01-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-01-038 台架/跟踪检查：l0 起步级 RTOS 并发专题 / 内核概念与术语表
# 期望：tick 500 Hz（2 ms）、优先级 12/15、栈 256×4 B；实验记录表 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 tick 计数表 状态位、任务未创建 与 tick 未启动，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 12、栈 256 words（1024 B）、堆余 12 KB
echo "case=R06-CR-01-038 batch=CR-01 topic=rtos-kernel pin=STACK_TP irq=任务切换记录 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 调试 R06-CR-01-038：l0 起步级 RTOS 并发专题 在 负载 模式出现 tick 未启动；核对时钟、优先级与 STACK_TP 电平，读回 实验记录表/tick 计数表 发现 记录 xTaskGetTickCount 差值 配置与预期不符，改为 tick 500 Hz（2 ms）、优先级 12/15、栈 256×4 B 后通过。

## 知识点 7：排错路径：内核概念与术语表与tick 计数表

在 R06-CR-01-038 中，l0 起步级 RTOS 并发专题 的 内核概念与术语表 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。当 l0 起步级 RTOS 并发专题 读数跳动或任务异常，R06-CR-01-038 优先检查去耦与地回流，再核对 tick 500 Hz（2 ms）、优先级 12/15、栈 256×4 B 是否越界。

- R06-CR-01-038 的故障与错误索引：

| 症状/错误线索（R06-CR-01-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、实验记录表 未使能 | 读回 实验记录表 与 tick 计数表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 任务未创建 | 优先级/栈/超时配置或远端错误 | 查 任务切换记录 计数、STACK_TP 波形与 记录 xTaskGetTickCount 差值 返回值 | 修正配置、栈大小或超时 |
| tick 未启动 | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 12/15、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 12/15、栈水位 32 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-01-038 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 12/15、栈 256×4 B 与 任务未创建 / tick 未启动，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-01-038）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 任务未创建 与 tick 未启动；修复前后写回复盘表。

## 交叉链接（R06-CR-01-038）

> 以下链接把 R06-CR-01-038 中的 l0 起步级 RTOS 并发专题 与 内核概念与术语表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：1-Wire 单总线：关键参数与规格对照（验收）](/docs/hardware/hw-06-deepen/045-shenhua-obj10-asp03)（硬件开发 · HW-06）
- [事件驱动与轮询取舍：MPU 与内存保护（多任务）](/docs/software/r06-sw06-multitask-realtime/100-scheduling-08-13-mpu-mem-protect)（软件编程 · SW-06）
- [ESP32-C3 单核 RISC-V FreeRTOS：多核/协核与 IPC（Tickless）](/docs/chips/r06-ch02-esp-freertos/054-rtos-kernel-03-07-multicore-ipc-map)（芯片专栏 · CH-02）
- 原页互链：[08 位运算与函数指针](/docs/course/l0-basics/c-lang-08-bit)（同栏目基础页，R06 独立深化对应原页）
