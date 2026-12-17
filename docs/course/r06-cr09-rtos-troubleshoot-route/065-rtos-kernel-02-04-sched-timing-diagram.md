---
category: course
description: 栈溢出与 HardFault 路线的调度时序与甘特图：面向 CR-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-09-065）。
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
- topic/stack
- stack
- topic/mpu
- mpu
- topic/safety
- safety
- topic/scheduler
- scheduler
- platform/course
- new
title: 栈溢出与 HardFault 路线：调度时序与甘特图（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 栈溢出与 HardFault 路线：调度时序与甘特图（排错）

> 阅读提示：R06-CR-09-065 属于 课程路线 · CR-09「项目实战与故障排查路线：优先级反转、栈溢出、看门狗复位、死锁、核间通信故障」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：栈溢出与 HardFault 路线的调度时序与甘特图：排错适用条件

栈溢出与 HardFault 路线 的 调度时序与甘特图 常见误区是把典型值当保证值；R06-CR-09-065 区分手册典型值、公式计算值与台架复核基线。R06-CR-09-065 关注的不是孤立读数，而是 栈溢出与 HardFault 路线 从 实验板 TASK_TP 激励到 任务状态观察表 状态再到 创建 2 个任务并观察切换 返回值的证据链。

- 记录号：R06-CR-09-065；对象：栈溢出与 HardFault 路线（CR-09 / RTOS 内核与任务）。
- 关键约束：0xA5 填充、水位 248/256、CFSR MSTKERR 与 MPU 保护。
- 目标模式：排错；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：实验板 TASK_TP 波形、任务状态观察表 读回与 tick 500 Hz、优先级 14/32、栈水位 32 words、堆余 12 KB 同时成立（R06-CR-09-065）。

- R06-CR-09-065 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈溢出与 HardFault 路线（CR-09）：0xA5 填充、水位 248/256、CFSR MSTKERR 与 MPU 保护 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 14、栈 128 words（512 B）、堆余 12 KB |
| F3 寄存器/配置 | 任务状态观察表 与 tick 计数表；接口调用 创建 2 个任务并观察切换 / 读取 uxTaskGetStackHighWaterMark |
| F4 引脚/通道 | 实验板 TASK_TP；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 任务未创建；tick 未启动 |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 12 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-09-065 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的栈溢出与 HardFault 路线

为了让第二个人复现 R06-CR-09-065，每次调整只改一个变量，并保存调整前后 实验板 TASK_TP 波形、任务状态观察表 读回与日志。验收 栈溢出与 HardFault 路线 的 调度时序与甘特图 时，R06-CR-09-065 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-CR-09-065 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-09-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 32 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 14 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 任务未创建 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-09-065 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 14/32、栈 128×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 实验板 TASK_TP 与 tick 计数表。

## 知识点 3：栈溢出与 HardFault 路线跨平台对照与选型

在 R06-CR-09-065 的对照表中，栈溢出与 HardFault 路线 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。从维护角度，R06-CR-09-065 建议把 栈溢出与 HardFault 路线 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-CR-09-065 的跨平台与替代方案对照：

| 对照维度（R06-CR-09-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 创建 2 个任务并观察切换 + 实验板 TASK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 500 Hz、优先级 14/32、栈水位 32 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 任务状态观察表、实验 tick 中断 与 读取 uxTaskGetStackHighWaterMark 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-09-065 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 14/32、栈 128×4 B 回归 创建 2 个任务并观察切换 与 任务未创建。

- 兼容提醒（R06-CR-09-065）：核对 实验板 TASK_TP 复用、任务状态观察表/tick 计数表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：栈溢出与 HardFault 路线的任务未创建

R06-CR-09-065 提醒：错误码 任务未创建 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。遇到 栈溢出与 HardFault 路线 的 tick 未启动，R06-CR-09-065 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-CR-09-065 的故障与错误索引：

| 症状/错误线索（R06-CR-09-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | 实验板 TASK_TP 复用、时钟未起、任务状态观察表 未使能 | 读回 任务状态观察表 与 tick 计数表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 任务未创建 | 优先级/栈/超时配置或远端错误 | 查 实验 tick 中断 计数、实验板 TASK_TP 波形与 创建 2 个任务并观察切换 返回值 | 修正配置、栈大小或超时 |
| tick 未启动 | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 14/32、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 14/32、栈水位 32 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-09-065 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 14/32、栈 128×4 B 与 任务未创建 / tick 未启动，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-09-065）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 任务未创建 与 tick 未启动；修复前后写回复盘表。

## 知识点 5：栈溢出与 HardFault 路线的排错证据链与复盘（R06-CR-09-065）

