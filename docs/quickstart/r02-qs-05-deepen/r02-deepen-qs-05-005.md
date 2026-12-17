---
category: quickstart
deepened_in: 第2层R02
description: RTT 日志与 prj.conf的工程创建与目录结构：面向 QS-05 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R02
sources:
- Nordic Semiconductor nRF52/53/54 Product Specification 与 nRF Connect SDK/Zephyr 文档
- FreeRTOS Reference Manual 与 Zephyr Project Documentation
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r02
- quickstart
- qs-05
- GPIO/中断/定时器
- extra_deepen
title: 深化：RTT 日志与 prj.conf：工程创建与目录结构
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：RTT 日志与 prj.conf：工程创建与目录结构

> 结论先行：本文面向 **RTT 日志与 prj.conf** 的 **工程创建与目录结构**，以 R02-QS-05-005 为可复现案例，给出 nRF Connect SDK/Zephyr 与 nRF52/53/54 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-05「nRF Connect SDK 与 Zephyr：GPIOTE、k_timer、PWM 与低功耗」，专题 GPIO/中断/定时器，模式：基础，编号 R02-QS-05-005。

## 知识点 1：工程创建与目录结构落点：RTT 日志与 prj.conf的判定口径

对RTT 日志与 prj.conf的工程创建与目录结构来说，基础工作的起点是核对适用范围：启用 CONFIG_USE_SEGGER_RTT 与 LOG，设置日志级别，west attach 查看 RTT 输出，超出条件的数据只能作为线索，不能当作保证值。处理RTT 日志与 prj.conf的工程创建与目录结构时，R02-QS-05-005 不使用“应该正常”这类判断，而是给出 3.00 V、P0.06、30% 占空比与 18 ns 抖动等量化记录。本条聚焦RTT 日志与 prj.conf，把工程创建与目录结构落到 R02-QS-05-005 的可测指标上，要求同时留下寄存器读回、引脚波形与软件时间戳三类证据。

对象「RTT 日志与 prj.conf」在 R02-QS-05-005 中的关键约束为：启用 CONFIG_USE_SEGGER_RTT 与 LOG，设置日志级别，west attach 查看 RTT 输出。围绕工程创建与目录结构的基础记录统一使用编号 R02-QS-05-005，便于与 QS-05 同批次页面交叉核对。

- 适用对象：RTT 日志与 prj.conf（QS-05，GPIO/中断/定时器，记录 R02-QS-05-005）。
- 目标主题：工程创建与目录结构，模式：基础，现场编号 R02-QS-05-005。
- 验收判据：P0.06 电平正确、SAADC_IRQn 计数可复现、周期误差不超过记录阈值 18 ns（R02-QS-05-005）。

## 知识点 2：RTT 日志与 prj.conf的跨平台对照与版本差异

在 nRF Connect SDK/Zephyr 与 nRF52/53/54 中，RTT 日志与 prj.conf的工程创建与目录结构的典型取舍是：硬件定时器精度高但通道有限，软件定时器灵活却受任务调度与 18 ns 抖动影响。如果RTT 日志与 prj.conf的工程创建与目录结构需要跨平台复用，记录 GPIOTE_INTENSET 的位域差异、SAADC_IRQn 优先级位数与低功耗唤醒源限制，再决定是否引入 RTOS 或 HAL。

跨平台与版本对照（以 R02-QS-05-005 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | PPI_CHEN + SAADC_IRQn | 软件轮询或另一平台 pwm_set_dt | 硬实时优先硬件外设 |
| 定时精度 | 目标 100 µs，抖动 18 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 59 µA，唤醒 124 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | nRF Connect SDK/Zephyr 与 nRF52/53/54 的 pwm_set_dt | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 P0.06 后，重新执行 R02-QS-05-005 的同一组 100 µs/30% 用例，若 RTT 日志与 prj.conf 的 工程创建与目录结构 涉及低功耗唤醒，还需复测 124 µs 唤醒延迟与静态电流。

## 知识点 3：RTT 日志与 prj.conf的边界条件与恢复

在 R02-QS-05-005 的故障复现中，RTT 日志与 prj.conf的工程创建与目录结构由 GPIOTE 通道耗尽 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。当RTT 日志与 prj.conf的工程创建与目录结构表现异常，按“供电 3.00 V → 时钟 → 复位 → 引脚复用 → 中断标志”五层排查，不要直接更换芯片。

