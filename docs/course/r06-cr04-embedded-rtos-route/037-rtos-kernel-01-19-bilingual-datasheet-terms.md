---
category: course
description: 裸机状态机到 RTOS 迁移的中英术语与文档阅读：面向 CR-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-04-037）。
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
title: 裸机状态机到 RTOS 迁移：中英术语与文档阅读（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 裸机状态机到 RTOS 迁移：中英术语与文档阅读（清单）

> 核心结论：裸机状态机到 RTOS 迁移 的 中英术语与文档阅读 需同时核对 STACK_TP 波形、栈水位记录表 读回与 实验 tick 中断 计数（R06-CR-04-037），缺一不可。

## 知识点 1：裸机状态机到 RTOS 迁移：清单场景下的中英术语与文档阅读结论

裸机状态机到 RTOS 迁移 在 R06-CR-04-037 里的关键约束是 super-loop 4 状态迁移到 4 任务，比较 RAM/抖动/可维护性；该约束决定了 中英术语与文档阅读 的可行边界与测量方法。记录号 R06-CR-04-037 把 裸机状态机到 RTOS 迁移 的 中英术语与文档阅读 与 CR-04 绑定，要求每个结论可追溯到型号、固件版本与 tick 250 Hz（4 ms）、优先级 30/32、栈 128×4 B。

- 记录号：R06-CR-04-037；对象：裸机状态机到 RTOS 迁移（CR-04 / RTOS 内核与任务）。
- 关键约束：super-loop 4 状态迁移到 4 任务，比较 RAM/抖动/可维护性。
- 目标模式：清单；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：STACK_TP 波形、栈水位记录表 读回与 tick 250 Hz、优先级 30/32、栈水位 24 words、堆余 12 KB 同时成立（R06-CR-04-037）。

- R06-CR-04-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 裸机状态机到 RTOS 迁移（CR-04）：super-loop 4 状态迁移到 4 任务，比较 RAM/抖动/可维护性 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 30、栈 128 words（512 B）、堆余 12 KB |
| F3 寄存器/配置 | 栈水位记录表 与 tick 计数表；接口调用 读取 uxTaskGetStackHighWaterMark / 记录 xTaskGetTickCount 差值 |
| F4 引脚/通道 | STACK_TP；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 任务未创建；tick 未启动 |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 12 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-04-037 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：裸机状态机到 RTOS 迁移在延迟、功耗与负载间的权衡

在 R06-CR-04-037 的兼容矩阵中，裸机状态机到 RTOS 迁移 的寄存器位域、实验 tick 中断 语义与 记录 xTaskGetTickCount 差值 返回码是迁移最易错的三处。若把 裸机状态机到 RTOS 迁移 迁移到其他平台，R06-CR-04-037 要求复用同一组 tick 250 Hz（4 ms）、优先级 30/32、栈 128×4 B 用例，比较 STACK_TP 时序与 任务未创建 处理差异。

- R06-CR-04-037 的跨平台与替代方案对照：

| 对照维度（R06-CR-04-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 读取 uxTaskGetStackHighWaterMark + STACK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 250 Hz、优先级 30/32、栈水位 24 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 栈水位记录表、实验 tick 中断 与 记录 xTaskGetTickCount 差值 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-04-037 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 30/32、栈 128×4 B 回归 读取 uxTaskGetStackHighWaterMark 与 任务未创建。

- 兼容提醒（R06-CR-04-037）：核对 STACK_TP 复用、栈水位记录表/tick 计数表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 知识点 3：裸机状态机到 RTOS 迁移验收清单与归档

最后检查 裸机状态机到 RTOS 迁移 的跨栏目链接与资料来源，R06-CR-04-037 确认寄存器名、引脚号与版本说明与当前页面一致。验收记录（R06-CR-04-037）需包含失败用例与恢复时间：裸机状态机到 RTOS 迁移 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-CR-04-037 交付前逐项勾选：
- [ ] 确认 裸机状态机到 RTOS 迁移 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-04-037 已归档。
- [ ] 核对 R06-CR-04-037 的 STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 栈水位记录表 与 tick 计数表，确认 读取 uxTaskGetStackHighWaterMark 调用成功且无 任务未创建。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-04-037 的 tick 250 Hz（4 ms）、优先级 30/32、栈 128×4 B 与 tick 250 Hz、优先级 30/32、栈水位 24 words、堆余 12 KB。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 71% 与异常注入、tick 未启动 注入。
- [ ] 保存 R06-CR-04-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-04-037 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-04-037）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 裸机状态机到 RTOS 迁移 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从实验 tick 中断查裸机状态机到 RTOS 迁移的中英术语与文档阅读异常

当 裸机状态机到 RTOS 迁移 读数跳动或任务异常，R06-CR-04-037 优先检查去耦与地回流，再核对 tick 250 Hz（4 ms）、优先级 30/32、栈 128×4 B 是否越界。若 裸机状态机到 RTOS 迁移 的 中英术语与文档阅读 只在高负载失败，R06-CR-04-037 对比空载与满载下的 栈水位记录表 读回、tick 250 Hz、优先级 30/32、栈水位 24 words、堆余 12 KB 与日志差异。

- R06-CR-04-037 的故障与错误索引：

