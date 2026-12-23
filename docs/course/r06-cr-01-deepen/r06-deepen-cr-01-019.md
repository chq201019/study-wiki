---
category: course
description: 课程总览与 RTOS 能力地图的调度时序与甘特图：面向 CR-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- course
- cr-01
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/stack
- stack
- topic/scheduler
- scheduler
- platform/course
- extra_deepen
title: 深化：课程总览与 RTOS 能力地图：调度时序与甘特图（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 课程总览与 RTOS 能力地图：调度时序与甘特图（栈分析）

> 实测导向：课程总览与 RTOS 能力地图的调度时序与甘特图采用 calculated 口径，数值条件为 tick 1000 Hz（1 ms）、优先级 28/31、栈 512×4 B，禁止把计算值当实测。

## 知识点 1：课程总览与 RTOS 能力地图的调度时序与甘特图：栈分析适用条件

在中，课程总览与 RTOS 能力地图的调度时序与甘特图被量化为 tick 1000 Hz、优先级 28/31、栈水位 48 words、堆余 8 KB，并按 calculated 口径分开记录。提醒课程总览与 RTOS 能力地图的调度时序与甘特图先确认 tick 计数表状态字与 STACK_TP 复用，再谈创建 2 个任务并观察切换的任务级参数。

- 记录号：；对象：课程总览与 RTOS 能力地图（CR-01 / RTOS 内核与任务）。
- 关键约束：八级课程与 RTOS 知识图谱对应关系、先修路径与作品集要求。
- 目标模式：栈分析；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：STACK_TP 波形、任务状态观察表读回与 tick 1000 Hz、优先级 28/31、栈水位 48 words、堆余 8 KB 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 课程总览与 RTOS 能力地图（CR-01）：八级课程与 RTOS 知识图谱对应关系、先修路径与作品集要求 |
| F2 关键条件 | RTOS 内核课程路线（RTOS 教学与实验记录），tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 28、栈 512 words（2048 B）、堆余 8 KB |
| F3 寄存器/配置 | 任务状态观察表与 tick 计数表；接口调用创建 2 个任务并观察切换 / 填写实验验收表 |
| F4 引脚/通道 | STACK_TP；中断/事件实验 tick 中断 |
| F5 异常与边界 | 任务未创建；tick 未启动 |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 8 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：课程总览与 RTOS 能力地图的调度时序与甘特图归档与下一步

在的交付清单中，课程总览与 RTOS 能力地图的调度时序与甘特图需注明测试温度、供电电压与固件/SDK 精确版本号。在的 sign-off 清单里，任何未解释的 tick 未启动日志、未关闭的警告或临时跳线都不得进入下一阶段。

- 交付前逐项勾选：
- [ ] 确认课程总览与 RTOS 能力地图型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的 STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回任务状态观察表与 tick 计数表，确认创建 2 个任务并观察切换调用成功且无任务未创建。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 1000 Hz（1 ms）、优先级 28/31、栈 512×4 B 与 tick 1000 Hz、优先级 28/31、栈水位 48 words、堆余 8 KB。
- [ ] 完成栈分析边界测试：3.3 V 拉偏、负载 48% 与异常注入、tick 未启动注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向课程总览与 RTOS 能力地图的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：代码路径：课程总览与 RTOS 能力地图的调度时序与甘特图

复现课程总览与 RTOS 能力地图的调度时序与甘特图时，先在本机或最小板验证状态机，再切换外部负载与真实周期。在中，创建 2 个任务并观察切换调用后必须检查返回值；失败按任务未创建分支记录 tick 计数表与 STACK_TP 状态。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入任务状态观察表、tick 计数表，调用创建 2 个任务并观察切换并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 28/31、栈 512×4 B 条件触发测试，保存 STACK_TP 波形或日志与填写实验验收表输出，按记录 tick 1000 Hz、优先级 28/31、栈水位 48 words、堆余 8 KB。
5. 注入任务未创建对应异常，确认实验 tick 中断计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 课程总览与 RTOS 能力地图 | 调度时序与甘特图 | tick 1000 Hz（1 ms）、优先级 28/31、栈 512×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 1000
PRIO_USER = 28
QUEUE_LEN = 32
ITEM_B = 8

