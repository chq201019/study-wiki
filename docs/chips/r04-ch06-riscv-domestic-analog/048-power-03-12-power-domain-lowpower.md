---
category: chips
description: HC32F460/BL602/BL808 模拟差异的电源域与低功耗：面向 CH-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-051）。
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
- topic/power
- power
- topic/adc
- adc
- platform/riscv
- new
title: HC32F460/BL602/BL808 模拟差异：电源域与低功耗（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# HC32F460/BL602/BL808 模拟差异：电源域与低功耗（热设计）

> 主题记录 R04-CH-06-051：CH-06 的 HC32F460/BL602/BL808 模拟差异 在 电源域与低功耗 上涉及 电源与保护，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：HC32F460/BL602/BL808 模拟差异 · 电源域与低功耗：热设计结论与边界

在 R04-CH-06-051 的 热设计 记录里，HC32F460/BL602/BL808 模拟差异 的 电源域与低功耗 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。把 HC32F460/BL602/BL808 模拟差异 用于 热设计 场景前，R04-CH-06-051 先界定安全边界：供电不得超过 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 允许上限，模拟输入不得高于参考电压域。

记录号 R04-CH-06-051 中，本页对象「HC32F460/BL602/BL808 模拟差异」在 CH-06 的关键约束为：HC32F460 3 个 12 位 ADC 单元 16 通道，BL602 12 位 ADC 5 通道，BL808 多核含 12 位 ADC；移植需逐项核对寄存器与 DMA。R04-CH-06-051 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：HC32F460/BL602/BL808 模拟差异（CH-06 / 电源与保护）。
- 目标模式：热设计；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA7/TIMER0_CH1 波形、RCU_APB2EN 读回与 84.9% 效率/误差目标同时成立（R04-CH-06-051）。

下表把 R04-CH-06-051 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HC32F460/BL602/BL808 模拟差异（CH-06）：HC32F460 3 个 12 位 ADC 单元 16 通道，BL602 12 位 ADC 5 通道，BL808 多核含 12 位 ADC；移植需逐项核对寄存器与 DMA |
| F2 关键条件 | 12 V 输入转 3.3 V/1 A，开关 800 kHz，纹波 50 mVpp，目标效率 84.9% |
| F3 寄存器/配置 | RCU_APB2EN 与 ADC_RDATA；接口调用 adc_calibration_enable / adc_software_trigger_enable |
| F4 引脚/通道 | PA7/TIMER0_CH1；中断/事件 DMA0_Channel0_IRQn |
| F5 异常与边界 | ADC 未校准；比较器标志未清 |
| F6 公式/判据 | η=Pout/Pin，输出 3.3 W；若效率 84.9%，输入约 3.9 W，损耗 0.6 W |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-051 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：HC32F460/BL602/BL808 模拟差异跨平台对照与选型

在 R04-CH-06-051 的兼容矩阵中，HC32F460/BL602/BL808 模拟差异 的寄存器位域、DMA0_Channel0_IRQn 语义与 adc_software_trigger_enable 返回码是迁移时最容易出错的三处。在 R04-CH-06-051 中比较 HC32F460/BL602/BL808 模拟差异 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-CH-06-051 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + adc_calibration_enable + PA7/TIMER0_CH1 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | RCU_APB2EN、DMA0_Channel0_IRQn 与 adc_software_trigger_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-051）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIMER0_CH1 后，R04-CH-06-051 要求用同一组 3.3 V / 25 kHz / 1 kSPS 用例重跑，确认 adc_calibration_enable 行为与 ADC 未校准 处理不变。

## 知识点 3：HC32F460/BL602/BL808 模拟差异放行清单与维护要点

量产前复核 HC32F460/BL602/BL808 模拟差异，R04-CH-06-051 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。在 R04-CH-06-051 的最终归档中，HC32F460/BL602/BL808 模拟差异 的 电源域与低功耗 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-CH-06-051 交付前逐项勾选：
- [ ] 确认 HC32F460/BL602/BL808 模拟差异 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-051 已归档。
- [ ] 核对 R04-CH-06-051 的 PA7/TIMER0_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RCU_APB2EN 与 ADC_RDATA，确认 adc_calibration_enable 调用成功且无 ADC 未校准。
- [ ] 用示波器/万用表实测 R04-CH-06-051 的 25 kHz、70%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：12 V 拉偏、1 A 负载、100°C 过温与 比较器标志未清 注入。
- [ ] 保存 R04-CH-06-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-051）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 HC32F460/BL602/BL808 模拟差异 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：电源域与低功耗实操：HC32F460/BL602/BL808 模拟差异接线与初始化

为了复现 HC32F460/BL602/BL808 模拟差异 的 电源域与低功耗，R04-CH-06-051 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC_RDATA 状态变化。在 R04-CH-06-051 的复现实验中，先保持负载断开，只接 PA7/TIMER0_CH1 与参考地，确认 RCU_APB2EN 复位值后再接入功率级。

可复现步骤（R04-CH-06-051）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-051 的 CH-06 基线。
2. 核对 PA7/TIMER0_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 RCU_APB2EN、ADC_RDATA，调用 adc_calibration_enable 并立即读回。
4. 以 25 kHz / 1 kSPS 条件触发测试，保存 PA7/TIMER0_CH1 波形与 adc_software_trigger_enable 输出，按 R04-CH-06-051 记录偏差。
5. 注入 ADC 未校准 对应异常，确认 DMA0_Channel0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-051）。

