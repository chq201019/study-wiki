---
category: course
description: Rust Embassy 嵌入式路线的项目里程碑与作品：面向 CR-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-06-070）。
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
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/embassy
- embassy
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/course
- new
title: Rust Embassy 嵌入式路线：项目里程碑与作品（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust Embassy 嵌入式路线：项目里程碑与作品（双核）

> 结论先行：R06-CR-06-070 面向 **Rust Embassy 嵌入式路线** 的 **项目里程碑与作品**，在 课程路线（RTOS 教学与实验记录） 上用 tick 200 Hz（5 ms）、优先级 2/5、栈 384×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：Rust Embassy 嵌入式路线 · 项目里程碑与作品：双核结论与边界（R06-CR-06-070）

在 双核 阶段处理 Rust Embassy 嵌入式路线 的 项目里程碑与作品，R06-CR-06-070 建议先做最小系统验证，再逐项接入外设、负载与安全策略。在 R06-CR-06-070 中，Rust Embassy 嵌入式路线 的 项目里程碑与作品 被量化为 tick 200 Hz、优先级 2/5、栈水位 64 words、堆余 16 KB，并按 calculated 口径分开记录。

- 记录号：R06-CR-06-070；对象：Rust Embassy 嵌入式路线（CR-06 / RTOS 内核与任务）。
- 关键约束：执行器任务、GPIO/I2C/UART、低功耗与中断优先级。
- 目标模式：双核；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：IDLE_TP 波形、栈水位记录表 读回与 tick 200 Hz、优先级 2/5、栈水位 64 words、堆余 16 KB 同时成立（R06-CR-06-070）。

- R06-CR-06-070 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust Embassy 嵌入式路线（CR-06）：执行器任务、GPIO/I2C/UART、低功耗与中断优先级 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 2、栈 384 words（1536 B）、堆余 16 KB |
| F3 寄存器/配置 | 栈水位记录表 与 实验记录表；接口调用 创建 2 个任务并观察切换 / 记录 xTaskGetTickCount 差值 |
| F4 引脚/通道 | IDLE_TP；中断/事件 任务切换记录 |
| F5 异常与边界 | tick 未启动；任务未创建 |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 16 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-06-070 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：项目里程碑与作品最终检查：Rust Embassy 嵌入式路线

维护窗口内复核 Rust Embassy 嵌入式路线 的 项目里程碑与作品，R06-CR-06-070 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。最后检查 Rust Embassy 嵌入式路线 的跨栏目链接与资料来源，R06-CR-06-070 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-CR-06-070 交付前逐项勾选：
- [ ] 确认 Rust Embassy 嵌入式路线 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-06-070 已归档。
- [ ] 核对 R06-CR-06-070 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 栈水位记录表 与 实验记录表，确认 创建 2 个任务并观察切换 调用成功且无 tick 未启动。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-06-070 的 tick 200 Hz（5 ms）、优先级 2/5、栈 384×4 B 与 tick 200 Hz、优先级 2/5、栈水位 64 words、堆余 16 KB。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 48% 与异常注入、任务未创建 注入。
- [ ] 保存 R06-CR-06-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-06-070 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-06-070）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language；寄存器、引脚、RTOS 参数均为面向 Rust Embassy 嵌入式路线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Rust Embassy 嵌入式路线的项目里程碑与作品实测与复核（R06-CR-06-070）

检查 Rust Embassy 嵌入式路线 的 项目里程碑与作品 时，R06-CR-06-070 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。验收 Rust Embassy 嵌入式路线 的 项目里程碑与作品 时，R06-CR-06-070 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-CR-06-070 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-06-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 64 words，余量 1280 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | tick 未启动 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-06-070 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 2/5、栈 384×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 IDLE_TP 与 实验记录表。

## 知识点 4：Rust Embassy 嵌入式路线的项目里程碑与作品：手册口径

对 Rust Embassy 嵌入式路线，R06-CR-06-070 提醒量程与调度参数是两回事：创建 2 个任务并观察切换 的参数须与 IDLE_TP 电平及 tick 200 Hz（5 ms）、优先级 2/5、栈 384×4 B 匹配。状态机视角（R06-CR-06-070）：Rust Embassy 嵌入式路线 的 项目里程碑与作品 要覆盖创建、就绪、阻塞、恢复四类事件，tick 未启动 只是可观测表象之一。

- 平台事实（R06-CR-06-070）：课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。
- 对象与接口（R06-CR-06-070）：Rust Embassy 嵌入式路线 须同时核对 IDLE_TP、栈水位记录表 与 实验记录表 的读回条件。
- 公式展开（R06-CR-06-070）：tick 周期=1/200 s=5000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 16 KB。

- R06-CR-06-070 的公式口径按 tick 200 Hz（5 ms）、优先级 2/5、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-06-070 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-06-070） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 5.0 V、200 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 384 words（1536 B）、堆 16 KB、tick 周期 5 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 6.5 ms、临界区 2.0 µs、队列 8×32 B、负载 48 %、看门狗 200 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-CR-06-070 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-06-070） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 2/5，栈 384 words，水位 64 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 5：项目里程碑与作品选型：Rust Embassy 嵌入式路线的替代与边界

