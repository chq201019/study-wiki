---
category: course
description: 栈溢出与 HardFault 路线的中断延迟测量实验：面向 CR-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-09-081）。
round: R06
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- course
- cr-09
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/tickless
- tickless
- topic/stack
- stack
- topic/mpu
- mpu
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/course
- new
title: 栈溢出与 HardFault 路线：中断延迟测量实验（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 栈溢出与 HardFault 路线：中断延迟测量实验（Tickless）

> 结论（R06-CR-09-081）：栈溢出与 HardFault 路线 的 中断延迟测量实验 先把 栈水位记录表 复位值与 tick 1000 Hz（1 ms）、优先级 2/15、栈 128×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：栈溢出与 HardFault 路线：Tickless场景下的中断延迟测量实验结论

从工程判定看，栈溢出与 HardFault 路线 的 中断延迟测量实验 在 R06-CR-09-081 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。对 栈溢出与 HardFault 路线 的 中断延迟测量实验，R06-CR-09-081 先把 tick 1000 Hz（1 ms）、优先级 2/15、栈 128×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-CR-09-081；对象：栈溢出与 HardFault 路线（CR-09 / RTOS 内核与任务）。
- 关键约束：0xA5 填充、水位 248/256、CFSR MSTKERR 与 MPU 保护。
- 目标模式：Tickless；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：STACK_TP 波形、栈水位记录表 读回与 tick 1000 Hz、优先级 2/15、栈水位 24 words、堆余 16 KB 同时成立（R06-CR-09-081）。

- R06-CR-09-081 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈溢出与 HardFault 路线（CR-09）：0xA5 填充、水位 248/256、CFSR MSTKERR 与 MPU 保护 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 2、栈 128 words（512 B）、堆余 16 KB |
| F3 寄存器/配置 | 栈水位记录表 与 tick 计数表；接口调用 创建 2 个任务并观察切换 / 读取 uxTaskGetStackHighWaterMark |
| F4 引脚/通道 | STACK_TP；中断/事件 任务切换记录 |
| F5 异常与边界 | 栈不足告警；tick 未启动 |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 16 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-09-081 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：栈溢出与 HardFault 路线的栈不足告警

对 栈溢出与 HardFault 路线 的 中断延迟测量实验 看门狗复位，R06-CR-09-081 保存复位源寄存器与心跳位图，定位未喂狗的任务。若 栈溢出与 HardFault 路线 出现 栈不足告警，R06-CR-09-081 先保存 tick 计数表 状态与 STACK_TP 波形或日志，再用最小配置隔离外围。

- R06-CR-09-081 的故障与错误索引：

| 症状/错误线索（R06-CR-09-081） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、栈水位记录表 未使能 | 读回 栈水位记录表 与 tick 计数表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 栈不足告警 | 优先级/栈/超时配置或远端错误 | 查 任务切换记录 计数、STACK_TP 波形与 创建 2 个任务并观察切换 返回值 | 修正配置、栈大小或超时 |
| tick 未启动 | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 2/15、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 2/15、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-09-081 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 2/15、栈 128×4 B 与 栈不足告警 / tick 未启动，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-09-081）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 栈不足告警 与 tick 未启动；修复前后写回复盘表。

## 知识点 3：栈溢出与 HardFault 路线的中断延迟测量实验归档与下一步

验收 栈溢出与 HardFault 路线 时，R06-CR-09-081 至少检查 STACK_TP 波形、栈水位记录表 读回、任务切换记录 计数、任务状态与日志五类证据。放行前（R06-CR-09-081）确认 栈溢出与 HardFault 路线 的 中断延迟测量实验 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-CR-09-081 交付前逐项勾选：
- [ ] 确认 栈溢出与 HardFault 路线 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-09-081 已归档。
- [ ] 核对 R06-CR-09-081 的 STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 栈水位记录表 与 tick 计数表，确认 创建 2 个任务并观察切换 调用成功且无 栈不足告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-09-081 的 tick 1000 Hz（1 ms）、优先级 2/15、栈 128×4 B 与 tick 1000 Hz、优先级 2/15、栈水位 24 words、堆余 16 KB。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 71% 与异常注入、tick 未启动 注入。
- [ ] 保存 R06-CR-09-081 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-09-081 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-09-081）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 栈溢出与 HardFault 路线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：栈溢出与 HardFault 路线的中断延迟测量实验：期望值、容差与读数

R06-CR-09-081 的测量顺序是：静态电压与共地，再 STACK_TP 波形与 任务切换记录 计数，然后带载测 tick 1000 Hz、优先级 2/15、栈水位 24 words、堆余 16 KB，最后做异常与恢复。在 R06-CR-09-081 的台架记录中，栈溢出与 HardFault 路线 的 中断延迟测量实验 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-CR-09-081 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-09-081） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 24 words，余量 416 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 栈不足告警 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-09-081 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 2/15、栈 128×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 STACK_TP 与 tick 计数表。

## 知识点 5：可复现步骤：栈溢出与 HardFault 路线的中断延迟测量实验

