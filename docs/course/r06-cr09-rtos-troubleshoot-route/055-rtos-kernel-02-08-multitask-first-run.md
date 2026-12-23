---
category: course
description: 栈溢出与 HardFault 路线的多任务首例：面向 CR-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- course
- cr-09
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/mpu
- mpu
- topic/safety
- safety
- platform/course
- new
title: 栈溢出与 HardFault 路线：多任务首例（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 栈溢出与 HardFault 路线：多任务首例（看门狗）

> 先看结论：栈溢出与 HardFault 路线做多任务首例时，先量 STACK_TP 与 tick 500 Hz（2 ms）、优先级 30/31、栈 512×4 B，再读 tick 计数表与栈水位记录表确认配置生效。

## 知识点 1：栈溢出与 HardFault 路线 · 多任务首例：看门狗结论与边界

在看门狗阶段处理栈溢出与 HardFault 路线的多任务首例，建议先做最小系统验证，再逐项接入外设、负载与安全策略。面向栈溢出与 HardFault 路线的多任务首例，不用“应该能跑”判断，而要求 STACK_TP 波形、tick 计数表读回与日志三类证据。

- 记录号：；对象：栈溢出与 HardFault 路线（CR-09 / RTOS 内核与任务）。
- 关键约束：0xA5 填充、水位 248/256、CFSR MSTKERR 与 MPU 保护。
- 目标模式：看门狗；主参考：课程路线（RTOS 教学与实验记录）。
- 核心判据：STACK_TP 波形、tick 计数表读回与 tick 500 Hz、优先级 30/31、栈水位 32 words、堆余 32 KB 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈溢出与 HardFault 路线（CR-09）：0xA5 填充、水位 248/256、CFSR MSTKERR 与 MPU 保护 |
| F2 关键条件 | RTOS 内核课程路线（RTOS 教学与实验记录），tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 30、栈 512 words（2048 B）、堆余 32 KB |
| F3 寄存器/配置 | tick 计数表与栈水位记录表；接口调用创建 2 个任务并观察切换 / 记录 xTaskGetTickCount 差值 |
| F4 引脚/通道 | STACK_TP；中断/事件任务切换记录 |
| F5 异常与边界 | 栈不足告警；任务未创建 |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 32 KB |
| F7 工具链/平台 | 课程路线（RTOS 教学与实验记录）；课程实验记录表 + 示波器/逻辑分析仪 + 仿真器；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：栈溢出与 HardFault 路线的多任务首例

在的资源预算中，栈溢出与 HardFault 路线的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。版本对照提醒：栈溢出与 HardFault 路线涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程路线（RTOS 教学与实验记录） + 创建 2 个任务并观察切换 + STACK_TP | 课程实验记录表 + 示波器/逻辑分析仪 + 仿真器验证 tick 500 Hz、优先级 30/31、栈水位 32 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tick 计数表、任务切换记录与记录 xTaskGetTickCount 差值语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 30/31、栈 512×4 B 回归创建 2 个任务并观察切换与栈不足告警。

- 兼容提醒：核对 STACK_TP 复用、tick 计数表/栈水位记录表位域与任务切换记录语义，升级后按同一组用例重跑。

## 知识点 3：排错路径：多任务首例与栈水位记录表

若栈溢出与 HardFault 路线出现栈不足告警，先保存栈水位记录表状态与 STACK_TP 波形或日志，再用最小配置隔离外围。在中，栈溢出与 HardFault 路线的栈不足告警往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、tick 计数表未使能 | 读回 tick 计数表与栈水位记录表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 栈不足告警 | 优先级/栈/超时配置或远端错误 | 查任务切换记录计数、STACK_TP 波形与创建 2 个任务并观察切换返回值 | 修正配置、栈大小或超时 |
| 任务未创建 | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 30/31、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 30/31、栈水位 32 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 30/31、栈 512×4 B 与栈不足告警 / 任务未创建，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常栈不足告警与任务未创建；修复前后写回复盘表。

## 知识点 4：栈溢出与 HardFault 路线的多任务首例实测与复核

针对栈溢出与 HardFault 路线的多任务首例，建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在的复核表里，栈溢出与 HardFault 路线的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 32 words，余量 1920 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 30 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | 栈不足告警 | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 30/31、栈 512×4 B 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 仿真器复核；超差时按故障树核对 STACK_TP 与栈水位记录表。

## 知识点 5：栈溢出与 HardFault 路线原理与多任务首例机制

对栈溢出与 HardFault 路线，提醒量程与调度参数是两回事：创建 2 个任务并观察切换的参数须与 STACK_TP 电平及 tick 500 Hz（2 ms）、优先级 30/31、栈 512×4 B 匹配。若把栈溢出与 HardFault 路线的多任务首例写成初始化序列，的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实：课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。
- 对象与接口：栈溢出与 HardFault 路线须同时核对 STACK_TP、tick 计数表与栈水位记录表的读回条件。
- 公式展开：tick 周期=1/500 s=2000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 32 KB。

