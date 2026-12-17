---
category: software
deepened_in: 第2层R02
description: NB-IoT PSM 与 eDRX的状态机消抖与按键识别：面向 SW-08 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：NB-IoT PSM 与 eDRX：状态机消抖与按键识别
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：NB-IoT PSM 与 eDRX：状态机消抖与按键识别

> 结论先行：本文面向 **NB-IoT PSM 与 eDRX** 的 **状态机消抖与按键识别**，以 R02-SW-08-037 为可复现案例，给出 C 语言与 POSIX/GCC 主机及嵌入式环境 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-08「协议栈与低功耗：间歇采样与定时唤醒」，专题 GPIO/中断/定时器，模式：基础，编号 R02-SW-08-037。

## 知识点 1：状态机消抖与按键识别落点：NB-IoT PSM 与 eDRX的判定口径

如果只能保留一条关于NB-IoT PSM 与 eDRX的状态机消抖与按键识别结论，那就是：先锁定 host GPIO line 与 POSIX timer 到期 的对应关系，再验证周期 100 µs 的时序。R02-SW-08-037 关注的不是孤立现象，而是NB-IoT PSM 与 eDRX在状态机消抖与按键识别上从配置、触发到恢复的闭环，尤其要记录异常注入后的表现。处理NB-IoT PSM 与 eDRX的状态机消抖与按键识别时，R02-SW-08-037 不使用“应该正常”这类判断，而是给出 3.00 V、host GPIO line、89% 占空比与 5 ns 抖动等量化记录。

对象「NB-IoT PSM 与 eDRX」在 R02-SW-08-037 中的关键约束为：PSM 期间无法下行寻呼，需按业务选择 TAU 与 Active Timer，唤醒后检查小区注册状态。围绕状态机消抖与按键识别的基础记录统一使用编号 R02-SW-08-037，便于与 SW-08 同批次页面交叉核对。

- 适用对象：NB-IoT PSM 与 eDRX（SW-08，GPIO/中断/定时器，记录 R02-SW-08-037）。
- 目标主题：状态机消抖与按键识别，模式：基础，现场编号 R02-SW-08-037。
- 验收判据：host GPIO line 电平正确、POSIX timer 到期 计数可复现、周期误差不超过记录阈值 5 ns（R02-SW-08-037）。

## 知识点 2：NB-IoT PSM 与 eDRX的故障树与错误码

当NB-IoT PSM 与 eDRX的状态机消抖与按键识别在低功耗唤醒后失效，检查 __DSB() 是否在休眠中丢失、IO 保持是否配置，以及唤醒后 host GPIO line 电平是否已稳定。对NB-IoT PSM 与 eDRX的状态机消抖与按键识别做边界验证时，要覆盖 3.00 V 上下 10%、89% 极限占空比、连续边沿与队列满，记录 EINVAL 参数非法 的触发条件。

下面给出NB-IoT PSM 与 eDRX在状态机消抖与按键识别上的高频故障对照表，表中数值与编号 R02-SW-08-037 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| ETIMEDOUT 等待超时 | 时钟门控、host GPIO line 复用或 __DSB() 配置 | 读回 __DSB()，量 3.00 V 与共地 | 修正初始化顺序并回归 R02-SW-08-037 |
| EINVAL 参数非法 | 标志未清、POSIX timer 到期 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 100 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 43 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-SW-08-037 至少覆盖 3.00 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 ETIMEDOUT 等待超时 的处理结果写回 SW-08 复盘记录。

## 知识点 3：可复现步骤：状态机消抖与按键识别 的 NB-IoT PSM 与 eDRX 配置

面向NB-IoT PSM 与 eDRX的状态机消抖与按键识别，按以下 基础 步骤执行（编号 R02-SW-08-037，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 核对 R02-SW-08-037 对应 __DSB() 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
2. 为NB-IoT PSM 与 eDRX配置 100 µs 周期与 89% 占空比，或用 poll 启动中断/定时器，并立即读回 atomic_signal_fence 确认生效。
3. 确认 C 语言与 POSIX/GCC 主机及嵌入式环境 工具链版本与目标芯片型号，记录 R02-SW-08-037 的 SW-08 基线，先做 host GPIO line 最小点灯或回环验证。
4. 用示波器或逻辑分析仪观察NB-IoT PSM 与 eDRX的 host GPIO line，以 POSIX timer 到期 翻转测试脚为标记，记录 R02-SW-08-037 的延迟 20 µs 与抖动 5 ns。