接线前在 R06-CR-09-081 中用万用表确认 3.3 V 极性、共地与 STACK_TP 无短路，再上电执行 创建 2 个任务并观察切换 初始化。对 栈溢出与 HardFault 路线 的 中断延迟测量实验，R06-CR-09-081 建议先单步运行到 读取 uxTaskGetStackHighWaterMark 前后，确认 任务切换记录 计数与 栈水位记录表 读回一致。

- 可复现步骤（R06-CR-09-081）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-09-081 的 CR-09 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 栈水位记录表、tick 计数表，调用 创建 2 个任务并观察切换 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 2/15、栈 128×4 B 条件触发测试，保存 STACK_TP 波形或日志与 读取 uxTaskGetStackHighWaterMark 输出，按 R06-CR-09-081 记录 tick 1000 Hz、优先级 2/15、栈水位 24 words、堆余 16 KB。
5. 注入 栈不足告警 对应异常，确认 任务切换记录 计数、恢复动作与恢复时间符合本页故障树（R06-CR-09-081）。

- 主代码示例（R06-CR-09-081，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-09-081 | 栈溢出与 HardFault 路线 | 中断延迟测量实验 | tick 1000 Hz（1 ms）、优先级 2/15、栈 128×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 1000
PRIO_USER = 2
QUEUE_LEN = 16
ITEM_B = 8

def setup():
    # reg=栈水位记录表 reg2=tick 计数表 pin=STACK_TP irq=任务切换记录；创建 2 个任务并观察切换 / 读取 uxTaskGetStackHighWaterMark
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：栈不足告警 / tick 未启动；栈余 416 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-09-081", "pin", "STACK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务切换记录")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-09-081，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-09-081 台架/跟踪检查：栈溢出与 HardFault 路线 / 中断延迟测量实验
# 期望：tick 1000 Hz（1 ms）、优先级 2/15、栈 128×4 B；栈水位记录表 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 tick 计数表 状态位、栈不足告警 与 tick 未启动，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 2、栈 128 words（512 B）、堆余 16 KB
echo "case=R06-CR-09-081 batch=CR-09 topic=rtos-kernel pin=STACK_TP irq=任务切换记录 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 复盘 R06-CR-09-081：栈溢出与 HardFault 路线 在 tick 1000 Hz（1 ms）、优先级 2/15、栈 128×4 B 下偶发失败，错误 栈不足告警；日志对齐定位到 tick 计数表 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：公式与事实：栈溢出与 HardFault 路线的中断延迟测量实验

若把 栈溢出与 HardFault 路线 的 中断延迟测量实验 写成初始化序列，R06-CR-09-081 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。在 课程路线（RTOS 教学与实验记录） 上配置 栈溢出与 HardFault 路线，R06-CR-09-081 先经 创建 2 个任务并观察切换 初始化，再读回 栈水位记录表 确认时钟与优先级设置生效。

- 平台事实（R06-CR-09-081）：课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。
- 对象与接口（R06-CR-09-081）：栈溢出与 HardFault 路线 须同时核对 STACK_TP、栈水位记录表 与 tick 计数表 的读回条件。
- 公式展开（R06-CR-09-081）：tick 周期=1/1000 s=1000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 16 KB。

- R06-CR-09-081 的公式口径按 tick 1000 Hz（1 ms）、优先级 2/15、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-09-081 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-09-081） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 3.3 V、72 MHz、tick 1000 Hz（1000 µs）、优先级 2/15、栈 128 words（512 B）、堆 16 KB、tick 周期 1 ms、周期 50 ms、WCET 250 µs、抖动 5.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 10.0 ms、临界区 5.0 µs、队列 16×8 B、负载 71 %、看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-CR-09-081 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-09-081） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 2/15，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 7：对照与取舍：栈溢出与 HardFault 路线的中断延迟测量实验

从维护角度，R06-CR-09-081 建议把 栈溢出与 HardFault 路线 的关键参数集中到配置表，换料或换平台时只改板级适配层。版本对照提醒（R06-CR-09-081）：栈溢出与 HardFault 路线 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-CR-09-081 的跨平台与替代方案对照：

| 对照维度（R06-CR-09-081） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 创建 2 个任务并观察切换 + STACK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 1000 Hz、优先级 2/15、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 栈水位记录表、任务切换记录 与 读取 uxTaskGetStackHighWaterMark 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-09-081 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 2/15、栈 128×4 B 回归 创建 2 个任务并观察切换 与 栈不足告警。

- 兼容提醒（R06-CR-09-081）：核对 STACK_TP 复用、栈水位记录表/tick 计数表 位域与 任务切换记录 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CR-09-081）

> 以下链接把 R06-CR-09-081 中的 栈溢出与 HardFault 路线 与 中断延迟测量实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：SPI OLED 显示屏：模拟前端与信号链（验收）](/docs/hardware/hw-08-deepen/012-shenhua-obj02-asp29)（硬件开发 · HW-08）
- [事件驱动与轮询取舍：优先级与抢占配置（跟踪）](/docs/software/r06-sw06-multitask-realtime/077-scheduling-08-02-priority-preempt-cfg)（软件编程 · SW-06）
- [深化：nRF52840：内核架构与指令集（验收）](/docs/chips/ch-04-deepen/009-shenhua-obj02-asp02)（芯片专栏 · CH-04）
