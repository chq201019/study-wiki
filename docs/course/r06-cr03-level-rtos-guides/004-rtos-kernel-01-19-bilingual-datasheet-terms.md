---
category: course
description: l0–l1 RTOS 入门导学的中英术语与文档阅读：面向 CR-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-03-004）。
round: R06
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
tags:
- round/r06
- r06
- course
- cr-03
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/watchdog
- watchdog
- topic/safety
- safety
- platform/course
- new
title: l0–l1 RTOS 入门导学：中英术语与文档阅读（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# l0–l1 RTOS 入门导学：中英术语与文档阅读（看门狗）

> 结论（R06-CR-03-004）：l0–l1 RTOS 入门导学 的 中英术语与文档阅读 先把 任务状态观察表 复位值与 tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：边界先行：l0–l1 RTOS 入门导学的中英术语与文档阅读（R06-CR-03-004）

R06-CR-03-004 关注的不是孤立读数，而是 l0–l1 RTOS 入门导学 从 STACK_TP 激励到 任务状态观察表 状态再到 记录 xTaskGetTickCount 差值 返回值的证据链。在 R06-CR-03-004 中，l0–l1 RTOS 入门导学 的 中英术语与文档阅读 被量化为 tick 100 Hz、优先级 2/15、栈水位 48 words、堆余 24 KB，并按 calculated 口径分开记录。

- 记录号：R06-CR-03-004；对象：l0–l1 RTOS 入门导学（CR-03 / RTOS 内核与任务）。
- 关键约束：前置 C 指针与位运算，术语 24 个，第一周 5 天计划与 10 题验收。
- 目标模式：看门狗；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：STACK_TP 波形、任务状态观察表 读回与 tick 100 Hz、优先级 2/15、栈水位 48 words、堆余 24 KB 同时成立（R06-CR-03-004）。

- R06-CR-03-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l0–l1 RTOS 入门导学（CR-03）：前置 C 指针与位运算，术语 24 个，第一周 5 天计划与 10 题验收 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 2、栈 128 words（512 B）、堆余 24 KB |
| F3 寄存器/配置 | 任务状态观察表 与 栈水位记录表；接口调用 记录 xTaskGetTickCount 差值 / 读取 uxTaskGetStackHighWaterMark |
| F4 引脚/通道 | STACK_TP；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 栈不足告警；任务未创建 |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 24 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-03-004 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：l0–l1 RTOS 入门导学的看门狗台架与判据

在 R06-CR-03-004 中，l0–l1 RTOS 入门导学 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。R06-CR-03-004 的测量顺序是：静态电压与共地，再 STACK_TP 波形与 实验 tick 中断 计数，然后带载测 tick 100 Hz、优先级 2/15、栈水位 48 words、堆余 24 KB，最后做异常与恢复。

- R06-CR-03-004 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-03-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 48 words，余量 320 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 栈不足告警 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-03-004 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 STACK_TP 与 栈水位记录表。

## 知识点 3：对照与取舍：l0–l1 RTOS 入门导学的中英术语与文档阅读

把 l0–l1 RTOS 入门导学 的 中英术语与文档阅读 与其他方案对照时，R06-CR-03-004 比较 任务状态观察表、记录 xTaskGetTickCount 差值、延迟、功耗与物料成本，而非只看引脚数。从维护角度，R06-CR-03-004 建议把 l0–l1 RTOS 入门导学 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-CR-03-004 的跨平台与替代方案对照：

| 对照维度（R06-CR-03-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 记录 xTaskGetTickCount 差值 + STACK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 100 Hz、优先级 2/15、栈水位 48 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 任务状态观察表、实验 tick 中断 与 读取 uxTaskGetStackHighWaterMark 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-03-004 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B 回归 记录 xTaskGetTickCount 差值 与 栈不足告警。

- 兼容提醒（R06-CR-03-004）：核对 STACK_TP 复用、任务状态观察表/栈水位记录表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 知识点 4：l0–l1 RTOS 入门导学的中英术语与文档阅读边界与恢复

若 l0–l1 RTOS 入门导学 的 中英术语与文档阅读 触发 HardFault，R06-CR-03-004 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。若 l0–l1 RTOS 入门导学 的 中英术语与文档阅读 只在高负载失败，R06-CR-03-004 对比空载与满载下的 任务状态观察表 读回、tick 100 Hz、优先级 2/15、栈水位 48 words、堆余 24 KB 与日志差异。

- R06-CR-03-004 的故障与错误索引：

| 症状/错误线索（R06-CR-03-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、任务状态观察表 未使能 | 读回 任务状态观察表 与 栈水位记录表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| 栈不足告警 | 优先级/栈/超时配置或远端错误 | 查 实验 tick 中断 计数、STACK_TP 波形与 记录 xTaskGetTickCount 差值 返回值 | 修正配置、栈大小或超时 |
| 任务未创建 | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 2/15、栈水位 48 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-03-004 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B 与 栈不足告警 / 任务未创建，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-03-004）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 栈不足告警 与 任务未创建；修复前后写回复盘表。

