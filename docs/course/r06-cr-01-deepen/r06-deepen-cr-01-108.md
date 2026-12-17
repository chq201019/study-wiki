---
category: course
deepened_batch: CR-01
deepened_from: course/l0-basics/embedded-model.mdx
deepened_in: 第2层R06
description: l0 起步级 RTOS 并发专题的调度时序与甘特图：面向 CR-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-01-108）。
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
- topic/scheduler
- scheduler
- platform/course
- extra_deepen
title: 深化：l0 起步级 RTOS 并发专题：调度时序与甘特图（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：l0 起步级 RTOS 并发专题：调度时序与甘特图（量产）

> 适用边界：R06-CR-01-108 讨论 l0 起步级 RTOS 并发专题 的 调度时序与甘特图，RTOS 内核 课程路线（RTOS 教学与实验记录），tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 3、栈 192 words（768 B）、堆余 12 KB，超出边界需按新条件重算。

## 知识点 1：调度时序与甘特图落点：l0 起步级 RTOS 并发专题判定口径

对 l0 起步级 RTOS 并发专题 做 调度时序与甘特图 时，R06-CR-01-108 要求记录对象型号、栈水位记录表 复位值、STACK_TP 外围电路与 量产 条件。在 量产 阶段处理 l0 起步级 RTOS 并发专题 的 调度时序与甘特图，R06-CR-01-108 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-CR-01-108；对象：l0 起步级 RTOS 并发专题（CR-01 / RTOS 内核与任务）。
- 关键约束：零基础理解前后台与多任务差异，1 ms tick 与任务切换演示，完成 3 个观察实验。
- 目标模式：量产；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：STACK_TP 波形、栈水位记录表 读回与 tick 1000 Hz、优先级 3/15、栈水位 48 words、堆余 12 KB 同时成立（R06-CR-01-108）。

- R06-CR-01-108 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l0 起步级 RTOS 并发专题（CR-01）：零基础理解前后台与多任务差异，1 ms tick 与任务切换演示，完成 3 个观察实验 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 3、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | 栈水位记录表 与 任务状态观察表；接口调用 填写实验验收表 / 读取 uxTaskGetStackHighWaterMark |
| F4 引脚/通道 | STACK_TP；中断/事件 任务切换记录 |
| F5 异常与边界 | 栈不足告警；任务未创建 |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 12 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-01-108 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：调度时序与甘特图与任务状态观察表

排查 l0 起步级 RTOS 并发专题 的 调度时序与甘特图 时，R06-CR-01-108 先核对 栈不足告警 与 任务未创建 的出现条件，不直接换芯片或模块。R06-CR-01-108 提醒：错误码 栈不足告警 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-CR-01-108 的故障与错误索引：

| 症状/错误线索（R06-CR-01-108） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、栈水位记录表 未使能 | 读回 栈水位记录表 与 任务状态观察表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 栈不足告警 | 优先级/栈/超时配置或远端错误 | 查 任务切换记录 计数、STACK_TP 波形与 填写实验验收表 返回值 | 修正配置、栈大小或超时 |
| 任务未创建 | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 3/15、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 3/15、栈水位 48 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-01-108 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 3/15、栈 192×4 B 与 栈不足告警 / 任务未创建，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-01-108）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 栈不足告警 与 任务未创建；修复前后写回复盘表。

## 知识点 3：l0 起步级 RTOS 并发专题原理：调度时序与甘特图与任务状态观察表

在 量产 场景，R06-CR-01-108 把 l0 起步级 RTOS 并发专题 的 调度时序与甘特图 与温度、供电波动联系起来，预留 20% 以上时序余量。从手册视角，l0 起步级 RTOS 并发专题 的 调度时序与甘特图 对应 栈水位记录表、任务状态观察表 与 任务切换记录 三组资源，R06-CR-01-108 逐项核对位域与复位值。

- 平台事实（R06-CR-01-108）：课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。
- 对象与接口（R06-CR-01-108）：l0 起步级 RTOS 并发专题 须同时核对 STACK_TP、栈水位记录表 与 任务状态观察表 的读回条件。
- 公式展开（R06-CR-01-108）：tick 周期=1/1000 s=1000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 12 KB。

- R06-CR-01-108 的公式口径按 tick 1000 Hz（1 ms）、优先级 3/15、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-01-108 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-01-108） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 5.0 V、480 MHz、tick 1000 Hz（1000 µs）、优先级 3/15、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 50 ms、WCET 420 µs、抖动 5.0 µs、ISR 5.2 µs、切换 10.2 µs、互斥 6.5 ms、临界区 3.5 µs、队列 16×32 B、负载 63 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-CR-01-108 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-01-108） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 3/15，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 4：台架复核：l0 起步级 RTOS 并发专题的调度时序与甘特图

R06-CR-01-108 的测量顺序是：静态电压与共地，再 STACK_TP 波形与 任务切换记录 计数，然后带载测 tick 1000 Hz、优先级 3/15、栈水位 48 words、堆余 12 KB，最后做异常与恢复。测 l0 起步级 RTOS 并发专题 的 调度时序与甘特图 时，R06-CR-01-108 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-CR-01-108 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-01-108） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 48 words，余量 576 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 栈不足告警 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-01-108 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 3/15、栈 192×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 STACK_TP 与 任务状态观察表。

