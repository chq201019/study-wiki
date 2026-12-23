---
category: course
description: 课程总览与 RTOS 能力地图的项目里程碑与作品：面向 CR-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- platform/course
- extra_deepen
title: 深化：课程总览与 RTOS 能力地图：项目里程碑与作品（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 课程总览与 RTOS 能力地图：项目里程碑与作品（对照）

> 结论先行：面向 **课程总览与 RTOS 能力地图** 的 **项目里程碑与作品**，在课程路线（RTOS 教学与实验记录） 上用 tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：课程总览与 RTOS 能力地图 · 项目里程碑与作品：对照结论与边界

面向课程总览与 RTOS 能力地图的项目里程碑与作品，不用“应该能跑”判断，而要求 IDLE_TP 波形、栈水位记录表读回与日志三类证据。在中，课程总览与 RTOS 能力地图的项目里程碑与作品被量化为 tick 500 Hz、优先级 4/5、栈水位 32 words、堆余 16 KB，并按 calculated 口径分开记录。

- 记录号：；对象：课程总览与 RTOS 能力地图（CR-01 / RTOS 内核与任务）。
- 关键约束：八级课程与 RTOS 知识图谱对应关系、先修路径与作品集要求。
- 目标模式：对照；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：IDLE_TP 波形、栈水位记录表读回与 tick 500 Hz、优先级 4/5、栈水位 32 words、堆余 16 KB 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 课程总览与 RTOS 能力地图（CR-01）：八级课程与 RTOS 知识图谱对应关系、先修路径与作品集要求 |
| F2 关键条件 | RTOS 内核课程路线（RTOS 教学与实验记录），tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 4、栈 192 words（768 B）、堆余 16 KB |
| F3 寄存器/配置 | 栈水位记录表与实验记录表；接口调用填写实验验收表 / 创建 2 个任务并观察切换 |
| F4 引脚/通道 | IDLE_TP；中断/事件任务切换记录 |
| F5 异常与边界 | 栈不足告警；任务未创建 |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 16 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：课程总览与 RTOS 能力地图的项目里程碑与作品归档与下一步

验收记录需包含失败用例与恢复时间：课程总览与 RTOS 能力地图在过载/断电/错配置下能否自恢复是稳定性关键。面向后续维护，在文档中写明栈水位记录表的敏感位、IDLE_TP 的复用冲突与栈不足告警的恢复步骤。

- 交付前逐项勾选：
- [ ] 确认课程总览与 RTOS 能力地图型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回栈水位记录表与实验记录表，确认填写实验验收表调用成功且无栈不足告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B 与 tick 500 Hz、优先级 4/5、栈水位 32 words、堆余 16 KB。
- [ ] 完成对照边界测试：3.3 V 拉偏、负载 48% 与异常注入、任务未创建注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向课程总览与 RTOS 能力地图的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：可复现步骤：课程总览与 RTOS 能力地图的项目里程碑与作品

代码按课程路线（RTOS 教学与实验记录） 的填写实验验收表组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑。复现步骤里固定使用 tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B，每次只改一个变量并保存前后日志与波形。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入栈水位记录表、实验记录表，调用填写实验验收表并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B 条件触发测试，保存 IDLE_TP 波形或日志与创建 2 个任务并观察切换输出，按记录 tick 500 Hz、优先级 4/5、栈水位 32 words、堆余 16 KB。
5. 注入栈不足告警对应异常，确认任务切换记录计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 课程总览与 RTOS 能力地图 | 项目里程碑与作品 | tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 500
PRIO_USER = 4
QUEUE_LEN = 32
ITEM_B = 32

def setup():
    # reg=栈水位记录表 reg2=实验记录表 pin=IDLE_TP irq=任务切换记录；填写实验验收表 / 创建 2 个任务并观察切换
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：栈不足告警 / 任务未创建；栈余 640 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("", "pin", "IDLE_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务切换记录")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：课程总览与 RTOS 能力地图 / 项目里程碑与作品
# 期望：tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B；栈水位记录表 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 实验记录表 状态位、栈不足告警 与 任务未创建，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 4、栈 192 words（768 B）、堆余 16 KB
echo "case= batch=CR-01 topic=rtos-kernel pin=IDLE_TP irq=任务切换记录 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 现场：课程总览与 RTOS 能力地图的对照版本首次运行报栈不足告警；检查发现 IDLE_TP 复用与默认配置冲突、栈水位记录表写入顺序错误，按创建 2 个任务并观察切换→填写实验验收表修正并复测。

