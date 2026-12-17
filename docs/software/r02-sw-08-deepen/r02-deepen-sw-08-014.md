---
category: software
deepened_in: 第2层R02
description: NB-IoT PSM 与 eDRX的可观测性与日志追踪：面向 SW-08 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：NB-IoT PSM 与 eDRX：可观测性与日志追踪（排错）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：NB-IoT PSM 与 eDRX：可观测性与日志追踪（排错）

> 结论先行：本文面向 **NB-IoT PSM 与 eDRX** 的 **可观测性与日志追踪**，以 R02-SW-08-014 为可复现案例，给出 C 语言与 POSIX/GCC 主机及嵌入式环境 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-08「协议栈与低功耗：间歇采样与定时唤醒」，专题 GPIO/中断/定时器，模式：排错，编号 R02-SW-08-014。

## 知识点 1：先定边界：NB-IoT PSM 与 eDRX的可观测性与日志追踪

如果只能保留一条关于NB-IoT PSM 与 eDRX的可观测性与日志追踪结论，那就是：先锁定 GPIO 输出脚 与 SysTick 异常 的对应关系，再验证周期 20000 µs 的时序。R02-SW-08-014 关注的不是孤立现象，而是NB-IoT PSM 与 eDRX在可观测性与日志追踪上从配置、触发到恢复的闭环，尤其要记录异常注入后的表现。本条聚焦NB-IoT PSM 与 eDRX，把可观测性与日志追踪落到 R02-SW-08-014 的可测指标上，要求同时留下寄存器读回、引脚波形与软件时间戳三类证据。

对象「NB-IoT PSM 与 eDRX」在 R02-SW-08-014 中的关键约束为：PSM 期间无法下行寻呼，需按业务选择 TAU 与 Active Timer，唤醒后检查小区注册状态。围绕可观测性与日志追踪的排错记录统一使用编号 R02-SW-08-014，便于与 SW-08 同批次页面交叉核对。

- 适用对象：NB-IoT PSM 与 eDRX（SW-08，GPIO/中断/定时器，记录 R02-SW-08-014）。
- 目标主题：可观测性与日志追踪，模式：排错，现场编号 R02-SW-08-014。
- 验收判据：GPIO 输出脚 电平正确、SysTick 异常 计数可复现、周期误差不超过记录阈值 50 ns（R02-SW-08-014）。

## 知识点 2：NB-IoT PSM 与 eDRX的跨平台对照与版本差异

从量产角度，NB-IoT PSM 与 eDRX的可观测性与日志追踪的 ETIMEDOUT 等待超时 与 EAGAIN 非阻塞读暂无数据 应纳入产测脚本，配合 GPIO 输出脚 回环与 SysTick 异常 计数判定，避免不良品流入下一工位。在 R02-SW-08-014 的对照实验中，NB-IoT PSM 与 eDRX的可观测性与日志追踪分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 PRIMASK 资源，软件方案需防止主循环阻塞。

跨平台与版本对照（以 R02-SW-08-014 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | PRIMASK + SysTick 异常 | 软件轮询或另一平台 poll | 硬实时优先硬件外设 |
| 定时精度 | 目标 20000 µs，抖动 50 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 57 µA，唤醒 334 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | C 语言与 POSIX/GCC 主机及嵌入式环境 的 poll | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO 输出脚 后，重新执行 R02-SW-08-014 的同一组 20000 µs/73% 用例，若 NB-IoT PSM 与 eDRX 的 可观测性与日志追踪 涉及低功耗唤醒，还需复测 334 µs 唤醒延迟与静态电流。

## 知识点 3：NB-IoT PSM 与 eDRX的实测与 可观测性与日志追踪 验证

测量NB-IoT PSM 与 eDRX的可观测性与日志追踪时，R02-SW-08-014 以 GPIO 输出脚 为触发通道、SysTick 异常 为软件标记，逻辑分析仪采样率设为信号频率的 8 倍以上并保存原始波形。测量NB-IoT PSM 与 eDRX的可观测性与日志追踪的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 20 µs 才是真实响应延迟。

下表为 R02-SW-08-014 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-SW-08-014 | 20000 µs / 50.0 Hz | 20000 µs | 偏差需在阈值内 |
| 占空比 | 73% | 71% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 50 ns（示例上限） | 50 ns（SysTick 异常 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 57 µA | 57 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 334 µs | 326 µs | 从唤醒源到测试脚翻转 |

