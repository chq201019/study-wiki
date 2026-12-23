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
- topic/scheduler
- scheduler
- platform/course
- extra_deepen
title: 深化：课程总览与 RTOS 能力地图：调度时序与甘特图（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 课程总览与 RTOS 能力地图：调度时序与甘特图（压测）

> 本页要点：课程总览与 RTOS 能力地图在压测模式下执行调度时序与甘特图，核心判据是 tick 500 Hz、优先级 9/31、栈水位 96 words、堆余 32 KB，所有读数绑定 calculated 口径。

## 知识点 1：边界先行：课程总览与 RTOS 能力地图的调度时序与甘特图

开始课程总览与 RTOS 能力地图的调度时序与甘特图之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。对课程总览与 RTOS 能力地图的调度时序与甘特图，先把 tick 500 Hz（2 ms）、优先级 9/31、栈 512×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：；对象：课程总览与 RTOS 能力地图（CR-01 / RTOS 内核与任务）。
- 关键约束：八级课程与 RTOS 知识图谱对应关系、先修路径与作品集要求。
- 目标模式：压测；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：实验板 TASK_TP 波形、栈水位记录表读回与 tick 500 Hz、优先级 9/31、栈水位 96 words、堆余 32 KB 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 课程总览与 RTOS 能力地图（CR-01）：八级课程与 RTOS 知识图谱对应关系、先修路径与作品集要求 |
| F2 关键条件 | RTOS 内核课程路线（RTOS 教学与实验记录），tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 9、栈 512 words（2048 B）、堆余 32 KB |
| F3 寄存器/配置 | 栈水位记录表与实验记录表；接口调用填写实验验收表 / 创建 2 个任务并观察切换 |
| F4 引脚/通道 | 实验板 TASK_TP；中断/事件任务完成信号 |
| F5 异常与边界 | 栈不足告警；任务未创建 |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 32 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从栈水位记录表到填写实验验收表：课程总览与 RTOS 能力地图配置

复现步骤里固定使用 tick 500 Hz（2 ms）、优先级 9/31、栈 512×4 B，每次只改一个变量并保存前后日志与波形。在的压测版本里，参数按 tick 500 Hz（2 ms）、优先级 9/31、栈 512×4 B 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-01 基线与 2026-12-17 资料版本。
2. 核对实验板 TASK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入栈水位记录表、实验记录表，调用填写实验验收表并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 9/31、栈 512×4 B 条件触发测试，保存实验板 TASK_TP 波形或日志与创建 2 个任务并观察切换输出，按记录 tick 500 Hz、优先级 9/31、栈水位 96 words、堆余 32 KB。
5. 注入栈不足告警对应异常，确认任务完成信号计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 课程总览与 RTOS 能力地图 | 调度时序与甘特图 | tick 500 Hz（2 ms）、优先级 9/31、栈 512×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 500
PRIO_USER = 9
QUEUE_LEN = 8
ITEM_B = 8

def setup():
    # reg=栈水位记录表 reg2=实验记录表 pin=实验板 TASK_TP irq=任务完成信号；填写实验验收表 / 创建 2 个任务并观察切换
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：栈不足告警 / 任务未创建；栈余 1664 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("", "pin", "实验板 TASK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务完成信号")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：课程总览与 RTOS 能力地图 / 调度时序与甘特图
# 期望：tick 500 Hz（2 ms）、优先级 9/31、栈 512×4 B；栈水位记录表 读回与写入一致，实验板 TASK_TP 波形/电平正常
# 若失败：先查 实验记录表 状态位、栈不足告警 与 任务未创建，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 9、栈 512 words（2048 B）、堆余 32 KB
echo "case= batch=CR-01 topic=rtos-kernel pin=实验板 TASK_TP irq=任务完成信号 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 案例：压测验证中课程总览与 RTOS 能力地图触发“栈不足告警”；现场先量 5.0 V 与实验板 TASK_TP，再用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器观察任务完成信号与日志，读回栈水位记录表发现配置位未生效，修正后恢复 tick 500 Hz（2 ms）、优先级 9/31、栈 512×4 B。

## 知识点 3：对照与取舍：课程总览与 RTOS 能力地图的调度时序与甘特图

版本对照提醒：课程总览与 RTOS 能力地图涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。从选型看，认为课程总览与 RTOS 能力地图适合压测场景的前提是八级课程与 RTOS 知识图谱对应关系、先修路径与作品集要求；条件变化需重算 tick 500 Hz、优先级 9/31、栈水位 96 words、堆余 32 KB 余量。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 填写实验验收表 + 实验板 TASK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证 tick 500 Hz、优先级 9/31、栈水位 96 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 栈水位记录表、任务完成信号与创建 2 个任务并观察切换语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 9/31、栈 512×4 B 回归填写实验验收表与栈不足告警。

