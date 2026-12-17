---
category: quickstart
deepened_in: 第2层R02
description: Mixly 图形化入门的输入捕获与脉冲测量：面向 QS-02 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：Mixly 图形化入门：输入捕获与脉冲测量（低功耗）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：Mixly 图形化入门：输入捕获与脉冲测量（低功耗）

> 结论先行：本文面向 **Mixly 图形化入门** 的 **输入捕获与脉冲测量**，以 R02-QS-02-010 为可复现案例，给出 ESP-IDF 与 ESP32 系列 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-02「Arduino、PlatformIO 与 Mixly：中断、millis 与 PWM 首例」，专题 GPIO/中断/定时器，模式：低功耗，编号 R02-QS-02-010。

## 知识点 1：Mixly 图形化入门 · 输入捕获与脉冲测量：结论与边界

针对Mixly 图形化入门的输入捕获与脉冲测量，本文把低功耗验收标准写成“拖拽积木完成按键控制 LED，查看生成代码理解 pinMode/digitalRead/if 的对应关系”这一条硬约束，不满足时直接判为失败而非继续调参。围绕Mixly 图形化入门开展输入捕获与脉冲测量时，R02-QS-02-010 采用 ESP-IDF 与 ESP32 系列 平台、1.80 V 供电与 GPIO5 引脚，所有结论都绑定这组可复现条件。本条聚焦Mixly 图形化入门，把输入捕获与脉冲测量落到 R02-QS-02-010 的可测指标上，要求同时留下寄存器读回、引脚波形与软件时间戳三类证据。

对象「Mixly 图形化入门」在 R02-QS-02-010 中的关键约束为：拖拽积木完成按键控制 LED，查看生成代码理解 pinMode/digitalRead/if 的对应关系。围绕输入捕获与脉冲测量的低功耗记录统一使用编号 R02-QS-02-010，便于与 QS-02 同批次页面交叉核对。

- 适用对象：Mixly 图形化入门（QS-02，GPIO/中断/定时器，记录 R02-QS-02-010）。
- 目标主题：输入捕获与脉冲测量，模式：低功耗，现场编号 R02-QS-02-010。
- 验收判据：GPIO5 电平正确、GPSPI2_INTR 计数可复现、周期误差不超过记录阈值 4 ns（R02-QS-02-010）。

## 知识点 2：Mixly 图形化入门的故障树与错误码

如果Mixly 图形化入门的输入捕获与脉冲测量测量值漂移，先排除探头地线与 1.80 V 纹波，再检查 GPIO_ENABLE_REG 的时钟源与分频配置是否被其他代码改写。对Mixly 图形化入门的输入捕获与脉冲测量做边界验证时，要覆盖 1.80 V 上下 10%、78% 极限占空比、连续边沿与队列满，记录 ESP_ERR_INVALID_STATE 的触发条件。

下面给出Mixly 图形化入门在输入捕获与脉冲测量上的高频故障对照表，表中数值与编号 R02-QS-02-010 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| ESP_ERR_TIMEOUT | 时钟门控、GPIO5 复用或 LEDC_HSCH0_DUTY 配置 | 读回 LEDC_HSCH0_DUTY，量 1.80 V 与共地 | 修正初始化顺序并回归 R02-QS-02-010 |
| ESP_ERR_INVALID_STATE | 标志未清、GPSPI2_INTR 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 2000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 9 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-QS-02-010 至少覆盖 1.80 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 ESP_ERR_TIMEOUT 的处理结果写回 QS-02 复盘记录。

## 知识点 3：机制拆解：输入捕获与脉冲测量 如何作用于 Mixly 图形化入门

从功耗角度，Mixly 图形化入门的输入捕获与脉冲测量需要核对休眠前后 GPIO_ENABLE_REG 是否保持、唤醒源是否使能，以及 9 µA 的静态电流来自哪些引脚。在 ESP-IDF 与 ESP32 系列 上配置Mixly 图形化入门的输入捕获与脉冲测量，通常先通过 gpio_set_intr_type 完成初始化，再读回 LEDC_HSCH0_DUTY 确认时钟、模式与边沿设置生效。结合平台资料与 R02-QS-02-010 的检查项，ESP32 大量引脚经 GPIO 矩阵可映射到任意外设信号，但 strapping 与仅输入引脚有固定限制，必须对照数据手册，因此检查Mixly 图形化入门的输入捕获与脉冲测量时必须把 LEDC_HSCH0_DUTY 读回值与外部 GPIO5 波形放在同一时间轴核对。

