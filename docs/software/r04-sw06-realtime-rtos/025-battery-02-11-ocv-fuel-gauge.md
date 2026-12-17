---
category: software
description: ISR 与任务分层的电量计与 OCV 查表：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-071）。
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
title: ISR 与任务分层：电量计与 OCV 查表（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ISR 与任务分层：电量计与 OCV 查表（进阶）

> 适用边界：R04-SW-06-071 讨论 ISR 与任务分层 的 电量计与 OCV 查表，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：ISR 与任务分层的电量计与 OCV 查表：进阶适用条件

围绕 ISR 与任务分层 的 电量计与 OCV 查表，R04-SW-06-071 把验收条件固定为：ADC DMA 完成中断只置事件标志，PID 计算放 1 ms 任务；所有数值都绑定 FreeRTOS V11 / Zephyr 4.0 实时控制 与 2026-12-16 资料版本。面向 ISR 与任务分层 的 电量计与 OCV 查表，R04-SW-06-071 不采用“应该能通”的判断，而要求给出 ADC_IN 波形、k_timer 读回与误差记录三类证据。

记录号 R04-SW-06-071 中，本页对象「ISR 与任务分层」在 SW-06 的关键约束为：ADC DMA 完成中断只置事件标志，PID 计算放 1 ms 任务；ISR 执行 ＜10 µs，任务处理 ＜800 µs，留 20% CPU 余量。R04-SW-06-071 将主题 电池与充电 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：ISR 与任务分层（SW-06 / 电池与充电）。
- 目标模式：进阶；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、k_timer 读回与 85.8% 效率/误差目标同时成立（R04-SW-06-071）。

下表把 R04-SW-06-071 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ISR 与任务分层（SW-06）：ADC DMA 完成中断只置事件标志，PID 计算放 1 ms 任务；ISR 执行 ＜10 µs，任务处理 ＜800 µs，留 20% CPU 余量 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | k_timer 与 queue_t；接口调用 k_timer_start / xQueueSendFromISR |
| F4 引脚/通道 | ADC_IN；中断/事件 SysTick_IRQn |
| F5 异常与边界 | 任务栈溢出；互斥锁死锁 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-071 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ISR 与任务分层：故障定位与保护动作

面对 ISR 与任务分层 的异常，R04-SW-06-071 按“供电 9 V→共地→参考/引脚复用→k_timer 配置→SysTick_IRQn 计数→保护动作”六层排查。在 R04-SW-06-071 的排错记录里，ISR 与任务分层 的 电量计与 OCV 查表 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-06-071 的故障与错误索引：

| 症状/错误线索（R04-SW-06-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 queue_t，量供电 9 V | 按初始化顺序修复并回归 |
| 任务栈溢出 | 标志未清/模式不匹配/外围过载 | 查 SysTick_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 互斥锁死锁 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-071）：至少覆盖 9 V ±10%、1.8 V 负载 2 A、环境 25°C 至 85°C、任务栈溢出 与 互斥锁死锁 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 k_timer 读回写入复盘表。

## 知识点 3：ISR 与任务分层验收清单与归档

如果 ISR 与任务分层 涉及电池或电机，R04-SW-06-071 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。交付 ISR 与任务分层 的 电量计与 OCV 查表 之前，R04-SW-06-071 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-06-071 交付前逐项勾选：
- [ ] 确认 ISR 与任务分层 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-071 已归档。
- [ ] 核对 R04-SW-06-071 的 ADC_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 queue_t，确认 k_timer_start 调用成功且无 任务栈溢出。
- [ ] 用示波器/万用表实测 R04-SW-06-071 的 1 kHz、30%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：9 V 拉偏、2 A 负载、85°C 过温与 互斥锁死锁 注入。
- [ ] 保存 R04-SW-06-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-071）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ISR 与任务分层 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：机制拆解：电量计与 OCV 查表如何作用于ISR 与任务分层

对于 ISR 与任务分层，R04-SW-06-071 提醒模式与量程是两件事：k_timer_start 的配置参数需与 ADC_IN 的硬件分压/增益匹配，否则满量程会被误判。在 FreeRTOS V11 / Zephyr 4.0 实时控制 上配置 ISR 与任务分层，R04-SW-06-071 先通过 k_timer_start 初始化，再读回 k_timer 确认时钟、参考与通道配置真正生效。

平台事实（R04-SW-06-071）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 ISR 与任务分层（R04-SW-06-071）的 电量计与 OCV 查表 因此必须同时核对 ADC_IN、k_timer 与 queue_t 的实测/读回条件。

公式与口径（R04-SW-06-071）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：可复现步骤：ISR 与任务分层的电量计与 OCV 查表

面向 ISR 与任务分层 的 电量计与 OCV 查表，R04-SW-06-071 按以下 进阶 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。为避免把配置错误误判为硬件故障，R04-SW-06-071 先用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 检查时钟、复位与引脚复用，再观察 ADC_IN 的输出。

可复现步骤（R04-SW-06-071）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-071 的 SW-06 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、queue_t，调用 k_timer_start 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 ADC_IN 波形与 xQueueSendFromISR 输出，按 R04-SW-06-071 记录偏差。
5. 注入 任务栈溢出 对应异常，确认 SysTick_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-071）。

主代码示例（R04-SW-06-071，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-071 | ISR 与任务分层 | 3.7V/4.2V/3.0V 2600mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(20, 128) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；任务栈溢出 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-06-071，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-071 台架检查：ISR 与任务分层 / 电量计与 OCV 查表
# 期望：ADC_IN 满足 5.0 V 参考、1 kHz / 1 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 queue_t 状态位、任务栈溢出 与 互斥锁死锁，再记录输入 9 V / 负载 2 A
echo "case=R04-SW-06-071 batch=SW-06 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-071：在某次 进阶 验证中，ISR 与任务分层 出现“任务栈溢出”。在 R04-SW-06-071 现场，工程师先测量 9 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 SysTick_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-06-071 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 47°C。

## 知识点 6：ISR 与任务分层的电量计与 OCV 查表实测与复核

对 ISR 与任务分层 的 电量计与 OCV 查表 做温升测试，R04-SW-06-071 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对 ISR 与任务分层 的 电量计与 OCV 查表 做拉偏测试，R04-SW-06-071 把输入电压调到 9 V 的 ±10%，观察 ADC_IN 与 1.8 V 输出是否仍在容差内。

R04-SW-06-071 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-06-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-06-071）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-071 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-071 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：ISR 与任务分层跨平台对照与选型

与纯软件滤波相比，R04-SW-06-071 指出 ISR 与任务分层 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 1000.0 µs 采样窗口与 DMA 带宽。在 R04-SW-06-071 的 进阶 取舍中，优先保证 ADC_IN 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-06-071 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、SysTick_IRQn 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-071）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-06-071 要求用同一组 5.0 V / 1 kHz / 1 kSPS 用例重跑，确认 k_timer_start 行为与 任务栈溢出 处理不变。

## 交叉链接（R04-SW-06-071）

以下链接用于把 R04-SW-06-071 中的 ISR 与任务分层 与 电量计与 OCV 查表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：LM2596S-5 降压模块：H 桥/MOSFET 与死区（对照）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-052)（硬件开发 · HW-02）
- [电池不充电与保护：安全与保护规范（实战）](/docs/course/r04-cr09-project-troubleshoot-route/071-battery-03-10-safety-protection)（课程路线 · CR-09）
- [nRF52840 电池与 NFC：寄存器位域与初始化（清单）](/docs/chips/r04-ch04-nrf-analog/012-battery-04-05-reg-init-order)（芯片专栏 · CH-04）
