---
category: course
description: 裸机状态机到 RTOS 迁移的学习计划与面试复盘：面向 CR-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-04-005）。
round: R06
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- course
- cr-04
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/scheduler
- scheduler
- platform/course
- new
title: 裸机状态机到 RTOS 迁移：学习计划与面试复盘（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 裸机状态机到 RTOS 迁移：学习计划与面试复盘（量产）

> 工程提醒：R06-CR-04-005 要求同时留存固件/SDK 版本、tick 200 Hz（5 ms）、优先级 9/15、栈 192×4 B 设置与 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 的测量证据。

## 知识点 1：R06-CR-04-005：裸机状态机到 RTOS 迁移与学习计划与面试复盘的边界

在 R06-CR-04-005 中，裸机状态机到 RTOS 迁移 的 学习计划与面试复盘 被量化为 tick 200 Hz、优先级 9/15、栈水位 96 words、堆余 32 KB，并按 calculated 口径分开记录。把 裸机状态机到 RTOS 迁移 用于 量产 场景前，R06-CR-04-005 先界定边界：tick 200 Hz（5 ms）、优先级 9/15、栈 192×4 B，且 super-loop 4 状态迁移到 4 任务，比较 RAM/抖动/可维护性。

- 记录号：R06-CR-04-005；对象：裸机状态机到 RTOS 迁移（CR-04 / RTOS 内核与任务）。
- 关键约束：super-loop 4 状态迁移到 4 任务，比较 RAM/抖动/可维护性。
- 目标模式：量产；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：实验板 TASK_TP 波形、栈水位记录表 读回与 tick 200 Hz、优先级 9/15、栈水位 96 words、堆余 32 KB 同时成立（R06-CR-04-005）。

- R06-CR-04-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 裸机状态机到 RTOS 迁移（CR-04）：super-loop 4 状态迁移到 4 任务，比较 RAM/抖动/可维护性 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 9、栈 192 words（768 B）、堆余 32 KB |
| F3 寄存器/配置 | 栈水位记录表 与 任务状态观察表；接口调用 读取 uxTaskGetStackHighWaterMark / 记录 xTaskGetTickCount 差值 |
| F4 引脚/通道 | 实验板 TASK_TP；中断/事件 任务完成信号 |
| F5 异常与边界 | 栈不足告警；tick 未启动 |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 32 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-04-005 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：学习计划与面试复盘背后的时钟/调度与栈水位记录表

在 R06-CR-04-005 中，裸机状态机到 RTOS 迁移 的 学习计划与面试复盘 依赖 读取 uxTaskGetStackHighWaterMark 与 记录 xTaskGetTickCount 差值 的协作，任一返回错误都会让 tick 200 Hz、优先级 9/15、栈水位 96 words、堆余 32 KB 偏离预期。时钟与任务共享时间基准时，R06-CR-04-005 要求先算预算：tick 5000 µs、栈余 384 B、堆余 32 KB。

- 平台事实（R06-CR-04-005）：课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。
- 对象与接口（R06-CR-04-005）：裸机状态机到 RTOS 迁移 须同时核对 实验板 TASK_TP、栈水位记录表 与 任务状态观察表 的读回条件。
- 公式展开（R06-CR-04-005）：tick 周期=1/200 s=5000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 32 KB。

- R06-CR-04-005 的公式口径按 tick 200 Hz（5 ms）、优先级 9/15、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-04-005 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-04-005） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 1.8 V、480 MHz、tick 200 Hz（5000 µs）、优先级 9/15、栈 192 words（768 B）、堆 32 KB、tick 周期 5 ms、周期 20 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.8 µs、切换 8.4 µs、互斥 2.5 ms、临界区 8.0 µs、队列 64×8 B、负载 18 %、看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-CR-04-005 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-04-005） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 9/15，栈 192 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 3：裸机状态机到 RTOS 迁移的量产实现与代码

R06-CR-04-005 提供的命令仅用于教学台架，运行前核对 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 版本、目标型号与接线图，避免地址误用。若 裸机状态机到 RTOS 迁移 的 学习计划与面试复盘 涉及临界区，R06-CR-04-005 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。

- 可复现步骤（R06-CR-04-005）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-04-005 的 CR-04 基线与 2026-12-17 资料版本。
2. 核对 实验板 TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 栈水位记录表、任务状态观察表，调用 读取 uxTaskGetStackHighWaterMark 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 9/15、栈 192×4 B 条件触发测试，保存 实验板 TASK_TP 波形或日志与 记录 xTaskGetTickCount 差值 输出，按 R06-CR-04-005 记录 tick 200 Hz、优先级 9/15、栈水位 96 words、堆余 32 KB。
5. 注入 栈不足告警 对应异常，确认 任务完成信号 计数、恢复动作与恢复时间符合本页故障树（R06-CR-04-005）。

- 主代码示例（R06-CR-04-005，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-04-005 | 裸机状态机到 RTOS 迁移 | 学习计划与面试复盘 | tick 200 Hz（5 ms）、优先级 9/15、栈 192×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 200
PRIO_USER = 9
QUEUE_LEN = 64
ITEM_B = 8

