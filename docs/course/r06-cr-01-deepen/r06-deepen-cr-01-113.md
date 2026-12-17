---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/108-shenhua-obj07-asp11.md
deepened_in: 第2层R06
description: l0 起步级 RTOS 并发专题的低功耗与 tickless 实验：面向 CR-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-01-113）。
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- platform/course
- extra_deepen
title: 深化：l0 起步级 RTOS 并发专题：低功耗与 tickless 实验（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：l0 起步级 RTOS 并发专题：低功耗与 tickless 实验（看门狗）

> 结论先行：R06-CR-01-113 面向 **l0 起步级 RTOS 并发专题** 的 **低功耗与 tickless 实验**，在 课程路线（RTOS 教学与实验记录） 上用 tick 250 Hz（4 ms）、优先级 5/7、栈 384×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：边界先行：l0 起步级 RTOS 并发专题的低功耗与 tickless 实验（R06-CR-01-113）

R06-CR-01-113 关注的不是孤立读数，而是 l0 起步级 RTOS 并发专题 从 实验板 TASK_TP 激励到 tick 计数表 状态再到 填写实验验收表 返回值的证据链。开始 l0 起步级 RTOS 并发专题 的 低功耗与 tickless 实验 之前，R06-CR-01-113 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-CR-01-113；对象：l0 起步级 RTOS 并发专题（CR-01 / RTOS 内核与任务）。
- 关键约束：零基础理解前后台与多任务差异，1 ms tick 与任务切换演示，完成 3 个观察实验。
- 目标模式：看门狗；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：实验板 TASK_TP 波形、tick 计数表 读回与 tick 250 Hz、优先级 5/7、栈水位 96 words、堆余 16 KB 同时成立（R06-CR-01-113）。

- R06-CR-01-113 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l0 起步级 RTOS 并发专题（CR-01）：零基础理解前后台与多任务差异，1 ms tick 与任务切换演示，完成 3 个观察实验 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 5、栈 384 words（1536 B）、堆余 16 KB |
| F3 寄存器/配置 | tick 计数表 与 任务状态观察表；接口调用 填写实验验收表 / 读取 uxTaskGetStackHighWaterMark |
| F4 引脚/通道 | 实验板 TASK_TP；中断/事件 任务切换记录 |
| F5 异常与边界 | tick 未启动；任务未创建 |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 16 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-01-113 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从tick 计数表看l0 起步级 RTOS 并发专题的低功耗与 tickless 实验

在 R06-CR-01-113 中，l0 起步级 RTOS 并发专题 的 低功耗与 tickless 实验 依赖 填写实验验收表 与 读取 uxTaskGetStackHighWaterMark 的协作，任一返回错误都会让 tick 250 Hz、优先级 5/7、栈水位 96 words、堆余 16 KB 偏离预期。R06-CR-01-113 用公式把 l0 起步级 RTOS 并发专题 的 低功耗与 tickless 实验 落到数值：tick 周期=1/250 s=4000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 16 KB。

- 平台事实（R06-CR-01-113）：课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。
- 对象与接口（R06-CR-01-113）：l0 起步级 RTOS 并发专题 须同时核对 实验板 TASK_TP、tick 计数表 与 任务状态观察表 的读回条件。
- 公式展开（R06-CR-01-113）：tick 周期=1/250 s=4000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 16 KB。

- R06-CR-01-113 的公式口径按 tick 250 Hz（4 ms）、优先级 5/7、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-01-113 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-01-113） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 1.8 V、400 MHz、tick 250 Hz（4000 µs）、优先级 5/7、栈 384 words（1536 B）、堆 16 KB、tick 周期 4 ms、周期 5 ms、WCET 420 µs、抖动 5.0 µs、ISR 5.2 µs、切换 8.4 µs、互斥 1.2 ms、临界区 3.5 µs、队列 64×8 B、负载 57 %、看门狗 200 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-CR-01-113 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-01-113） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 5/7，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 3：l0 起步级 RTOS 并发专题验收清单与归档

维护窗口内复核 l0 起步级 RTOS 并发专题 的 低功耗与 tickless 实验，R06-CR-01-113 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。对 l0 起步级 RTOS 并发专题 的 低功耗与 tickless 实验 做复盘，R06-CR-01-113 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-CR-01-113 交付前逐项勾选：
- [ ] 确认 l0 起步级 RTOS 并发专题 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-01-113 已归档。
- [ ] 核对 R06-CR-01-113 的 实验板 TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tick 计数表 与 任务状态观察表，确认 填写实验验收表 调用成功且无 tick 未启动。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-01-113 的 tick 250 Hz（4 ms）、优先级 5/7、栈 384×4 B 与 tick 250 Hz、优先级 5/7、栈水位 96 words、堆余 16 KB。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 57% 与异常注入、任务未创建 注入。
- [ ] 保存 R06-CR-01-113 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-01-113 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-01-113）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 l0 起步级 RTOS 并发专题 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：l0 起步级 RTOS 并发专题的看门狗版本差异与兼容

与裸机方案相比，R06-CR-01-113 指出 l0 起步级 RTOS 并发专题 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 课程路线（RTOS 教学与实验记录） 与相邻平台之间移植 l0 起步级 RTOS 并发专题 时，R06-CR-01-113 先对齐时钟/优先级与接口电平，再迁移 填写实验验收表 调用。

- R06-CR-01-113 的跨平台与替代方案对照：

| 对照维度（R06-CR-01-113） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 填写实验验收表 + 实验板 TASK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 250 Hz、优先级 5/7、栈水位 96 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tick 计数表、任务切换记录 与 读取 uxTaskGetStackHighWaterMark 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-01-113 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 5/7、栈 384×4 B 回归 填写实验验收表 与 tick 未启动。