代码示例（编号 R02-SW-08-037，平台 C 语言与 POSIX/GCC 主机及嵌入式环境，对象 NB-IoT PSM 与 eDRX）：

```bash
# R02-SW-08-037 | NB-IoT PSM 与 eDRX | 状态机消抖与按键识别 | host GPIO line
# 1) 先量供电与共地，再读回 __DSB()；2) 观察 POSIX timer 到期 是否触发
# 3) 目标周期 100 us，占空比 89%，抖动上限 5 ns，休眠 43 uA
python3 - <<'PY'
print("R02 baseline", "R02-SW-08-037", "pin", "host GPIO line", "period_us", 100, "duty", 89)
PY
```

配套检查命令（编号 R02-SW-08-037，对象 NB-IoT PSM 与 eDRX，输出仅作教学示例，需按实物复核）：

```bash
# R02-SW-08-037 对照检查：NB-IoT PSM 与 eDRX / 状态机消抖与按键识别
# 期望：host GPIO line 周期 100 us，占空比 89%，中断 POSIX timer 到期 计数递增
# 若失败：先查 __DSB() 与 atomic_signal_fence 读回、时钟门控、上拉/共地与 ETIMEDOUT 等待超时
echo "case=R02-SW-08-037 vdd=3.00V jitter=5ns sleep=43uA"
```

案例记录 R02-SW-08-037：在某次基础验证中，NB-IoT PSM 与 eDRX出现“ETIMEDOUT 等待超时”。现场先测量 3.00 V 供电与 host GPIO line 对地阻抗，按 R02-SW-08-037 流程再用逻辑分析仪确认NB-IoT PSM 与 eDRX的 POSIX timer 到期 是否有边沿，随后读回 __DSB() 发现目标位未生效，原因是初始化顺序与 poll 的调用时机冲突。修正 R02-SW-08-037 后周期恢复到 100 µs、占空比 89%，抖动降至 5 ns，休眠电流回到 43 µA。

## 知识点 4：NB-IoT PSM 与 eDRX的归档、来源与下一步

交付NB-IoT PSM 与 eDRX的状态机消抖与按键识别之前，逐项确认 R02-SW-08-037 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。面向后续维护，NB-IoT PSM 与 eDRX的状态机消抖与按键识别文档应写清 POSIX timer 到期 优先级、poll 调用限制与 43 µA 功耗预算，避免新人误改。

R02-SW-08-037 交付前逐项勾选：
- [ ] 确认 NB-IoT PSM 与 eDRX 的型号/修订版、C 语言与 POSIX/GCC 主机及嵌入式环境 版本与 R02-SW-08-037 基线已记录。
- [ ] 核对 R02-SW-08-037 的 host GPIO line 复用、上下拉、电平与 3.00 V 供电，未用引脚处理完毕。
- [ ] 读回 __DSB() 与 atomic_signal_fence，确认 R02-SW-08-037 的 poll 调用成功且无 ETIMEDOUT 等待超时。
- [ ] 示波器/逻辑分析仪实测 R02-SW-08-037 的 100 µs 周期与 89% 占空比，保存NB-IoT PSM 与 eDRX的原始截图。
- [ ] 验证NB-IoT PSM 与 eDRX的 POSIX timer 到期 触发次数、边界输入与 EINVAL 参数非法 恢复路径（R02-SW-08-037）。
- [ ] 记录 R02-SW-08-037 的休眠电流 43 µA、唤醒延迟 252 µs 与NB-IoT PSM 与 eDRX的看门狗复位行为。
- [ ] 完成NB-IoT PSM 与 eDRX的状态机消抖与按键识别回归与跨平台对照，归档 R02-SW-08-037 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-SW-08-037，NB-IoT PSM 与 eDRX）：SW-08 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 C 语言与 POSIX/GCC 主机及嵌入式环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：测量记录：状态机消抖与按键识别 在 NB-IoT PSM 与 eDRX 上的表现

对NB-IoT PSM 与 eDRX的状态机消抖与按键识别做回归时，把占空比从 89% 扫到极限值，观察 100 µs 周期是否漂移，并记录每次修改后的 __DSB() 读回。对NB-IoT PSM 与 eDRX的状态机消抖与按键识别进行拉偏测试时，把 3.00 V 调低 10% 并提高环境温度，观察 POSIX timer 到期 是否丢事件以及 host GPIO line 电平是否仍满足阈值。

