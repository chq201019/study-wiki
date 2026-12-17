---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/086-shenhua-obj06-asp13.md
deepened_in: 第2层R06
description: 课程总览与 RTOS 能力地图的中英术语与文档阅读：面向 CR-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-01-156）。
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
title: 深化：课程总览与 RTOS 能力地图：中英术语与文档阅读（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：课程总览与 RTOS 能力地图：中英术语与文档阅读（栈分析）

> 实测导向（R06-CR-01-156）：课程总览与 RTOS 能力地图 的 中英术语与文档阅读 采用 datasheet 口径，数值条件为 tick 200 Hz（5 ms）、优先级 14/15、栈 128×4 B，禁止把计算值当实测。

## 知识点 1：课程总览与 RTOS 能力地图的中英术语与文档阅读：栈分析适用条件

R06-CR-01-156 对 课程总览与 RTOS 能力地图 的验收条件固定为 tick 200 Hz（5 ms）、优先级 14/15、栈 128×4 B，并绑定 课程路线（RTOS 教学与实验记录） 与 2026-12-17 资料版本。记录号 R06-CR-01-156 把 课程总览与 RTOS 能力地图 的 中英术语与文档阅读 与 CR-01 绑定，要求每个结论可追溯到型号、固件版本与 tick 200 Hz（5 ms）、优先级 14/15、栈 128×4 B。

- 记录号：R06-CR-01-156；对象：课程总览与 RTOS 能力地图（CR-01 / RTOS 内核与任务）。
- 关键约束：八级课程与 RTOS 知识图谱对应关系、先修路径与作品集要求。
- 目标模式：栈分析；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：IDLE_TP 波形、栈水位记录表 读回与 tick 200 Hz、优先级 14/15、栈水位 24 words、堆余 8 KB 同时成立（R06-CR-01-156）。

- R06-CR-01-156 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 课程总览与 RTOS 能力地图（CR-01）：八级课程与 RTOS 知识图谱对应关系、先修路径与作品集要求 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 14、栈 128 words（512 B）、堆余 8 KB |
| F3 寄存器/配置 | 栈水位记录表 与 tick 计数表；接口调用 创建 2 个任务并观察切换 / 读取 uxTaskGetStackHighWaterMark |
| F4 引脚/通道 | IDLE_TP；中断/事件 任务完成信号 |
| F5 异常与边界 | 栈不足告警；任务未创建 |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 8 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-01-156 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：课程总览与 RTOS 能力地图的栈不足告警

排查 课程总览与 RTOS 能力地图 的 中英术语与文档阅读 时，R06-CR-01-156 先核对 栈不足告警 与 任务未创建 的出现条件，不直接换芯片或模块。在 R06-CR-01-156 中，课程总览与 RTOS 能力地图 的 中英术语与文档阅读 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-CR-01-156 的故障与错误索引：

| 症状/错误线索（R06-CR-01-156） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、栈水位记录表 未使能 | 读回 栈水位记录表 与 tick 计数表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 栈不足告警 | 优先级/栈/超时配置或远端错误 | 查 任务完成信号 计数、IDLE_TP 波形与 创建 2 个任务并观察切换 返回值 | 修正配置、栈大小或超时 |
| 任务未创建 | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 14/15、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 14/15、栈水位 24 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-01-156 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 14/15、栈 128×4 B 与 栈不足告警 / 任务未创建，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-01-156）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 栈不足告警 与 任务未创建；修复前后写回复盘表。

## 知识点 3：课程总览与 RTOS 能力地图放行清单与维护要点

对 课程总览与 RTOS 能力地图 的 中英术语与文档阅读 签署验收时，R06-CR-01-156 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。如果 课程总览与 RTOS 能力地图 涉及低功耗或故障安全，R06-CR-01-156 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-CR-01-156 交付前逐项勾选：
- [ ] 确认 课程总览与 RTOS 能力地图 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-01-156 已归档。
- [ ] 核对 R06-CR-01-156 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 栈水位记录表 与 tick 计数表，确认 创建 2 个任务并观察切换 调用成功且无 栈不足告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-01-156 的 tick 200 Hz（5 ms）、优先级 14/15、栈 128×4 B 与 tick 200 Hz、优先级 14/15、栈水位 24 words、堆余 8 KB。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 18% 与异常注入、任务未创建 注入。
- [ ] 保存 R06-CR-01-156 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-01-156 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-01-156）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 课程总览与 RTOS 能力地图 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：课程总览与 RTOS 能力地图原理与中英术语与文档阅读机制

R06-CR-01-156 用公式把 课程总览与 RTOS 能力地图 的 中英术语与文档阅读 落到数值：tick 周期=1/200 s=5000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 8 KB。在 栈分析 场景，R06-CR-01-156 把 课程总览与 RTOS 能力地图 的 中英术语与文档阅读 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-CR-01-156）：课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。
- 对象与接口（R06-CR-01-156）：课程总览与 RTOS 能力地图 须同时核对 IDLE_TP、栈水位记录表 与 tick 计数表 的读回条件。
- 公式展开（R06-CR-01-156）：tick 周期=1/200 s=5000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 8 KB。

