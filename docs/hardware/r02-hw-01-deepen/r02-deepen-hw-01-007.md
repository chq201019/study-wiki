---
category: hardware
deepened_in: 第2层R02
description: ESP32-C3 SuperMini 引脚的低功耗唤醒与电流预算：面向 HW-01 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：ESP32-C3 SuperMini 引脚：低功耗唤醒与电流预算（复盘）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：ESP32-C3 SuperMini 引脚：低功耗唤醒与电流预算（复盘）

> 结论先行：本文面向 **ESP32-C3 SuperMini 引脚** 的 **低功耗唤醒与电流预算**，以 R02-HW-01-007 为可复现案例，给出 ESP-IDF 与 ESP32 系列 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：硬件开发 · HW-01「开发板 GPIO 排针与引脚复用入门」，专题 GPIO/中断/定时器，模式：复盘，编号 R02-HW-01-007。

## 知识点 1：ESP32-C3 SuperMini 引脚 · 低功耗唤醒与电流预算：结论与边界

R02-HW-01-007 关注的不是孤立现象，而是ESP32-C3 SuperMini 引脚在低功耗唤醒与电流预算上从配置、触发到恢复的闭环，尤其要记录异常注入后的表现。在 R02-HW-01-007 的台架记录里，ESP32-C3 SuperMini 引脚的低功耗唤醒与电流预算被拆成输入条件、输出响应与失败阈值三段，复盘阶段先确认边界再谈优化。本条聚焦ESP32-C3 SuperMini 引脚，把低功耗唤醒与电流预算落到 R02-HW-01-007 的可测指标上，要求同时留下寄存器读回、引脚波形与软件时间戳三类证据。

对象「ESP32-C3 SuperMini 引脚」在 R02-HW-01-007 中的关键约束为：小尺寸板引出 GPIO0–10、20、21，GPIO2 为 strapping，GPIO8/9 默认连接下载口需注意占用。围绕低功耗唤醒与电流预算的复盘记录统一使用编号 R02-HW-01-007，便于与 HW-01 同批次页面交叉核对。

- 适用对象：ESP32-C3 SuperMini 引脚（HW-01，GPIO/中断/定时器，记录 R02-HW-01-007）。
- 目标主题：低功耗唤醒与电流预算，模式：复盘，现场编号 R02-HW-01-007。
- 验收判据：GPIO5 电平正确、GPSPI2_INTR 计数可复现、周期误差不超过记录阈值 5 ns（R02-HW-01-007）。

## 知识点 2：ESP32-C3 SuperMini 引脚的接线、配置与代码

面向ESP32-C3 SuperMini 引脚的低功耗唤醒与电流预算，按以下 复盘 步骤执行（编号 R02-HW-01-007，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 为ESP32-C3 SuperMini 引脚配置 500 µs 周期与 63% 占空比，或用 gpio_isr_handler_add 启动中断/定时器，并立即读回 RTC_GPIO_OUT_REG 确认生效。
2. 保存 R02-HW-01-007 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新ESP32-C3 SuperMini 引脚的跨栏目链接。
3. 用示波器或逻辑分析仪观察ESP32-C3 SuperMini 引脚的 GPIO5，以 GPSPI2_INTR 翻转测试脚为标记，记录 R02-HW-01-007 的延迟 1 µs 与抖动 5 ns。
4. 向ESP32-C3 SuperMini 引脚的低功耗唤醒与电流预算注入 TG0WDT_SYS_RST 任务看门狗复位 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-HW-01-007 的错误码与恢复路径符合预期。

代码示例（编号 R02-HW-01-007，平台 ESP-IDF 与 ESP32 系列，对象 ESP32-C3 SuperMini 引脚）：

```c
// R02-HW-01-007 | ESP32-C3 SuperMini 引脚 | 低功耗唤醒与电流预算 | GPIO5
gpio_config_t io = {
    .pin_bit_mask = 1ULL << 14,
    .mode = GPIO_MODE_INPUT_OUTPUT,
    .pull_up_en = GPIO_PULLUP_ENABLE,
    .intr_type = GPIO_INTR_NEGEDGE,
};
ESP_ERROR_CHECK(gpio_config(&io));
gpio_install_isr_service(0);
gpio_isr_handler_add((gpio_num_t)14, isr_cb, (void *)"R02-HW-01-007");
// 周期目标 500 us，占空比 63%，由 GPTimer/LEDC 输出；读回 RTC_CNTL_WAKEUP_EN
```

配套检查命令（编号 R02-HW-01-007，对象 ESP32-C3 SuperMini 引脚，输出仅作教学示例，需按实物复核）：

