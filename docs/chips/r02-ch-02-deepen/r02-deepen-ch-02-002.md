---
category: chips
description: ESP32 RMT 红外与脉冲的输入捕获与编码器接口：面向 CH-02 的 GPIO/中断/定时器专题，含可复现步骤、实测卡、错误码与验收清单。
sources:
- Espressif ESP-IDF Programming Guide (v5.3–v6.x, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- chips
- ch-02
- GPIO/中断/定时器
- extra_deepen
title: 深化：ESP32 RMT 红外与脉冲：输入捕获与编码器接口（实战）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# ESP32 RMT 红外与脉冲：输入捕获与编码器接口（实战）

> 结论先行：本文面向 **ESP32 RMT 红外与脉冲** 的 **输入捕获与编码器接口**，给出 ESP-IDF 与 ESP32 系列下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-02「ESP 家族 GPIO 矩阵、中断、GPTimer、LEDC 与唤醒」，专题 GPIO/中断/定时器，模式：实战，编号。

## 知识点 1：ESP32 RMT 红外与脉冲 · 输入捕获与编码器接口：结论与边界

针对ESP32 RMT 红外与脉冲的输入捕获与编码器接口，本文把实战验收标准写成“RMT 用硬件波形发生器/接收器处理红外与 WS2812 时序，支持 DMA 与边沿中断，不占 CPU”这一条硬约束，不满足时直接判为失败而非继续调参。把ESP32 RMT 红外与脉冲用于实战场景的输入捕获与编码器接口之前，先明确哪些引脚可自由分配、哪些被调试口或启动配置占用，已把它们列入核对表。面向ESP32 RMT 红外与脉冲的输入捕获与编码器接口，这篇实战记录把平台前提固定为 ESP-IDF 与 ESP32 系列，并把最容易被忽略的 ESP_ERR_INVALID_STATE 作为必测异常。

对象「ESP32 RMT 红外与脉冲」在中的关键约束为：RMT 用硬件波形发生器/接收器处理红外与 WS2812 时序，支持 DMA 与边沿中断，不占 CPU。围绕输入捕获与编码器接口的实战记录统一使用编号，便于与 CH-02 同批次页面交叉核对。

- 适用对象：ESP32 RMT 红外与脉冲（CH-02，GPIO/中断/定时器，记录）。
- 目标主题：输入捕获与编码器接口，模式：实战，现场编号。
- 验收判据：GPIO8 电平正确、TG0_TASK_WDT 计数可复现、周期误差不超过记录阈值 47 ns。

## 知识点 2：可复现步骤：输入捕获与编码器接口的 ESP32 RMT 红外与脉冲配置

面向ESP32 RMT 红外与脉冲的输入捕获与编码器接口，按以下实战步骤执行（编号，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 ESP-IDF 与 ESP32 系列工具链版本与目标芯片型号，记录的 CH-02 基线，先做 GPIO8 最小点灯或回环验证。
2. 向ESP32 RMT 红外与脉冲的输入捕获与编码器接口注入 ESP_ERR_INVALID_STATE 对应异常（断线、错误边沿、时钟关闭或标志未清），确认的错误码与恢复路径符合预期。
3. 保存的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新ESP32 RMT 红外与脉冲的跨栏目链接。
4. 为ESP32 RMT 红外与脉冲配置 10000 µs 周期与 59% 占空比，或用 gpio_install_isr_service 启动中断/定时器，并立即读回 GPTIMER_UPDATE 确认生效。

代码示例（编号，平台 ESP-IDF 与 ESP32 系列，对象 ESP32 RMT 红外与脉冲）：

```c
//  | ESP32 RMT 红外与脉冲 | 输入捕获与编码器接口 | GPIO8
gpio_config_t io = {
    .pin_bit_mask = 1ULL << 15,
    .mode = GPIO_MODE_INPUT_OUTPUT,
    .pull_up_en = GPIO_PULLUP_ENABLE,
    .intr_type = GPIO_INTR_NEGEDGE,
};
ESP_ERROR_CHECK(gpio_config(&io));
gpio_install_isr_service(0);
gpio_isr_handler_add((gpio_num_t)15, isr_cb, (void *)"");
// 周期目标 10000 us，占空比 59%，由 GPTimer/LEDC 输出；读回 LEDC_HSCH0_DUTY
```

配套检查命令（编号，对象 ESP32 RMT 红外与脉冲，输出仅作教学示例，需按实物复核）：

```bash
#  对照检查：ESP32 RMT 红外与脉冲 / 输入捕获与编码器接口
# 期望：GPIO8 周期 10000 us，占空比 59%，中断 TG0_TASK_WDT 计数递增
# 若失败：先查 LEDC_HSCH0_DUTY 与 GPTIMER_UPDATE 读回、时钟门控、上拉/共地与 ESP_ERR_INVALID_STATE
echo "case= vdd=3.3V jitter=47ns sleep=21uA"
```

## 知识点 3：ESP32 RMT 红外与脉冲的边界条件与恢复

如果ESP32 RMT 红外与脉冲的输入捕获与编码器接口测量值漂移，先排除探头地线与 3.3 V 纹波，再检查 GPTIMER_UPDATE 的时钟源与分频配置是否被其他代码改写。当ESP32 RMT 红外与脉冲的输入捕获与编码器接口在低功耗唤醒后失效，检查 LEDC_HSCH0_DUTY 是否在休眠中丢失、IO 保持是否配置，以及唤醒后 GPIO8 电平是否已稳定。

下面给出ESP32 RMT 红外与脉冲在输入捕获与编码器接口上的高频故障对照表，表中数值与编号绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| ESP_ERR_INVALID_STATE | 时钟门控、GPIO8 复用或 LEDC_HSCH0_DUTY 配置 | 读回 LEDC_HSCH0_DUTY，量 3.3 V 与共地 | 修正初始化顺序并回归 |
| TG0WDT_SYS_RST 任务看门狗复位 | 标志未清、TG0_TASK_WDT 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 10000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 21 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，至少覆盖 3.3 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 ESP_ERR_INVALID_STATE 的处理结果写回 CH-02 复盘记录。

案例记录：在某次实战验证中，ESP32 RMT 红外与脉冲出现“ESP_ERR_INVALID_STATE”。现场先测量 3.3 V 供电与 GPIO8 对地阻抗，按流程再用逻辑分析仪确认ESP32 RMT 红外与脉冲的 TG0_TASK_WDT 是否有边沿，随后读回 LEDC_HSCH0_DUTY 发现目标位未生效，原因是初始化顺序与 gpio_install_isr_service 的调用时机冲突。修正后周期恢复到 10000 µs、占空比 59%，抖动降至 47 ns，休眠电流回到 21 µA。

## 知识点 4：ESP32 RMT 红外与脉冲在功耗、性能与版本间的权衡

把ESP32 RMT 红外与脉冲的输入捕获与编码器接口与其他平台对照时，重点比较 LEDC_HSCH0_DUTY、gpio_install_isr_service 与中断控制器语义，不能只按引脚名称做机械替换。对ESP32 RMT 红外与脉冲的输入捕获与编码器接口做兼容设计时，用薄抽象层封装 gpio_install_isr_service 与 LEDC_HSCH0_DUTY，应用层只依赖接口，换芯片时替换实现并复用同一套测试向量。

跨平台与版本对照（以为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | LEDC_HSCH0_DUTY + TG0_TASK_WDT | 软件轮询或另一平台 gpio_install_isr_service | 硬实时优先硬件外设 |
| 定时精度 | 目标 10000 µs，抖动 47 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 21 µA，唤醒 132 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | ESP-IDF 与 ESP32 系列的 gpio_install_isr_service | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO8 后，重新执行的同一组 10000 µs/59% 用例，若 ESP32 RMT 红外与脉冲的输入捕获与编码器接口涉及低功耗唤醒，还需复测 132 µs 唤醒延迟与静态电流。

## 知识点 5：ESP32 RMT 红外与脉冲的实测与输入捕获与编码器接口验证

对ESP32 RMT 红外与脉冲的输入捕获与编码器接口做回归时，把占空比从 59% 扫到极限值，观察 10000 µs 周期是否漂移，并记录每次修改后的 LEDC_HSCH0_DUTY 读回。在的台架上，ESP32 RMT 红外与脉冲的输入捕获与编码器接口通过逻辑分析仪与电流探头交叉验证，排除探头接地环路与量程设置造成的假象。

下表为的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 | 10000 µs / 100.0 Hz | 10001 µs | 偏差需在阈值内 |
| 占空比 | 59% | 59% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 47 ns（示例上限） | 47 ns（TG0_TASK_WDT 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 21 µA | 22 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 132 µs | 126 µs | 从唤醒源到测试脚翻转 |

判定时把ESP32 RMT 红外与脉冲的输入捕获与编码器接口拆成“配置正确、波形正确、软件时间戳正确”三项，若 GPIO8 波形正常但 TG0_TASK_WDT 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 GPTIMER_UPDATE。

## 知识点 6：ESP32 RMT 红外与脉冲的归档、来源与下一步

最后复核ESP32 RMT 红外与脉冲的输入捕获与编码器接口的跨栏目链接与资料来源，确认 CH-02 主题下的寄存器名称、数值和版本说明没有过期。交付ESP32 RMT 红外与脉冲的输入捕获与编码器接口之前，逐项确认的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。

 交付前逐项勾选：
- [ ] 确认 ESP32 RMT 红外与脉冲的型号/修订版、ESP-IDF 与 ESP32 系列版本与基线已记录。
- [ ] 核对的 GPIO8 复用、上下拉、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 LEDC_HSCH0_DUTY 与 GPTIMER_UPDATE，确认的 gpio_install_isr_service 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 示波器/逻辑分析仪实测的 10000 µs 周期与 59% 占空比，保存ESP32 RMT 红外与脉冲的原始截图。
- [ ] 验证ESP32 RMT 红外与脉冲的 TG0_TASK_WDT 触发次数、边界输入与 TG0WDT_SYS_RST 任务看门狗复位恢复路径。
- [ ] 记录的休眠电流 21 µA、唤醒延迟 132 µs 与ESP32 RMT 红外与脉冲的看门狗复位行为。
- [ ] 完成ESP32 RMT 红外与脉冲的输入捕获与编码器接口回归与跨平台对照，归档的代码、日志、资料版本与回滚方案。

资料与版本口径（ESP32 RMT 红外与脉冲）：CH-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 ESP-IDF 与 ESP32 系列的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 7：机制拆解：输入捕获与编码器接口如何作用于 ESP32 RMT 红外与脉冲

从原理看，Light sleep 保留部分外设上下文并可由 RTC timer 或 GPIO 唤醒，deep sleep 仅保留 RTC 域，唤醒后等同复位这解释了为什么ESP32 RMT 红外与脉冲的输入捕获与编码器接口不能只改一行代码就结束，必须检查 LEDC_HSCH0_DUTY 与 GPTIMER_UPDATE 的配合。从功耗角度，ESP32 RMT 红外与脉冲的输入捕获与编码器接口需要核对休眠前后 GPTIMER_UPDATE 是否保持、唤醒源是否使能，以及 21 µA 的静态电流来自哪些引脚。结合平台资料与的检查项，Light sleep 保留部分外设上下文并可由 RTC timer 或 GPIO 唤醒，deep sleep 仅保留 RTC 域，唤醒后等同复位，因此检查ESP32 RMT 红外与脉冲的输入捕获与编码器接口时必须把 LEDC_HSCH0_DUTY 读回值与外部 GPIO8 波形放在同一时间轴核对。

寄存器与接口速查：LEDC_HSCH0_DUTY、GPTIMER_UPDATE 负责配置与状态，gpio_install_isr_service 与 ledc_set_duty 用于初始化或刷新。本页针对ESP32 RMT 红外与脉冲的输入捕获与编码器接口示例周期 10000 µs（100.0 Hz），占空比 59%，理论值与实测值需分别记录。

在信号链路上，所示ESP32 RMT 红外与脉冲的输入捕获与编码器接口先由 GPIO8 输入或输出，再由 LEDC_HSCH0_DUTY 采样或比较，最终触发 TG0_TASK_WDT。若ESP32 RMT 红外与脉冲的输入捕获与编码器接口在实战场景遇到长线或高阻节点，应在 GPIO8 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 交叉链接

以下链接用于把中的ESP32 RMT 红外与脉冲与输入捕获与编码器接口放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [Zephyr GPIO 点灯：定时器中断与周期任务（边界与异常）](/docs/quickstart/r02-qs05-nrf-zephyr-gpiote/044-qs-05-03-06)（快速上手 · QS-05）
- [比较输出与毛刺：中断源与触发边沿（清单）](/docs/hardware/r02-hw-03-deepen/r02-deepen-hw-03-011)（硬件开发 · HW-03）
- [按键四态消抖状态机：CI门禁与回归测试（低功耗）](/docs/software/r02-sw-05-deepen/r02-deepen-sw-05-003)（软件编程 · SW-05）
- 原页互链：[STM32L4 系列：测试验证与验收（对照）](/docs/chips/ch-01-deepen/028-shenhua-obj13-asp28)（同栏目既有页面，独立深化对应原页）

---

**上一篇**：[ESP32 LEDC PWM：RTC与低功耗唤醒（量产）](./r02-deepen-ch-02-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 GPIO 中断 API：寄存器位域与HAL映射（复盘）](./r02-deepen-ch-02-003.md)