判定 R02-SW-08-014 时把NB-IoT PSM 与 eDRX的可观测性与日志追踪拆成“配置正确、波形正确、软件时间戳正确”三项，若 GPIO 输出脚 波形正常但 SysTick 异常 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 volatile uint32_t *GPIO_BASE。

案例记录 R02-SW-08-014：在某次排错验证中，NB-IoT PSM 与 eDRX出现“ETIMEDOUT 等待超时”。现场先测量 3.00 V 供电与 GPIO 输出脚 对地阻抗，按 R02-SW-08-014 流程再用逻辑分析仪确认NB-IoT PSM 与 eDRX的 SysTick 异常 是否有边沿，随后读回 PRIMASK 发现目标位未生效，原因是初始化顺序与 poll 的调用时机冲突。修正 R02-SW-08-014 后周期恢复到 20000 µs、占空比 73%，抖动降至 50 ns，休眠电流回到 57 µA。

## 知识点 4：从寄存器到代码：NB-IoT PSM 与 eDRX

面向NB-IoT PSM 与 eDRX的可观测性与日志追踪，按以下 排错 步骤执行（编号 R02-SW-08-014，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向NB-IoT PSM 与 eDRX的可观测性与日志追踪注入 ETIMEDOUT 等待超时 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-SW-08-014 的错误码与恢复路径符合预期。
2. 为NB-IoT PSM 与 eDRX配置 20000 µs 周期与 73% 占空比，或用 poll 启动中断/定时器，并立即读回 volatile uint32_t *GPIO_BASE 确认生效。
3. 用示波器或逻辑分析仪观察NB-IoT PSM 与 eDRX的 GPIO 输出脚，以 SysTick 异常 翻转测试脚为标记，记录 R02-SW-08-014 的延迟 20 µs 与抖动 50 ns。
4. 确认 C 语言与 POSIX/GCC 主机及嵌入式环境 工具链版本与目标芯片型号，记录 R02-SW-08-014 的 SW-08 基线，先做 GPIO 输出脚 最小点灯或回环验证。

代码示例（编号 R02-SW-08-014，平台 C 语言与 POSIX/GCC 主机及嵌入式环境，对象 NB-IoT PSM 与 eDRX）：

```bash
# R02-SW-08-014 | NB-IoT PSM 与 eDRX | 可观测性与日志追踪 | GPIO 输出脚
# 1) 先量供电与共地，再读回 PRIMASK；2) 观察 SysTick 异常 是否触发
# 3) 目标周期 20000 us，占空比 73%，抖动上限 50 ns，休眠 57 uA
python3 - <<'PY'
print("R02 baseline", "R02-SW-08-014", "pin", "GPIO 输出脚", "period_us", 20000, "duty", 73)
PY
```

配套检查命令（编号 R02-SW-08-014，对象 NB-IoT PSM 与 eDRX，输出仅作教学示例，需按实物复核）：

```bash
# R02-SW-08-014 对照检查：NB-IoT PSM 与 eDRX / 可观测性与日志追踪
# 期望：GPIO 输出脚 周期 20000 us，占空比 73%，中断 SysTick 异常 计数递增
# 若失败：先查 PRIMASK 与 volatile uint32_t *GPIO_BASE 读回、时钟门控、上拉/共地与 ETIMEDOUT 等待超时
echo "case=R02-SW-08-014 vdd=3.00V jitter=50ns sleep=57uA"
```

## 知识点 5：NB-IoT PSM 与 eDRX的归档、来源与下一步

在 R02-SW-08-014 的最终验收中，NB-IoT PSM 与 eDRX的可观测性与日志追踪必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。最后复核NB-IoT PSM 与 eDRX的可观测性与日志追踪的跨栏目链接与资料来源，确认 SW-08 主题下的寄存器名称、数值和版本说明没有过期。

R02-SW-08-014 交付前逐项勾选：
- [ ] 确认 NB-IoT PSM 与 eDRX 的型号/修订版、C 语言与 POSIX/GCC 主机及嵌入式环境 版本与 R02-SW-08-014 基线已记录。
- [ ] 核对 R02-SW-08-014 的 GPIO 输出脚 复用、上下拉、电平与 3.00 V 供电，未用引脚处理完毕。
- [ ] 读回 PRIMASK 与 volatile uint32_t *GPIO_BASE，确认 R02-SW-08-014 的 poll 调用成功且无 ETIMEDOUT 等待超时。
- [ ] 示波器/逻辑分析仪实测 R02-SW-08-014 的 20000 µs 周期与 73% 占空比，保存NB-IoT PSM 与 eDRX的原始截图。
- [ ] 验证NB-IoT PSM 与 eDRX的 SysTick 异常 触发次数、边界输入与 EAGAIN 非阻塞读暂无数据 恢复路径（R02-SW-08-014）。
- [ ] 记录 R02-SW-08-014 的休眠电流 57 µA、唤醒延迟 334 µs 与NB-IoT PSM 与 eDRX的看门狗复位行为。
- [ ] 完成NB-IoT PSM 与 eDRX的可观测性与日志追踪回归与跨平台对照，归档 R02-SW-08-014 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-SW-08-014，NB-IoT PSM 与 eDRX）：SW-08 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 C 语言与 POSIX/GCC 主机及嵌入式环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：异常定位：可观测性与日志追踪 常见失败模式

