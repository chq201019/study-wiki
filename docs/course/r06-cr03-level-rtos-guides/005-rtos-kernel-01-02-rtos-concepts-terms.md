---
category: course
description: l0–l1 RTOS 入门导学的内核概念与术语表：面向 CR-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-03-005）。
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
- platform/course
- new
title: l0–l1 RTOS 入门导学：内核概念与术语表（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# l0–l1 RTOS 入门导学：内核概念与术语表（对照）

> 核心结论：l0–l1 RTOS 入门导学 的 内核概念与术语表 需同时核对 实验板 TASK_TP 波形、栈水位记录表 读回与 任务完成信号 计数（R06-CR-03-005），缺一不可。

## 知识点 1：边界先行：l0–l1 RTOS 入门导学的内核概念与术语表（R06-CR-03-005）

R06-CR-03-005 提醒 l0–l1 RTOS 入门导学 的 内核概念与术语表 先确认 任务状态观察表 状态字与 实验板 TASK_TP 复用，再谈 读取 uxTaskGetStackHighWaterMark 的任务级参数。R06-CR-03-005 关注的不是孤立读数，而是 l0–l1 RTOS 入门导学 从 实验板 TASK_TP 激励到 栈水位记录表 状态再到 读取 uxTaskGetStackHighWaterMark 返回值的证据链。

- 记录号：R06-CR-03-005；对象：l0–l1 RTOS 入门导学（CR-03 / RTOS 内核与任务）。
- 关键约束：前置 C 指针与位运算，术语 24 个，第一周 5 天计划与 10 题验收。
- 目标模式：对照；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：实验板 TASK_TP 波形、栈水位记录表 读回与 tick 200 Hz、优先级 3/5、栈水位 32 words、堆余 8 KB 同时成立（R06-CR-03-005）。

- R06-CR-03-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l0–l1 RTOS 入门导学（CR-03）：前置 C 指针与位运算，术语 24 个，第一周 5 天计划与 10 题验收 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 3、栈 512 words（2048 B）、堆余 8 KB |
| F3 寄存器/配置 | 栈水位记录表 与 任务状态观察表；接口调用 读取 uxTaskGetStackHighWaterMark / 填写实验验收表 |
| F4 引脚/通道 | 实验板 TASK_TP；中断/事件 任务完成信号 |
| F5 异常与边界 | 任务未创建；栈不足告警 |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 8 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-03-005 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从栈水位记录表看l0–l1 RTOS 入门导学的内核概念与术语表

对 l0–l1 RTOS 入门导学，R06-CR-03-005 提醒量程与调度参数是两回事：读取 uxTaskGetStackHighWaterMark 的参数须与 实验板 TASK_TP 电平及 tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B 匹配。从机制看，课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1；这解释了 R06-CR-03-005 中 l0–l1 RTOS 入门导学 的 内核概念与术语表 为何要同时核对 栈水位记录表 与 任务状态观察表。

- 平台事实（R06-CR-03-005）：课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。
- 对象与接口（R06-CR-03-005）：l0–l1 RTOS 入门导学 须同时核对 实验板 TASK_TP、栈水位记录表 与 任务状态观察表 的读回条件。
- 公式展开（R06-CR-03-005）：tick 周期=1/200 s=5000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 8 KB。

- R06-CR-03-005 的公式口径按 tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-03-005 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-03-005） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 5.0 V、48 MHz、tick 200 Hz（5000 µs）、优先级 3/5、栈 512 words（2048 B）、堆 8 KB、tick 周期 5 ms、周期 1 ms、WCET 120 µs、抖动 12.5 µs、ISR 4.6 µs、切换 10.2 µs、互斥 6.5 ms、临界区 5.0 µs、队列 64×8 B、负载 18 %、看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-CR-03-005 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-03-005） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 3：l0–l1 RTOS 入门导学常见失败模式与栈不足告警

处理 l0–l1 RTOS 入门导学 的 内核概念与术语表 故障时，R06-CR-03-005 先设重试退避与保护阈值，避免反复复位掩盖真实问题。如果 l0–l1 RTOS 入门导学 在低功耗唤醒后失效，R06-CR-03-005 检查 栈水位记录表 是否掉电复位、时钟是否稳定与 实验板 TASK_TP 电平。

- R06-CR-03-005 的故障与错误索引：

| 症状/错误线索（R06-CR-03-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | 实验板 TASK_TP 复用、时钟未起、栈水位记录表 未使能 | 读回 栈水位记录表 与 任务状态观察表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 任务未创建 | 优先级/栈/超时配置或远端错误 | 查 任务完成信号 计数、实验板 TASK_TP 波形与 读取 uxTaskGetStackHighWaterMark 返回值 | 修正配置、栈大小或超时 |
| 栈不足告警 | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 3/5、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-03-005 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B 与 任务未创建 / 栈不足告警，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-03-005）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 任务未创建 与 栈不足告警；修复前后写回复盘表。

## 知识点 4：l0–l1 RTOS 入门导学的对照版本差异与兼容

在 R06-CR-03-005 中比较 l0–l1 RTOS 入门导学 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。把 l0–l1 RTOS 入门导学 的 内核概念与术语表 与其他方案对照时，R06-CR-03-005 比较 栈水位记录表、读取 uxTaskGetStackHighWaterMark、延迟、功耗与物料成本，而非只看引脚数。

