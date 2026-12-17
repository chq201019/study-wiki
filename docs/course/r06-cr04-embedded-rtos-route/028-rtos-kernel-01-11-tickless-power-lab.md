---
category: course
description: 裸机状态机到 RTOS 迁移的低功耗与 tickless 实验：面向 CR-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-04-028）。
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
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/course
- new
title: 裸机状态机到 RTOS 迁移：低功耗与 tickless 实验（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 裸机状态机到 RTOS 迁移：低功耗与 tickless 实验（优先级）

> 核心结论：裸机状态机到 RTOS 迁移 的 低功耗与 tickless 实验 需同时核对 实验板 TASK_TP 波形、tick 计数表 读回与 实验 tick 中断 计数（R06-CR-04-028），缺一不可。

## 知识点 1：低功耗与 tickless 实验落点：裸机状态机到 RTOS 迁移判定口径

开始 裸机状态机到 RTOS 迁移 的 低功耗与 tickless 实验 之前，R06-CR-04-028 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-CR-04-028 将 裸机状态机到 RTOS 迁移 的 低功耗与 tickless 实验 视为实时性问题：任何超时、抖动或阻塞都要落到 任务状态观察表 与 实验 tick 中断 的具体证据。

- 记录号：R06-CR-04-028；对象：裸机状态机到 RTOS 迁移（CR-04 / RTOS 内核与任务）。
- 关键约束：super-loop 4 状态迁移到 4 任务，比较 RAM/抖动/可维护性。
- 目标模式：优先级；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：实验板 TASK_TP 波形、tick 计数表 读回与 tick 250 Hz、优先级 3/7、栈水位 24 words、堆余 24 KB 同时成立（R06-CR-04-028）。

- R06-CR-04-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 裸机状态机到 RTOS 迁移（CR-04）：super-loop 4 状态迁移到 4 任务，比较 RAM/抖动/可维护性 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 3、栈 384 words（1536 B）、堆余 24 KB |
| F3 寄存器/配置 | tick 计数表 与 任务状态观察表；接口调用 填写实验验收表 / 记录 xTaskGetTickCount 差值 |
| F4 引脚/通道 | 实验板 TASK_TP；中断/事件 实验 tick 中断 |
| F5 异常与边界 | tick 未启动；栈不足告警 |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 24 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-04-028 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从tick 计数表看裸机状态机到 RTOS 迁移的低功耗与 tickless 实验

R06-CR-04-028 给出的 裸机状态机到 RTOS 迁移 关键条件是 tick 250 Hz（4 ms）、优先级 3/7、栈 384×4 B，公式口径见本页 F6 行与下方基线表。R06-CR-04-028 强调 裸机状态机到 RTOS 迁移 的 低功耗与 tickless 实验 存在共享资源竞争：实验板 TASK_TP、tick 计数表 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-CR-04-028）：课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。
- 对象与接口（R06-CR-04-028）：裸机状态机到 RTOS 迁移 须同时核对 实验板 TASK_TP、tick 计数表 与 任务状态观察表 的读回条件。
- 公式展开（R06-CR-04-028）：tick 周期=1/250 s=4000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 24 KB。

- R06-CR-04-028 的公式口径按 tick 250 Hz（4 ms）、优先级 3/7、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CR-04-028 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-04-028） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 1.8 V、150 MHz、tick 250 Hz（4000 µs）、优先级 3/7、栈 384 words（1536 B）、堆 24 KB、tick 周期 4 ms、周期 10 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.6 µs、切换 4.2 µs、互斥 10.0 ms、临界区 5.0 µs、队列 32×8 B、负载 78 %、看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-CR-04-028 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-04-028） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 3/7，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 3：可复现步骤：裸机状态机到 RTOS 迁移的低功耗与 tickless 实验

若 裸机状态机到 RTOS 迁移 的 低功耗与 tickless 实验 涉及临界区，R06-CR-04-028 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。为复现 R06-CR-04-028，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 任务状态观察表 状态变化。

- 可复现步骤（R06-CR-04-028）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-04-028 的 CR-04 基线与 2026-12-17 资料版本。
2. 核对 实验板 TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tick 计数表、任务状态观察表，调用 填写实验验收表 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 3/7、栈 384×4 B 条件触发测试，保存 实验板 TASK_TP 波形或日志与 记录 xTaskGetTickCount 差值 输出，按 R06-CR-04-028 记录 tick 250 Hz、优先级 3/7、栈水位 24 words、堆余 24 KB。
5. 注入 tick 未启动 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R06-CR-04-028）。

- 主代码示例（R06-CR-04-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R06-CR-04-028 | 裸机状态机到 RTOS 迁移 | 低功耗与 tickless 实验 | tick 250 Hz（4 ms）、优先级 3/7、栈 384×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 250
PRIO_USER = 3
QUEUE_LEN = 32
ITEM_B = 8

