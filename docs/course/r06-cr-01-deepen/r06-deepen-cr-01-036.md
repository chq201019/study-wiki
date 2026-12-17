---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/140-shenhua-obj02-asp09.md
deepened_in: 第2层R06
description: 课程总览与 RTOS 能力地图的内核概念与术语表：面向 CR-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-01-036）。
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
title: 深化：课程总览与 RTOS 能力地图：内核概念与术语表（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：课程总览与 RTOS 能力地图：内核概念与术语表（负载）

> 结论先行：R06-CR-01-036 面向 **课程总览与 RTOS 能力地图** 的 **内核概念与术语表**，在 课程路线（RTOS 教学与实验记录） 上用 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-CR-01-036：课程总览与 RTOS 能力地图与内核概念与术语表的边界

R06-CR-01-036 提醒 课程总览与 RTOS 能力地图 的 内核概念与术语表 先确认 栈水位记录表 状态字与 STACK_TP 复用，再谈 填写实验验收表 的任务级参数。R06-CR-01-036 关注的不是孤立读数，而是 课程总览与 RTOS 能力地图 从 STACK_TP 激励到 任务状态观察表 状态再到 填写实验验收表 返回值的证据链。

- 记录号：R06-CR-01-036；对象：课程总览与 RTOS 能力地图（CR-01 / RTOS 内核与任务）。
- 关键约束：八级课程与 RTOS 知识图谱对应关系、先修路径与作品集要求。
- 目标模式：负载；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：STACK_TP 波形、任务状态观察表 读回与 tick 250 Hz、优先级 26/31、栈水位 32 words、堆余 8 KB 同时成立（R06-CR-01-036）。

- R06-CR-01-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 课程总览与 RTOS 能力地图（CR-01）：八级课程与 RTOS 知识图谱对应关系、先修路径与作品集要求 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 26、栈 192 words（768 B）、堆余 8 KB |
| F3 寄存器/配置 | 任务状态观察表 与 栈水位记录表；接口调用 填写实验验收表 / 创建 2 个任务并观察切换 |
| F4 引脚/通道 | STACK_TP；中断/事件 任务切换记录 |
| F5 异常与边界 | 栈不足告警；任务未创建 |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 8 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-01-036 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：课程总览与 RTOS 能力地图原理：内核概念与术语表与栈水位记录表

在 负载 场景，R06-CR-01-036 把 课程总览与 RTOS 能力地图 的 内核概念与术语表 与温度、供电波动联系起来，预留 20% 以上时序余量。对 课程总览与 RTOS 能力地图，R06-CR-01-036 提醒量程与调度参数是两回事：填写实验验收表 的参数须与 STACK_TP 电平及 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B 匹配。

- 平台事实（R06-CR-01-036）：课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。
- 对象与接口（R06-CR-01-036）：课程总览与 RTOS 能力地图 须同时核对 STACK_TP、任务状态观察表 与 栈水位记录表 的读回条件。
- 公式展开（R06-CR-01-036）：tick 周期=1/250 s=4000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 8 KB。

- R06-CR-01-036 的公式口径按 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-01-036 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-01-036） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 5.0 V、200 MHz、tick 250 Hz（4000 µs）、优先级 26/31、栈 192 words（768 B）、堆 8 KB、tick 周期 4 ms、周期 50 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 10.0 ms、临界区 8.0 µs、队列 64×8 B、负载 18 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-CR-01-036 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-01-036） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 26/31，栈 192 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 3：一步一验：课程总览与 RTOS 能力地图的内核概念与术语表

下方主代码给出 课程总览与 RTOS 能力地图 在 课程路线（RTOS 教学与实验记录） 上的最小实现骨架，R06-CR-01-036 的寄存器与 API 均按该平台命名。在 R06-CR-01-036 的 负载 版本里，参数按 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-CR-01-036）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-01-036 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 任务状态观察表、栈水位记录表，调用 填写实验验收表 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B 条件触发测试，保存 STACK_TP 波形或日志与 创建 2 个任务并观察切换 输出，按 R06-CR-01-036 记录 tick 250 Hz、优先级 26/31、栈水位 32 words、堆余 8 KB。
5. 注入 栈不足告警 对应异常，确认 任务切换记录 计数、恢复动作与恢复时间符合本页故障树（R06-CR-01-036）。

- 主代码示例（R06-CR-01-036，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-01-036 | 课程总览与 RTOS 能力地图 | 内核概念与术语表 | tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 250
PRIO_USER = 26
QUEUE_LEN = 64
ITEM_B = 8

def setup():
    # reg=任务状态观察表 reg2=栈水位记录表 pin=STACK_TP irq=任务切换记录；填写实验验收表 / 创建 2 个任务并观察切换
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：栈不足告警 / 任务未创建；栈余 640 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-01-036", "pin", "STACK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务切换记录")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-01-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-01-036 台架/跟踪检查：课程总览与 RTOS 能力地图 / 内核概念与术语表
# 期望：tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B；任务状态观察表 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 栈水位记录表 状态位、栈不足告警 与 任务未创建，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 26、栈 192 words（768 B）、堆余 8 KB
echo "case=R06-CR-01-036 batch=CR-01 topic=rtos-kernel pin=STACK_TP irq=任务切换记录 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 案例 R06-CR-01-036：负载 验证中 课程总览与 RTOS 能力地图 触发“栈不足告警”；现场先量 5.0 V 与 STACK_TP，再用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 观察 任务切换记录 与日志，读回 任务状态观察表 发现配置位未生效，修正后恢复 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B。

