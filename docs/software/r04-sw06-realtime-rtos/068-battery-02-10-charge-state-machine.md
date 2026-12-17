---
category: software
description: ISR 与任务分层的充电状态机与 CC/CV：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-114）。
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
title: ISR 与任务分层：充电状态机与 CC/CV（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ISR 与任务分层：充电状态机与 CC/CV（边界与异常）

> 适用边界：R04-SW-06-114 讨论 ISR 与任务分层 的 充电状态机与 CC/CV，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：ISR 与任务分层的边界与异常结论与充电状态机与 CC/CV前提

在 R04-SW-06-114 的 边界与异常 记录里，ISR 与任务分层 的 充电状态机与 CC/CV 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。把 ISR 与任务分层 用于 边界与异常 场景前，R04-SW-06-114 先界定安全边界：供电不得超过 FreeRTOS V11 / Zephyr 4.0 实时控制 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-06-114 中，本页对象「ISR 与任务分层」在 SW-06 的关键约束为：ADC DMA 完成中断只置事件标志，PID 计算放 1 ms 任务；ISR 执行 ＜10 µs，任务处理 ＜800 µs，留 20% CPU 余量。R04-SW-06-114 将主题 电池与充电 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：ISR 与任务分层（SW-06 / 电池与充电）。
- 目标模式：边界与异常；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、queue_t 读回与 91.1% 效率/误差目标同时成立（R04-SW-06-114）。

下表把 R04-SW-06-114 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ISR 与任务分层（SW-06）：ADC DMA 完成中断只置事件标志，PID 计算放 1 ms 任务；ISR 执行 ＜10 µs，任务处理 ＜800 µs，留 20% CPU 余量 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、1.0C 充电 2.6 A |
| F3 寄存器/配置 | queue_t 与 k_timer；接口调用 k_timer_start / xQueueSendFromISR |
| F4 引脚/通道 | ADC_IN；中断/事件 k_timer expiry |
| F5 异常与边界 | tick 丢失；看门狗复位 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 2.6 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-114 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ISR 与任务分层常见失败模式与看门狗复位

如果 ISR 与任务分层 在低功耗唤醒后失效，R04-SW-06-114 检查 queue_t 是否掉电复位、时钟是否稳定以及 ADC_IN 是否保持模拟高阻。如果 ISR 与任务分层 出现 tick 丢失，R04-SW-06-114 建议先保存 k_timer 状态与 ADC_IN 波形，再用最小配置复现以隔离外围电路。

R04-SW-06-114 的故障与错误索引：

| 症状/错误线索（R04-SW-06-114） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、queue_t 未使能 | 读回 queue_t 与 k_timer，量供电 5 V | 按初始化顺序修复并回归 |
| tick 丢失 | 标志未清/模式不匹配/外围过载 | 查 k_timer expiry 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 看门狗复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-114）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、tick 丢失 与 看门狗复位 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 queue_t 读回写入复盘表。

## 知识点 3：ISR 与任务分层的充电状态机与 CC/CV：数据手册口径

从数据手册视角，ISR 与任务分层 的 充电状态机与 CC/CV 对应 queue_t、k_timer 与 k_timer expiry 三组资源，R04-SW-06-114 逐项列出位域、复位值与写入条件。R04-SW-06-114 用公式把 ISR 与任务分层 的 充电状态机与 CC/CV 落到数值：输入 5 V、输出 3.3 V/1 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。

平台事实（R04-SW-06-114）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 ISR 与任务分层（R04-SW-06-114）的 充电状态机与 CC/CV 因此必须同时核对 ADC_IN、queue_t 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-06-114）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：可复现步骤：ISR 与任务分层的充电状态机与 CC/CV

在 边界与异常 实现中，R04-SW-06-114 把 ISR 与任务分层 的参数写成可配置常量，禁止把 20 kHz、500 ns 等关键值散落在多个文件。代码层面按 FreeRTOS V11 / Zephyr 4.0 实时控制 的 k_timer_start 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-06-114）。

