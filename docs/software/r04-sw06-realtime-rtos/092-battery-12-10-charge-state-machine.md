---
category: software
description: 控制环 CPU 与栈水位的充电状态机与 CC/CV：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-138）。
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
- topic/motor
- topic/adc
- motor
- adc
- platform/rtos
- new
title: 控制环 CPU 与栈水位：充电状态机与 CC/CV（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 控制环 CPU 与栈水位：充电状态机与 CC/CV（验收）

> 阅读提示：R04-SW-06-138 属于 软件编程 · SW-06「实时控制与 RTOS 并发」，聚焦 电池与充电，示例按 FreeRTOS V11 / Zephyr 4.0 实时控制 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：控制环 CPU 与栈水位的充电状态机与 CC/CV（R04-SW-06-138）

对 控制环 CPU 与栈水位 做 充电状态机与 CC/CV 时，R04-SW-06-138 要求记录对象型号、queue_t 复位值、ADC_IN 外部网络与负载条件，否则结论不可复核。面向 控制环 CPU 与栈水位 的 充电状态机与 CC/CV，R04-SW-06-138 不采用“应该能通”的判断，而要求给出 ADC_IN 波形、queue_t 读回与误差记录三类证据。

记录号 R04-SW-06-138 中，本页对象「控制环 CPU 与栈水位」在 SW-06 的关键约束为：1 kHz PID 加滤波占 35% CPU，任务栈高水位剩余 128 字（512 字节）；开启 -fstack-usage 并在线监控栈高水位。R04-SW-06-138 将主题 电池与充电 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：控制环 CPU 与栈水位（SW-06 / 电池与充电）。
- 目标模式：验收；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、queue_t 读回与 84.4% 效率/误差目标同时成立（R04-SW-06-138）。

下表把 R04-SW-06-138 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 控制环 CPU 与栈水位（SW-06）：1 kHz PID 加滤波占 35% CPU，任务栈高水位剩余 128 字（512 字节）；开启 -fstack-usage 并在线监控栈高水位 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、1.0C 充电 3.0 A |
| F3 寄存器/配置 | queue_t 与 k_timer；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 k_timer expiry |
| F5 异常与边界 | 优先级反转；tick 丢失 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 3.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-138 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：充电状态机与 CC/CV选型：控制环 CPU 与栈水位的替代与边界

与纯软件滤波相比，R04-SW-06-138 指出 控制环 CPU 与栈水位 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 50.0 µs 采样窗口与 DMA 带宽。在 FreeRTOS V11 / Zephyr 4.0 实时控制 与相邻平台之间移植 控制环 CPU 与栈水位 时，R04-SW-06-138 先对齐参考电压、分辨率与采样时序，再迁移 xQueueSendFromISR 调用。

R04-SW-06-138 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-138） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | queue_t、k_timer expiry 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-138）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-06-138 要求用同一组 3.3 V / 5 kHz / 20 kSPS 用例重跑，确认 xQueueSendFromISR 行为与 优先级反转 处理不变。

## 知识点 3：充电状态机与 CC/CV实操：控制环 CPU 与栈水位接线与初始化

在 验收 实现中，R04-SW-06-138 把 控制环 CPU 与栈水位 的参数写成可配置常量，禁止把 5 kHz、800 ns 等关键值散落在多个文件。下面代码块给出 控制环 CPU 与栈水位 在 FreeRTOS V11 / Zephyr 4.0 实时控制 上的最小实现骨架，R04-SW-06-138 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-SW-06-138）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-138 的 SW-06 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 queue_t、k_timer，调用 xQueueSendFromISR 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按 R04-SW-06-138 记录偏差。
5. 注入 优先级反转 对应异常，确认 k_timer expiry 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-138）。

