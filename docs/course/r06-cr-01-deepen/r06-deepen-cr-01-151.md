---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/187-shenhua-obj05-asp29.md
deepened_in: 第2层R06
description: l2 编程模型级任务与调度专题的中断延迟测量实验：面向 CR-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-01-151）。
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
- topic/mutex
- mutex
- topic/queue
- queue
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/course
- extra_deepen
title: 深化：l2 编程模型级任务与调度专题：中断延迟测量实验（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：l2 编程模型级任务与调度专题：中断延迟测量实验（验收）

> 实测导向（R06-CR-01-151）：l2 编程模型级任务与调度专题 的 中断延迟测量实验 采用 calculated 口径，数值条件为 tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B，禁止把计算值当实测。

## 知识点 1：l2 编程模型级任务与调度专题 · 中断延迟测量实验：验收结论与边界（R06-CR-01-151）

从工程判定看，l2 编程模型级任务与调度专题 的 中断延迟测量实验 在 R06-CR-01-151 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。在 R06-CR-01-151 中，l2 编程模型级任务与调度专题 的 中断延迟测量实验 被量化为 tick 200 Hz、优先级 3/5、栈水位 96 words、堆余 24 KB，并按 calculated 口径分开记录。

- 记录号：R06-CR-01-151；对象：l2 编程模型级任务与调度专题（CR-01 / RTOS 内核与任务）。
- 关键约束：任务状态机、队列/信号量/互斥量与优先级继承编程模型。
- 目标模式：验收；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：STACK_TP 波形、栈水位记录表 读回与 tick 200 Hz、优先级 3/5、栈水位 96 words、堆余 24 KB 同时成立（R06-CR-01-151）。

- R06-CR-01-151 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l2 编程模型级任务与调度专题（CR-01）：任务状态机、队列/信号量/互斥量与优先级继承编程模型 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 3、栈 512 words（2048 B）、堆余 24 KB |
| F3 寄存器/配置 | 栈水位记录表 与 任务状态观察表；接口调用 记录 xTaskGetTickCount 差值 / 填写实验验收表 |
| F4 引脚/通道 | STACK_TP；中断/事件 任务完成信号 |
| F5 异常与边界 | tick 未启动；栈不足告警 |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 24 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-01-151 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：l2 编程模型级任务与调度专题的中断延迟测量实验：期望值、容差与读数

为了让第二个人复现 R06-CR-01-151，每次调整只改一个变量，并保存调整前后 STACK_TP 波形、栈水位记录表 读回与日志。在 R06-CR-01-151 中，l2 编程模型级任务与调度专题 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-CR-01-151 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-01-151） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 96 words，余量 1664 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | tick 未启动 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-01-151 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 STACK_TP 与 任务状态观察表。

## 知识点 3：l2 编程模型级任务与调度专题故障树与中断延迟测量实验错误码

如果 l2 编程模型级任务与调度专题 在低功耗唤醒后失效，R06-CR-01-151 检查 栈水位记录表 是否掉电复位、时钟是否稳定与 STACK_TP 电平。R06-CR-01-151 提醒：错误码 tick 未启动 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-CR-01-151 的故障与错误索引：

| 症状/错误线索（R06-CR-01-151） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、栈水位记录表 未使能 | 读回 栈水位记录表 与 任务状态观察表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| tick 未启动 | 优先级/栈/超时配置或远端错误 | 查 任务完成信号 计数、STACK_TP 波形与 记录 xTaskGetTickCount 差值 返回值 | 修正配置、栈大小或超时 |
| 栈不足告警 | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 3/5、栈水位 96 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-01-151 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B 与 tick 未启动 / 栈不足告警，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-01-151）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 tick 未启动 与 栈不足告警；修复前后写回复盘表。

## 知识点 4：l2 编程模型级任务与调度专题在延迟、功耗与负载间的权衡

若把 l2 编程模型级任务与调度专题 迁移到其他平台，R06-CR-01-151 要求复用同一组 tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B 用例，比较 STACK_TP 时序与 tick 未启动 处理差异。对 l2 编程模型级任务与调度专题 的 中断延迟测量实验，R06-CR-01-151 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-CR-01-151 的跨平台与替代方案对照：

| 对照维度（R06-CR-01-151） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 记录 xTaskGetTickCount 差值 + STACK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 200 Hz、优先级 3/5、栈水位 96 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 栈水位记录表、任务完成信号 与 填写实验验收表 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-01-151 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B 回归 记录 xTaskGetTickCount 差值 与 tick 未启动。

- 兼容提醒（R06-CR-01-151）：核对 STACK_TP 复用、栈水位记录表/任务状态观察表 位域与 任务完成信号 语义，升级后按同一组用例重跑。

## 知识点 5：l2 编程模型级任务与调度专题的中断延迟测量实验归档与下一步