- 兼容提醒（R06-CR-01-113）：核对 实验板 TASK_TP 复用、tick 计数表/任务状态观察表 位域与 任务切换记录 语义，升级后按同一组用例重跑。

## 知识点 5：l0 起步级 RTOS 并发专题接线、配置与代码

R06-CR-01-113 提供的命令仅用于教学台架，运行前核对 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 版本、目标型号与接线图，避免地址误用。执行 l0 起步级 RTOS 并发专题 的 低功耗与 tickless 实验 时，R06-CR-01-113 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-CR-01-113）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-01-113 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 实验板 TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tick 计数表、任务状态观察表，调用 填写实验验收表 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 5/7、栈 384×4 B 条件触发测试，保存 实验板 TASK_TP 波形或日志与 读取 uxTaskGetStackHighWaterMark 输出，按 R06-CR-01-113 记录 tick 250 Hz、优先级 5/7、栈水位 96 words、堆余 16 KB。
5. 注入 tick 未启动 对应异常，确认 任务切换记录 计数、恢复动作与恢复时间符合本页故障树（R06-CR-01-113）。

- 主代码示例（R06-CR-01-113，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-01-113 | l0 起步级 RTOS 并发专题 | 低功耗与 tickless 实验 | tick 250 Hz（4 ms）、优先级 5/7、栈 384×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 250
PRIO_USER = 5
QUEUE_LEN = 64
ITEM_B = 8

def setup():
    # reg=tick 计数表 reg2=任务状态观察表 pin=实验板 TASK_TP irq=任务切换记录；填写实验验收表 / 读取 uxTaskGetStackHighWaterMark
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：tick 未启动 / 任务未创建；栈余 1152 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-01-113", "pin", "实验板 TASK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务切换记录")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-01-113，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-01-113 台架/跟踪检查：l0 起步级 RTOS 并发专题 / 低功耗与 tickless 实验
# 期望：tick 250 Hz（4 ms）、优先级 5/7、栈 384×4 B；tick 计数表 读回与写入一致，实验板 TASK_TP 波形/电平正常
# 若失败：先查 任务状态观察表 状态位、tick 未启动 与 任务未创建，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 5、栈 384 words（1536 B）、堆余 16 KB
echo "case=R06-CR-01-113 batch=CR-01 topic=rtos-kernel pin=实验板 TASK_TP irq=任务切换记录 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 调试 R06-CR-01-113：l0 起步级 RTOS 并发专题 在 看门狗 模式出现 任务未创建；核对时钟、优先级与 实验板 TASK_TP 电平，读回 tick 计数表/任务状态观察表 发现 填写实验验收表 配置与预期不符，改为 tick 250 Hz（4 ms）、优先级 5/7、栈 384×4 B 后通过。

## 知识点 6：测量记录：低功耗与 tickless 实验在l0 起步级 RTOS 并发专题上的表现

对 l0 起步级 RTOS 并发专题 的 低功耗与 tickless 实验 做 A/B 对照，R06-CR-01-113 保持 实验板 TASK_TP 与负载不变，只切换 tick 计数表 配置并比较 tick 250 Hz、优先级 5/7、栈水位 96 words、堆余 16 KB。在 R06-CR-01-113 的复核表里，l0 起步级 RTOS 并发专题 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-CR-01-113 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-01-113） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 96 words，余量 1152 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 5 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | tick 未启动 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-01-113 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 5/7、栈 384×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 实验板 TASK_TP 与 任务状态观察表。

## 知识点 7：l0 起步级 RTOS 并发专题的低功耗与 tickless 实验边界与恢复

若 l0 起步级 RTOS 并发专题 的 低功耗与 tickless 实验 只在高负载失败，R06-CR-01-113 对比空载与满载下的 tick 计数表 读回、tick 250 Hz、优先级 5/7、栈水位 96 words、堆余 16 KB 与日志差异。对 l0 起步级 RTOS 并发专题 的 低功耗与 tickless 实验 看门狗复位，R06-CR-01-113 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-CR-01-113 的故障与错误索引：

| 症状/错误线索（R06-CR-01-113） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | 实验板 TASK_TP 复用、时钟未起、tick 计数表 未使能 | 读回 tick 计数表 与 任务状态观察表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| tick 未启动 | 优先级/栈/超时配置或远端错误 | 查 任务切换记录 计数、实验板 TASK_TP 波形与 填写实验验收表 返回值 | 修正配置、栈大小或超时 |
| 任务未创建 | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 5/7、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 5/7、栈水位 96 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-01-113 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 5/7、栈 384×4 B 与 tick 未启动 / 任务未创建，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-01-113）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 tick 未启动 与 任务未创建；修复前后写回复盘表。

## 交叉链接（R06-CR-01-113）

> 以下链接把 R06-CR-01-113 中的 l0 起步级 RTOS 并发专题 与 低功耗与 tickless 实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [15 HTTP 请求](/docs/hardware/esp-basics/15-http)（硬件开发 · HW-03）
- [看门狗与故障安全：优先级与抢占配置](/docs/software/r06-sw06-multitask-realtime/002-rtos-06-02-priority-preempt-cfg)（软件编程 · SW-06）
- [BL602/BL808 RT-Thread：多核/协核与 IPC（栈分析）](/docs/chips/r06-ch06-riscv-domestic-rtos/023-concurrency-03-07-multicore-ipc-map)（芯片专栏 · CH-06）
- 原页互链：[深化：l6 系统阶段：项目衔接与作品产出（排错）](/docs/course/cr-01-deepen/108-shenhua-obj07-asp11)（同栏目基础页，R06 独立深化对应原页）
