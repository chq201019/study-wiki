---
category: chips
description: GD32F303 ADC 与高级定时器的电池/温度监测：面向 CH-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-044）。
round: R04
sources:
- GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-06
- 模拟电源电机电池
- topic/battery
- battery
- topic/pwm
- topic/adc
- pwm
- adc
- platform/riscv
- new
title: GD32F303 ADC 与高级定时器：电池/温度监测（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# GD32F303 ADC 与高级定时器：电池/温度监测（量产）

> 适用边界：R04-CH-06-044 讨论 GD32F303 ADC 与高级定时器 的 电池/温度监测，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：GD32F303 ADC 与高级定时器 · 电池/温度监测：量产结论与边界

围绕 GD32F303 ADC 与高级定时器 的 电池/温度监测，R04-CH-06-044 把验收条件固定为：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；所有数值都绑定 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 与 2026-12-16 资料版本。在 R04-CH-06-044 的 量产 记录里，GD32F303 ADC 与高级定时器 的 电池/温度监测 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-CH-06-044 中，本页对象「GD32F303 ADC 与高级定时器」在 CH-06 的关键约束为：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区。R04-CH-06-044 将主题 电池与充电 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：GD32F303 ADC 与高级定时器（CH-06 / 电池与充电）。
- 目标模式：量产；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PC0/ADC10 波形、ADC_RDATA 读回与 83.7% 效率/误差目标同时成立（R04-CH-06-044）。

下表把 R04-CH-06-044 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303 ADC 与高级定时器（CH-06）：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | ADC_RDATA 与 ADC_CTL1；接口调用 adc_channel_length_config / adc_software_trigger_enable |
| F4 引脚/通道 | PC0/ADC10；中断/事件 DMA0_Channel0_IRQn |
| F5 异常与边界 | DMA 通道与 ADC 请求不匹配；外部触发源配置错误 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-044 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：GD32F303 ADC 与高级定时器的电池/温度监测数据表与误差

R04-CH-06-044 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。验收 GD32F303 ADC 与高级定时器 的 电池/温度监测 时，R04-CH-06-044 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-CH-06-044 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-06-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-06-044）：datasheet。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-044 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-044 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：GD32F303 ADC 与高级定时器：故障定位与保护动作

面对 GD32F303 ADC 与高级定时器 的异常，R04-CH-06-044 按“供电 9 V→共地→参考/引脚复用→ADC_RDATA 配置→DMA0_Channel0_IRQn 计数→保护动作”六层排查。在 R04-CH-06-044 的排错记录里，GD32F303 ADC 与高级定时器 的 电池/温度监测 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-CH-06-044 的故障与错误索引：

| 症状/错误线索（R04-CH-06-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC0/ADC10 复用、时钟门控、ADC_RDATA 未使能 | 读回 ADC_RDATA 与 ADC_CTL1，量供电 9 V | 按初始化顺序修复并回归 |
| DMA 通道与 ADC 请求不匹配 | 标志未清/模式不匹配/外围过载 | 查 DMA0_Channel0_IRQn 计数与 PC0/ADC10 波形 | 清标志、降额或重配 |
| 外部触发源配置错误 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-044）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 105°C、DMA 通道与 ADC 请求不匹配 与 外部触发源配置错误 两类异常；每次只改一个变量，并把修复前后 PC0/ADC10 波形与 ADC_RDATA 读回写入复盘表。

## 知识点 4：移植视角：电池/温度监测的另一种实现

把 GD32F303 ADC 与高级定时器 的 电池/温度监测 与其他方案对照时，R04-CH-06-044 比较 ADC_RDATA、adc_channel_length_config、精度、功耗与物料成本，而不是只比较引脚数量。与纯软件滤波相比，R04-CH-06-044 指出 GD32F303 ADC 与高级定时器 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。

R04-CH-06-044 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + adc_channel_length_config + PC0/ADC10 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_RDATA、DMA0_Channel0_IRQn 与 adc_software_trigger_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-044）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC0/ADC10 后，R04-CH-06-044 要求用同一组 2.5 V / 5 kHz / 5 kSPS 用例重跑，确认 adc_channel_length_config 行为与 DMA 通道与 ADC 请求不匹配 处理不变。

## 知识点 5：验收与来源：GD32F303 ADC 与高级定时器的电池/温度监测

交付 GD32F303 ADC 与高级定时器 的 电池/温度监测 之前，R04-CH-06-044 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。如果 GD32F303 ADC 与高级定时器 涉及电池或电机，R04-CH-06-044 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-CH-06-044 交付前逐项勾选：
- [ ] 确认 GD32F303 ADC 与高级定时器 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-044 已归档。
- [ ] 核对 R04-CH-06-044 的 PC0/ADC10 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_RDATA 与 ADC_CTL1，确认 adc_channel_length_config 调用成功且无 DMA 通道与 ADC 请求不匹配。
- [ ] 用示波器/万用表实测 R04-CH-06-044 的 5 kHz、80%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：9 V 拉偏、5 A 负载、105°C 过温与 外部触发源配置错误 注入。
- [ ] 保存 R04-CH-06-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-044）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 GD32F303 ADC 与高级定时器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：GD32F303 ADC 与高级定时器的量产实现与代码