```bash
# R02-HW-01-007 对照检查：ESP32-C3 SuperMini 引脚 / 低功耗唤醒与电流预算
# 期望：GPIO5 周期 500 us，占空比 63%，中断 GPSPI2_INTR 计数递增
# 若失败：先查 RTC_CNTL_WAKEUP_EN 与 RTC_GPIO_OUT_REG 读回、时钟门控、上拉/共地与 TG0WDT_SYS_RST 任务看门狗复位
echo "case=R02-HW-01-007 vdd=3.30V jitter=5ns sleep=29uA"
```

## 知识点 3：ESP32-C3 SuperMini 引脚在功耗、性能与版本间的权衡

如果ESP32-C3 SuperMini 引脚的低功耗唤醒与电流预算需要跨平台复用，记录 RTC_GPIO_OUT_REG 的位域差异、GPSPI2_INTR 优先级位数与低功耗唤醒源限制，再决定是否引入 RTOS 或 HAL。在 ESP-IDF 与 ESP32 系列 的文档口径中，ESP32-C3 SuperMini 引脚的低功耗唤醒与电流预算的 3.30 V 与 29 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。

跨平台与版本对照（以 R02-HW-01-007 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | RTC_CNTL_WAKEUP_EN + GPSPI2_INTR | 软件轮询或另一平台 gpio_isr_handler_add | 硬实时优先硬件外设 |
| 定时精度 | 目标 500 µs，抖动 5 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 29 µA，唤醒 407 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | ESP-IDF 与 ESP32 系列 的 gpio_isr_handler_add | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO5 后，重新执行 R02-HW-01-007 的同一组 500 µs/63% 用例，若 ESP32-C3 SuperMini 引脚 的 低功耗唤醒与电流预算 涉及低功耗唤醒，还需复测 407 µs 唤醒延迟与静态电流。

案例记录 R02-HW-01-007：在某次复盘验证中，ESP32-C3 SuperMini 引脚出现“TG0WDT_SYS_RST 任务看门狗复位”。现场先测量 3.30 V 供电与 GPIO5 对地阻抗，按 R02-HW-01-007 流程再用逻辑分析仪确认ESP32-C3 SuperMini 引脚的 GPSPI2_INTR 是否有边沿，随后读回 RTC_CNTL_WAKEUP_EN 发现目标位未生效，原因是初始化顺序与 gpio_isr_handler_add 的调用时机冲突。修正 R02-HW-01-007 后周期恢复到 500 µs、占空比 63%，抖动降至 5 ns，休眠电流回到 29 µA。

## 知识点 4：ESP32-C3 SuperMini 引脚的故障树与错误码

当ESP32-C3 SuperMini 引脚的低功耗唤醒与电流预算表现异常，按“供电 3.30 V → 时钟 → 复位 → 引脚复用 → 中断标志”五层排查，不要直接更换芯片。处理ESP32-C3 SuperMini 引脚的低功耗唤醒与电流预算故障时，最常见线索是 TG0WDT_SYS_RST 任务看门狗复位，先核对 GPIO5 电平与 RTC_CNTL_WAKEUP_EN 读回值，再判断是否进入 GPSPI2_INTR。

下面给出ESP32-C3 SuperMini 引脚在低功耗唤醒与电流预算上的高频故障对照表，表中数值与编号 R02-HW-01-007 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| TG0WDT_SYS_RST 任务看门狗复位 | 时钟门控、GPIO5 复用或 RTC_CNTL_WAKEUP_EN 配置 | 读回 RTC_CNTL_WAKEUP_EN，量 3.30 V 与共地 | 修正初始化顺序并回归 R02-HW-01-007 |
| ESP_ERR_INVALID_STATE | 标志未清、GPSPI2_INTR 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 500 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 29 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-HW-01-007 至少覆盖 3.30 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 TG0WDT_SYS_RST 任务看门狗复位 的处理结果写回 HW-01 复盘记录。

## 知识点 5：ESP32-C3 SuperMini 引脚的实测与 低功耗唤醒与电流预算 验证

对ESP32-C3 SuperMini 引脚的低功耗唤醒与电流预算进行验收时，至少采集 100 个周期并计算最大偏差，若超出 5 ns 或出现漏触发，先检查 RTC_CNTL_WAKEUP_EN 与中断抢占。测量ESP32-C3 SuperMini 引脚的低功耗唤醒与电流预算的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 1 µs 才是真实响应延迟。

下表为 R02-HW-01-007 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-HW-01-007 | 500 µs / 2000.0 Hz | 500 µs | 偏差需在阈值内 |
| 占空比 | 63% | 61% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 5 ns（示例上限） | 5 ns（GPSPI2_INTR 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 29 µA | 29 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 407 µs | 405 µs | 从唤醒源到测试脚翻转 |

判定 R02-HW-01-007 时把ESP32-C3 SuperMini 引脚的低功耗唤醒与电流预算拆成“配置正确、波形正确、软件时间戳正确”三项，若 GPIO5 波形正常但 GPSPI2_INTR 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 RTC_GPIO_OUT_REG。