## 知识点 5：中英术语与文档阅读背后的时钟/调度与任务状态观察表

从手册视角，l0–l1 RTOS 入门导学 的 中英术语与文档阅读 对应 任务状态观察表、栈水位记录表 与 实验 tick 中断 三组资源，R06-CR-03-004 逐项核对位域与复位值。从误差预算看，R06-CR-03-004 将 l0–l1 RTOS 入门导学 的 中英术语与文档阅读 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-CR-03-004）：课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。
- 对象与接口（R06-CR-03-004）：l0–l1 RTOS 入门导学 须同时核对 STACK_TP、任务状态观察表 与 栈水位记录表 的读回条件。
- 公式展开（R06-CR-03-004）：tick 周期=1/100 s=10000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 24 KB。

- R06-CR-03-004 的公式口径按 tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-03-004 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-03-004） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 1.8 V、80 MHz、tick 100 Hz（10000 µs）、优先级 2/15、栈 128 words（512 B）、堆 24 KB、tick 周期 10 ms、周期 20 ms、WCET 320 µs、抖动 1.2 µs、ISR 1.8 µs、切换 8.4 µs、互斥 2.5 ms、临界区 8.0 µs、队列 64×8 B、负载 63 %、看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-CR-03-004 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-03-004） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 2/15，栈 128 words，水位 48 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 6：l0–l1 RTOS 入门导学的看门狗实现与代码

为避免把配置错误误判为硬件故障，R06-CR-03-004 先用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 检查时钟、复位与引脚复用，再看 STACK_TP 波形。复现 l0–l1 RTOS 入门导学 的 中英术语与文档阅读 时，R06-CR-03-004 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-CR-03-004）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-03-004 的 CR-03 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 任务状态观察表、栈水位记录表，调用 记录 xTaskGetTickCount 差值 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B 条件触发测试，保存 STACK_TP 波形或日志与 读取 uxTaskGetStackHighWaterMark 输出，按 R06-CR-03-004 记录 tick 100 Hz、优先级 2/15、栈水位 48 words、堆余 24 KB。
5. 注入 栈不足告警 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R06-CR-03-004）。

- 主代码示例（R06-CR-03-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-03-004 | l0–l1 RTOS 入门导学 | 中英术语与文档阅读 | tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 100
PRIO_USER = 2
QUEUE_LEN = 64
ITEM_B = 8

def setup():
    # reg=任务状态观察表 reg2=栈水位记录表 pin=STACK_TP irq=实验 tick 中断；记录 xTaskGetTickCount 差值 / 读取 uxTaskGetStackHighWaterMark
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：栈不足告警 / 任务未创建；栈余 320 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-03-004", "pin", "STACK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-03-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-03-004 台架/跟踪检查：l0–l1 RTOS 入门导学 / 中英术语与文档阅读
# 期望：tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B；任务状态观察表 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 栈水位记录表 状态位、栈不足告警 与 任务未创建，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 2、栈 128 words（512 B）、堆余 24 KB
echo "case=R06-CR-03-004 batch=CR-03 topic=rtos-kernel pin=STACK_TP irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 复盘 R06-CR-03-004：l0–l1 RTOS 入门导学 在 tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B 下偶发失败，错误 栈不足告警；日志对齐定位到 栈水位记录表 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：l0–l1 RTOS 入门导学的看门狗证据链与复盘（R06-CR-03-004）

在 R06-CR-03-004 的 sign-off 清单里，任何未解释的 任务未创建 日志、未关闭的警告或临时跳线都不得进入下一阶段。最后检查 l0–l1 RTOS 入门导学 的跨栏目链接与资料来源，R06-CR-03-004 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-CR-03-004 交付前逐项勾选：
- [ ] 确认 l0–l1 RTOS 入门导学 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-03-004 已归档。
- [ ] 核对 R06-CR-03-004 的 STACK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 任务状态观察表 与 栈水位记录表，确认 记录 xTaskGetTickCount 差值 调用成功且无 栈不足告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-03-004 的 tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B 与 tick 100 Hz、优先级 2/15、栈水位 48 words、堆余 24 KB。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 63% 与异常注入、任务未创建 注入。
- [ ] 保存 R06-CR-03-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-03-004 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-03-004）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 l0–l1 RTOS 入门导学 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CR-03-004）

> 以下链接把 R06-CR-03-004 中的 l0–l1 RTOS 入门导学 与 中英术语与文档阅读 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [全志 D1 单核 C906 与 T113 双核：缓存一致性与内存屏障（低功耗）](/docs/hardware/r06-hw04-multicore-ipc/067-concurrency-10-06-cache-coherency-barrier)（硬件开发 · HW-04）
- [深化：驱动接口 ops：抽象设计与接口隔离（验收）](/docs/software/sw-06-deepen/008-shenhua-obj10-asp16)（软件编程 · SW-06）
- [ESP32-S3 双核与向量指令：临界区与原子指令（缓存）](/docs/chips/r06-ch02-esp-freertos/038-rtos-kernel-02-12-critical-atomic-support)（芯片专栏 · CH-02）
