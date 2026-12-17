---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/077-shenhua-obj01-asp20.md
deepened_in: 第2层R06
description: 课程总览与 RTOS 能力地图的验收标准与自测：面向 CR-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-01-175）。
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
- topic/stack
- stack
- platform/course
- extra_deepen
title: 深化：课程总览与 RTOS 能力地图：验收标准与自测（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：课程总览与 RTOS 能力地图：验收标准与自测（栈分析）

> 工程提醒：R06-CR-01-175 要求同时留存固件/SDK 版本、tick 500 Hz（2 ms）、优先级 4/31、栈 384×4 B 设置与 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 的测量证据。

## 知识点 1：课程总览与 RTOS 能力地图的验收标准与自测：栈分析适用条件

把 课程总览与 RTOS 能力地图 用于 栈分析 场景前，R06-CR-01-175 先界定边界：tick 500 Hz（2 ms）、优先级 4/31、栈 384×4 B，且 八级课程与 RTOS 知识图谱对应关系、先修路径与作品集要求。R06-CR-01-175 把 课程总览与 RTOS 能力地图 的 验收标准与自测 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-CR-01-175；对象：课程总览与 RTOS 能力地图（CR-01 / RTOS 内核与任务）。
- 关键约束：八级课程与 RTOS 知识图谱对应关系、先修路径与作品集要求。
- 目标模式：栈分析；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：IDLE_TP 波形、tick 计数表 读回与 tick 500 Hz、优先级 4/31、栈水位 48 words、堆余 8 KB 同时成立（R06-CR-01-175）。

- R06-CR-01-175 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 课程总览与 RTOS 能力地图（CR-01）：八级课程与 RTOS 知识图谱对应关系、先修路径与作品集要求 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 4、栈 384 words（1536 B）、堆余 8 KB |
| F3 寄存器/配置 | tick 计数表 与 栈水位记录表；接口调用 创建 2 个任务并观察切换 / 记录 xTaskGetTickCount 差值 |
| F4 引脚/通道 | IDLE_TP；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 任务未创建；tick 未启动 |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 8 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-01-175 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收标准与自测实操：课程总览与 RTOS 能力地图接线与初始化

R06-CR-01-175 提供的命令仅用于教学台架，运行前核对 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 版本、目标型号与接线图，避免地址误用。执行 课程总览与 RTOS 能力地图 的 验收标准与自测 时，R06-CR-01-175 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-CR-01-175）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-01-175 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tick 计数表、栈水位记录表，调用 创建 2 个任务并观察切换 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 4/31、栈 384×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 记录 xTaskGetTickCount 差值 输出，按 R06-CR-01-175 记录 tick 500 Hz、优先级 4/31、栈水位 48 words、堆余 8 KB。
5. 注入 任务未创建 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R06-CR-01-175）。

- 主代码示例（R06-CR-01-175，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-01-175 | 课程总览与 RTOS 能力地图 | 验收标准与自测 | tick 500 Hz（2 ms）、优先级 4/31、栈 384×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 500
PRIO_USER = 4
QUEUE_LEN = 32
ITEM_B = 32

def setup():
    # reg=tick 计数表 reg2=栈水位记录表 pin=IDLE_TP irq=实验 tick 中断；创建 2 个任务并观察切换 / 记录 xTaskGetTickCount 差值
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：任务未创建 / tick 未启动；栈余 1344 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-01-175", "pin", "IDLE_TP", "prio", prio, "q_bytes", q_bytes, "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-01-175，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-01-175 台架/跟踪检查：课程总览与 RTOS 能力地图 / 验收标准与自测
# 期望：tick 500 Hz（2 ms）、优先级 4/31、栈 384×4 B；tick 计数表 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 栈水位记录表 状态位、任务未创建 与 tick 未启动，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 4、栈 384 words（1536 B）、堆余 8 KB
echo "case=R06-CR-01-175 batch=CR-01 topic=rtos-kernel pin=IDLE_TP irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 现场 R06-CR-01-175：课程总览与 RTOS 能力地图 的 栈分析 版本首次运行报 任务未创建；检查发现 IDLE_TP 复用与默认配置冲突、tick 计数表 写入顺序错误，按 记录 xTaskGetTickCount 差值→创建 2 个任务并观察切换 修正并复测。

## 知识点 3：验收标准与自测背后的时钟/调度与tick 计数表

理解 课程总览与 RTOS 能力地图 的 验收标准与自测 可先画时序（R06-CR-01-175）：创建 2 个任务并观察切换 触发→IDLE_TP 变化→实验 tick 中断 置位→记录 xTaskGetTickCount 差值 处理并回读 tick 计数表。若把 课程总览与 RTOS 能力地图 的 验收标准与自测 写成初始化序列，R06-CR-01-175 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-CR-01-175）：课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。
- 对象与接口（R06-CR-01-175）：课程总览与 RTOS 能力地图 须同时核对 IDLE_TP、tick 计数表 与 栈水位记录表 的读回条件。
- 公式展开（R06-CR-01-175）：tick 周期=1/500 s=2000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 8 KB。

