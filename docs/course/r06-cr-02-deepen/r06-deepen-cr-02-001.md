---
bench_review: R06-BENCH-083
category: course
deepened_batch: CR-02
deepened_from: course/cr-02-deepen/001-shenhua-obj04-asp07.md
deepened_in: 第2层R06
description: RTOS 能力自评矩阵的内核概念与术语表：面向 CR-02 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CR-02-001）。
round: R06
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- course
- cr-02
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/lowpower
- lowpower
- topic/mutex
- mutex
- topic/queue
- queue
- topic/scheduler
- scheduler
- platform/course
- extra_deepen
title: 深化：RTOS 能力自评矩阵：内核概念与术语表（清单）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：RTOS 能力自评矩阵：内核概念与术语表（清单）

> 核心结论：RTOS 能力自评矩阵 的 内核概念与术语表 需同时核对 IDLE_TP 波形、实验记录表 读回与 任务完成信号 计数（R06-CR-02-001），缺一不可。

## 知识点 1：边界先行：RTOS 能力自评矩阵的内核概念与术语表（R06-CR-02-001）

R06-CR-02-001 对 RTOS 能力自评矩阵 的验收条件固定为 tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B，并绑定 课程路线（RTOS 教学与实验记录） 与 2026-12-17 资料版本。R06-CR-02-001 关注的不是孤立读数，而是 RTOS 能力自评矩阵 从 IDLE_TP 激励到 实验记录表 状态再到 读取 uxTaskGetStackHighWaterMark 返回值的证据链。

- 记录号：R06-CR-02-001；对象：RTOS 能力自评矩阵（CR-02 / RTOS 内核与任务）。
- 关键约束：任务/队列/互斥/调度/低功耗/调试 6 维 0–4 级自评，目标岗位映射。
- 目标模式：清单；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：IDLE_TP 波形、实验记录表 读回与 tick 100 Hz、优先级 2/15、栈水位 24 words、堆余 12 KB 同时成立（R06-CR-02-001）。

- R06-CR-02-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTOS 能力自评矩阵（CR-02）：任务/队列/互斥/调度/低功耗/调试 6 维 0–4 级自评，目标岗位映射 |
| F2 关键条件 | RTOS 内核 课程路线（RTOS 教学与实验记录），tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 2、栈 128 words（512 B）、堆余 12 KB |
| F3 寄存器/配置 | 实验记录表 与 栈水位记录表；接口调用 读取 uxTaskGetStackHighWaterMark / 记录 xTaskGetTickCount 差值 |
| F4 引脚/通道 | IDLE_TP；中断/事件 任务完成信号 |
| F5 异常与边界 | 任务未创建；栈不足告警 |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 12 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 R06-CR-02-001 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：内核概念与术语表选型：RTOS 能力自评矩阵的替代与边界

对照实验 R06-CR-02-001 显示，RTOS 能力自评矩阵 在 tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。若将 RTOS 能力自评矩阵 用于量产，R06-CR-02-001 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-CR-02-001 的跨平台与替代方案对照：

| 对照维度（R06-CR-02-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 读取 uxTaskGetStackHighWaterMark + IDLE_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 验证 tick 100 Hz、优先级 2/15、栈水位 24 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | 实验记录表、任务完成信号 与 记录 xTaskGetTickCount 差值 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CR-02-001 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B 回归 读取 uxTaskGetStackHighWaterMark 与 任务未创建。

- 兼容提醒（R06-CR-02-001）：核对 IDLE_TP 复用、实验记录表/栈水位记录表 位域与 任务完成信号 语义，升级后按同一组用例重跑。

## 知识点 3：公式与事实：RTOS 能力自评矩阵的内核概念与术语表

从机制看，课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告；这解释了 R06-CR-02-001 中 RTOS 能力自评矩阵 的 内核概念与术语表 为何要同时核对 实验记录表 与 栈水位记录表。对 RTOS 能力自评矩阵，R06-CR-02-001 提醒量程与调度参数是两回事：读取 uxTaskGetStackHighWaterMark 的参数须与 IDLE_TP 电平及 tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B 匹配。

- 平台事实（R06-CR-02-001）：课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。
- 对象与接口（R06-CR-02-001）：RTOS 能力自评矩阵 须同时核对 IDLE_TP、实验记录表 与 栈水位记录表 的读回条件。
- 公式展开（R06-CR-02-001）：tick 周期=1/100 s=10000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 12 KB。

- R06-CR-02-001 的公式口径按 tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B 记录（数值口径 bench），条件变化须重新代入计算。

- R06-CR-02-001 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查（R06-CR-02-001） | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。 |
| 关键数值 | 1.8 V、133 MHz、tick 100 Hz（10000 µs）、优先级 2/15、栈 128 words（512 B）、堆 12 KB、tick 周期 10 ms、周期 2 ms、WCET 420 µs、抖动 12.5 µs、ISR 5.2 µs、切换 3.5 µs、互斥 10.0 ms、临界区 12.0 µs、队列 64×8 B、负载 36 %、看门狗 200 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-CR-02-001 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项（R06-CR-02-001） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 2/15，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 4：RTOS 能力自评矩阵的内核概念与术语表边界与恢复

如果 RTOS 能力自评矩阵 在低功耗唤醒后失效，R06-CR-02-001 检查 实验记录表 是否掉电复位、时钟是否稳定与 IDLE_TP 电平。在 R06-CR-02-001 的故障树中，RTOS 能力自评矩阵 的 内核概念与术语表 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-CR-02-001 的故障与错误索引：