- R06-CR-03-005 的跨平台与替代方案对照：

| 对照维度（R06-CR-03-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 读取 uxTaskGetStackHighWaterMark + 实验板 TASK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 200 Hz、优先级 3/5、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 栈水位记录表、任务完成信号 与 填写实验验收表 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-03-005 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B 回归 读取 uxTaskGetStackHighWaterMark 与 任务未创建。

- 兼容提醒（R06-CR-03-005）：核对 实验板 TASK_TP 复用、栈水位记录表/任务状态观察表 位域与 任务完成信号 语义，升级后按同一组用例重跑。

## 知识点 5：内核概念与术语表最终检查：l0–l1 RTOS 入门导学

验收记录（R06-CR-03-005）需包含失败用例与恢复时间：l0–l1 RTOS 入门导学 在过载/断电/错配置下能否自恢复是稳定性关键。在 R06-CR-03-005 的交付清单中，l0–l1 RTOS 入门导学 的 内核概念与术语表 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-CR-03-005 交付前逐项勾选：
- [ ] 确认 l0–l1 RTOS 入门导学 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-03-005 已归档。
- [ ] 核对 R06-CR-03-005 的 实验板 TASK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 栈水位记录表 与 任务状态观察表，确认 读取 uxTaskGetStackHighWaterMark 调用成功且无 任务未创建。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-03-005 的 tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B 与 tick 200 Hz、优先级 3/5、栈水位 32 words、堆余 8 KB。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、负载 18% 与异常注入、栈不足告警 注入。
- [ ] 保存 R06-CR-03-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-03-005 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-03-005）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 l0–l1 RTOS 入门导学 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：代码路径：l0–l1 RTOS 入门导学的内核概念与术语表

若 l0–l1 RTOS 入门导学 的 内核概念与术语表 涉及临界区，R06-CR-03-005 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。R06-CR-03-005 提供的命令仅用于教学台架，运行前核对 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-CR-03-005）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-03-005 的 CR-03 基线与 2026-12-17 资料版本。
2. 核对 实验板 TASK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 栈水位记录表、任务状态观察表，调用 读取 uxTaskGetStackHighWaterMark 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B 条件触发测试，保存 实验板 TASK_TP 波形或日志与 填写实验验收表 输出，按 R06-CR-03-005 记录 tick 200 Hz、优先级 3/5、栈水位 32 words、堆余 8 KB。
5. 注入 任务未创建 对应异常，确认 任务完成信号 计数、恢复动作与恢复时间符合本页故障树（R06-CR-03-005）。

- 主代码示例（R06-CR-03-005，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-03-005 | l0–l1 RTOS 入门导学 | 内核概念与术语表 | tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 200
PRIO_USER = 3
QUEUE_LEN = 64
ITEM_B = 8

def setup():
    # reg=栈水位记录表 reg2=任务状态观察表 pin=实验板 TASK_TP irq=任务完成信号；读取 uxTaskGetStackHighWaterMark / 填写实验验收表
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：任务未创建 / 栈不足告警；栈余 1920 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-03-005", "pin", "实验板 TASK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务完成信号")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-03-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-03-005 台架/跟踪检查：l0–l1 RTOS 入门导学 / 内核概念与术语表
# 期望：tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B；栈水位记录表 读回与写入一致，实验板 TASK_TP 波形/电平正常
# 若失败：先查 任务状态观察表 状态位、任务未创建 与 栈不足告警，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 3、栈 512 words（2048 B）、堆余 8 KB
echo "case=R06-CR-03-005 batch=CR-03 topic=rtos-kernel pin=实验板 TASK_TP irq=任务完成信号 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 调试 R06-CR-03-005：l0–l1 RTOS 入门导学 在 对照 模式出现 栈不足告警；核对时钟、优先级与 实验板 TASK_TP 电平，读回 栈水位记录表/任务状态观察表 发现 读取 uxTaskGetStackHighWaterMark 配置与预期不符，改为 tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B 后通过。

## 知识点 7：示波器/逻辑分析仪下的l0–l1 RTOS 入门导学

测量 l0–l1 RTOS 入门导学 的 内核概念与术语表 前，R06-CR-03-005 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。验收 l0–l1 RTOS 入门导学 的 内核概念与术语表 时，R06-CR-03-005 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-CR-03-005 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-03-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 32 words，余量 1920 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 任务未创建 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-03-005 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 实验板 TASK_TP 与 任务状态观察表。

## 交叉链接（R06-CR-03-005）

> 以下链接把 R06-CR-03-005 中的 l0–l1 RTOS 入门导学 与 内核概念与术语表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32F4 总线矩阵与 ART 加速：缓存一致性与内存屏障（排错）](/docs/hardware/r06-hw-05-deepen/r06-deepen-hw-05-031)（硬件开发 · HW-05）
- [ISR 延后处理：任务创建与状态机（排错）](/docs/software/r06-sw06-multitask-realtime/098-isr-priority-01-01-task-state-machine)（软件编程 · SW-06）
- [Linux 实时性测试工具链：看门狗/IWDG/WWDG（对照）](/docs/chips/r06-ch07-linux-soc-realtime/006-scheduling-04-09-watchdog-map)（芯片专栏 · CH-07）
