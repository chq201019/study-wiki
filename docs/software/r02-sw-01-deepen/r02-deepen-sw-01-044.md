---
category: software
deepened_in: 第2层R02
description: Python 串口波形绘制的单元测试与时间mock：面向 SW-01 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R02
sources:
- ISO/IEC 9899 C Standard、GCC Manual 与 cppreference.com
- ISO/IEC 14882 C++ Standard 与 cppreference.com
- Python 3 Official Documentation 与 libgpiod/gpiozero 官方文档
- STMicroelectronics STM32 Reference Manual (RM0008/RM0351/RM0433 等，按具体型号) 与 HAL/LL 驱动文档
tags:
- round/r02
- software
- sw-01
- GPIO/中断/定时器
- extra_deepen
title: 深化：Python 串口波形绘制：单元测试与时间mock（清单）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：Python 串口波形绘制：单元测试与时间mock（清单）

> 结论先行：本文面向 **Python 串口波形绘制** 的 **单元测试与时间mock**，以 R02-SW-01-044 为可复现案例，给出 Python 3 与 gpiozero/pySerial/嵌入式 MicroPython 环境 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-01「C/C++/Python GPIO、中断与定时器编程入门」，专题 GPIO/中断/定时器，模式：清单，编号 R02-SW-01-044。

## 知识点 1：先定边界：Python 串口波形绘制的单元测试与时间mock

R02-SW-01-044 关注的不是孤立现象，而是Python 串口波形绘制在单元测试与时间mock上从配置、触发到恢复的闭环，尤其要记录异常注入后的表现。在 R02-SW-01-044 的台架记录里，Python 串口波形绘制的单元测试与时间mock被拆成输入条件、输出响应与失败阈值三段，清单阶段先确认边界再谈优化。Python 串口波形绘制的单元测试与时间mock常被误认为单纯软件问题，R02-SW-01-044 却要求同步测量 machine.Pin(2) 电平、Button.when_pressed 响应与 12 µA 休眠电流。

对象「Python 串口波形绘制」在 R02-SW-01-044 中的关键约束为：pySerial 读行并解析 CSV，用 matplotlib FuncAnimation 或固定长度环形缓冲绘制实时曲线。围绕单元测试与时间mock的清单记录统一使用编号 R02-SW-01-044，便于与 SW-01 同批次页面交叉核对。

- 适用对象：Python 串口波形绘制（SW-01，GPIO/中断/定时器，记录 R02-SW-01-044）。
- 目标主题：单元测试与时间mock，模式：清单，现场编号 R02-SW-01-044。
- 验收判据：machine.Pin(2) 电平正确、Button.when_pressed 计数可复现、周期误差不超过记录阈值 6 ns（R02-SW-01-044）。

## 知识点 2：从寄存器到代码：Python 串口波形绘制

面向Python 串口波形绘制的单元测试与时间mock，按以下 清单 步骤执行（编号 R02-SW-01-044，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 Python 3 与 gpiozero/pySerial/嵌入式 MicroPython 环境 工具链版本与目标芯片型号，记录 R02-SW-01-044 的 SW-01 基线，先做 machine.Pin(2) 最小点灯或回环验证。
2. 核对 R02-SW-01-044 对应 time.monotonic_ns 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
3. 保存 R02-SW-01-044 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新Python 串口波形绘制的跨栏目链接。
4. 用示波器或逻辑分析仪观察Python 串口波形绘制的 machine.Pin(2)，以 Button.when_pressed 翻转测试脚为标记，记录 R02-SW-01-044 的延迟 16 µs 与抖动 6 ns。

代码示例（编号 R02-SW-01-044，平台 Python 3 与 gpiozero/pySerial/嵌入式 MicroPython 环境，对象 Python 串口波形绘制）：

```python
# R02-SW-01-044 | Python 串口波形绘制 | 单元测试与时间mock | machine.Pin(2)
import time, select
from gpiozero import Button, PWMOutputDevice
btn = Button(18, pull_up=True, bounce_time=0.02)
led = PWMOutputDevice(18, frequency=10000)
led.value = 0.29   # 目标周期 100 us，占空比 29%
print("case", "R02-SW-01-044", "sleep_uA", 12)
```

配套检查命令（编号 R02-SW-01-044，对象 Python 串口波形绘制，输出仅作教学示例，需按实物复核）：