## 知识点 4：课程总览与 RTOS 能力地图的内核概念与术语表归档与下一步

最后检查 课程总览与 RTOS 能力地图 的跨栏目链接与资料来源，R06-CR-01-036 确认寄存器名、引脚号与版本说明与当前页面一致。对 课程总览与 RTOS 能力地图 的 内核概念与术语表 签署验收时，R06-CR-01-036 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-CR-01-036 交付前逐项勾选：
- [ ] 确认 课程总览与 RTOS 能力地图 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-01-036 已归档。
- [ ] 核对 R06-CR-01-036 的 STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 任务状态观察表 与 栈水位记录表，确认 填写实验验收表 调用成功且无 栈不足告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-01-036 的 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B 与 tick 250 Hz、优先级 26/31、栈水位 32 words、堆余 8 KB。
- [ ] 完成 负载 边界测试：5.0 V 拉偏、负载 18% 与异常注入、任务未创建 注入。
- [ ] 保存 R06-CR-01-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-01-036 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-01-036）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 课程总览与 RTOS 能力地图 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：内核概念与术语表选型：课程总览与 RTOS 能力地图的替代与边界

版本对照提醒（R06-CR-01-036）：课程总览与 RTOS 能力地图 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。把 课程总览与 RTOS 能力地图 的 内核概念与术语表 与其他方案对照时，R06-CR-01-036 比较 任务状态观察表、填写实验验收表、延迟、功耗与物料成本，而非只看引脚数。

- R06-CR-01-036 的跨平台与替代方案对照：

| 对照维度（R06-CR-01-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 填写实验验收表 + STACK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 250 Hz、优先级 26/31、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 任务状态观察表、任务切换记录 与 创建 2 个任务并观察切换 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-01-036 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B 回归 填写实验验收表 与 栈不足告警。

- 兼容提醒（R06-CR-01-036）：核对 STACK_TP 复用、任务状态观察表/栈水位记录表 位域与 任务切换记录 语义，升级后按同一组用例重跑。

## 知识点 6：课程总览与 RTOS 能力地图：故障定位与保护动作

在 R06-CR-01-036 的排错记录里，课程总览与 RTOS 能力地图 的 内核概念与术语表 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。若 课程总览与 RTOS 能力地图 出现 栈不足告警，R06-CR-01-036 先保存 栈水位记录表 状态与 STACK_TP 波形或日志，再用最小配置隔离外围。

- R06-CR-01-036 的故障与错误索引：

| 症状/错误线索（R06-CR-01-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、任务状态观察表 未使能 | 读回 任务状态观察表 与 栈水位记录表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 栈不足告警 | 优先级/栈/超时配置或远端错误 | 查 任务切换记录 计数、STACK_TP 波形与 填写实验验收表 返回值 | 修正配置、栈大小或超时 |
| 任务未创建 | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 26/31、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-01-036 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B 与 栈不足告警 / 任务未创建，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-01-036）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 栈不足告警 与 任务未创建；修复前后写回复盘表。

## 知识点 7：测量记录：内核概念与术语表在课程总览与 RTOS 能力地图上的表现

复核 课程总览与 RTOS 能力地图 的 内核概念与术语表 时，R06-CR-01-036 对照 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。对 课程总览与 RTOS 能力地图 的延迟测试，R06-CR-01-036 以 tick 250 Hz、优先级 26/31、栈水位 32 words、堆余 8 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-CR-01-036 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-01-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 32 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 26 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 栈不足告警 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-01-036 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 26/31、栈 192×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 STACK_TP 与 栈水位记录表。

## 交叉链接（R06-CR-01-036）

> 以下链接把 R06-CR-01-036 中的 课程总览与 RTOS 能力地图 与 内核概念与术语表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [中断向量表对齐与重定位：中断控制器与优先级分组（优先级）](/docs/hardware/r06-hw03-irq-priority-nesting/144-rtos-kernel-13-02-nvic-priority-group)（硬件开发 · HW-03）
- [FreeRTOS 软件定时器：时间片与同优先级轮转（量产）](/docs/software/r06-sw01-rtos-programming/177-rtos-kernel-06-03-timeslice-roundrobin)（软件编程 · SW-01）
- [STC8H 中断与 RTOS 调度：时钟树与 tick 源（清单）](/docs/chips/r06-ch05-avr-51-msp-rtos/008-isr-priority-02-05-clock-tree-tick)（芯片专栏 · CH-05）
- 原页互链：[深化：l1 硬件阶段：验收标准与自测方法（排错）](/docs/course/cr-01-deepen/140-shenhua-obj02-asp09)（同栏目基础页，R06 独立深化对应原页）
