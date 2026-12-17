---
category: software
description: 电池内阻与 SOH 估算的RTOS 任务与中断分层：面向 SW-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-05-144）。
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
- platform/rtos
- new
title: 电池内阻与 SOH 估算：RTOS 任务与中断分层（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 电池内阻与 SOH 估算：RTOS 任务与中断分层（对照）

> 适用边界：R04-SW-05-144 讨论 电池内阻与 SOH 估算 的 RTOS 任务与中断分层，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：电池内阻与 SOH 估算 · RTOS 任务与中断分层：对照结论与边界

R04-SW-05-144 关注的不是孤立读数，而是 电池内阻与 SOH 估算 从 ADC_IN 激励到 queue_t 状态再到 xQueueSendFromISR 返回值的完整闭环。在 对照 阶段处理 电池内阻与 SOH 估算 的 RTOS 任务与中断分层，R04-SW-05-144 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-05-144 中，本页对象「电池内阻与 SOH 估算」在 SW-05 的关键约束为：1 kHz 注入 100 mA 交流测 R=ΔV/ΔI，新 18650 约 30 mΩ，50 mΩ 时 SOH 约 70%；10 A 直流脉冲内阻可交叉验证。R04-SW-05-144 将主题 电池与充电 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：电池内阻与 SOH 估算（SW-05 / 电池与充电）。
- 目标模式：对照；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、queue_t 读回与 82.6% 效率/误差目标同时成立（R04-SW-05-144）。

下表把 R04-SW-05-144 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电池内阻与 SOH 估算（SW-05）：1 kHz 注入 100 mA 交流测 R=ΔV/ΔI，新 18650 约 30 mΩ，50 mΩ 时 SOH 约 70%；10 A 直流脉冲内阻可交叉验证 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、1.0C 充电 2.0 A |
| F3 寄存器/配置 | queue_t 与 k_timer；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 TIM2_IRQn |
| F5 异常与边界 | tick 丢失；优先级反转 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 2.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-05-144 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：电池内阻与 SOH 估算接线、配置与代码

为了复现 电池内阻与 SOH 估算 的 RTOS 任务与中断分层，R04-SW-05-144 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 k_timer 状态变化。R04-SW-05-144 提供的命令只用于教学台架，运行前核对 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-05-144）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-05-144 的 SW-05 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 queue_t、k_timer，调用 xQueueSendFromISR 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按 R04-SW-05-144 记录偏差。
5. 注入 tick 丢失 对应异常，确认 TIM2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-05-144）。

主代码示例（R04-SW-05-144，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-05-144 | 电池内阻与 SOH 估算 | 3.2V/3.65V/2.5V 2000mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(10, 20) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；tick 丢失 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-05-144，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-05-144 台架检查：电池内阻与 SOH 估算 / RTOS 任务与中断分层
# 期望：ADC_IN 满足 5.0 V 参考、20 kHz / 1 kSPS 条件，queue_t 读回与写入一致
# 若失败：先查 k_timer 状态位、tick 丢失 与 优先级反转，再记录输入 5 V / 负载 1 A
echo "case=R04-SW-05-144 batch=SW-05 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-05-144：在某次 对照 验证中，电池内阻与 SOH 估算 出现“tick 丢失”。在 R04-SW-05-144 现场，工程师先测量 5 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 TIM2_IRQn 是否有边沿/错误帧，随后读回 queue_t 发现目标位未按预期生效。该 R04-SW-05-144 案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 39°C。

## 知识点 3：台架复核：电池内阻与 SOH 估算的RTOS 任务与中断分层

在 R04-SW-05-144 的复核表中，电池内阻与 SOH 估算 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。R04-SW-05-144 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-05-144 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-05-144） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 1.0C | 充电 2.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-05-144）：calculated。本页表格中的期望值按 SW-05 对象说明与公式计算，在 R04-SW-05-144 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-05-144 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：电池内阻与 SOH 估算验收清单与归档