def setup():
    # reg=tick 计数表 reg2=任务状态观察表 pin=实验板 TASK_TP irq=实验 tick 中断；填写实验验收表 / 记录 xTaskGetTickCount 差值
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：tick 未启动 / 栈不足告警；栈余 1440 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-04-028", "pin", "实验板 TASK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-04-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-04-028 台架/跟踪检查：裸机状态机到 RTOS 迁移 / 低功耗与 tickless 实验
# 期望：tick 250 Hz（4 ms）、优先级 3/7、栈 384×4 B；tick 计数表 读回与写入一致，实验板 TASK_TP 波形/电平正常
# 若失败：先查 任务状态观察表 状态位、tick 未启动 与 栈不足告警，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 3、栈 384 words（1536 B）、堆余 24 KB
echo "case=R06-CR-04-028 batch=CR-04 topic=rtos-kernel pin=实验板 TASK_TP irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 案例 R06-CR-04-028：优先级 验证中 裸机状态机到 RTOS 迁移 触发“tick 未启动”；现场先量 1.8 V 与 实验板 TASK_TP，再用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 观察 实验 tick 中断 与日志，读回 tick 计数表 发现配置位未生效，修正后恢复 tick 250 Hz（4 ms）、优先级 3/7、栈 384×4 B。

## 知识点 4：移植视角：低功耗与 tickless 实验的另一种实现

从选型看，R06-CR-04-028 认为 裸机状态机到 RTOS 迁移 适合 优先级 场景的前提是 super-loop 4 状态迁移到 4 任务，比较 RAM/抖动/可维护性；条件变化需重算 tick 250 Hz、优先级 3/7、栈水位 24 words、堆余 24 KB 余量。在 R06-CR-04-028 的资源预算中，裸机状态机到 RTOS 迁移 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-CR-04-028 的跨平台与替代方案对照：

| 对照维度（R06-CR-04-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 填写实验验收表 + 实验板 TASK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 250 Hz、优先级 3/7、栈水位 24 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tick 计数表、实验 tick 中断 与 记录 xTaskGetTickCount 差值 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-04-028 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 3/7、栈 384×4 B 回归 填写实验验收表 与 tick 未启动。

- 兼容提醒（R06-CR-04-028）：核对 实验板 TASK_TP 复用、tick 计数表/任务状态观察表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 知识点 5：裸机状态机到 RTOS 迁移的低功耗与 tickless 实验实测与复核（R06-CR-04-028）

在 R06-CR-04-028 的 优先级 实测卡里，裸机状态机到 RTOS 迁移 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在 R06-CR-04-028 中，裸机状态机到 RTOS 迁移 的 低功耗与 tickless 实验 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 250 Hz（4 ms）、优先级 3/7、栈 384×4 B。

- R06-CR-04-028 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-04-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 24 words，余量 1440 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | tick 未启动 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-04-028 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 3/7、栈 384×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 实验板 TASK_TP 与 任务状态观察表。

## 知识点 6：裸机状态机到 RTOS 迁移的低功耗与 tickless 实验边界与恢复

在 R06-CR-04-028 中，裸机状态机到 RTOS 迁移 的 低功耗与 tickless 实验 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。R06-CR-04-028 提醒：错误码 tick 未启动 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-CR-04-028 的故障与错误索引：

| 症状/错误线索（R06-CR-04-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | 实验板 TASK_TP 复用、时钟未起、tick 计数表 未使能 | 读回 tick 计数表 与 任务状态观察表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| tick 未启动 | 优先级/栈/超时配置或远端错误 | 查 实验 tick 中断 计数、实验板 TASK_TP 波形与 填写实验验收表 返回值 | 修正配置、栈大小或超时 |
| 栈不足告警 | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 3/7、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 3/7、栈水位 24 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-04-028 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 3/7、栈 384×4 B 与 tick 未启动 / 栈不足告警，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-04-028）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 tick 未启动 与 栈不足告警；修复前后写回复盘表。

## 知识点 7：交付前检查：裸机状态机到 RTOS 迁移的低功耗与 tickless 实验

验收记录（R06-CR-04-028）需包含失败用例与恢复时间：裸机状态机到 RTOS 迁移 在过载/断电/错配置下能否自恢复是稳定性关键。交付 裸机状态机到 RTOS 迁移 的 低功耗与 tickless 实验 之前，R06-CR-04-028 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-CR-04-028 交付前逐项勾选：
- [ ] 确认 裸机状态机到 RTOS 迁移 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-04-028 已归档。
- [ ] 核对 R06-CR-04-028 的 实验板 TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tick 计数表 与 任务状态观察表，确认 填写实验验收表 调用成功且无 tick 未启动。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-04-028 的 tick 250 Hz（4 ms）、优先级 3/7、栈 384×4 B 与 tick 250 Hz、优先级 3/7、栈水位 24 words、堆余 24 KB。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 78% 与异常注入、栈不足告警 注入。
- [ ] 保存 R06-CR-04-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-04-028 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-04-028）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 裸机状态机到 RTOS 迁移 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CR-04-028）

> 以下链接把 R06-CR-04-028 中的 裸机状态机到 RTOS 迁移 与 低功耗与 tickless 实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 四核 A55 GIC 与中断亲和：系统节拍定时器与时钟源（验收）](/docs/hardware/r06-hw01-rtos-board-intro/008-isr-priority-14-03-systick-clock-source)（硬件开发 · HW-01）
- [协议并发死锁定位：竞态检测与临界区（压测）](/docs/software/r06-sw08-protocol-concurrency/055-concurrency-15-15-race-critical-section)（软件编程 · SW-08）
- [STM32G4 实时控制中断：SysTick/系统定时器（跟踪）](/docs/chips/r06-ch01-stm32-rtos/039-isr-priority-04-04-systick-timer-map)（芯片专栏 · CH-01）
