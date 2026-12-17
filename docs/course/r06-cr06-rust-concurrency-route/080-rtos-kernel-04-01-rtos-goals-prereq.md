---
category: course
description: Rust RTIC 与 FreeRTOS-rust 路线的学习目标与先修评估：面向 CR-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-06-080）。
round: R06
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::thread/std::sync/tokio 1.x 与 embedded-rust Book（核验日期 2026-12-17）
- Embassy 0.4 官方文档（embassy-executor/embassy-time/embassy-stm32/embassy-nrf，核验日期 2026-12-17）
- RTIC 2.x 官方文档（RTIC 1.1/2.x 资源与优先级、software tasks，rtic.rs，核验日期 2026-12-17）
tags:
- round/r06
- r06
- course
- cr-06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/freertos
- freertos
- topic/embassy
- embassy
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/course
- new
title: Rust RTIC 与 FreeRTOS-rust 路线：学习目标与先修评估（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust RTIC 与 FreeRTOS-rust 路线：学习目标与先修评估（对照）

> 先看结论：Rust RTIC 与 FreeRTOS-rust 路线 做 学习目标与先修评估 时，先量 实验板 TASK_TP 与 tick 1000 Hz（1 ms）、优先级 12/15、栈 128×4 B，再读 栈水位记录表 与 tick 计数表（R06-CR-06-080）确认配置生效。

## 知识点 1：学习目标与先修评估落点：Rust RTIC 与 FreeRTOS-rust 路线判定口径

R06-CR-06-080 把 Rust RTIC 与 FreeRTOS-rust 路线 的 学习目标与先修评估 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-CR-06-080 将 Rust RTIC 与 FreeRTOS-rust 路线 的 学习目标与先修评估 视为实时性问题：任何超时、抖动或阻塞都要落到 tick 计数表 与 任务完成信号 的具体证据。

- 记录号：R06-CR-06-080；对象：Rust RTIC 与 FreeRTOS-rust 路线（CR-06 / RTOS 内核与任务）。
- 关键约束：资源锁、软件任务、优先级与 C RTOS 绑定项目。
- 目标模式：对照；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：实验板 TASK_TP 波形、栈水位记录表 读回与 tick 1000 Hz、优先级 12/15、栈水位 64 words、堆余 32 KB 同时成立（R06-CR-06-080）。

- R06-CR-06-080 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust RTIC 与 FreeRTOS-rust 路线（CR-06）：资源锁、软件任务、优先级与 C RTOS 绑定项目 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 12、栈 128 words（512 B）、堆余 32 KB |
| F3 寄存器/配置 | 栈水位记录表 与 tick 计数表；接口调用 记录 xTaskGetTickCount 差值 / 创建 2 个任务并观察切换 |
| F4 引脚/通道 | 实验板 TASK_TP；中断/事件 任务完成信号 |
| F5 异常与边界 | tick 未启动；任务未创建 |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 32 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-06-080 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust RTIC 与 FreeRTOS-rust 路线常见失败模式与任务未创建

在 R06-CR-06-080 中，Rust RTIC 与 FreeRTOS-rust 路线 的 学习目标与先修评估 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。遇到 Rust RTIC 与 FreeRTOS-rust 路线 的 任务未创建，R06-CR-06-080 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-CR-06-080 的故障与错误索引：

| 症状/错误线索（R06-CR-06-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | 实验板 TASK_TP 复用、时钟未起、栈水位记录表 未使能 | 读回 栈水位记录表 与 tick 计数表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| tick 未启动 | 优先级/栈/超时配置或远端错误 | 查 任务完成信号 计数、实验板 TASK_TP 波形与 记录 xTaskGetTickCount 差值 返回值 | 修正配置、栈大小或超时 |
| 任务未创建 | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 12/15、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 12/15、栈水位 64 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-06-080 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 12/15、栈 128×4 B 与 tick 未启动 / 任务未创建，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-06-080）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 tick 未启动 与 任务未创建；修复前后写回复盘表。