```bash
# R02-SW-01-044 对照检查：Python 串口波形绘制 / 单元测试与时间mock
# 期望：machine.Pin(2) 周期 100 us，占空比 29%，中断 Button.when_pressed 计数递增
# 若失败：先查 time.monotonic_ns 与 machine.Pin 读回、时钟门控、上拉/共地与 回调耗时过长导致事件丢失
echo "case=R02-SW-01-044 vdd=1.80V jitter=6ns sleep=12uA"
```

## 知识点 3：Python 串口波形绘制的故障树与错误码

如果Python 串口波形绘制的单元测试与时间mock测量值漂移，先排除探头地线与 1.80 V 纹波，再检查 machine.Pin 的时钟源与分频配置是否被其他代码改写。处理Python 串口波形绘制的单元测试与时间mock故障时，最常见线索是 回调耗时过长导致事件丢失，先核对 machine.Pin(2) 电平与 time.monotonic_ns 读回值，再判断是否进入 Button.when_pressed。

下面给出Python 串口波形绘制在单元测试与时间mock上的高频故障对照表，表中数值与编号 R02-SW-01-044 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 回调耗时过长导致事件丢失 | 时钟门控、machine.Pin(2) 复用或 time.monotonic_ns 配置 | 读回 time.monotonic_ns，量 1.80 V 与共地 | 修正初始化顺序并回归 R02-SW-01-044 |
| OSError: [Errno 16] Device or resource busy | 标志未清、Button.when_pressed 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 100 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 12 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-SW-01-044 至少覆盖 1.80 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 回调耗时过长导致事件丢失 的处理结果写回 SW-01 复盘记录。

案例记录 R02-SW-01-044：在某次清单验证中，Python 串口波形绘制出现“回调耗时过长导致事件丢失”。现场先测量 1.80 V 供电与 machine.Pin(2) 对地阻抗，按 R02-SW-01-044 流程再用逻辑分析仪确认Python 串口波形绘制的 Button.when_pressed 是否有边沿，随后读回 time.monotonic_ns 发现目标位未生效，原因是初始化顺序与 Button(pin, pull_up=True) 的调用时机冲突。修正 R02-SW-01-044 后周期恢复到 100 µs、占空比 29%，抖动降至 6 ns，休眠电流回到 12 µA。

## 知识点 4：Python 串口波形绘制的跨平台对照与版本差异

比较Python 串口波形绘制的单元测试与时间mock的两种配置时，把 29% 占空比、100 µs 周期与 6 ns 抖动列表对照，结论应来自实测而非典型值。如果Python 串口波形绘制的单元测试与时间mock需要跨平台复用，记录 machine.Pin 的位域差异、Button.when_pressed 优先级位数与低功耗唤醒源限制，再决定是否引入 RTOS 或 HAL。

跨平台与版本对照（以 R02-SW-01-044 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | time.monotonic_ns + Button.when_pressed | 软件轮询或另一平台 Button(pin, pull_up=True) | 硬实时优先硬件外设 |
| 定时精度 | 目标 100 µs，抖动 6 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 12 µA，唤醒 125 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Python 3 与 gpiozero/pySerial/嵌入式 MicroPython 环境 的 Button(pin, pull_up=True) | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 machine.Pin(2) 后，重新执行 R02-SW-01-044 的同一组 100 µs/29% 用例，若 Python 串口波形绘制 的 单元测试与时间mock 涉及低功耗唤醒，还需复测 125 µs 唤醒延迟与静态电流。

## 知识点 5：Python 串口波形绘制的验收清单与复盘

最后复核Python 串口波形绘制的单元测试与时间mock的跨栏目链接与资料来源，确认 SW-01 主题下的寄存器名称、数值和版本说明没有过期。在 R02-SW-01-044 的最终验收中，Python 串口波形绘制的单元测试与时间mock必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。

