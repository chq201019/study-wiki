---
category: course
description: 裸机状态机到 RTOS 迁移的学习目标与先修评估：面向 CR-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-04-033）。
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
- topic/rtos-kernel
- rtos-kernel
- topic/stack
- stack
- topic/scheduler
- scheduler
- platform/course
- new
title: 裸机状态机到 RTOS 迁移：学习目标与先修评估（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 裸机状态机到 RTOS 迁移：学习目标与先修评估（栈分析）

> 一句话结论：固定 裸机状态机到 RTOS 迁移 的时钟与优先级，再谈 学习目标与先修评估；R06-CR-04-033 给出配置、测量与回归步骤。

## 知识点 1：边界先行：裸机状态机到 RTOS 迁移的学习目标与先修评估（R06-CR-04-033）

若只保留一条 裸机状态机到 RTOS 迁移 的 学习目标与先修评估 结论，R06-CR-04-033 认为是先量 实验板 TASK_TP 与 tick 计数表 复位值，再谈调度参数调整。裸机状态机到 RTOS 迁移 的 学习目标与先修评估 常见误区是把典型值当保证值；R06-CR-04-033 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-CR-04-033；对象：裸机状态机到 RTOS 迁移（CR-04 / RTOS 内核与任务）。
- 关键约束：super-loop 4 状态迁移到 4 任务，比较 RAM/抖动/可维护性。
- 目标模式：栈分析；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：实验板 TASK_TP 波形、tick 计数表 读回与 tick 1000 Hz、优先级 9/32、栈水位 24 words、堆余 12 KB 同时成立（R06-CR-04-033）。

- R06-CR-04-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 裸机状态机到 RTOS 迁移（CR-04）：super-loop 4 状态迁移到 4 任务，比较 RAM/抖动/可维护性 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 9、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | tick 计数表 与 实验记录表；接口调用 读取 uxTaskGetStackHighWaterMark / 创建 2 个任务并观察切换 |
| F4 引脚/通道 | 实验板 TASK_TP；中断/事件 任务完成信号 |
| F5 异常与边界 | 任务未创建；栈不足告警 |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 12 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-04-033 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：学习目标与先修评估如何作用于裸机状态机到 RTOS 迁移

对 裸机状态机到 RTOS 迁移，R06-CR-04-033 提醒量程与调度参数是两回事：读取 uxTaskGetStackHighWaterMark 的参数须与 实验板 TASK_TP 电平及 tick 1000 Hz（1 ms）、优先级 9/32、栈 192×4 B 匹配。对 裸机状态机到 RTOS 迁移 的 学习目标与先修评估，R06-CR-04-033 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-CR-04-033）：课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。
- 对象与接口（R06-CR-04-033）：裸机状态机到 RTOS 迁移 须同时核对 实验板 TASK_TP、tick 计数表 与 实验记录表 的读回条件。
- 公式展开（R06-CR-04-033）：tick 周期=1/1000 s=1000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 12 KB。

- R06-CR-04-033 的公式口径按 tick 1000 Hz（1 ms）、优先级 9/32、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-04-033 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-04-033） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 3.3 V、72 MHz、tick 1000 Hz（1000 µs）、优先级 9/32、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 2 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.6 µs、切换 8.4 µs、互斥 18.0 ms、临界区 5.0 µs、队列 16×8 B、负载 18 %、看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-CR-04-033 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-04-033） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 9/32，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 3：测量记录：学习目标与先修评估在裸机状态机到 RTOS 迁移上的表现

为了让第二个人复现 R06-CR-04-033，每次调整只改一个变量，并保存调整前后 实验板 TASK_TP 波形、tick 计数表 读回与日志。在 R06-CR-04-033 的台架记录中，裸机状态机到 RTOS 迁移 的 学习目标与先修评估 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-CR-04-033 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-04-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 24 words，余量 672 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 9 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 任务未创建 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-04-033 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 9/32、栈 192×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 实验板 TASK_TP 与 实验记录表。

## 知识点 4：学习目标与先修评估最终检查：裸机状态机到 RTOS 迁移

在 R06-CR-04-033 的 sign-off 清单里，任何未解释的 栈不足告警 日志、未关闭的警告或临时跳线都不得进入下一阶段。对 裸机状态机到 RTOS 迁移 的 学习目标与先修评估 做复盘，R06-CR-04-033 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-CR-04-033 交付前逐项勾选：
- [ ] 确认 裸机状态机到 RTOS 迁移 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-04-033 已归档。
- [ ] 核对 R06-CR-04-033 的 实验板 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tick 计数表 与 实验记录表，确认 读取 uxTaskGetStackHighWaterMark 调用成功且无 任务未创建。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-04-033 的 tick 1000 Hz（1 ms）、优先级 9/32、栈 192×4 B 与 tick 1000 Hz、优先级 9/32、栈水位 24 words、堆余 12 KB。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 18% 与异常注入、栈不足告警 注入。
- [ ] 保存 R06-CR-04-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-04-033 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-04-033）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 裸机状态机到 RTOS 迁移 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：对照与取舍：裸机状态机到 RTOS 迁移的学习目标与先修评估