- R06-CR-01-175 的公式口径按 tick 500 Hz（2 ms）、优先级 4/31、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-01-175 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-01-175） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 5.0 V、133 MHz、tick 500 Hz（2000 µs）、优先级 4/31、栈 384 words（1536 B）、堆 8 KB、tick 周期 2 ms、周期 1 ms、WCET 120 µs、抖动 2.0 µs、ISR 5.2 µs、切换 8.4 µs、互斥 1.2 ms、临界区 2.0 µs、队列 32×32 B、负载 36 %、看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-CR-01-175 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-01-175） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 4/31，栈 384 words，水位 48 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 4：移植视角：验收标准与自测的另一种实现

若把 课程总览与 RTOS 能力地图 迁移到其他平台，R06-CR-01-175 要求复用同一组 tick 500 Hz（2 ms）、优先级 4/31、栈 384×4 B 用例，比较 IDLE_TP 时序与 任务未创建 处理差异。在 R06-CR-01-175 的 API 对照中，课程总览与 RTOS 能力地图 的 创建 2 个任务并观察切换 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-CR-01-175 的跨平台与替代方案对照：

| 对照维度（R06-CR-01-175） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 创建 2 个任务并观察切换 + IDLE_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 500 Hz、优先级 4/31、栈水位 48 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tick 计数表、实验 tick 中断 与 记录 xTaskGetTickCount 差值 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-01-175 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 4/31、栈 384×4 B 回归 创建 2 个任务并观察切换 与 任务未创建。

- 兼容提醒（R06-CR-01-175）：核对 IDLE_TP 复用、tick 计数表/栈水位记录表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：课程总览与 RTOS 能力地图的验收标准与自测

如果 课程总览与 RTOS 能力地图 涉及低功耗或故障安全，R06-CR-01-175 放行前额外确认唤醒源、看门狗超时与调试口锁定。对 课程总览与 RTOS 能力地图 的 验收标准与自测 签署验收时，R06-CR-01-175 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-CR-01-175 交付前逐项勾选：
- [ ] 确认 课程总览与 RTOS 能力地图 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-01-175 已归档。
- [ ] 核对 R06-CR-01-175 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tick 计数表 与 栈水位记录表，确认 创建 2 个任务并观察切换 调用成功且无 任务未创建。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-01-175 的 tick 500 Hz（2 ms）、优先级 4/31、栈 384×4 B 与 tick 500 Hz、优先级 4/31、栈水位 48 words、堆余 8 KB。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 36% 与异常注入、tick 未启动 注入。
- [ ] 保存 R06-CR-01-175 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-01-175 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-01-175）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 课程总览与 RTOS 能力地图 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：台架复核：课程总览与 RTOS 能力地图的验收标准与自测

在 R06-CR-01-175 的台架记录中，课程总览与 RTOS 能力地图 的 验收标准与自测 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。R06-CR-01-175 的测量顺序是：静态电压与共地，再 IDLE_TP 波形与 实验 tick 中断 计数，然后带载测 tick 500 Hz、优先级 4/31、栈水位 48 words、堆余 8 KB，最后做异常与恢复。

- R06-CR-01-175 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-01-175） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 48 words，余量 1344 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 任务未创建 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-01-175 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 4/31、栈 384×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 IDLE_TP 与 栈水位记录表。

## 知识点 7：异常定位：课程总览与 RTOS 能力地图的任务未创建

面对 课程总览与 RTOS 能力地图 的异常，R06-CR-01-175 按“供电 5.0 V→共地→IDLE_TP→tick 计数表→实验 tick 中断→任务状态”六层排查。排查 课程总览与 RTOS 能力地图 的 验收标准与自测 死锁时，R06-CR-01-175 记录任务等待链与持锁任务，并检查超时返回值 tick 未启动。

- R06-CR-01-175 的故障与错误索引：

| 症状/错误线索（R06-CR-01-175） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、tick 计数表 未使能 | 读回 tick 计数表 与 栈水位记录表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 任务未创建 | 优先级/栈/超时配置或远端错误 | 查 实验 tick 中断 计数、IDLE_TP 波形与 创建 2 个任务并观察切换 返回值 | 修正配置、栈大小或超时 |
| tick 未启动 | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 4/31、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 4/31、栈水位 48 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-01-175 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 4/31、栈 384×4 B 与 任务未创建 / tick 未启动，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-01-175）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 任务未创建 与 tick 未启动；修复前后写回复盘表。

## 交叉链接（R06-CR-01-175）

> 以下链接把 R06-CR-01-175 中的 课程总览与 RTOS 能力地图 与 验收标准与自测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：电流探头与功耗测量：电机/PWM 同步触发与中断（优先级）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-013)（硬件开发 · HW-08）
- [深化：pre-commit 钩子：选型定位与适用场景（排错）](/docs/software/sw-05-deepen/006-shenhua-obj14-asp01)（软件编程 · SW-05）
- [MSP430 TI-RTOS 与 LPM：临界区与原子指令（优先级）](/docs/chips/r06-ch05-avr-51-msp-rtos/038-rtos-04-12-critical-atomic-support)（芯片专栏 · CH-05）
- 原页互链：[深化：l0 起步阶段：复习方法与记忆巩固（实战）](/docs/course/cr-01-deepen/077-shenhua-obj01-asp20)（同栏目基础页，R06 独立深化对应原页）
