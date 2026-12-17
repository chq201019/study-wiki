---
category: course
description: 裸机状态机到 RTOS 迁移的中英术语与文档阅读：面向 CR-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-04-082）。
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
title: 裸机状态机到 RTOS 迁移：中英术语与文档阅读
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 裸机状态机到 RTOS 迁移：中英术语与文档阅读

> 工程提醒：R06-CR-04-082 要求同时留存固件/SDK 版本、tick 250 Hz（4 ms）、优先级 3/5、栈 192×4 B 设置与 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 的测量证据。

## 知识点 1：裸机状态机到 RTOS 迁移 · 中英术语与文档阅读：基础结论与边界（R06-CR-04-082）

R06-CR-04-082 关注的不是孤立读数，而是 裸机状态机到 RTOS 迁移 从 IDLE_TP 激励到 任务状态观察表 状态再到 读取 uxTaskGetStackHighWaterMark 返回值的证据链。对 裸机状态机到 RTOS 迁移 做 中英术语与文档阅读 时，R06-CR-04-082 要求记录对象型号、任务状态观察表 复位值、IDLE_TP 外围电路与 基础 条件。

- 记录号：R06-CR-04-082；对象：裸机状态机到 RTOS 迁移（CR-04 / RTOS 内核与任务）。
- 关键约束：super-loop 4 状态迁移到 4 任务，比较 RAM/抖动/可维护性。
- 目标模式：基础；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：IDLE_TP 波形、任务状态观察表 读回与 tick 250 Hz、优先级 3/5、栈水位 96 words、堆余 16 KB 同时成立（R06-CR-04-082）。

- R06-CR-04-082 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 裸机状态机到 RTOS 迁移（CR-04）：super-loop 4 状态迁移到 4 任务，比较 RAM/抖动/可维护性 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 3、栈 192 words（768 B）、堆余 16 KB |
| F3 寄存器/配置 | 任务状态观察表 与 实验记录表；接口调用 读取 uxTaskGetStackHighWaterMark / 创建 2 个任务并观察切换 |
| F4 引脚/通道 | IDLE_TP；中断/事件 任务完成信号 |
| F5 异常与边界 | 栈不足告警；任务未创建 |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 16 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-04-082 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：裸机状态机到 RTOS 迁移跨平台对照与选型

在 R06-CR-04-082 的兼容矩阵中，裸机状态机到 RTOS 迁移 的寄存器位域、任务完成信号 语义与 创建 2 个任务并观察切换 返回码是迁移最易错的三处。版本对照提醒（R06-CR-04-082）：裸机状态机到 RTOS 迁移 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-CR-04-082 的跨平台与替代方案对照：

| 对照维度（R06-CR-04-082） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 读取 uxTaskGetStackHighWaterMark + IDLE_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 250 Hz、优先级 3/5、栈水位 96 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 任务状态观察表、任务完成信号 与 创建 2 个任务并观察切换 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-04-082 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 3/5、栈 192×4 B 回归 读取 uxTaskGetStackHighWaterMark 与 栈不足告警。

- 兼容提醒（R06-CR-04-082）：核对 IDLE_TP 复用、任务状态观察表/实验记录表 位域与 任务完成信号 语义，升级后按同一组用例重跑。

## 知识点 3：异常定位：裸机状态机到 RTOS 迁移的栈不足告警

在 R06-CR-04-082 的故障树中，裸机状态机到 RTOS 迁移 的 中英术语与文档阅读 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。对 裸机状态机到 RTOS 迁移 的 中英术语与文档阅读 看门狗复位，R06-CR-04-082 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-CR-04-082 的故障与错误索引：

| 症状/错误线索（R06-CR-04-082） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、任务状态观察表 未使能 | 读回 任务状态观察表 与 实验记录表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| 栈不足告警 | 优先级/栈/超时配置或远端错误 | 查 任务完成信号 计数、IDLE_TP 波形与 读取 uxTaskGetStackHighWaterMark 返回值 | 修正配置、栈大小或超时 |
| 任务未创建 | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 3/5、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 3/5、栈水位 96 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-04-082 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 3/5、栈 192×4 B 与 栈不足告警 / 任务未创建，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-04-082）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 栈不足告警 与 任务未创建；修复前后写回复盘表。

## 知识点 4：裸机状态机到 RTOS 迁移的基础证据链与复盘（R06-CR-04-082）

最后检查 裸机状态机到 RTOS 迁移 的跨栏目链接与资料来源，R06-CR-04-082 确认寄存器名、引脚号与版本说明与当前页面一致。验收记录（R06-CR-04-082）需包含失败用例与恢复时间：裸机状态机到 RTOS 迁移 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-CR-04-082 交付前逐项勾选：
- [ ] 确认 裸机状态机到 RTOS 迁移 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-04-082 已归档。
- [ ] 核对 R06-CR-04-082 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 任务状态观察表 与 实验记录表，确认 读取 uxTaskGetStackHighWaterMark 调用成功且无 栈不足告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-04-082 的 tick 250 Hz（4 ms）、优先级 3/5、栈 192×4 B 与 tick 250 Hz、优先级 3/5、栈水位 96 words、堆余 16 KB。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 18% 与异常注入、任务未创建 注入。
- [ ] 保存 R06-CR-04-082 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-04-082 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-04-082）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 裸机状态机到 RTOS 迁移 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：台架复核：裸机状态机到 RTOS 迁移的中英术语与文档阅读

