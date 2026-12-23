---
category: course
description: Rust Embassy 嵌入式路线的内核概念与术语表：面向 CR-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: Rust Embassy 嵌入式路线：内核概念与术语表（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust Embassy 嵌入式路线：内核概念与术语表（看门狗）

> 结论先行：面向 **Rust Embassy 嵌入式路线** 的 **内核概念与术语表**，在课程路线（RTOS 教学与实验记录） 上用 tick 1000 Hz（1 ms）、优先级 6/32、栈 128×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：Rust Embassy 嵌入式路线与内核概念与术语表的边界

 把 Rust Embassy 嵌入式路线的内核概念与术语表放回 RTOS/并发/调度专题，强调时钟、优先级、内存与栈共享同一组实时性预算。对 Rust Embassy 嵌入式路线做内核概念与术语表时，要求记录对象型号、栈水位记录表复位值、实验板 TASK_TP 外围电路与看门狗条件。

- 记录号：；对象：Rust Embassy 嵌入式路线（CR-06 / RTOS 内核与任务）。
- 关键约束：执行器任务、GPIO/I2C/UART、低功耗与中断优先级。
- 目标模式：看门狗；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：实验板 TASK_TP 波形、栈水位记录表读回与 tick 1000 Hz、优先级 6/32、栈水位 24 words、堆余 8 KB 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust Embassy 嵌入式路线（CR-06）：执行器任务、GPIO/I2C/UART、低功耗与中断优先级 |
| F2 关键条件 | RTOS 内核课程路线（RTOS 教学与实验记录），tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 6、栈 128 words（512 B）、堆余 8 KB |
| F3 寄存器/配置 | 栈水位记录表与实验记录表；接口调用创建 2 个任务并观察切换 / 记录 xTaskGetTickCount 差值 |
| F4 引脚/通道 | 实验板 TASK_TP；中断/事件实验 tick 中断 |
| F5 异常与边界 | tick 未启动；栈不足告警 |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 8 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：内核概念与术语表实操：Rust Embassy 嵌入式路线接线与初始化

复现 Rust Embassy 嵌入式路线的内核概念与术语表时，先在本机或最小板验证状态机，再切换外部负载与真实周期。将 Rust Embassy 嵌入式路线的内核概念与术语表实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-06 基线与 2026-12-17 资料版本。
2. 核对实验板 TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入栈水位记录表、实验记录表，调用创建 2 个任务并观察切换并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 6/32、栈 128×4 B 条件触发测试，保存实验板 TASK_TP 波形或日志与记录 xTaskGetTickCount 差值输出，按记录 tick 1000 Hz、优先级 6/32、栈水位 24 words、堆余 8 KB。
5. 注入 tick 未启动对应异常，确认实验 tick 中断计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | Rust Embassy 嵌入式路线 | 内核概念与术语表 | tick 1000 Hz（1 ms）、优先级 6/32、栈 128×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 1000
PRIO_USER = 6
QUEUE_LEN = 32
ITEM_B = 4

