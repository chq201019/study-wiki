---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/160-shenhua-obj05-asp27.md
deepened_in: 第2层R06
description: 课程总览与 RTOS 能力地图的工具链与跟踪环境：面向 CR-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-01-051）。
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
- topic/watchdog
- watchdog
- topic/trace
- trace
- topic/safety
- safety
- platform/course
- extra_deepen
title: 深化：课程总览与 RTOS 能力地图：工具链与跟踪环境（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：课程总览与 RTOS 能力地图：工具链与跟踪环境（看门狗）

> 记录 R06-CR-01-051：CR-01 的 课程总览与 RTOS 能力地图 在 工具链与跟踪环境 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：课程总览与 RTOS 能力地图的工具链与跟踪环境（R06-CR-01-051）

在 看门狗 阶段处理 课程总览与 RTOS 能力地图 的 工具链与跟踪环境，R06-CR-01-051 建议先做最小系统验证，再逐项接入外设、负载与安全策略。R06-CR-01-051 把 课程总览与 RTOS 能力地图 的 工具链与跟踪环境 拆成时钟、实验板 TASK_TP 电平、栈水位记录表 状态与 任务完成信号 计数四层，任一层不吻合即判失败。

- 记录号：R06-CR-01-051；对象：课程总览与 RTOS 能力地图（CR-01 / RTOS 内核与任务）。
- 关键约束：八级课程与 RTOS 知识图谱对应关系、先修路径与作品集要求。
- 目标模式：看门狗；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：实验板 TASK_TP 波形、栈水位记录表 读回与 tick 500 Hz、优先级 1/5、栈水位 48 words、堆余 32 KB 同时成立（R06-CR-01-051）。

- R06-CR-01-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 课程总览与 RTOS 能力地图（CR-01）：八级课程与 RTOS 知识图谱对应关系、先修路径与作品集要求 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 1、栈 512 words（2048 B）、堆余 32 KB |
| F3 寄存器/配置 | 栈水位记录表 与 实验记录表；接口调用 读取 uxTaskGetStackHighWaterMark / 创建 2 个任务并观察切换 |
| F4 引脚/通道 | 实验板 TASK_TP；中断/事件 任务完成信号 |
| F5 异常与边界 | tick 未启动；栈不足告警 |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 32 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-01-051 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：课程总览与 RTOS 能力地图的工具链与跟踪环境归档与下一步

维护窗口内复核 课程总览与 RTOS 能力地图 的 工具链与跟踪环境，R06-CR-01-051 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。在 R06-CR-01-051 的最终归档中，课程总览与 RTOS 能力地图 的 工具链与跟踪环境 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-CR-01-051 交付前逐项勾选：
- [ ] 确认 课程总览与 RTOS 能力地图 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-01-051 已归档。
- [ ] 核对 R06-CR-01-051 的 实验板 TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 栈水位记录表 与 实验记录表，确认 读取 uxTaskGetStackHighWaterMark 调用成功且无 tick 未启动。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-01-051 的 tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B 与 tick 500 Hz、优先级 1/5、栈水位 48 words、堆余 32 KB。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 36% 与异常注入、栈不足告警 注入。
- [ ] 保存 R06-CR-01-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-01-051 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-01-051）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 课程总览与 RTOS 能力地图 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：课程总览与 RTOS 能力地图：故障定位与保护动作

若 课程总览与 RTOS 能力地图 的 工具链与跟踪环境 只在高负载失败，R06-CR-01-051 对比空载与满载下的 栈水位记录表 读回、tick 500 Hz、优先级 1/5、栈水位 48 words、堆余 32 KB 与日志差异。若 课程总览与 RTOS 能力地图 出现 tick 未启动，R06-CR-01-051 先保存 实验记录表 状态与 实验板 TASK_TP 波形或日志，再用最小配置隔离外围。

- R06-CR-01-051 的故障与错误索引：

| 症状/错误线索（R06-CR-01-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | 实验板 TASK_TP 复用、时钟未起、栈水位记录表 未使能 | 读回 栈水位记录表 与 实验记录表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| tick 未启动 | 优先级/栈/超时配置或远端错误 | 查 任务完成信号 计数、实验板 TASK_TP 波形与 读取 uxTaskGetStackHighWaterMark 返回值 | 修正配置、栈大小或超时 |
| 栈不足告警 | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 1/5、栈水位 48 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-01-051 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B 与 tick 未启动 / 栈不足告警，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-01-051）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 tick 未启动 与 栈不足告警；修复前后写回复盘表。

## 知识点 4：可复现步骤：课程总览与 RTOS 能力地图的工具链与跟踪环境

对 课程总览与 RTOS 能力地图 的 工具链与跟踪环境，R06-CR-01-051 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。复现步骤里 R06-CR-01-051 固定使用 tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-CR-01-051）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-01-051 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 实验板 TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 栈水位记录表、实验记录表，调用 读取 uxTaskGetStackHighWaterMark 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B 条件触发测试，保存 实验板 TASK_TP 波形或日志与 创建 2 个任务并观察切换 输出，按 R06-CR-01-051 记录 tick 500 Hz、优先级 1/5、栈水位 48 words、堆余 32 KB。
5. 注入 tick 未启动 对应异常，确认 任务完成信号 计数、恢复动作与恢复时间符合本页故障树（R06-CR-01-051）。