def setup():
    # reg=任务状态观察表 reg2=tick 计数表 pin=STACK_TP irq=实验 tick 中断；创建 2 个任务并观察切换 / 填写实验验收表
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：任务未创建 / tick 未启动；栈余 1856 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("", "pin", "STACK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：课程总览与 RTOS 能力地图 / 调度时序与甘特图
# 期望：tick 1000 Hz（1 ms）、优先级 28/31、栈 512×4 B；任务状态观察表 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 tick 计数表 状态位、任务未创建 与 tick 未启动，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 28、栈 512 words（2048 B）、堆余 8 KB
echo "case= batch=CR-01 topic=rtos-kernel pin=STACK_TP irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 复盘：课程总览与 RTOS 能力地图在 tick 1000 Hz（1 ms）、优先级 28/31、栈 512×4 B 下偶发失败，错误任务未创建；日志对齐定位到 tick 计数表状态位未清，清理后重试 1 s 恢复。

## 知识点 4：课程总览与 RTOS 能力地图的调度时序与甘特图边界与恢复

在中，课程总览与 RTOS 能力地图的任务未创建往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。在中，课程总览与 RTOS 能力地图的调度时序与甘特图若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、任务状态观察表未使能 | 读回任务状态观察表与 tick 计数表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 任务未创建 | 优先级/栈/超时配置或远端错误 | 查实验 tick 中断计数、STACK_TP 波形与创建 2 个任务并观察切换返回值 | 修正配置、栈大小或超时 |
| tick 未启动 | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 28/31、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 28/31、栈水位 48 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 28/31、栈 512×4 B 与任务未创建 / tick 未启动，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常任务未创建与 tick 未启动；修复前后写回复盘表。

## 知识点 5：课程总览与 RTOS 能力地图与相邻方案对照

在中比较课程总览与 RTOS 能力地图的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在的对照表中，课程总览与 RTOS 能力地图的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 创建 2 个任务并观察切换 + STACK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证 tick 1000 Hz、优先级 28/31、栈水位 48 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 任务状态观察表、实验 tick 中断与填写实验验收表语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 28/31、栈 512×4 B 回归创建 2 个任务并观察切换与任务未创建。

- 兼容提醒：核对 STACK_TP 复用、任务状态观察表/tick 计数表位域与实验 tick 中断语义，升级后按同一组用例重跑。

## 知识点 6：课程总览与 RTOS 能力地图的调度时序与甘特图：期望值、容差与读数

检查课程总览与 RTOS 能力地图的调度时序与甘特图时，用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在的台架记录中，课程总览与 RTOS 能力地图的调度时序与甘特图用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 48 words，余量 1856 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 28 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 任务未创建 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 28/31、栈 512×4 B 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对 STACK_TP 与 tick 计数表。

## 知识点 7：机制拆解：调度时序与甘特图如何作用于课程总览与 RTOS 能力地图

 给出的课程总览与 RTOS 能力地图关键条件是 tick 1000 Hz（1 ms）、优先级 28/31、栈 512×4 B，公式口径见本页 F6 行与下方基线表。状态机视角：课程总览与 RTOS 能力地图的调度时序与甘特图要覆盖创建、就绪、阻塞、恢复四类事件，任务未创建只是可观测表象之一。

- 平台事实：课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。
- 对象与接口：课程总览与 RTOS 能力地图须同时核对 STACK_TP、任务状态观察表与 tick 计数表的读回条件。
- 公式展开：tick 周期=1/1000 s=1000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 8 KB。

- 的公式口径按 tick 1000 Hz（1 ms）、优先级 28/31、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。|
| 关键数值 | 3.3 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 28/31、栈 512 words（2048 B）、堆 8 KB、tick 周期 1 ms、周期 2 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.6 µs、切换 5.6 µs、互斥 18.0 ms、临界区 3.5 µs、队列 32×8 B、负载 48 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 28/31，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 交叉链接

> 以下链接把中的课程总览与 RTOS 能力地图与调度时序与甘特图放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32F303RCT6 NVIC 与 FreeRTOS 移植：内核供电域与实时响应（Tickless）](/docs/hardware/r06-hw01-rtos-board-intro/038-rtos-kernel-12-01-core-power-domain)（硬件开发 · HW-01）
- [静态分配与堆分配：事件组与任务通知（看门狗）](/docs/software/r06-sw05-memory-stack/096-rtos-kernel-01-08-event-notify)（软件编程 · SW-05）
- [STM32L4 低功耗 Tickless：跨系列移植差异](/docs/chips/r06-ch01-stm32-rtos/065-rtos-03-18-cross-series-port-diff)（芯片专栏 · CH-01）
- 原页互链：[焊接与返修](/docs/course/l1-hardware/05-soldering)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[l5 无线级并发协议栈专题：内核概念与术语表（看门狗）](./r06-deepen-cr-01-018.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[l4 外设级实时控制专题：工具链与跟踪环境（多任务）](./r06-deepen-cr-01-020.md)