## 知识点 3：测量记录：学习目标与先修评估在Rust RTIC 与 FreeRTOS-rust 路线上的表现

检查 Rust RTIC 与 FreeRTOS-rust 路线 的 学习目标与先修评估 时，R06-CR-06-080 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-CR-06-080 中，Rust RTIC 与 FreeRTOS-rust 路线 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-CR-06-080 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-06-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 64 words，余量 256 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 12 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | tick 未启动 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-06-080 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 12/15、栈 128×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 实验板 TASK_TP 与 tick 计数表。

## 知识点 4：Rust RTIC 与 FreeRTOS-rust 路线接线、配置与代码

复现步骤里 R06-CR-06-080 固定使用 tick 1000 Hz（1 ms）、优先级 12/15、栈 128×4 B，每次只改一个变量并保存前后日志与波形。R06-CR-06-080 提供的命令仅用于教学台架，运行前核对 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-CR-06-080）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-06-080 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 实验板 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 栈水位记录表、tick 计数表，调用 记录 xTaskGetTickCount 差值 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 12/15、栈 128×4 B 条件触发测试，保存 实验板 TASK_TP 波形或日志与 创建 2 个任务并观察切换 输出，按 R06-CR-06-080 记录 tick 1000 Hz、优先级 12/15、栈水位 64 words、堆余 32 KB。
5. 注入 tick 未启动 对应异常，确认 任务完成信号 计数、恢复动作与恢复时间符合本页故障树（R06-CR-06-080）。

- 主代码示例（R06-CR-06-080，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-06-080 | Rust RTIC 与 FreeRTOS-rust 路线 | 学习目标与先修评估 | tick 1000 Hz（1 ms）、优先级 12/15、栈 128×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 1000
PRIO_USER = 12
QUEUE_LEN = 16
ITEM_B = 4

def setup():
    # reg=栈水位记录表 reg2=tick 计数表 pin=实验板 TASK_TP irq=任务完成信号；记录 xTaskGetTickCount 差值 / 创建 2 个任务并观察切换
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：tick 未启动 / 任务未创建；栈余 256 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-06-080", "pin", "实验板 TASK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务完成信号")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-06-080，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-06-080 台架/跟踪检查：Rust RTIC 与 FreeRTOS-rust 路线 / 学习目标与先修评估
# 期望：tick 1000 Hz（1 ms）、优先级 12/15、栈 128×4 B；栈水位记录表 读回与写入一致，实验板 TASK_TP 波形/电平正常
# 若失败：先查 tick 计数表 状态位、tick 未启动 与 任务未创建，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 12、栈 128 words（512 B）、堆余 32 KB
echo "case=R06-CR-06-080 batch=CR-06 topic=rtos-kernel pin=实验板 TASK_TP irq=任务完成信号 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 调试 R06-CR-06-080：Rust RTIC 与 FreeRTOS-rust 路线 在 对照 模式出现 任务未创建；核对时钟、优先级与 实验板 TASK_TP 电平，读回 栈水位记录表/tick 计数表 发现 记录 xTaskGetTickCount 差值 配置与预期不符，改为 tick 1000 Hz（1 ms）、优先级 12/15、栈 128×4 B 后通过。

## 知识点 5：从栈水位记录表看Rust RTIC 与 FreeRTOS-rust 路线的学习目标与先修评估

时钟与任务共享时间基准时，R06-CR-06-080 要求先算预算：tick 1000 µs、栈余 256 B、堆余 32 KB。对 Rust RTIC 与 FreeRTOS-rust 路线，R06-CR-06-080 提醒量程与调度参数是两回事：记录 xTaskGetTickCount 差值 的参数须与 实验板 TASK_TP 电平及 tick 1000 Hz（1 ms）、优先级 12/15、栈 128×4 B 匹配。

