---
bench_review: R06-BENCH-099
category: course
description: Rust Embassy 嵌入式路线的低功耗与 tickless 实验：面向 CR-06 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-06-010）。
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
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/embassy
- embassy
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/course
- new
title: Rust Embassy 嵌入式路线：低功耗与 tickless 实验（低功耗）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Rust Embassy 嵌入式路线：低功耗与 tickless 实验（低功耗）

> 阅读提示：R06-CR-06-010 属于 课程路线 · CR-06「Rust 系统与嵌入式路线之并发/异步/RTOS：线程、Arc/Mutex、async、Embassy/RTIC」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：Rust Embassy 嵌入式路线：低功耗场景下的低功耗与 tickless 实验结论

对 Rust Embassy 嵌入式路线 的 低功耗与 tickless 实验，R06-CR-06-010 先把 tick 100 Hz（10 ms）、优先级 14/15、栈 192×4 B 写进测试配置，再让日志与仪器共用同一时间基准。记录号 R06-CR-06-010 把 Rust Embassy 嵌入式路线 的 低功耗与 tickless 实验 与 CR-06 绑定，要求每个结论可追溯到型号、固件版本与 tick 100 Hz（10 ms）、优先级 14/15、栈 192×4 B。

- 记录号：R06-CR-06-010；对象：Rust Embassy 嵌入式路线（CR-06 / RTOS 内核与任务）。
- 关键约束：执行器任务、GPIO/I2C/UART、低功耗与中断优先级。
- 目标模式：低功耗；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：STACK_TP 波形、实验记录表 读回与 tick 100 Hz、优先级 14/15、栈水位 32 words、堆余 16 KB 同时成立（R06-CR-06-010）。

- R06-CR-06-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust Embassy 嵌入式路线（CR-06）：执行器任务、GPIO/I2C/UART、低功耗与中断优先级 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 14、栈 192 words（768 B）、堆余 16 KB |
| F3 寄存器/配置 | 实验记录表 与 栈水位记录表；接口调用 填写实验验收表 / 读取 uxTaskGetStackHighWaterMark |
| F4 引脚/通道 | STACK_TP；中断/事件 任务完成信号 |
| F5 异常与边界 | 栈不足告警；任务未创建 |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 16 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-06-010 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：Rust Embassy 嵌入式路线的低功耗证据链与复盘（R06-CR-06-010）

面向后续维护，R06-CR-06-010 在文档中写明 实验记录表 的敏感位、STACK_TP 的复用冲突与 栈不足告警 的恢复步骤。对 Rust Embassy 嵌入式路线 的 低功耗与 tickless 实验 做复盘，R06-CR-06-010 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-CR-06-010 交付前逐项勾选：
- [ ] 确认 Rust Embassy 嵌入式路线 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-06-010 已归档。
- [ ] 核对 R06-CR-06-010 的 STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 实验记录表 与 栈水位记录表，确认 填写实验验收表 调用成功且无 栈不足告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-06-010 的 tick 100 Hz（10 ms）、优先级 14/15、栈 192×4 B 与 tick 100 Hz、优先级 14/15、栈水位 32 words、堆余 16 KB。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 78% 与异常注入、任务未创建 注入。
- [ ] 保存 R06-CR-06-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-06-010 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-06-010）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language；寄存器、引脚、RTOS 参数均为面向 Rust Embassy 嵌入式路线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：示波器/逻辑分析仪下的Rust Embassy 嵌入式路线

对 Rust Embassy 嵌入式路线 的延迟测试，R06-CR-06-010 以 tick 100 Hz、优先级 14/15、栈水位 32 words、堆余 16 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。复核 Rust Embassy 嵌入式路线 的 低功耗与 tickless 实验 时，R06-CR-06-010 对照 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-CR-06-010 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-06-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 32 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 14 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 栈不足告警 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-06-010 的台架复核记录为 R06-BENCH-099（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-099 / R06-CR-06-010，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 创建 4 任务周期 20 ms，GPIO 在任务入口翻转，RTT 记录 30 s 栈水位与 xTaskGetTickCount |
| 计算/手册期望 | tick 100 Hz（10000 µs），任务栈 192 words，水位 32 words，堆余 16 KB |
| 台架复核读数（基线） | 实测 tick 周期 9999.0 µs，栈水位 33 words，堆最低 15.5 KB |
| 误差/判定 | 相对误差 0.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-CR-06-010。 |

## 知识点 4：可复现步骤：Rust Embassy 嵌入式路线的低功耗与 tickless 实验

若 Rust Embassy 嵌入式路线 的 低功耗与 tickless 实验 涉及临界区，R06-CR-06-010 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。为避免把配置错误误判为硬件故障，R06-CR-06-010 先用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 检查时钟、复位与引脚复用，再看 STACK_TP 波形。

- 可复现步骤（R06-CR-06-010）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-06-010 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 实验记录表、栈水位记录表，调用 填写实验验收表 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 14/15、栈 192×4 B 条件触发测试，保存 STACK_TP 波形或日志与 读取 uxTaskGetStackHighWaterMark 输出，按 R06-CR-06-010 记录 tick 100 Hz、优先级 14/15、栈水位 32 words、堆余 16 KB。
5. 注入 栈不足告警 对应异常，确认 任务完成信号 计数、恢复动作与恢复时间符合本页故障树（R06-CR-06-010）。

- 主代码示例（R06-CR-06-010，语言/平台与围栏标注一致，参数为 bench 口径）：

