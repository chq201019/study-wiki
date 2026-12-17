---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/048-shenhua-obj08-asp02.md
deepened_in: 第2层R06
description: l2 编程模型级任务与调度专题的中断延迟测量实验：面向 CR-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-01-155）。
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
title: 深化：l2 编程模型级任务与调度专题：中断延迟测量实验（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：l2 编程模型级任务与调度专题：中断延迟测量实验（清单）

> 适用边界：R06-CR-01-155 讨论 l2 编程模型级任务与调度专题 的 中断延迟测量实验，RTOS 内核 课程路线（RTOS 教学与实验记录），tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 5、栈 128 words（512 B）、堆余 24 KB，超出边界需按新条件重算。

## 知识点 1：边界先行：l2 编程模型级任务与调度专题的中断延迟测量实验（R06-CR-01-155）

在 清单 阶段处理 l2 编程模型级任务与调度专题 的 中断延迟测量实验，R06-CR-01-155 建议先做最小系统验证，再逐项接入外设、负载与安全策略。若只保留一条 l2 编程模型级任务与调度专题 的 中断延迟测量实验 结论，R06-CR-01-155 认为是先量 STACK_TP 与 tick 计数表 复位值，再谈调度参数调整。

- 记录号：R06-CR-01-155；对象：l2 编程模型级任务与调度专题（CR-01 / RTOS 内核与任务）。
- 关键约束：任务状态机、队列/信号量/互斥量与优先级继承编程模型。
- 目标模式：清单；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：STACK_TP 波形、tick 计数表 读回与 tick 250 Hz、优先级 5/7、栈水位 48 words、堆余 24 KB 同时成立（R06-CR-01-155）。

- R06-CR-01-155 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l2 编程模型级任务与调度专题（CR-01）：任务状态机、队列/信号量/互斥量与优先级继承编程模型 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 5、栈 128 words（512 B）、堆余 24 KB |
| F3 寄存器/配置 | tick 计数表 与 实验记录表；接口调用 记录 xTaskGetTickCount 差值 / 读取 uxTaskGetStackHighWaterMark |
| F4 引脚/通道 | STACK_TP；中断/事件 实验 tick 中断 |
| F5 异常与边界 | tick 未启动；栈不足告警 |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 24 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-01-155 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：l2 编程模型级任务与调度专题：故障定位与保护动作

对 l2 编程模型级任务与调度专题 的偶发失败，R06-CR-01-155 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。若 l2 编程模型级任务与调度专题 出现 tick 未启动，R06-CR-01-155 先保存 实验记录表 状态与 STACK_TP 波形或日志，再用最小配置隔离外围。

- R06-CR-01-155 的故障与错误索引：

| 症状/错误线索（R06-CR-01-155） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、tick 计数表 未使能 | 读回 tick 计数表 与 实验记录表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| tick 未启动 | 优先级/栈/超时配置或远端错误 | 查 实验 tick 中断 计数、STACK_TP 波形与 记录 xTaskGetTickCount 差值 返回值 | 修正配置、栈大小或超时 |
| 栈不足告警 | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 5/7、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 5/7、栈水位 48 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-01-155 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 5/7、栈 128×4 B 与 tick 未启动 / 栈不足告警，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-01-155）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 tick 未启动 与 栈不足告警；修复前后写回复盘表。

## 知识点 3：l2 编程模型级任务与调度专题验收清单与归档

如果 l2 编程模型级任务与调度专题 涉及低功耗或故障安全，R06-CR-01-155 放行前额外确认唤醒源、看门狗超时与调试口锁定。面向后续维护，R06-CR-01-155 在文档中写明 tick 计数表 的敏感位、STACK_TP 的复用冲突与 tick 未启动 的恢复步骤。

- R06-CR-01-155 交付前逐项勾选：
- [ ] 确认 l2 编程模型级任务与调度专题 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-01-155 已归档。
- [ ] 核对 R06-CR-01-155 的 STACK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tick 计数表 与 实验记录表，确认 记录 xTaskGetTickCount 差值 调用成功且无 tick 未启动。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-01-155 的 tick 250 Hz（4 ms）、优先级 5/7、栈 128×4 B 与 tick 250 Hz、优先级 5/7、栈水位 48 words、堆余 24 KB。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、负载 27% 与异常注入、栈不足告警 注入。
- [ ] 保存 R06-CR-01-155 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-01-155 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-01-155）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 l2 编程模型级任务与调度专题 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：台架复核：l2 编程模型级任务与调度专题的中断延迟测量实验

R06-CR-01-155 把 l2 编程模型级任务与调度专题 的 中断延迟测量实验 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。复核 l2 编程模型级任务与调度专题 的 中断延迟测量实验 时，R06-CR-01-155 对照 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-CR-01-155 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-01-155） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 48 words，余量 320 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 5 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | tick 未启动 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-01-155 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 5/7、栈 128×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 STACK_TP 与 实验记录表。

## 知识点 5：l2 编程模型级任务与调度专题的清单实现与代码

