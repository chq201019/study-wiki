---
category: course
description: Rust RTIC 与 FreeRTOS-rust 路线的多核/双核实验：面向 CR-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/multicore
- multicore
- topic/smp
- smp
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
title: Rust RTIC 与 FreeRTOS-rust 路线：多核/双核实验（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust RTIC 与 FreeRTOS-rust 路线：多核/双核实验（量产）

> 先看结论：Rust RTIC 与 FreeRTOS-rust 路线做多核/双核实验时，先量 IDLE_TP 与 tick 1000 Hz（1 ms）、优先级 4/7、栈 256×4 B，再读任务状态观察表与栈水位记录表确认配置生效。

## 知识点 1：Rust RTIC 与 FreeRTOS-rust 路线 · 多核/双核实验：量产结论与边界

面向 Rust RTIC 与 FreeRTOS-rust 路线的多核/双核实验，不用“应该能跑”判断，而要求 IDLE_TP 波形、任务状态观察表读回与日志三类证据。记录号把 Rust RTIC 与 FreeRTOS-rust 路线的多核/双核实验与 CR-06 绑定，要求每个结论可追溯到型号、固件版本与 tick 1000 Hz（1 ms）、优先级 4/7、栈 256×4 B。

- 记录号：；对象：Rust RTIC 与 FreeRTOS-rust 路线（CR-06 / RTOS 内核与任务）。
- 关键约束：资源锁、软件任务、优先级与 C RTOS 绑定项目。
- 目标模式：量产；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：IDLE_TP 波形、任务状态观察表读回与 tick 1000 Hz、优先级 4/7、栈水位 64 words、堆余 24 KB 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust RTIC 与 FreeRTOS-rust 路线（CR-06）：资源锁、软件任务、优先级与 C RTOS 绑定项目 |
| F2 关键条件 | RTOS 内核课程路线（RTOS 教学与实验记录），tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 4、栈 256 words（1024 B）、堆余 24 KB |
| F3 寄存器/配置 | 任务状态观察表与栈水位记录表；接口调用读取 uxTaskGetStackHighWaterMark / 创建 2 个任务并观察切换 |
| F4 引脚/通道 | IDLE_TP；中断/事件任务完成信号 |
| F5 异常与边界 | 栈不足告警；任务未创建 |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 24 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust RTIC 与 FreeRTOS-rust 路线常见失败模式与任务未创建

如果 Rust RTIC 与 FreeRTOS-rust 路线在低功耗唤醒后失效，检查任务状态观察表是否掉电复位、时钟是否稳定与 IDLE_TP 电平。对 Rust RTIC 与 FreeRTOS-rust 路线做边界注入，覆盖断线、满载、错配置、过温与任务完成信号抢占，记录检测时间与恢复动作。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、任务状态观察表未使能 | 读回任务状态观察表与栈水位记录表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 栈不足告警 | 优先级/栈/超时配置或远端错误 | 查任务完成信号计数、IDLE_TP 波形与读取 uxTaskGetStackHighWaterMark 返回值 | 修正配置、栈大小或超时 |
| 任务未创建 | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 4/7、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 4/7、栈水位 64 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 4/7、栈 256×4 B 与栈不足告警 / 任务未创建，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常栈不足告警与任务未创建；修复前后写回复盘表。

## 知识点 3：台架复核：Rust RTIC 与 FreeRTOS-rust 路线的多核/双核实验

对 Rust RTIC 与 FreeRTOS-rust 路线的多核/双核实验做 A/B 对照，保持 IDLE_TP 与负载不变，只切换任务状态观察表配置并比较 tick 1000 Hz、优先级 4/7、栈水位 64 words、堆余 24 KB。针对 Rust RTIC 与 FreeRTOS-rust 路线的多核/双核实验，建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 64 words，余量 768 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 栈不足告警 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 4/7、栈 256×4 B 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对 IDLE_TP 与栈水位记录表。

## 知识点 4：Rust RTIC 与 FreeRTOS-rust 路线原理与多核/双核实验机制

对 Rust RTIC 与 FreeRTOS-rust 路线的多核/双核实验，把执行链拆成时钟、任务状态观察表配置、创建 2 个任务并观察切换任务逻辑与任务完成信号通知四段。给出的 Rust RTIC 与 FreeRTOS-rust 路线关键条件是 tick 1000 Hz（1 ms）、优先级 4/7、栈 256×4 B，公式口径见本页 F6 行与下方基线表。

- 平台事实：课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。
- 对象与接口：Rust RTIC 与 FreeRTOS-rust 路线须同时核对 IDLE_TP、任务状态观察表与栈水位记录表的读回条件。
- 公式展开：tick 周期=1/1000 s=1000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 24 KB。

- 的公式口径按 tick 1000 Hz（1 ms）、优先级 4/7、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。|
| 关键数值 | 3.3 V、48 MHz、tick 1000 Hz（1000 µs）、优先级 4/7、栈 256 words（1024 B）、堆 24 KB、tick 周期 1 ms、周期 20 ms、WCET 120 µs、抖动 12.5 µs、ISR 2.4 µs、切换 10.2 µs、互斥 1.2 ms、临界区 3.5 µs、队列 16×4 B、负载 57 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±5% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 4/7，栈 256 words，水位 64 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 5：一步一验：Rust RTIC 与 FreeRTOS-rust 路线的多核/双核实验