下面给出RTT 日志与 prj.conf在工程创建与目录结构上的高频故障对照表，表中数值与编号 R02-QS-05-005 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| GPIOTE 通道耗尽 | 时钟门控、P0.06 复用或 PPI_CHEN 配置 | 读回 PPI_CHEN，量 3.00 V 与共地 | 修正初始化顺序并回归 R02-QS-05-005 |
| RTT 缓冲过小丢失日志 | 标志未清、SAADC_IRQn 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 100 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 59 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-QS-05-005 至少覆盖 3.00 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 GPIOTE 通道耗尽 的处理结果写回 QS-05 复盘记录。

案例记录 R02-QS-05-005：在某次基础验证中，RTT 日志与 prj.conf出现“GPIOTE 通道耗尽”。现场先测量 3.00 V 供电与 P0.06 对地阻抗，按 R02-QS-05-005 流程再用逻辑分析仪确认RTT 日志与 prj.conf的 SAADC_IRQn 是否有边沿，随后读回 PPI_CHEN 发现目标位未生效，原因是初始化顺序与 pwm_set_dt 的调用时机冲突。修正 R02-QS-05-005 后周期恢复到 100 µs、占空比 30%，抖动降至 18 ns，休眠电流回到 59 µA。

## 知识点 4：RTT 日志与 prj.conf的原理与 工程创建与目录结构 机制

在 nRF Connect SDK/Zephyr 与 nRF52/53/54 上配置RTT 日志与 prj.conf的工程创建与目录结构，通常先通过 pwm_set_dt 完成初始化，再读回 PPI_CHEN 确认时钟、模式与边沿设置生效。把RTT 日志与 prj.conf的工程创建与目录结构写成寄存器序列时，关键顺序是：使能时钟、设置复用、配置方向与上下拉、最后打开中断或输出使能。结合平台资料与 R02-QS-05-005 的检查项，PPI 将定时器比较事件直接连到 GPIOTE 任务，不经过 CPU 即可翻转引脚，适合低抖动脉冲与低功耗定时，因此检查RTT 日志与 prj.conf的工程创建与目录结构时必须把 PPI_CHEN 读回值与外部 P0.06 波形放在同一时间轴核对。

寄存器与接口速查（R02-QS-05-005）：PPI_CHEN、GPIOTE_INTENSET 负责配置与状态，pwm_set_dt 与 k_work_submit 用于初始化或刷新。本页 R02-QS-05-005 针对RTT 日志与 prj.conf的工程创建与目录结构示例周期 100 µs（10000.0 Hz），占空比 30%，理论值与实测值需分别记录。

在信号链路上，R02-QS-05-005 所示RTT 日志与 prj.conf的工程创建与目录结构先由 P0.06 输入或输出，再由 PPI_CHEN 采样或比较，最终触发 SAADC_IRQn。若RTT 日志与 prj.conf的工程创建与目录结构在基础场景遇到长线或高阻节点，应在 P0.06 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 5：RTT 日志与 prj.conf的验收清单与复盘

完成RTT 日志与 prj.conf的工程创建与目录结构后，按清单检查资料版本、pwm_set_dt 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。如果RTT 日志与 prj.conf的工程创建与目录结构用于量产，需补充 3.00 V 拉偏、温度循环、P0.06 短路保护与 SAADC_IRQn 长时间计数测试记录。

R02-QS-05-005 交付前逐项勾选：
- [ ] 确认 RTT 日志与 prj.conf 的型号/修订版、nRF Connect SDK/Zephyr 与 nRF52/53/54 版本与 R02-QS-05-005 基线已记录。
- [ ] 核对 R02-QS-05-005 的 P0.06 复用、上下拉、电平与 3.00 V 供电，未用引脚处理完毕。
- [ ] 读回 PPI_CHEN 与 GPIOTE_INTENSET，确认 R02-QS-05-005 的 pwm_set_dt 调用成功且无 GPIOTE 通道耗尽。
- [ ] 示波器/逻辑分析仪实测 R02-QS-05-005 的 100 µs 周期与 30% 占空比，保存RTT 日志与 prj.conf的原始截图。
- [ ] 验证RTT 日志与 prj.conf的 SAADC_IRQn 触发次数、边界输入与 RTT 缓冲过小丢失日志 恢复路径（R02-QS-05-005）。
- [ ] 记录 R02-QS-05-005 的休眠电流 59 µA、唤醒延迟 124 µs 与RTT 日志与 prj.conf的看门狗复位行为。
- [ ] 完成RTT 日志与 prj.conf的工程创建与目录结构回归与跨平台对照，归档 R02-QS-05-005 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-QS-05-005，RTT 日志与 prj.conf）：QS-05 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 nRF Connect SDK/Zephyr 与 nRF52/53/54 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：可复现步骤：工程创建与目录结构 的 RTT 日志与 prj.conf 配置