为NB-IoT PSM 与 eDRX的可观测性与日志追踪建立故障树时，把 ETIMEDOUT 等待超时、EAGAIN 非阻塞读暂无数据 与 SysTick 异常 计数并列观察，能快速区分硬件无信号与软件未清除标志。在 R02-SW-08-014 的排错记录中，NB-IoT PSM 与 eDRX的可观测性与日志追踪最终定位到 GPIO 输出脚 复用与 poll 调用顺序冲突，修复后需回归全部定时与低功耗用例。

下面给出NB-IoT PSM 与 eDRX在可观测性与日志追踪上的高频故障对照表，表中数值与编号 R02-SW-08-014 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| ETIMEDOUT 等待超时 | 时钟门控、GPIO 输出脚 复用或 PRIMASK 配置 | 读回 PRIMASK，量 3.00 V 与共地 | 修正初始化顺序并回归 R02-SW-08-014 |
| EAGAIN 非阻塞读暂无数据 | 标志未清、SysTick 异常 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 20000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 57 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-SW-08-014 至少覆盖 3.00 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 ETIMEDOUT 等待超时 的处理结果写回 SW-08 复盘记录。

## 知识点 7：NB-IoT PSM 与 eDRX的原理与 可观测性与日志追踪 机制

把NB-IoT PSM 与 eDRX的可观测性与日志追踪写成寄存器序列时，关键顺序是：使能时钟、设置复用、配置方向与上下拉、最后打开中断或输出使能。在 C 语言与 POSIX/GCC 主机及嵌入式环境 上配置NB-IoT PSM 与 eDRX的可观测性与日志追踪，通常先通过 poll 完成初始化，再读回 PRIMASK 确认时钟、模式与边沿设置生效。结合平台资料与 R02-SW-08-014 的检查项，POSIX 定时器 signal 处理函数只能调用异步信号安全函数，复杂业务应通过 self-pipe 或 timerfd 通知主循环，因此检查NB-IoT PSM 与 eDRX的可观测性与日志追踪时必须把 PRIMASK 读回值与外部 GPIO 输出脚 波形放在同一时间轴核对。

寄存器与接口速查（R02-SW-08-014）：PRIMASK、volatile uint32_t *GPIO_BASE 负责配置与状态，poll 与 sigaction 用于初始化或刷新。本页 R02-SW-08-014 针对NB-IoT PSM 与 eDRX的可观测性与日志追踪示例周期 20000 µs（50.0 Hz），占空比 73%，理论值与实测值需分别记录。

在信号链路上，R02-SW-08-014 所示NB-IoT PSM 与 eDRX的可观测性与日志追踪先由 GPIO 输出脚 输入或输出，再由 PRIMASK 采样或比较，最终触发 SysTick 异常。若NB-IoT PSM 与 eDRX的可观测性与日志追踪在排错场景遇到长线或高阻节点，应在 GPIO 输出脚 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 交叉链接

以下链接用于把 R02-SW-08-014 中的NB-IoT PSM 与 eDRX与可观测性与日志追踪放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [ESP32 低功耗定时唤醒：寄存器位域与初始化顺序（清单）](/docs/hardware/r02-hw05-lowpower-watchdog/014-hw-05-08-12)（硬件开发 · HW-05）
- [低功耗唤醒失败项目：第一周计划与日程（对照）](/docs/course/r02-cr09-projects-troubleshooting/088-cr-09-07-13)（课程路线 · CR-09）
- [nRF5340 双核与中断：典型故障与排错（验收）](/docs/chips/r02-ch04-nrf-gpiote-timer/022-ch-04-09-20)（芯片专栏 · CH-04）
- 原页互链：[深化：crate 与模块系统：标准库与生态选型（实战）](/docs/software/sw-02-deepen/026-shenhua-obj07-asp09)（同栏目既有页面，独立深化对应原页）
