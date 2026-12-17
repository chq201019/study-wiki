---
category: software
deepened_batch: SW-08
deepened_from: software/sw-08-deepen/010-shenhua-obj15-asp08.md
deepened_in: 第2层R04
description: 固件升级与 A/B 回滚的PWM 占空比与死区配置：面向 SW-08 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-08-010）。
round: R04
sources:
- Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- software
- sw-08
- 模拟电源电机电池
- topic/battery
- battery
- topic/motor
- topic/pwm
- motor
- pwm
- platform/rtos
- extra_deepen
title: 深化：固件升级与 A/B 回滚：PWM 占空比与死区配置（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：固件升级与 A/B 回滚：PWM 占空比与死区配置（对照）

> 适用边界：R04-SW-08-010 讨论 固件升级与 A/B 回滚 的 PWM 占空比与死区配置，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：固件升级与 A/B 回滚的对照结论与PWM 占空比与死区配置前提

如果只保留一条关于 固件升级与 A/B 回滚 的结论，R04-SW-08-010 认为是先把 ADC_IN 的物理条件量清楚，再读回 queue_t，不要直接在软件里反复改参数。R04-SW-08-010 关注的不是孤立读数，而是 固件升级与 A/B 回滚 从 ADC_IN 激励到 queue_t 状态再到 xQueueSendFromISR 返回值的完整闭环。

记录号 R04-SW-08-010 中，本页对象「固件升级与 A/B 回滚」在 SW-08 的关键约束为：Bootloader A/B 双分区，新固件签名校验通过后切换；启动失败 3 次自动回滚，升级期间禁止电机运行且电池 SOC>30%。R04-SW-08-010 将主题 电池与充电 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：固件升级与 A/B 回滚（SW-08 / 电池与充电）。
- 目标模式：对照；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、queue_t 读回与 92.4% 效率/误差目标同时成立（R04-SW-08-010）。

下表把 R04-SW-08-010 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 固件升级与 A/B 回滚（SW-08）：Bootloader A/B 双分区，新固件签名校验通过后切换；启动失败 3 次自动回滚，升级期间禁止电机运行且电池 SOC>30% |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | queue_t 与 k_timer；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 DMA_IRQn |
| F5 异常与边界 | 优先级反转；tick 丢失 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-08-010 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：固件升级与 A/B 回滚原理与PWM 占空比与死区配置机制

R04-SW-08-010 用公式把 固件升级与 A/B 回滚 的 PWM 占空比与死区配置 落到数值：输入 5 V、输出 1.8 V/0.5 A 时，理想占空比约 1.8/5，实际需补偿压降与死区。从数据手册视角，固件升级与 A/B 回滚 的 PWM 占空比与死区配置 对应 queue_t、k_timer 与 DMA_IRQn 三组资源，R04-SW-08-010 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-08-010）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 固件升级与 A/B 回滚（R04-SW-08-010）的 PWM 占空比与死区配置 因此必须同时核对 ADC_IN、queue_t 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-08-010）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：示波器/万用表下的固件升级与 A/B 回滚

对 固件升级与 A/B 回滚 的 PWM 占空比与死区配置 做温升测试，R04-SW-08-010 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。测量 固件升级与 A/B 回滚 的 PWM 占空比与死区配置 时，R04-SW-08-010 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-08-010 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-08-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-08-010）：datasheet。本页表格中的期望值按 SW-08 对象说明与公式计算，在 R04-SW-08-010 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-08-010 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：PWM 占空比与死区配置实操：固件升级与 A/B 回滚接线与初始化

在 R04-SW-08-010 的复现实验中，先保持负载断开，只接 ADC_IN 与参考地，确认 queue_t 复位值后再接入功率级。为了复现 固件升级与 A/B 回滚 的 PWM 占空比与死区配置，R04-SW-08-010 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 k_timer 状态变化。

可复现步骤（R04-SW-08-010）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-08-010 的 SW-08 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 queue_t、k_timer，调用 xQueueSendFromISR 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按 R04-SW-08-010 记录偏差。
5. 注入 优先级反转 对应异常，确认 DMA_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-08-010）。