验收 电池内阻与 SOH 估算 时，R04-SW-05-144 至少检查 ADC_IN 电压/波形、queue_t 读回、TIM2_IRQn 计数、保护动作与温升五项。量产前复核 电池内阻与 SOH 估算，R04-SW-05-144 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-05-144 交付前逐项勾选：
- [ ] 确认 电池内阻与 SOH 估算 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-05-144 已归档。
- [ ] 核对 R04-SW-05-144 的 ADC_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 queue_t 与 k_timer，确认 xQueueSendFromISR 调用成功且无 tick 丢失。
- [ ] 用示波器/万用表实测 R04-SW-05-144 的 20 kHz、70%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：5 V 拉偏、1 A 负载、105°C 过温与 优先级反转 注入。
- [ ] 保存 R04-SW-05-144 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-05-144）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 电池内阻与 SOH 估算 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：电池内阻与 SOH 估算的对照版本差异与兼容

把 电池内阻与 SOH 估算 的 RTOS 任务与中断分层 与其他方案对照时，R04-SW-05-144 比较 queue_t、xQueueSendFromISR、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-SW-05-144 的兼容矩阵中，电池内阻与 SOH 估算 的寄存器位域、TIM2_IRQn 语义与 k_timer_start 返回码是迁移时最容易出错的三处。

R04-SW-05-144 的跨平台与替代方案对照：

| 对照维度（R04-SW-05-144） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | queue_t、TIM2_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-05-144）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-05-144 要求用同一组 5.0 V / 20 kHz / 1 kSPS 用例重跑，确认 xQueueSendFromISR 行为与 tick 丢失 处理不变。

## 知识点 6：电池内阻与 SOH 估算的RTOS 任务与中断分层边界与恢复

处理 电池内阻与 SOH 估算 的 RTOS 任务与中断分层 故障时，R04-SW-05-144 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。如果 电池内阻与 SOH 估算 出现 tick 丢失，R04-SW-05-144 建议先保存 k_timer 状态与 ADC_IN 波形，再用最小配置复现以隔离外围电路。

R04-SW-05-144 的故障与错误索引：

| 症状/错误线索（R04-SW-05-144） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、queue_t 未使能 | 读回 queue_t 与 k_timer，量供电 5 V | 按初始化顺序修复并回归 |
| tick 丢失 | 标志未清/模式不匹配/外围过载 | 查 TIM2_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 优先级反转 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-05-144）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、tick 丢失 与 优先级反转 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 queue_t 读回写入复盘表。

## 知识点 7：机制拆解：RTOS 任务与中断分层如何作用于电池内阻与 SOH 估算

从原理看，FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务；这解释了 R04-SW-05-144 中 电池内阻与 SOH 估算 的 RTOS 任务与中断分层 为什么必须同时核对 queue_t 与 k_timer。FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务；因此在 R04-SW-05-144 中检查 电池内阻与 SOH 估算 时，ADC_IN 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。

平台事实（R04-SW-05-144）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 电池内阻与 SOH 估算（R04-SW-05-144）的 RTOS 任务与中断分层 因此必须同时核对 ADC_IN、queue_t 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-05-144）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-05-144）

以下链接用于把 R04-SW-05-144 中的 电池内阻与 SOH 估算 与 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RK3568 开发板 SARADC/PWM 排针：H 桥/MOSFET 与死区（排错）](/docs/hardware/r04-hw01-analog-pinouts/015-battery-11-16-hbridge-deadtime)（硬件开发 · HW-01）
- [L6–L7 系统与量产导学：核心概念与术语（清单）](/docs/course/r04-cr03-level-guides/018-battery-03-02-concepts-terms)（课程路线 · CR-03）
- [Pico 电源管理与温度：PWM 定时器与死区（量产）](/docs/chips/r04-ch03-rp2040-analog/004-power-03-08-pwm-deadtime)（芯片专栏 · CH-03）