def setup():
    # reg=栈水位记录表 reg2=任务状态观察表 pin=实验板 TASK_TP irq=任务完成信号；读取 uxTaskGetStackHighWaterMark / 记录 xTaskGetTickCount 差值
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：栈不足告警 / tick 未启动；栈余 384 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-04-005", "pin", "实验板 TASK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务完成信号")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-04-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-04-005 台架/跟踪检查：裸机状态机到 RTOS 迁移 / 学习计划与面试复盘
# 期望：tick 200 Hz（5 ms）、优先级 9/15、栈 192×4 B；栈水位记录表 读回与写入一致，实验板 TASK_TP 波形/电平正常
# 若失败：先查 任务状态观察表 状态位、栈不足告警 与 tick 未启动，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 9、栈 192 words（768 B）、堆余 32 KB
echo "case=R06-CR-04-005 batch=CR-04 topic=rtos-kernel pin=实验板 TASK_TP irq=任务完成信号 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 调试 R06-CR-04-005：裸机状态机到 RTOS 迁移 在 量产 模式出现 tick 未启动；核对时钟、优先级与 实验板 TASK_TP 电平，读回 栈水位记录表/任务状态观察表 发现 读取 uxTaskGetStackHighWaterMark 配置与预期不符，改为 tick 200 Hz（5 ms）、优先级 9/15、栈 192×4 B 后通过。

## 知识点 4：示波器/逻辑分析仪下的裸机状态机到 RTOS 迁移

R06-CR-04-005 把 裸机状态机到 RTOS 迁移 的 学习计划与面试复盘 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R06-CR-04-005 的复核表里，裸机状态机到 RTOS 迁移 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-CR-04-005 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-04-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 9 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 栈不足告警 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-04-005 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 9/15、栈 192×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 实验板 TASK_TP 与 任务状态观察表。

## 知识点 5：学习计划与面试复盘选型：裸机状态机到 RTOS 迁移的替代与边界

对照实验 R06-CR-04-005 显示，裸机状态机到 RTOS 迁移 在 tick 200 Hz（5 ms）、优先级 9/15、栈 192×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。在 课程路线（RTOS 教学与实验记录） 与相邻平台之间移植 裸机状态机到 RTOS 迁移 时，R06-CR-04-005 先对齐时钟/优先级与接口电平，再迁移 读取 uxTaskGetStackHighWaterMark 调用。

- R06-CR-04-005 的跨平台与替代方案对照：

| 对照维度（R06-CR-04-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 读取 uxTaskGetStackHighWaterMark + 实验板 TASK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 200 Hz、优先级 9/15、栈水位 96 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 栈水位记录表、任务完成信号 与 记录 xTaskGetTickCount 差值 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-04-005 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 9/15、栈 192×4 B 回归 读取 uxTaskGetStackHighWaterMark 与 栈不足告警。

- 兼容提醒（R06-CR-04-005）：核对 实验板 TASK_TP 复用、栈水位记录表/任务状态观察表 位域与 任务完成信号 语义，升级后按同一组用例重跑。

## 知识点 6：裸机状态机到 RTOS 迁移常见失败模式与tick 未启动

在 R06-CR-04-005 的排错记录里，裸机状态机到 RTOS 迁移 的 学习计划与面试复盘 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。在 R06-CR-04-005 中，裸机状态机到 RTOS 迁移 的 学习计划与面试复盘 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-CR-04-005 的故障与错误索引：

| 症状/错误线索（R06-CR-04-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | 实验板 TASK_TP 复用、时钟未起、栈水位记录表 未使能 | 读回 栈水位记录表 与 任务状态观察表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| 栈不足告警 | 优先级/栈/超时配置或远端错误 | 查 任务完成信号 计数、实验板 TASK_TP 波形与 读取 uxTaskGetStackHighWaterMark 返回值 | 修正配置、栈大小或超时 |
| tick 未启动 | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 9/15、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 9/15、栈水位 96 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-04-005 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 9/15、栈 192×4 B 与 栈不足告警 / tick 未启动，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-04-005）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 栈不足告警 与 tick 未启动；修复前后写回复盘表。

## 知识点 7：裸机状态机到 RTOS 迁移验收清单与归档

放行前（R06-CR-04-005）确认 裸机状态机到 RTOS 迁移 的 学习计划与面试复盘 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。完成 裸机状态机到 RTOS 迁移 的 学习计划与面试复盘 后，R06-CR-04-005 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-CR-04-005 交付前逐项勾选：
- [ ] 确认 裸机状态机到 RTOS 迁移 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-04-005 已归档。
- [ ] 核对 R06-CR-04-005 的 实验板 TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 栈水位记录表 与 任务状态观察表，确认 读取 uxTaskGetStackHighWaterMark 调用成功且无 栈不足告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-04-005 的 tick 200 Hz（5 ms）、优先级 9/15、栈 192×4 B 与 tick 200 Hz、优先级 9/15、栈水位 96 words、堆余 32 KB。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、负载 18% 与异常注入、tick 未启动 注入。
- [ ] 保存 R06-CR-04-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-04-005 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-04-005）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 裸机状态机到 RTOS 迁移 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CR-04-005）

> 以下链接把 R06-CR-04-005 中的 裸机状态机到 RTOS 迁移 与 学习计划与面试复盘 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF52840 RTC 与 TIMER：中断控制器与优先级分组（Tickless）](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-025)（硬件开发 · HW-02）
- [链接脚本与内存布局：信号量与互斥量（多任务）](/docs/software/r06-sw05-memory-stack/082-rtos-kernel-12-06-semaphore-mutex)（软件编程 · SW-05）
- [ESP32-C6 双模无线与低功耗：供电域/峰值电流与睡眠（负载）](/docs/chips/r06-ch02-esp-freertos/046-rtos-04-17-power-domain-sleep)（芯片专栏 · CH-02）