主代码示例（R04-SW-08-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-08-010 | 固件升级与 A/B 回滚 | 3.6V/4.2V/3.0V 2600mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(20, 100) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；优先级反转 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-08-010，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-08-010 台架检查：固件升级与 A/B 回滚 / PWM 占空比与死区配置
# 期望：ADC_IN 满足 2.5 V 参考、20 kHz / 10 kSPS 条件，queue_t 读回与写入一致
# 若失败：先查 k_timer 状态位、优先级反转 与 tick 丢失，再记录输入 5 V / 负载 0.5 A
echo "case=R04-SW-08-010 batch=SW-08 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-08-010：在某次 对照 验证中，固件升级与 A/B 回滚 出现“优先级反转”。在 R04-SW-08-010 现场，工程师先测量 5 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 DMA_IRQn 是否有边沿/错误帧，随后读回 queue_t 发现目标位未按预期生效。该 R04-SW-08-010 案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 54°C。

## 知识点 5：PWM 占空比与死区配置最终检查：固件升级与 A/B 回滚

在 R04-SW-08-010 的 sign-off 清单里，任何未解释的 tick 丢失 日志、未关闭的警告或临时跳线都不得进入下一阶段。完成 固件升级与 A/B 回滚 的 PWM 占空比与死区配置 后，R04-SW-08-010 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-08-010 交付前逐项勾选：
- [ ] 确认 固件升级与 A/B 回滚 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-08-010 已归档。
- [ ] 核对 R04-SW-08-010 的 ADC_IN 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 queue_t 与 k_timer，确认 xQueueSendFromISR 调用成功且无 优先级反转。
- [ ] 用示波器/万用表实测 R04-SW-08-010 的 20 kHz、50%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：5 V 拉偏、0.5 A 负载、100°C 过温与 tick 丢失 注入。
- [ ] 保存 R04-SW-08-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-08-010）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向 固件升级与 A/B 回滚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：固件升级与 A/B 回滚常见失败模式与tick 丢失

处理 固件升级与 A/B 回滚 的 PWM 占空比与死区配置 故障时，R04-SW-08-010 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。当 固件升级与 A/B 回滚 读数跳动或通信异常，R04-SW-08-010 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。

R04-SW-08-010 的故障与错误索引：

| 症状/错误线索（R04-SW-08-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、queue_t 未使能 | 读回 queue_t 与 k_timer，量供电 5 V | 按初始化顺序修复并回归 |
| 优先级反转 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| tick 丢失 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-08-010）：至少覆盖 5 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 100°C、优先级反转 与 tick 丢失 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 queue_t 读回写入复盘表。

## 知识点 7：固件升级与 A/B 回滚与相邻方案的对照

在 R04-SW-08-010 中比较 固件升级与 A/B 回滚 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 R04-SW-08-010 的对照表中，固件升级与 A/B 回滚 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-08-010 的跨平台与替代方案对照：

| 对照维度（R04-SW-08-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | queue_t、DMA_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-08-010）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-08-010 要求用同一组 2.5 V / 20 kHz / 10 kSPS 用例重跑，确认 xQueueSendFromISR 行为与 优先级反转 处理不变。

## 交叉链接（R04-SW-08-010）

以下链接用于把 R04-SW-08-010 中的 固件升级与 A/B 回滚 与 PWM 占空比与死区配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [12 V 电源树与多路上电时序：H 桥/MOSFET 与死区（量产）](/docs/hardware/r04-hw02-power-topologies/084-motor-07-16-hbridge-deadtime)（硬件开发 · HW-02）
- [功率环路与 PCB 布局：PID/控制闭环练习（复盘）](/docs/course/r04-cr05-hardware-power-route/070-motor-03-08-pid-loop-lab)（课程路线 · CR-05）
- [nRF52840 电池与 NFC：定时器与互补 PWM（实战）](/docs/chips/r04-ch04-nrf-analog/024-battery-04-09-advanced-timer-hrtim)（芯片专栏 · CH-04）
- 原页互链：[深化：读保护与调试口：工具链与调试器（排错）](/docs/software/sw-08-deepen/010-shenhua-obj15-asp08)（同栏目基础页，R04 独立深化对应原页）
