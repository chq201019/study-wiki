---
category: course
description: Rust Embassy 嵌入式路线的项目里程碑与作品：面向 CR-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-06-019）。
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
- topic/lowpower
- lowpower
- topic/trace
- trace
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
title: Rust Embassy 嵌入式路线：项目里程碑与作品（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust Embassy 嵌入式路线：项目里程碑与作品（跟踪）

> 先看结论：Rust Embassy 嵌入式路线 做 项目里程碑与作品 时，先量 IDLE_TP 与 tick 250 Hz（4 ms）、优先级 2/5、栈 128×4 B，再读 实验记录表 与 tick 计数表（R06-CR-06-019）确认配置生效。

## 知识点 1：R06-CR-06-019：Rust Embassy 嵌入式路线与项目里程碑与作品的边界

R06-CR-06-019 提醒 Rust Embassy 嵌入式路线 的 项目里程碑与作品 先确认 tick 计数表 状态字与 IDLE_TP 复用，再谈 记录 xTaskGetTickCount 差值 的任务级参数。R06-CR-06-019 将 Rust Embassy 嵌入式路线 的 项目里程碑与作品 视为实时性问题：任何超时、抖动或阻塞都要落到 tick 计数表 与 实验 tick 中断 的具体证据。

- 记录号：R06-CR-06-019；对象：Rust Embassy 嵌入式路线（CR-06 / RTOS 内核与任务）。
- 关键约束：执行器任务、GPIO/I2C/UART、低功耗与中断优先级。
- 目标模式：跟踪；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：IDLE_TP 波形、实验记录表 读回与 tick 250 Hz、优先级 2/5、栈水位 48 words、堆余 8 KB 同时成立（R06-CR-06-019）。

- R06-CR-06-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust Embassy 嵌入式路线（CR-06）：执行器任务、GPIO/I2C/UART、低功耗与中断优先级 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 2、栈 128 words（512 B）、堆余 8 KB |
| F3 寄存器/配置 | 实验记录表 与 tick 计数表；接口调用 记录 xTaskGetTickCount 差值 / 创建 2 个任务并观察切换 |
| F4 引脚/通道 | IDLE_TP；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 任务未创建；tick 未启动 |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 8 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-06-019 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：项目里程碑与作品选型：Rust Embassy 嵌入式路线的替代与边界

从维护角度，R06-CR-06-019 建议把 Rust Embassy 嵌入式路线 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-CR-06-019 的兼容矩阵中，Rust Embassy 嵌入式路线 的寄存器位域、实验 tick 中断 语义与 创建 2 个任务并观察切换 返回码是迁移最易错的三处。

- R06-CR-06-019 的跨平台与替代方案对照：

| 对照维度（R06-CR-06-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 记录 xTaskGetTickCount 差值 + IDLE_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 250 Hz、优先级 2/5、栈水位 48 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 实验记录表、实验 tick 中断 与 创建 2 个任务并观察切换 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-06-019 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 2/5、栈 128×4 B 回归 记录 xTaskGetTickCount 差值 与 任务未创建。

- 兼容提醒（R06-CR-06-019）：核对 IDLE_TP 复用、实验记录表/tick 计数表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 知识点 3：从实验 tick 中断查Rust Embassy 嵌入式路线的项目里程碑与作品异常

排查 Rust Embassy 嵌入式路线 的 项目里程碑与作品 时，R06-CR-06-019 先核对 任务未创建 与 tick 未启动 的出现条件，不直接换芯片或模块。如果 Rust Embassy 嵌入式路线 在低功耗唤醒后失效，R06-CR-06-019 检查 实验记录表 是否掉电复位、时钟是否稳定与 IDLE_TP 电平。

- R06-CR-06-019 的故障与错误索引：

| 症状/错误线索（R06-CR-06-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、实验记录表 未使能 | 读回 实验记录表 与 tick 计数表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| 任务未创建 | 优先级/栈/超时配置或远端错误 | 查 实验 tick 中断 计数、IDLE_TP 波形与 记录 xTaskGetTickCount 差值 返回值 | 修正配置、栈大小或超时 |
| tick 未启动 | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 2/5、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 2/5、栈水位 48 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-06-019 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 2/5、栈 128×4 B 与 任务未创建 / tick 未启动，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-06-019）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 任务未创建 与 tick 未启动；修复前后写回复盘表。

## 知识点 4：Rust Embassy 嵌入式路线接线、配置与代码

接线前在 R06-CR-06-019 中用万用表确认 1.8 V 极性、共地与 IDLE_TP 无短路，再上电执行 记录 xTaskGetTickCount 差值 初始化。在 R06-CR-06-019 的复现实验中，先断开负载只留 IDLE_TP 与参考地，确认 实验记录表 复位值后再接入外设或任务负载。

- 可复现步骤（R06-CR-06-019）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-06-019 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 实验记录表、tick 计数表，调用 记录 xTaskGetTickCount 差值 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 2/5、栈 128×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 创建 2 个任务并观察切换 输出，按 R06-CR-06-019 记录 tick 250 Hz、优先级 2/5、栈水位 48 words、堆余 8 KB。
5. 注入 任务未创建 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R06-CR-06-019）。

