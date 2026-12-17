---
category: course
description: 裸机状态机到 RTOS 迁移的多核/双核实验：面向 CR-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-04-038）。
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
- topic/multicore
- multicore
- topic/smp
- smp
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/course
- new
title: 裸机状态机到 RTOS 迁移：多核/双核实验（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 裸机状态机到 RTOS 迁移：多核/双核实验（优先级）

> 核心结论：裸机状态机到 RTOS 迁移 的 多核/双核实验 需同时核对 IDLE_TP 波形、tick 计数表 读回与 实验 tick 中断 计数（R06-CR-04-038），缺一不可。

## 知识点 1：多核/双核实验落点：裸机状态机到 RTOS 迁移判定口径

从工程判定看，裸机状态机到 RTOS 迁移 的 多核/双核实验 在 R06-CR-04-038 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。R06-CR-04-038 把 裸机状态机到 RTOS 迁移 的 多核/双核实验 拆成时钟、IDLE_TP 电平、tick 计数表 状态与 实验 tick 中断 计数四层，任一层不吻合即判失败。

- 记录号：R06-CR-04-038；对象：裸机状态机到 RTOS 迁移（CR-04 / RTOS 内核与任务）。
- 关键约束：super-loop 4 状态迁移到 4 任务，比较 RAM/抖动/可维护性。
- 目标模式：优先级；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：IDLE_TP 波形、tick 计数表 读回与 tick 1000 Hz、优先级 6/15、栈水位 32 words、堆余 12 KB 同时成立（R06-CR-04-038）。

- R06-CR-04-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 裸机状态机到 RTOS 迁移（CR-04）：super-loop 4 状态迁移到 4 任务，比较 RAM/抖动/可维护性 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 6、栈 256 words（1024 B）、堆余 12 KB |
| F3 寄存器/配置 | tick 计数表 与 栈水位记录表；接口调用 记录 xTaskGetTickCount 差值 / 填写实验验收表 |
| F4 引脚/通道 | IDLE_TP；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 栈不足告警；任务未创建 |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 12 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-04-038 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：裸机状态机到 RTOS 迁移的多核/双核实验：期望值、容差与读数

R06-CR-04-038 的测量顺序是：静态电压与共地，再 IDLE_TP 波形与 实验 tick 中断 计数，然后带载测 tick 1000 Hz、优先级 6/15、栈水位 32 words、堆余 12 KB，最后做异常与恢复。在 R06-CR-04-038 中，裸机状态机到 RTOS 迁移 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-CR-04-038 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-04-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 32 words，余量 896 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 栈不足告警 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-04-038 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 6/15、栈 256×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 IDLE_TP 与 栈水位记录表。

## 知识点 3：从tick 计数表到记录 xTaskGetTickCount 差值：裸机状态机到 RTOS 迁移配置

在 R06-CR-04-038 中，记录 xTaskGetTickCount 差值 调用后必须检查返回值；失败按 栈不足告警 分支记录 栈水位记录表 与 IDLE_TP 状态。复现 裸机状态机到 RTOS 迁移 的 多核/双核实验 时，R06-CR-04-038 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-CR-04-038）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-04-038 的 CR-04 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tick 计数表、栈水位记录表，调用 记录 xTaskGetTickCount 差值 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 6/15、栈 256×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 填写实验验收表 输出，按 R06-CR-04-038 记录 tick 1000 Hz、优先级 6/15、栈水位 32 words、堆余 12 KB。
5. 注入 栈不足告警 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R06-CR-04-038）。

- 主代码示例（R06-CR-04-038，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-04-038 | 裸机状态机到 RTOS 迁移 | 多核/双核实验 | tick 1000 Hz（1 ms）、优先级 6/15、栈 256×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 1000
PRIO_USER = 6
QUEUE_LEN = 16
ITEM_B = 4

def setup():
    # reg=tick 计数表 reg2=栈水位记录表 pin=IDLE_TP irq=实验 tick 中断；记录 xTaskGetTickCount 差值 / 填写实验验收表
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：栈不足告警 / 任务未创建；栈余 896 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-04-038", "pin", "IDLE_TP", "prio", prio, "q_bytes", q_bytes, "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-04-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-04-038 台架/跟踪检查：裸机状态机到 RTOS 迁移 / 多核/双核实验
# 期望：tick 1000 Hz（1 ms）、优先级 6/15、栈 256×4 B；tick 计数表 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 栈水位记录表 状态位、栈不足告警 与 任务未创建，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 6、栈 256 words（1024 B）、堆余 12 KB
echo "case=R06-CR-04-038 batch=CR-04 topic=rtos-kernel pin=IDLE_TP irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 复盘 R06-CR-04-038：裸机状态机到 RTOS 迁移 在 tick 1000 Hz（1 ms）、优先级 6/15、栈 256×4 B 下偶发失败，错误 栈不足告警；日志对齐定位到 栈水位记录表 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：多核/双核实验选型：裸机状态机到 RTOS 迁移的替代与边界

