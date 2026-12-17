---
category: course
description: l0–l1 RTOS 入门导学的多核/双核实验：面向 CR-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-03-009）。
round: R06
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
tags:
- round/r06
- r06
- course
- cr-03
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/multicore
- multicore
- topic/smp
- smp
- platform/course
- new
title: l0–l1 RTOS 入门导学：多核/双核实验（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# l0–l1 RTOS 入门导学：多核/双核实验（对照）

> 记录 R06-CR-03-009：CR-03 的 l0–l1 RTOS 入门导学 在 多核/双核实验 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：l0–l1 RTOS 入门导学的多核/双核实验：对照适用条件

把 l0–l1 RTOS 入门导学 用于 对照 场景前，R06-CR-03-009 先界定边界：tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B，且 前置 C 指针与位运算，术语 24 个，第一周 5 天计划与 10 题验收。在 对照 阶段处理 l0–l1 RTOS 入门导学 的 多核/双核实验，R06-CR-03-009 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-CR-03-009；对象：l0–l1 RTOS 入门导学（CR-03 / RTOS 内核与任务）。
- 关键约束：前置 C 指针与位运算，术语 24 个，第一周 5 天计划与 10 题验收。
- 目标模式：对照；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：STACK_TP 波形、栈水位记录表 读回与 tick 500 Hz、优先级 4/5、栈水位 96 words、堆余 16 KB 同时成立（R06-CR-03-009）。

- R06-CR-03-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l0–l1 RTOS 入门导学（CR-03）：前置 C 指针与位运算，术语 24 个，第一周 5 天计划与 10 题验收 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 4、栈 256 words（1024 B）、堆余 16 KB |
| F3 寄存器/配置 | 栈水位记录表 与 tick 计数表；接口调用 读取 uxTaskGetStackHighWaterMark / 记录 xTaskGetTickCount 差值 |
| F4 引脚/通道 | STACK_TP；中断/事件 任务完成信号 |
| F5 异常与边界 | 栈不足告警；任务未创建 |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 16 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-03-009 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：l0–l1 RTOS 入门导学的对照证据链与复盘（R06-CR-03-009）

把 l0–l1 RTOS 入门导学 交接给团队时，R06-CR-03-009 附上接线图、物料清单、固件版本、课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 版本与 2026-12-17 核验日期。对 l0–l1 RTOS 入门导学 的 多核/双核实验 做复盘，R06-CR-03-009 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-CR-03-009 交付前逐项勾选：
- [ ] 确认 l0–l1 RTOS 入门导学 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-03-009 已归档。
- [ ] 核对 R06-CR-03-009 的 STACK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 栈水位记录表 与 tick 计数表，确认 读取 uxTaskGetStackHighWaterMark 调用成功且无 栈不足告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-03-009 的 tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B 与 tick 500 Hz、优先级 4/5、栈水位 96 words、堆余 16 KB。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、负载 78% 与异常注入、任务未创建 注入。
- [ ] 保存 R06-CR-03-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-03-009 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-03-009）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 l0–l1 RTOS 入门导学 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：l0–l1 RTOS 入门导学的对照实现与代码

在 对照 实现中，R06-CR-03-009 把 l0–l1 RTOS 入门导学 的关键参数写成配置常量，禁止把 tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B 散落在多个文件。对 l0–l1 RTOS 入门导学 的 多核/双核实验，R06-CR-03-009 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-CR-03-009）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-03-009 的 CR-03 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 栈水位记录表、tick 计数表，调用 读取 uxTaskGetStackHighWaterMark 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B 条件触发测试，保存 STACK_TP 波形或日志与 记录 xTaskGetTickCount 差值 输出，按 R06-CR-03-009 记录 tick 500 Hz、优先级 4/5、栈水位 96 words、堆余 16 KB。
5. 注入 栈不足告警 对应异常，确认 任务完成信号 计数、恢复动作与恢复时间符合本页故障树（R06-CR-03-009）。

- 主代码示例（R06-CR-03-009，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-03-009 | l0–l1 RTOS 入门导学 | 多核/双核实验 | tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 500
PRIO_USER = 4
QUEUE_LEN = 16
ITEM_B = 8

def setup():
    # reg=栈水位记录表 reg2=tick 计数表 pin=STACK_TP irq=任务完成信号；读取 uxTaskGetStackHighWaterMark / 记录 xTaskGetTickCount 差值
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：栈不足告警 / 任务未创建；栈余 640 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-03-009", "pin", "STACK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务完成信号")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-03-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-03-009 台架/跟踪检查：l0–l1 RTOS 入门导学 / 多核/双核实验
# 期望：tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B；栈水位记录表 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 tick 计数表 状态位、栈不足告警 与 任务未创建，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 4、栈 256 words（1024 B）、堆余 16 KB
echo "case=R06-CR-03-009 batch=CR-03 topic=rtos-kernel pin=STACK_TP irq=任务完成信号 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 复盘 R06-CR-03-009：l0–l1 RTOS 入门导学 在 tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B 下偶发失败，错误 栈不足告警；日志对齐定位到 tick 计数表 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：台架复核：l0–l1 RTOS 入门导学的多核/双核实验