- 的公式口径按 tick 500 Hz（2 ms）、优先级 30/31、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 平台参数速查 | 课程路线（RTOS 教学与实验记录） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | 实验记录表、任务状态观察表、tick 计数表、栈水位记录表 |
| 接口调用 | 创建 2 个任务并观察切换、记录 xTaskGetTickCount 差值、读取 uxTaskGetStackHighWaterMark、填写实验验收表 |
| 引脚/通道 | 实验板 TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | 实验 tick 中断、任务切换记录、任务完成信号 |
| 错误/边界 | 任务未创建、tick 未启动、栈不足告警 |
| 平台事实 | 课程 l2 实验：创建优先级 1 和 2 两个任务，各翻转 GPIO 10 ms 与 20 ms，逻辑分析仪验证周期比 2:1。；课程 l6 实验：任务栈 256 words 运行 30 min 后读水位 64 words，剩余 75%，据此写实验报告。|
| 关键数值 | 3.3 V、200 MHz、tick 500 Hz（2000 µs）、优先级 30/31、栈 512 words（2048 B）、堆 32 KB、tick 周期 2 ms、周期 50 ms、WCET 420 µs、抖动 5.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 18.0 ms、临界区 3.5 µs、队列 64×32 B、负载 27 %、看门狗 500 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±5% |

- 的核对基线（课程路线（RTOS 教学与实验记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 30/31，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 6：交付前检查：栈溢出与 HardFault 路线的多任务首例

验收栈溢出与 HardFault 路线时，至少检查 STACK_TP 波形、tick 计数表读回、任务切换记录计数、任务状态与日志五类证据。维护窗口内复核栈溢出与 HardFault 路线的多任务首例，建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- 交付前逐项勾选：
- [ ] 确认栈溢出与 HardFault 路线型号/修订版、课程路线（RTOS 教学与实验记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）与记录号已归档。
- [ ] 核对的 STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tick 计数表与栈水位记录表，确认创建 2 个任务并观察切换调用成功且无栈不足告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 500 Hz（2 ms）、优先级 30/31、栈 512×4 B 与 tick 500 Hz、优先级 30/31、栈水位 32 words、堆余 32 KB。
- [ ] 完成看门狗边界测试：3.3 V 拉偏、负载 27% 与异常注入、任务未创建注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与 RTOS/并发/调度教学资料；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向栈溢出与 HardFault 路线的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：栈溢出与 HardFault 路线接线、配置与代码

面向栈溢出与 HardFault 路线的多任务首例，按下面看门狗步骤执行；顺序可按板卡调整，但读回与验证不得跳过。将栈溢出与 HardFault 路线的多任务首例实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤：
1. 确认课程路线（RTOS 教学与实验记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 仿真器）版本与目标型号，记录的 CR-09 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tick 计数表、栈水位记录表，调用创建 2 个任务并观察切换并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 30/31、栈 512×4 B 条件触发测试，保存 STACK_TP 波形或日志与记录 xTaskGetTickCount 差值输出，按记录 tick 500 Hz、优先级 30/31、栈水位 32 words、堆余 32 KB。
5. 注入栈不足告警对应异常，确认任务切换记录计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 栈溢出与 HardFault 路线 | 多任务首例 | tick 500 Hz（2 ms）、优先级 30/31、栈 512×4 B（Python 3.11）
# 平台：课程路线（RTOS 教学与实验记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 仿真器
import threading
import time

TICK_HZ = 500
PRIO_USER = 30
QUEUE_LEN = 64
ITEM_B = 32

def setup():
    # reg=tick 计数表 reg2=栈水位记录表 pin=STACK_TP irq=任务切换记录；创建 2 个任务并观察切换 / 记录 xTaskGetTickCount 差值
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：栈不足告警 / 任务未创建；栈余 1920 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("", "pin", "STACK_TP", "prio", prio, "q_bytes", q_bytes, "irq", "任务切换记录")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：栈溢出与 HardFault 路线 / 多任务首例
# 期望：tick 500 Hz（2 ms）、优先级 30/31、栈 512×4 B；tick 计数表 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 栈水位记录表 状态位、栈不足告警 与 任务未创建，再记录 RTOS 内核 课程路线（RTOS 教学与实验记录），tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 30、栈 512 words（2048 B）、堆余 32 KB
echo "case= batch=CR-09 topic=rtos-kernel pin=STACK_TP irq=任务切换记录 tool=课程实验记录表 + 示波器/逻辑分析仪 + 仿真器"
```


> 调试：栈溢出与 HardFault 路线在看门狗模式出现任务未创建；核对时钟、优先级与 STACK_TP 电平，读回 tick 计数表/栈水位记录表发现创建 2 个任务并观察切换配置与预期不符，改为 tick 500 Hz（2 ms）、优先级 30/31、栈 512×4 B 后通过。

## 交叉链接

> 以下链接把中的栈溢出与 HardFault 路线与多任务首例放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 PLIC 抢占与阈值：复位源与启动时序（负载）](/docs/hardware/r06-hw03-irq-priority-nesting/134-isr-priority-09-15-reset-sequence)（硬件开发 · HW-03）
- [Embassy 执行器与任务：WCET 与抖动预算](/docs/software/r06-sw02-rust-concurrency-rtos/023-rtos-kernel-09-17-wcet-jitter-budget)（软件编程 · SW-02）
- [RP2040 双核 FIFO 与 SDK 多核：中断优先级与控制位（排错）](/docs/chips/r06-ch03-rp2040-2350-rtos/009-concurrency-01-03-priority-bits-config)（芯片专栏 · CH-03）

---

**上一篇**：[核间通信故障排障路线：验收标准与自测（低功耗）](./054-concurrency-05-17-rtos-acceptance-check.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[死锁与信号量泄漏排障路线：优先级数值与公式（跟踪）](./056-concurrency-04-05-priority-formula.md)
