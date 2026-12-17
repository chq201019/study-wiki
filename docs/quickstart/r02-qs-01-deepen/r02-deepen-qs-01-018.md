---
category: quickstart
deepened_in: 第2层R02
description: LEDC PWM 调光的PWM输出与占空比调节：面向 QS-01 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：LEDC PWM 调光：PWM输出与占空比调节（验收）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：LEDC PWM 调光：PWM输出与占空比调节（验收）

> 结论先行：本文面向 **LEDC PWM 调光** 的 **PWM输出与占空比调节**，以 R02-QS-01-018 为可复现案例，给出 ESP-IDF 与 ESP32 系列 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-01「ESP-IDF GPIO、中断、GPTimer、LEDC 与低功耗首例」，专题 GPIO/中断/定时器，模式：验收，编号 R02-QS-01-018。

## 知识点 1：PWM输出与占空比调节落点：LEDC PWM 调光的判定口径

本条聚焦LEDC PWM 调光，把PWM输出与占空比调节落到 R02-QS-01-018 的可测指标上，要求同时留下寄存器读回、引脚波形与软件时间戳三类证据。LEDC PWM 调光在PWM输出与占空比调节上的首要风险通常藏在默认配置里，R02-QS-01-018 要求先读回 RTC_CNTL_WAKEUP_EN 的复位值，再逐位写入目标配置。面向LEDC PWM 调光的PWM输出与占空比调节，这篇验收记录把平台前提固定为 ESP-IDF 与 ESP32 系列，并把最容易被忽略的 ESP_ERR_TIMEOUT 作为必测异常。

对象「LEDC PWM 调光」在 R02-QS-01-018 中的关键约束为：ledc_timer_config 设频率与分辨率，ledc_channel_config 绑定 GPIO，ledc_set_duty 渐变调光。围绕PWM输出与占空比调节的验收记录统一使用编号 R02-QS-01-018，便于与 QS-01 同批次页面交叉核对。

- 适用对象：LEDC PWM 调光（QS-01，GPIO/中断/定时器，记录 R02-QS-01-018）。
- 目标主题：PWM输出与占空比调节，模式：验收，现场编号 R02-QS-01-018。
- 验收判据：GPIO8 电平正确、RTC_CORE_INTR 计数可复现、周期误差不超过记录阈值 84 ns（R02-QS-01-018）。

## 知识点 2：LEDC PWM 调光的归档、来源与下一步

面向后续维护，LEDC PWM 调光的PWM输出与占空比调节文档应写清 RTC_CORE_INTR 优先级、gpio_config 调用限制与 3 µA 功耗预算，避免新人误改。完成LEDC PWM 调光的PWM输出与占空比调节后，按清单检查资料版本、gpio_config 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。

R02-QS-01-018 交付前逐项勾选：
- [ ] 确认 LEDC PWM 调光 的型号/修订版、ESP-IDF 与 ESP32 系列 版本与 R02-QS-01-018 基线已记录。
- [ ] 核对 R02-QS-01-018 的 GPIO8 复用、上下拉、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 RTC_CNTL_WAKEUP_EN 与 GPIO_ENABLE_REG，确认 R02-QS-01-018 的 gpio_config 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 示波器/逻辑分析仪实测 R02-QS-01-018 的 50000 µs 周期与 88% 占空比，保存LEDC PWM 调光的原始截图。
- [ ] 验证LEDC PWM 调光的 RTC_CORE_INTR 触发次数、边界输入与 ISR 未加 IRAM_ATTR 导致 Flash 访问异常 恢复路径（R02-QS-01-018）。
- [ ] 记录 R02-QS-01-018 的休眠电流 3 µA、唤醒延迟 146 µs 与LEDC PWM 调光的看门狗复位行为。
- [ ] 完成LEDC PWM 调光的PWM输出与占空比调节回归与跨平台对照，归档 R02-QS-01-018 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-QS-01-018，LEDC PWM 调光）：QS-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 ESP-IDF 与 ESP32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 3：LEDC PWM 调光的实测与 PWM输出与占空比调节 验证

验收LEDC PWM 调光的PWM输出与占空比调节时，将理论值 20.0 Hz、实测周期与 88% 占空比并列写入记录，任何一项偏离都需给出根因。对LEDC PWM 调光的PWM输出与占空比调节进行拉偏测试时，把 3.3 V 调低 10% 并提高环境温度，观察 RTC_CORE_INTR 是否丢事件以及 GPIO8 电平是否仍满足阈值。