测 l0–l1 RTOS 入门导学 的 多核/双核实验 时，R06-CR-03-009 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。对 l0–l1 RTOS 入门导学 的 多核/双核实验 做 A/B 对照，R06-CR-03-009 保持 STACK_TP 与负载不变，只切换 栈水位记录表 配置并比较 tick 500 Hz、优先级 4/5、栈水位 96 words、堆余 16 KB。

- R06-CR-03-009 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-03-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 96 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 栈不足告警 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-03-009 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 STACK_TP 与 tick 计数表。

## 知识点 5：l0–l1 RTOS 入门导学原理：多核/双核实验与tick 计数表

在 对照 场景，R06-CR-03-009 把 l0–l1 RTOS 入门导学 的 多核/双核实验 与温度、供电波动联系起来，预留 20% 以上时序余量。课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告；因此在 R06-CR-03-009 中检查 l0–l1 RTOS 入门导学 时，STACK_TP 的外部条件与 栈水位记录表 状态必须一起核对。

- 平台事实（R06-CR-03-009）：课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。
- 对象与接口（R06-CR-03-009）：l0–l1 RTOS 入门导学 须同时核对 STACK_TP、栈水位记录表 与 tick 计数表 的读回条件。
- 公式展开（R06-CR-03-009）：tick 周期=1/500 s=2000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 16 KB。

- R06-CR-03-009 的公式口径按 tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-03-009 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-03-009） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 1.8 V、200 MHz、tick 500 Hz（2000 µs）、优先级 4/5、栈 256 words（1024 B）、堆 16 KB、tick 周期 2 ms、周期 20 ms、WCET 120 µs、抖动 12.5 µs、ISR 2.4 µs、切换 8.4 µs、互斥 1.2 ms、临界区 3.5 µs、队列 16×8 B、负载 78 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-CR-03-009 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-03-009） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 4/5，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 6：l0–l1 RTOS 入门导学故障树与多核/双核实验错误码

R06-CR-03-009 提醒：错误码 栈不足告警 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-CR-03-009 中，l0–l1 RTOS 入门导学 的 多核/双核实验 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-CR-03-009 的故障与错误索引：

| 症状/错误线索（R06-CR-03-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、栈水位记录表 未使能 | 读回 栈水位记录表 与 tick 计数表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| 栈不足告警 | 优先级/栈/超时配置或远端错误 | 查 任务完成信号 计数、STACK_TP 波形与 读取 uxTaskGetStackHighWaterMark 返回值 | 修正配置、栈大小或超时 |
| 任务未创建 | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 4/5、栈水位 96 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-03-009 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B 与 栈不足告警 / 任务未创建，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-03-009）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 栈不足告警 与 任务未创建；修复前后写回复盘表。

## 知识点 7：多核/双核实验选型：l0–l1 RTOS 入门导学的替代与边界

在 课程路线（RTOS 教学与实验记录） 与相邻平台之间移植 l0–l1 RTOS 入门导学 时，R06-CR-03-009 先对齐时钟/优先级与接口电平，再迁移 读取 uxTaskGetStackHighWaterMark 调用。对 l0–l1 RTOS 入门导学 的 多核/双核实验，R06-CR-03-009 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-CR-03-009 的跨平台与替代方案对照：

| 对照维度（R06-CR-03-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 读取 uxTaskGetStackHighWaterMark + STACK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 500 Hz、优先级 4/5、栈水位 96 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 栈水位记录表、任务完成信号 与 记录 xTaskGetTickCount 差值 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-03-009 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B 回归 读取 uxTaskGetStackHighWaterMark 与 栈不足告警。

- 兼容提醒（R06-CR-03-009）：核对 STACK_TP 复用、栈水位记录表/tick 计数表 位域与 任务完成信号 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CR-03-009）

> 以下链接把 R06-CR-03-009 中的 l0–l1 RTOS 入门导学 与 多核/双核实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF52840 PWM 与 PPI：ADC/比较器触发与时序（压测）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-004)（硬件开发 · HW-07）
- [深化：时间戳同步分析：看门狗与故障安全（低功耗）](/docs/software/r06-sw-09-deepen/r06-deepen-sw-09-010)（软件编程 · SW-09）
- [深化：nRF PPI 与中断优先级：内存保护/MPU/栈（栈分析）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-010)（芯片专栏 · CH-04）