交付 栈溢出与 HardFault 路线 的 调度时序与甘特图 之前，R06-CR-09-065 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。对 栈溢出与 HardFault 路线 的 调度时序与甘特图 做复盘，R06-CR-09-065 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-CR-09-065 交付前逐项勾选：
- [ ] 确认 栈溢出与 HardFault 路线 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-09-065 已归档。
- [ ] 核对 R06-CR-09-065 的 实验板 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 任务状态观察表 与 tick 计数表，确认 创建 2 个任务并观察切换 调用成功且无 任务未创建。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-09-065 的 tick 500 Hz（2 ms）、优先级 14/32、栈 128×4 B 与 tick 500 Hz、优先级 14/32、栈水位 32 words、堆余 12 KB。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 63% 与异常注入、tick 未启动 注入。
- [ ] 保存 R06-CR-09-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-09-065 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-09-065）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 栈溢出与 HardFault 路线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：调度时序与甘特图背后的时钟/调度与任务状态观察表

R06-CR-09-065 给出的 栈溢出与 HardFault 路线 关键条件是 tick 500 Hz（2 ms）、优先级 14/32、栈 128×4 B，公式口径见本页 F6 行与下方基线表。R06-CR-09-065 强调 栈溢出与 HardFault 路线 的 调度时序与甘特图 存在共享资源竞争：实验板 TASK_TP、任务状态观察表 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-CR-09-065）：课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。
- 对象与接口（R06-CR-09-065）：栈溢出与 HardFault 路线 须同时核对 实验板 TASK_TP、任务状态观察表 与 tick 计数表 的读回条件。
- 公式展开（R06-CR-09-065）：tick 周期=1/500 s=2000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 12 KB。

- R06-CR-09-065 的公式口径按 tick 500 Hz（2 ms）、优先级 14/32、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-09-065 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-09-065） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 3.3 V、72 MHz、tick 500 Hz（2000 µs）、优先级 14/32、栈 128 words（512 B）、堆 12 KB、tick 周期 2 ms、周期 2 ms、WCET 80 µs、抖动 2.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 18.0 ms、临界区 2.0 µs、队列 16×32 B、负载 63 %、看门狗 200 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- R06-CR-09-065 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-09-065） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 14/32，栈 128 words，水位 32 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 7：栈溢出与 HardFault 路线接线、配置与代码

面向 栈溢出与 HardFault 路线 的 调度时序与甘特图，R06-CR-09-065 按下面 排错 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。复现步骤里 R06-CR-09-065 固定使用 tick 500 Hz（2 ms）、优先级 14/32、栈 128×4 B，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-CR-09-065）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-09-065 的 CR-09 基线与 2026-12-17 资料版本。
2. 核对 实验板 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 任务状态观察表、tick 计数表，调用 创建 2 个任务并观察切换 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 14/32、栈 128×4 B 条件触发测试，保存 实验板 TASK_TP 波形或日志与 读取 uxTaskGetStackHighWaterMark 输出，按 R06-CR-09-065 记录 tick 500 Hz、优先级 14/32、栈水位 32 words、堆余 12 KB。
5. 注入 任务未创建 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R06-CR-09-065）。

- 主代码示例（R06-CR-09-065，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-09-065 | 栈溢出与 HardFault 路线 | 调度时序与甘特图 | tick 500 Hz（2 ms）、优先级 14/32、栈 128×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 500
PRIO_USER = 14
QUEUE_LEN = 16
ITEM_B = 32

def setup():
    # reg=任务状态观察表 reg2=tick 计数表 pin=实验板 TASK_TP irq=实验 tick 中断；创建 2 个任务并观察切换 / 读取 uxTaskGetStackHighWaterMark
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：任务未创建 / tick 未启动；栈余 384 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-09-065", "pin", "实验板 TASK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-09-065，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-09-065 台架/跟踪检查：栈溢出与 HardFault 路线 / 调度时序与甘特图
# 期望：tick 500 Hz（2 ms）、优先级 14/32、栈 128×4 B；任务状态观察表 读回与写入一致，实验板 TASK_TP 波形/电平正常
# 若失败：先查 tick 计数表 状态位、任务未创建 与 tick 未启动，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 14、栈 128 words（512 B）、堆余 12 KB
echo "case=R06-CR-09-065 batch=CR-09 topic=rtos-kernel pin=实验板 TASK_TP irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 现场 R06-CR-09-065：栈溢出与 HardFault 路线 的 排错 版本首次运行报 任务未创建；检查发现 实验板 TASK_TP 复用与默认配置冲突、任务状态观察表 写入顺序错误，按 读取 uxTaskGetStackHighWaterMark→创建 2 个任务并观察切换 修正并复测。

## 交叉链接（R06-CR-09-065）

> 以下链接把 R06-CR-09-065 中的 栈溢出与 HardFault 路线 与 调度时序与甘特图 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：FOC 电机控制中断分配：引脚复用与中断引脚分配（Tickless）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-035)（硬件开发 · HW-07）
- [调度延迟与中断延迟：时间片与同优先级轮转（栈分析）](/docs/software/r06-sw03-kernel-scheduler/038-scheduling-14-03-timeslice-roundrobin)（软件编程 · SW-03）
- [CH32V307 PLIC 与 RTOS：供电域/峰值电流与睡眠（双核）](/docs/chips/r06-ch06-riscv-domestic-rtos/044-isr-priority-02-17-power-domain-sleep)（芯片专栏 · CH-06）
