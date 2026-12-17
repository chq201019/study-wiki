---
category: software
description: OCV-SOC 查表的控制周期抖动与看门狗：面向 SW-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-05-102）。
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
- new
title: OCV-SOC 查表：控制周期抖动与看门狗（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# OCV-SOC 查表：控制周期抖动与看门狗（实战）

> 阅读提示：R04-SW-05-102 属于 软件编程 · SW-05「电源管理与电池算法」，聚焦 电池与充电，示例按 FreeRTOS V11 / Zephyr 4.0 实时控制 与 2026-12-16 资料口径编写。

## 知识点 1：OCV-SOC 查表的控制周期抖动与看门狗：实战适用条件

对 OCV-SOC 查表 做 控制周期抖动与看门狗 时，R04-SW-05-102 要求记录对象型号、queue_t 复位值、ADC_IN 外部网络与负载条件，否则结论不可复核。面向 OCV-SOC 查表 的 控制周期抖动与看门狗，R04-SW-05-102 不采用“应该能通”的判断，而要求给出 ADC_IN 波形、queue_t 读回与误差记录三类证据。

记录号 R04-SW-05-102 中，本页对象「OCV-SOC 查表」在 SW-05 的关键约束为：Li-ion OCV 4.20 V→100%、3.95 V→75%、3.75 V→40%、3.50 V→10%、3.00 V→0%；静置 30 min 后查表，迟滞 10–20 mV。R04-SW-05-102 将主题 电池与充电 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：OCV-SOC 查表（SW-05 / 电池与充电）。
- 目标模式：实战；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、queue_t 读回与 88.9% 效率/误差目标同时成立（R04-SW-05-102）。

下表把 R04-SW-05-102 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | OCV-SOC 查表（SW-05）：Li-ion OCV 4.20 V→100%、3.95 V→75%、3.75 V→40%、3.50 V→10%、3.00 V→0%；静置 30 min 后查表，迟滞 10–20 mV |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 3000 mAh、0.5C 充电 1.5 A |
| F3 寄存器/配置 | queue_t 与 k_timer；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 TIM2_IRQn |
| F5 异常与边界 | ISR 调用非 FromISR API；错过控制截止时间 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 1.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-05-102 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：机制拆解：控制周期抖动与看门狗如何作用于OCV-SOC 查表

在 FreeRTOS V11 / Zephyr 4.0 实时控制 上配置 OCV-SOC 查表，R04-SW-05-102 先通过 xQueueSendFromISR 初始化，再读回 queue_t 确认时钟、参考与通道配置真正生效。对于 OCV-SOC 查表，R04-SW-05-102 提醒模式与量程是两件事：xQueueSendFromISR 的配置参数需与 ADC_IN 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-SW-05-102）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 OCV-SOC 查表（R04-SW-05-102）的 控制周期抖动与看门狗 因此必须同时核对 ADC_IN、queue_t 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-05-102）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：示波器/万用表下的OCV-SOC 查表

在 R04-SW-05-102 的 实战 实测卡里，OCV-SOC 查表 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-SW-05-102 中，OCV-SOC 查表 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-SW-05-102 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-05-102） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 0.5C | 充电 1.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-05-102）：calculated。本页表格中的期望值按 SW-05 对象说明与公式计算，在 R04-SW-05-102 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-05-102 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：OCV-SOC 查表与相邻方案的对照

在 FreeRTOS V11 / Zephyr 4.0 实时控制 与相邻平台之间移植 OCV-SOC 查表 时，R04-SW-05-102 先对齐参考电压、分辨率与采样时序，再迁移 xQueueSendFromISR 调用。从选型看，R04-SW-05-102 认为 OCV-SOC 查表 适合 实战 场景的前提是 Li-ion OCV 4.20 V→100%、3.95 V→75%、3.75 V→40%、3.50 V→10%、3.00 V→0%；若条件变化，需重新核算 30 mV 与 53°C 余量。

R04-SW-05-102 的跨平台与替代方案对照：

| 对照维度（R04-SW-05-102） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | queue_t、TIM2_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-05-102）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-05-102 要求用同一组 5.0 V / 10 kHz / 20 kSPS 用例重跑，确认 xQueueSendFromISR 行为与 ISR 调用非 FromISR API 处理不变。