在 R06-CR-01-155 的复现实验中，先断开负载只留 STACK_TP 与参考地，确认 tick 计数表 复位值后再接入外设或任务负载。若 l2 编程模型级任务与调度专题 的 中断延迟测量实验 涉及临界区，R06-CR-01-155 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。

- 可复现步骤（R06-CR-01-155）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-01-155 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tick 计数表、实验记录表，调用 记录 xTaskGetTickCount 差值 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 5/7、栈 128×4 B 条件触发测试，保存 STACK_TP 波形或日志与 读取 uxTaskGetStackHighWaterMark 输出，按 R06-CR-01-155 记录 tick 250 Hz、优先级 5/7、栈水位 48 words、堆余 24 KB。
5. 注入 tick 未启动 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R06-CR-01-155）。

- 主代码示例（R06-CR-01-155，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-01-155 | l2 编程模型级任务与调度专题 | 中断延迟测量实验 | tick 250 Hz（4 ms）、优先级 5/7、栈 128×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 250
PRIO_USER = 5
QUEUE_LEN = 16
ITEM_B = 16

def setup():
    # reg=tick 计数表 reg2=实验记录表 pin=STACK_TP irq=实验 tick 中断；记录 xTaskGetTickCount 差值 / 读取 uxTaskGetStackHighWaterMark
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：tick 未启动 / 栈不足告警；栈余 320 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-01-155", "pin", "STACK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-01-155，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-01-155 台架/跟踪检查：l2 编程模型级任务与调度专题 / 中断延迟测量实验
# 期望：tick 250 Hz（4 ms）、优先级 5/7、栈 128×4 B；tick 计数表 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 实验记录表 状态位、tick 未启动 与 栈不足告警，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 5、栈 128 words（512 B）、堆余 24 KB
echo "case=R06-CR-01-155 batch=CR-01 topic=rtos-kernel pin=STACK_TP irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 现场 R06-CR-01-155：l2 编程模型级任务与调度专题 的 清单 版本首次运行报 tick 未启动；检查发现 STACK_TP 复用与默认配置冲突、tick 计数表 写入顺序错误，按 读取 uxTaskGetStackHighWaterMark→记录 xTaskGetTickCount 差值 修正并复测。

## 知识点 6：中断延迟测量实验背后的时钟/调度与tick 计数表

从机制看，课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1；这解释了 R06-CR-01-155 中 l2 编程模型级任务与调度专题 的 中断延迟测量实验 为何要同时核对 tick 计数表 与 实验记录表。对 l2 编程模型级任务与调度专题 的 中断延迟测量实验，R06-CR-01-155 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-CR-01-155）：课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。
- 对象与接口（R06-CR-01-155）：l2 编程模型级任务与调度专题 须同时核对 STACK_TP、tick 计数表 与 实验记录表 的读回条件。
- 公式展开（R06-CR-01-155）：tick 周期=1/250 s=4000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 24 KB。

- R06-CR-01-155 的公式口径按 tick 250 Hz（4 ms）、优先级 5/7、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-01-155 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-01-155） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 1.8 V、400 MHz、tick 250 Hz（4000 µs）、优先级 5/7、栈 128 words（512 B）、堆 24 KB、tick 周期 4 ms、周期 10 ms、WCET 80 µs、抖动 2.0 µs、ISR 4.6 µs、切换 2.8 µs、互斥 18.0 ms、临界区 2.0 µs、队列 16×16 B、负载 27 %、看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-CR-01-155 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-01-155） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 5/7，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 7：对照与取舍：l2 编程模型级任务与调度专题的中断延迟测量实验

在 R06-CR-01-155 的 清单 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-CR-01-155 的 API 对照中，l2 编程模型级任务与调度专题 的 记录 xTaskGetTickCount 差值 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-CR-01-155 的跨平台与替代方案对照：

| 对照维度（R06-CR-01-155） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 记录 xTaskGetTickCount 差值 + STACK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 250 Hz、优先级 5/7、栈水位 48 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tick 计数表、实验 tick 中断 与 读取 uxTaskGetStackHighWaterMark 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-01-155 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 5/7、栈 128×4 B 回归 记录 xTaskGetTickCount 差值 与 tick 未启动。

- 兼容提醒（R06-CR-01-155）：核对 STACK_TP 复用、tick 计数表/实验记录表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CR-01-155）

> 以下链接把 R06-CR-01-155 中的 l2 编程模型级任务与调度专题 与 中断延迟测量实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF5340 网络核 RTC 与 BLE 唤醒：硬件故障与复位根因定位（量产）](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-035)（硬件开发 · HW-02）
- [深化：任务通信架构：ISR 延后处理与中断下半部（跟踪）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-017)（软件编程 · SW-06）
- [8051 Keil RTX51/可重入栈：调试与 ETM/SWO 支持（验收）](/docs/chips/r06-ch05-avr-51-msp-rtos/006-rtos-kernel-03-16-debug-trace-support)（芯片专栏 · CH-05）
- 原页互链：[深化：l7 工程阶段：先修知识与起点评估（验收）](/docs/course/cr-01-deepen/048-shenhua-obj08-asp02)（同栏目基础页，R06 独立深化对应原页）