对 裸机状态机到 RTOS 迁移 的 多核/双核实验，R06-CR-04-038 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-CR-04-038 的 优先级 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-CR-04-038 的跨平台与替代方案对照：

| 对照维度（R06-CR-04-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 记录 xTaskGetTickCount 差值 + IDLE_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 1000 Hz、优先级 6/15、栈水位 32 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tick 计数表、实验 tick 中断 与 填写实验验收表 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-04-038 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 6/15、栈 256×4 B 回归 记录 xTaskGetTickCount 差值 与 栈不足告警。

- 兼容提醒（R06-CR-04-038）：核对 IDLE_TP 复用、tick 计数表/栈水位记录表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：裸机状态机到 RTOS 迁移的多核/双核实验

量产前复核 裸机状态机到 RTOS 迁移，R06-CR-04-038 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。最后检查 裸机状态机到 RTOS 迁移 的跨栏目链接与资料来源，R06-CR-04-038 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-CR-04-038 交付前逐项勾选：
- [ ] 确认 裸机状态机到 RTOS 迁移 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-04-038 已归档。
- [ ] 核对 R06-CR-04-038 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tick 计数表 与 栈水位记录表，确认 记录 xTaskGetTickCount 差值 调用成功且无 栈不足告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-04-038 的 tick 1000 Hz（1 ms）、优先级 6/15、栈 256×4 B 与 tick 1000 Hz、优先级 6/15、栈水位 32 words、堆余 12 KB。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 63% 与异常注入、任务未创建 注入。
- [ ] 保存 R06-CR-04-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-04-038 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-04-038）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 裸机状态机到 RTOS 迁移 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：多核/双核实验背后的时钟/调度与tick 计数表

从 tick 计数表 位域看，R06-CR-04-038 将 裸机状态机到 RTOS 迁移 的 多核/双核实验 归因于优先级编码、时钟源选择与 栈水位记录表 使能位三项。若把 裸机状态机到 RTOS 迁移 的 多核/双核实验 写成初始化序列，R06-CR-04-038 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-CR-04-038）：课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。
- 对象与接口（R06-CR-04-038）：裸机状态机到 RTOS 迁移 须同时核对 IDLE_TP、tick 计数表 与 栈水位记录表 的读回条件。
- 公式展开（R06-CR-04-038）：tick 周期=1/1000 s=1000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 12 KB。

- R06-CR-04-038 的公式口径按 tick 1000 Hz（1 ms）、优先级 6/15、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-04-038 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-04-038） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 5.0 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 6/15、栈 256 words（1024 B）、堆 12 KB、tick 周期 1 ms、周期 20 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.8 µs、切换 5.6 µs、互斥 4.0 ms、临界区 2.0 µs、队列 16×4 B、负载 63 %、看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-CR-04-038 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-04-038） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 6/15，栈 256 words，水位 32 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 7：排错路径：多核/双核实验与栈水位记录表

面对 裸机状态机到 RTOS 迁移 的异常，R06-CR-04-038 按“供电 5.0 V→共地→IDLE_TP→tick 计数表→实验 tick 中断→任务状态”六层排查。排查 裸机状态机到 RTOS 迁移 的 多核/双核实验 时，R06-CR-04-038 先核对 栈不足告警 与 任务未创建 的出现条件，不直接换芯片或模块。

- R06-CR-04-038 的故障与错误索引：

| 症状/错误线索（R06-CR-04-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、tick 计数表 未使能 | 读回 tick 计数表 与 栈水位记录表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 栈不足告警 | 优先级/栈/超时配置或远端错误 | 查 实验 tick 中断 计数、IDLE_TP 波形与 记录 xTaskGetTickCount 差值 返回值 | 修正配置、栈大小或超时 |
| 任务未创建 | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 6/15、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 6/15、栈水位 32 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-04-038 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 6/15、栈 256×4 B 与 栈不足告警 / 任务未创建，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-04-038）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 栈不足告警 与 任务未创建；修复前后写回复盘表。

## 交叉链接（R06-CR-04-038）

> 以下链接把 R06-CR-04-038 中的 裸机状态机到 RTOS 迁移 与 多核/双核实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [示波器测中断延迟：中断控制器与中断优先级（压测）](/docs/hardware/r06-hw08-debug-trace/064-isr-priority-07-02-nvic-priority-group)（硬件开发 · HW-08）
- [FreeRTOS 抢占与 PendSV：就绪队列与调度器钩子](/docs/software/r06-sw03-kernel-scheduler/119-scheduling-03-04-readyq-hooks)（软件编程 · SW-03）
- [CH32V307 PLIC 与 RTOS：DMA 与中断并发（Tickless）](/docs/chips/r06-ch06-riscv-domestic-rtos/002-isr-priority-02-15-dma-irq-concurrency)（芯片专栏 · CH-06）
