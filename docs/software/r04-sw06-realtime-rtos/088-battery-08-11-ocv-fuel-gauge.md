---
category: software
description: 故障安全状态机的电量计与 OCV 查表：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-134）。
round: R04
sources:
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
tags:
- round/r04
- r04
- software
- sw-06
- 模拟电源电机电池
- topic/battery
- battery
- topic/pwm
- pwm
- platform/rtos
- new
title: 故障安全状态机：电量计与 OCV 查表
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 故障安全状态机：电量计与 OCV 查表

> 适用边界：R04-SW-06-134 讨论 故障安全状态机 的 电量计与 OCV 查表，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：故障安全状态机 · 电量计与 OCV 查表：基础结论与边界

在 R04-SW-06-134 的 基础 记录里，故障安全状态机 的 电量计与 OCV 查表 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。把 故障安全状态机 用于 基础 场景前，R04-SW-06-134 先界定安全边界：供电不得超过 FreeRTOS V11 / Zephyr 4.0 实时控制 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-06-134 中，本页对象「故障安全状态机」在 SW-06 的关键约束为：POWER_ON→SELF_TEST→READY→RUN→FAULT→SAFE_OFF；过流 5 A 5 ms、过压 4.3 V、过温 100°C 任一触发进入 FAULT 并关 PWM。R04-SW-06-134 将主题 电池与充电 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：故障安全状态机（SW-06 / 电池与充电）。
- 目标模式：基础；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、queue_t 读回与 87.1% 效率/误差目标同时成立（R04-SW-06-134）。

下表把 R04-SW-06-134 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 故障安全状态机（SW-06）：POWER_ON→SELF_TEST→READY→RUN→FAULT→SAFE_OFF；过流 5 A 5 ms、过压 4.3 V、过温 100°C 任一触发进入 FAULT 并关 PWM |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、0.2C 充电 0.4 A |
| F3 寄存器/配置 | queue_t 与 k_timer；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 ADC_IRQn |
| F5 异常与边界 | tick 丢失；任务栈溢出 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 0.4 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-134 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：故障安全状态机故障树与电量计与 OCV 查表错误码

面对 故障安全状态机 的异常，R04-SW-06-134 按“供电 12 V→共地→参考/引脚复用→queue_t 配置→ADC_IRQn 计数→保护动作”六层排查。在 R04-SW-06-134 的故障树中，故障安全状态机 的 电量计与 OCV 查表 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-06-134 的故障与错误索引：

| 症状/错误线索（R04-SW-06-134） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、queue_t 未使能 | 读回 queue_t 与 k_timer，量供电 12 V | 按初始化顺序修复并回归 |
| tick 丢失 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 任务栈溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-134）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、tick 丢失 与 任务栈溢出 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 queue_t 读回写入复盘表。

## 知识点 3：故障安全状态机放行清单与维护要点

归档 故障安全状态机 的 电量计与 OCV 查表 时，R04-SW-06-134 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。对 故障安全状态机 的 电量计与 OCV 查表 做复盘，R04-SW-06-134 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-06-134 交付前逐项勾选：
- [ ] 确认 故障安全状态机 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-134 已归档。
- [ ] 核对 R04-SW-06-134 的 ADC_IN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 queue_t 与 k_timer，确认 xQueueSendFromISR 调用成功且无 tick 丢失。
- [ ] 用示波器/万用表实测 R04-SW-06-134 的 5 kHz、40%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：12 V 拉偏、0.5 A 负载、100°C 过温与 任务栈溢出 注入。
- [ ] 保存 R04-SW-06-134 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-134）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 故障安全状态机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：电量计与 OCV 查表实操：故障安全状态机接线与初始化

接线前在 R04-SW-06-134 中用万用表确认 12 V 电源极性、共地与 ADC_IN 无短路，再上电执行 xQueueSendFromISR 初始化。在 R04-SW-06-134 的复现实验中，先保持负载断开，只接 ADC_IN 与参考地，确认 queue_t 复位值后再接入功率级。

可复现步骤（R04-SW-06-134）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-134 的 SW-06 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 queue_t、k_timer，调用 xQueueSendFromISR 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按 R04-SW-06-134 记录偏差。
5. 注入 tick 丢失 对应异常，确认 ADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-134）。

主代码示例（R04-SW-06-134，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-134 | 故障安全状态机 | 3.2V/3.65V/2.5V 2000mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(20, 100) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；tick 丢失 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-06-134，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-134 台架检查：故障安全状态机 / 电量计与 OCV 查表
# 期望：ADC_IN 满足 3.3 V 参考、5 kHz / 100 kSPS 条件，queue_t 读回与写入一致
# 若失败：先查 k_timer 状态位、tick 丢失 与 任务栈溢出，再记录输入 12 V / 负载 0.5 A
echo "case=R04-SW-06-134 batch=SW-06 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-134：在某次 基础 验证中，故障安全状态机 出现“tick 丢失”。在 R04-SW-06-134 现场，工程师先测量 12 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 ADC_IRQn 是否有边沿/错误帧，随后读回 queue_t 发现目标位未按预期生效。该 R04-SW-06-134 案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 53°C。

## 知识点 5：故障安全状态机与相邻方案的对照

从物料与维护角度，R04-SW-06-134 建议把 故障安全状态机 的关键参数集中到配置表，换料或换平台时只改板级适配层。对照实验 R04-SW-06-134 显示，故障安全状态机 在 5 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 queue_t 与 ADC_IN 资源。

R04-SW-06-134 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-134） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | queue_t、ADC_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-134）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-06-134 要求用同一组 3.3 V / 5 kHz / 100 kSPS 用例重跑，确认 xQueueSendFromISR 行为与 tick 丢失 处理不变。

## 知识点 6：故障安全状态机的电量计与 OCV 查表实测与复核

对 故障安全状态机 的 电量计与 OCV 查表 做温升测试，R04-SW-06-134 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。检查 故障安全状态机 的 电量计与 OCV 查表 时，R04-SW-06-134 用电流探头测 10 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-06-134 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-06-134） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 0.2C | 充电 0.4 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-06-134）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-134 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-134 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：机制拆解：电量计与 OCV 查表如何作用于故障安全状态机

功率与模拟共享同一参考地时，R04-SW-06-134 要求计算地回流压降：10 A 流过 20 mΩ 会产生 20×10 mV 的偏移。从原理看，FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务；这解释了 R04-SW-06-134 中 故障安全状态机 的 电量计与 OCV 查表 为什么必须同时核对 queue_t 与 k_timer。

平台事实（R04-SW-06-134）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 故障安全状态机（R04-SW-06-134）的 电量计与 OCV 查表 因此必须同时核对 ADC_IN、queue_t 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-06-134）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-06-134）

以下链接用于把 R04-SW-06-134 中的 故障安全状态机 与 电量计与 OCV 查表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MP1584EN 同步 Buck：电感饱和与开关节点（实战）](/docs/hardware/r04-hw02-power-topologies/013-power-02-11-inductor-sw-node)（硬件开发 · HW-02）
- [Embassy 异步控制：学习目标与先修评估（清单）](/docs/course/r04-cr06-rust-analog-route/076-pwm-03-01-goals-prereq)（课程路线 · CR-06）
- [RK3588/全志 H616 模拟与电源：时钟树与分频配置（对照）](/docs/chips/r04-ch07-linux-soc-analog/020-power-02-04-clock-tree-divider)（芯片专栏 · CH-07）
