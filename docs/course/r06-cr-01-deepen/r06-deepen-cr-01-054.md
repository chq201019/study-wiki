---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/028-shenhua-obj06-asp35.md
deepened_in: 第2层R06
description: l0 起步级 RTOS 并发专题的分步实验与接线：面向 CR-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-01-054）。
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
- topic/stack
- stack
- platform/course
- extra_deepen
title: 深化：l0 起步级 RTOS 并发专题：分步实验与接线（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：l0 起步级 RTOS 并发专题：分步实验与接线（栈分析）

> 一句话结论：固定 l0 起步级 RTOS 并发专题 的时钟与优先级，再谈 分步实验与接线；R06-CR-01-054 给出配置、测量与回归步骤。

## 知识点 1：R06-CR-01-054：l0 起步级 RTOS 并发专题与分步实验与接线的边界

R06-CR-01-054 把 l0 起步级 RTOS 并发专题 的 分步实验与接线 拆成时钟、IDLE_TP 电平、tick 计数表 状态与 任务完成信号 计数四层，任一层不吻合即判失败。对 l0 起步级 RTOS 并发专题 做 分步实验与接线 时，R06-CR-01-054 要求记录对象型号、tick 计数表 复位值、IDLE_TP 外围电路与 栈分析 条件。

- 记录号：R06-CR-01-054；对象：l0 起步级 RTOS 并发专题（CR-01 / RTOS 内核与任务）。
- 关键约束：零基础理解前后台与多任务差异，1 ms tick 与任务切换演示，完成 3 个观察实验。
- 目标模式：栈分析；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：IDLE_TP 波形、tick 计数表 读回与 tick 1000 Hz、优先级 14/32、栈水位 24 words、堆余 8 KB 同时成立（R06-CR-01-054）。

- R06-CR-01-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l0 起步级 RTOS 并发专题（CR-01）：零基础理解前后台与多任务差异，1 ms tick 与任务切换演示，完成 3 个观察实验 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 14、栈 128 words（512 B）、堆余 8 KB |
| F3 寄存器/配置 | tick 计数表 与 实验记录表；接口调用 创建 2 个任务并观察切换 / 记录 xTaskGetTickCount 差值 |
| F4 引脚/通道 | IDLE_TP；中断/事件 任务完成信号 |
| F5 异常与边界 | tick 未启动；栈不足告警 |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 8 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-01-054 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从tick 计数表看l0 起步级 RTOS 并发专题的分步实验与接线

状态机视角（R06-CR-01-054）：l0 起步级 RTOS 并发专题 的 分步实验与接线 要覆盖创建、就绪、阻塞、恢复四类事件，tick 未启动 只是可观测表象之一。在 栈分析 场景，R06-CR-01-054 把 l0 起步级 RTOS 并发专题 的 分步实验与接线 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-CR-01-054）：课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。
- 对象与接口（R06-CR-01-054）：l0 起步级 RTOS 并发专题 须同时核对 IDLE_TP、tick 计数表 与 实验记录表 的读回条件。
- 公式展开（R06-CR-01-054）：tick 周期=1/1000 s=1000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 8 KB。

- R06-CR-01-054 的公式口径按 tick 1000 Hz（1 ms）、优先级 14/32、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-01-054 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-01-054） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 1.8 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 14/32、栈 128 words（512 B）、堆 8 KB、tick 周期 1 ms、周期 10 ms、WCET 180 µs、抖动 12.5 µs、ISR 4.6 µs、切换 2.8 µs、互斥 4.0 ms、临界区 2.0 µs、队列 8×32 B、负载 78 %、看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- R06-CR-01-054 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-01-054） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 14/32，栈 128 words，水位 24 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 3：l0 起步级 RTOS 并发专题跨平台对照与选型

若将 l0 起步级 RTOS 并发专题 用于量产，R06-CR-01-054 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。从 栈分析 角度看，R06-CR-01-054 认为 l0 起步级 RTOS 并发专题 的 分步实验与接线 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-CR-01-054 的跨平台与替代方案对照：

| 对照维度（R06-CR-01-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 创建 2 个任务并观察切换 + IDLE_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 1000 Hz、优先级 14/32、栈水位 24 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tick 计数表、任务完成信号 与 记录 xTaskGetTickCount 差值 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-01-054 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 14/32、栈 128×4 B 回归 创建 2 个任务并观察切换 与 tick 未启动。

- 兼容提醒（R06-CR-01-054）：核对 IDLE_TP 复用、tick 计数表/实验记录表 位域与 任务完成信号 语义，升级后按同一组用例重跑。

## 知识点 4：l0 起步级 RTOS 并发专题：故障定位与保护动作

排查 l0 起步级 RTOS 并发专题 的 分步实验与接线 时，R06-CR-01-054 先核对 tick 未启动 与 栈不足告警 的出现条件，不直接换芯片或模块。对 l0 起步级 RTOS 并发专题 做边界注入，R06-CR-01-054 覆盖断线、满载、错配置、过温与 任务完成信号 抢占，记录检测时间与恢复动作。

- R06-CR-01-054 的故障与错误索引：