验收 l2 编程模型级任务与调度专题 时，R06-CR-01-151 至少检查 STACK_TP 波形、栈水位记录表 读回、任务完成信号 计数、任务状态与日志五类证据。放行前（R06-CR-01-151）确认 l2 编程模型级任务与调度专题 的 中断延迟测量实验 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-CR-01-151 交付前逐项勾选：
- [ ] 确认 l2 编程模型级任务与调度专题 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-01-151 已归档。
- [ ] 核对 R06-CR-01-151 的 STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 栈水位记录表 与 任务状态观察表，确认 记录 xTaskGetTickCount 差值 调用成功且无 tick 未启动。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-01-151 的 tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B 与 tick 200 Hz、优先级 3/5、栈水位 96 words、堆余 24 KB。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 57% 与异常注入、栈不足告警 注入。
- [ ] 保存 R06-CR-01-151 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-01-151 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-01-151）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 l2 编程模型级任务与调度专题 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：l2 编程模型级任务与调度专题的验收实现与代码

R06-CR-01-151 将 l2 编程模型级任务与调度专题 的 中断延迟测量实验 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。复现 l2 编程模型级任务与调度专题 的 中断延迟测量实验 时，R06-CR-01-151 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-CR-01-151）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-01-151 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 栈水位记录表、任务状态观察表，调用 记录 xTaskGetTickCount 差值 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B 条件触发测试，保存 STACK_TP 波形或日志与 填写实验验收表 输出，按 R06-CR-01-151 记录 tick 200 Hz、优先级 3/5、栈水位 96 words、堆余 24 KB。
5. 注入 tick 未启动 对应异常，确认 任务完成信号 计数、恢复动作与恢复时间符合本页故障树（R06-CR-01-151）。

- 主代码示例（R06-CR-01-151，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-01-151 | l2 编程模型级任务与调度专题 | 中断延迟测量实验 | tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 200
PRIO_USER = 3
QUEUE_LEN = 8
ITEM_B = 4

def setup():
    # reg=栈水位记录表 reg2=任务状态观察表 pin=STACK_TP irq=任务完成信号；记录 xTaskGetTickCount 差值 / 填写实验验收表
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：tick 未启动 / 栈不足告警；栈余 1664 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-01-151", "pin", "STACK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务完成信号")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-01-151，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-01-151 台架/跟踪检查：l2 编程模型级任务与调度专题 / 中断延迟测量实验
# 期望：tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B；栈水位记录表 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 任务状态观察表 状态位、tick 未启动 与 栈不足告警，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 3、栈 512 words（2048 B）、堆余 24 KB
echo "case=R06-CR-01-151 batch=CR-01 topic=rtos-kernel pin=STACK_TP irq=任务完成信号 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 案例 R06-CR-01-151：验收 验证中 l2 编程模型级任务与调度专题 触发“tick 未启动”；现场先量 5.0 V 与 STACK_TP，再用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 观察 任务完成信号 与日志，读回 栈水位记录表 发现配置位未生效，修正后恢复 tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B。

## 知识点 7：l2 编程模型级任务与调度专题的中断延迟测量实验：手册口径

对 l2 编程模型级任务与调度专题，R06-CR-01-151 提醒量程与调度参数是两回事：记录 xTaskGetTickCount 差值 的参数须与 STACK_TP 电平及 tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B 匹配。对 l2 编程模型级任务与调度专题 的 中断延迟测量实验，R06-CR-01-151 把执行链拆成时钟、栈水位记录表 配置、填写实验验收表 任务逻辑与 任务完成信号 通知四段。

- 平台事实（R06-CR-01-151）：课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。
- 对象与接口（R06-CR-01-151）：l2 编程模型级任务与调度专题 须同时核对 STACK_TP、栈水位记录表 与 任务状态观察表 的读回条件。
- 公式展开（R06-CR-01-151）：tick 周期=1/200 s=5000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 24 KB。

- R06-CR-01-151 的公式口径按 tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-01-151 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-01-151） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 5.0 V、72 MHz、tick 200 Hz（5000 µs）、优先级 3/5、栈 512 words（2048 B）、堆 24 KB、tick 周期 5 ms、周期 10 ms、WCET 180 µs、抖动 12.5 µs、ISR 2.4 µs、切换 6.8 µs、互斥 4.0 ms、临界区 2.0 µs、队列 8×4 B、负载 57 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-CR-01-151 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-01-151） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 3/5，栈 512 words，水位 96 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 交叉链接（R06-CR-01-151）

> 以下链接把 R06-CR-01-151 中的 l2 编程模型级任务与调度专题 与 中断延迟测量实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 四核 SMP 与 CPU 亲和：引脚复用与中断引脚分配（对照）](/docs/hardware/r06-hw04-multicore-ipc/045-scheduling-08-11-pinmux-irq-map)（硬件开发 · HW-04）
- [深化：栈大小估算方法：死锁检测与锁顺序（多任务）](/docs/software/r06-sw-05-deepen/r06-deepen-sw-05-011)（软件编程 · SW-05）
- [深化：STM32F1/F4 系列 FreeRTOS 支持：SysTick/系统定时器（跟踪）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-037)（芯片专栏 · CH-01）
- 原页互链：[深化：l4 外设阶段：阶段测评与里程碑（排错）](/docs/course/cr-01-deepen/187-shenhua-obj05-asp29)（同栏目基础页，R06 独立深化对应原页）