def setup():
    # reg=栈水位记录表 reg2=实验记录表 pin=实验板 TASK_TP irq=实验 tick 中断；创建 2 个任务并观察切换 / 记录 xTaskGetTickCount 差值
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：tick 未启动 / 栈不足告警；栈余 416 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("", "pin", "实验板 TASK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：Rust Embassy 嵌入式路线 / 内核概念与术语表
# 期望：tick 1000 Hz（1 ms）、优先级 6/32、栈 128×4 B；栈水位记录表 读回与写入一致，实验板 TASK_TP 波形/电平正常
# 若失败：先查 实验记录表 状态位、tick 未启动 与 栈不足告警，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 6、栈 128 words（512 B）、堆余 8 KB
echo "case= batch=CR-06 topic=rtos-kernel pin=实验板 TASK_TP irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 案例：看门狗验证中 Rust Embassy 嵌入式路线触发“tick 未启动”；现场先量 1.8 V 与实验板 TASK_TP，再用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器观察实验 tick 中断与日志，读回栈水位记录表发现配置位未生效，修正后恢复 tick 1000 Hz（1 ms）、优先级 6/32、栈 128×4 B。

## 知识点 3：对照与取舍：Rust Embassy 嵌入式路线的内核概念与术语表

对 Rust Embassy 嵌入式路线的内核概念与术语表，对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在的看门狗取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 创建 2 个任务并观察切换 + 实验板 TASK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证 tick 1000 Hz、优先级 6/32、栈水位 24 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 栈水位记录表、实验 tick 中断与记录 xTaskGetTickCount 差值语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 6/32、栈 128×4 B 回归创建 2 个任务并观察切换与 tick 未启动。

- 兼容提醒：核对实验板 TASK_TP 复用、栈水位记录表/实验记录表位域与实验 tick 中断语义，升级后按同一组用例重跑。

## 知识点 4：Rust Embassy 嵌入式路线常见失败模式与栈不足告警

处理 Rust Embassy 嵌入式路线的内核概念与术语表故障时，先设重试退避与保护阈值，避免反复复位掩盖真实问题。在的排错记录里，Rust Embassy 嵌入式路线的内核概念与术语表多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | 实验板 TASK_TP 复用、时钟未起、栈水位记录表未使能 | 读回栈水位记录表与实验记录表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| tick 未启动 | 优先级/栈/超时配置或远端错误 | 查实验 tick 中断计数、实验板 TASK_TP 波形与创建 2 个任务并观察切换返回值 | 修正配置、栈大小或超时 |
| 栈不足告警 | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 6/32、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 6/32、栈水位 24 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 6/32、栈 128×4 B 与 tick 未启动 / 栈不足告警，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 tick 未启动与栈不足告警；修复前后写回复盘表。

## 知识点 5：Rust Embassy 嵌入式路线放行清单与维护要点

验收 Rust Embassy 嵌入式路线时，至少检查实验板 TASK_TP 波形、栈水位记录表读回、实验 tick 中断计数、任务状态与日志五类证据。放行前确认 Rust Embassy 嵌入式路线的内核概念与术语表在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- 交付前逐项勾选：
- [ ] 确认 Rust Embassy 嵌入式路线型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的实验板 TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回栈水位记录表与实验记录表，确认创建 2 个任务并观察切换调用成功且无 tick 未启动。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 1000 Hz（1 ms）、优先级 6/32、栈 128×4 B 与 tick 1000 Hz、优先级 6/32、栈水位 24 words、堆余 8 KB。
- [ ] 完成看门狗边界测试：1.8 V 拉偏、负载 63% 与异常注入、栈不足告警注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language；寄存器、引脚、RTOS 参数均为面向 Rust Embassy 嵌入式路线的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：测量记录：内核概念与术语表在Rust Embassy 嵌入式路线上的表现

针对 Rust Embassy 嵌入式路线的内核概念与术语表，建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。对 Rust Embassy 嵌入式路线的延迟测试，以 tick 1000 Hz、优先级 6/32、栈水位 24 words、堆余 8 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 24 words，余量 416 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | tick 未启动 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 6/32、栈 128×4 B 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对实验板 TASK_TP 与实验记录表。

## 知识点 7：Rust Embassy 嵌入式路线的内核概念与术语表：手册口径

从误差预算看，将 Rust Embassy 嵌入式路线的内核概念与术语表分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。强调 Rust Embassy 嵌入式路线的内核概念与术语表存在共享资源竞争：实验板 TASK_TP、栈水位记录表与任务栈都需在初始化阶段一次性规划。

- 平台事实：课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。
- 对象与接口：Rust Embassy 嵌入式路线须同时核对实验板 TASK_TP、栈水位记录表与实验记录表的读回条件。
- 公式展开：tick 周期=1/1000 s=1000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 8 KB。

- 的公式口径按 tick 1000 Hz（1 ms）、优先级 6/32、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。|
| 关键数值 | 1.8 V、144 MHz、tick 1000 Hz（1000 µs）、优先级 6/32、栈 128 words（512 B）、堆 8 KB、tick 周期 1 ms、周期 10 ms、WCET 120 µs、抖动 2.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 4.0 ms、临界区 2.0 µs、队列 32×4 B、负载 63 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 6/32，栈 128 words，水位 24 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接

> 以下链接把中的 Rust Embassy 嵌入式路线与内核概念与术语表放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [11 GPIO 输入与按键](/docs/hardware/stm-basics/11-gpio-input)（硬件开发 · HW-09）
- [RT-Thread 线程与邮箱：任务创建与状态机（负载）](/docs/software/r06-sw01-rtos-programming/040-rtos-kernel-10-01-task-state-machine)（软件编程 · SW-01）
- [STM32G4 实时控制中断：时钟树与 tick 源（压测）](/docs/chips/r06-ch01-stm32-rtos/019-isr-priority-04-05-clock-tree-tick)（芯片专栏 · CH-01）

---

**上一篇**：[Rust Embassy 嵌入式路线：学习计划与面试复盘（嵌套中断）](./076-rtos-kernel-03-20-study-plan-interview.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Rust RTIC 与 FreeRTOS-rust 路线：调度时序与甘特图（低功耗）](./078-rtos-kernel-04-04-sched-timing-diagram.md)
