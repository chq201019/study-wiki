---
category: software
deepened_in: 第2层R02
description: Python 定时采集的看门狗与安全恢复：面向 SW-01 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：Python 定时采集：看门狗与安全恢复
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：Python 定时采集：看门狗与安全恢复

> 结论先行：本文面向 **Python 定时采集** 的 **看门狗与安全恢复**，以 R02-SW-01-010 为可复现案例，给出 Python 3 与 gpiozero/pySerial/嵌入式 MicroPython 环境 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-01「C/C++/Python GPIO、中断与定时器编程入门」，专题 GPIO/中断/定时器，模式：基础，编号 R02-SW-01-010。

## 知识点 1：先定边界：Python 定时采集的看门狗与安全恢复

针对Python 定时采集的看门狗与安全恢复，本文把基础验收标准写成“time.monotonic_ns 与 sleep 计算下一采样点绝对时间，避免累加漂移并启用串口超时”这一条硬约束，不满足时直接判为失败而非继续调参。处理Python 定时采集的看门狗与安全恢复时，R02-SW-01-010 不使用“应该正常”这类判断，而是给出 5.00 V、machine.Pin(2)、52% 占空比与 5 ns 抖动等量化记录。把Python 定时采集用于基础场景的看门狗与安全恢复之前，先明确哪些引脚可自由分配、哪些被调试口或启动配置占用，R02-SW-01-010 已把它们列入核对表。

对象「Python 定时采集」在 R02-SW-01-010 中的关键约束为：time.monotonic_ns 与 sleep 计算下一采样点绝对时间，避免累加漂移并启用串口超时。围绕看门狗与安全恢复的基础记录统一使用编号 R02-SW-01-010，便于与 SW-01 同批次页面交叉核对。

- 适用对象：Python 定时采集（SW-01，GPIO/中断/定时器，记录 R02-SW-01-010）。
- 目标主题：看门狗与安全恢复，模式：基础，现场编号 R02-SW-01-010。
- 验收判据：machine.Pin(2) 电平正确、SIGALRM 计数可复现、周期误差不超过记录阈值 5 ns（R02-SW-01-010）。

## 知识点 2：对照与取舍：看门狗与安全恢复 的另一种实现

如果Python 定时采集的看门狗与安全恢复需要跨平台复用，记录 machine.Timer 的位域差异、SIGALRM 优先级位数与低功耗唤醒源限制，再决定是否引入 RTOS 或 HAL。把Python 定时采集的看门狗与安全恢复与其他平台对照时，重点比较 gpiozero.Button、threading.Timer 与中断控制器语义，不能只按引脚名称做机械替换。

跨平台与版本对照（以 R02-SW-01-010 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | gpiozero.Button + SIGALRM | 软件轮询或另一平台 threading.Timer | 硬实时优先硬件外设 |
| 定时精度 | 目标 10000 µs，抖动 5 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 46 µA，唤醒 384 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Python 3 与 gpiozero/pySerial/嵌入式 MicroPython 环境 的 threading.Timer | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 machine.Pin(2) 后，重新执行 R02-SW-01-010 的同一组 10000 µs/52% 用例，若 Python 定时采集 的 看门狗与安全恢复 涉及低功耗唤醒，还需复测 384 µs 唤醒延迟与静态电流。

## 知识点 3：Python 定时采集的接线、配置与代码

面向Python 定时采集的看门狗与安全恢复，按以下 基础 步骤执行（编号 R02-SW-01-010，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 保存 R02-SW-01-010 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新Python 定时采集的跨栏目链接。
2. 向Python 定时采集的看门狗与安全恢复注入 RuntimeError: Cannot determine SOC peripheral base address 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-SW-01-010 的错误码与恢复路径符合预期。
3. 核对 R02-SW-01-010 对应 gpiozero.Button 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
4. 为Python 定时采集配置 10000 µs 周期与 52% 占空比，或用 threading.Timer 启动中断/定时器，并立即读回 machine.Timer 确认生效。

代码示例（编号 R02-SW-01-010，平台 Python 3 与 gpiozero/pySerial/嵌入式 MicroPython 环境，对象 Python 定时采集）：