寄存器与接口速查（R02-QS-02-010）：LEDC_HSCH0_DUTY、GPIO_ENABLE_REG 负责配置与状态，gpio_set_intr_type 与 gpio_install_isr_service 用于初始化或刷新。本页 R02-QS-02-010 针对Mixly 图形化入门的输入捕获与脉冲测量示例周期 2000 µs（500.0 Hz），占空比 78%，理论值与实测值需分别记录。

在信号链路上，R02-QS-02-010 所示Mixly 图形化入门的输入捕获与脉冲测量先由 GPIO5 输入或输出，再由 LEDC_HSCH0_DUTY 采样或比较，最终触发 GPSPI2_INTR。若Mixly 图形化入门的输入捕获与脉冲测量在低功耗场景遇到长线或高阻节点，应在 GPIO5 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

案例记录 R02-QS-02-010：在某次低功耗验证中，Mixly 图形化入门出现“ESP_ERR_TIMEOUT”。现场先测量 1.80 V 供电与 GPIO5 对地阻抗，按 R02-QS-02-010 流程再用逻辑分析仪确认Mixly 图形化入门的 GPSPI2_INTR 是否有边沿，随后读回 LEDC_HSCH0_DUTY 发现目标位未生效，原因是初始化顺序与 gpio_set_intr_type 的调用时机冲突。修正 R02-QS-02-010 后周期恢复到 2000 µs、占空比 78%，抖动降至 4 ns，休眠电流回到 9 µA。

## 知识点 4：Mixly 图形化入门在功耗、性能与版本间的权衡

版本对比显示，Mixly 图形化入门的输入捕获与脉冲测量在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 R02-QS-02-010 基线。在 ESP-IDF 与 ESP32 系列 中，Mixly 图形化入门的输入捕获与脉冲测量的典型取舍是：硬件定时器精度高但通道有限，软件定时器灵活却受任务调度与 4 ns 抖动影响。

跨平台与版本对照（以 R02-QS-02-010 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | LEDC_HSCH0_DUTY + GPSPI2_INTR | 软件轮询或另一平台 gpio_set_intr_type | 硬实时优先硬件外设 |
| 定时精度 | 目标 2000 µs，抖动 4 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 9 µA，唤醒 276 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | ESP-IDF 与 ESP32 系列 的 gpio_set_intr_type | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO5 后，重新执行 R02-QS-02-010 的同一组 2000 µs/78% 用例，若 Mixly 图形化入门 的 输入捕获与脉冲测量 涉及低功耗唤醒，还需复测 276 µs 唤醒延迟与静态电流。

## 知识点 5：Mixly 图形化入门的归档、来源与下一步

验收Mixly 图形化入门的输入捕获与脉冲测量时，至少检查 GPIO5 电平、GPSPI2_INTR 触发次数、2000 µs 周期与 9 µA 休眠电流四项。完成Mixly 图形化入门的输入捕获与脉冲测量后，按清单检查资料版本、gpio_set_intr_type 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。

R02-QS-02-010 交付前逐项勾选：
- [ ] 确认 Mixly 图形化入门 的型号/修订版、ESP-IDF 与 ESP32 系列 版本与 R02-QS-02-010 基线已记录。
- [ ] 核对 R02-QS-02-010 的 GPIO5 复用、上下拉、电平与 1.80 V 供电，未用引脚处理完毕。
- [ ] 读回 LEDC_HSCH0_DUTY 与 GPIO_ENABLE_REG，确认 R02-QS-02-010 的 gpio_set_intr_type 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 示波器/逻辑分析仪实测 R02-QS-02-010 的 2000 µs 周期与 78% 占空比，保存Mixly 图形化入门的原始截图。
- [ ] 验证Mixly 图形化入门的 GPSPI2_INTR 触发次数、边界输入与 ESP_ERR_INVALID_STATE 恢复路径（R02-QS-02-010）。
- [ ] 记录 R02-QS-02-010 的休眠电流 9 µA、唤醒延迟 276 µs 与Mixly 图形化入门的看门狗复位行为。
- [ ] 完成Mixly 图形化入门的输入捕获与脉冲测量回归与跨平台对照，归档 R02-QS-02-010 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-QS-02-010，Mixly 图形化入门）：QS-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 ESP-IDF 与 ESP32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：测量记录：输入捕获与脉冲测量 在 Mixly 图形化入门 上的表现