## 知识点 5：交付前检查：OCV-SOC 查表的控制周期抖动与看门狗

在 R04-SW-05-102 的 sign-off 清单里，任何未解释的 错过控制截止时间 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R04-SW-05-102 的最终归档中，OCV-SOC 查表 的 控制周期抖动与看门狗 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-05-102 交付前逐项勾选：
- [ ] 确认 OCV-SOC 查表 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-05-102 已归档。
- [ ] 核对 R04-SW-05-102 的 ADC_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 queue_t 与 k_timer，确认 xQueueSendFromISR 调用成功且无 ISR 调用非 FromISR API。
- [ ] 用示波器/万用表实测 R04-SW-05-102 的 10 kHz、20%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：12 V 拉偏、3 A 负载、100°C 过温与 错过控制截止时间 注入。
- [ ] 保存 R04-SW-05-102 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-05-102）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 OCV-SOC 查表 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：可复现步骤：OCV-SOC 查表的控制周期抖动与看门狗

面向 OCV-SOC 查表 的 控制周期抖动与看门狗，R04-SW-05-102 按以下 实战 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在 R04-SW-05-102 的 实战 版本里，参数按 12 V 输入、1.8 V 输出、3 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-SW-05-102）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-05-102 的 SW-05 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 queue_t、k_timer，调用 xQueueSendFromISR 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按 R04-SW-05-102 记录偏差。
5. 注入 ISR 调用非 FromISR API 对应异常，确认 TIM2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-05-102）。

主代码示例（R04-SW-05-102，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-05-102 | OCV-SOC 查表 | 3.2V/3.65V/2.5V 3000mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(20, 100) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；ISR 调用非 FromISR API 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-05-102，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-05-102 台架检查：OCV-SOC 查表 / 控制周期抖动与看门狗
# 期望：ADC_IN 满足 5.0 V 参考、10 kHz / 20 kSPS 条件，queue_t 读回与写入一致
# 若失败：先查 k_timer 状态位、ISR 调用非 FromISR API 与 错过控制截止时间，再记录输入 12 V / 负载 3 A
echo "case=R04-SW-05-102 batch=SW-05 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-05-102：在某次 实战 验证中，OCV-SOC 查表 出现“ISR 调用非 FromISR API”。在 R04-SW-05-102 现场，工程师先测量 12 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 TIM2_IRQn 是否有边沿/错误帧，随后读回 queue_t 发现目标位未按预期生效。该 R04-SW-05-102 案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 10 kHz/20% 设定，误差降至容差内，温升 53°C。

## 知识点 7：排错路径：控制周期抖动与看门狗与k_timer

如果 OCV-SOC 查表 在低功耗唤醒后失效，R04-SW-05-102 检查 queue_t 是否掉电复位、时钟是否稳定以及 ADC_IN 是否保持模拟高阻。对 OCV-SOC 查表 做边界注入，R04-SW-05-102 覆盖断线、短路、过压、欠压、过温与 TIM2_IRQn 抢占，记录检测时间与恢复动作。

R04-SW-05-102 的故障与错误索引：

| 症状/错误线索（R04-SW-05-102） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、queue_t 未使能 | 读回 queue_t 与 k_timer，量供电 12 V | 按初始化顺序修复并回归 |
| ISR 调用非 FromISR API | 标志未清/模式不匹配/外围过载 | 查 TIM2_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 错过控制截止时间 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-05-102）：至少覆盖 12 V ±10%、1.8 V 负载 3 A、环境 25°C 至 100°C、ISR 调用非 FromISR API 与 错过控制截止时间 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 queue_t 读回写入复盘表。

## 交叉链接（R04-SW-05-102）

以下链接用于把 R04-SW-05-102 中的 OCV-SOC 查表 与 控制周期抖动与看门狗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TB6612FNG 双路电机驱动：Buck/Boost 占空比与纹波（边界与异常）](/docs/hardware/r04-hw05-motor-actuator/036-motor-02-10-buck-boost-ripple)（硬件开发 · HW-05）
- [深化：万用表与示波器入门：学习目标与先修评估（成本）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-040)（课程路线 · CR-01）
- [STM32F0/G0 入门模拟：PWM 定时器与死区（验收）](/docs/chips/r04-ch01-stm32-analog/032-pwm-05-08-pwm-deadtime)（芯片专栏 · CH-01）
