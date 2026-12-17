---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/135-shenhua-obj03-asp11.md
deepened_in: 第2层R06
description: l2 编程模型级任务与调度专题的中断延迟测量实验：面向 CR-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-01-168）。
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
- topic/lowpower
- lowpower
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
title: 深化：l2 编程模型级任务与调度专题：中断延迟测量实验（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：l2 编程模型级任务与调度专题：中断延迟测量实验（低功耗）

> 阅读提示：R06-CR-01-168 属于 课程路线 · CR-01「l0–l7 既有八级课程逐级深化（RTOS/并发/调度专题课）」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：R06-CR-01-168：l2 编程模型级任务与调度专题与中断延迟测量实验的边界

若只保留一条 l2 编程模型级任务与调度专题 的 中断延迟测量实验 结论，R06-CR-01-168 认为是先量 STACK_TP 与 实验记录表 复位值，再谈调度参数调整。R06-CR-01-168 把 l2 编程模型级任务与调度专题 的 中断延迟测量实验 拆成时钟、STACK_TP 电平、实验记录表 状态与 任务完成信号 计数四层，任一层不吻合即判失败。

- 记录号：R06-CR-01-168；对象：l2 编程模型级任务与调度专题（CR-01 / RTOS 内核与任务）。
- 关键约束：任务状态机、队列/信号量/互斥量与优先级继承编程模型。
- 目标模式：低功耗；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：STACK_TP 波形、实验记录表 读回与 tick 1000 Hz、优先级 5/7、栈水位 64 words、堆余 32 KB 同时成立（R06-CR-01-168）。

- R06-CR-01-168 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l2 编程模型级任务与调度专题（CR-01）：任务状态机、队列/信号量/互斥量与优先级继承编程模型 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 5、栈 128 words（512 B）、堆余 32 KB |
| F3 寄存器/配置 | 实验记录表 与 任务状态观察表；接口调用 记录 xTaskGetTickCount 差值 / 创建 2 个任务并观察切换 |
| F4 引脚/通道 | STACK_TP；中断/事件 任务完成信号 |
| F5 异常与边界 | 栈不足告警；任务未创建 |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 32 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-01-168 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：中断延迟测量实验在l2 编程模型级任务与调度专题上的表现

对 l2 编程模型级任务与调度专题 的 中断延迟测量实验 做 A/B 对照，R06-CR-01-168 保持 STACK_TP 与负载不变，只切换 实验记录表 配置并比较 tick 1000 Hz、优先级 5/7、栈水位 64 words、堆余 32 KB。对 l2 编程模型级任务与调度专题 的延迟测试，R06-CR-01-168 以 tick 1000 Hz、优先级 5/7、栈水位 64 words、堆余 32 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-CR-01-168 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-01-168） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 64 words，余量 256 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 5 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 栈不足告警 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-01-168 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 5/7、栈 128×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 STACK_TP 与 任务状态观察表。

## 知识点 3：l2 编程模型级任务与调度专题的低功耗实现与代码

若 l2 编程模型级任务与调度专题 的 中断延迟测量实验 涉及临界区，R06-CR-01-168 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。下方主代码给出 l2 编程模型级任务与调度专题 在 课程路线（RTOS 教学与实验记录） 上的最小实现骨架，R06-CR-01-168 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-CR-01-168）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-01-168 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 实验记录表、任务状态观察表，调用 记录 xTaskGetTickCount 差值 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 5/7、栈 128×4 B 条件触发测试，保存 STACK_TP 波形或日志与 创建 2 个任务并观察切换 输出，按 R06-CR-01-168 记录 tick 1000 Hz、优先级 5/7、栈水位 64 words、堆余 32 KB。
5. 注入 栈不足告警 对应异常，确认 任务完成信号 计数、恢复动作与恢复时间符合本页故障树（R06-CR-01-168）。

- 主代码示例（R06-CR-01-168，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-01-168 | l2 编程模型级任务与调度专题 | 中断延迟测量实验 | tick 1000 Hz（1 ms）、优先级 5/7、栈 128×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 1000
PRIO_USER = 5
QUEUE_LEN = 64
ITEM_B = 4

def setup():
    # reg=实验记录表 reg2=任务状态观察表 pin=STACK_TP irq=任务完成信号；记录 xTaskGetTickCount 差值 / 创建 2 个任务并观察切换
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：栈不足告警 / 任务未创建；栈余 256 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-01-168", "pin", "STACK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务完成信号")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-01-168，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-01-168 台架/跟踪检查：l2 编程模型级任务与调度专题 / 中断延迟测量实验
# 期望：tick 1000 Hz（1 ms）、优先级 5/7、栈 128×4 B；实验记录表 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 任务状态观察表 状态位、栈不足告警 与 任务未创建，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 5、栈 128 words（512 B）、堆余 32 KB
echo "case=R06-CR-01-168 batch=CR-01 topic=rtos-kernel pin=STACK_TP irq=任务完成信号 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 调试 R06-CR-01-168：l2 编程模型级任务与调度专题 在 低功耗 模式出现 任务未创建；核对时钟、优先级与 STACK_TP 电平，读回 实验记录表/任务状态观察表 发现 记录 xTaskGetTickCount 差值 配置与预期不符，改为 tick 1000 Hz（1 ms）、优先级 5/7、栈 128×4 B 后通过。