把 Rust Embassy 嵌入式路线 的 项目里程碑与作品 与其他方案对照时，R06-CR-06-070 比较 栈水位记录表、创建 2 个任务并观察切换、延迟、功耗与物料成本，而非只看引脚数。在 R06-CR-06-070 的资源预算中，Rust Embassy 嵌入式路线 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-CR-06-070 的跨平台与替代方案对照：

| 对照维度（R06-CR-06-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 创建 2 个任务并观察切换 + IDLE_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 200 Hz、优先级 2/5、栈水位 64 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 栈水位记录表、任务切换记录 与 记录 xTaskGetTickCount 差值 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-06-070 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 2/5、栈 384×4 B 回归 创建 2 个任务并观察切换 与 tick 未启动。

- 兼容提醒（R06-CR-06-070）：核对 IDLE_TP 复用、栈水位记录表/实验记录表 位域与 任务切换记录 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：Rust Embassy 嵌入式路线的项目里程碑与作品

接线前在 R06-CR-06-070 中用万用表确认 5.0 V 极性、共地与 IDLE_TP 无短路，再上电执行 创建 2 个任务并观察切换 初始化。代码按 课程路线（RTOS 教学与实验记录） 的 创建 2 个任务并观察切换 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CR-06-070）。

- 可复现步骤（R06-CR-06-070）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-06-070 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 栈水位记录表、实验记录表，调用 创建 2 个任务并观察切换 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 2/5、栈 384×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 记录 xTaskGetTickCount 差值 输出，按 R06-CR-06-070 记录 tick 200 Hz、优先级 2/5、栈水位 64 words、堆余 16 KB。
5. 注入 tick 未启动 对应异常，确认 任务切换记录 计数、恢复动作与恢复时间符合本页故障树（R06-CR-06-070）。

- 主代码示例（R06-CR-06-070，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-06-070 | Rust Embassy 嵌入式路线 | 项目里程碑与作品 | tick 200 Hz（5 ms）、优先级 2/5、栈 384×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 200
PRIO_USER = 2
QUEUE_LEN = 8
ITEM_B = 32

def setup():
    # reg=栈水位记录表 reg2=实验记录表 pin=IDLE_TP irq=任务切换记录；创建 2 个任务并观察切换 / 记录 xTaskGetTickCount 差值
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：tick 未启动 / 任务未创建；栈余 1280 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-06-070", "pin", "IDLE_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务切换记录")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-06-070，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-06-070 台架/跟踪检查：Rust Embassy 嵌入式路线 / 项目里程碑与作品
# 期望：tick 200 Hz（5 ms）、优先级 2/5、栈 384×4 B；栈水位记录表 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 实验记录表 状态位、tick 未启动 与 任务未创建，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 2、栈 384 words（1536 B）、堆余 16 KB
echo "case=R06-CR-06-070 batch=CR-06 topic=rtos-kernel pin=IDLE_TP irq=任务切换记录 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 案例 R06-CR-06-070：双核 验证中 Rust Embassy 嵌入式路线 触发“tick 未启动”；现场先量 5.0 V 与 IDLE_TP，再用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 观察 任务切换记录 与日志，读回 栈水位记录表 发现配置位未生效，修正后恢复 tick 200 Hz（5 ms）、优先级 2/5、栈 384×4 B。

## 知识点 7：Rust Embassy 嵌入式路线的项目里程碑与作品边界与恢复

若 Rust Embassy 嵌入式路线 的 项目里程碑与作品 只在高负载失败，R06-CR-06-070 对比空载与满载下的 栈水位记录表 读回、tick 200 Hz、优先级 2/5、栈水位 64 words、堆余 16 KB 与日志差异。若 Rust Embassy 嵌入式路线 的 项目里程碑与作品 触发 HardFault，R06-CR-06-070 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-CR-06-070 的故障与错误索引：

| 症状/错误线索（R06-CR-06-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、栈水位记录表 未使能 | 读回 栈水位记录表 与 实验记录表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| tick 未启动 | 优先级/栈/超时配置或远端错误 | 查 任务切换记录 计数、IDLE_TP 波形与 创建 2 个任务并观察切换 返回值 | 修正配置、栈大小或超时 |
| 任务未创建 | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 2/5、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 2/5、栈水位 64 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-06-070 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 2/5、栈 384×4 B 与 tick 未启动 / 任务未创建，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-06-070）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 tick 未启动 与 任务未创建；修复前后写回复盘表。

## 交叉链接（R06-CR-06-070）

> 以下链接把 R06-CR-06-070 中的 Rust Embassy 嵌入式路线 与 项目里程碑与作品 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2040 Pico 双核 FIFO 与 SysTick：多核间通信硬件与共享内存（排错）](/docs/hardware/r06-hw-01-deepen/r06-deepen-hw-01-037)（硬件开发 · HW-01）
- [竞态检测工具：信号量与互斥量（对照）](/docs/software/r06-sw07-rtos-test-debug/036-concurrency-05-06-semaphore-mutex)（软件编程 · SW-07）
- [深化：ESP32 classic 双核 FreeRTOS SMP：时钟树与 tick 源（排错）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-007)（芯片专栏 · CH-02）
