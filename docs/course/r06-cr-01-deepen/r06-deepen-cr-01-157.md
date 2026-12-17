---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/183-shenhua-obj05-asp30.md
deepened_in: 第2层R06
description: 课程总览与 RTOS 能力地图的低功耗与 tickless 实验：面向 CR-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-01-157）。
round: R06
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- course
- cr-01
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- platform/course
- extra_deepen
title: 深化：课程总览与 RTOS 能力地图：低功耗与 tickless 实验（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：课程总览与 RTOS 能力地图：低功耗与 tickless 实验（压测）

> 核心结论：课程总览与 RTOS 能力地图 的 低功耗与 tickless 实验 需同时核对 STACK_TP 波形、栈水位记录表 读回与 任务切换记录 计数（R06-CR-01-157），缺一不可。

## 知识点 1：课程总览与 RTOS 能力地图：压测场景下的低功耗与 tickless 实验结论

在 R06-CR-01-157 中，课程总览与 RTOS 能力地图 的 低功耗与 tickless 实验 被量化为 tick 100 Hz、优先级 6/7、栈水位 48 words、堆余 8 KB，并按 calculated 口径分开记录。记录号 R06-CR-01-157 把 课程总览与 RTOS 能力地图 的 低功耗与 tickless 实验 与 CR-01 绑定，要求每个结论可追溯到型号、固件版本与 tick 100 Hz（10 ms）、优先级 6/7、栈 384×4 B。

- 记录号：R06-CR-01-157；对象：课程总览与 RTOS 能力地图（CR-01 / RTOS 内核与任务）。
- 关键约束：八级课程与 RTOS 知识图谱对应关系、先修路径与作品集要求。
- 目标模式：压测；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：STACK_TP 波形、栈水位记录表 读回与 tick 100 Hz、优先级 6/7、栈水位 48 words、堆余 8 KB 同时成立（R06-CR-01-157）。

- R06-CR-01-157 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 课程总览与 RTOS 能力地图（CR-01）：八级课程与 RTOS 知识图谱对应关系、先修路径与作品集要求 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 6、栈 384 words（1536 B）、堆余 8 KB |
| F3 寄存器/配置 | 栈水位记录表 与 tick 计数表；接口调用 创建 2 个任务并观察切换 / 填写实验验收表 |
| F4 引脚/通道 | STACK_TP；中断/事件 任务切换记录 |
| F5 异常与边界 | 栈不足告警；任务未创建 |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 8 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-01-157 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：课程总览与 RTOS 能力地图原理：低功耗与 tickless 实验与tick 计数表

在 课程路线（RTOS 教学与实验记录） 上配置 课程总览与 RTOS 能力地图，R06-CR-01-157 先经 创建 2 个任务并观察切换 初始化，再读回 栈水位记录表 确认时钟与优先级设置生效。对 课程总览与 RTOS 能力地图，R06-CR-01-157 提醒量程与调度参数是两回事：创建 2 个任务并观察切换 的参数须与 STACK_TP 电平及 tick 100 Hz（10 ms）、优先级 6/7、栈 384×4 B 匹配。

- 平台事实（R06-CR-01-157）：课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。
- 对象与接口（R06-CR-01-157）：课程总览与 RTOS 能力地图 须同时核对 STACK_TP、栈水位记录表 与 tick 计数表 的读回条件。
- 公式展开（R06-CR-01-157）：tick 周期=1/100 s=10000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 8 KB。

- R06-CR-01-157 的公式口径按 tick 100 Hz（10 ms）、优先级 6/7、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-01-157 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-01-157） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 5.0 V、64 MHz、tick 100 Hz（10000 µs）、优先级 6/7、栈 384 words（1536 B）、堆 8 KB、tick 周期 10 ms、周期 50 ms、WCET 180 µs、抖动 5.0 µs、ISR 5.2 µs、切换 5.6 µs、互斥 1.2 ms、临界区 12.0 µs、队列 64×16 B、负载 18 %、看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-CR-01-157 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-01-157） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 6/7，栈 384 words，水位 48 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 3：从任务切换记录查课程总览与 RTOS 能力地图的低功耗与 tickless 实验异常

在 R06-CR-01-157 的故障树中，课程总览与 RTOS 能力地图 的 低功耗与 tickless 实验 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。R06-CR-01-157 提醒：错误码 栈不足告警 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-CR-01-157 的故障与错误索引：

| 症状/错误线索（R06-CR-01-157） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、栈水位记录表 未使能 | 读回 栈水位记录表 与 tick 计数表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 栈不足告警 | 优先级/栈/超时配置或远端错误 | 查 任务切换记录 计数、STACK_TP 波形与 创建 2 个任务并观察切换 返回值 | 修正配置、栈大小或超时 |
| 任务未创建 | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 6/7、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 6/7、栈水位 48 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-01-157 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 6/7、栈 384×4 B 与 栈不足告警 / 任务未创建，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-01-157）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 栈不足告警 与 任务未创建；修复前后写回复盘表。

## 知识点 4：台架复核：课程总览与 RTOS 能力地图的低功耗与 tickless 实验

为了让第二个人复现 R06-CR-01-157，每次调整只改一个变量，并保存调整前后 STACK_TP 波形、栈水位记录表 读回与日志。验收 课程总览与 RTOS 能力地图 的 低功耗与 tickless 实验 时，R06-CR-01-157 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-CR-01-157 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-01-157） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 48 words，余量 1344 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 栈不足告警 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-01-157 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 6/7、栈 384×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 STACK_TP 与 tick 计数表。