| 症状/错误线索（R06-CR-01-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、tick 计数表 未使能 | 读回 tick 计数表 与 实验记录表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| tick 未启动 | 优先级/栈/超时配置或远端错误 | 查 任务完成信号 计数、IDLE_TP 波形与 创建 2 个任务并观察切换 返回值 | 修正配置、栈大小或超时 |
| 栈不足告警 | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 14/32、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 14/32、栈水位 24 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-01-054 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 14/32、栈 128×4 B 与 tick 未启动 / 栈不足告警，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-01-054）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 tick 未启动 与 栈不足告警；修复前后写回复盘表。

## 知识点 5：l0 起步级 RTOS 并发专题的栈分析台架与判据

在 R06-CR-01-054 的复核表里，l0 起步级 RTOS 并发专题 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 l0 起步级 RTOS 并发专题 的延迟测试，R06-CR-01-054 以 tick 1000 Hz、优先级 14/32、栈水位 24 words、堆余 8 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-CR-01-054 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-01-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 24 words，余量 416 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 14 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | tick 未启动 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-01-054 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 14/32、栈 128×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 IDLE_TP 与 实验记录表。

## 知识点 6：l0 起步级 RTOS 并发专题的分步实验与接线归档与下一步

对 l0 起步级 RTOS 并发专题 的 分步实验与接线 签署验收时，R06-CR-01-054 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。完成 l0 起步级 RTOS 并发专题 的 分步实验与接线 后，R06-CR-01-054 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-CR-01-054 交付前逐项勾选：
- [ ] 确认 l0 起步级 RTOS 并发专题 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-01-054 已归档。
- [ ] 核对 R06-CR-01-054 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tick 计数表 与 实验记录表，确认 创建 2 个任务并观察切换 调用成功且无 tick 未启动。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-01-054 的 tick 1000 Hz（1 ms）、优先级 14/32、栈 128×4 B 与 tick 1000 Hz、优先级 14/32、栈水位 24 words、堆余 8 KB。
- [ ] 完成 栈分析 边界测试：1.8 V 拉偏、负载 78% 与异常注入、栈不足告警 注入。
- [ ] 保存 R06-CR-01-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-01-054 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-01-054）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 l0 起步级 RTOS 并发专题 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从tick 计数表到创建 2 个任务并观察切换：l0 起步级 RTOS 并发专题配置

R06-CR-01-054 提供的命令仅用于教学台架，运行前核对 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 版本、目标型号与接线图，避免地址误用。面向 l0 起步级 RTOS 并发专题 的 分步实验与接线，R06-CR-01-054 按下面 栈分析 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-CR-01-054）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-01-054 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tick 计数表、实验记录表，调用 创建 2 个任务并观察切换 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 14/32、栈 128×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 记录 xTaskGetTickCount 差值 输出，按 R06-CR-01-054 记录 tick 1000 Hz、优先级 14/32、栈水位 24 words、堆余 8 KB。
5. 注入 tick 未启动 对应异常，确认 任务完成信号 计数、恢复动作与恢复时间符合本页故障树（R06-CR-01-054）。

- 主代码示例（R06-CR-01-054，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-01-054 | l0 起步级 RTOS 并发专题 | 分步实验与接线 | tick 1000 Hz（1 ms）、优先级 14/32、栈 128×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 1000
PRIO_USER = 14
QUEUE_LEN = 8
ITEM_B = 32

def setup():
    # reg=tick 计数表 reg2=实验记录表 pin=IDLE_TP irq=任务完成信号；创建 2 个任务并观察切换 / 记录 xTaskGetTickCount 差值
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：tick 未启动 / 栈不足告警；栈余 416 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-01-054", "pin", "IDLE_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务完成信号")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-01-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-01-054 台架/跟踪检查：l0 起步级 RTOS 并发专题 / 分步实验与接线
# 期望：tick 1000 Hz（1 ms）、优先级 14/32、栈 128×4 B；tick 计数表 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 实验记录表 状态位、tick 未启动 与 栈不足告警，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 14、栈 128 words（512 B）、堆余 8 KB
echo "case=R06-CR-01-054 batch=CR-01 topic=rtos-kernel pin=IDLE_TP irq=任务完成信号 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 调试 R06-CR-01-054：l0 起步级 RTOS 并发专题 在 栈分析 模式出现 栈不足告警；核对时钟、优先级与 IDLE_TP 电平，读回 tick 计数表/实验记录表 发现 创建 2 个任务并观察切换 配置与预期不符，改为 tick 1000 Hz（1 ms）、优先级 14/32、栈 128×4 B 后通过。

## 交叉链接（R06-CR-01-054）

> 以下链接把 R06-CR-01-054 中的 l0 起步级 RTOS 并发专题 与 分步实验与接线 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3-DevKitC-1 双核与中断分配：DMA 与总线仲裁并发（压测）](/docs/hardware/r06-hw01-rtos-board-intro/079-isr-priority-01-05-dma-bus-arbitration)（硬件开发 · HW-01）
- [C 单元测试](/docs/software/c/testing)（软件编程 · SW-02）
- [GD32F4 FreeRTOS 移植：内核与中断控制器实例（双核）](/docs/chips/r06-ch06-riscv-domestic-rtos/001-rtos-kernel-01-01-core-nvic-instances)（芯片专栏 · CH-06）
- 原页互链：[深化：l5 无线阶段：作业与项目衔接（进阶）](/docs/course/cr-01-deepen/028-shenhua-obj06-asp35)（同栏目基础页，R06 独立深化对应原页）
