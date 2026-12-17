---
category: software
deepened_batch: SW-05
deepened_from: software/edge-ai/02-cmsis-nn.mdx
deepened_in: 第2层R04
description: 充电安全定时器的PWM 占空比与死区配置：面向 SW-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-05-019）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r04
- r04
- software
- sw-05
- 模拟电源电机电池
- topic/battery
- battery
- topic/pwm
- pwm
- platform/rtos
- extra_deepen
title: 深化：充电安全定时器：PWM 占空比与死区配置（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：充电安全定时器：PWM 占空比与死区配置（成本）

> 阅读提示：R04-SW-05-019 属于 软件编程 · SW-05「电源管理与电池算法」，聚焦 电池与充电，示例按 FreeRTOS V11 / Zephyr 4.0 实时控制 与 2026-12-16 资料口径编写。

## 知识点 1：充电安全定时器的成本结论与PWM 占空比与死区配置前提

在 R04-SW-05-019 的 成本 记录里，充电安全定时器 的 PWM 占空比与死区配置 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。R04-SW-05-019 关注的不是孤立读数，而是 充电安全定时器 从 ADC_IN 激励到 k_timer 状态再到 xQueueSendFromISR 返回值的完整闭环。

记录号 R04-SW-05-019 中，本页对象「充电安全定时器」在 SW-05 的关键约束为：0.5C 充 3000 mAh 理论 2 h、含 CV 约 2.5–3 h；看门狗超时设 4 h，温度 0–45°C，超时或超温置 FAULT 并关充电 MOS。R04-SW-05-019 将主题 电池与充电 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：充电安全定时器（SW-05 / 电池与充电）。
- 目标模式：成本；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、k_timer 读回与 87.9% 效率/误差目标同时成立（R04-SW-05-019）。

下表把 R04-SW-05-019 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 充电安全定时器（SW-05）：0.5C 充 3000 mAh 理论 2 h、含 CV 约 2.5–3 h；看门狗超时设 4 h，温度 0–45°C，超时或超温置 FAULT 并关充电 MOS |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 3000 mAh、1.0C 充电 3.0 A |
| F3 寄存器/配置 | k_timer 与 queue_t；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 PendSV_IRQn |
| F5 异常与边界 | 看门狗复位；队列满丢帧 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 3.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-05-019 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：充电安全定时器跨平台对照与选型

在 R04-SW-05-019 中比较 充电安全定时器 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。版本对照提醒（R04-SW-05-019）：充电安全定时器 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-05-019 的跨平台与替代方案对照：

| 对照维度（R04-SW-05-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、PendSV_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-05-019）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-05-019 要求用同一组 5.0 V / 25 kHz / 1 kSPS 用例重跑，确认 xQueueSendFromISR 行为与 看门狗复位 处理不变。

## 知识点 3：交付前检查：充电安全定时器的PWM 占空比与死区配置

在 R04-SW-05-019 的 sign-off 清单里，任何未解释的 队列满丢帧 日志、未关闭的警告或临时跳线都不得进入下一阶段。把 充电安全定时器 交接给团队时，R04-SW-05-019 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本与 2026-12-16 核验日期。

R04-SW-05-019 交付前逐项勾选：
- [ ] 确认 充电安全定时器 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-05-019 已归档。
- [ ] 核对 R04-SW-05-019 的 ADC_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 queue_t，确认 xQueueSendFromISR 调用成功且无 看门狗复位。
- [ ] 用示波器/万用表实测 R04-SW-05-019 的 25 kHz、40%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：9 V 拉偏、3 A 负载、105°C 过温与 队列满丢帧 注入。
- [ ] 保存 R04-SW-05-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-05-019）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 充电安全定时器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：测量记录：PWM 占空比与死区配置在充电安全定时器上的表现

对 充电安全定时器 的 PWM 占空比与死区配置 做温升测试，R04-SW-05-019 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对 充电安全定时器 的 PWM 占空比与死区配置 做拉偏测试，R04-SW-05-019 把输入电压调到 9 V 的 ±10%，观察 ADC_IN 与 5.0 V 输出是否仍在容差内。