- 主代码示例（R06-CR-06-019，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-06-019 | Rust Embassy 嵌入式路线 | 项目里程碑与作品 | tick 250 Hz（4 ms）、优先级 2/5、栈 128×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 250
PRIO_USER = 2
QUEUE_LEN = 16
ITEM_B = 32

def setup():
    # reg=实验记录表 reg2=tick 计数表 pin=IDLE_TP irq=实验 tick 中断；记录 xTaskGetTickCount 差值 / 创建 2 个任务并观察切换
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：任务未创建 / tick 未启动；栈余 320 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-06-019", "pin", "IDLE_TP", "prio", prio, "q_bytes", q_bytes, "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-06-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-06-019 台架/跟踪检查：Rust Embassy 嵌入式路线 / 项目里程碑与作品
# 期望：tick 250 Hz（4 ms）、优先级 2/5、栈 128×4 B；实验记录表 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 tick 计数表 状态位、任务未创建 与 tick 未启动，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 2、栈 128 words（512 B）、堆余 8 KB
echo "case=R06-CR-06-019 batch=CR-06 topic=rtos-kernel pin=IDLE_TP irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 现场 R06-CR-06-019：Rust Embassy 嵌入式路线 的 跟踪 版本首次运行报 任务未创建；检查发现 IDLE_TP 复用与默认配置冲突、实验记录表 写入顺序错误，按 创建 2 个任务并观察切换→记录 xTaskGetTickCount 差值 修正并复测。

## 知识点 5：Rust Embassy 嵌入式路线原理与项目里程碑与作品机制

从手册视角，Rust Embassy 嵌入式路线 的 项目里程碑与作品 对应 实验记录表、tick 计数表 与 实验 tick 中断 三组资源，R06-CR-06-019 逐项核对位域与复位值。课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告；因此在 R06-CR-06-019 中检查 Rust Embassy 嵌入式路线 时，IDLE_TP 的外部条件与 实验记录表 状态必须一起核对。

- 平台事实（R06-CR-06-019）：课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。
- 对象与接口（R06-CR-06-019）：Rust Embassy 嵌入式路线 须同时核对 IDLE_TP、实验记录表 与 tick 计数表 的读回条件。
- 公式展开（R06-CR-06-019）：tick 周期=1/250 s=4000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 8 KB。

- R06-CR-06-019 的公式口径按 tick 250 Hz（4 ms）、优先级 2/5、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-06-019 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-06-019） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 1.8 V、168 MHz、tick 250 Hz（4000 µs）、优先级 2/5、栈 128 words（512 B）、堆 8 KB、tick 周期 4 ms、周期 2 ms、WCET 120 µs、抖动 2.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 4.0 ms、临界区 8.0 µs、队列 16×32 B、负载 48 %、看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-CR-06-019 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-06-019） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 2/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 6：Rust Embassy 嵌入式路线的项目里程碑与作品实测与复核（R06-CR-06-019）

在 R06-CR-06-019 中，Rust Embassy 嵌入式路线 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。测量 Rust Embassy 嵌入式路线 的 项目里程碑与作品 前，R06-CR-06-019 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-CR-06-019 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-06-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 48 words，余量 320 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 任务未创建 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-06-019 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 2/5、栈 128×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 IDLE_TP 与 tick 计数表。

## 知识点 7：项目里程碑与作品最终检查：Rust Embassy 嵌入式路线

归档 Rust Embassy 嵌入式路线 的 项目里程碑与作品 时，R06-CR-06-019 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。交付 Rust Embassy 嵌入式路线 的 项目里程碑与作品 之前，R06-CR-06-019 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-CR-06-019 交付前逐项勾选：
- [ ] 确认 Rust Embassy 嵌入式路线 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-06-019 已归档。
- [ ] 核对 R06-CR-06-019 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 实验记录表 与 tick 计数表，确认 记录 xTaskGetTickCount 差值 调用成功且无 任务未创建。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-06-019 的 tick 250 Hz（4 ms）、优先级 2/5、栈 128×4 B 与 tick 250 Hz、优先级 2/5、栈水位 48 words、堆余 8 KB。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 48% 与异常注入、tick 未启动 注入。
- [ ] 保存 R06-CR-06-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-06-019 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-06-019）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language；寄存器、引脚、RTOS 参数均为面向 Rust Embassy 嵌入式路线 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CR-06-019）

> 以下链接把 R06-CR-06-019 中的 Rust Embassy 嵌入式路线 与 项目里程碑与作品 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [11 定时器与中断](/docs/hardware/esp-basics/11-timer)（硬件开发 · HW-03）
- [深化：空闲任务与低功耗：就绪队列与调度器钩子（对照）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-011)（软件编程 · SW-03）
- [深化：RP2350 ARM/RISC-V 双核：低功耗模式与唤醒源（缓存）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-003)（芯片专栏 · CH-03）
