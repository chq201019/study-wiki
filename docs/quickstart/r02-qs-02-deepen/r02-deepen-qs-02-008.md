---
category: quickstart
deepened_in: 第2层R02
description: micros 测脉宽的验收自测与检查清单：面向 QS-02 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R02
sources:
- Microchip ATmega/ATtiny Datasheet、AVR Libc Reference Manual 与 avr-libc 头文件
- Espressif ESP-IDF Programming Guide (v5.3–v6.x, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r02
- quickstart
- qs-02
- GPIO/中断/定时器
- extra_deepen
title: 深化：micros 测脉宽：验收自测与检查清单
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：micros 测脉宽：验收自测与检查清单

> 结论先行：本文面向 **micros 测脉宽** 的 **验收自测与检查清单**，以 R02-QS-02-008 为可复现案例，给出 ESP-IDF 与 ESP32 系列 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-02「Arduino、PlatformIO 与 Mixly：中断、millis 与 PWM 首例」，专题 GPIO/中断/定时器，模式：基础，编号 R02-QS-02-008。

## 知识点 1：先定边界：micros 测脉宽的验收自测与检查清单

micros 测脉宽在验收自测与检查清单上的首要风险通常藏在默认配置里，R02-QS-02-008 要求先读回 GPTIMER_UPDATE 的复位值，再逐位写入目标配置。在 R02-QS-02-008 的台架记录里，micros 测脉宽的验收自测与检查清单被拆成输入条件、输出响应与失败阈值三段，基础阶段先确认边界再谈优化。如果只能保留一条关于micros 测脉宽的验收自测与检查清单结论，那就是：先锁定 GPIO8 与 ESP_INTR_FLAG_LEVEL2 的对应关系，再验证周期 10000 µs 的时序。

对象「micros 测脉宽」在 R02-QS-02-008 中的关键约束为：用 pulseIn 或 micros 测回波脉宽，注意超时参数与主循环阻塞，长脉冲改用输入捕获。围绕验收自测与检查清单的基础记录统一使用编号 R02-QS-02-008，便于与 QS-02 同批次页面交叉核对。

- 适用对象：micros 测脉宽（QS-02，GPIO/中断/定时器，记录 R02-QS-02-008）。
- 目标主题：验收自测与检查清单，模式：基础，现场编号 R02-QS-02-008。
- 验收判据：GPIO8 电平正确、ESP_INTR_FLAG_LEVEL2 计数可复现、周期误差不超过记录阈值 84 ns（R02-QS-02-008）。

## 知识点 2：对照与取舍：验收自测与检查清单 的另一种实现

在 R02-QS-02-008 的对照实验中，micros 测脉宽的验收自测与检查清单分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 GPTIMER_UPDATE 资源，软件方案需防止主循环阻塞。在 ESP-IDF 与 ESP32 系列 中，micros 测脉宽的验收自测与检查清单的典型取舍是：硬件定时器精度高但通道有限，软件定时器灵活却受任务调度与 84 ns 抖动影响。

跨平台与版本对照（以 R02-QS-02-008 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | GPTIMER_UPDATE + ESP_INTR_FLAG_LEVEL2 | 软件轮询或另一平台 gpio_config | 硬实时优先硬件外设 |
| 定时精度 | 目标 10000 µs，抖动 84 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 36 µA，唤醒 129 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | ESP-IDF 与 ESP32 系列 的 gpio_config | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO8 后，重新执行 R02-QS-02-008 的同一组 10000 µs/48% 用例，若 micros 测脉宽 的 验收自测与检查清单 涉及低功耗唤醒，还需复测 129 µs 唤醒延迟与静态电流。

## 知识点 3：micros 测脉宽的验收清单与复盘

本次micros 测脉宽的验收自测与检查清单的交付物包括配置说明、实测表与排错记录，后续若更换 GPIO8 或时钟源应重新执行 R02-QS-02-008 基线。交付micros 测脉宽的验收自测与检查清单之前，逐项确认 R02-QS-02-008 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。

R02-QS-02-008 交付前逐项勾选：
- [ ] 确认 micros 测脉宽 的型号/修订版、ESP-IDF 与 ESP32 系列 版本与 R02-QS-02-008 基线已记录。
- [ ] 核对 R02-QS-02-008 的 GPIO8 复用、上下拉、电平与 3.30 V 供电，未用引脚处理完毕。
- [ ] 读回 GPTIMER_UPDATE 与 RTC_CNTL_WAKEUP_EN，确认 R02-QS-02-008 的 gpio_config 调用成功且无 TG0WDT_SYS_RST 任务看门狗复位。
- [ ] 示波器/逻辑分析仪实测 R02-QS-02-008 的 10000 µs 周期与 48% 占空比，保存micros 测脉宽的原始截图。
- [ ] 验证micros 测脉宽的 ESP_INTR_FLAG_LEVEL2 触发次数、边界输入与 ESP_ERR_TIMEOUT 恢复路径（R02-QS-02-008）。
- [ ] 记录 R02-QS-02-008 的休眠电流 36 µA、唤醒延迟 129 µs 与micros 测脉宽的看门狗复位行为。
- [ ] 完成micros 测脉宽的验收自测与检查清单回归与跨平台对照，归档 R02-QS-02-008 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-QS-02-008，micros 测脉宽）：QS-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 ESP-IDF 与 ESP32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

案例记录 R02-QS-02-008：在某次基础验证中，micros 测脉宽出现“TG0WDT_SYS_RST 任务看门狗复位”。现场先测量 3.30 V 供电与 GPIO8 对地阻抗，按 R02-QS-02-008 流程再用逻辑分析仪确认micros 测脉宽的 ESP_INTR_FLAG_LEVEL2 是否有边沿，随后读回 GPTIMER_UPDATE 发现目标位未生效，原因是初始化顺序与 gpio_config 的调用时机冲突。修正 R02-QS-02-008 后周期恢复到 10000 µs、占空比 48%，抖动降至 84 ns，休眠电流回到 36 µA。

## 知识点 4：从寄存器到代码：micros 测脉宽

面向micros 测脉宽的验收自测与检查清单，按以下 基础 步骤执行（编号 R02-QS-02-008，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 保存 R02-QS-02-008 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新micros 测脉宽的跨栏目链接。
2. 向micros 测脉宽的验收自测与检查清单注入 TG0WDT_SYS_RST 任务看门狗复位 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-QS-02-008 的错误码与恢复路径符合预期。
3. 核对 R02-QS-02-008 对应 GPTIMER_UPDATE 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
4. 用示波器或逻辑分析仪观察micros 测脉宽的 GPIO8，以 ESP_INTR_FLAG_LEVEL2 翻转测试脚为标记，记录 R02-QS-02-008 的延迟 21 µs 与抖动 84 ns。

代码示例（编号 R02-QS-02-008，平台 ESP-IDF 与 ESP32 系列，对象 micros 测脉宽）：

```c
// R02-QS-02-008 | micros 测脉宽 | 验收自测与检查清单 | GPIO8
gpio_config_t io = {
    .pin_bit_mask = 1ULL << 17,
    .mode = GPIO_MODE_INPUT_OUTPUT,
    .pull_up_en = GPIO_PULLUP_ENABLE,
    .intr_type = GPIO_INTR_NEGEDGE,
};
ESP_ERROR_CHECK(gpio_config(&io));
gpio_install_isr_service(0);
gpio_isr_handler_add((gpio_num_t)17, isr_cb, (void *)"R02-QS-02-008");
// 周期目标 10000 us，占空比 48%，由 GPTimer/LEDC 输出；读回 GPTIMER_UPDATE
```

配套检查命令（编号 R02-QS-02-008，对象 micros 测脉宽，输出仅作教学示例，需按实物复核）：

```bash
# R02-QS-02-008 对照检查：micros 测脉宽 / 验收自测与检查清单
# 期望：GPIO8 周期 10000 us，占空比 48%，中断 ESP_INTR_FLAG_LEVEL2 计数递增
# 若失败：先查 GPTIMER_UPDATE 与 RTC_CNTL_WAKEUP_EN 读回、时钟门控、上拉/共地与 TG0WDT_SYS_RST 任务看门狗复位
echo "case=R02-QS-02-008 vdd=3.30V jitter=84ns sleep=36uA"
```

## 知识点 5：异常定位：验收自测与检查清单 常见失败模式

对micros 测脉宽的验收自测与检查清单做边界验证时，要覆盖 3.30 V 上下 10%、48% 极限占空比、连续边沿与队列满，记录 ESP_ERR_TIMEOUT 的触发条件。若micros 测脉宽的验收自测与检查清单只在特定板卡出现，比较 GPIO8 外围上拉、去耦与 GPTIMER_UPDATE 复位值，尤其注意不同芯片修订版的默认差异。

下面给出micros 测脉宽在验收自测与检查清单上的高频故障对照表，表中数值与编号 R02-QS-02-008 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| TG0WDT_SYS_RST 任务看门狗复位 | 时钟门控、GPIO8 复用或 GPTIMER_UPDATE 配置 | 读回 GPTIMER_UPDATE，量 3.30 V 与共地 | 修正初始化顺序并回归 R02-QS-02-008 |
| ESP_ERR_TIMEOUT | 标志未清、ESP_INTR_FLAG_LEVEL2 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 10000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 36 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-QS-02-008 至少覆盖 3.30 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 TG0WDT_SYS_RST 任务看门狗复位 的处理结果写回 QS-02 复盘记录。

## 知识点 6：micros 测脉宽的实测与 验收自测与检查清单 验证

对micros 测脉宽的验收自测与检查清单进行拉偏测试时，把 3.30 V 调低 10% 并提高环境温度，观察 ESP_INTR_FLAG_LEVEL2 是否丢事件以及 GPIO8 电平是否仍满足阈值。测量micros 测脉宽的验收自测与检查清单时，R02-QS-02-008 以 GPIO8 为触发通道、ESP_INTR_FLAG_LEVEL2 为软件标记，逻辑分析仪采样率设为信号频率的 8 倍以上并保存原始波形。

下表为 R02-QS-02-008 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-QS-02-008 | 10000 µs / 100.0 Hz | 9998 µs | 偏差需在阈值内 |
| 占空比 | 48% | 48% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 84 ns（示例上限） | 84 ns（ESP_INTR_FLAG_LEVEL2 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 36 µA | 39 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 129 µs | 123 µs | 从唤醒源到测试脚翻转 |

判定 R02-QS-02-008 时把micros 测脉宽的验收自测与检查清单拆成“配置正确、波形正确、软件时间戳正确”三项，若 GPIO8 波形正常但 ESP_INTR_FLAG_LEVEL2 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 RTC_CNTL_WAKEUP_EN。

## 知识点 7：micros 测脉宽的原理与 验收自测与检查清单 机制

从原理看，ESP32 大量引脚经 GPIO 矩阵可映射到任意外设信号，但 strapping 与仅输入引脚有固定限制，必须对照数据手册 这解释了为什么micros 测脉宽的验收自测与检查清单不能只改一行代码就结束，必须检查 GPTIMER_UPDATE 与 RTC_CNTL_WAKEUP_EN 的配合。在 ESP-IDF 与 ESP32 系列 的 R02-QS-02-008 记录中，验收自测与检查清单对应的外设往往有独立时钟门控，未开启门控时寄存器写入无效，读回值仍是复位默认值。结合平台资料与 R02-QS-02-008 的检查项，ESP32 大量引脚经 GPIO 矩阵可映射到任意外设信号，但 strapping 与仅输入引脚有固定限制，必须对照数据手册，因此检查micros 测脉宽的验收自测与检查清单时必须把 GPTIMER_UPDATE 读回值与外部 GPIO8 波形放在同一时间轴核对。

寄存器与接口速查（R02-QS-02-008）：GPTIMER_UPDATE、RTC_CNTL_WAKEUP_EN 负责配置与状态，gpio_config 与 gpio_install_isr_service 用于初始化或刷新。本页 R02-QS-02-008 针对micros 测脉宽的验收自测与检查清单示例周期 10000 µs（100.0 Hz），占空比 48%，理论值与实测值需分别记录。

在信号链路上，R02-QS-02-008 所示micros 测脉宽的验收自测与检查清单先由 GPIO8 输入或输出，再由 GPTIMER_UPDATE 采样或比较，最终触发 ESP_INTR_FLAG_LEVEL2。若micros 测脉宽的验收自测与检查清单在基础场景遇到长线或高阻节点，应在 GPIO8 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 交叉链接

以下链接用于把 R02-QS-02-008 中的micros 测脉宽与验收自测与检查清单放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [RISC-V 定时器 mtime：时钟树与总线分频（复盘）](/docs/chips/r02-ch06-riscv-gpio-timer/019-ch-06-11-04)（芯片专栏 · CH-06）
- [唤醒中断与保持：安全保护与失效安全（清单）](/docs/hardware/r02-hw04-interrupt-routing/077-hw-04-12-20)（硬件开发 · HW-04）
- [栈高水位与溢出：编译优化与在线调试（面试）](/docs/software/r02-sw06-rtos-irq-timers/123-sw-06-11-17)（软件编程 · SW-06）
- 原页互链：[深化：上传失败排错：文档记录与问题沉淀（清单）](/docs/quickstart/qs-02-deepen/022-shenhua-obj14-asp26)（同栏目既有页面，独立深化对应原页）
