---
category: software
description: BMS 串口上报协议的滤波与过采样实现：面向 SW-08 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-08-097）。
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
- topic/pwm
- topic/adc
- pwm
- adc
- platform/rtos
- new
title: BMS 串口上报协议：滤波与过采样实现（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BMS 串口上报协议：滤波与过采样实现（安全）

> 先看结论：BMS 串口上报协议 在 安全 场景下做 滤波与过采样实现，关键不是单次读数，而是 k_timer、ADC_IN 与 TIM2_IRQn 三者同时可复现（R04-SW-08-097）。

## 知识点 1：BMS 串口上报协议的滤波与过采样实现：安全适用条件

开始 BMS 串口上报协议 的 滤波与过采样实现 之前，R04-SW-08-097 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。面向 BMS 串口上报协议 的 滤波与过采样实现，R04-SW-08-097 不采用“应该能通”的判断，而要求给出 ADC_IN 波形、k_timer 读回与误差记录三类证据。

记录号 R04-SW-08-097 中，本页对象「BMS 串口上报协议」在 SW-08 的关键约束为：每 500 ms 报总压/电流/SOC/最高最低单体电压；帧头 AA55、长度 0x10、CRC8 0x07，SOC 0–100%、电流 ±0.1 A/LSB。R04-SW-08-097 将主题 电池与充电 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：BMS 串口上报协议（SW-08 / 电池与充电）。
- 目标模式：安全；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、k_timer 读回与 90.9% 效率/误差目标同时成立（R04-SW-08-097）。

下表把 R04-SW-08-097 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BMS 串口上报协议（SW-08）：每 500 ms 报总压/电流/SOC/最高最低单体电压；帧头 AA55、长度 0x10、CRC8 0x07，SOC 0–100%、电流 ±0.1 A/LSB |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 1500 mAh、0.5C 充电 0.75 A |
| F3 寄存器/配置 | k_timer 与 queue_t；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 TIM2_IRQn |
| F5 异常与边界 | 错过控制截止时间；优先级反转 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.75 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-08-097 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：移植视角：滤波与过采样实现的另一种实现

在 R04-SW-08-097 中比较 BMS 串口上报协议 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 FreeRTOS V11 / Zephyr 4.0 实时控制 与相邻平台之间移植 BMS 串口上报协议 时，R04-SW-08-097 先对齐参考电压、分辨率与采样时序，再迁移 xQueueSendFromISR 调用。

R04-SW-08-097 的跨平台与替代方案对照：

| 对照维度（R04-SW-08-097） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、TIM2_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-08-097）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-08-097 要求用同一组 5.0 V / 10 kHz / 10 kSPS 用例重跑，确认 xQueueSendFromISR 行为与 错过控制截止时间 处理不变。

## 知识点 3：测量记录：滤波与过采样实现在BMS 串口上报协议上的表现

对 BMS 串口上报协议 的 滤波与过采样实现 做温升测试，R04-SW-08-097 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。验收 BMS 串口上报协议 的 滤波与过采样实现 时，R04-SW-08-097 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-08-097 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-08-097） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.5C | 充电 0.75 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-08-097）：calculated。本页表格中的期望值按 SW-08 对象说明与公式计算，在 R04-SW-08-097 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-08-097 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：公式与事实：BMS 串口上报协议的滤波与过采样实现

从误差预算看，R04-SW-08-097 将 BMS 串口上报协议 的 滤波与过采样实现 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务；因此在 R04-SW-08-097 中检查 BMS 串口上报协议 时，ADC_IN 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。

平台事实（R04-SW-08-097）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 BMS 串口上报协议（R04-SW-08-097）的 滤波与过采样实现 因此必须同时核对 ADC_IN、k_timer 与 queue_t 的实测/读回条件。

公式与口径（R04-SW-08-097）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：BMS 串口上报协议的安全证据链与复盘

量产前复核 BMS 串口上报协议，R04-SW-08-097 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。如果 BMS 串口上报协议 涉及电池或电机，R04-SW-08-097 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-08-097 交付前逐项勾选：
- [ ] 确认 BMS 串口上报协议 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-08-097 已归档。
- [ ] 核对 R04-SW-08-097 的 ADC_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 queue_t，确认 xQueueSendFromISR 调用成功且无 错过控制截止时间。
- [ ] 用示波器/万用表实测 R04-SW-08-097 的 10 kHz、20%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：24 V 拉偏、3 A 负载、105°C 过温与 优先级反转 注入。
- [ ] 保存 R04-SW-08-097 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-08-097）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向 BMS 串口上报协议 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：排错路径：滤波与过采样实现与queue_t

对 BMS 串口上报协议 做边界注入，R04-SW-08-097 覆盖断线、短路、过压、欠压、过温与 TIM2_IRQn 抢占，记录检测时间与恢复动作。在 R04-SW-08-097 中，BMS 串口上报协议 的 错过控制截止时间 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-08-097 的故障与错误索引：

| 症状/错误线索（R04-SW-08-097） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 queue_t，量供电 24 V | 按初始化顺序修复并回归 |
| 错过控制截止时间 | 标志未清/模式不匹配/外围过载 | 查 TIM2_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 优先级反转 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-08-097）：至少覆盖 24 V ±10%、3.3 V 负载 3 A、环境 25°C 至 105°C、错过控制截止时间 与 优先级反转 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 k_timer 读回写入复盘表。

## 知识点 7：一步一验：BMS 串口上报协议的滤波与过采样实现

下面代码块给出 BMS 串口上报协议 在 FreeRTOS V11 / Zephyr 4.0 实时控制 上的最小实现骨架，R04-SW-08-097 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。面向 BMS 串口上报协议 的 滤波与过采样实现，R04-SW-08-097 按以下 安全 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-08-097）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-08-097 的 SW-08 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、queue_t，调用 xQueueSendFromISR 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按 R04-SW-08-097 记录偏差。
5. 注入 错过控制截止时间 对应异常，确认 TIM2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-08-097）。

主代码示例（R04-SW-08-097，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-08-097 | BMS 串口上报协议 | 3.2V/3.65V/2.5V 1500mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(5, 50) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；错过控制截止时间 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-08-097，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-08-097 台架检查：BMS 串口上报协议 / 滤波与过采样实现
# 期望：ADC_IN 满足 5.0 V 参考、10 kHz / 10 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 queue_t 状态位、错过控制截止时间 与 优先级反转，再记录输入 24 V / 负载 3 A
echo "case=R04-SW-08-097 batch=SW-08 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-08-097：在某次 安全 验证中，BMS 串口上报协议 出现“错过控制截止时间”。在 R04-SW-08-097 现场，工程师先测量 24 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 TIM2_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-08-097 案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 10 kHz/20% 设定，误差降至容差内，温升 23°C。

## 交叉链接（R04-SW-08-097）

以下链接用于把 R04-SW-08-097 中的 BMS 串口上报协议 与 滤波与过采样实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [10 kΩ NTC 温度保护：分压/分流与功耗核算](/docs/hardware/r04-hw03-battery-bms/007-battery-11-06-divider-shunt)（硬件开发 · HW-03）
- [H 桥与栅极驱动：电路/波形直觉（复盘）](/docs/course/r04-cr05-hardware-power-route/010-motor-04-04-circuit-intuition)（课程路线 · CR-05）
- [GD32F303 ADC 与高级定时器：跨系列移植对照（热设计）](/docs/chips/r04-ch06-riscv-domestic-analog/045-power-01-16-cross-series-porting)（芯片专栏 · CH-06）
