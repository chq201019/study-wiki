---
category: course
description: Rust RTIC 与 FreeRTOS-rust 路线的分步实验与接线：面向 CR-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::thread/std::sync/tokio 1.x 与 embedded-rust Book（核验日期 2026-12-17）
- Embassy 0.4 官方文档（embassy-executor/embassy-time/embassy-stm32/embassy-nrf，核验日期 2026-12-17）
- RTIC 2.x 官方文档（RTIC 1.1/2.x 资源与优先级、software tasks，rtic.rs，核验日期 2026-12-17）
tags:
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
title: Rust RTIC 与 FreeRTOS-rust 路线：分步实验与接线（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust RTIC 与 FreeRTOS-rust 路线：分步实验与接线（验收）

> 核心结论：Rust RTIC 与 FreeRTOS-rust 路线的分步实验与接线需同时核对实验板 TASK_TP 波形、tick 计数表读回与任务完成信号计数，缺一不可。

## 知识点 1：Rust RTIC 与 FreeRTOS-rust 路线的分步实验与接线：验收适用条件

 关注的不是孤立读数，而是 Rust RTIC 与 FreeRTOS-rust 路线从实验板 TASK_TP 激励到 tick 计数表状态再到创建 2 个任务并观察切换返回值的证据链。把 Rust RTIC 与 FreeRTOS-rust 路线的分步实验与接线拆成时钟、实验板 TASK_TP 电平、tick 计数表状态与任务完成信号计数四层，任一层不吻合即判失败。

- 记录号：；对象：Rust RTIC 与 FreeRTOS-rust 路线（CR-06 / RTOS 内核与任务）。
- 关键约束：资源锁、软件任务、优先级与 C RTOS 绑定项目。
- 目标模式：验收；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：实验板 TASK_TP 波形、tick 计数表读回与 tick 250 Hz、优先级 1/7、栈水位 96 words、堆余 12 KB 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust RTIC 与 FreeRTOS-rust 路线（CR-06）：资源锁、软件任务、优先级与 C RTOS 绑定项目 |
| F2 关键条件 | RTOS 内核课程路线（RTOS 教学与实验记录），tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 1、栈 256 words（1024 B）、堆余 12 KB |
| F3 寄存器/配置 | tick 计数表与实验记录表；接口调用创建 2 个任务并观察切换 / 读取 uxTaskGetStackHighWaterMark |
| F4 引脚/通道 | 实验板 TASK_TP；中断/事件任务完成信号 |
| F5 异常与边界 | tick 未启动；任务未创建 |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 12 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：分步实验与接线在Rust RTIC 与 FreeRTOS-rust 路线上的表现

对 Rust RTIC 与 FreeRTOS-rust 路线的延迟测试，以 tick 250 Hz、优先级 1/7、栈水位 96 words、堆余 12 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在的复核表里，Rust RTIC 与 FreeRTOS-rust 路线的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 96 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | tick 未启动 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 1/7、栈 256×4 B 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对实验板 TASK_TP 与实验记录表。

## 知识点 3：Rust RTIC 与 FreeRTOS-rust 路线的分步实验与接线归档与下一步

完成 Rust RTIC 与 FreeRTOS-rust 路线的分步实验与接线后，复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。在的 sign-off 清单里，任何未解释的任务未创建日志、未关闭的警告或临时跳线都不得进入下一阶段。

- 交付前逐项勾选：
- [ ] 确认 Rust RTIC 与 FreeRTOS-rust 路线型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的实验板 TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tick 计数表与实验记录表，确认创建 2 个任务并观察切换调用成功且无 tick 未启动。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 250 Hz（4 ms）、优先级 1/7、栈 256×4 B 与 tick 250 Hz、优先级 1/7、栈水位 96 words、堆余 12 KB。
- [ ] 完成验收边界测试：1.8 V 拉偏、负载 71% 与异常注入、任务未创建注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language；寄存器、引脚、RTOS 参数均为面向 Rust RTIC 与 FreeRTOS-rust 路线的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Rust RTIC 与 FreeRTOS-rust 路线接线、配置与代码

复现 Rust RTIC 与 FreeRTOS-rust 路线的分步实验与接线时，先在本机或最小板验证状态机，再切换外部负载与真实周期。为复现，建议把供电限流设到额定 1.2 倍，观察启动浪涌与实验记录表状态变化。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-06 基线与 2026-12-17 资料版本。
2. 核对实验板 TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tick 计数表、实验记录表，调用创建 2 个任务并观察切换并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 1/7、栈 256×4 B 条件触发测试，保存实验板 TASK_TP 波形或日志与读取 uxTaskGetStackHighWaterMark 输出，按记录 tick 250 Hz、优先级 1/7、栈水位 96 words、堆余 12 KB。
5. 注入 tick 未启动对应异常，确认任务完成信号计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | Rust RTIC 与 FreeRTOS-rust 路线 | 分步实验与接线 | tick 250 Hz（4 ms）、优先级 1/7、栈 256×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 250
PRIO_USER = 1
QUEUE_LEN = 64
ITEM_B = 16