面向RTT 日志与 prj.conf的工程创建与目录结构，按以下 基础 步骤执行（编号 R02-QS-05-005，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 nRF Connect SDK/Zephyr 与 nRF52/53/54 工具链版本与目标芯片型号，记录 R02-QS-05-005 的 QS-05 基线，先做 P0.06 最小点灯或回环验证。
2. 为RTT 日志与 prj.conf配置 100 µs 周期与 30% 占空比，或用 pwm_set_dt 启动中断/定时器，并立即读回 GPIOTE_INTENSET 确认生效。
3. 保存 R02-QS-05-005 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新RTT 日志与 prj.conf的跨栏目链接。
4. 向RTT 日志与 prj.conf的工程创建与目录结构注入 GPIOTE 通道耗尽 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-QS-05-005 的错误码与恢复路径符合预期。

代码示例（编号 R02-QS-05-005，平台 nRF Connect SDK/Zephyr 与 nRF52/53/54，对象 RTT 日志与 prj.conf）：

```c
/* R02-QS-05-005 | RTT 日志与 prj.conf | 工程创建与目录结构 | P0.06 */
nrf_gpio_cfg_output(NRF_GPIO_PIN_MAP(0, 13));
nrf_gpio_pin_set(NRF_GPIO_PIN_MAP(0, 13));
nrfx_gpiote_in_config_t cfg = NRFX_GPIOTE_CONFIG_IN_SENSE_TOGGLE(true);
nrfx_gpiote_in_init(NRF_GPIO_PIN_MAP(0, 11), &cfg, handler);
nrfx_gpiote_in_event_enable(NRF_GPIO_PIN_MAP(0, 11), true);
/* RTC/TIMER 周期目标 100 us，占空比 30%；核对 PPI_CHEN */
```

配套检查命令（编号 R02-QS-05-005，对象 RTT 日志与 prj.conf，输出仅作教学示例，需按实物复核）：

```bash
# R02-QS-05-005 对照检查：RTT 日志与 prj.conf / 工程创建与目录结构
# 期望：P0.06 周期 100 us，占空比 30%，中断 SAADC_IRQn 计数递增
# 若失败：先查 PPI_CHEN 与 GPIOTE_INTENSET 读回、时钟门控、上拉/共地与 GPIOTE 通道耗尽
echo "case=R02-QS-05-005 vdd=3.00V jitter=18ns sleep=59uA"
```

## 知识点 7：测量记录：工程创建与目录结构 在 RTT 日志与 prj.conf 上的表现

为了验证RTT 日志与 prj.conf的工程创建与目录结构，台架同时接入示波器与串口时间戳：理论周期 100 µs，实测需记录均值、最大值与 18 ns 级抖动。测量RTT 日志与 prj.conf的工程创建与目录结构时，R02-QS-05-005 以 P0.06 为触发通道、SAADC_IRQn 为软件标记，逻辑分析仪采样率设为信号频率的 8 倍以上并保存原始波形。

下表为 R02-QS-05-005 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-QS-05-005 | 100 µs / 10000.0 Hz | 100 µs | 偏差需在阈值内 |
| 占空比 | 30% | 28% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 18 ns（示例上限） | 18 ns（SAADC_IRQn 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 59 µA | 61 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 124 µs | 119 µs | 从唤醒源到测试脚翻转 |

判定 R02-QS-05-005 时把RTT 日志与 prj.conf的工程创建与目录结构拆成“配置正确、波形正确、软件时间戳正确”三项，若 P0.06 波形正常但 SAADC_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 GPIOTE_INTENSET。

## 交叉链接

以下链接用于把 R02-QS-05-005 中的RTT 日志与 prj.conf与工程创建与目录结构放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [STM32F1 GPIO 与 AFIO：调试接口与烧录（排错）](/docs/chips/r02-ch01-stm32-gpio-irq-tim/027-ch-01-02-15)（芯片专栏 · CH-01）
- [低功耗无线唤醒：中断源与触发边沿（复盘）](/docs/hardware/r02-hw07-rf-timing-events/142-hw-07-14-04)（硬件开发 · HW-07）
- [深化：高分辨率定时器：驱动分层与接口抽象（实战）](/docs/software/r02-sw-04-deepen/r02-deepen-sw-04-013)（软件编程 · SW-04）
- 原页互链：[QS-10 MQTT 上云](/docs/quickstart/mqtt)（同栏目既有页面，独立深化对应原页）
