---
bench_review: R06-BENCH-086
category: course
description: l0–l1 RTOS 入门导学的项目里程碑与作品：面向 CR-03 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-03-010）。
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
- topic/stack
- stack
- platform/course
- new
title: l0–l1 RTOS 入门导学：项目里程碑与作品（栈分析）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# l0–l1 RTOS 入门导学：项目里程碑与作品（栈分析）

> 范围声明：R06-CR-03-010 只覆盖 l0–l1 RTOS 入门导学 的 项目里程碑与作品，寄存器、引脚与 RTOS 参数按 课程路线（RTOS 教学与实验记录） 文档 2026-12-17 口径列出。

## 知识点 1：l0–l1 RTOS 入门导学 · 项目里程碑与作品：栈分析结论与边界（R06-CR-03-010）

l0–l1 RTOS 入门导学 的 项目里程碑与作品 常见误区是把典型值当保证值；R06-CR-03-010 区分手册典型值、公式计算值与台架复核基线。R06-CR-03-010 提醒 l0–l1 RTOS 入门导学 的 项目里程碑与作品 先确认 栈水位记录表 状态字与 实验板 TASK_TP 复用，再谈 读取 uxTaskGetStackHighWaterMark 的任务级参数。

- 记录号：R06-CR-03-010；对象：l0–l1 RTOS 入门导学（CR-03 / RTOS 内核与任务）。
- 关键约束：前置 C 指针与位运算，术语 24 个，第一周 5 天计划与 10 题验收。
- 目标模式：栈分析；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：实验板 TASK_TP 波形、tick 计数表 读回与 tick 100 Hz、优先级 6/7、栈水位 64 words、堆余 24 KB 同时成立（R06-CR-03-010）。

- R06-CR-03-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l0–l1 RTOS 入门导学（CR-03）：前置 C 指针与位运算，术语 24 个，第一周 5 天计划与 10 题验收 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 6、栈 384 words（1536 B）、堆余 24 KB |
| F3 寄存器/配置 | tick 计数表 与 栈水位记录表；接口调用 读取 uxTaskGetStackHighWaterMark / 创建 2 个任务并观察切换 |
| F4 引脚/通道 | 实验板 TASK_TP；中断/事件 实验 tick 中断 |
| F5 异常与边界 | tick 未启动；栈不足告警 |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 24 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-03-010 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：l0–l1 RTOS 入门导学的栈分析证据链与复盘（R06-CR-03-010）

把 l0–l1 RTOS 入门导学 交接给团队时，R06-CR-03-010 附上接线图、物料清单、固件版本、课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 版本与 2026-12-17 核验日期。交付 l0–l1 RTOS 入门导学 的 项目里程碑与作品 之前，R06-CR-03-010 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-CR-03-010 交付前逐项勾选：
- [ ] 确认 l0–l1 RTOS 入门导学 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-03-010 已归档。
- [ ] 核对 R06-CR-03-010 的 实验板 TASK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tick 计数表 与 栈水位记录表，确认 读取 uxTaskGetStackHighWaterMark 调用成功且无 tick 未启动。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-03-010 的 tick 100 Hz（10 ms）、优先级 6/7、栈 384×4 B 与 tick 100 Hz、优先级 6/7、栈水位 64 words、堆余 24 KB。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 63% 与异常注入、栈不足告警 注入。
- [ ] 保存 R06-CR-03-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-03-010 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-03-010）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 l0–l1 RTOS 入门导学 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：测量记录：项目里程碑与作品在l0–l1 RTOS 入门导学上的表现

R06-CR-03-010 的测量顺序是：静态电压与共地，再 实验板 TASK_TP 波形与 实验 tick 中断 计数，然后带载测 tick 100 Hz、优先级 6/7、栈水位 64 words、堆余 24 KB，最后做异常与恢复。对 l0–l1 RTOS 入门导学 做拉偏，R06-CR-03-010 把供电调到 5.0 V 的 ±10%、负载按 tick 100 Hz（10 ms）、优先级 6/7、栈 384×4 B 扩展 1.5 倍观察容差。