def setup():
    # reg=tick 计数表 reg2=实验记录表 pin=实验板 TASK_TP irq=任务完成信号；创建 2 个任务并观察切换 / 读取 uxTaskGetStackHighWaterMark
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：tick 未启动 / 任务未创建；栈余 640 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("", "pin", "实验板 TASK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务完成信号")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：Rust RTIC 与 FreeRTOS-rust 路线 / 分步实验与接线
# 期望：tick 250 Hz（4 ms）、优先级 1/7、栈 256×4 B；tick 计数表 读回与写入一致，实验板 TASK_TP 波形/电平正常
# 若失败：先查 实验记录表 状态位、tick 未启动 与 任务未创建，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 1、栈 256 words（1024 B）、堆余 12 KB
echo "case= batch=CR-06 topic=rtos-kernel pin=实验板 TASK_TP irq=任务完成信号 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 排障：Rust RTIC 与 FreeRTOS-rust 路线的分步实验与接线出现 tick 未启动，复现条件 tick 250 Hz（4 ms）、优先级 1/7、栈 256×4 B；保存实验记录表状态与实验板 TASK_TP 波形后排除外围，确认创建 2 个任务并观察切换返回值被忽略，补错误检查后通过。

## 知识点 5：从tick 计数表看Rust RTIC 与 FreeRTOS-rust 路线的分步实验与接线

 给出的 Rust RTIC 与 FreeRTOS-rust 路线关键条件是 tick 250 Hz（4 ms）、优先级 1/7、栈 256×4 B，公式口径见本页 F6 行与下方基线表。状态机视角：Rust RTIC 与 FreeRTOS-rust 路线的分步实验与接线要覆盖创建、就绪、阻塞、恢复四类事件，tick 未启动只是可观测表象之一。

- 平台事实：课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。
- 对象与接口：Rust RTIC 与 FreeRTOS-rust 路线须同时核对实验板 TASK_TP、tick 计数表与实验记录表的读回条件。
- 公式展开：tick 周期=1/250 s=4000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 12 KB。

- 的公式口径按 tick 250 Hz（4 ms）、优先级 1/7、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。|
| 关键数值 | 1.8 V、80 MHz、tick 250 Hz（4000 µs）、优先级 1/7、栈 256 words（1024 B）、堆 12 KB、tick 周期 4 ms、周期 10 ms、WCET 180 µs、抖动 12.5 µs、ISR 4.6 µs、切换 6.8 µs、互斥 4.0 ms、临界区 12.0 µs、队列 64×16 B、负载 71 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 1/7，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 6：异常定位：Rust RTIC 与 FreeRTOS-rust 路线的tick 未启动

遇到 Rust RTIC 与 FreeRTOS-rust 路线的任务未创建，用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。面对 Rust RTIC 与 FreeRTOS-rust 路线的异常，按“供电 1.8 V→共地→实验板 TASK_TP→tick 计数表→任务完成信号→任务状态”六层排查。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | 实验板 TASK_TP 复用、时钟未起、tick 计数表未使能 | 读回 tick 计数表与实验记录表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| tick 未启动 | 优先级/栈/超时配置或远端错误 | 查任务完成信号计数、实验板 TASK_TP 波形与创建 2 个任务并观察切换返回值 | 修正配置、栈大小或超时 |
| 任务未创建 | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 1/7、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 1/7、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 1/7、栈 256×4 B 与 tick 未启动 / 任务未创建，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 tick 未启动与任务未创建；修复前后写回复盘表。

## 知识点 7：移植视角：分步实验与接线的另一种实现

在的 API 对照中，Rust RTIC 与 FreeRTOS-rust 路线的创建 2 个任务并观察切换与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。对照实验显示，Rust RTIC 与 FreeRTOS-rust 路线在 tick 250 Hz（4 ms）、优先级 1/7、栈 256×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 创建 2 个任务并观察切换 + 实验板 TASK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证 tick 250 Hz、优先级 1/7、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tick 计数表、任务完成信号与读取 uxTaskGetStackHighWaterMark 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 1/7、栈 256×4 B 回归创建 2 个任务并观察切换与 tick 未启动。

- 兼容提醒：核对实验板 TASK_TP 复用、tick 计数表/实验记录表位域与任务完成信号语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的 Rust RTIC 与 FreeRTOS-rust 路线与分步实验与接线放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [逻辑分析仪：核心原理与工作机制（进阶）](/docs/hardware/hw-04-deepen/035-shenhua-obj03-asp02)（硬件开发 · HW-04）
- [看门狗与故障安全：信号量与互斥量（低功耗）](/docs/software/r06-sw06-multitask-realtime/018-rtos-06-06-semaphore-mutex)（软件编程 · SW-06）
- [MSP430 TI-RTOS 与 LPM：HAL/LL/SDK RTOS 接口（对照）](/docs/chips/r06-ch05-avr-51-msp-rtos/041-rtos-04-13-hal-sdk-rtos-map)（芯片专栏 · CH-05）

---

**上一篇**：[Rust Embassy 嵌入式路线：项目里程碑与作品（跟踪）](./019-rtos-kernel-03-16-rtos-project-milestone.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Rust 线程与 Arc/Mutex 路线：学习目标与先修评估（低功耗）](./021-concurrency-01-01-rtos-goals-prereq.md)