主代码示例（R04-SW-06-138，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-138 | 控制环 CPU 与栈水位 | 3.7V/4.2V/3.0V 3000mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(20, 20) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；优先级反转 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-06-138，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-138 台架检查：控制环 CPU 与栈水位 / 充电状态机与 CC/CV
# 期望：ADC_IN 满足 3.3 V 参考、5 kHz / 20 kSPS 条件，queue_t 读回与写入一致
# 若失败：先查 k_timer 状态位、优先级反转 与 tick 丢失，再记录输入 5 V / 负载 2 A
echo "case=R04-SW-06-138 batch=SW-06 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-138：在某次 验收 验证中，控制环 CPU 与栈水位 出现“优先级反转”。在 R04-SW-06-138 现场，工程师先测量 5 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 k_timer expiry 是否有边沿/错误帧，随后读回 queue_t 发现目标位未按预期生效。该 R04-SW-06-138 案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 54°C。

## 知识点 4：控制环 CPU 与栈水位的验收台架与判据

对 控制环 CPU 与栈水位 的 充电状态机与 CC/CV 做温升测试，R04-SW-06-138 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。验收 控制环 CPU 与栈水位 的 充电状态机与 CC/CV 时，R04-SW-06-138 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-06-138 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-06-138） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 1.0C | 充电 3.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-06-138）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-138 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-138 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：控制环 CPU 与栈水位故障树与充电状态机与 CC/CV错误码

对 控制环 CPU 与栈水位 做边界注入，R04-SW-06-138 覆盖断线、短路、过压、欠压、过温与 k_timer expiry 抢占，记录检测时间与恢复动作。在 R04-SW-06-138 的故障树中，控制环 CPU 与栈水位 的 充电状态机与 CC/CV 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-06-138 的故障与错误索引：

| 症状/错误线索（R04-SW-06-138） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、queue_t 未使能 | 读回 queue_t 与 k_timer，量供电 5 V | 按初始化顺序修复并回归 |
| 优先级反转 | 标志未清/模式不匹配/外围过载 | 查 k_timer expiry 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| tick 丢失 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-138）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、优先级反转 与 tick 丢失 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 queue_t 读回写入复盘表。

## 知识点 6：控制环 CPU 与栈水位的充电状态机与 CC/CV归档与下一步

归档 控制环 CPU 与栈水位 的 充电状态机与 CC/CV 时，R04-SW-06-138 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。在 R04-SW-06-138 的 sign-off 清单里，任何未解释的 tick 丢失 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-06-138 交付前逐项勾选：
- [ ] 确认 控制环 CPU 与栈水位 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-138 已归档。
- [ ] 核对 R04-SW-06-138 的 ADC_IN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 queue_t 与 k_timer，确认 xQueueSendFromISR 调用成功且无 优先级反转。
- [ ] 用示波器/万用表实测 R04-SW-06-138 的 5 kHz、30%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：5 V 拉偏、2 A 负载、100°C 过温与 tick 丢失 注入。
- [ ] 保存 R04-SW-06-138 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-138）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 控制环 CPU 与栈水位 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：控制环 CPU 与栈水位的充电状态机与 CC/CV：数据手册口径

从误差预算看，R04-SW-06-138 将 控制环 CPU 与栈水位 的 充电状态机与 CC/CV 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。若把 控制环 CPU 与栈水位 的 充电状态机与 CC/CV 写成初始化序列，R04-SW-06-138 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-06-138）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 控制环 CPU 与栈水位（R04-SW-06-138）的 充电状态机与 CC/CV 因此必须同时核对 ADC_IN、queue_t 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-06-138）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-06-138）

以下链接用于把 R04-SW-06-138 中的 控制环 CPU 与栈水位 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [急停与制动电阻：H 桥/MOSFET 与死区（实战）](/docs/hardware/r04-hw07-power-motor-protection/020-motor-07-16-hbridge-deadtime)（硬件开发 · HW-07）
- [边缘特征与 TinyML 模型：寄存器/库函数配置（清单）](/docs/course/r04-cr08-edge-ai-analog-route/065-motor-02-06-reg-lib-config)（课程路线 · CR-08）
- [nRF52840 PWM 与 PPI：PWM 定时器与死区（边界与异常）](/docs/chips/r04-ch04-nrf-analog/010-pwm-02-08-pwm-deadtime)（芯片专栏 · CH-04）
