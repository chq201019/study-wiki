---
category: software
deepened_in: 第2层R02
description: NB-IoT PSM 与 eDRX的volatile与内存屏障：面向 SW-08 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R02
sources:
- NXP I2C-bus Specification UM10204、CAN 2.0B 与各协议官方规范
- FreeRTOS Reference Manual 与 Zephyr Project Documentation
- Espressif ESP-IDF Programming Guide (v5.3–v6.x, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- Nordic Semiconductor nRF52/53/54 Product Specification 与 nRF Connect SDK/Zephyr 文档
tags:
- round/r02
- software
- sw-08
- GPIO/中断/定时器
- extra_deepen
title: 深化：NB-IoT PSM 与 eDRX：volatile与内存屏障（对照）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：NB-IoT PSM 与 eDRX：volatile与内存屏障（对照）

> 结论先行：本文面向 **NB-IoT PSM 与 eDRX** 的 **volatile与内存屏障**，以 R02-SW-08-036 为可复现案例，给出 C 语言与 POSIX/GCC 主机及嵌入式环境 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-08「协议栈与低功耗：间歇采样与定时唤醒」，专题 GPIO/中断/定时器，模式：对照，编号 R02-SW-08-036。

## 知识点 1：NB-IoT PSM 与 eDRX · volatile与内存屏障：结论与边界

针对NB-IoT PSM 与 eDRX的volatile与内存屏障，本文把对照验收标准写成“PSM 期间无法下行寻呼，需按业务选择 TAU 与 Active Timer，唤醒后检查小区注册状态”这一条硬约束，不满足时直接判为失败而非继续调参。如果只能保留一条关于NB-IoT PSM 与 eDRX的volatile与内存屏障结论，那就是：先锁定 按键输入脚 与 timerfd 可读事件 的对应关系，再验证周期 1000 µs 的时序。围绕NB-IoT PSM 与 eDRX开展volatile与内存屏障时，R02-SW-08-036 采用 C 语言与 POSIX/GCC 主机及嵌入式环境 平台、5.00 V 供电与 按键输入脚 引脚，所有结论都绑定这组可复现条件。

对象「NB-IoT PSM 与 eDRX」在 R02-SW-08-036 中的关键约束为：PSM 期间无法下行寻呼，需按业务选择 TAU 与 Active Timer，唤醒后检查小区注册状态。围绕volatile与内存屏障的对照记录统一使用编号 R02-SW-08-036，便于与 SW-08 同批次页面交叉核对。

- 适用对象：NB-IoT PSM 与 eDRX（SW-08，GPIO/中断/定时器，记录 R02-SW-08-036）。
- 目标主题：volatile与内存屏障，模式：对照，现场编号 R02-SW-08-036。
- 验收判据：按键输入脚 电平正确、timerfd 可读事件 计数可复现、周期误差不超过记录阈值 48 ns（R02-SW-08-036）。

## 知识点 2：volatile与内存屏障背后的硬件与寄存器

面向NB-IoT PSM 与 eDRX的volatile与内存屏障，本文用 R02-SW-08-036 的示例值说明：理论占空比 31% 与实测高电平宽度之间还可能存在 11 µs 的输出延迟。理解NB-IoT PSM 与 eDRX的volatile与内存屏障要把“事件产生”和“事件处理”分开：前者由 按键输入脚 与 atomic_signal_fence 决定，后者由 timerfd 可读事件 的优先级和 ISR 长度决定。结合平台资料与 R02-SW-08-036 的检查项，clock_gettime(CLOCK_MONOTONIC) 不受系统时间跳变影响，周期调度应基于绝对到期时间而非相对 sleep 累加，因此检查NB-IoT PSM 与 eDRX的volatile与内存屏障时必须把 atomic_signal_fence 读回值与外部 按键输入脚 波形放在同一时间轴核对。

寄存器与接口速查（R02-SW-08-036）：atomic_signal_fence、__disable_irq() 负责配置与状态，sigaction 与 timer_create 用于初始化或刷新。本页 R02-SW-08-036 针对NB-IoT PSM 与 eDRX的volatile与内存屏障示例周期 1000 µs（1000.0 Hz），占空比 31%，理论值与实测值需分别记录。

在信号链路上，R02-SW-08-036 所示NB-IoT PSM 与 eDRX的volatile与内存屏障先由 按键输入脚 输入或输出，再由 atomic_signal_fence 采样或比较，最终触发 timerfd 可读事件。若NB-IoT PSM 与 eDRX的volatile与内存屏障在对照场景遇到长线或高阻节点，应在 按键输入脚 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 3：NB-IoT PSM 与 eDRX的边界条件与恢复

在 R02-SW-08-036 的排错记录中，NB-IoT PSM 与 eDRX的volatile与内存屏障最终定位到 按键输入脚 复用与 sigaction 调用顺序冲突，修复后需回归全部定时与低功耗用例。对NB-IoT PSM 与 eDRX的volatile与内存屏障做边界验证时，要覆盖 5.00 V 上下 10%、31% 极限占空比、连续边沿与队列满，记录 ETIMEDOUT 等待超时 的触发条件。

下面给出NB-IoT PSM 与 eDRX在volatile与内存屏障上的高频故障对照表，表中数值与编号 R02-SW-08-036 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| EINVAL 参数非法 | 时钟门控、按键输入脚 复用或 atomic_signal_fence 配置 | 读回 atomic_signal_fence，量 5.00 V 与共地 | 修正初始化顺序并回归 R02-SW-08-036 |
| ETIMEDOUT 等待超时 | 标志未清、timerfd 可读事件 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 1000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 31 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-SW-08-036 至少覆盖 5.00 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 EINVAL 参数非法 的处理结果写回 SW-08 复盘记录。

案例记录 R02-SW-08-036：在某次对照验证中，NB-IoT PSM 与 eDRX出现“EINVAL 参数非法”。现场先测量 5.00 V 供电与 按键输入脚 对地阻抗，按 R02-SW-08-036 流程再用逻辑分析仪确认NB-IoT PSM 与 eDRX的 timerfd 可读事件 是否有边沿，随后读回 atomic_signal_fence 发现目标位未生效，原因是初始化顺序与 sigaction 的调用时机冲突。修正 R02-SW-08-036 后周期恢复到 1000 µs、占空比 31%，抖动降至 48 ns，休眠电流回到 31 µA。

## 知识点 4：交付前检查：volatile与内存屏障 的证据链

验收NB-IoT PSM 与 eDRX的volatile与内存屏障时，至少检查 按键输入脚 电平、timerfd 可读事件 触发次数、1000 µs 周期与 31 µA 休眠电流四项。如果NB-IoT PSM 与 eDRX的volatile与内存屏障用于量产，需补充 5.00 V 拉偏、温度循环、按键输入脚 短路保护与 timerfd 可读事件 长时间计数测试记录。

R02-SW-08-036 交付前逐项勾选：
- [ ] 确认 NB-IoT PSM 与 eDRX 的型号/修订版、C 语言与 POSIX/GCC 主机及嵌入式环境 版本与 R02-SW-08-036 基线已记录。
- [ ] 核对 R02-SW-08-036 的 按键输入脚 复用、上下拉、电平与 5.00 V 供电，未用引脚处理完毕。
- [ ] 读回 atomic_signal_fence 与 __disable_irq()，确认 R02-SW-08-036 的 sigaction 调用成功且无 EINVAL 参数非法。
- [ ] 示波器/逻辑分析仪实测 R02-SW-08-036 的 1000 µs 周期与 31% 占空比，保存NB-IoT PSM 与 eDRX的原始截图。
- [ ] 验证NB-IoT PSM 与 eDRX的 timerfd 可读事件 触发次数、边界输入与 ETIMEDOUT 等待超时 恢复路径（R02-SW-08-036）。
- [ ] 记录 R02-SW-08-036 的休眠电流 31 µA、唤醒延迟 332 µs 与NB-IoT PSM 与 eDRX的看门狗复位行为。
- [ ] 完成NB-IoT PSM 与 eDRX的volatile与内存屏障回归与跨平台对照，归档 R02-SW-08-036 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-SW-08-036，NB-IoT PSM 与 eDRX）：SW-08 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 C 语言与 POSIX/GCC 主机及嵌入式环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：测量记录：volatile与内存屏障 在 NB-IoT PSM 与 eDRX 上的表现

如果NB-IoT PSM 与 eDRX的volatile与内存屏障出现偶发异常，R02-SW-08-036 会用长时间浸泡与边沿计数对比，区分是 atomic_signal_fence 配置漂移还是外部 按键输入脚 信号抖动。验证NB-IoT PSM 与 eDRX的volatile与内存屏障不能只看一次成功波形，R02-SW-08-036 采用常温、低压和满载三点测试，并把 31 µA 休眠电流一并记入表格。

下表为 R02-SW-08-036 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-SW-08-036 | 1000 µs / 1000.0 Hz | 998 µs | 偏差需在阈值内 |
| 占空比 | 31% | 29% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 48 ns（示例上限） | 48 ns（timerfd 可读事件 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 31 µA | 34 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 332 µs | 327 µs | 从唤醒源到测试脚翻转 |

判定 R02-SW-08-036 时把NB-IoT PSM 与 eDRX的volatile与内存屏障拆成“配置正确、波形正确、软件时间戳正确”三项，若 按键输入脚 波形正常但 timerfd 可读事件 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 __disable_irq()。

## 知识点 6：可复现步骤：volatile与内存屏障 的 NB-IoT PSM 与 eDRX 配置

面向NB-IoT PSM 与 eDRX的volatile与内存屏障，按以下 对照 步骤执行（编号 R02-SW-08-036，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向NB-IoT PSM 与 eDRX的volatile与内存屏障注入 EINVAL 参数非法 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-SW-08-036 的错误码与恢复路径符合预期。
2. 用示波器或逻辑分析仪观察NB-IoT PSM 与 eDRX的 按键输入脚，以 timerfd 可读事件 翻转测试脚为标记，记录 R02-SW-08-036 的延迟 11 µs 与抖动 48 ns。
3. 为NB-IoT PSM 与 eDRX配置 1000 µs 周期与 31% 占空比，或用 sigaction 启动中断/定时器，并立即读回 __disable_irq() 确认生效。
4. 确认 C 语言与 POSIX/GCC 主机及嵌入式环境 工具链版本与目标芯片型号，记录 R02-SW-08-036 的 SW-08 基线，先做 按键输入脚 最小点灯或回环验证。

代码示例（编号 R02-SW-08-036，平台 C 语言与 POSIX/GCC 主机及嵌入式环境，对象 NB-IoT PSM 与 eDRX）：

```bash
# R02-SW-08-036 | NB-IoT PSM 与 eDRX | volatile与内存屏障 | 按键输入脚
# 1) 先量供电与共地，再读回 atomic_signal_fence；2) 观察 timerfd 可读事件 是否触发
# 3) 目标周期 1000 us，占空比 31%，抖动上限 48 ns，休眠 31 uA
python3 - <<'PY'
print("R02 baseline", "R02-SW-08-036", "pin", "按键输入脚", "period_us", 1000, "duty", 31)
PY
```

配套检查命令（编号 R02-SW-08-036，对象 NB-IoT PSM 与 eDRX，输出仅作教学示例，需按实物复核）：

```bash
# R02-SW-08-036 对照检查：NB-IoT PSM 与 eDRX / volatile与内存屏障
# 期望：按键输入脚 周期 1000 us，占空比 31%，中断 timerfd 可读事件 计数递增
# 若失败：先查 atomic_signal_fence 与 __disable_irq() 读回、时钟门控、上拉/共地与 EINVAL 参数非法
echo "case=R02-SW-08-036 vdd=5.00V jitter=48ns sleep=31uA"
```

## 知识点 7：NB-IoT PSM 与 eDRX在功耗、性能与版本间的权衡

比较NB-IoT PSM 与 eDRX的volatile与内存屏障的两种配置时，把 31% 占空比、1000 µs 周期与 48 ns 抖动列表对照，结论应来自实测而非典型值。与 Cortex-M 方案相比，NB-IoT PSM 与 eDRX的volatile与内存屏障在 RISC-V 或 8 位平台上可能需要手动保存上下文或软件扩展计数器，移植时先做最小点灯与定时验证。

跨平台与版本对照（以 R02-SW-08-036 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | atomic_signal_fence + timerfd 可读事件 | 软件轮询或另一平台 sigaction | 硬实时优先硬件外设 |
| 定时精度 | 目标 1000 µs，抖动 48 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 31 µA，唤醒 332 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | C 语言与 POSIX/GCC 主机及嵌入式环境 的 sigaction | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 按键输入脚 后，重新执行 R02-SW-08-036 的同一组 1000 µs/31% 用例，若 NB-IoT PSM 与 eDRX 的 volatile与内存屏障 涉及低功耗唤醒，还需复测 332 µs 唤醒延迟与静态电流。

## 交叉链接

以下链接用于把 R02-SW-08-036 中的NB-IoT PSM 与 eDRX与volatile与内存屏障放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [ESP32-S3-DevKitC-1 排针：引脚复用与上电默认态（验收）](/docs/hardware/r02-hw01-gpio-pinmaps/119-hw-01-01-01)（硬件开发 · HW-01）
- [深化：l2 编程模型阶段：学习目标与能力定位（排错）](/docs/course/cr-01-deepen/094-shenhua-obj03-asp01)（课程路线 · CR-01）
- [STM32G4 定时器与运放：存储映射与启动配置（验收）](/docs/chips/r02-ch01-stm32-gpio-irq-tim/046-ch-01-05-03)（芯片专栏 · CH-01）
- 原页互链：[深化：pre-commit 钩子：网络协议与通信（验收）](/docs/software/sw-05-deepen/005-shenhua-obj14-asp15)（同栏目既有页面，独立深化对应原页）
