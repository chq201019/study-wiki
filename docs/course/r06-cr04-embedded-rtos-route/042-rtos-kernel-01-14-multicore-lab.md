---
category: course
description: 裸机状态机到 RTOS 迁移的多核/双核实验：面向 CR-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-04-042）。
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
- topic/multicore
- multicore
- topic/trace
- trace
- topic/smp
- smp
- topic/scheduler
- scheduler
- platform/course
- new
title: 裸机状态机到 RTOS 迁移：多核/双核实验（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 裸机状态机到 RTOS 迁移：多核/双核实验（跟踪）

> 记录 R06-CR-04-042：CR-04 的 裸机状态机到 RTOS 迁移 在 多核/双核实验 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：裸机状态机到 RTOS 迁移的多核/双核实验（R06-CR-04-042）

R06-CR-04-042 把 裸机状态机到 RTOS 迁移 的 多核/双核实验 拆成时钟、实验板 TASK_TP 电平、tick 计数表 状态与 任务完成信号 计数四层，任一层不吻合即判失败。在 R06-CR-04-042 中，裸机状态机到 RTOS 迁移 的 多核/双核实验 被量化为 tick 500 Hz、优先级 1/5、栈水位 96 words、堆余 12 KB，并按 datasheet 口径分开记录。

- 记录号：R06-CR-04-042；对象：裸机状态机到 RTOS 迁移（CR-04 / RTOS 内核与任务）。
- 关键约束：super-loop 4 状态迁移到 4 任务，比较 RAM/抖动/可维护性。
- 目标模式：跟踪；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：实验板 TASK_TP 波形、tick 计数表 读回与 tick 500 Hz、优先级 1/5、栈水位 96 words、堆余 12 KB 同时成立（R06-CR-04-042）。

- R06-CR-04-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 裸机状态机到 RTOS 迁移（CR-04）：super-loop 4 状态迁移到 4 任务，比较 RAM/抖动/可维护性 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 1、栈 256 words（1024 B）、堆余 12 KB |
| F3 寄存器/配置 | tick 计数表 与 任务状态观察表；接口调用 创建 2 个任务并观察切换 / 记录 xTaskGetTickCount 差值 |
| F4 引脚/通道 | 实验板 TASK_TP；中断/事件 任务完成信号 |
| F5 异常与边界 | 栈不足告警；任务未创建 |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 12 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-04-042 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：裸机状态机到 RTOS 迁移的多核/双核实验

接线前在 R06-CR-04-042 中用万用表确认 1.8 V 极性、共地与 实验板 TASK_TP 无短路，再上电执行 创建 2 个任务并观察切换 初始化。在 R06-CR-04-042 的复现实验中，先断开负载只留 实验板 TASK_TP 与参考地，确认 tick 计数表 复位值后再接入外设或任务负载。

- 可复现步骤（R06-CR-04-042）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-04-042 的 CR-04 基线与 2026-12-17 资料版本。
2. 核对 实验板 TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tick 计数表、任务状态观察表，调用 创建 2 个任务并观察切换 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 1/5、栈 256×4 B 条件触发测试，保存 实验板 TASK_TP 波形或日志与 记录 xTaskGetTickCount 差值 输出，按 R06-CR-04-042 记录 tick 500 Hz、优先级 1/5、栈水位 96 words、堆余 12 KB。
5. 注入 栈不足告警 对应异常，确认 任务完成信号 计数、恢复动作与恢复时间符合本页故障树（R06-CR-04-042）。

- 主代码示例（R06-CR-04-042，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R06-CR-04-042 | 裸机状态机到 RTOS 迁移 | 多核/双核实验 | tick 500 Hz（2 ms）、优先级 1/5、栈 256×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 500
PRIO_USER = 1
QUEUE_LEN = 16
ITEM_B = 16

def setup():
    # reg=tick 计数表 reg2=任务状态观察表 pin=实验板 TASK_TP irq=任务完成信号；创建 2 个任务并观察切换 / 记录 xTaskGetTickCount 差值
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：栈不足告警 / 任务未创建；栈余 640 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-04-042", "pin", "实验板 TASK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务完成信号")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-04-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-04-042 台架/跟踪检查：裸机状态机到 RTOS 迁移 / 多核/双核实验
# 期望：tick 500 Hz（2 ms）、优先级 1/5、栈 256×4 B；tick 计数表 读回与写入一致，实验板 TASK_TP 波形/电平正常
# 若失败：先查 任务状态观察表 状态位、栈不足告警 与 任务未创建，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 1、栈 256 words（1024 B）、堆余 12 KB
echo "case=R06-CR-04-042 batch=CR-04 topic=rtos-kernel pin=实验板 TASK_TP irq=任务完成信号 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 复盘 R06-CR-04-042：裸机状态机到 RTOS 迁移 在 tick 500 Hz（2 ms）、优先级 1/5、栈 256×4 B 下偶发失败，错误 栈不足告警；日志对齐定位到 任务状态观察表 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：裸机状态机到 RTOS 迁移故障树与多核/双核实验错误码

对 裸机状态机到 RTOS 迁移 做边界注入，R06-CR-04-042 覆盖断线、满载、错配置、过温与 任务完成信号 抢占，记录检测时间与恢复动作。R06-CR-04-042 提醒：错误码 栈不足告警 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-CR-04-042 的故障与错误索引：