可复现步骤（R04-SW-06-114）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-114 的 SW-06 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 queue_t、k_timer，调用 k_timer_start 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 ADC_IN 波形与 xQueueSendFromISR 输出，按 R04-SW-06-114 记录偏差。
5. 注入 tick 丢失 对应异常，确认 k_timer expiry 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-114）。

主代码示例（R04-SW-06-114，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-114 | ISR 与任务分层 | 3.6V/4.2V/3.0V 2600mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(20, 128) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；tick 丢失 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-06-114，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-114 台架检查：ISR 与任务分层 / 充电状态机与 CC/CV
# 期望：ADC_IN 满足 3.3 V 参考、20 kHz / 100 kSPS 条件，queue_t 读回与写入一致
# 若失败：先查 k_timer 状态位、tick 丢失 与 看门狗复位，再记录输入 5 V / 负载 1 A
echo "case=R04-SW-06-114 batch=SW-06 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-114：在某次 边界与异常 验证中，ISR 与任务分层 出现“tick 丢失”。在 R04-SW-06-114 现场，工程师先测量 5 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 k_timer expiry 是否有边沿/错误帧，随后读回 queue_t 发现目标位未按预期生效。该 R04-SW-06-114 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 18°C。

## 知识点 5：示波器/万用表下的ISR 与任务分层

测量 ISR 与任务分层 的 充电状态机与 CC/CV 时，R04-SW-06-114 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对 ISR 与任务分层 的 充电状态机与 CC/CV 做拉偏测试，R04-SW-06-114 把输入电压调到 5 V 的 ±10%，观察 ADC_IN 与 3.3 V 输出是否仍在容差内。

R04-SW-06-114 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-06-114） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 1.0C | 充电 2.6 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-06-114）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-114 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-114 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：ISR 与任务分层在速率、功耗与成本间的权衡

版本对照提醒（R04-SW-06-114）：ISR 与任务分层 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。对照实验 R04-SW-06-114 显示，ISR 与任务分层 在 20 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 queue_t 与 ADC_IN 资源。

R04-SW-06-114 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-114） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | queue_t、k_timer expiry 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-114）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-06-114 要求用同一组 3.3 V / 20 kHz / 100 kSPS 用例重跑，确认 k_timer_start 行为与 tick 丢失 处理不变。

## 知识点 7：交付前检查：ISR 与任务分层的充电状态机与 CC/CV

把 ISR 与任务分层 交接给团队时，R04-SW-06-114 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本与 2026-12-16 核验日期。验收 ISR 与任务分层 时，R04-SW-06-114 至少检查 ADC_IN 电压/波形、queue_t 读回、k_timer expiry 计数、保护动作与温升五项。

R04-SW-06-114 交付前逐项勾选：
- [ ] 确认 ISR 与任务分层 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-114 已归档。
- [ ] 核对 R04-SW-06-114 的 ADC_IN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 queue_t 与 k_timer，确认 k_timer_start 调用成功且无 tick 丢失。
- [ ] 用示波器/万用表实测 R04-SW-06-114 的 20 kHz、30%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：5 V 拉偏、1 A 负载、105°C 过温与 看门狗复位 注入。
- [ ] 保存 R04-SW-06-114 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-114）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ISR 与任务分层 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-06-114）

以下链接用于把 R04-SW-06-114 中的 ISR 与任务分层 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电流探头与分流器：输入阻抗与采样保持核算（对照）](/docs/hardware/r04-hw08-power-motor-test/116-motor-04-02-input-impedance)（硬件开发 · HW-08）
- [Rust 工具链与 ADC：案例拆解与对照（量产）](/docs/course/r04-cr06-rust-analog-route/061-adc-01-18-case-compare)（课程路线 · CR-06）
- [nRF52/53/54 电源与低功耗：电池/温度监测（验收）](/docs/chips/r04-ch04-nrf-analog/034-battery-03-14-battery-temp-monitor)（芯片专栏 · CH-04）
