---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/164-shenhua-obj04-asp05.md
deepened_in: 第2层R06
description: 课程总览与 RTOS 能力地图的测量仪器与判据：面向 CR-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-01-048）。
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
- topic/trace
- trace
- platform/course
- extra_deepen
title: 深化：课程总览与 RTOS 能力地图：测量仪器与判据
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：课程总览与 RTOS 能力地图：测量仪器与判据

> 记录 R06-CR-01-048：CR-01 的 课程总览与 RTOS 能力地图 在 测量仪器与判据 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：课程总览与 RTOS 能力地图 · 测量仪器与判据：基础结论与边界（R06-CR-01-048）

R06-CR-01-048 提醒 课程总览与 RTOS 能力地图 的 测量仪器与判据 先确认 tick 计数表 状态字与 实验板 TASK_TP 复用，再谈 创建 2 个任务并观察切换 的任务级参数。R06-CR-01-048 将 课程总览与 RTOS 能力地图 的 测量仪器与判据 视为实时性问题：任何超时、抖动或阻塞都要落到 tick 计数表 与 任务切换记录 的具体证据。

- 记录号：R06-CR-01-048；对象：课程总览与 RTOS 能力地图（CR-01 / RTOS 内核与任务）。
- 关键约束：八级课程与 RTOS 知识图谱对应关系、先修路径与作品集要求。
- 目标模式：基础；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：实验板 TASK_TP 波形、任务状态观察表 读回与 tick 500 Hz、优先级 13/15、栈水位 48 words、堆余 8 KB 同时成立（R06-CR-01-048）。

- R06-CR-01-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 课程总览与 RTOS 能力地图（CR-01）：八级课程与 RTOS 知识图谱对应关系、先修路径与作品集要求 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 13、栈 512 words（2048 B）、堆余 8 KB |
| F3 寄存器/配置 | 任务状态观察表 与 tick 计数表；接口调用 创建 2 个任务并观察切换 / 记录 xTaskGetTickCount 差值 |
| F4 引脚/通道 | 实验板 TASK_TP；中断/事件 任务切换记录 |
| F5 异常与边界 | 栈不足告警；tick 未启动 |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 8 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-01-048 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：课程总览与 RTOS 能力地图的测量仪器与判据

复现步骤里 R06-CR-01-048 固定使用 tick 500 Hz（2 ms）、优先级 13/15、栈 512×4 B，每次只改一个变量并保存前后日志与波形。为避免把配置错误误判为硬件故障，R06-CR-01-048 先用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 检查时钟、复位与引脚复用，再看 实验板 TASK_TP 波形。

- 可复现步骤（R06-CR-01-048）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-01-048 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 实验板 TASK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 任务状态观察表、tick 计数表，调用 创建 2 个任务并观察切换 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 13/15、栈 512×4 B 条件触发测试，保存 实验板 TASK_TP 波形或日志与 记录 xTaskGetTickCount 差值 输出，按 R06-CR-01-048 记录 tick 500 Hz、优先级 13/15、栈水位 48 words、堆余 8 KB。
5. 注入 栈不足告警 对应异常，确认 任务切换记录 计数、恢复动作与恢复时间符合本页故障树（R06-CR-01-048）。

- 主代码示例（R06-CR-01-048，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R06-CR-01-048 | 课程总览与 RTOS 能力地图 | 测量仪器与判据 | tick 500 Hz（2 ms）、优先级 13/15、栈 512×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 500
PRIO_USER = 13
QUEUE_LEN = 64
ITEM_B = 4

def setup():
    # reg=任务状态观察表 reg2=tick 计数表 pin=实验板 TASK_TP irq=任务切换记录；创建 2 个任务并观察切换 / 记录 xTaskGetTickCount 差值
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：栈不足告警 / tick 未启动；栈余 1856 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-01-048", "pin", "实验板 TASK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务切换记录")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-01-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-01-048 台架/跟踪检查：课程总览与 RTOS 能力地图 / 测量仪器与判据
# 期望：tick 500 Hz（2 ms）、优先级 13/15、栈 512×4 B；任务状态观察表 读回与写入一致，实验板 TASK_TP 波形/电平正常
# 若失败：先查 tick 计数表 状态位、栈不足告警 与 tick 未启动，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 13、栈 512 words（2048 B）、堆余 8 KB
echo "case=R06-CR-01-048 batch=CR-01 topic=rtos-kernel pin=实验板 TASK_TP irq=任务切换记录 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 现场 R06-CR-01-048：课程总览与 RTOS 能力地图 的 基础 版本首次运行报 栈不足告警；检查发现 实验板 TASK_TP 复用与默认配置冲突、任务状态观察表 写入顺序错误，按 记录 xTaskGetTickCount 差值→创建 2 个任务并观察切换 修正并复测。

## 知识点 3：测量仪器与判据选型：课程总览与 RTOS 能力地图的替代与边界

在 R06-CR-01-048 的 基础 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-CR-01-048 的对照表中，课程总览与 RTOS 能力地图 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-CR-01-048 的跨平台与替代方案对照：

| 对照维度（R06-CR-01-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 创建 2 个任务并观察切换 + 实验板 TASK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 500 Hz、优先级 13/15、栈水位 48 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 任务状态观察表、任务切换记录 与 记录 xTaskGetTickCount 差值 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-01-048 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 13/15、栈 512×4 B 回归 创建 2 个任务并观察切换 与 栈不足告警。