R02-SW-01-044 交付前逐项勾选：
- [ ] 确认 Python 串口波形绘制 的型号/修订版、Python 3 与 gpiozero/pySerial/嵌入式 MicroPython 环境 版本与 R02-SW-01-044 基线已记录。
- [ ] 核对 R02-SW-01-044 的 machine.Pin(2) 复用、上下拉、电平与 1.80 V 供电，未用引脚处理完毕。
- [ ] 读回 time.monotonic_ns 与 machine.Pin，确认 R02-SW-01-044 的 Button(pin, pull_up=True) 调用成功且无 回调耗时过长导致事件丢失。
- [ ] 示波器/逻辑分析仪实测 R02-SW-01-044 的 100 µs 周期与 29% 占空比，保存Python 串口波形绘制的原始截图。
- [ ] 验证Python 串口波形绘制的 Button.when_pressed 触发次数、边界输入与 OSError: [Errno 16] Device or resource busy 恢复路径（R02-SW-01-044）。
- [ ] 记录 R02-SW-01-044 的休眠电流 12 µA、唤醒延迟 125 µs 与Python 串口波形绘制的看门狗复位行为。
- [ ] 完成Python 串口波形绘制的单元测试与时间mock回归与跨平台对照，归档 R02-SW-01-044 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-SW-01-044，Python 串口波形绘制）：SW-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 Python 3 与 gpiozero/pySerial/嵌入式 MicroPython 环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：示波器与逻辑分析仪下的 Python 串口波形绘制

验收Python 串口波形绘制的单元测试与时间mock时，将理论值 10000.0 Hz、实测周期与 29% 占空比并列写入记录，任何一项偏离都需给出根因。为了验证Python 串口波形绘制的单元测试与时间mock，台架同时接入示波器与串口时间戳：理论周期 100 µs，实测需记录均值、最大值与 6 ns 级抖动。

下表为 R02-SW-01-044 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-SW-01-044 | 100 µs / 10000.0 Hz | 99 µs | 偏差需在阈值内 |
| 占空比 | 29% | 27% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 6 ns（示例上限） | 6 ns（Button.when_pressed 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 12 µA | 12 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 125 µs | 123 µs | 从唤醒源到测试脚翻转 |

判定 R02-SW-01-044 时把Python 串口波形绘制的单元测试与时间mock拆成“配置正确、波形正确、软件时间戳正确”三项，若 machine.Pin(2) 波形正常但 Button.when_pressed 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 machine.Pin。

## 知识点 7：单元测试与时间mock背后的硬件与寄存器

pySerial 读取应设置 timeout 并按行分帧处理半包，select 可避免阻塞读取导致定时任务延迟 因而在调试Python 串口波形绘制的单元测试与时间mock时，Button.when_pressed 的标志清除顺序和临界区长度比单次测量值更值得记录。对于Python 串口波形绘制的单元测试与时间mock，硬件上要关注 machine.Pin(2) 的负载与回路，软件上则要核对 time.monotonic_ns() 的返回值，并处理 OSError: [Errno 16] Device or resource busy 这类边界。结合平台资料与 R02-SW-01-044 的检查项，pySerial 读取应设置 timeout 并按行分帧处理半包，select 可避免阻塞读取导致定时任务延迟，因此检查Python 串口波形绘制的单元测试与时间mock时必须把 time.monotonic_ns 读回值与外部 machine.Pin(2) 波形放在同一时间轴核对。

寄存器与接口速查（R02-SW-01-044）：time.monotonic_ns、machine.Pin 负责配置与状态，Button(pin, pull_up=True) 与 time.monotonic_ns() 用于初始化或刷新。本页 R02-SW-01-044 针对Python 串口波形绘制的单元测试与时间mock示例周期 100 µs（10000.0 Hz），占空比 29%，理论值与实测值需分别记录。

在信号链路上，R02-SW-01-044 所示Python 串口波形绘制的单元测试与时间mock先由 machine.Pin(2) 输入或输出，再由 time.monotonic_ns 采样或比较，最终触发 Button.when_pressed。若Python 串口波形绘制的单元测试与时间mock在清单场景遇到长线或高阻节点，应在 machine.Pin(2) 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 交叉链接

以下链接用于把 R02-SW-01-044 中的Python 串口波形绘制与单元测试与时间mock放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [BLE 连接间隔：上拉下拉与开漏电平（复盘）](/docs/hardware/r02-hw07-rf-timing-events/076-hw-07-02-02)（硬件开发 · HW-07）
- [低功耗唤醒失败项目：错误排查与调试训练（验收）](/docs/course/r02-cr09-projects-troubleshooting/057-cr-09-07-08)（课程路线 · CR-09）
- [深化：ATmega328P 看门狗与休眠：内核与中断控制器结构](/docs/chips/r02-ch-05-deepen/r02-deepen-ch-05-003)（芯片专栏 · CH-05）
- 原页互链：[02 constexpr：编译期计算](/docs/software/cpp/advanced-02)（同栏目既有页面，独立深化对应原页）