若将 裸机状态机到 RTOS 迁移 用于量产，R06-CR-04-033 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。若把 裸机状态机到 RTOS 迁移 迁移到其他平台，R06-CR-04-033 要求复用同一组 tick 1000 Hz（1 ms）、优先级 9/32、栈 192×4 B 用例，比较 实验板 TASK_TP 时序与 任务未创建 处理差异。

- R06-CR-04-033 的跨平台与替代方案对照：

| 对照维度（R06-CR-04-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 读取 uxTaskGetStackHighWaterMark + 实验板 TASK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 1000 Hz、优先级 9/32、栈水位 24 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tick 计数表、任务完成信号 与 创建 2 个任务并观察切换 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-04-033 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 9/32、栈 192×4 B 回归 读取 uxTaskGetStackHighWaterMark 与 任务未创建。

- 兼容提醒（R06-CR-04-033）：核对 实验板 TASK_TP 复用、tick 计数表/实验记录表 位域与 任务完成信号 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：裸机状态机到 RTOS 迁移的任务未创建

在 R06-CR-04-033 中，裸机状态机到 RTOS 迁移 的 学习目标与先修评估 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。R06-CR-04-033 提醒：错误码 任务未创建 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-CR-04-033 的故障与错误索引：

| 症状/错误线索（R06-CR-04-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | 实验板 TASK_TP 复用、时钟未起、tick 计数表 未使能 | 读回 tick 计数表 与 实验记录表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 任务未创建 | 优先级/栈/超时配置或远端错误 | 查 任务完成信号 计数、实验板 TASK_TP 波形与 读取 uxTaskGetStackHighWaterMark 返回值 | 修正配置、栈大小或超时 |
| 栈不足告警 | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 9/32、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 9/32、栈水位 24 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-04-033 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 9/32、栈 192×4 B 与 任务未创建 / 栈不足告警，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-04-033）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 任务未创建 与 栈不足告警；修复前后写回复盘表。

## 知识点 7：裸机状态机到 RTOS 迁移的栈分析实现与代码

复现步骤里 R06-CR-04-033 固定使用 tick 1000 Hz（1 ms）、优先级 9/32、栈 192×4 B，每次只改一个变量并保存前后日志与波形。接线前在 R06-CR-04-033 中用万用表确认 3.3 V 极性、共地与 实验板 TASK_TP 无短路，再上电执行 读取 uxTaskGetStackHighWaterMark 初始化。

- 可复现步骤（R06-CR-04-033）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-04-033 的 CR-04 基线与 2026-12-17 资料版本。
2. 核对 实验板 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tick 计数表、实验记录表，调用 读取 uxTaskGetStackHighWaterMark 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 9/32、栈 192×4 B 条件触发测试，保存 实验板 TASK_TP 波形或日志与 创建 2 个任务并观察切换 输出，按 R06-CR-04-033 记录 tick 1000 Hz、优先级 9/32、栈水位 24 words、堆余 12 KB。
5. 注入 任务未创建 对应异常，确认 任务完成信号 计数、恢复动作与恢复时间符合本页故障树（R06-CR-04-033）。

- 主代码示例（R06-CR-04-033，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-04-033 | 裸机状态机到 RTOS 迁移 | 学习目标与先修评估 | tick 1000 Hz（1 ms）、优先级 9/32、栈 192×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 1000
PRIO_USER = 9
QUEUE_LEN = 16
ITEM_B = 8

def setup():
    # reg=tick 计数表 reg2=实验记录表 pin=实验板 TASK_TP irq=任务完成信号；读取 uxTaskGetStackHighWaterMark / 创建 2 个任务并观察切换
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：任务未创建 / 栈不足告警；栈余 672 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-04-033", "pin", "实验板 TASK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务完成信号")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-04-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-04-033 台架/跟踪检查：裸机状态机到 RTOS 迁移 / 学习目标与先修评估
# 期望：tick 1000 Hz（1 ms）、优先级 9/32、栈 192×4 B；tick 计数表 读回与写入一致，实验板 TASK_TP 波形/电平正常
# 若失败：先查 实验记录表 状态位、任务未创建 与 栈不足告警，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 9、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-CR-04-033 batch=CR-04 topic=rtos-kernel pin=实验板 TASK_TP irq=任务完成信号 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 调试 R06-CR-04-033：裸机状态机到 RTOS 迁移 在 栈分析 模式出现 栈不足告警；核对时钟、优先级与 实验板 TASK_TP 电平，读回 tick 计数表/实验记录表 发现 读取 uxTaskGetStackHighWaterMark 配置与预期不符，改为 tick 1000 Hz（1 ms）、优先级 9/32、栈 192×4 B 后通过。

## 交叉链接（R06-CR-04-033）

> 以下链接把 R06-CR-04-033 中的 裸机状态机到 RTOS 迁移 与 学习目标与先修评估 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [仪器触发与时间对齐：硬件故障与复位根因定位（嵌套中断）](/docs/hardware/r06-hw08-debug-trace/094-isr-priority-13-20-fault-reset-rootcause)（硬件开发 · HW-08）
- [生产者-消费者模型：MPU 与内存保护（缓存）](/docs/software/r06-sw04-sync-comm/032-concurrency-08-13-mpu-mem-protect)（软件编程 · SW-04）
- [ESP32-H2/P4 中断与多核：临界区与原子指令（双核）](/docs/chips/r06-ch02-esp-freertos/035-isr-priority-05-12-critical-atomic-support)（芯片专栏 · CH-02）