针对 裸机状态机到 RTOS 迁移 的 中英术语与文档阅读，R06-CR-04-082 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。为了让第二个人复现 R06-CR-04-082，每次调整只改一个变量，并保存调整前后 IDLE_TP 波形、任务状态观察表 读回与日志。

- R06-CR-04-082 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-04-082） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 栈不足告警 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-04-082 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 3/5、栈 192×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 IDLE_TP 与 实验记录表。

## 知识点 6：从任务状态观察表看裸机状态机到 RTOS 迁移的中英术语与文档阅读

在 基础 场景，R06-CR-04-082 把 裸机状态机到 RTOS 迁移 的 中英术语与文档阅读 与温度、供电波动联系起来，预留 20% 以上时序余量。从机制看，课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1；这解释了 R06-CR-04-082 中 裸机状态机到 RTOS 迁移 的 中英术语与文档阅读 为何要同时核对 任务状态观察表 与 实验记录表。

- 平台事实（R06-CR-04-082）：课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。
- 对象与接口（R06-CR-04-082）：裸机状态机到 RTOS 迁移 须同时核对 IDLE_TP、任务状态观察表 与 实验记录表 的读回条件。
- 公式展开（R06-CR-04-082）：tick 周期=1/250 s=4000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 16 KB。

- R06-CR-04-082 的公式口径按 tick 250 Hz（4 ms）、优先级 3/5、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-04-082 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-04-082） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 1.8 V、480 MHz、tick 250 Hz（4000 µs）、优先级 3/5、栈 192 words（768 B）、堆 16 KB、tick 周期 4 ms、周期 50 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.8 µs、切换 10.2 µs、互斥 18.0 ms、临界区 5.0 µs、队列 64×8 B、负载 18 %、看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±5% |

- R06-CR-04-082 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-04-082） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 3/5，栈 192 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 7：裸机状态机到 RTOS 迁移接线、配置与代码

执行 裸机状态机到 RTOS 迁移 的 中英术语与文档阅读 时，R06-CR-04-082 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。在 R06-CR-04-082 中，读取 uxTaskGetStackHighWaterMark 调用后必须检查返回值；失败按 栈不足告警 分支记录 实验记录表 与 IDLE_TP 状态。

- 可复现步骤（R06-CR-04-082）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-04-082 的 CR-04 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 任务状态观察表、实验记录表，调用 读取 uxTaskGetStackHighWaterMark 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 3/5、栈 192×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 创建 2 个任务并观察切换 输出，按 R06-CR-04-082 记录 tick 250 Hz、优先级 3/5、栈水位 96 words、堆余 16 KB。
5. 注入 栈不足告警 对应异常，确认 任务完成信号 计数、恢复动作与恢复时间符合本页故障树（R06-CR-04-082）。

- 主代码示例（R06-CR-04-082，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-04-082 | 裸机状态机到 RTOS 迁移 | 中英术语与文档阅读 | tick 250 Hz（4 ms）、优先级 3/5、栈 192×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 250
PRIO_USER = 3
QUEUE_LEN = 64
ITEM_B = 8

def setup():
    # reg=任务状态观察表 reg2=实验记录表 pin=IDLE_TP irq=任务完成信号；读取 uxTaskGetStackHighWaterMark / 创建 2 个任务并观察切换
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：栈不足告警 / 任务未创建；栈余 384 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-04-082", "pin", "IDLE_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务完成信号")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-04-082，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-04-082 台架/跟踪检查：裸机状态机到 RTOS 迁移 / 中英术语与文档阅读
# 期望：tick 250 Hz（4 ms）、优先级 3/5、栈 192×4 B；任务状态观察表 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 实验记录表 状态位、栈不足告警 与 任务未创建，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 3、栈 192 words（768 B）、堆余 16 KB
echo "case=R06-CR-04-082 batch=CR-04 topic=rtos-kernel pin=IDLE_TP irq=任务完成信号 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 现场 R06-CR-04-082：裸机状态机到 RTOS 迁移 的 基础 版本首次运行报 栈不足告警；检查发现 IDLE_TP 复用与默认配置冲突、任务状态观察表 写入顺序错误，按 创建 2 个任务并观察切换→读取 uxTaskGetStackHighWaterMark 修正并复测。

## 交叉链接（R06-CR-04-082）

> 以下链接把 R06-CR-04-082 中的 裸机状态机到 RTOS 迁移 与 中英术语与文档阅读 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430F5529 Timer_A/TB 与 RTC：硬件故障与复位根因定位（清单）](/docs/hardware/r06-hw02-timer-clock-watchdog/019-rtos-11-20-fault-reset-rootcause)（硬件开发 · HW-02）
- [屏障与栅栏同步：信号量与互斥量（双核）](/docs/software/r06-sw04-sync-comm/025-concurrency-10-06-semaphore-mutex)（软件编程 · SW-04）
- [STM32H7 双核 M7/M4 与 HSEM：HAL/LL/SDK RTOS 接口](/docs/chips/r06-ch01-stm32-rtos/077-concurrency-02-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
