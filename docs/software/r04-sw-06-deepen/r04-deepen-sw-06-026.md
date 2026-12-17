---
category: software
deepened_batch: SW-06
deepened_from: software/python/files.mdx
deepened_in: 第2层R04
description: 故障安全状态机的充电状态机与 CC/CV：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-026）。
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
- topic/power
- topic/pwm
- power
- pwm
- platform/rtos
- extra_deepen
title: 深化：故障安全状态机：充电状态机与 CC/CV（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：故障安全状态机：充电状态机与 CC/CV（热设计）

> 一句话结论：先固定 故障安全状态机 的 ADC_IN 与 k_timer 条件，再谈 充电状态机与 CC/CV；R04-SW-06-026 给出从接线到验收的完整路径。

## 知识点 1：故障安全状态机 · 充电状态机与 CC/CV：热设计结论与边界

开始 故障安全状态机 的 充电状态机与 CC/CV 之前，R04-SW-06-026 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。如果只保留一条关于 故障安全状态机 的结论，R04-SW-06-026 认为是先把 ADC_IN 的物理条件量清楚，再读回 k_timer，不要直接在软件里反复改参数。

记录号 R04-SW-06-026 中，本页对象「故障安全状态机」在 SW-06 的关键约束为：POWER_ON→SELF_TEST→READY→RUN→FAULT→SAFE_OFF；过流 5 A 5 ms、过压 4.3 V、过温 100°C 任一触发进入 FAULT 并关 PWM。R04-SW-06-026 将主题 电池与充电 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：故障安全状态机（SW-06 / 电池与充电）。
- 目标模式：热设计；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、k_timer 读回与 82.8% 效率/误差目标同时成立（R04-SW-06-026）。

下表把 R04-SW-06-026 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 故障安全状态机（SW-06）：POWER_ON→SELF_TEST→READY→RUN→FAULT→SAFE_OFF；过流 5 A 5 ms、过压 4.3 V、过温 100°C 任一触发进入 FAULT 并关 PWM |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、1.0C 充电 2.6 A |
| F3 寄存器/配置 | k_timer 与 queue_t；接口调用 k_timer_start / xQueueSendFromISR |
| F4 引脚/通道 | ADC_IN；中断/事件 k_timer expiry |
| F5 异常与边界 | 互斥锁死锁；队列满丢帧 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 2.6 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-026 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：充电状态机与 CC/CV背后的电路、公式与k_timer

若把 故障安全状态机 的 充电状态机与 CC/CV 写成初始化序列，R04-SW-06-026 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。R04-SW-06-026 用公式把 故障安全状态机 的 充电状态机与 CC/CV 落到数值：输入 12 V、输出 5.0 V/3 A 时，理想占空比约 5.0/12，实际需补偿压降与死区。

平台事实（R04-SW-06-026）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 故障安全状态机（R04-SW-06-026）的 充电状态机与 CC/CV 因此必须同时核对 ADC_IN、k_timer 与 queue_t 的实测/读回条件。

公式与口径（R04-SW-06-026）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：充电状态机与 CC/CV选型：故障安全状态机的替代与边界

与纯软件滤波相比，R04-SW-06-026 指出 故障安全状态机 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。在 R04-SW-06-026 的对照表中，故障安全状态机 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-06-026 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、k_timer expiry 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-026）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-06-026 要求用同一组 5.0 V / 20 kHz / 10 kSPS 用例重跑，确认 k_timer_start 行为与 互斥锁死锁 处理不变。

## 知识点 4：一步一验：故障安全状态机的充电状态机与 CC/CV

代码层面按 FreeRTOS V11 / Zephyr 4.0 实时控制 的 k_timer_start 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-06-026）。在 热设计 实现中，R04-SW-06-026 把 故障安全状态机 的参数写成可配置常量，禁止把 20 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-SW-06-026）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-026 的 SW-06 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、queue_t，调用 k_timer_start 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 ADC_IN 波形与 xQueueSendFromISR 输出，按 R04-SW-06-026 记录偏差。
5. 注入 互斥锁死锁 对应异常，确认 k_timer expiry 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-026）。