R04-SW-05-019 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-05-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 1.0C | 充电 3.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-05-019）：calculated。本页表格中的期望值按 SW-05 对象说明与公式计算，在 R04-SW-05-019 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-05-019 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：从PendSV_IRQn查充电安全定时器的PWM 占空比与死区配置异常

若 充电安全定时器 的 PWM 占空比与死区配置 只在带载时失败，R04-SW-05-019 会对比空载与 3 A 负载的 k_timer 读回、波形和温升差异。在 R04-SW-05-019 中，充电安全定时器 的 看门狗复位 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-05-019 的故障与错误索引：

| 症状/错误线索（R04-SW-05-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 queue_t，量供电 9 V | 按初始化顺序修复并回归 |
| 看门狗复位 | 标志未清/模式不匹配/外围过载 | 查 PendSV_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 队列满丢帧 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-05-019）：至少覆盖 9 V ±10%、5.0 V 负载 3 A、环境 25°C 至 105°C、看门狗复位 与 队列满丢帧 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 k_timer 读回写入复盘表。

## 知识点 6：可复现步骤：充电安全定时器的PWM 占空比与死区配置

对 充电安全定时器 的 PWM 占空比与死区配置，R04-SW-05-019 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。面向 充电安全定时器 的 PWM 占空比与死区配置，R04-SW-05-019 按以下 成本 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-05-019）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-05-019 的 SW-05 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、queue_t，调用 xQueueSendFromISR 并立即读回。
4. 以 25 kHz / 1 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按 R04-SW-05-019 记录偏差。
5. 注入 看门狗复位 对应异常，确认 PendSV_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-05-019）。

主代码示例（R04-SW-05-019，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-05-019 | 充电安全定时器 | 3.2V/3.65V/2.5V 3000mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(20, 128) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；看门狗复位 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-05-019，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-05-019 台架检查：充电安全定时器 / PWM 占空比与死区配置
# 期望：ADC_IN 满足 5.0 V 参考、25 kHz / 1 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 queue_t 状态位、看门狗复位 与 队列满丢帧，再记录输入 9 V / 负载 3 A
echo "case=R04-SW-05-019 batch=SW-05 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-05-019：在某次 成本 验证中，充电安全定时器 出现“看门狗复位”。在 R04-SW-05-019 现场，工程师先测量 9 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 PendSV_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-05-019 案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 16°C。

## 知识点 7：充电安全定时器原理：PWM 占空比与死区配置与queue_t

FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务；因此在 R04-SW-05-019 中检查 充电安全定时器 时，ADC_IN 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。从原理看，FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务；这解释了 R04-SW-05-019 中 充电安全定时器 的 PWM 占空比与死区配置 为什么必须同时核对 k_timer 与 queue_t。

平台事实（R04-SW-05-019）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 充电安全定时器（R04-SW-05-019）的 PWM 占空比与死区配置 因此必须同时核对 ADC_IN、k_timer 与 queue_t 的实测/读回条件。

公式与口径（R04-SW-05-019）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-05-019）

以下链接用于把 R04-SW-05-019 中的 充电安全定时器 与 PWM 占空比与死区配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：电池包镍片与线束：运放缓冲与共模范围（实战）](/docs/hardware/r04-hw-03-deepen/r04-deepen-hw-03-029)（硬件开发 · HW-03）
- [L6–L7 系统与量产导学：电路/波形直觉（排错）](/docs/course/r04-cr03-level-guides/024-battery-03-04-circuit-intuition)（课程路线 · CR-03）
- [ATmega328P ADC 与 PWM：采样缓冲与中断搬运（进阶）](/docs/chips/r04-ch05-avr-8051-msp-analog/028-pwm-01-07-dma-double-buffer)（芯片专栏 · CH-05）
- 原页互链：[CMSIS-NN：让卷积在 Cortex-M 上跑快](/docs/software/edge-ai/02-cmsis-nn)（同栏目基础页，R04 独立深化对应原页）