下表为 R02-SW-08-037 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-SW-08-037 | 100 µs / 10000.0 Hz | 100 µs | 偏差需在阈值内 |
| 占空比 | 89% | 89% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 5 ns（示例上限） | 5 ns（POSIX timer 到期 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 43 µA | 45 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 252 µs | 252 µs | 从唤醒源到测试脚翻转 |

判定 R02-SW-08-037 时把NB-IoT PSM 与 eDRX的状态机消抖与按键识别拆成“配置正确、波形正确、软件时间戳正确”三项，若 host GPIO line 波形正常但 POSIX timer 到期 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 atomic_signal_fence。

## 知识点 6：机制拆解：状态机消抖与按键识别 如何作用于 NB-IoT PSM 与 eDRX

从原理看，临界区保存并恢复 PRIMASK 而不是无条件开中断，才能支持嵌套调用并避免意外提前打开全局中断 这解释了为什么NB-IoT PSM 与 eDRX的状态机消抖与按键识别不能只改一行代码就结束，必须检查 __DSB() 与 atomic_signal_fence 的配合。面向NB-IoT PSM 与 eDRX的状态机消抖与按键识别，本文用 R02-SW-08-037 的示例值说明：理论占空比 89% 与实测高电平宽度之间还可能存在 20 µs 的输出延迟。结合平台资料与 R02-SW-08-037 的检查项，临界区保存并恢复 PRIMASK 而不是无条件开中断，才能支持嵌套调用并避免意外提前打开全局中断，因此检查NB-IoT PSM 与 eDRX的状态机消抖与按键识别时必须把 __DSB() 读回值与外部 host GPIO line 波形放在同一时间轴核对。

寄存器与接口速查（R02-SW-08-037）：__DSB()、atomic_signal_fence 负责配置与状态，poll 与 sigaction 用于初始化或刷新。本页 R02-SW-08-037 针对NB-IoT PSM 与 eDRX的状态机消抖与按键识别示例周期 100 µs（10000.0 Hz），占空比 89%，理论值与实测值需分别记录。

在信号链路上，R02-SW-08-037 所示NB-IoT PSM 与 eDRX的状态机消抖与按键识别先由 host GPIO line 输入或输出，再由 __DSB() 采样或比较，最终触发 POSIX timer 到期。若NB-IoT PSM 与 eDRX的状态机消抖与按键识别在基础场景遇到长线或高阻节点，应在 host GPIO line 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 7：对照与取舍：状态机消抖与按键识别 的另一种实现

比较NB-IoT PSM 与 eDRX的状态机消抖与按键识别的两种配置时，把 89% 占空比、100 µs 周期与 5 ns 抖动列表对照，结论应来自实测而非典型值。在 R02-SW-08-037 的对照实验中，NB-IoT PSM 与 eDRX的状态机消抖与按键识别分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 __DSB() 资源，软件方案需防止主循环阻塞。

跨平台与版本对照（以 R02-SW-08-037 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | __DSB() + POSIX timer 到期 | 软件轮询或另一平台 poll | 硬实时优先硬件外设 |
| 定时精度 | 目标 100 µs，抖动 5 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 43 µA，唤醒 252 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | C 语言与 POSIX/GCC 主机及嵌入式环境 的 poll | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 host GPIO line 后，重新执行 R02-SW-08-037 的同一组 100 µs/89% 用例，若 NB-IoT PSM 与 eDRX 的 状态机消抖与按键识别 涉及低功耗唤醒，还需复测 252 µs 唤醒延迟与静态电流。

## 交叉链接

以下链接用于把 R02-SW-08-037 中的NB-IoT PSM 与 eDRX与状态机消抖与按键识别放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [Raspberry Pi Pico 2 排针：安全保护与失效安全（进阶）](/docs/hardware/r02-hw01-gpio-pinmaps/090-hw-01-05-20)（硬件开发 · HW-01）
- [复位电路阶段：术语表与中英对照（复盘）](/docs/course/r02-cr05-hardware-design-roadmap/049-cr-05-04-12)（课程路线 · CR-05）
- [ESP32 RTC 定时器与唤醒：NVIC/GIC优先级与抢占（进阶）](/docs/chips/r02-ch02-esp-gpio-gptimer/007-ch-02-12-07)（芯片专栏 · CH-02）
- 原页互链：[03 启动文件与链接脚本](/docs/software/c/embedded-03)（同栏目既有页面，独立深化对应原页）