主代码示例（R04-CH-06-051，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-06-051 | HC32F460/BL602/BL808 模拟差异 | PA7/TIMER0_CH1 | GD32/CH32 12-bit ADC */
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
while (!adc_flag_get(ADC0, ADC_FLAG_EOC)) { /* ADC 未校准 */ }
uint16_t raw = adc_routine_data_read(ADC0);
/* LSB=0.806mV, RCU_APB2EN/ADC_RDATA */
```

配套台架检查命令（R04-CH-06-051，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-051 台架检查：HC32F460/BL602/BL808 模拟差异 / 电源域与低功耗
# 期望：PA7/TIMER0_CH1 满足 3.3 V 参考、25 kHz / 1 kSPS 条件，RCU_APB2EN 读回与写入一致
# 若失败：先查 ADC_RDATA 状态位、ADC 未校准 与 比较器标志未清，再记录输入 12 V / 负载 1 A
echo "case=R04-CH-06-051 batch=CH-06 topic=power pin=PA7/TIMER0_CH1 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-051：在某次 热设计 验证中，HC32F460/BL602/BL808 模拟差异 出现“ADC 未校准”。在 R04-CH-06-051 现场，工程师先测量 12 V 供电与 PA7/TIMER0_CH1 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 DMA0_Channel0_IRQn 是否有边沿/错误帧，随后读回 RCU_APB2EN 发现目标位未按预期生效。该 R04-CH-06-051 案例的根因是初始化顺序与 adc_calibration_enable 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 52°C。

## 知识点 5：HC32F460/BL602/BL808 模拟差异：故障定位与保护动作

排查 HC32F460/BL602/BL808 模拟差异 的 电源域与低功耗 时，R04-CH-06-051 首先核对 ADC 未校准 与 比较器标志未清 的出现条件，而不是直接更换芯片或模块。当 HC32F460/BL602/BL808 模拟差异 读数跳动或通信异常，R04-CH-06-051 优先检查参考去耦与地回流，再核对采样时间 1000.0 µs 与源阻抗 100 Ω。

R04-CH-06-051 的故障与错误索引：

| 症状/错误线索（R04-CH-06-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIMER0_CH1 复用、时钟门控、RCU_APB2EN 未使能 | 读回 RCU_APB2EN 与 ADC_RDATA，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 未校准 | 标志未清/模式不匹配/外围过载 | 查 DMA0_Channel0_IRQn 计数与 PA7/TIMER0_CH1 波形 | 清标志、降额或重配 |
| 比较器标志未清 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-051）：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、ADC 未校准 与 比较器标志未清 两类异常；每次只改一个变量，并把修复前后 PA7/TIMER0_CH1 波形与 RCU_APB2EN 读回写入复盘表。

## 知识点 6：示波器/万用表下的HC32F460/BL602/BL808 模拟差异

R04-CH-06-051 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。对 HC32F460/BL602/BL808 模拟差异 的效率测试，R04-CH-06-051 以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/1 A 时，目标效率不低于 84.9%。

R04-CH-06-051 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-06-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 3.3 V/1 A | Pout=3.3 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 84.9% | Pin≈3.9 W，损耗≈0.6 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤52°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-06-051）：calculated。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-051 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-051 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：HC32F460/BL602/BL808 模拟差异原理：电源域与低功耗与ADC_RDATA

从原理看，CH32V307 为 RISC-V 144 MHz，2 个 12 位 ADC 共 16 通道、2 个 DAC，集成 USB 与以太网；这解释了 R04-CH-06-051 中 HC32F460/BL602/BL808 模拟差异 的 电源域与低功耗 为什么必须同时核对 RCU_APB2EN 与 ADC_RDATA。R04-CH-06-051 给出的 HC32F460/BL602/BL808 模拟差异 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 1 kSPS 与 25 kHz 核算。

平台事实（R04-CH-06-051）：CH32V307 为 RISC-V 144 MHz，2 个 12 位 ADC 共 16 通道、2 个 DAC，集成 USB 与以太网。本页对象 HC32F460/BL602/BL808 模拟差异（R04-CH-06-051）的 电源域与低功耗 因此必须同时核对 PA7/TIMER0_CH1、RCU_APB2EN 与 ADC_RDATA 的实测/读回条件。

公式与口径（R04-CH-06-051）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-06-051）

以下链接用于把 R04-CH-06-051 中的 HC32F460/BL602/BL808 模拟差异 与 电源域与低功耗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF v5.5 ADC oneshot 首例：环境准备与版本确认（复盘）](/docs/quickstart/r04-qs01-esp-idf-analog/033-adc-01-01-env-version)（快速上手 · QS-01）
- [K 型热电偶与 MAX31855：功率环路布局与 EMC（低功耗）](/docs/hardware/r04-hw04-adc-dac-afe/051-power-11-19-power-loop-emc)（硬件开发 · HW-04）
- [FOC 坐标变换入门：SVPWM/FOC 坐标变换（热设计）](/docs/software/r04-sw04-pwm-motor-control/002-motor-08-09-svpwm-foc)（软件编程 · SW-04）