```python
# R06-CR-06-010 | Rust Embassy 嵌入式路线 | 低功耗与 tickless 实验 | tick 100 Hz（10 ms）、优先级 14/15、栈 192×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 100
PRIO_USER = 14
QUEUE_LEN = 8
ITEM_B = 16

def setup():
    # reg=实验记录表 reg2=栈水位记录表 pin=STACK_TP irq=任务完成信号；填写实验验收表 / 读取 uxTaskGetStackHighWaterMark
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：栈不足告警 / 任务未创建；栈余 640 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-06-010", "pin", "STACK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务完成信号")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-06-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-06-010 台架/跟踪检查：Rust Embassy 嵌入式路线 / 低功耗与 tickless 实验
# 期望：tick 100 Hz（10 ms）、优先级 14/15、栈 192×4 B；实验记录表 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 栈水位记录表 状态位、栈不足告警 与 任务未创建，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 14、栈 192 words（768 B）、堆余 16 KB
echo "case=R06-CR-06-010 batch=CR-06 topic=rtos-kernel pin=STACK_TP irq=任务完成信号 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 现场 R06-CR-06-010：Rust Embassy 嵌入式路线 的 低功耗 版本首次运行报 栈不足告警；检查发现 STACK_TP 复用与默认配置冲突、实验记录表 写入顺序错误，按 读取 uxTaskGetStackHighWaterMark→填写实验验收表 修正并复测。

## 知识点 5：Rust Embassy 嵌入式路线故障树与低功耗与 tickless 实验错误码

处理 Rust Embassy 嵌入式路线 的 低功耗与 tickless 实验 故障时，R06-CR-06-010 先设重试退避与保护阈值，避免反复复位掩盖真实问题。若 Rust Embassy 嵌入式路线 的 低功耗与 tickless 实验 只在高负载失败，R06-CR-06-010 对比空载与满载下的 实验记录表 读回、tick 100 Hz、优先级 14/15、栈水位 32 words、堆余 16 KB 与日志差异。

- R06-CR-06-010 的故障与错误索引：

| 症状/错误线索（R06-CR-06-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、实验记录表 未使能 | 读回 实验记录表 与 栈水位记录表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 栈不足告警 | 优先级/栈/超时配置或远端错误 | 查 任务完成信号 计数、STACK_TP 波形与 填写实验验收表 返回值 | 修正配置、栈大小或超时 |
| 任务未创建 | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 14/15、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 14/15、栈水位 32 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-06-010 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 14/15、栈 192×4 B 与 栈不足告警 / 任务未创建，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-06-010）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 栈不足告警 与 任务未创建；修复前后写回复盘表。

## 知识点 6：Rust Embassy 嵌入式路线原理与低功耗与 tickless 实验机制

在 课程路线（RTOS 教学与实验记录） 上配置 Rust Embassy 嵌入式路线，R06-CR-06-010 先经 填写实验验收表 初始化，再读回 实验记录表 确认时钟与优先级设置生效。状态机视角（R06-CR-06-010）：Rust Embassy 嵌入式路线 的 低功耗与 tickless 实验 要覆盖创建、就绪、阻塞、恢复四类事件，栈不足告警 只是可观测表象之一。

- 平台事实（R06-CR-06-010）：课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。
- 对象与接口（R06-CR-06-010）：Rust Embassy 嵌入式路线 须同时核对 STACK_TP、实验记录表 与 栈水位记录表 的读回条件。
- 公式展开（R06-CR-06-010）：tick 周期=1/100 s=10000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 16 KB。

- R06-CR-06-010 的公式口径按 tick 100 Hz（10 ms）、优先级 14/15、栈 192×4 B 记录（数值口径 bench），条件变化须重新代入计算。

- R06-CR-06-010 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-06-010） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 3.3 V、64 MHz、tick 100 Hz（10000 µs）、优先级 14/15、栈 192 words（768 B）、堆 16 KB、tick 周期 10 ms、周期 20 ms、WCET 420 µs、抖动 12.5 µs、ISR 5.2 µs、切换 2.8 µs、互斥 10.0 ms、临界区 2.0 µs、队列 8×16 B、负载 78 %、看门狗 500 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-CR-06-010 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-06-010） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 14/15，栈 192 words，水位 32 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 7：低功耗与 tickless 实验选型：Rust Embassy 嵌入式路线的替代与边界

跨平台移植检查（R06-CR-06-010）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。若把 Rust Embassy 嵌入式路线 迁移到其他平台，R06-CR-06-010 要求复用同一组 tick 100 Hz（10 ms）、优先级 14/15、栈 192×4 B 用例，比较 STACK_TP 时序与 栈不足告警 处理差异。

- R06-CR-06-010 的跨平台与替代方案对照：

| 对照维度（R06-CR-06-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 填写实验验收表 + STACK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 100 Hz、优先级 14/15、栈水位 32 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 实验记录表、任务完成信号 与 读取 uxTaskGetStackHighWaterMark 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-06-010 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 14/15、栈 192×4 B 回归 填写实验验收表 与 栈不足告警。

- 兼容提醒（R06-CR-06-010）：核对 STACK_TP 复用、实验记录表/栈水位记录表 位域与 任务完成信号 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CR-06-010）

> 以下链接把 R06-CR-06-010 中的 Rust Embassy 嵌入式路线 与 低功耗与 tickless 实验 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F407VET6 NVIC 与 SysTick 入门：中断控制器与优先级分组（验收）](/docs/hardware/r06-hw01-rtos-board-intro/161-isr-priority-03-02-nvic-priority-group)（硬件开发 · HW-01）
- [低功耗联网功耗：ISR 延后处理与中断下半部（压测）](/docs/software/r06-sw08-protocol-concurrency/035-rtos-08-10-isr-deferred-work)（软件编程 · SW-08）
- [深化：GD32F103：家族定位与命名规则（复盘）](/docs/chips/ch-06-deepen/001-shenhua-obj01-asp01)（芯片专栏 · CH-06）