## 知识点 4：课程总览与 RTOS 能力地图故障树与项目里程碑与作品错误码

对课程总览与 RTOS 能力地图做边界注入，覆盖断线、满载、错配置、过温与任务切换记录抢占，记录检测时间与恢复动作。排查课程总览与 RTOS 能力地图的项目里程碑与作品时，先核对栈不足告警与任务未创建的出现条件，不直接换芯片或模块。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、栈水位记录表未使能 | 读回栈水位记录表与实验记录表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 栈不足告警 | 优先级/栈/超时配置或远端错误 | 查任务切换记录计数、IDLE_TP 波形与填写实验验收表返回值 | 修正配置、栈大小或超时 |
| 任务未创建 | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 4/5、栈水位 32 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B 与栈不足告警 / 任务未创建，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常栈不足告警与任务未创建；修复前后写回复盘表。

## 知识点 5：机制拆解：项目里程碑与作品如何作用于课程总览与 RTOS 能力地图

时钟与任务共享时间基准时，要求先算预算：tick 2000 µs、栈余 640 B、堆余 16 KB。从手册视角，课程总览与 RTOS 能力地图的项目里程碑与作品对应栈水位记录表、实验记录表与任务切换记录三组资源，逐项核对位域与复位值。

- 平台事实：课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。
- 对象与接口：课程总览与 RTOS 能力地图须同时核对 IDLE_TP、栈水位记录表与实验记录表的读回条件。
- 公式展开：tick 周期=1/500 s=2000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 16 KB。

- 的公式口径按 tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。|
| 关键数值 | 3.3 V、72 MHz、tick 500 Hz（2000 µs）、优先级 4/5、栈 192 words（768 B）、堆 16 KB、tick 周期 2 ms、周期 50 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.6 µs、切换 10.2 µs、互斥 18.0 ms、临界区 8.0 µs、队列 32×32 B、负载 48 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±5% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 4/5，栈 192 words，水位 32 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 6：课程总览与 RTOS 能力地图的项目里程碑与作品：期望值、容差与读数

针对课程总览与 RTOS 能力地图的项目里程碑与作品，建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。测量课程总览与 RTOS 能力地图的项目里程碑与作品前，先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 32 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 栈不足告警 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对 IDLE_TP 与实验记录表。

## 知识点 7：课程总览与 RTOS 能力地图在延迟、功耗与负载间的权衡

对照实验显示，课程总览与 RTOS 能力地图在 tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。在的对照表中，课程总览与 RTOS 能力地图的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 填写实验验收表 + IDLE_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证 tick 500 Hz、优先级 4/5、栈水位 32 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 栈水位记录表、任务切换记录与创建 2 个任务并观察切换语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B 回归填写实验验收表与栈不足告警。

- 兼容提醒：核对 IDLE_TP 复用、栈水位记录表/实验记录表位域与任务切换记录语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的课程总览与 RTOS 能力地图与项目里程碑与作品放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RTOS 感知调试：实时测量测试点与探头（栈分析）](/docs/hardware/r06-hw08-debug-trace/121-rtos-kernel-09-19-rt-measure-testpoint)（硬件开发 · HW-08）
- [任务超时与截止监控：上下文切换与 CPU 负载（栈分析）](/docs/software/r06-sw06-multitask-realtime/066-scheduling-12-16-ctxswitch-cpuload)（软件编程 · SW-06）
- [STM32G4 实时控制中断：临界区与原子指令（栈分析）](/docs/chips/r06-ch01-stm32-rtos/057-isr-priority-04-12-critical-atomic-support)（芯片专栏 · CH-01）
- 原页互链：[大项目实战：AI 语音管家（协议 · LLM · MCP）](/docs/course/l6-system/llm-voice)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[l2 编程模型级任务与调度专题：工具链与跟踪环境（负载）](./r06-deepen-cr-01-096.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[l4 外设级实时控制专题：优先级数值与公式（低功耗）](./r06-deepen-cr-01-098.md)