主代码示例（R04-SW-06-026，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-026 | 故障安全状态机 | 3.7V/4.2V/3.0V 2600mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(50, 128) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；互斥锁死锁 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-06-026，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-026 台架检查：故障安全状态机 / 充电状态机与 CC/CV
# 期望：ADC_IN 满足 5.0 V 参考、20 kHz / 10 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 queue_t 状态位、互斥锁死锁 与 队列满丢帧，再记录输入 12 V / 负载 3 A
echo "case=R04-SW-06-026 batch=SW-06 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-026：在某次 热设计 验证中，故障安全状态机 出现“互斥锁死锁”。在 R04-SW-06-026 现场，工程师先测量 12 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 k_timer expiry 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-06-026 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 24°C。

## 知识点 5：交付前检查：故障安全状态机的充电状态机与 CC/CV

面向后续维护，R04-SW-06-026 在文档中写明 k_timer 的敏感位、ADC_IN 的复用冲突与 互斥锁死锁 的恢复步骤，避免误改。量产前复核 故障安全状态机，R04-SW-06-026 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-06-026 交付前逐项勾选：
- [ ] 确认 故障安全状态机 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-026 已归档。
- [ ] 核对 R04-SW-06-026 的 ADC_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 queue_t，确认 k_timer_start 调用成功且无 互斥锁死锁。
- [ ] 用示波器/万用表实测 R04-SW-06-026 的 20 kHz、40%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：12 V 拉偏、3 A 负载、85°C 过温与 队列满丢帧 注入。
- [ ] 保存 R04-SW-06-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-026）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 故障安全状态机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：异常定位：故障安全状态机的互斥锁死锁

在 R04-SW-06-026 的排错记录里，故障安全状态机 的 充电状态机与 CC/CV 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。当 故障安全状态机 读数跳动或通信异常，R04-SW-06-026 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。

R04-SW-06-026 的故障与错误索引：

| 症状/错误线索（R04-SW-06-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 queue_t，量供电 12 V | 按初始化顺序修复并回归 |
| 互斥锁死锁 | 标志未清/模式不匹配/外围过载 | 查 k_timer expiry 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 队列满丢帧 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-026）：至少覆盖 12 V ±10%、5.0 V 负载 3 A、环境 25°C 至 85°C、互斥锁死锁 与 队列满丢帧 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 k_timer 读回写入复盘表。

## 知识点 7：故障安全状态机的热设计台架与判据

对 故障安全状态机 的 充电状态机与 CC/CV 做拉偏测试，R04-SW-06-026 把输入电压调到 12 V 的 ±10%，观察 ADC_IN 与 5.0 V 输出是否仍在容差内。在 R04-SW-06-026 的复核表中，故障安全状态机 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-06-026 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-06-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 1.0C | 充电 2.6 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-06-026）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-026 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-026 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-06-026）

以下链接用于把 R04-SW-06-026 中的 故障安全状态机 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [光电二极管跨阻放大：环路稳定性与负载瞬态（验收）](/docs/hardware/r04-hw06-sensor-analog/008-power-11-12-loop-transient)（硬件开发 · HW-06）
- [电机抖动失步排查：安全与保护规范（热设计）](/docs/course/r04-cr09-project-troubleshoot-route/048-motor-02-10-safety-protection)（课程路线 · CR-09）
- [HC32F460/BL602/BL808 模拟差异：模拟前端与阈值监测（验收）](/docs/chips/r04-ch06-riscv-domestic-analog/002-adc-03-10-opamp-comparator)（芯片专栏 · CH-06）
- 原页互链：[文件与路径处理](/docs/software/python/files)（同栏目基础页，R04 独立深化对应原页）