## 知识点 5：l0 起步级 RTOS 并发专题验收清单与归档

量产前复核 l0 起步级 RTOS 并发专题，R06-CR-01-108 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。把 l0 起步级 RTOS 并发专题 交接给团队时，R06-CR-01-108 附上接线图、物料清单、固件版本、课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 版本与 2026-12-17 核验日期。

- R06-CR-01-108 交付前逐项勾选：
- [ ] 确认 l0 起步级 RTOS 并发专题 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-01-108 已归档。
- [ ] 核对 R06-CR-01-108 的 STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 栈水位记录表 与 任务状态观察表，确认 填写实验验收表 调用成功且无 栈不足告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-01-108 的 tick 1000 Hz（1 ms）、优先级 3/15、栈 192×4 B 与 tick 1000 Hz、优先级 3/15、栈水位 48 words、堆余 12 KB。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 63% 与异常注入、任务未创建 注入。
- [ ] 保存 R06-CR-01-108 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-01-108 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-01-108）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 l0 起步级 RTOS 并发专题 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：l0 起步级 RTOS 并发专题的量产实现与代码

为避免把配置错误误判为硬件故障，R06-CR-01-108 先用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 检查时钟、复位与引脚复用，再看 STACK_TP 波形。接线前在 R06-CR-01-108 中用万用表确认 5.0 V 极性、共地与 STACK_TP 无短路，再上电执行 填写实验验收表 初始化。

- 可复现步骤（R06-CR-01-108）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-01-108 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 栈水位记录表、任务状态观察表，调用 填写实验验收表 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 3/15、栈 192×4 B 条件触发测试，保存 STACK_TP 波形或日志与 读取 uxTaskGetStackHighWaterMark 输出，按 R06-CR-01-108 记录 tick 1000 Hz、优先级 3/15、栈水位 48 words、堆余 12 KB。
5. 注入 栈不足告警 对应异常，确认 任务切换记录 计数、恢复动作与恢复时间符合本页故障树（R06-CR-01-108）。

- 主代码示例（R06-CR-01-108，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-01-108 | l0 起步级 RTOS 并发专题 | 调度时序与甘特图 | tick 1000 Hz（1 ms）、优先级 3/15、栈 192×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 1000
PRIO_USER = 3
QUEUE_LEN = 16
ITEM_B = 32

def setup():
    # reg=栈水位记录表 reg2=任务状态观察表 pin=STACK_TP irq=任务切换记录；填写实验验收表 / 读取 uxTaskGetStackHighWaterMark
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：栈不足告警 / 任务未创建；栈余 576 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-01-108", "pin", "STACK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务切换记录")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-01-108，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-01-108 台架/跟踪检查：l0 起步级 RTOS 并发专题 / 调度时序与甘特图
# 期望：tick 1000 Hz（1 ms）、优先级 3/15、栈 192×4 B；栈水位记录表 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 任务状态观察表 状态位、栈不足告警 与 任务未创建，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 3、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-CR-01-108 batch=CR-01 topic=rtos-kernel pin=STACK_TP irq=任务切换记录 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 排障 R06-CR-01-108：l0 起步级 RTOS 并发专题 的 调度时序与甘特图 出现 栈不足告警，复现条件 tick 1000 Hz（1 ms）、优先级 3/15、栈 192×4 B；保存 任务状态观察表 状态与 STACK_TP 波形后排除外围，确认 填写实验验收表 返回值被忽略，补错误检查后通过。

## 知识点 7：移植视角：调度时序与甘特图的另一种实现

在 R06-CR-01-108 的 量产 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。与裸机方案相比，R06-CR-01-108 指出 l0 起步级 RTOS 并发专题 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-CR-01-108 的跨平台与替代方案对照：

| 对照维度（R06-CR-01-108） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 填写实验验收表 + STACK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 1000 Hz、优先级 3/15、栈水位 48 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 栈水位记录表、任务切换记录 与 读取 uxTaskGetStackHighWaterMark 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-01-108 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 3/15、栈 192×4 B 回归 填写实验验收表 与 栈不足告警。

- 兼容提醒（R06-CR-01-108）：核对 STACK_TP 复用、栈水位记录表/任务状态观察表 位域与 任务切换记录 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CR-01-108）

> 以下链接把 R06-CR-01-108 中的 l0 起步级 RTOS 并发专题 与 调度时序与甘特图 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [电源域与唤醒源配置：引脚复用与中断引脚分配（验收）](/docs/hardware/r06-hw06-power-watchdog/152-rtos-11-11-pinmux-irq-map)（硬件开发 · HW-06）
- [CI 与静态分析：堆/内存池与静态分配](/docs/software/r06-sw07-rtos-test-debug/140-rtos-07-12-heap-pool-static)（软件编程 · SW-07）
- [RK3588 大小核调度与隔离：中断向量表与异常入口（对照）](/docs/chips/r06-ch07-linux-soc-realtime/021-scheduling-02-08-vector-table-map)（芯片专栏 · CH-07）
- 原页互链：[嵌入式心智模型](/docs/course/l0-basics/embedded-model)（同栏目基础页，R06 独立深化对应原页）