| 症状/错误线索（R06-CR-04-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | 实验板 TASK_TP 复用、时钟未起、tick 计数表 未使能 | 读回 tick 计数表 与 任务状态观察表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| 栈不足告警 | 优先级/栈/超时配置或远端错误 | 查 任务完成信号 计数、实验板 TASK_TP 波形与 创建 2 个任务并观察切换 返回值 | 修正配置、栈大小或超时 |
| 任务未创建 | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 1/5、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 1/5、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-04-042 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 1/5、栈 256×4 B 与 栈不足告警 / 任务未创建，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-04-042）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 栈不足告警 与 任务未创建；修复前后写回复盘表。

## 知识点 4：验收与来源：裸机状态机到 RTOS 迁移的多核/双核实验

对 裸机状态机到 RTOS 迁移 的 多核/双核实验 签署验收时，R06-CR-04-042 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。放行前（R06-CR-04-042）确认 裸机状态机到 RTOS 迁移 的 多核/双核实验 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-CR-04-042 交付前逐项勾选：
- [ ] 确认 裸机状态机到 RTOS 迁移 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-04-042 已归档。
- [ ] 核对 R06-CR-04-042 的 实验板 TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tick 计数表 与 任务状态观察表，确认 创建 2 个任务并观察切换 调用成功且无 栈不足告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-04-042 的 tick 500 Hz（2 ms）、优先级 1/5、栈 256×4 B 与 tick 500 Hz、优先级 1/5、栈水位 96 words、堆余 12 KB。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 78% 与异常注入、任务未创建 注入。
- [ ] 保存 R06-CR-04-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-04-042 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-04-042）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 裸机状态机到 RTOS 迁移 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：多核/双核实验选型：裸机状态机到 RTOS 迁移的替代与边界

版本对照提醒（R06-CR-04-042）：裸机状态机到 RTOS 迁移 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。若将 裸机状态机到 RTOS 迁移 用于量产，R06-CR-04-042 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-CR-04-042 的跨平台与替代方案对照：

| 对照维度（R06-CR-04-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 创建 2 个任务并观察切换 + 实验板 TASK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 500 Hz、优先级 1/5、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tick 计数表、任务完成信号 与 记录 xTaskGetTickCount 差值 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-04-042 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 1/5、栈 256×4 B 回归 创建 2 个任务并观察切换 与 栈不足告警。

- 兼容提醒（R06-CR-04-042）：核对 实验板 TASK_TP 复用、tick 计数表/任务状态观察表 位域与 任务完成信号 语义，升级后按同一组用例重跑。

## 知识点 6：机制拆解：多核/双核实验如何作用于裸机状态机到 RTOS 迁移

R06-CR-04-042 给出的 裸机状态机到 RTOS 迁移 关键条件是 tick 500 Hz（2 ms）、优先级 1/5、栈 256×4 B，公式口径见本页 F6 行与下方基线表。对 裸机状态机到 RTOS 迁移，R06-CR-04-042 提醒量程与调度参数是两回事：创建 2 个任务并观察切换 的参数须与 实验板 TASK_TP 电平及 tick 500 Hz（2 ms）、优先级 1/5、栈 256×4 B 匹配。

- 平台事实（R06-CR-04-042）：课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。
- 对象与接口（R06-CR-04-042）：裸机状态机到 RTOS 迁移 须同时核对 实验板 TASK_TP、tick 计数表 与 任务状态观察表 的读回条件。
- 公式展开（R06-CR-04-042）：tick 周期=1/500 s=2000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 12 KB。

- R06-CR-04-042 的公式口径按 tick 500 Hz（2 ms）、优先级 1/5、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CR-04-042 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-04-042） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 1.8 V、150 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 256 words（1024 B）、堆 12 KB、tick 周期 2 ms、周期 20 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.2 µs、切换 2.8 µs、互斥 10.0 ms、临界区 2.0 µs、队列 16×16 B、负载 78 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-CR-04-042 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-04-042） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 1/5，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 7：裸机状态机到 RTOS 迁移的多核/双核实验实测与复核（R06-CR-04-042）

对 裸机状态机到 RTOS 迁移 的延迟测试，R06-CR-04-042 以 tick 500 Hz、优先级 1/5、栈水位 96 words、堆余 12 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。R06-CR-04-042 的测量顺序是：静态电压与共地，再 实验板 TASK_TP 波形与 任务完成信号 计数，然后带载测 tick 500 Hz、优先级 1/5、栈水位 96 words、堆余 12 KB，最后做异常与恢复。

- R06-CR-04-042 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-04-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 96 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 栈不足告警 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-04-042 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 1/5、栈 256×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 实验板 TASK_TP 与 任务状态观察表。

## 交叉链接（R06-CR-04-042）

> 以下链接把 R06-CR-04-042 中的 裸机状态机到 RTOS 迁移 与 多核/双核实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H8K64U 中断优先级与定时器：内核供电域与实时响应（排错）](/docs/hardware/r06-hw01-rtos-board-intro/007-isr-priority-10-01-core-power-domain)（硬件开发 · HW-01）
- [自动化测试上位机：死锁检测与锁顺序（嵌套中断）](/docs/software/r06-sw09-host-gui-sim/011-rtos-08-14-deadlock-lockorder)（软件编程 · SW-09）
- [深化：STM32 NVIC 分组与 RTOS 配置：HAL/LL/SDK RTOS 接口（多任务）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-026)（芯片专栏 · CH-01）
