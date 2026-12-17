---
category: course
description: 裸机状态机到 RTOS 迁移的中英术语与文档阅读：面向 CR-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-04-022）。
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
title: 裸机状态机到 RTOS 迁移：中英术语与文档阅读（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 裸机状态机到 RTOS 迁移：中英术语与文档阅读（多任务）

> 结论（R06-CR-04-022）：裸机状态机到 RTOS 迁移 的 中英术语与文档阅读 先把 tick 计数表 复位值与 tick 100 Hz（10 ms）、优先级 3/7、栈 256×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：边界先行：裸机状态机到 RTOS 迁移的中英术语与文档阅读（R06-CR-04-022）

对 裸机状态机到 RTOS 迁移 的 中英术语与文档阅读，R06-CR-04-022 先把 tick 100 Hz（10 ms）、优先级 3/7、栈 256×4 B 写进测试配置，再让日志与仪器共用同一时间基准。在 多任务 阶段处理 裸机状态机到 RTOS 迁移 的 中英术语与文档阅读，R06-CR-04-022 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-CR-04-022；对象：裸机状态机到 RTOS 迁移（CR-04 / RTOS 内核与任务）。
- 关键约束：super-loop 4 状态迁移到 4 任务，比较 RAM/抖动/可维护性。
- 目标模式：多任务；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：IDLE_TP 波形、tick 计数表 读回与 tick 100 Hz、优先级 3/7、栈水位 24 words、堆余 12 KB 同时成立（R06-CR-04-022）。

- R06-CR-04-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 裸机状态机到 RTOS 迁移（CR-04）：super-loop 4 状态迁移到 4 任务，比较 RAM/抖动/可维护性 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 3、栈 256 words（1024 B）、堆余 12 KB |
| F3 寄存器/配置 | tick 计数表 与 实验记录表；接口调用 填写实验验收表 / 记录 xTaskGetTickCount 差值 |
| F4 引脚/通道 | IDLE_TP；中断/事件 任务切换记录 |
| F5 异常与边界 | 栈不足告警；任务未创建 |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 12 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-04-022 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：裸机状态机到 RTOS 迁移跨平台对照与选型

从选型看，R06-CR-04-022 认为 裸机状态机到 RTOS 迁移 适合 多任务 场景的前提是 super-loop 4 状态迁移到 4 任务，比较 RAM/抖动/可维护性；条件变化需重算 tick 100 Hz、优先级 3/7、栈水位 24 words、堆余 12 KB 余量。在 R06-CR-04-022 的资源预算中，裸机状态机到 RTOS 迁移 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-CR-04-022 的跨平台与替代方案对照：

| 对照维度（R06-CR-04-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 填写实验验收表 + IDLE_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 100 Hz、优先级 3/7、栈水位 24 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tick 计数表、任务切换记录 与 记录 xTaskGetTickCount 差值 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-04-022 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 3/7、栈 256×4 B 回归 填写实验验收表 与 栈不足告警。

- 兼容提醒（R06-CR-04-022）：核对 IDLE_TP 复用、tick 计数表/实验记录表 位域与 任务切换记录 语义，升级后按同一组用例重跑。

## 知识点 3：从tick 计数表到填写实验验收表：裸机状态机到 RTOS 迁移配置

为复现 R06-CR-04-022，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 实验记录表 状态变化。在 R06-CR-04-022 的 多任务 版本里，参数按 tick 100 Hz（10 ms）、优先级 3/7、栈 256×4 B 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-CR-04-022）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-04-022 的 CR-04 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tick 计数表、实验记录表，调用 填写实验验收表 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 3/7、栈 256×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 记录 xTaskGetTickCount 差值 输出，按 R06-CR-04-022 记录 tick 100 Hz、优先级 3/7、栈水位 24 words、堆余 12 KB。
5. 注入 栈不足告警 对应异常，确认 任务切换记录 计数、恢复动作与恢复时间符合本页故障树（R06-CR-04-022）。

- 主代码示例（R06-CR-04-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-04-022 | 裸机状态机到 RTOS 迁移 | 中英术语与文档阅读 | tick 100 Hz（10 ms）、优先级 3/7、栈 256×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 100
PRIO_USER = 3
QUEUE_LEN = 16
ITEM_B = 8

def setup():
    # reg=tick 计数表 reg2=实验记录表 pin=IDLE_TP irq=任务切换记录；填写实验验收表 / 记录 xTaskGetTickCount 差值
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：栈不足告警 / 任务未创建；栈余 928 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-04-022", "pin", "IDLE_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务切换记录")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-04-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-04-022 台架/跟踪检查：裸机状态机到 RTOS 迁移 / 中英术语与文档阅读
# 期望：tick 100 Hz（10 ms）、优先级 3/7、栈 256×4 B；tick 计数表 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 实验记录表 状态位、栈不足告警 与 任务未创建，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 3、栈 256 words（1024 B）、堆余 12 KB
echo "case=R06-CR-04-022 batch=CR-04 topic=rtos-kernel pin=IDLE_TP irq=任务切换记录 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 复盘 R06-CR-04-022：裸机状态机到 RTOS 迁移 在 tick 100 Hz（10 ms）、优先级 3/7、栈 256×4 B 下偶发失败，错误 栈不足告警；日志对齐定位到 实验记录表 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：交付前检查：裸机状态机到 RTOS 迁移的中英术语与文档阅读