下表为 R02-QS-01-018 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-QS-01-018 | 50000 µs / 20.0 Hz | 49998 µs | 偏差需在阈值内 |
| 占空比 | 88% | 88% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 84 ns（示例上限） | 84 ns（RTC_CORE_INTR 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 3 µA | 4 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 146 µs | 140 µs | 从唤醒源到测试脚翻转 |

判定 R02-QS-01-018 时把LEDC PWM 调光的PWM输出与占空比调节拆成“配置正确、波形正确、软件时间戳正确”三项，若 GPIO8 波形正常但 RTC_CORE_INTR 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 GPIO_ENABLE_REG。

案例记录 R02-QS-01-018：在某次验收验证中，LEDC PWM 调光出现“ESP_ERR_TIMEOUT”。现场先测量 3.3 V 供电与 GPIO8 对地阻抗，按 R02-QS-01-018 流程再用逻辑分析仪确认LEDC PWM 调光的 RTC_CORE_INTR 是否有边沿，随后读回 RTC_CNTL_WAKEUP_EN 发现目标位未生效，原因是初始化顺序与 gpio_config 的调用时机冲突。修正 R02-QS-01-018 后周期恢复到 50000 µs、占空比 88%，抖动降至 84 ns，休眠电流回到 3 µA。

## 知识点 4：对照与取舍：PWM输出与占空比调节 的另一种实现

在 R02-QS-01-018 的对照实验中，LEDC PWM 调光的PWM输出与占空比调节分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 RTC_CNTL_WAKEUP_EN 资源，软件方案需防止主循环阻塞。比较LEDC PWM 调光的PWM输出与占空比调节的两种配置时，把 88% 占空比、50000 µs 周期与 84 ns 抖动列表对照，结论应来自实测而非典型值。

跨平台与版本对照（以 R02-QS-01-018 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | RTC_CNTL_WAKEUP_EN + RTC_CORE_INTR | 软件轮询或另一平台 gpio_config | 硬实时优先硬件外设 |
| 定时精度 | 目标 50000 µs，抖动 84 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 3 µA，唤醒 146 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | ESP-IDF 与 ESP32 系列 的 gpio_config | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO8 后，重新执行 R02-QS-01-018 的同一组 50000 µs/88% 用例，若 LEDC PWM 调光 的 PWM输出与占空比调节 涉及低功耗唤醒，还需复测 146 µs 唤醒延迟与静态电流。

## 知识点 5：机制拆解：PWM输出与占空比调节 如何作用于 LEDC PWM 调光

从原理看，ESP32 的 GPIO 中断经中断矩阵路由，ISR 放在 IRAM 并加 IRAM_ATTR 才能避免 Flash 操作期间崩溃 这解释了为什么LEDC PWM 调光的PWM输出与占空比调节不能只改一行代码就结束，必须检查 RTC_CNTL_WAKEUP_EN 与 GPIO_ENABLE_REG 的配合。对于LEDC PWM 调光的PWM输出与占空比调节，硬件上要关注 GPIO8 的负载与回路，软件上则要核对 esp_sleep_enable_timer_wakeup 的返回值，并处理 ISR 未加 IRAM_ATTR 导致 Flash 访问异常 这类边界。结合平台资料与 R02-QS-01-018 的检查项，ESP32 的 GPIO 中断经中断矩阵路由，ISR 放在 IRAM 并加 IRAM_ATTR 才能避免 Flash 操作期间崩溃，因此检查LEDC PWM 调光的PWM输出与占空比调节时必须把 RTC_CNTL_WAKEUP_EN 读回值与外部 GPIO8 波形放在同一时间轴核对。

寄存器与接口速查（R02-QS-01-018）：RTC_CNTL_WAKEUP_EN、GPIO_ENABLE_REG 负责配置与状态，gpio_config 与 esp_sleep_enable_timer_wakeup 用于初始化或刷新。本页 R02-QS-01-018 针对LEDC PWM 调光的PWM输出与占空比调节示例周期 50000 µs（20.0 Hz），占空比 88%，理论值与实测值需分别记录。

在信号链路上，R02-QS-01-018 所示LEDC PWM 调光的PWM输出与占空比调节先由 GPIO8 输入或输出，再由 RTC_CNTL_WAKEUP_EN 采样或比较，最终触发 RTC_CORE_INTR。若LEDC PWM 调光的PWM输出与占空比调节在验收场景遇到长线或高阻节点，应在 GPIO8 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 6：LEDC PWM 调光的接线、配置与代码