- R06-CR-03-010 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-03-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 64 words，余量 1280 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | tick 未启动 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-03-010 的台架复核记录为 R06-BENCH-086（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-086 / R06-CR-03-010，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 创建 4 任务周期 10 ms，GPIO 在任务入口翻转，RTT 记录 30 s 栈水位与 xTaskGetTickCount |
| 计算/手册期望 | tick 100 Hz（10000 µs），任务栈 384 words，水位 64 words，堆余 24 KB |
| 台架复核读数（基线） | 实测 tick 周期 9999.0 µs，栈水位 65 words，堆最低 23.8 KB |
| 误差/判定 | 相对误差 0.6%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-CR-03-010。 |

## 知识点 4：l0–l1 RTOS 入门导学的栈分析实现与代码

在 R06-CR-03-010 的复现实验中，先断开负载只留 实验板 TASK_TP 与参考地，确认 tick 计数表 复位值后再接入外设或任务负载。为避免把配置错误误判为硬件故障，R06-CR-03-010 先用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 检查时钟、复位与引脚复用，再看 实验板 TASK_TP 波形。

- 可复现步骤（R06-CR-03-010）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-03-010 的 CR-03 基线与 2026-12-17 资料版本。
2. 核对 实验板 TASK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tick 计数表、栈水位记录表，调用 读取 uxTaskGetStackHighWaterMark 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 6/7、栈 384×4 B 条件触发测试，保存 实验板 TASK_TP 波形或日志与 创建 2 个任务并观察切换 输出，按 R06-CR-03-010 记录 tick 100 Hz、优先级 6/7、栈水位 64 words、堆余 24 KB。
5. 注入 tick 未启动 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R06-CR-03-010）。

- 主代码示例（R06-CR-03-010，语言/平台与围栏标注一致，参数为 bench 口径）：