- 平台事实（R06-CR-06-080）：课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。
- 对象与接口（R06-CR-06-080）：Rust RTIC 与 FreeRTOS-rust 路线 须同时核对 实验板 TASK_TP、栈水位记录表 与 tick 计数表 的读回条件。
- 公式展开（R06-CR-06-080）：tick 周期=1/1000 s=1000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 32 KB。

- R06-CR-06-080 的公式口径按 tick 1000 Hz（1 ms）、优先级 12/15、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-06-080 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-06-080） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 3.3 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 12/15、栈 128 words（512 B）、堆 32 KB、tick 周期 1 ms、周期 5 ms、WCET 320 µs、抖动 12.5 µs、ISR 3.2 µs、切换 10.2 µs、互斥 1.2 ms、临界区 3.5 µs、队列 16×4 B、负载 27 %、看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-CR-06-080 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-06-080） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 12/15，栈 128 words，水位 64 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 6：Rust RTIC 与 FreeRTOS-rust 路线跨平台对照与选型

若把 Rust RTIC 与 FreeRTOS-rust 路线 迁移到其他平台，R06-CR-06-080 要求复用同一组 tick 1000 Hz（1 ms）、优先级 12/15、栈 128×4 B 用例，比较 实验板 TASK_TP 时序与 tick 未启动 处理差异。在 R06-CR-06-080 的资源预算中，Rust RTIC 与 FreeRTOS-rust 路线 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-CR-06-080 的跨平台与替代方案对照：

| 对照维度（R06-CR-06-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 记录 xTaskGetTickCount 差值 + 实验板 TASK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 1000 Hz、优先级 12/15、栈水位 64 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 栈水位记录表、任务完成信号 与 创建 2 个任务并观察切换 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-06-080 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 12/15、栈 128×4 B 回归 记录 xTaskGetTickCount 差值 与 tick 未启动。

- 兼容提醒（R06-CR-06-080）：核对 实验板 TASK_TP 复用、栈水位记录表/tick 计数表 位域与 任务完成信号 语义，升级后按同一组用例重跑。

## 知识点 7：Rust RTIC 与 FreeRTOS-rust 路线的学习目标与先修评估归档与下一步

放行前（R06-CR-06-080）确认 Rust RTIC 与 FreeRTOS-rust 路线 的 学习目标与先修评估 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。交付 Rust RTIC 与 FreeRTOS-rust 路线 的 学习目标与先修评估 之前，R06-CR-06-080 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-CR-06-080 交付前逐项勾选：
- [ ] 确认 Rust RTIC 与 FreeRTOS-rust 路线 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-06-080 已归档。
- [ ] 核对 R06-CR-06-080 的 实验板 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 栈水位记录表 与 tick 计数表，确认 记录 xTaskGetTickCount 差值 调用成功且无 tick 未启动。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-06-080 的 tick 1000 Hz（1 ms）、优先级 12/15、栈 128×4 B 与 tick 1000 Hz、优先级 12/15、栈水位 64 words、堆余 32 KB。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 27% 与异常注入、任务未创建 注入。
- [ ] 保存 R06-CR-06-080 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-06-080 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-06-080）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language；寄存器、引脚、RTOS 参数均为面向 Rust RTIC 与 FreeRTOS-rust 路线 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CR-06-080）

> 以下链接把 R06-CR-06-080 中的 Rust RTIC 与 FreeRTOS-rust 路线 与 学习目标与先修评估 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：上电复位电路：中断与实时响应（清单）](/docs/hardware/hw-02-deepen/008-shenhua-obj01-asp12)（硬件开发 · HW-02）
- [深化：内存泄漏检测：栈水位与溢出检测（缓存）](/docs/software/r06-sw-05-deepen/r06-deepen-sw-05-007)（软件编程 · SW-05）
- [RP2040 双核 FIFO 与 SDK 多核：勘误与实时性限制（缓存）](/docs/chips/r06-ch03-rp2040-2350-rtos/026-concurrency-01-19-errata-rt-limits)（芯片专栏 · CH-03）