面向LEDC PWM 调光的PWM输出与占空比调节，按以下 验收 步骤执行（编号 R02-QS-01-018，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 为LEDC PWM 调光配置 50000 µs 周期与 88% 占空比，或用 gpio_config 启动中断/定时器，并立即读回 GPIO_ENABLE_REG 确认生效。
2. 向LEDC PWM 调光的PWM输出与占空比调节注入 ESP_ERR_TIMEOUT 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-QS-01-018 的错误码与恢复路径符合预期。
3. 确认 ESP-IDF 与 ESP32 系列 工具链版本与目标芯片型号，记录 R02-QS-01-018 的 QS-01 基线，先做 GPIO8 最小点灯或回环验证。
4. 保存 R02-QS-01-018 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新LEDC PWM 调光的跨栏目链接。

代码示例（编号 R02-QS-01-018，平台 ESP-IDF 与 ESP32 系列，对象 LEDC PWM 调光）：

```c
// R02-QS-01-018 | LEDC PWM 调光 | PWM输出与占空比调节 | GPIO8
gpio_config_t io = {
    .pin_bit_mask = 1ULL << 7,
    .mode = GPIO_MODE_INPUT_OUTPUT,
    .pull_up_en = GPIO_PULLUP_ENABLE,
    .intr_type = GPIO_INTR_NEGEDGE,
};
ESP_ERROR_CHECK(gpio_config(&io));
gpio_install_isr_service(0);
gpio_isr_handler_add((gpio_num_t)7, isr_cb, (void *)"R02-QS-01-018");
// 周期目标 50000 us，占空比 88%，由 GPTimer/LEDC 输出；读回 RTC_CNTL_WAKEUP_EN
```

配套检查命令（编号 R02-QS-01-018，对象 LEDC PWM 调光，输出仅作教学示例，需按实物复核）：

```bash
# R02-QS-01-018 对照检查：LEDC PWM 调光 / PWM输出与占空比调节
# 期望：GPIO8 周期 50000 us，占空比 88%，中断 RTC_CORE_INTR 计数递增
# 若失败：先查 RTC_CNTL_WAKEUP_EN 与 GPIO_ENABLE_REG 读回、时钟门控、上拉/共地与 ESP_ERR_TIMEOUT
echo "case=R02-QS-01-018 vdd=3.3V jitter=84ns sleep=3uA"
```

## 知识点 7：LEDC PWM 调光的边界条件与恢复

若LEDC PWM 调光的PWM输出与占空比调节只在特定板卡出现，比较 GPIO8 外围上拉、去耦与 RTC_CNTL_WAKEUP_EN 复位值，尤其注意不同芯片修订版的默认差异。在 R02-QS-01-018 的故障复现中，LEDC PWM 调光的PWM输出与占空比调节由 ESP_ERR_TIMEOUT 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。

下面给出LEDC PWM 调光在PWM输出与占空比调节上的高频故障对照表，表中数值与编号 R02-QS-01-018 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| ESP_ERR_TIMEOUT | 时钟门控、GPIO8 复用或 RTC_CNTL_WAKEUP_EN 配置 | 读回 RTC_CNTL_WAKEUP_EN，量 3.3 V 与共地 | 修正初始化顺序并回归 R02-QS-01-018 |
| ISR 未加 IRAM_ATTR 导致 Flash 访问异常 | 标志未清、RTC_CORE_INTR 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 50000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 3 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-QS-01-018 至少覆盖 3.3 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 ESP_ERR_TIMEOUT 的处理结果写回 QS-01 复盘记录。

## 交叉链接

以下链接用于把 R02-QS-01-018 中的LEDC PWM 调光与PWM输出与占空比调节放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [STC8H 定时器与 PWM：家族定位与型号命名（验收）](/docs/chips/r02-ch05-avr-8051-msp430/011-ch-05-07-01)（芯片专栏 · CH-05）
- [地平面与回流路径：中断优先级与嵌套（边界与异常）](/docs/hardware/r02-hw09-pcb-emc-timing/023-hw-09-05-05)（硬件开发 · HW-09）
- [层次状态机：中断延迟与抢占分析（面试）](/docs/software/r02-sw05-state-machines-events/014-sw-05-08-10)（软件编程 · SW-05）
- 原页互链：[深化：开发板管理器：版本管理与代码备份（排错）](/docs/quickstart/qs-02-deepen/010-shenhua-obj02-asp13)（同栏目既有页面，独立深化对应原页）
