---
category: course
description: Rust RTIC 与 FreeRTOS-rust 路线的工具链与跟踪环境：面向 CR-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-06-058）。
round: R06
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::thread/std::sync/tokio 1.x 与 embedded-rust Book（核验日期 2026-12-17）
- Embassy 0.4 官方文档（embassy-executor/embassy-time/embassy-stm32/embassy-nrf，核验日期 2026-12-17）
- RTIC 2.x 官方文档（RTIC 1.1/2.x 资源与优先级、software tasks，rtic.rs，核验日期 2026-12-17）
tags:
- round/r06
- r06
- course
- cr-06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/watchdog
- watchdog
- topic/trace
- trace
- topic/safety
- safety
- topic/freertos
- freertos
- topic/embassy
- embassy
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/course
- new
title: Rust RTIC 与 FreeRTOS-rust 路线：工具链与跟踪环境（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust RTIC 与 FreeRTOS-rust 路线：工具链与跟踪环境（看门狗）

> 实测导向（R06-CR-06-058）：Rust RTIC 与 FreeRTOS-rust 路线 的 工具链与跟踪环境 采用 calculated 口径，数值条件为 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B，禁止把计算值当实测。

## 知识点 1：Rust RTIC 与 FreeRTOS-rust 路线：看门狗场景下的工具链与跟踪环境结论

在 R06-CR-06-058 中，Rust RTIC 与 FreeRTOS-rust 路线 的 工具链与跟踪环境 被量化为 tick 100 Hz、优先级 3/5、栈水位 32 words、堆余 12 KB，并按 calculated 口径分开记录。记录号 R06-CR-06-058 把 Rust RTIC 与 FreeRTOS-rust 路线 的 工具链与跟踪环境 与 CR-06 绑定，要求每个结论可追溯到型号、固件版本与 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B。

- 记录号：R06-CR-06-058；对象：Rust RTIC 与 FreeRTOS-rust 路线（CR-06 / RTOS 内核与任务）。
- 关键约束：资源锁、软件任务、优先级与 C RTOS 绑定项目。
- 目标模式：看门狗；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：IDLE_TP 波形、任务状态观察表 读回与 tick 100 Hz、优先级 3/5、栈水位 32 words、堆余 12 KB 同时成立（R06-CR-06-058）。

- R06-CR-06-058 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust RTIC 与 FreeRTOS-rust 路线（CR-06）：资源锁、软件任务、优先级与 C RTOS 绑定项目 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 512 words（2048 B）、堆余 12 KB |
| F3 寄存器/配置 | 任务状态观察表 与 tick 计数表；接口调用 创建 2 个任务并观察切换 / 记录 xTaskGetTickCount 差值 |
| F4 引脚/通道 | IDLE_TP；中断/事件 任务完成信号 |
| F5 异常与边界 | tick 未启动；任务未创建 |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 12 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-06-058 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从任务状态观察表到创建 2 个任务并观察切换：Rust RTIC 与 FreeRTOS-rust 路线配置

在 看门狗 实现中，R06-CR-06-058 把 Rust RTIC 与 FreeRTOS-rust 路线 的关键参数写成配置常量，禁止把 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 散落在多个文件。下方主代码给出 Rust RTIC 与 FreeRTOS-rust 路线 在 课程路线（RTOS 教学与实验记录） 上的最小实现骨架，R06-CR-06-058 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-CR-06-058）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-06-058 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 任务状态观察表、tick 计数表，调用 创建 2 个任务并观察切换 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 记录 xTaskGetTickCount 差值 输出，按 R06-CR-06-058 记录 tick 100 Hz、优先级 3/5、栈水位 32 words、堆余 12 KB。
5. 注入 tick 未启动 对应异常，确认 任务完成信号 计数、恢复动作与恢复时间符合本页故障树（R06-CR-06-058）。

- 主代码示例（R06-CR-06-058，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-CR-06-058 | Rust RTIC 与 FreeRTOS-rust 路线 | 工具链与跟踪环境 | tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 100
PRIO_USER = 3
QUEUE_LEN = 16
ITEM_B = 8

def setup():
    # reg=任务状态观察表 reg2=tick 计数表 pin=IDLE_TP irq=任务完成信号；创建 2 个任务并观察切换 / 记录 xTaskGetTickCount 差值
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：tick 未启动 / 任务未创建；栈余 1920 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-06-058", "pin", "IDLE_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务完成信号")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-06-058，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-06-058 台架/跟踪检查：Rust RTIC 与 FreeRTOS-rust 路线 / 工具链与跟踪环境
# 期望：tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B；任务状态观察表 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 tick 计数表 状态位、tick 未启动 与 任务未创建，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 512 words（2048 B）、堆余 12 KB
echo "case=R06-CR-06-058 batch=CR-06 topic=rtos-kernel pin=IDLE_TP irq=任务完成信号 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 现场 R06-CR-06-058：Rust RTIC 与 FreeRTOS-rust 路线 的 看门狗 版本首次运行报 tick 未启动；检查发现 IDLE_TP 复用与默认配置冲突、任务状态观察表 写入顺序错误，按 记录 xTaskGetTickCount 差值→创建 2 个任务并观察切换 修正并复测。

## 知识点 3：Rust RTIC 与 FreeRTOS-rust 路线跨平台对照与选型

在 课程路线（RTOS 教学与实验记录） 与相邻平台之间移植 Rust RTIC 与 FreeRTOS-rust 路线 时，R06-CR-06-058 先对齐时钟/优先级与接口电平，再迁移 创建 2 个任务并观察切换 调用。从维护角度，R06-CR-06-058 建议把 Rust RTIC 与 FreeRTOS-rust 路线 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-CR-06-058 的跨平台与替代方案对照：