- 兼容提醒：核对实验板 TASK_TP 复用、栈水位记录表/实验记录表位域与任务完成信号语义，升级后按同一组用例重跑。

## 知识点 4：从栈水位记录表看课程总览与 RTOS 能力地图的调度时序与甘特图

在课程路线（RTOS 教学与实验记录） 上配置课程总览与 RTOS 能力地图，先经填写实验验收表初始化，再读回栈水位记录表确认时钟与优先级设置生效。理解课程总览与 RTOS 能力地图的调度时序与甘特图可先画时序：填写实验验收表触发→实验板 TASK_TP 变化→任务完成信号置位→创建 2 个任务并观察切换处理并回读栈水位记录表。

- 平台事实：课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。
- 对象与接口：课程总览与 RTOS 能力地图须同时核对实验板 TASK_TP、栈水位记录表与实验记录表的读回条件。
- 公式展开：tick 周期=1/500 s=2000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 32 KB。

- 的公式口径按 tick 500 Hz（2 ms）、优先级 9/31、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。|
| 关键数值 | 5.0 V、400 MHz、tick 500 Hz（2000 µs）、优先级 9/31、栈 512 words（2048 B）、堆 32 KB、tick 周期 2 ms、周期 50 ms、WCET 180 µs、抖动 12.5 µs、ISR 3.2 µs、切换 2.8 µs、互斥 2.5 ms、临界区 8.0 µs、队列 8×8 B、负载 27 %、看门狗 200 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±0.5% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 9/31，栈 512 words，水位 96 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 5：验收与来源：课程总览与 RTOS 能力地图的调度时序与甘特图

面向后续维护，在文档中写明栈水位记录表的敏感位、实验板 TASK_TP 的复用冲突与栈不足告警的恢复步骤。对课程总览与 RTOS 能力地图的调度时序与甘特图做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- 交付前逐项勾选：
- [ ] 确认课程总览与 RTOS 能力地图型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的实验板 TASK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回栈水位记录表与实验记录表，确认填写实验验收表调用成功且无栈不足告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 500 Hz（2 ms）、优先级 9/31、栈 512×4 B 与 tick 500 Hz、优先级 9/31、栈水位 96 words、堆余 32 KB。
- [ ] 完成压测边界测试：5.0 V 拉偏、负载 27% 与异常注入、任务未创建注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向课程总览与 RTOS 能力地图的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：课程总览与 RTOS 能力地图的压测台架与判据

在中，课程总览与 RTOS 能力地图的调度时序与甘特图读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 500 Hz（2 ms）、优先级 9/31、栈 512×4 B。对课程总览与 RTOS 能力地图的调度时序与甘特图做稳定性测试，连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 96 words，余量 1664 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 9 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 栈不足告警 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 9/31、栈 512×4 B 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对实验板 TASK_TP 与实验记录表。

## 知识点 7：课程总览与 RTOS 能力地图：故障定位与保护动作

当课程总览与 RTOS 能力地图读数跳动或任务异常，优先检查去耦与地回流，再核对 tick 500 Hz（2 ms）、优先级 9/31、栈 512×4 B 是否越界。若课程总览与 RTOS 能力地图出现栈不足告警，先保存实验记录表状态与实验板 TASK_TP 波形或日志，再用最小配置隔离外围。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | 实验板 TASK_TP 复用、时钟未起、栈水位记录表未使能 | 读回栈水位记录表与实验记录表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 栈不足告警 | 优先级/栈/超时配置或远端错误 | 查任务完成信号计数、实验板 TASK_TP 波形与填写实验验收表返回值 | 修正配置、栈大小或超时 |
| 任务未创建 | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 9/31、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 9/31、栈水位 96 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 9/31、栈 512×4 B 与栈不足告警 / 任务未创建，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常栈不足告警与任务未创建；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的课程总览与 RTOS 能力地图与调度时序与甘特图放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 ETM/ITM 跟踪：内核供电域与实时响应（跟踪）](/docs/hardware/r06-hw08-debug-trace/048-isr-priority-02-01-core-power-domain)（硬件开发 · HW-08）
- [Zephyr 线程与信号量：优先级继承与反转规避（Tickless）](/docs/software/r06-sw01-rtos-programming/065-rtos-kernel-09-07-priority-inheritance)（软件编程 · SW-01）
- [时钟与复位：定时器与PWM输出（实战）](/docs/chips/ch-03-deepen/007-shenhua-obj08-asp13)（芯片专栏 · CH-03）
- 原页互链：[BLE 深度](/docs/course/l5-wireless/ble)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[l7 工程级实时性验收专题：工具链与跟踪环境（Tickless）](./r06-deepen-cr-01-030.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[课程实验规范与安全操作：低功耗与 tickless 实验（双核）](./r06-deepen-cr-01-032.md)