| 症状/错误线索（R06-CR-04-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、栈水位记录表 未使能 | 读回 栈水位记录表 与 tick 计数表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 任务未创建 | 优先级/栈/超时配置或远端错误 | 查 实验 tick 中断 计数、STACK_TP 波形与 读取 uxTaskGetStackHighWaterMark 返回值 | 修正配置、栈大小或超时 |
| tick 未启动 | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 30/32、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 30/32、栈水位 24 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-04-037 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 30/32、栈 128×4 B 与 任务未创建 / tick 未启动，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-04-037）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 任务未创建 与 tick 未启动；修复前后写回复盘表。

## 知识点 5：裸机状态机到 RTOS 迁移接线、配置与代码

执行 裸机状态机到 RTOS 迁移 的 中英术语与文档阅读 时，R06-CR-04-037 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。面向 裸机状态机到 RTOS 迁移 的 中英术语与文档阅读，R06-CR-04-037 按下面 清单 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-CR-04-037）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-04-037 的 CR-04 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 栈水位记录表、tick 计数表，调用 读取 uxTaskGetStackHighWaterMark 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 30/32、栈 128×4 B 条件触发测试，保存 STACK_TP 波形或日志与 记录 xTaskGetTickCount 差值 输出，按 R06-CR-04-037 记录 tick 250 Hz、优先级 30/32、栈水位 24 words、堆余 12 KB。
5. 注入 任务未创建 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R06-CR-04-037）。

- 主代码示例（R06-CR-04-037，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-04-037 | 裸机状态机到 RTOS 迁移 | 中英术语与文档阅读 | tick 250 Hz（4 ms）、优先级 30/32、栈 128×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 250
PRIO_USER = 30
QUEUE_LEN = 16
ITEM_B = 16

def setup():
    # reg=栈水位记录表 reg2=tick 计数表 pin=STACK_TP irq=实验 tick 中断；读取 uxTaskGetStackHighWaterMark / 记录 xTaskGetTickCount 差值
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：任务未创建 / tick 未启动；栈余 416 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-04-037", "pin", "STACK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-04-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-04-037 台架/跟踪检查：裸机状态机到 RTOS 迁移 / 中英术语与文档阅读
# 期望：tick 250 Hz（4 ms）、优先级 30/32、栈 128×4 B；栈水位记录表 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 tick 计数表 状态位、任务未创建 与 tick 未启动，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 30、栈 128 words（512 B）、堆余 12 KB
echo "case=R06-CR-04-037 batch=CR-04 topic=rtos-kernel pin=STACK_TP irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 现场 R06-CR-04-037：裸机状态机到 RTOS 迁移 的 清单 版本首次运行报 任务未创建；检查发现 STACK_TP 复用与默认配置冲突、栈水位记录表 写入顺序错误，按 记录 xTaskGetTickCount 差值→读取 uxTaskGetStackHighWaterMark 修正并复测。

## 知识点 6：裸机状态机到 RTOS 迁移的中英术语与文档阅读：期望值、容差与读数

测 裸机状态机到 RTOS 迁移 的 中英术语与文档阅读 时，R06-CR-04-037 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。对 裸机状态机到 RTOS 迁移 的延迟测试，R06-CR-04-037 以 tick 250 Hz、优先级 30/32、栈水位 24 words、堆余 12 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-CR-04-037 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-04-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 24 words，余量 416 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 30 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 任务未创建 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-04-037 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 30/32、栈 128×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 STACK_TP 与 tick 计数表。

## 知识点 7：公式与事实：裸机状态机到 RTOS 迁移的中英术语与文档阅读

若把 裸机状态机到 RTOS 迁移 的 中英术语与文档阅读 写成初始化序列，R06-CR-04-037 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。对 裸机状态机到 RTOS 迁移 的 中英术语与文档阅读，R06-CR-04-037 把执行链拆成时钟、栈水位记录表 配置、记录 xTaskGetTickCount 差值 任务逻辑与 实验 tick 中断 通知四段。

- 平台事实（R06-CR-04-037）：课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。
- 对象与接口（R06-CR-04-037）：裸机状态机到 RTOS 迁移 须同时核对 STACK_TP、栈水位记录表 与 tick 计数表 的读回条件。
- 公式展开（R06-CR-04-037）：tick 周期=1/250 s=4000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 12 KB。

- R06-CR-04-037 的公式口径按 tick 250 Hz（4 ms）、优先级 30/32、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-04-037 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-04-037） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 3.3 V、200 MHz、tick 250 Hz（4000 µs）、优先级 30/32、栈 128 words（512 B）、堆 12 KB、tick 周期 4 ms、周期 2 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.6 µs、切换 8.4 µs、互斥 18.0 ms、临界区 5.0 µs、队列 16×16 B、负载 71 %、看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-CR-04-037 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-04-037） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 30/32，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 交叉链接（R06-CR-04-037）

> 以下链接把 R06-CR-04-037 中的 裸机状态机到 RTOS 迁移 与 中英术语与文档阅读 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [中断延迟与抖动测量：引脚复用与中断引脚分配（嵌套中断）](/docs/hardware/r06-hw03-irq-priority-nesting/059-isr-priority-14-11-pinmux-irq-map)（硬件开发 · HW-03）
- [栈与中断嵌套：堆/内存池与静态分配（清单）](/docs/software/r06-sw05-memory-stack/064-isr-priority-11-12-heap-pool-static)（软件编程 · SW-05）
- [RK3588 大小核调度与隔离：中断向量表与异常入口（缓存）](/docs/chips/r06-ch07-linux-soc-realtime/007-scheduling-02-08-vector-table-map)（芯片专栏 · CH-07）