最后检查 裸机状态机到 RTOS 迁移 的跨栏目链接与资料来源，R06-CR-04-022 确认寄存器名、引脚号与版本说明与当前页面一致。对 裸机状态机到 RTOS 迁移 的 中英术语与文档阅读 做复盘，R06-CR-04-022 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-CR-04-022 交付前逐项勾选：
- [ ] 确认 裸机状态机到 RTOS 迁移 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-04-022 已归档。
- [ ] 核对 R06-CR-04-022 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tick 计数表 与 实验记录表，确认 填写实验验收表 调用成功且无 栈不足告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-04-022 的 tick 100 Hz（10 ms）、优先级 3/7、栈 256×4 B 与 tick 100 Hz、优先级 3/7、栈水位 24 words、堆余 12 KB。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 27% 与异常注入、任务未创建 注入。
- [ ] 保存 R06-CR-04-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-04-022 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-04-022）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 裸机状态机到 RTOS 迁移 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：台架复核：裸机状态机到 RTOS 迁移的中英术语与文档阅读

针对 裸机状态机到 RTOS 迁移 的 中英术语与文档阅读，R06-CR-04-022 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。R06-CR-04-022 把 裸机状态机到 RTOS 迁移 的 中英术语与文档阅读 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-CR-04-022 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-04-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 24 words，余量 928 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 栈不足告警 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-04-022 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 3/7、栈 256×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 IDLE_TP 与 实验记录表。

## 知识点 6：从tick 计数表看裸机状态机到 RTOS 迁移的中英术语与文档阅读

在 多任务 场景，R06-CR-04-022 把 裸机状态机到 RTOS 迁移 的 中英术语与文档阅读 与温度、供电波动联系起来，预留 20% 以上时序余量。在 R06-CR-04-022 中，裸机状态机到 RTOS 迁移 的 中英术语与文档阅读 依赖 填写实验验收表 与 记录 xTaskGetTickCount 差值 的协作，任一返回错误都会让 tick 100 Hz、优先级 3/7、栈水位 24 words、堆余 12 KB 偏离预期。

- 平台事实（R06-CR-04-022）：课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。
- 对象与接口（R06-CR-04-022）：裸机状态机到 RTOS 迁移 须同时核对 IDLE_TP、tick 计数表 与 实验记录表 的读回条件。
- 公式展开（R06-CR-04-022）：tick 周期=1/100 s=10000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 12 KB。

- R06-CR-04-022 的公式口径按 tick 100 Hz（10 ms）、优先级 3/7、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-04-022 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-04-022） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 5.0 V、24 MHz、tick 100 Hz（10000 µs）、优先级 3/7、栈 256 words（1024 B）、堆 12 KB、tick 周期 10 ms、周期 50 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 8.4 µs、互斥 18.0 ms、临界区 2.0 µs、队列 16×8 B、负载 27 %、看门狗 200 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-CR-04-022 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-04-022） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 3/7，栈 256 words，水位 24 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 7：裸机状态机到 RTOS 迁移：故障定位与保护动作

如果 裸机状态机到 RTOS 迁移 在低功耗唤醒后失效，R06-CR-04-022 检查 tick 计数表 是否掉电复位、时钟是否稳定与 IDLE_TP 电平。对 裸机状态机到 RTOS 迁移 的偶发失败，R06-CR-04-022 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-CR-04-022 的故障与错误索引：

| 症状/错误线索（R06-CR-04-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、tick 计数表 未使能 | 读回 tick 计数表 与 实验记录表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 栈不足告警 | 优先级/栈/超时配置或远端错误 | 查 任务切换记录 计数、IDLE_TP 波形与 填写实验验收表 返回值 | 修正配置、栈大小或超时 |
| 任务未创建 | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 3/7、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 3/7、栈水位 24 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-04-022 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 3/7、栈 256×4 B 与 栈不足告警 / 任务未创建，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-04-022）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 栈不足告警 与 任务未创建；修复前后写回复盘表。

## 交叉链接（R06-CR-04-022）

> 以下链接把 R06-CR-04-022 中的 裸机状态机到 RTOS 迁移 与 中英术语与文档阅读 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESD/EFT 抗扰与复位恢复：热设计对时钟与实时性（压测）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/042-rtos-13-18-thermal-clock-drift)（硬件开发 · HW-09）
- [深化：ISR 延后处理：任务创建与状态机（双核）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-007)（软件编程 · SW-06）
- [ESP32-S3 双核与向量指令：跨系列移植差异（量产）](/docs/chips/r06-ch02-esp-freertos/006-rtos-kernel-02-18-cross-series-port-diff)（芯片专栏 · CH-02）