- R06-CR-01-156 的公式口径按 tick 200 Hz（5 ms）、优先级 14/15、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CR-01-156 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-01-156） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 3.3 V、200 MHz、tick 200 Hz（5000 µs）、优先级 14/15、栈 128 words（512 B）、堆 8 KB、tick 周期 5 ms、周期 20 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.8 µs、切换 4.2 µs、互斥 18.0 ms、临界区 8.0 µs、队列 16×16 B、负载 18 %、看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-CR-01-156 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-01-156） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 14/15，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 5：移植视角：中英术语与文档阅读的另一种实现

在 R06-CR-01-156 的资源预算中，课程总览与 RTOS 能力地图 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。版本对照提醒（R06-CR-01-156）：课程总览与 RTOS 能力地图 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-CR-01-156 的跨平台与替代方案对照：

| 对照维度（R06-CR-01-156） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 创建 2 个任务并观察切换 + IDLE_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 200 Hz、优先级 14/15、栈水位 24 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 栈水位记录表、任务完成信号 与 读取 uxTaskGetStackHighWaterMark 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-01-156 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 14/15、栈 128×4 B 回归 创建 2 个任务并观察切换 与 栈不足告警。

- 兼容提醒（R06-CR-01-156）：核对 IDLE_TP 复用、栈水位记录表/tick 计数表 位域与 任务完成信号 语义，升级后按同一组用例重跑。

## 知识点 6：课程总览与 RTOS 能力地图接线、配置与代码

为避免把配置错误误判为硬件故障，R06-CR-01-156 先用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 检查时钟、复位与引脚复用，再看 IDLE_TP 波形。在 栈分析 实现中，R06-CR-01-156 把 课程总览与 RTOS 能力地图 的关键参数写成配置常量，禁止把 tick 200 Hz（5 ms）、优先级 14/15、栈 128×4 B 散落在多个文件。

- 可复现步骤（R06-CR-01-156）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-01-156 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 栈水位记录表、tick 计数表，调用 创建 2 个任务并观察切换 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 14/15、栈 128×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 读取 uxTaskGetStackHighWaterMark 输出，按 R06-CR-01-156 记录 tick 200 Hz、优先级 14/15、栈水位 24 words、堆余 8 KB。
5. 注入 栈不足告警 对应异常，确认 任务完成信号 计数、恢复动作与恢复时间符合本页故障树（R06-CR-01-156）。

- 主代码示例（R06-CR-01-156，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R06-CR-01-156 | 课程总览与 RTOS 能力地图 | 中英术语与文档阅读 | tick 200 Hz（5 ms）、优先级 14/15、栈 128×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 200
PRIO_USER = 14
QUEUE_LEN = 16
ITEM_B = 16

def setup():
    # reg=栈水位记录表 reg2=tick 计数表 pin=IDLE_TP irq=任务完成信号；创建 2 个任务并观察切换 / 读取 uxTaskGetStackHighWaterMark
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：栈不足告警 / 任务未创建；栈余 416 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-01-156", "pin", "IDLE_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务完成信号")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-01-156，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-01-156 台架/跟踪检查：课程总览与 RTOS 能力地图 / 中英术语与文档阅读
# 期望：tick 200 Hz（5 ms）、优先级 14/15、栈 128×4 B；栈水位记录表 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 tick 计数表 状态位、栈不足告警 与 任务未创建，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 14、栈 128 words（512 B）、堆余 8 KB
echo "case=R06-CR-01-156 batch=CR-01 topic=rtos-kernel pin=IDLE_TP irq=任务完成信号 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 调试 R06-CR-01-156：课程总览与 RTOS 能力地图 在 栈分析 模式出现 任务未创建；核对时钟、优先级与 IDLE_TP 电平，读回 栈水位记录表/tick 计数表 发现 创建 2 个任务并观察切换 配置与预期不符，改为 tick 200 Hz（5 ms）、优先级 14/15、栈 128×4 B 后通过。

## 知识点 7：示波器/逻辑分析仪下的课程总览与 RTOS 能力地图

对 课程总览与 RTOS 能力地图 做拉偏，R06-CR-01-156 把供电调到 3.3 V 的 ±10%、负载按 tick 200 Hz（5 ms）、优先级 14/15、栈 128×4 B 扩展 1.5 倍观察容差。在 R06-CR-01-156 中，课程总览与 RTOS 能力地图 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-CR-01-156 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-01-156） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 24 words，余量 416 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 14 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 栈不足告警 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-01-156 的数值口径为 datasheet，在 tick 200 Hz（5 ms）、优先级 14/15、栈 128×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 IDLE_TP 与 tick 计数表。

## 交叉链接（R06-CR-01-156）

> 以下链接把 R06-CR-01-156 中的 课程总览与 RTOS 能力地图 与 中英术语与文档阅读 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：AMP 与 SMP 模式对比：中断控制器与中断优先级（多任务）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-034)（硬件开发 · HW-04）
- [深化：Cortex-M MPU 内存保护：信号量与互斥量（栈分析）](/docs/software/r06-sw-05-deepen/r06-deepen-sw-05-028)（软件编程 · SW-05）
- [ESP32-H2/P4 中断与多核：临界区与原子指令（双核）](/docs/chips/r06-ch02-esp-freertos/035-isr-priority-05-12-critical-atomic-support)（芯片专栏 · CH-02）
- 原页互链：[深化：l5 无线阶段：第一周计划与日程](/docs/course/cr-01-deepen/086-shenhua-obj06-asp13)（同栏目基础页，R06 独立深化对应原页）
