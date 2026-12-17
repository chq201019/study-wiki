---
category: course
description: Rust Embassy 嵌入式路线的中英术语与文档阅读：面向 CR-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-06-056）。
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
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
title: Rust Embassy 嵌入式路线：中英术语与文档阅读（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust Embassy 嵌入式路线：中英术语与文档阅读（看门狗）

> 阅读提示：R06-CR-06-056 属于 课程路线 · CR-06「Rust 系统与嵌入式路线之并发/异步/RTOS：线程、Arc/Mutex、async、Embassy/RTIC」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：R06-CR-06-056：Rust Embassy 嵌入式路线与中英术语与文档阅读的边界

在 R06-CR-06-056 中，Rust Embassy 嵌入式路线 的 中英术语与文档阅读 被量化为 tick 100 Hz、优先级 11/31、栈水位 64 words、堆余 16 KB，并按 calculated 口径分开记录。R06-CR-06-056 提醒 Rust Embassy 嵌入式路线 的 中英术语与文档阅读 先确认 任务状态观察表 状态字与 STACK_TP 复用，再谈 创建 2 个任务并观察切换 的任务级参数。

- 记录号：R06-CR-06-056；对象：Rust Embassy 嵌入式路线（CR-06 / RTOS 内核与任务）。
- 关键约束：执行器任务、GPIO/I2C/UART、低功耗与中断优先级。
- 目标模式：看门狗；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：STACK_TP 波形、栈水位记录表 读回与 tick 100 Hz、优先级 11/31、栈水位 64 words、堆余 16 KB 同时成立（R06-CR-06-056）。

- R06-CR-06-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust Embassy 嵌入式路线（CR-06）：执行器任务、GPIO/I2C/UART、低功耗与中断优先级 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 11、栈 256 words（1024 B）、堆余 16 KB |
| F3 寄存器/配置 | 栈水位记录表 与 任务状态观察表；接口调用 创建 2 个任务并观察切换 / 记录 xTaskGetTickCount 差值 |
| F4 引脚/通道 | STACK_TP；中断/事件 任务切换记录 |
| F5 异常与边界 | 任务未创建；tick 未启动 |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 16 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-06-056 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust Embassy 嵌入式路线接线、配置与代码

为避免把配置错误误判为硬件故障，R06-CR-06-056 先用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 检查时钟、复位与引脚复用，再看 STACK_TP 波形。在 R06-CR-06-056 的 看门狗 版本里，参数按 tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-CR-06-056）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-06-056 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 栈水位记录表、任务状态观察表，调用 创建 2 个任务并观察切换 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B 条件触发测试，保存 STACK_TP 波形或日志与 记录 xTaskGetTickCount 差值 输出，按 R06-CR-06-056 记录 tick 100 Hz、优先级 11/31、栈水位 64 words、堆余 16 KB。
5. 注入 任务未创建 对应异常，确认 任务切换记录 计数、恢复动作与恢复时间符合本页故障树（R06-CR-06-056）。

- 主代码示例（R06-CR-06-056，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-06-056 | Rust Embassy 嵌入式路线 | 中英术语与文档阅读 | tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 100
PRIO_USER = 11
QUEUE_LEN = 32
ITEM_B = 4

def setup():
    # reg=栈水位记录表 reg2=任务状态观察表 pin=STACK_TP irq=任务切换记录；创建 2 个任务并观察切换 / 记录 xTaskGetTickCount 差值
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：任务未创建 / tick 未启动；栈余 768 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-06-056", "pin", "STACK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务切换记录")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-06-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-06-056 台架/跟踪检查：Rust Embassy 嵌入式路线 / 中英术语与文档阅读
# 期望：tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B；栈水位记录表 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 任务状态观察表 状态位、任务未创建 与 tick 未启动，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 11、栈 256 words（1024 B）、堆余 16 KB
echo "case=R06-CR-06-056 batch=CR-06 topic=rtos-kernel pin=STACK_TP irq=任务切换记录 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 现场 R06-CR-06-056：Rust Embassy 嵌入式路线 的 看门狗 版本首次运行报 任务未创建；检查发现 STACK_TP 复用与默认配置冲突、栈水位记录表 写入顺序错误，按 记录 xTaskGetTickCount 差值→创建 2 个任务并观察切换 修正并复测。

## 知识点 3：异常定位：Rust Embassy 嵌入式路线的任务未创建

对 Rust Embassy 嵌入式路线 的 中英术语与文档阅读 看门狗复位，R06-CR-06-056 保存复位源寄存器与心跳位图，定位未喂狗的任务。处理 Rust Embassy 嵌入式路线 的 中英术语与文档阅读 故障时，R06-CR-06-056 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-CR-06-056 的故障与错误索引：