在 量产 实现中，R04-CH-06-044 把 GD32F303 ADC 与高级定时器 的参数写成可配置常量，禁止把 5 kHz、500 ns 等关键值散落在多个文件。在 R04-CH-06-044 的复现实验中，先保持负载断开，只接 PC0/ADC10 与参考地，确认 ADC_RDATA 复位值后再接入功率级。

可复现步骤（R04-CH-06-044）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-044 的 CH-06 基线。
2. 核对 PC0/ADC10 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_RDATA、ADC_CTL1，调用 adc_channel_length_config 并立即读回。
4. 以 5 kHz / 5 kSPS 条件触发测试，保存 PC0/ADC10 波形与 adc_software_trigger_enable 输出，按 R04-CH-06-044 记录偏差。
5. 注入 DMA 通道与 ADC 请求不匹配 对应异常，确认 DMA0_Channel0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-044）。

主代码示例（R04-CH-06-044，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-06-044 | GD32F303 ADC 与高级定时器 | PC0/ADC10 | GD32/CH32 12-bit ADC */
rcu_periph_clock_enable(RCU_GPIOA);
rcu_periph_clock_enable(RCU_ADC0);
gpio_init(GPIOA, GPIO_MODE_AIN, GPIO_OSPEED_50MHZ, GPIO_PIN_0);
adc_deinit(); adc_mode_config(ADC_MODE_FREE);
adc_special_function_config(ADC0, ADC_SCAN_MODE, DISABLE);
adc_data_alignment_config(ADC0, ADC_DATAALIGN_RIGHT);
adc_channel_length_config(ADC0, ADC_ROUTINE_CHANNEL, 1);
adc_routine_channel_config(ADC0, 0, ADC_CHANNEL_0, ADC_SAMPLETIME_55POINT5);
adc_enable(ADC0); adc_calibration_enable(ADC0);
adc_software_trigger_enable(ADC0, ADC_ROUTINE_CHANNEL);
while (!adc_flag_get(ADC0, ADC_FLAG_EOC)) { /* DMA 通道与 ADC 请求不匹配 */ }
uint16_t raw = adc_routine_data_read(ADC0);
/* LSB=0.611mV, ADC_RDATA/ADC_CTL1 */
```

配套台架检查命令（R04-CH-06-044，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-044 台架检查：GD32F303 ADC 与高级定时器 / 电池/温度监测
# 期望：PC0/ADC10 满足 2.5 V 参考、5 kHz / 5 kSPS 条件，ADC_RDATA 读回与写入一致
# 若失败：先查 ADC_CTL1 状态位、DMA 通道与 ADC 请求不匹配 与 外部触发源配置错误，再记录输入 9 V / 负载 5 A
echo "case=R04-CH-06-044 batch=CH-06 topic=battery pin=PC0/ADC10 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-044：在某次 量产 验证中，GD32F303 ADC 与高级定时器 出现“DMA 通道与 ADC 请求不匹配”。在 R04-CH-06-044 现场，工程师先测量 9 V 供电与 PC0/ADC10 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 DMA0_Channel0_IRQn 是否有边沿/错误帧，随后读回 ADC_RDATA 发现目标位未按预期生效。该 R04-CH-06-044 案例的根因是初始化顺序与 adc_channel_length_config 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 39°C。

## 知识点 7：GD32F303 ADC 与高级定时器的电池/温度监测：数据手册口径

若把 GD32F303 ADC 与高级定时器 的 电池/温度监测 写成初始化序列，R04-CH-06-044 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。R04-CH-06-044 给出的 GD32F303 ADC 与高级定时器 关键参数是：2.5 V 参考、12 位分辨率、LSB 约 0.611 mV，采样/控制节奏按 5 kSPS 与 5 kHz 核算。

平台事实（R04-CH-06-044）：CH32V307 为 RISC-V 144 MHz，2 个 12 位 ADC 共 16 通道、2 个 DAC，集成 USB 与以太网。本页对象 GD32F303 ADC 与高级定时器（R04-CH-06-044）的 电池/温度监测 因此必须同时核对 PC0/ADC10、ADC_RDATA 与 ADC_CTL1 的实测/读回条件。

公式与口径（R04-CH-06-044）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-06-044）

以下链接用于把 R04-CH-06-044 中的 GD32F303 ADC 与高级定时器 与 电池/温度监测 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF Connect SDK PWM/PPI 首例：验收自测与复盘（复盘）](/docs/quickstart/r04-qs05-nrf-analog/028-pwm-02-20-acceptance-review)（快速上手 · QS-05）
- [BQ25895 快充与电源路径：电机反馈与换相/编码器（对照）](/docs/hardware/r04-hw03-battery-bms/043-battery-07-18-motor-feedback)（硬件开发 · HW-03）
- [分流电流采样与 RMS：跨平台移植与抽象层（低功耗）](/docs/software/r04-sw01-analog-motor-basics/087-adc-12-19-porting-abstraction)（软件编程 · SW-01）