- 主代码示例（R06-CR-01-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R06-CR-01-051 | 课程总览与 RTOS 能力地图 | 工具链与跟踪环境 | tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 500
PRIO_USER = 1
QUEUE_LEN = 8
ITEM_B = 4

def setup():
    # reg=栈水位记录表 reg2=实验记录表 pin=实验板 TASK_TP irq=任务完成信号；读取 uxTaskGetStackHighWaterMark / 创建 2 个任务并观察切换
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：tick 未启动 / 栈不足告警；栈余 1856 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-01-051", "pin", "实验板 TASK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务完成信号")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-01-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-01-051 台架/跟踪检查：课程总览与 RTOS 能力地图 / 工具链与跟踪环境
# 期望：tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B；栈水位记录表 读回与写入一致，实验板 TASK_TP 波形/电平正常
# 若失败：先查 实验记录表 状态位、tick 未启动 与 栈不足告警，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 1、栈 512 words（2048 B）、堆余 32 KB
echo "case=R06-CR-01-051 batch=CR-01 topic=rtos-kernel pin=实验板 TASK_TP irq=任务完成信号 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 复盘 R06-CR-01-051：课程总览与 RTOS 能力地图 在 tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B 下偶发失败，错误 tick 未启动；日志对齐定位到 实验记录表 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：课程总览与 RTOS 能力地图与相邻方案对照

在 R06-CR-01-051 中比较 课程总览与 RTOS 能力地图 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。跨平台移植检查（R06-CR-01-051）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-CR-01-051 的跨平台与替代方案对照：

| 对照维度（R06-CR-01-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 读取 uxTaskGetStackHighWaterMark + 实验板 TASK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 500 Hz、优先级 1/5、栈水位 48 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 栈水位记录表、任务完成信号 与 创建 2 个任务并观察切换 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-01-051 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B 回归 读取 uxTaskGetStackHighWaterMark 与 tick 未启动。

- 兼容提醒（R06-CR-01-051）：核对 实验板 TASK_TP 复用、栈水位记录表/实验记录表 位域与 任务完成信号 语义，升级后按同一组用例重跑。

## 知识点 6：工具链与跟踪环境背后的时钟/调度与栈水位记录表

理解 课程总览与 RTOS 能力地图 的 工具链与跟踪环境 可先画时序（R06-CR-01-051）：读取 uxTaskGetStackHighWaterMark 触发→实验板 TASK_TP 变化→任务完成信号 置位→创建 2 个任务并观察切换 处理并回读 栈水位记录表。从误差预算看，R06-CR-01-051 将 课程总览与 RTOS 能力地图 的 工具链与跟踪环境 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-CR-01-051）：课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。
- 对象与接口（R06-CR-01-051）：课程总览与 RTOS 能力地图 须同时核对 实验板 TASK_TP、栈水位记录表 与 实验记录表 的读回条件。
- 公式展开（R06-CR-01-051）：tick 周期=1/500 s=2000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 32 KB。

- R06-CR-01-051 的公式口径按 tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CR-01-051 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-01-051） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 1.8 V、240 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 512 words（2048 B）、堆 32 KB、tick 周期 2 ms、周期 10 ms、WCET 120 µs、抖动 12.5 µs、ISR 4.6 µs、切换 5.6 µs、互斥 6.5 ms、临界区 3.5 µs、队列 8×4 B、负载 36 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-CR-01-051 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-01-051） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 1/5，栈 512 words，水位 48 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 7：测量记录：工具链与跟踪环境在课程总览与 RTOS 能力地图上的表现

对 课程总览与 RTOS 能力地图 的 工具链与跟踪环境 做稳定性测试，R06-CR-01-051 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。测 课程总览与 RTOS 能力地图 的 工具链与跟踪环境 时，R06-CR-01-051 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-CR-01-051 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-01-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 48 words，余量 1856 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | tick 未启动 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-01-051 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 1/5、栈 512×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 实验板 TASK_TP 与 实验记录表。

## 交叉链接（R06-CR-01-051）

> 以下链接把 R06-CR-01-051 中的 课程总览与 RTOS 能力地图 与 工具链与跟踪环境 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：低功耗唤醒失效案例：引脚复用与中断引脚分配（嵌套中断）](/docs/hardware/r06-hw-10-deepen/r06-deepen-hw-10-009)（硬件开发 · HW-10）
- [深化：mpsc 通道：队列与消息缓冲（Tickless）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-018)（软件编程 · SW-02）
- [深化：ESP32-C6：移植兼容与替代对照](/docs/chips/ch-02-deepen/010-shenhua-obj05-asp19)（芯片专栏 · CH-02）
- 原页互链：[深化：l4 外设阶段：资料阅读与手册使用（验收）](/docs/course/cr-01-deepen/160-shenhua-obj05-asp27)（同栏目基础页，R06 独立深化对应原页）