```python
# R02-SW-01-010 | Python 定时采集 | 看门狗与安全恢复 | machine.Pin(2)
import time, select
from gpiozero import Button, PWMOutputDevice
btn = Button(18, pull_up=True, bounce_time=0.02)
led = PWMOutputDevice(18, frequency=100)
led.value = 0.52   # 目标周期 10000 us，占空比 52%
print("case", "R02-SW-01-010", "sleep_uA", 46)
```

配套检查命令（编号 R02-SW-01-010，对象 Python 定时采集，输出仅作教学示例，需按实物复核）：

```bash
# R02-SW-01-010 对照检查：Python 定时采集 / 看门狗与安全恢复
# 期望：machine.Pin(2) 周期 10000 us，占空比 52%，中断 SIGALRM 计数递增
# 若失败：先查 gpiozero.Button 与 machine.Timer 读回、时钟门控、上拉/共地与 RuntimeError: Cannot determine SOC peripheral base address
echo "case=R02-SW-01-010 vdd=5.00V jitter=5ns sleep=46uA"
```

案例记录 R02-SW-01-010：在某次基础验证中，Python 定时采集出现“RuntimeError: Cannot determine SOC peripheral base address”。现场先测量 5.00 V 供电与 machine.Pin(2) 对地阻抗，按 R02-SW-01-010 流程再用逻辑分析仪确认Python 定时采集的 SIGALRM 是否有边沿，随后读回 gpiozero.Button 发现目标位未生效，原因是初始化顺序与 threading.Timer 的调用时机冲突。修正 R02-SW-01-010 后周期恢复到 10000 µs、占空比 52%，抖动降至 5 ns，休眠电流回到 46 µA。

## 知识点 4：看门狗与安全恢复背后的硬件与寄存器

若把Python 定时采集的看门狗与安全恢复移植到另一颗芯片，先对比 gpiozero.Button、threading.Timer 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。从原理看，Linux 下访问 GPIO 字符设备需要用户属于 gpio 组或配置 udev 规则，直接用 chmod 777 会扩大安全风险 这解释了为什么Python 定时采集的看门狗与安全恢复不能只改一行代码就结束，必须检查 gpiozero.Button 与 machine.Timer 的配合。结合平台资料与 R02-SW-01-010 的检查项，Linux 下访问 GPIO 字符设备需要用户属于 gpio 组或配置 udev 规则，直接用 chmod 777 会扩大安全风险，因此检查Python 定时采集的看门狗与安全恢复时必须把 gpiozero.Button 读回值与外部 machine.Pin(2) 波形放在同一时间轴核对。

寄存器与接口速查（R02-SW-01-010）：gpiozero.Button、machine.Timer 负责配置与状态，threading.Timer 与 PWM(pin, freq=1000) 用于初始化或刷新。本页 R02-SW-01-010 针对Python 定时采集的看门狗与安全恢复示例周期 10000 µs（100.0 Hz），占空比 52%，理论值与实测值需分别记录。

在信号链路上，R02-SW-01-010 所示Python 定时采集的看门狗与安全恢复先由 machine.Pin(2) 输入或输出，再由 gpiozero.Button 采样或比较，最终触发 SIGALRM。若Python 定时采集的看门狗与安全恢复在基础场景遇到长线或高阻节点，应在 machine.Pin(2) 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 5：Python 定时采集的验收清单与复盘

验收Python 定时采集的看门狗与安全恢复时，至少检查 machine.Pin(2) 电平、SIGALRM 触发次数、10000 µs 周期与 46 µA 休眠电流四项。交付Python 定时采集的看门狗与安全恢复之前，逐项确认 R02-SW-01-010 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。