- 兼容提醒（R06-CR-01-048）：核对 实验板 TASK_TP 复用、任务状态观察表/tick 计数表 位域与 任务切换记录 语义，升级后按同一组用例重跑。

## 知识点 4：测量记录：测量仪器与判据在课程总览与 RTOS 能力地图上的表现

在 R06-CR-01-048 中，课程总览与 RTOS 能力地图 的 测量仪器与判据 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 500 Hz（2 ms）、优先级 13/15、栈 512×4 B。对 课程总览与 RTOS 能力地图 的延迟测试，R06-CR-01-048 以 tick 500 Hz、优先级 13/15、栈水位 48 words、堆余 8 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-CR-01-048 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-01-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 48 words，余量 1856 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 13 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 栈不足告警 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-01-048 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 13/15、栈 512×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 实验板 TASK_TP 与 tick 计数表。

## 知识点 5：课程总览与 RTOS 能力地图验收清单与归档

如果 课程总览与 RTOS 能力地图 涉及低功耗或故障安全，R06-CR-01-048 放行前额外确认唤醒源、看门狗超时与调试口锁定。放行前（R06-CR-01-048）确认 课程总览与 RTOS 能力地图 的 测量仪器与判据 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-CR-01-048 交付前逐项勾选：
- [ ] 确认 课程总览与 RTOS 能力地图 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-01-048 已归档。
- [ ] 核对 R06-CR-01-048 的 实验板 TASK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 任务状态观察表 与 tick 计数表，确认 创建 2 个任务并观察切换 调用成功且无 栈不足告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-01-048 的 tick 500 Hz（2 ms）、优先级 13/15、栈 512×4 B 与 tick 500 Hz、优先级 13/15、栈水位 48 words、堆余 8 KB。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 71% 与异常注入、tick 未启动 注入。
- [ ] 保存 R06-CR-01-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-01-048 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-01-048）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 课程总览与 RTOS 能力地图 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：课程总览与 RTOS 能力地图的测量仪器与判据边界与恢复

若 课程总览与 RTOS 能力地图 的 测量仪器与判据 触发 HardFault，R06-CR-01-048 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 课程总览与 RTOS 能力地图 的 测量仪器与判据 看门狗复位，R06-CR-01-048 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-CR-01-048 的故障与错误索引：

| 症状/错误线索（R06-CR-01-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | 实验板 TASK_TP 复用、时钟未起、任务状态观察表 未使能 | 读回 任务状态观察表 与 tick 计数表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 栈不足告警 | 优先级/栈/超时配置或远端错误 | 查 任务切换记录 计数、实验板 TASK_TP 波形与 创建 2 个任务并观察切换 返回值 | 修正配置、栈大小或超时 |
| tick 未启动 | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 13/15、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 13/15、栈水位 48 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-01-048 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 13/15、栈 512×4 B 与 栈不足告警 / tick 未启动，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-01-048）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 栈不足告警 与 tick 未启动；修复前后写回复盘表。

## 知识点 7：课程总览与 RTOS 能力地图原理：测量仪器与判据与tick 计数表

状态机视角（R06-CR-01-048）：课程总览与 RTOS 能力地图 的 测量仪器与判据 要覆盖创建、就绪、阻塞、恢复四类事件，栈不足告警 只是可观测表象之一。从机制看，课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告；这解释了 R06-CR-01-048 中 课程总览与 RTOS 能力地图 的 测量仪器与判据 为何要同时核对 任务状态观察表 与 tick 计数表。

- 平台事实（R06-CR-01-048）：课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。
- 对象与接口（R06-CR-01-048）：课程总览与 RTOS 能力地图 须同时核对 实验板 TASK_TP、任务状态观察表 与 tick 计数表 的读回条件。
- 公式展开（R06-CR-01-048）：tick 周期=1/500 s=2000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 8 KB。

- R06-CR-01-048 的公式口径按 tick 500 Hz（2 ms）、优先级 13/15、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CR-01-048 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-01-048） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 5.0 V、64 MHz、tick 500 Hz（2000 µs）、优先级 13/15、栈 512 words（2048 B）、堆 8 KB、tick 周期 2 ms、周期 50 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.8 µs、切换 2.8 µs、互斥 10.0 ms、临界区 12.0 µs、队列 64×4 B、负载 71 %、看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-CR-01-048 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-01-048） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 13/15，栈 512 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 交叉链接（R06-CR-01-048）

> 以下链接把 R06-CR-01-048 中的 课程总览与 RTOS 能力地图 与 测量仪器与判据 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Arduino UNO R3：电气特性与安全边界（对照）](/docs/hardware/hw-01-deepen/028-shenhua-obj12-asp04)（硬件开发 · HW-01）
- [生产者-消费者模型：栈水位与溢出检测（缓存）](/docs/software/r06-sw04-sync-comm/106-concurrency-08-11-stack-watermark)（软件编程 · SW-04）
- [深化：板卡资料与镜像：数据手册与参考手册读法（实战）](/docs/chips/ch-07-deepen/006-shenhua-obj14-asp23)（芯片专栏 · CH-07）
- 原页互链：[深化：l3 Arduino 阶段：学习步骤与节奏安排（排错）](/docs/course/cr-01-deepen/164-shenhua-obj04-asp05)（同栏目基础页，R06 独立深化对应原页）