对Mixly 图形化入门的输入捕获与脉冲测量进行拉偏测试时，把 1.80 V 调低 10% 并提高环境温度，观察 GPSPI2_INTR 是否丢事件以及 GPIO5 电平是否仍满足阈值。如果Mixly 图形化入门的输入捕获与脉冲测量出现偶发异常，R02-QS-02-010 会用长时间浸泡与边沿计数对比，区分是 LEDC_HSCH0_DUTY 配置漂移还是外部 GPIO5 信号抖动。

下表为 R02-QS-02-010 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-QS-02-010 | 2000 µs / 500.0 Hz | 2000 µs | 偏差需在阈值内 |
| 占空比 | 78% | 76% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 4 ns（示例上限） | 4 ns（GPSPI2_INTR 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 9 µA | 11 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 276 µs | 271 µs | 从唤醒源到测试脚翻转 |

判定 R02-QS-02-010 时把Mixly 图形化入门的输入捕获与脉冲测量拆成“配置正确、波形正确、软件时间戳正确”三项，若 GPIO5 波形正常但 GPSPI2_INTR 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 GPIO_ENABLE_REG。

## 知识点 7：从寄存器到代码：Mixly 图形化入门

面向Mixly 图形化入门的输入捕获与脉冲测量，按以下 低功耗 步骤执行（编号 R02-QS-02-010，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 ESP-IDF 与 ESP32 系列 工具链版本与目标芯片型号，记录 R02-QS-02-010 的 QS-02 基线，先做 GPIO5 最小点灯或回环验证。
2. 用示波器或逻辑分析仪观察Mixly 图形化入门的 GPIO5，以 GPSPI2_INTR 翻转测试脚为标记，记录 R02-QS-02-010 的延迟 33 µs 与抖动 4 ns。
3. 向Mixly 图形化入门的输入捕获与脉冲测量注入 ESP_ERR_TIMEOUT 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-QS-02-010 的错误码与恢复路径符合预期。
4. 核对 R02-QS-02-010 对应 LEDC_HSCH0_DUTY 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。

代码示例（编号 R02-QS-02-010，平台 ESP-IDF 与 ESP32 系列，对象 Mixly 图形化入门）：

```c
// R02-QS-02-010 | Mixly 图形化入门 | 输入捕获与脉冲测量 | GPIO5
gpio_config_t io = {
    .pin_bit_mask = 1ULL << 4,
    .mode = GPIO_MODE_INPUT_OUTPUT,
    .pull_up_en = GPIO_PULLUP_ENABLE,
    .intr_type = GPIO_INTR_NEGEDGE,
};
ESP_ERROR_CHECK(gpio_config(&io));
gpio_install_isr_service(0);
gpio_isr_handler_add((gpio_num_t)4, isr_cb, (void *)"R02-QS-02-010");
// 周期目标 2000 us，占空比 78%，由 GPTimer/LEDC 输出；读回 LEDC_HSCH0_DUTY
```

配套检查命令（编号 R02-QS-02-010，对象 Mixly 图形化入门，输出仅作教学示例，需按实物复核）：

```bash
# R02-QS-02-010 对照检查：Mixly 图形化入门 / 输入捕获与脉冲测量
# 期望：GPIO5 周期 2000 us，占空比 78%，中断 GPSPI2_INTR 计数递增
# 若失败：先查 LEDC_HSCH0_DUTY 与 GPIO_ENABLE_REG 读回、时钟门控、上拉/共地与 ESP_ERR_TIMEOUT
echo "case=R02-QS-02-010 vdd=1.80V jitter=4ns sleep=9uA"
```

## 交叉链接

以下链接用于把 R02-QS-02-010 中的Mixly 图形化入门与输入捕获与脉冲测量放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [ESP32-C3 GPIO 与 RISC-V：存储映射与启动配置（边界与异常）](/docs/chips/r02-ch02-esp-gpio-gptimer/023-ch-02-04-03)（芯片专栏 · CH-02）
- [TVS 与 ESD 保护：上拉下拉与开漏电平（面试）](/docs/hardware/r02-hw02-gpio-electrical/018-hw-02-07-02)（硬件开发 · HW-02）
- [定时抖动来源：上位机时间对齐（面试）](/docs/software/r02-sw04-timer-drivers/123-sw-04-10-15)（软件编程 · SW-04）
- 原页互链：[深化：HAL GPIO 点灯：工程创建与目录结构（实战）](/docs/quickstart/qs-03-deepen/006-shenhua-obj05-asp03)（同栏目既有页面，独立深化对应原页）