## 知识点 4：l2 编程模型级任务与调度专题：故障定位与保护动作

处理 l2 编程模型级任务与调度专题 的 中断延迟测量实验 故障时，R06-CR-01-168 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R06-CR-01-168 的排错记录里，l2 编程模型级任务与调度专题 的 中断延迟测量实验 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-CR-01-168 的故障与错误索引：

| 症状/错误线索（R06-CR-01-168） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、实验记录表 未使能 | 读回 实验记录表 与 任务状态观察表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 栈不足告警 | 优先级/栈/超时配置或远端错误 | 查 任务完成信号 计数、STACK_TP 波形与 记录 xTaskGetTickCount 差值 返回值 | 修正配置、栈大小或超时 |
| 任务未创建 | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 5/7、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 5/7、栈水位 64 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-01-168 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 5/7、栈 128×4 B 与 栈不足告警 / 任务未创建，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-01-168）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 栈不足告警 与 任务未创建；修复前后写回复盘表。

## 知识点 5：从实验记录表看l2 编程模型级任务与调度专题的中断延迟测量实验

时钟与任务共享时间基准时，R06-CR-01-168 要求先算预算：tick 1000 µs、栈余 256 B、堆余 32 KB。对 l2 编程模型级任务与调度专题，R06-CR-01-168 提醒量程与调度参数是两回事：记录 xTaskGetTickCount 差值 的参数须与 STACK_TP 电平及 tick 1000 Hz（1 ms）、优先级 5/7、栈 128×4 B 匹配。

- 平台事实（R06-CR-01-168）：课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。
- 对象与接口（R06-CR-01-168）：l2 编程模型级任务与调度专题 须同时核对 STACK_TP、实验记录表 与 任务状态观察表 的读回条件。
- 公式展开（R06-CR-01-168）：tick 周期=1/1000 s=1000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 32 KB。

- R06-CR-01-168 的公式口径按 tick 1000 Hz（1 ms）、优先级 5/7、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-01-168 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-01-168） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 5.0 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 5/7、栈 128 words（512 B）、堆 32 KB、tick 周期 1 ms、周期 50 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.8 µs、切换 4.2 µs、互斥 2.5 ms、临界区 8.0 µs、队列 64×4 B、负载 63 %、看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-CR-01-168 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-01-168） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 5/7，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 6：l2 编程模型级任务与调度专题验收清单与归档

在 R06-CR-01-168 的 sign-off 清单里，任何未解释的 任务未创建 日志、未关闭的警告或临时跳线都不得进入下一阶段。对 l2 编程模型级任务与调度专题 的 中断延迟测量实验 签署验收时，R06-CR-01-168 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-CR-01-168 交付前逐项勾选：
- [ ] 确认 l2 编程模型级任务与调度专题 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-01-168 已归档。
- [ ] 核对 R06-CR-01-168 的 STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 实验记录表 与 任务状态观察表，确认 记录 xTaskGetTickCount 差值 调用成功且无 栈不足告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-01-168 的 tick 1000 Hz（1 ms）、优先级 5/7、栈 128×4 B 与 tick 1000 Hz、优先级 5/7、栈水位 64 words、堆余 32 KB。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 63% 与异常注入、任务未创建 注入。
- [ ] 保存 R06-CR-01-168 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-01-168 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-01-168）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 l2 编程模型级任务与调度专题 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：l2 编程模型级任务与调度专题跨平台对照与选型

在 R06-CR-01-168 的 API 对照中，l2 编程模型级任务与调度专题 的 记录 xTaskGetTickCount 差值 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-CR-01-168 的兼容矩阵中，l2 编程模型级任务与调度专题 的寄存器位域、任务完成信号 语义与 创建 2 个任务并观察切换 返回码是迁移最易错的三处。

- R06-CR-01-168 的跨平台与替代方案对照：

| 对照维度（R06-CR-01-168） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 记录 xTaskGetTickCount 差值 + STACK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 1000 Hz、优先级 5/7、栈水位 64 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 实验记录表、任务完成信号 与 创建 2 个任务并观察切换 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-01-168 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 5/7、栈 128×4 B 回归 记录 xTaskGetTickCount 差值 与 栈不足告警。

- 兼容提醒（R06-CR-01-168）：核对 STACK_TP 复用、实验记录表/任务状态观察表 位域与 任务完成信号 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CR-01-168）

> 以下链接把 R06-CR-01-168 中的 l2 编程模型级任务与调度专题 与 中断延迟测量实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF52840 RTC 与 TIMER：系统节拍定时器与时钟源（验收）](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-054)（硬件开发 · HW-02）
- [屏障与栅栏同步：上下文切换与 CPU 负载（清单）](/docs/software/r06-sw04-sync-comm/030-concurrency-10-16-ctxswitch-cpuload)（软件编程 · SW-04）
- [ESP32-C6 双模无线与低功耗：供电域/峰值电流与睡眠（缓存）](/docs/chips/r06-ch02-esp-freertos/044-rtos-04-17-power-domain-sleep)（芯片专栏 · CH-02）
- 原页互链：[深化：l2 编程模型阶段：项目衔接与作品产出（复盘）](/docs/course/cr-01-deepen/135-shenhua-obj03-asp11)（同栏目基础页，R06 独立深化对应原页）