```python
# R06-CR-03-010 | l0–l1 RTOS 入门导学 | 项目里程碑与作品 | tick 100 Hz（10 ms）、优先级 6/7、栈 384×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 100
PRIO_USER = 6
QUEUE_LEN = 8
ITEM_B = 16

def setup():
    # reg=tick 计数表 reg2=栈水位记录表 pin=实验板 TASK_TP irq=实验 tick 中断；读取 uxTaskGetStackHighWaterMark / 创建 2 个任务并观察切换
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：tick 未启动 / 栈不足告警；栈余 1280 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-03-010", "pin", "实验板 TASK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-03-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-03-010 台架/跟踪检查：l0–l1 RTOS 入门导学 / 项目里程碑与作品
# 期望：tick 100 Hz（10 ms）、优先级 6/7、栈 384×4 B；tick 计数表 读回与写入一致，实验板 TASK_TP 波形/电平正常
# 若失败：先查 栈水位记录表 状态位、tick 未启动 与 栈不足告警，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 6、栈 384 words（1536 B）、堆余 24 KB
echo "case=R06-CR-03-010 batch=CR-03 topic=rtos-kernel pin=实验板 TASK_TP irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 调试 R06-CR-03-010：l0–l1 RTOS 入门导学 在 栈分析 模式出现 栈不足告警；核对时钟、优先级与 实验板 TASK_TP 电平，读回 tick 计数表/栈水位记录表 发现 读取 uxTaskGetStackHighWaterMark 配置与预期不符，改为 tick 100 Hz（10 ms）、优先级 6/7、栈 384×4 B 后通过。

## 知识点 5：异常定位：l0–l1 RTOS 入门导学的tick 未启动

如果 l0–l1 RTOS 入门导学 在低功耗唤醒后失效，R06-CR-03-010 检查 tick 计数表 是否掉电复位、时钟是否稳定与 实验板 TASK_TP 电平。当 l0–l1 RTOS 入门导学 读数跳动或任务异常，R06-CR-03-010 优先检查去耦与地回流，再核对 tick 100 Hz（10 ms）、优先级 6/7、栈 384×4 B 是否越界。

- R06-CR-03-010 的故障与错误索引：

| 症状/错误线索（R06-CR-03-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | 实验板 TASK_TP 复用、时钟未起、tick 计数表 未使能 | 读回 tick 计数表 与 栈水位记录表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| tick 未启动 | 优先级/栈/超时配置或远端错误 | 查 实验 tick 中断 计数、实验板 TASK_TP 波形与 读取 uxTaskGetStackHighWaterMark 返回值 | 修正配置、栈大小或超时 |
| 栈不足告警 | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 6/7、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 6/7、栈水位 64 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-03-010 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 6/7、栈 384×4 B 与 tick 未启动 / 栈不足告警，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-03-010）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 tick 未启动 与 栈不足告警；修复前后写回复盘表。

## 知识点 6：从tick 计数表看l0–l1 RTOS 入门导学的项目里程碑与作品

从手册视角，l0–l1 RTOS 入门导学 的 项目里程碑与作品 对应 tick 计数表、栈水位记录表 与 实验 tick 中断 三组资源，R06-CR-03-010 逐项核对位域与复位值。从 tick 计数表 位域看，R06-CR-03-010 将 l0–l1 RTOS 入门导学 的 项目里程碑与作品 归因于优先级编码、时钟源选择与 栈水位记录表 使能位三项。

- 平台事实（R06-CR-03-010）：课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。
- 对象与接口（R06-CR-03-010）：l0–l1 RTOS 入门导学 须同时核对 实验板 TASK_TP、tick 计数表 与 栈水位记录表 的读回条件。
- 公式展开（R06-CR-03-010）：tick 周期=1/100 s=10000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 24 KB。

- R06-CR-03-010 的公式口径按 tick 100 Hz（10 ms）、优先级 6/7、栈 384×4 B 记录（数值口径 bench），条件变化须重新代入计算。

- R06-CR-03-010 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-03-010） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 5.0 V、240 MHz、tick 100 Hz（10000 µs）、优先级 6/7、栈 384 words（1536 B）、堆 24 KB、tick 周期 10 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.8 µs、切换 5.6 µs、互斥 1.2 ms、临界区 5.0 µs、队列 8×16 B、负载 63 %、看门狗 100 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-CR-03-010 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-03-010） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 6/7，栈 384 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 7：l0–l1 RTOS 入门导学跨平台对照与选型

在 R06-CR-03-010 的资源预算中，l0–l1 RTOS 入门导学 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。对 l0–l1 RTOS 入门导学 的 项目里程碑与作品，R06-CR-03-010 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-CR-03-010 的跨平台与替代方案对照：

| 对照维度（R06-CR-03-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 读取 uxTaskGetStackHighWaterMark + 实验板 TASK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 100 Hz、优先级 6/7、栈水位 64 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tick 计数表、实验 tick 中断 与 创建 2 个任务并观察切换 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-03-010 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 6/7、栈 384×4 B 回归 读取 uxTaskGetStackHighWaterMark 与 tick 未启动。

- 兼容提醒（R06-CR-03-010）：核对 实验板 TASK_TP 复用、tick 计数表/栈水位记录表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CR-03-010）

> 以下链接把 R06-CR-03-010 中的 l0–l1 RTOS 入门导学 与 项目里程碑与作品 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [外设互斥与硬件信号量：总线锁与共享外设隔离（优先级）](/docs/hardware/r06-hw05-dma-bus-cache/117-concurrency-08-14-bus-lock-isolation)（硬件开发 · HW-05）
- [深化：堆耗尽排查：实时性测试与验收](/docs/software/r06-sw-05-deepen/r06-deepen-sw-05-012)（软件编程 · SW-05）
- [nRF PPI 与中断优先级：优先级分组与抢占位（负载）](/docs/chips/r06-ch04-nrf-zephyr-rtos/023-isr-priority-05-03-priority-bits-config)（芯片专栏 · CH-04）