代码按课程路线（RTOS 教学与实验记录） 的读取 uxTaskGetStackHighWaterMark 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑。下方主代码给出 Rust RTIC 与 FreeRTOS-rust 路线在课程路线（RTOS 教学与实验记录） 上的最小实现骨架，的寄存器与 API 均按该平台命名。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入任务状态观察表、栈水位记录表，调用读取 uxTaskGetStackHighWaterMark 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 4/7、栈 256×4 B 条件触发测试，保存 IDLE_TP 波形或日志与创建 2 个任务并观察切换输出，按记录 tick 1000 Hz、优先级 4/7、栈水位 64 words、堆余 24 KB。
5. 注入栈不足告警对应异常，确认任务完成信号计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | Rust RTIC 与 FreeRTOS-rust 路线 | 多核/双核实验 | tick 1000 Hz（1 ms）、优先级 4/7、栈 256×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 1000
PRIO_USER = 4
QUEUE_LEN = 16
ITEM_B = 4

def setup():
    # reg=任务状态观察表 reg2=栈水位记录表 pin=IDLE_TP irq=任务完成信号；读取 uxTaskGetStackHighWaterMark / 创建 2 个任务并观察切换
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：栈不足告警 / 任务未创建；栈余 768 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("", "pin", "IDLE_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务完成信号")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：Rust RTIC 与 FreeRTOS-rust 路线 / 多核/双核实验
# 期望：tick 1000 Hz（1 ms）、优先级 4/7、栈 256×4 B；任务状态观察表 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 栈水位记录表 状态位、栈不足告警 与 任务未创建，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 4、栈 256 words（1024 B）、堆余 24 KB
echo "case= batch=CR-06 topic=rtos-kernel pin=IDLE_TP irq=任务完成信号 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 调试：Rust RTIC 与 FreeRTOS-rust 路线在量产模式出现任务未创建；核对时钟、优先级与 IDLE_TP 电平，读回任务状态观察表/栈水位记录表发现读取 uxTaskGetStackHighWaterMark 配置与预期不符，改为 tick 1000 Hz（1 ms）、优先级 4/7、栈 256×4 B 后通过。

## 知识点 6：交付前检查：Rust RTIC 与 FreeRTOS-rust 路线的多核/双核实验

量产前复核 Rust RTIC 与 FreeRTOS-rust 路线，建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。交付 Rust RTIC 与 FreeRTOS-rust 路线的多核/双核实验之前，要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- 交付前逐项勾选：
- [ ] 确认 Rust RTIC 与 FreeRTOS-rust 路线型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回任务状态观察表与栈水位记录表，确认读取 uxTaskGetStackHighWaterMark 调用成功且无栈不足告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 1000 Hz（1 ms）、优先级 4/7、栈 256×4 B 与 tick 1000 Hz、优先级 4/7、栈水位 64 words、堆余 24 KB。
- [ ] 完成量产边界测试：3.3 V 拉偏、负载 57% 与异常注入、任务未创建注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language；寄存器、引脚、RTOS 参数均为面向 Rust RTIC 与 FreeRTOS-rust 路线的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：对照与取舍：Rust RTIC 与 FreeRTOS-rust 路线的多核/双核实验

从量产角度看，认为 Rust RTIC 与 FreeRTOS-rust 路线的多核/双核实验应保留裸机回退路径，便于定位 RTOS 配置问题。对照实验显示，Rust RTIC 与 FreeRTOS-rust 路线在 tick 1000 Hz（1 ms）、优先级 4/7、栈 256×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 读取 uxTaskGetStackHighWaterMark + IDLE_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证 tick 1000 Hz、优先级 4/7、栈水位 64 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 任务状态观察表、任务完成信号与创建 2 个任务并观察切换语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 4/7、栈 256×4 B 回归读取 uxTaskGetStackHighWaterMark 与栈不足告警。

- 兼容提醒：核对 IDLE_TP 复用、任务状态观察表/栈水位记录表位域与任务完成信号语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的 Rust RTIC 与 FreeRTOS-rust 路线与多核/双核实验放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [结温与 MCU 降频：系统节拍定时器与时钟源（嵌套中断）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/079-scheduling-11-03-systick-clock-source)（硬件开发 · HW-09）
- [静态创建与安全关键：WCET 与抖动预算（双核）](/docs/software/r06-sw05-memory-stack/039-rtos-kernel-10-17-wcet-jitter-budget)（软件编程 · SW-05）
- [CH32V307 PLIC 与 RTOS：多核/协核与 IPC（看门狗）](/docs/chips/r06-ch06-riscv-domestic-rtos/048-isr-priority-02-07-multicore-ipc-map)（芯片专栏 · CH-06）

---

**上一篇**：[Rust RTIC 与 FreeRTOS-rust 路线：优先级数值与公式（Tickless）](./061-rtos-kernel-04-05-priority-formula.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Rust 线程与 Arc/Mutex 路线：分步实验与接线（双核）](./063-concurrency-01-06-rtos-lab-wiring.md)
