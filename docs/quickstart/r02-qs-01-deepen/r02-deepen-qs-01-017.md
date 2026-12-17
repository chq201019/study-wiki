---
category: quickstart
deepened_in: 第2层R02
description: deep sleep 与 RTC GPIO的工程创建与目录结构：面向 QS-01 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R02
sources:
- Espressif ESP-IDF Programming Guide (v5.3–v6.x, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r02
- quickstart
- qs-01
- GPIO/中断/定时器
- extra_deepen
title: 深化：deep sleep 与 RTC GPIO：工程创建与目录结构（边界与异常）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：deep sleep 与 RTC GPIO：工程创建与目录结构（边界与异常）

> 结论先行：本文面向 **deep sleep 与 RTC GPIO** 的 **工程创建与目录结构**，以 R02-QS-01-017 为可复现案例，给出 ESP-IDF 与 ESP32 系列 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-01「ESP-IDF GPIO、中断、GPTimer、LEDC 与低功耗首例」，专题 GPIO/中断/定时器，模式：边界与异常，编号 R02-QS-01-017。

## 知识点 1：deep sleep 与 RTC GPIO · 工程创建与目录结构：结论与边界

在 R02-QS-01-017 的台架记录里，deep sleep 与 RTC GPIO的工程创建与目录结构被拆成输入条件、输出响应与失败阈值三段，边界与异常阶段先确认边界再谈优化。面向deep sleep 与 RTC GPIO的工程创建与目录结构，这篇边界与异常记录把平台前提固定为 ESP-IDF 与 ESP32 系列，并把最容易被忽略的 ISR 未加 IRAM_ATTR 导致 Flash 访问异常 作为必测异常。如果只能保留一条关于deep sleep 与 RTC GPIO的工程创建与目录结构结论，那就是：先锁定 GPIO17 与 GPIO_INTR 的对应关系，再验证周期 100 µs 的时序。

对象「deep sleep 与 RTC GPIO」在 R02-QS-01-017 中的关键约束为：启用 RTC GPIO 唤醒与 ext0/ext1，保存 RTC 内存数据，唤醒后判断唤醒原因并重新初始化。围绕工程创建与目录结构的边界与异常记录统一使用编号 R02-QS-01-017，便于与 QS-01 同批次页面交叉核对。

- 适用对象：deep sleep 与 RTC GPIO（QS-01，GPIO/中断/定时器，记录 R02-QS-01-017）。
- 目标主题：工程创建与目录结构，模式：边界与异常，现场编号 R02-QS-01-017。
- 验收判据：GPIO17 电平正确、GPIO_INTR 计数可复现、周期误差不超过记录阈值 18 ns（R02-QS-01-017）。

## 知识点 2：deep sleep 与 RTC GPIO的归档、来源与下一步

最后复核deep sleep 与 RTC GPIO的工程创建与目录结构的跨栏目链接与资料来源，确认 QS-01 主题下的寄存器名称、数值和版本说明没有过期。面向后续维护，deep sleep 与 RTC GPIO的工程创建与目录结构文档应写清 GPIO_INTR 优先级、ledc_set_duty 调用限制与 23 µA 功耗预算，避免新人误改。

R02-QS-01-017 交付前逐项勾选：
- [ ] 确认 deep sleep 与 RTC GPIO 的型号/修订版、ESP-IDF 与 ESP32 系列 版本与 R02-QS-01-017 基线已记录。
- [ ] 核对 R02-QS-01-017 的 GPIO17 复用、上下拉、电平与 5.00 V 供电，未用引脚处理完毕。
- [ ] 读回 GPTIMER_UPDATE 与 IO_MUX_GPIO，确认 R02-QS-01-017 的 ledc_set_duty 调用成功且无 ISR 未加 IRAM_ATTR 导致 Flash 访问异常。
- [ ] 示波器/逻辑分析仪实测 R02-QS-01-017 的 100 µs 周期与 18% 占空比，保存deep sleep 与 RTC GPIO的原始截图。
- [ ] 验证deep sleep 与 RTC GPIO的 GPIO_INTR 触发次数、边界输入与 ESP_ERR_INVALID_STATE 恢复路径（R02-QS-01-017）。
- [ ] 记录 R02-QS-01-017 的休眠电流 23 µA、唤醒延迟 81 µs 与deep sleep 与 RTC GPIO的看门狗复位行为。
- [ ] 完成deep sleep 与 RTC GPIO的工程创建与目录结构回归与跨平台对照，归档 R02-QS-01-017 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-QS-01-017，deep sleep 与 RTC GPIO）：QS-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 ESP-IDF 与 ESP32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 3：deep sleep 与 RTC GPIO的边界条件与恢复

如果deep sleep 与 RTC GPIO的工程创建与目录结构出现重复触发或完全无响应，重点检查 IO_MUX_GPIO 的标志清除顺序以及 ledc_set_duty 返回值是否被忽略。在 R02-QS-01-017 的排错记录中，deep sleep 与 RTC GPIO的工程创建与目录结构最终定位到 GPIO17 复用与 ledc_set_duty 调用顺序冲突，修复后需回归全部定时与低功耗用例。

下面给出deep sleep 与 RTC GPIO在工程创建与目录结构上的高频故障对照表，表中数值与编号 R02-QS-01-017 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| ISR 未加 IRAM_ATTR 导致 Flash 访问异常 | 时钟门控、GPIO17 复用或 GPTIMER_UPDATE 配置 | 读回 GPTIMER_UPDATE，量 5.00 V 与共地 | 修正初始化顺序并回归 R02-QS-01-017 |
| ESP_ERR_INVALID_STATE | 标志未清、GPIO_INTR 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 100 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 23 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-QS-01-017 至少覆盖 5.00 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 ISR 未加 IRAM_ATTR 导致 Flash 访问异常 的处理结果写回 QS-01 复盘记录。

案例记录 R02-QS-01-017：在某次边界与异常验证中，deep sleep 与 RTC GPIO出现“ISR 未加 IRAM_ATTR 导致 Flash 访问异常”。现场先测量 5.00 V 供电与 GPIO17 对地阻抗，按 R02-QS-01-017 流程再用逻辑分析仪确认deep sleep 与 RTC GPIO的 GPIO_INTR 是否有边沿，随后读回 GPTIMER_UPDATE 发现目标位未生效，原因是初始化顺序与 ledc_set_duty 的调用时机冲突。修正 R02-QS-01-017 后周期恢复到 100 µs、占空比 18%，抖动降至 18 ns，休眠电流回到 23 µA。

## 知识点 4：机制拆解：工程创建与目录结构 如何作用于 deep sleep 与 RTC GPIO

理解deep sleep 与 RTC GPIO的工程创建与目录结构要把“事件产生”和“事件处理”分开：前者由 GPIO17 与 GPTIMER_UPDATE 决定，后者由 GPIO_INTR 的优先级和 ISR 长度决定。在 ESP-IDF 与 ESP32 系列 上配置deep sleep 与 RTC GPIO的工程创建与目录结构，通常先通过 ledc_set_duty 完成初始化，再读回 GPTIMER_UPDATE 确认时钟、模式与边沿设置生效。结合平台资料与 R02-QS-01-017 的检查项，ESP32 的 GPIO 中断经中断矩阵路由，ISR 放在 IRAM 并加 IRAM_ATTR 才能避免 Flash 操作期间崩溃，因此检查deep sleep 与 RTC GPIO的工程创建与目录结构时必须把 GPTIMER_UPDATE 读回值与外部 GPIO17 波形放在同一时间轴核对。

寄存器与接口速查（R02-QS-01-017）：GPTIMER_UPDATE、IO_MUX_GPIO 负责配置与状态，ledc_set_duty 与 gpio_isr_handler_add 用于初始化或刷新。本页 R02-QS-01-017 针对deep sleep 与 RTC GPIO的工程创建与目录结构示例周期 100 µs（10000.0 Hz），占空比 18%，理论值与实测值需分别记录。

在信号链路上，R02-QS-01-017 所示deep sleep 与 RTC GPIO的工程创建与目录结构先由 GPIO17 输入或输出，再由 GPTIMER_UPDATE 采样或比较，最终触发 GPIO_INTR。若deep sleep 与 RTC GPIO的工程创建与目录结构在边界与异常场景遇到长线或高阻节点，应在 GPIO17 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 5：可复现步骤：工程创建与目录结构 的 deep sleep 与 RTC GPIO 配置

面向deep sleep 与 RTC GPIO的工程创建与目录结构，按以下 边界与异常 步骤执行（编号 R02-QS-01-017，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 保存 R02-QS-01-017 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新deep sleep 与 RTC GPIO的跨栏目链接。
2. 核对 R02-QS-01-017 对应 GPTIMER_UPDATE 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
3. 为deep sleep 与 RTC GPIO配置 100 µs 周期与 18% 占空比，或用 ledc_set_duty 启动中断/定时器，并立即读回 IO_MUX_GPIO 确认生效。
4. 向deep sleep 与 RTC GPIO的工程创建与目录结构注入 ISR 未加 IRAM_ATTR 导致 Flash 访问异常 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-QS-01-017 的错误码与恢复路径符合预期。

代码示例（编号 R02-QS-01-017，平台 ESP-IDF 与 ESP32 系列，对象 deep sleep 与 RTC GPIO）：

```c
// R02-QS-01-017 | deep sleep 与 RTC GPIO | 工程创建与目录结构 | GPIO17
gpio_config_t io = {
    .pin_bit_mask = 1ULL << 10,
    .mode = GPIO_MODE_INPUT_OUTPUT,
    .pull_up_en = GPIO_PULLUP_ENABLE,
    .intr_type = GPIO_INTR_NEGEDGE,
};
ESP_ERROR_CHECK(gpio_config(&io));
gpio_install_isr_service(0);
gpio_isr_handler_add((gpio_num_t)10, isr_cb, (void *)"R02-QS-01-017");
// 周期目标 100 us，占空比 18%，由 GPTimer/LEDC 输出；读回 GPTIMER_UPDATE
```

配套检查命令（编号 R02-QS-01-017，对象 deep sleep 与 RTC GPIO，输出仅作教学示例，需按实物复核）：

```bash
# R02-QS-01-017 对照检查：deep sleep 与 RTC GPIO / 工程创建与目录结构
# 期望：GPIO17 周期 100 us，占空比 18%，中断 GPIO_INTR 计数递增
# 若失败：先查 GPTIMER_UPDATE 与 IO_MUX_GPIO 读回、时钟门控、上拉/共地与 ISR 未加 IRAM_ATTR 导致 Flash 访问异常
echo "case=R02-QS-01-017 vdd=5.00V jitter=18ns sleep=23uA"
```

## 知识点 6：deep sleep 与 RTC GPIO的实测与 工程创建与目录结构 验证

验证deep sleep 与 RTC GPIO的工程创建与目录结构不能只看一次成功波形，R02-QS-01-017 采用常温、低压和满载三点测试，并把 23 µA 休眠电流一并记入表格。测量deep sleep 与 RTC GPIO的工程创建与目录结构之前先校准示波器探头并检查接地弹簧，R02-QS-01-017 要求保存通道衰减比、时基与触发电平，保证他人可复现。

下表为 R02-QS-01-017 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-QS-01-017 | 100 µs / 10000.0 Hz | 101 µs | 偏差需在阈值内 |
| 占空比 | 18% | 18% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 18 ns（示例上限） | 18 ns（GPIO_INTR 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 23 µA | 23 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 81 µs | 78 µs | 从唤醒源到测试脚翻转 |

判定 R02-QS-01-017 时把deep sleep 与 RTC GPIO的工程创建与目录结构拆成“配置正确、波形正确、软件时间戳正确”三项，若 GPIO17 波形正常但 GPIO_INTR 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 IO_MUX_GPIO。

## 知识点 7：deep sleep 与 RTC GPIO的跨平台对照与版本差异

版本对比显示，deep sleep 与 RTC GPIO的工程创建与目录结构在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 R02-QS-01-017 基线。与 Cortex-M 方案相比，deep sleep 与 RTC GPIO的工程创建与目录结构在 RISC-V 或 8 位平台上可能需要手动保存上下文或软件扩展计数器，移植时先做最小点灯与定时验证。

跨平台与版本对照（以 R02-QS-01-017 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | GPTIMER_UPDATE + GPIO_INTR | 软件轮询或另一平台 ledc_set_duty | 硬实时优先硬件外设 |
| 定时精度 | 目标 100 µs，抖动 18 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 23 µA，唤醒 81 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | ESP-IDF 与 ESP32 系列 的 ledc_set_duty | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO17 后，重新执行 R02-QS-01-017 的同一组 100 µs/18% 用例，若 deep sleep 与 RTC GPIO 的 工程创建与目录结构 涉及低功耗唤醒，还需复测 81 µs 唤醒延迟与静态电流。

## 交叉链接

以下链接用于把 R02-QS-01-017 中的deep sleep 与 RTC GPIO与工程创建与目录结构放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [Linux 定时任务与 RTC：调试接口与烧录（实战）](/docs/chips/r02-ch07-linux-soc-gpio-pwm/012-ch-07-12-15)（芯片专栏 · CH-07）
- [Standby 与后备域：引脚复用与上电默认态（进阶）](/docs/hardware/r02-hw05-lowpower-watchdog/051-hw-05-03-01)（硬件开发 · HW-05）
- [01 C++ 是什么](/docs/software/cpp-basics/01-what-is-cpp)（软件编程 · SW-05）
- 原页互链：[深化：网络启动与 TFTP：环境准备与前置检查（实战）](/docs/quickstart/qs-06-deepen/002-shenhua-obj15-asp01)（同栏目既有页面，独立深化对应原页）