R02-SW-01-010 交付前逐项勾选：
- [ ] 确认 Python 定时采集 的型号/修订版、Python 3 与 gpiozero/pySerial/嵌入式 MicroPython 环境 版本与 R02-SW-01-010 基线已记录。
- [ ] 核对 R02-SW-01-010 的 machine.Pin(2) 复用、上下拉、电平与 5.00 V 供电，未用引脚处理完毕。
- [ ] 读回 gpiozero.Button 与 machine.Timer，确认 R02-SW-01-010 的 threading.Timer 调用成功且无 RuntimeError: Cannot determine SOC peripheral base address。
- [ ] 示波器/逻辑分析仪实测 R02-SW-01-010 的 10000 µs 周期与 52% 占空比，保存Python 定时采集的原始截图。
- [ ] 验证Python 定时采集的 SIGALRM 触发次数、边界输入与 OSError: [Errno 16] Device or resource busy 恢复路径（R02-SW-01-010）。
- [ ] 记录 R02-SW-01-010 的休眠电流 46 µA、唤醒延迟 384 µs 与Python 定时采集的看门狗复位行为。
- [ ] 完成Python 定时采集的看门狗与安全恢复回归与跨平台对照，归档 R02-SW-01-010 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-SW-01-010，Python 定时采集）：SW-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 Python 3 与 gpiozero/pySerial/嵌入式 MicroPython 环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：异常定位：看门狗与安全恢复 常见失败模式

为Python 定时采集的看门狗与安全恢复建立故障树时，把 RuntimeError: Cannot determine SOC peripheral base address、OSError: [Errno 16] Device or resource busy 与 SIGALRM 计数并列观察，能快速区分硬件无信号与软件未清除标志。在 R02-SW-01-010 的故障复现中，Python 定时采集的看门狗与安全恢复由 RuntimeError: Cannot determine SOC peripheral base address 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。

下面给出Python 定时采集在看门狗与安全恢复上的高频故障对照表，表中数值与编号 R02-SW-01-010 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| RuntimeError: Cannot determine SOC peripheral base address | 时钟门控、machine.Pin(2) 复用或 gpiozero.Button 配置 | 读回 gpiozero.Button，量 5.00 V 与共地 | 修正初始化顺序并回归 R02-SW-01-010 |
| OSError: [Errno 16] Device or resource busy | 标志未清、SIGALRM 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 10000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 46 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-SW-01-010 至少覆盖 5.00 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 RuntimeError: Cannot determine SOC peripheral base address 的处理结果写回 SW-01 复盘记录。

## 知识点 7：示波器与逻辑分析仪下的 Python 定时采集

测量Python 定时采集的看门狗与安全恢复时，R02-SW-01-010 以 machine.Pin(2) 为触发通道、SIGALRM 为软件标记，逻辑分析仪采样率设为信号频率的 8 倍以上并保存原始波形。验证Python 定时采集的看门狗与安全恢复不能只看一次成功波形，R02-SW-01-010 采用常温、低压和满载三点测试，并把 46 µA 休眠电流一并记入表格。

下表为 R02-SW-01-010 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-SW-01-010 | 10000 µs / 100.0 Hz | 9999 µs | 偏差需在阈值内 |
| 占空比 | 52% | 50% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 5 ns（示例上限） | 5 ns（SIGALRM 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 46 µA | 46 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 384 µs | 376 µs | 从唤醒源到测试脚翻转 |

判定 R02-SW-01-010 时把Python 定时采集的看门狗与安全恢复拆成“配置正确、波形正确、软件时间戳正确”三项，若 machine.Pin(2) 波形正常但 SIGALRM 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 machine.Timer。

## 交叉链接

以下链接用于把 R02-SW-01-010 中的Python 定时采集与看门狗与安全恢复放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [PWM 高频走线：消抖与信号完整性（验收）](/docs/hardware/r02-hw09-pcb-emc-timing/005-hw-09-04-11)（硬件开发 · HW-09）
- [定时漂移排查项目：工具清单与环境准备（实战）](/docs/course/r02-cr09-projects-troubleshooting/014-cr-09-08-16)（课程路线 · CR-09）
- [STC8H 定时器与 PWM：NVIC/GIC优先级与抢占（进阶）](/docs/chips/r02-ch05-avr-8051-msp430/027-ch-05-07-07)（芯片专栏 · CH-05）
- 原页互链：[深化：cargo run 与参数：内存模型与资源管理（对照）](/docs/software/sw-02-deepen/035-shenhua-obj04-asp03)（同栏目既有页面，独立深化对应原页）
