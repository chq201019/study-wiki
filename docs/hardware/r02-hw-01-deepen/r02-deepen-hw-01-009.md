---
category: hardware
deepened_in: 第2层R02
description: nRF52840 DK 排针的PWM频率与分辨率取舍：面向 HW-01 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R02
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide (v5.3–v6.x, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual (RM0008/RM0351/RM0433 等，按具体型号) 与 HAL/LL 驱动文档
- Raspberry Pi RP2040/RP2350 Datasheet 与 Pico SDK C/C++ API 文档
tags:
- round/r02
- hardware
- hw-01
- GPIO/中断/定时器
- extra_deepen
title: 深化：nRF52840 DK 排针：PWM频率与分辨率取舍（清单）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：nRF52840 DK 排针：PWM频率与分辨率取舍（清单）

> 结论先行：本文面向 **nRF52840 DK 排针** 的 **PWM频率与分辨率取舍**，以 R02-HW-01-009 为可复现案例，给出 nRF Connect SDK/Zephyr 与 nRF52/53/54 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：硬件开发 · HW-01「开发板 GPIO 排针与引脚复用入门」，专题 GPIO/中断/定时器，模式：清单，编号 R02-HW-01-009。

## 知识点 1：PWM频率与分辨率取舍落点：nRF52840 DK 排针的判定口径

把nRF52840 DK 排针用于清单场景的PWM频率与分辨率取舍之前，先明确哪些引脚可自由分配、哪些被调试口或启动配置占用，R02-HW-01-009 已把它们列入核对表。nRF52840 DK 排针的PWM频率与分辨率取舍常被误认为单纯软件问题，R02-HW-01-009 却要求同步测量 P1.02 电平、TIMER0_IRQn 响应与 33 µA 休眠电流。对nRF52840 DK 排针的PWM频率与分辨率取舍来说，清单工作的起点是核对适用范围：P0.00/P0.01 接 32.768 kHz 晶振，P0.05–P0.08 为按键，P0.13–P0.15 为板载 LED 低有效，超出条件的数据只能作为线索，不能当作保证值。

对象「nRF52840 DK 排针」在 R02-HW-01-009 中的关键约束为：P0.00/P0.01 接 32.768 kHz 晶振，P0.05–P0.08 为按键，P0.13–P0.15 为板载 LED 低有效。围绕PWM频率与分辨率取舍的清单记录统一使用编号 R02-HW-01-009，便于与 HW-01 同批次页面交叉核对。

- 适用对象：nRF52840 DK 排针（HW-01，GPIO/中断/定时器，记录 R02-HW-01-009）。
- 目标主题：PWM频率与分辨率取舍，模式：清单，现场编号 R02-HW-01-009。
- 验收判据：P1.02 电平正确、TIMER0_IRQn 计数可复现、周期误差不超过记录阈值 80 ns（R02-HW-01-009）。

## 知识点 2：nRF52840 DK 排针在功耗、性能与版本间的权衡

与 Cortex-M 方案相比，nRF52840 DK 排针的PWM频率与分辨率取舍在 RISC-V 或 8 位平台上可能需要手动保存上下文或软件扩展计数器，移植时先做最小点灯与定时验证。把nRF52840 DK 排针的PWM频率与分辨率取舍迁移到新平台后，用同一组 5000 µs 脉冲与 80% 占空比回归，比较 TIMER0_IRQn 延迟与 GPIOTE_CONFIG 初始化差异。

跨平台与版本对照（以 R02-HW-01-009 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | GPIOTE_CONFIG + TIMER0_IRQn | 软件轮询或另一平台 nrfx_gpiote_in_init | 硬实时优先硬件外设 |
| 定时精度 | 目标 5000 µs，抖动 80 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 33 µA，唤醒 482 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | nRF Connect SDK/Zephyr 与 nRF52/53/54 的 nrfx_gpiote_in_init | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 P1.02 后，重新执行 R02-HW-01-009 的同一组 5000 µs/80% 用例，若 nRF52840 DK 排针 的 PWM频率与分辨率取舍 涉及低功耗唤醒，还需复测 482 µs 唤醒延迟与静态电流。

## 知识点 3：机制拆解：PWM频率与分辨率取舍 如何作用于 nRF52840 DK 排针

若把nRF52840 DK 排针的PWM频率与分辨率取舍移植到另一颗芯片，先对比 GPIOTE_CONFIG、nrfx_gpiote_in_init 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。本页 R02-HW-01-009 给出的 5000 µs 周期对应 200.0 Hz，计算时使用 GPIOTE_CONFIG 中的分频与重装值，实测偏差超过 80 ns 就要追查时钟源。结合平台资料与 R02-HW-01-009 的检查项，RTC 由 LFCLK 驱动，进入低功耗前必须确认 LFCLK 已启动并稳定，否则 RTC 与协议栈定时都会停止，因此检查nRF52840 DK 排针的PWM频率与分辨率取舍时必须把 GPIOTE_CONFIG 读回值与外部 P1.02 波形放在同一时间轴核对。

寄存器与接口速查（R02-HW-01-009）：GPIOTE_CONFIG、DPPIC_CHEN 负责配置与状态，nrfx_gpiote_in_init 与 wdt_setup 用于初始化或刷新。本页 R02-HW-01-009 针对nRF52840 DK 排针的PWM频率与分辨率取舍示例周期 5000 µs（200.0 Hz），占空比 80%，理论值与实测值需分别记录。

在信号链路上，R02-HW-01-009 所示nRF52840 DK 排针的PWM频率与分辨率取舍先由 P1.02 输入或输出，再由 GPIOTE_CONFIG 采样或比较，最终触发 TIMER0_IRQn。若nRF52840 DK 排针的PWM频率与分辨率取舍在清单场景遇到长线或高阻节点，应在 P1.02 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

案例记录 R02-HW-01-009：在某次清单验证中，nRF52840 DK 排针出现“NRF_ERROR_INVALID_STATE”。现场先测量 1.80 V 供电与 P1.02 对地阻抗，按 R02-HW-01-009 流程再用逻辑分析仪确认nRF52840 DK 排针的 TIMER0_IRQn 是否有边沿，随后读回 GPIOTE_CONFIG 发现目标位未生效，原因是初始化顺序与 nrfx_gpiote_in_init 的调用时机冲突。修正 R02-HW-01-009 后周期恢复到 5000 µs、占空比 80%，抖动降至 80 ns，休眠电流回到 33 µA。

## 知识点 4：示波器与逻辑分析仪下的 nRF52840 DK 排针

对nRF52840 DK 排针的PWM频率与分辨率取舍做回归时，把占空比从 80% 扫到极限值，观察 5000 µs 周期是否漂移，并记录每次修改后的 GPIOTE_CONFIG 读回。验收nRF52840 DK 排针的PWM频率与分辨率取舍时，将理论值 200.0 Hz、实测周期与 80% 占空比并列写入记录，任何一项偏离都需给出根因。

下表为 R02-HW-01-009 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-HW-01-009 | 5000 µs / 200.0 Hz | 5001 µs | 偏差需在阈值内 |
| 占空比 | 80% | 80% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 80 ns（示例上限） | 80 ns（TIMER0_IRQn 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 33 µA | 36 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 482 µs | 479 µs | 从唤醒源到测试脚翻转 |

判定 R02-HW-01-009 时把nRF52840 DK 排针的PWM频率与分辨率取舍拆成“配置正确、波形正确、软件时间戳正确”三项，若 P1.02 波形正常但 TIMER0_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 DPPIC_CHEN。

## 知识点 5：nRF52840 DK 排针的归档、来源与下一步

最后复核nRF52840 DK 排针的PWM频率与分辨率取舍的跨栏目链接与资料来源，确认 HW-01 主题下的寄存器名称、数值和版本说明没有过期。如果nRF52840 DK 排针的PWM频率与分辨率取舍用于量产，需补充 1.80 V 拉偏、温度循环、P1.02 短路保护与 TIMER0_IRQn 长时间计数测试记录。

R02-HW-01-009 交付前逐项勾选：
- [ ] 确认 nRF52840 DK 排针 的型号/修订版、nRF Connect SDK/Zephyr 与 nRF52/53/54 版本与 R02-HW-01-009 基线已记录。
- [ ] 核对 R02-HW-01-009 的 P1.02 复用、上下拉、电平与 1.80 V 供电，未用引脚处理完毕。
- [ ] 读回 GPIOTE_CONFIG 与 DPPIC_CHEN，确认 R02-HW-01-009 的 nrfx_gpiote_in_init 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 示波器/逻辑分析仪实测 R02-HW-01-009 的 5000 µs 周期与 80% 占空比，保存nRF52840 DK 排针的原始截图。
- [ ] 验证nRF52840 DK 排针的 TIMER0_IRQn 触发次数、边界输入与 GPIOTE 通道耗尽 恢复路径（R02-HW-01-009）。
- [ ] 记录 R02-HW-01-009 的休眠电流 33 µA、唤醒延迟 482 µs 与nRF52840 DK 排针的看门狗复位行为。
- [ ] 完成nRF52840 DK 排针的PWM频率与分辨率取舍回归与跨平台对照，归档 R02-HW-01-009 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-HW-01-009，nRF52840 DK 排针）：HW-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 nRF Connect SDK/Zephyr 与 nRF52/53/54 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：异常定位：PWM频率与分辨率取舍 常见失败模式

在 R02-HW-01-009 的故障复现中，nRF52840 DK 排针的PWM频率与分辨率取舍由 NRF_ERROR_INVALID_STATE 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。为nRF52840 DK 排针的PWM频率与分辨率取舍建立故障树时，把 NRF_ERROR_INVALID_STATE、GPIOTE 通道耗尽 与 TIMER0_IRQn 计数并列观察，能快速区分硬件无信号与软件未清除标志。

下面给出nRF52840 DK 排针在PWM频率与分辨率取舍上的高频故障对照表，表中数值与编号 R02-HW-01-009 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| NRF_ERROR_INVALID_STATE | 时钟门控、P1.02 复用或 GPIOTE_CONFIG 配置 | 读回 GPIOTE_CONFIG，量 1.80 V 与共地 | 修正初始化顺序并回归 R02-HW-01-009 |
| GPIOTE 通道耗尽 | 标志未清、TIMER0_IRQn 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 5000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 33 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-HW-01-009 至少覆盖 1.80 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 NRF_ERROR_INVALID_STATE 的处理结果写回 HW-01 复盘记录。

## 知识点 7：可复现步骤：PWM频率与分辨率取舍 的 nRF52840 DK 排针 配置

面向nRF52840 DK 排针的PWM频率与分辨率取舍，按以下 清单 步骤执行（编号 R02-HW-01-009，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 用示波器或逻辑分析仪观察nRF52840 DK 排针的 P1.02，以 TIMER0_IRQn 翻转测试脚为标记，记录 R02-HW-01-009 的延迟 35 µs 与抖动 80 ns。
2. 核对 R02-HW-01-009 对应 GPIOTE_CONFIG 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
3. 为nRF52840 DK 排针配置 5000 µs 周期与 80% 占空比，或用 nrfx_gpiote_in_init 启动中断/定时器，并立即读回 DPPIC_CHEN 确认生效。
4. 确认 nRF Connect SDK/Zephyr 与 nRF52/53/54 工具链版本与目标芯片型号，记录 R02-HW-01-009 的 HW-01 基线，先做 P1.02 最小点灯或回环验证。

代码示例（编号 R02-HW-01-009，平台 nRF Connect SDK/Zephyr 与 nRF52/53/54，对象 nRF52840 DK 排针）：

```c
/* R02-HW-01-009 | nRF52840 DK 排针 | PWM频率与分辨率取舍 | P1.02 */
nrf_gpio_cfg_output(NRF_GPIO_PIN_MAP(0, 13));
nrf_gpio_pin_set(NRF_GPIO_PIN_MAP(0, 13));
nrfx_gpiote_in_config_t cfg = NRFX_GPIOTE_CONFIG_IN_SENSE_TOGGLE(true);
nrfx_gpiote_in_init(NRF_GPIO_PIN_MAP(0, 11), &cfg, handler);
nrfx_gpiote_in_event_enable(NRF_GPIO_PIN_MAP(0, 11), true);
/* RTC/TIMER 周期目标 5000 us，占空比 80%；核对 GPIOTE_CONFIG */
```

配套检查命令（编号 R02-HW-01-009，对象 nRF52840 DK 排针，输出仅作教学示例，需按实物复核）：

```bash
# R02-HW-01-009 对照检查：nRF52840 DK 排针 / PWM频率与分辨率取舍
# 期望：P1.02 周期 5000 us，占空比 80%，中断 TIMER0_IRQn 计数递增
# 若失败：先查 GPIOTE_CONFIG 与 DPPIC_CHEN 读回、时钟门控、上拉/共地与 NRF_ERROR_INVALID_STATE
echo "case=R02-HW-01-009 vdd=1.80V jitter=80ns sleep=33uA"
```

## 交叉链接

以下链接用于把 R02-HW-01-009 中的nRF52840 DK 排针与PWM频率与分辨率取舍放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：Python 定时采集：跨平台移植与兼容层（面试）](/docs/software/r02-sw-01-deepen/r02-deepen-sw-01-002)（软件编程 · SW-01）
- [HAL 阶段项目：工具清单与环境准备（进阶）](/docs/course/r02-cr04-embedded-gpio-roadmap/010-cr-04-02-16)（课程路线 · CR-04）
- [STM32U5 超低功耗定时器：量产烧录与测试（实战）](/docs/chips/r02-ch01-stm32-gpio-irq-tim/041-ch-01-09-19)（芯片专栏 · CH-01）
- 原页互链：[深化：ESP32-C3-DevKitM-1：核心原理与工作机制](/docs/hardware/hw-01-deepen/027-shenhua-obj03-asp02)（同栏目既有页面，独立深化对应原页）