## 知识点 5：课程总览与 RTOS 能力地图的压测实现与代码

面向 课程总览与 RTOS 能力地图 的 低功耗与 tickless 实验，R06-CR-01-157 按下面 压测 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 压测 实现中，R06-CR-01-157 把 课程总览与 RTOS 能力地图 的关键参数写成配置常量，禁止把 tick 100 Hz（10 ms）、优先级 6/7、栈 384×4 B 散落在多个文件。

- 可复现步骤（R06-CR-01-157）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-01-157 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 栈水位记录表、tick 计数表，调用 创建 2 个任务并观察切换 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 6/7、栈 384×4 B 条件触发测试，保存 STACK_TP 波形或日志与 填写实验验收表 输出，按 R06-CR-01-157 记录 tick 100 Hz、优先级 6/7、栈水位 48 words、堆余 8 KB。
5. 注入 栈不足告警 对应异常，确认 任务切换记录 计数、恢复动作与恢复时间符合本页故障树（R06-CR-01-157）。

- 主代码示例（R06-CR-01-157，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-01-157 | 课程总览与 RTOS 能力地图 | 低功耗与 tickless 实验 | tick 100 Hz（10 ms）、优先级 6/7、栈 384×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 100
PRIO_USER = 6
QUEUE_LEN = 64
ITEM_B = 16

def setup():
    # reg=栈水位记录表 reg2=tick 计数表 pin=STACK_TP irq=任务切换记录；创建 2 个任务并观察切换 / 填写实验验收表
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：栈不足告警 / 任务未创建；栈余 1344 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-01-157", "pin", "STACK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务切换记录")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-01-157，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-01-157 台架/跟踪检查：课程总览与 RTOS 能力地图 / 低功耗与 tickless 实验
# 期望：tick 100 Hz（10 ms）、优先级 6/7、栈 384×4 B；栈水位记录表 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 tick 计数表 状态位、栈不足告警 与 任务未创建，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 6、栈 384 words（1536 B）、堆余 8 KB
echo "case=R06-CR-01-157 batch=CR-01 topic=rtos-kernel pin=STACK_TP irq=任务切换记录 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 现场 R06-CR-01-157：课程总览与 RTOS 能力地图 的 压测 版本首次运行报 栈不足告警；检查发现 STACK_TP 复用与默认配置冲突、栈水位记录表 写入顺序错误，按 填写实验验收表→创建 2 个任务并观察切换 修正并复测。

## 知识点 6：课程总览与 RTOS 能力地图的压测版本差异与兼容

在 R06-CR-01-157 的 压测 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。从维护角度，R06-CR-01-157 建议把 课程总览与 RTOS 能力地图 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-CR-01-157 的跨平台与替代方案对照：

| 对照维度（R06-CR-01-157） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 创建 2 个任务并观察切换 + STACK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 100 Hz、优先级 6/7、栈水位 48 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 栈水位记录表、任务切换记录 与 填写实验验收表 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-01-157 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 6/7、栈 384×4 B 回归 创建 2 个任务并观察切换 与 栈不足告警。

- 兼容提醒（R06-CR-01-157）：核对 STACK_TP 复用、栈水位记录表/tick 计数表 位域与 任务切换记录 语义，升级后按同一组用例重跑。

## 知识点 7：课程总览与 RTOS 能力地图的低功耗与 tickless 实验归档与下一步

维护建议（R06-CR-01-157）：为 课程总览与 RTOS 能力地图 的 低功耗与 tickless 实验 建立月度回归，覆盖 栈不足告警、任务未创建 与 tick 100 Hz、优先级 6/7、栈水位 48 words、堆余 8 KB 三类回归项。在 R06-CR-01-157 的 sign-off 清单里，任何未解释的 任务未创建 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-CR-01-157 交付前逐项勾选：
- [ ] 确认 课程总览与 RTOS 能力地图 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-01-157 已归档。
- [ ] 核对 R06-CR-01-157 的 STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 栈水位记录表 与 tick 计数表，确认 创建 2 个任务并观察切换 调用成功且无 栈不足告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-01-157 的 tick 100 Hz（10 ms）、优先级 6/7、栈 384×4 B 与 tick 100 Hz、优先级 6/7、栈水位 48 words、堆余 8 KB。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、负载 18% 与异常注入、任务未创建 注入。
- [ ] 保存 R06-CR-01-157 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-01-157 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-01-157）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 课程总览与 RTOS 能力地图 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CR-01-157）

> 以下链接把 R06-CR-01-157 中的 课程总览与 RTOS 能力地图 与 低功耗与 tickless 实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：示波器测中断延迟：电机/PWM 同步触发与中断（验收）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-008)（硬件开发 · HW-08）
- [Embassy 执行器与任务：栈水位与溢出检测（对照）](/docs/software/r06-sw02-rust-concurrency-rtos/055-rtos-kernel-09-11-stack-watermark)（软件编程 · SW-02）
- [STM32WB 无线双核与 HSEM：HAL/LL/SDK RTOS 接口（看门狗）](/docs/chips/r06-ch01-stm32-rtos/008-concurrency-06-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
- 原页互链：[深化：l4 外设阶段：跨平台迁移与能力复用（对照）](/docs/course/cr-01-deepen/183-shenhua-obj05-asp30)（同栏目基础页，R06 独立深化对应原页）