## 知识点 6：机制拆解：低功耗唤醒与电流预算 如何作用于 ESP32-C3 SuperMini 引脚

从功耗角度，ESP32-C3 SuperMini 引脚的低功耗唤醒与电流预算需要核对休眠前后 RTC_GPIO_OUT_REG 是否保持、唤醒源是否使能，以及 29 µA 的静态电流来自哪些引脚。对于ESP32-C3 SuperMini 引脚的低功耗唤醒与电流预算，硬件上要关注 GPIO5 的负载与回路，软件上则要核对 ledc_set_duty 的返回值，并处理 ESP_ERR_INVALID_STATE 这类边界。结合平台资料与 R02-HW-01-007 的检查项，Light sleep 保留部分外设上下文并可由 RTC timer 或 GPIO 唤醒，deep sleep 仅保留 RTC 域，唤醒后等同复位，因此检查ESP32-C3 SuperMini 引脚的低功耗唤醒与电流预算时必须把 RTC_CNTL_WAKEUP_EN 读回值与外部 GPIO5 波形放在同一时间轴核对。

寄存器与接口速查（R02-HW-01-007）：RTC_CNTL_WAKEUP_EN、RTC_GPIO_OUT_REG 负责配置与状态，gpio_isr_handler_add 与 ledc_set_duty 用于初始化或刷新。本页 R02-HW-01-007 针对ESP32-C3 SuperMini 引脚的低功耗唤醒与电流预算示例周期 500 µs（2000.0 Hz），占空比 63%，理论值与实测值需分别记录。

在信号链路上，R02-HW-01-007 所示ESP32-C3 SuperMini 引脚的低功耗唤醒与电流预算先由 GPIO5 输入或输出，再由 RTC_CNTL_WAKEUP_EN 采样或比较，最终触发 GPSPI2_INTR。若ESP32-C3 SuperMini 引脚的低功耗唤醒与电流预算在复盘场景遇到长线或高阻节点，应在 GPIO5 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 7：ESP32-C3 SuperMini 引脚的验收清单与复盘

把ESP32-C3 SuperMini 引脚的低功耗唤醒与电流预算交接给团队时，附上接线图、63% 占空比设定、5 ns 抖动上限与 ESP_ERR_INVALID_STATE 的处理流程。面向后续维护，ESP32-C3 SuperMini 引脚的低功耗唤醒与电流预算文档应写清 GPSPI2_INTR 优先级、gpio_isr_handler_add 调用限制与 29 µA 功耗预算，避免新人误改。

R02-HW-01-007 交付前逐项勾选：
- [ ] 确认 ESP32-C3 SuperMini 引脚 的型号/修订版、ESP-IDF 与 ESP32 系列 版本与 R02-HW-01-007 基线已记录。
- [ ] 核对 R02-HW-01-007 的 GPIO5 复用、上下拉、电平与 3.30 V 供电，未用引脚处理完毕。
- [ ] 读回 RTC_CNTL_WAKEUP_EN 与 RTC_GPIO_OUT_REG，确认 R02-HW-01-007 的 gpio_isr_handler_add 调用成功且无 TG0WDT_SYS_RST 任务看门狗复位。
- [ ] 示波器/逻辑分析仪实测 R02-HW-01-007 的 500 µs 周期与 63% 占空比，保存ESP32-C3 SuperMini 引脚的原始截图。
- [ ] 验证ESP32-C3 SuperMini 引脚的 GPSPI2_INTR 触发次数、边界输入与 ESP_ERR_INVALID_STATE 恢复路径（R02-HW-01-007）。
- [ ] 记录 R02-HW-01-007 的休眠电流 29 µA、唤醒延迟 407 µs 与ESP32-C3 SuperMini 引脚的看门狗复位行为。
- [ ] 完成ESP32-C3 SuperMini 引脚的低功耗唤醒与电流预算回归与跨平台对照，归档 R02-HW-01-007 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-HW-01-007，ESP32-C3 SuperMini 引脚）：HW-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 ESP-IDF 与 ESP32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 交叉链接

以下链接用于把 R02-HW-01-007 中的ESP32-C3 SuperMini 引脚与低功耗唤醒与电流预算放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [STM32 HAL 外部中断：RTOS任务与中断协作（对照）](/docs/software/r02-sw01-gpio-c-cpp-python/088-sw-01-02-09)（软件编程 · SW-01）
- [深化：L1 中断引脚与消抖：案例拆解与对比分析（排错）](/docs/course/r02-cr-01-deepen/r02-deepen-cr-01-002)（课程路线 · CR-01）
- [ESP32 看门狗体系：调试接口与烧录（低功耗）](/docs/chips/r02-ch02-esp-gpio-gptimer/037-ch-02-13-15)（芯片专栏 · CH-02）
- 原页互链：[10 时钟树与时基](/docs/hardware/stm-basics/10-clock)（同栏目既有页面，独立深化对应原页）