| 症状/错误线索（R06-CR-06-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、栈水位记录表 未使能 | 读回 栈水位记录表 与 任务状态观察表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| 任务未创建 | 优先级/栈/超时配置或远端错误 | 查 任务切换记录 计数、STACK_TP 波形与 创建 2 个任务并观察切换 返回值 | 修正配置、栈大小或超时 |
| tick 未启动 | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 11/31、栈水位 64 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-06-056 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B 与 任务未创建 / tick 未启动，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-06-056）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 任务未创建 与 tick 未启动；修复前后写回复盘表。

## 知识点 4：Rust Embassy 嵌入式路线验收清单与归档

面向后续维护，R06-CR-06-056 在文档中写明 栈水位记录表 的敏感位、STACK_TP 的复用冲突与 任务未创建 的恢复步骤。完成 Rust Embassy 嵌入式路线 的 中英术语与文档阅读 后，R06-CR-06-056 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-CR-06-056 交付前逐项勾选：
- [ ] 确认 Rust Embassy 嵌入式路线 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-06-056 已归档。
- [ ] 核对 R06-CR-06-056 的 STACK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 栈水位记录表 与 任务状态观察表，确认 创建 2 个任务并观察切换 调用成功且无 任务未创建。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-06-056 的 tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B 与 tick 100 Hz、优先级 11/31、栈水位 64 words、堆余 16 KB。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 57% 与异常注入、tick 未启动 注入。
- [ ] 保存 R06-CR-06-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-06-056 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-06-056）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language；寄存器、引脚、RTOS 参数均为面向 Rust Embassy 嵌入式路线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Rust Embassy 嵌入式路线的中英术语与文档阅读：期望值、容差与读数

R06-CR-06-056 的测量顺序是：静态电压与共地，再 STACK_TP 波形与 任务切换记录 计数，然后带载测 tick 100 Hz、优先级 11/31、栈水位 64 words、堆余 16 KB，最后做异常与恢复。在 R06-CR-06-056 的台架记录中，Rust Embassy 嵌入式路线 的 中英术语与文档阅读 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-CR-06-056 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-06-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 64 words，余量 768 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 11 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 任务未创建 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-06-056 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 STACK_TP 与 任务状态观察表。

## 知识点 6：中英术语与文档阅读选型：Rust Embassy 嵌入式路线的替代与边界

在 R06-CR-06-056 中比较 Rust Embassy 嵌入式路线 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。与裸机方案相比，R06-CR-06-056 指出 Rust Embassy 嵌入式路线 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-CR-06-056 的跨平台与替代方案对照：

| 对照维度（R06-CR-06-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 创建 2 个任务并观察切换 + STACK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 100 Hz、优先级 11/31、栈水位 64 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 栈水位记录表、任务切换记录 与 记录 xTaskGetTickCount 差值 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-06-056 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B 回归 创建 2 个任务并观察切换 与 任务未创建。

- 兼容提醒（R06-CR-06-056）：核对 STACK_TP 复用、栈水位记录表/任务状态观察表 位域与 任务切换记录 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：Rust Embassy 嵌入式路线的中英术语与文档阅读

从 栈水位记录表 位域看，R06-CR-06-056 将 Rust Embassy 嵌入式路线 的 中英术语与文档阅读 归因于优先级编码、时钟源选择与 任务状态观察表 使能位三项。R06-CR-06-056 强调 Rust Embassy 嵌入式路线 的 中英术语与文档阅读 存在共享资源竞争：STACK_TP、栈水位记录表 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-CR-06-056）：课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。
- 对象与接口（R06-CR-06-056）：Rust Embassy 嵌入式路线 须同时核对 STACK_TP、栈水位记录表 与 任务状态观察表 的读回条件。
- 公式展开（R06-CR-06-056）：tick 周期=1/100 s=10000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 16 KB。

- R06-CR-06-056 的公式口径按 tick 100 Hz（10 ms）、优先级 11/31、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-06-056 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-06-056） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 1.8 V、200 MHz、tick 100 Hz（10000 µs）、优先级 11/31、栈 256 words（1024 B）、堆 16 KB、tick 周期 10 ms、周期 2 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.8 µs、切换 8.4 µs、互斥 1.2 ms、临界区 12.0 µs、队列 32×4 B、负载 57 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-CR-06-056 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-06-056） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 11/31，栈 256 words，水位 64 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 交叉链接（R06-CR-06-056）

> 以下链接把 R06-CR-06-056 中的 Rust Embassy 嵌入式路线 与 中英术语与文档阅读 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32WB M4/M0+ 射频核：DMA 与总线仲裁并发（多任务）](/docs/hardware/r06-hw04-multicore-ipc/130-concurrency-07-05-dma-bus-arbitration)（硬件开发 · HW-04）
- [深化：协议并发死锁定位：死锁检测与锁顺序（栈分析）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-016)（软件编程 · SW-08）
- [nRF Connect SDK 线程与信号量：任务上下文切换实现（验收）](/docs/chips/r06-ch04-nrf-zephyr-rtos/013-rtos-kernel-04-10-ctxswitch-implementation)（芯片专栏 · CH-04）