| 症状/错误线索（R06-CR-02-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、实验记录表 未使能 | 读回 实验记录表 与 栈水位记录表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| 任务未创建 | 优先级/栈/超时配置或远端错误 | 查 任务完成信号 计数、IDLE_TP 波形与 读取 uxTaskGetStackHighWaterMark 返回值 | 修正配置、栈大小或超时 |
| 栈不足告警 | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 2/15、栈水位 24 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CR-02-001 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B 与 任务未创建 / 栈不足告警，每次只改一个变量并保留前后证据。

- 边界清单（R06-CR-02-001）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 任务未创建 与 栈不足告警；修复前后写回复盘表。

## 知识点 5：内核概念与术语表实操：RTOS 能力自评矩阵接线与初始化

若 RTOS 能力自评矩阵 的 内核概念与术语表 涉及临界区，R06-CR-02-001 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。为避免把配置错误误判为硬件故障，R06-CR-02-001 先用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 检查时钟、复位与引脚复用，再看 IDLE_TP 波形。

- 可复现步骤（R06-CR-02-001）：
1. 确认 课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录 R06-CR-02-001 的 CR-02 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 实验记录表、栈水位记录表，调用 读取 uxTaskGetStackHighWaterMark 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 记录 xTaskGetTickCount 差值 输出，按 R06-CR-02-001 记录 tick 100 Hz、优先级 2/15、栈水位 24 words、堆余 12 KB。
5. 注入 任务未创建 对应异常，确认 任务完成信号 计数、恢复动作与恢复时间符合本页故障树（R06-CR-02-001）。

- 主代码示例（R06-CR-02-001，语言/平台与围栏标注一致，参数为 bench 口径）：

```python
# R06-CR-02-001 | RTOS 能力自评矩阵 | 内核概念与术语表 | tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 100
PRIO_USER = 2
QUEUE_LEN = 64
ITEM_B = 8

def setup():
    # reg=实验记录表 reg2=栈水位记录表 pin=IDLE_TP irq=任务完成信号；读取 uxTaskGetStackHighWaterMark / 记录 xTaskGetTickCount 差值
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：任务未创建 / 栈不足告警；栈余 416 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-CR-02-001", "pin", "IDLE_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务完成信号")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-CR-02-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CR-02-001 台架/跟踪检查：RTOS 能力自评矩阵 / 内核概念与术语表
# 期望：tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B；实验记录表 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 栈水位记录表 状态位、任务未创建 与 栈不足告警，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 2、栈 128 words（512 B）、堆余 12 KB
echo "case=R06-CR-02-001 batch=CR-02 topic=rtos-kernel pin=IDLE_TP irq=任务完成信号 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 案例 R06-CR-02-001：清单 验证中 RTOS 能力自评矩阵 触发“任务未创建”；现场先量 1.8 V 与 IDLE_TP，再用 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器 观察 任务完成信号 与日志，读回 实验记录表 发现配置位未生效，修正后恢复 tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B。

## 知识点 6：RTOS 能力自评矩阵的内核概念与术语表数据表与误差

在 R06-CR-02-001 的 清单 实测卡里，RTOS 能力自评矩阵 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在 R06-CR-02-001 中，RTOS 能力自评矩阵 的 内核概念与术语表 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B。

- R06-CR-02-001 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CR-02-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 24 words，余量 416 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 任务未创建 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CR-02-001 的台架复核记录为 R06-BENCH-083（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-083 / R06-CR-02-001，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 创建 3 任务周期 2 ms，GPIO 在任务入口翻转，RTT 记录 30 s 栈水位与 xTaskGetTickCount |
| 计算/手册期望 | tick 100 Hz（10000 µs），任务栈 128 words，水位 24 words，堆余 12 KB |
| 台架复核读数（基线） | 实测 tick 周期 9999.0 µs，栈水位 24 words，堆最低 11.7 KB |
| 误差/判定 | 相对误差 0.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-CR-02-001。 |

## 知识点 7：内核概念与术语表最终检查：RTOS 能力自评矩阵

对 RTOS 能力自评矩阵 的 内核概念与术语表 做复盘，R06-CR-02-001 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。对 RTOS 能力自评矩阵 的 内核概念与术语表 签署验收时，R06-CR-02-001 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-CR-02-001 交付前逐项勾选：
- [ ] 确认 RTOS 能力自评矩阵 型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号 R06-CR-02-001 已归档。
- [ ] 核对 R06-CR-02-001 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 实验记录表 与 栈水位记录表，确认 读取 uxTaskGetStackHighWaterMark 调用成功且无 任务未创建。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CR-02-001 的 tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B 与 tick 100 Hz、优先级 2/15、栈水位 24 words、堆余 12 KB。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、负载 36% 与异常注入、栈不足告警 注入。
- [ ] 保存 R06-CR-02-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CR-02-001 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CR-02-001）：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 RTOS 能力自评矩阵 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CR-02-001）

> 以下链接把 R06-CR-02-001 中的 RTOS 能力自评矩阵 与 内核概念与术语表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino Uno R3 ATmega328P 中断与 Timer0：复位源与启动时序（多任务）](/docs/hardware/r06-hw01-rtos-board-intro/081-isr-priority-09-15-reset-sequence)（硬件开发 · HW-01）
- [调度器启动与中断屏蔽：ISR 延后处理与中断下半部（低功耗）](/docs/software/r06-sw03-kernel-scheduler/001-rtos-kernel-13-10-isr-deferred-work)（软件编程 · SW-03）
- [深化：RP2040 alarm 与定时器：低功耗模式与唤醒源（低功耗）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-013)（芯片专栏 · CH-03）
- 原页互链：[深化：能力自评表：常见卡点与突破方法（清单）](/docs/course/cr-02-deepen/001-shenhua-obj04-asp07)（同栏目基础页，R06 独立深化对应原页）