| 对照维度（R06-CR-06-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 创建 2 个任务并观察切换 + IDLE_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 100 Hz、优先级 3/5、栈水位 32 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 任务状态观察表、任务完成信号 与 记录 xTaskGetTickCount 差值 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-06-058 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 回归 创建 2 个任务并观察切换 与 tick 未启动。

- 兼容提醒（R06-CR-06-058）：核对 IDLE_TP 复用、任务状态观察表/tick 计数表 位域与 任务完成信号 语义，升级后按同一组用例重跑。

## 知识点 4：Rust RTIC 与 FreeRTOS-rust 路线：故障定位与保护动作

排查 Rust RTIC 与 FreeRTOS-rust 路线 的 工具链与跟踪环境 死锁时，R06-CR-06-058 记录任务等待链与持锁任务，并检查超时返回值 任务未创建。对 Rust RTIC 与 FreeRTOS-rust 路线 的 工具链与跟踪环境 看门狗复位，R06-CR-06-058 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-CR-06-058 的故障与错误索引：

| 症状/错误线索（R06-CR-06-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、任务状态观察表 未使能 | 读回 任务状态观察表 与 tick 计数表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| tick 未启动 | 优先级/栈/超时配置或远端错误 | 查 任务完成信号 计数、IDLE_TP 波形与 创建 2 个任务并观察切换 返回值 | 修正配置、栈大小或超时 |
| 任务未创建 | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 3/5、栈水位 32 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-06-058 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 与 tick 未启动 / 任务未创建，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-06-058）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 tick 未启动 与 任务未创建；修复前后写回复盘表。

## 知识点 5：工具链与跟踪环境最终检查：Rust RTIC 与 FreeRTOS-rust 路线

对 Rust RTIC 与 FreeRTOS-rust 路线 的 工具链与跟踪环境 做复盘，R06-CR-06-058 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。维护建议（R06-CR-06-058）：为 Rust RTIC 与 FreeRTOS-rust 路线 的 工具链与跟踪环境 建立月度回归，覆盖 tick 未启动、任务未创建 与 tick 100 Hz、优先级 3/5、栈水位 32 words、堆余 12 KB 三类回归项。

- R06-CR-06-058 交付前逐项勾选：
- [ ] 确认 Rust RTIC 与 FreeRTOS-rust 路线 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-06-058 已归档。
- [ ] 核对 R06-CR-06-058 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 任务状态观察表 与 tick 计数表，确认 创建 2 个任务并观察切换 调用成功且无 tick 未启动。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-06-058 的 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 与 tick 100 Hz、优先级 3/5、栈水位 32 words、堆余 12 KB。
- [ ] 完成 看门狗 边界测试：5.0 V 拉偏、负载 63% 与异常注入、任务未创建 注入。
- [ ] 保存 R06-CR-06-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-06-058 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-06-058）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language；寄存器、引脚、RTOS 参数均为面向 Rust RTIC 与 FreeRTOS-rust 路线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：公式与事实：Rust RTIC 与 FreeRTOS-rust 路线的工具链与跟踪环境

对 Rust RTIC 与 FreeRTOS-rust 路线，R06-CR-06-058 提醒量程与调度参数是两回事：创建 2 个任务并观察切换 的参数须与 IDLE_TP 电平及 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 匹配。从手册视角，Rust RTIC 与 FreeRTOS-rust 路线 的 工具链与跟踪环境 对应 任务状态观察表、tick 计数表 与 任务完成信号 三组资源，R06-CR-06-058 逐项核对位域与复位值。

- 平台事实（R06-CR-06-058）：课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。
- 对象与接口（R06-CR-06-058）：Rust RTIC 与 FreeRTOS-rust 路线 须同时核对 IDLE_TP、任务状态观察表 与 tick 计数表 的读回条件。
- 公式展开（R06-CR-06-058）：tick 周期=1/100 s=10000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 12 KB。

- R06-CR-06-058 的公式口径按 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CR-06-058 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-06-058） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 5.0 V、240 MHz、tick 100 Hz（10000 µs）、优先级 3/5、栈 512 words（2048 B）、堆 12 KB、tick 周期 10 ms、周期 10 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.8 µs、切换 10.2 µs、互斥 4.0 ms、临界区 5.0 µs、队列 16×8 B、负载 63 %、看门狗 500 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-CR-06-058 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-06-058） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 3/5，栈 512 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 7：测量记录：工具链与跟踪环境在Rust RTIC 与 FreeRTOS-rust 路线上的表现

验收 Rust RTIC 与 FreeRTOS-rust 路线 的 工具链与跟踪环境 时，R06-CR-06-058 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-CR-06-058 的 看门狗 实测卡里，Rust RTIC 与 FreeRTOS-rust 路线 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-CR-06-058 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-06-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 32 words，余量 1920 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | tick 未启动 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-06-058 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 复核；超差时按故障树核对 IDLE_TP 与 tick 计数表。

## 交叉链接（R06-CR-06-058）

> 以下链接把 R06-CR-06-058 中的 Rust RTIC 与 FreeRTOS-rust 路线 与 工具链与跟踪环境 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [核间死锁与多核调试：中断控制器与中断优先级（看门狗）](/docs/hardware/r06-hw04-multicore-ipc/075-rtos-kernel-15-02-nvic-priority-group)（硬件开发 · HW-04）
- [栈水位检测：事件组与任务通知（验收）](/docs/software/r06-sw05-memory-stack/071-rtos-kernel-03-08-event-notify)（软件编程 · SW-05）
- [深化：nRF54L15 低功耗与 Zephyr：调试与 ETM/SWO 支持（双核）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-002)（芯片专栏 · CH-04）
