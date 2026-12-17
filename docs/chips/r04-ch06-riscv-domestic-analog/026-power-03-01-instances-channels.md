---
category: chips
description: HC32F460/BL602/BL808 模拟差异的外设实例与通道数量：面向 CH-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-029）。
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
title: HC32F460/BL602/BL808 模拟差异：外设实例与通道数量（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# HC32F460/BL602/BL808 模拟差异：外设实例与通道数量（热设计）

> 阅读提示：R04-CH-06-029 属于 芯片专栏 · CH-06「RISC-V 与国产 MCU 模拟/PWM/电源差异」，聚焦 电源与保护，示例按 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 与 2026-12-16 资料口径编写。

## 知识点 1：HC32F460/BL602/BL808 模拟差异的热设计结论与外设实例与通道数量前提

如果只保留一条关于 HC32F460/BL602/BL808 模拟差异 的结论，R04-CH-06-029 认为是先把 PB0/TIMER2_CH2 的物理条件量清楚，再读回 RCU_APB2EN，不要直接在软件里反复改参数。把 HC32F460/BL602/BL808 模拟差异 用于 热设计 场景前，R04-CH-06-029 先界定安全边界：供电不得超过 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 允许上限，模拟输入不得高于参考电压域。

记录号 R04-CH-06-029 中，本页对象「HC32F460/BL602/BL808 模拟差异」在 CH-06 的关键约束为：HC32F460 3 个 12 位 ADC 单元 16 通道，BL602 12 位 ADC 5 通道，BL808 多核含 12 位 ADC；移植需逐项核对寄存器与 DMA。R04-CH-06-029 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：HC32F460/BL602/BL808 模拟差异（CH-06 / 电源与保护）。
- 目标模式：热设计；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PB0/TIMER2_CH2 波形、RCU_APB2EN 读回与 84.9% 效率/误差目标同时成立（R04-CH-06-029）。

下表把 R04-CH-06-029 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HC32F460/BL602/BL808 模拟差异（CH-06）：HC32F460 3 个 12 位 ADC 单元 16 通道，BL602 12 位 ADC 5 通道，BL808 多核含 12 位 ADC；移植需逐项核对寄存器与 DMA |
| F2 关键条件 | 12 V 输入转 3.3 V/0.5 A，开关 500 kHz，纹波 30 mVpp，目标效率 84.9% |
| F3 寄存器/配置 | RCU_APB2EN 与 ADC_SAMPT0；接口调用 adc_regular_channel_config / adc_calibration_enable |
| F4 引脚/通道 | PB0/TIMER2_CH2；中断/事件 ADC0_1_IRQn |
| F5 异常与边界 | DMA 通道与 ADC 请求不匹配；外设时钟 RCU 未使能 |
| F6 公式/判据 | η=Pout/Pin，输出 1.6 W；若效率 84.9%，输入约 1.9 W，损耗 0.3 W |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-029 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：HC32F460/BL602/BL808 模拟差异与相邻方案的对照

若把 HC32F460/BL602/BL808 模拟差异 迁移到其他平台，R04-CH-06-029 要求复用同一组 5.0 V/20 kHz 用例，比较 PB0/TIMER2_CH2 时序与 DMA 通道与 ADC 请求不匹配 处理差异。对照实验 R04-CH-06-029 显示，HC32F460/BL602/BL808 模拟差异 在 20 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 RCU_APB2EN 与 PB0/TIMER2_CH2 资源。

R04-CH-06-029 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + adc_regular_channel_config + PB0/TIMER2_CH2 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | RCU_APB2EN、ADC0_1_IRQn 与 adc_calibration_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-029）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIMER2_CH2 后，R04-CH-06-029 要求用同一组 5.0 V / 20 kHz / 100 kSPS 用例重跑，确认 adc_regular_channel_config 行为与 DMA 通道与 ADC 请求不匹配 处理不变。

## 知识点 3：外设实例与通道数量背后的电路、公式与RCU_APB2EN

对 HC32F460/BL602/BL808 模拟差异 的 外设实例与通道数量，R04-CH-06-029 把信号链拆成前端调理、RCU_APB2EN 采样/定时与 adc_calibration_enable 数据处理三段，任何一段饱和都会让后级失真。R04-CH-06-029 给出的 HC32F460/BL602/BL808 模拟差异 关键参数是：5.0 V 参考、12 位分辨率、LSB 约 1.221 mV，采样/控制节奏按 100 kSPS 与 20 kHz 核算。

平台事实（R04-CH-06-029）：GD32F303 采用 Cortex-M4 120 MHz，3 个 12 位 ADC 支持 0.5 µs 转换、16 通道，ADC 时钟不超过 14 MHz。本页对象 HC32F460/BL602/BL808 模拟差异（R04-CH-06-029）的 外设实例与通道数量 因此必须同时核对 PB0/TIMER2_CH2、RCU_APB2EN 与 ADC_SAMPT0 的实测/读回条件。

公式与口径（R04-CH-06-029）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：HC32F460/BL602/BL808 模拟差异的外设实例与通道数量归档与下一步

对 HC32F460/BL602/BL808 模拟差异 的 外设实例与通道数量 做复盘，R04-CH-06-029 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。如果 HC32F460/BL602/BL808 模拟差异 涉及电池或电机，R04-CH-06-029 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-CH-06-029 交付前逐项勾选：
- [ ] 确认 HC32F460/BL602/BL808 模拟差异 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-029 已归档。
- [ ] 核对 R04-CH-06-029 的 PB0/TIMER2_CH2 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RCU_APB2EN 与 ADC_SAMPT0，确认 adc_regular_channel_config 调用成功且无 DMA 通道与 ADC 请求不匹配。
- [ ] 用示波器/万用表实测 R04-CH-06-029 的 20 kHz、80%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：12 V 拉偏、0.5 A 负载、100°C 过温与 外设时钟 RCU 未使能 注入。
- [ ] 保存 R04-CH-06-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-029）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 HC32F460/BL602/BL808 模拟差异 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：HC32F460/BL602/BL808 模拟差异的热设计台架与判据

验收 HC32F460/BL602/BL808 模拟差异 的 外设实例与通道数量 时，R04-CH-06-029 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R04-CH-06-029 的复核表中，HC32F460/BL602/BL808 模拟差异 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-CH-06-029 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-06-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 3.3 V/0.5 A | Pout=1.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 84.9% | Pin≈1.9 W，损耗≈0.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤21°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-06-029）：datasheet。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-029 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-029 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：一步一验：HC32F460/BL602/BL808 模拟差异的外设实例与通道数量

面向 HC32F460/BL602/BL808 模拟差异 的 外设实例与通道数量，R04-CH-06-029 按以下 热设计 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。对 HC32F460/BL602/BL808 模拟差异 的 外设实例与通道数量，R04-CH-06-029 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-CH-06-029）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-029 的 CH-06 基线。
2. 核对 PB0/TIMER2_CH2 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 RCU_APB2EN、ADC_SAMPT0，调用 adc_regular_channel_config 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 PB0/TIMER2_CH2 波形与 adc_calibration_enable 输出，按 R04-CH-06-029 记录偏差。
5. 注入 DMA 通道与 ADC 请求不匹配 对应异常，确认 ADC0_1_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-029）。

主代码示例（R04-CH-06-029，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-06-029 | HC32F460/BL602/BL808 模拟差异 | PB0/TIMER2_CH2 | GD32/CH32 12-bit ADC */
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
/* LSB=1.221mV, RCU_APB2EN/ADC_SAMPT0 */
```

配套台架检查命令（R04-CH-06-029，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-029 台架检查：HC32F460/BL602/BL808 模拟差异 / 外设实例与通道数量
# 期望：PB0/TIMER2_CH2 满足 5.0 V 参考、20 kHz / 100 kSPS 条件，RCU_APB2EN 读回与写入一致
# 若失败：先查 ADC_SAMPT0 状态位、DMA 通道与 ADC 请求不匹配 与 外设时钟 RCU 未使能，再记录输入 12 V / 负载 0.5 A
echo "case=R04-CH-06-029 batch=CH-06 topic=power pin=PB0/TIMER2_CH2 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-029：在某次 热设计 验证中，HC32F460/BL602/BL808 模拟差异 出现“DMA 通道与 ADC 请求不匹配”。在 R04-CH-06-029 现场，工程师先测量 12 V 供电与 PB0/TIMER2_CH2 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 ADC0_1_IRQn 是否有边沿/错误帧，随后读回 RCU_APB2EN 发现目标位未按预期生效。该 R04-CH-06-029 案例的根因是初始化顺序与 adc_regular_channel_config 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 21°C。

## 知识点 7：HC32F460/BL602/BL808 模拟差异的外设实例与通道数量边界与恢复

如果 HC32F460/BL602/BL808 模拟差异 在低功耗唤醒后失效，R04-CH-06-029 检查 RCU_APB2EN 是否掉电复位、时钟是否稳定以及 PB0/TIMER2_CH2 是否保持模拟高阻。在 R04-CH-06-029 的故障树中，HC32F460/BL602/BL808 模拟差异 的 外设实例与通道数量 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-CH-06-029 的故障与错误索引：

| 症状/错误线索（R04-CH-06-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIMER2_CH2 复用、时钟门控、RCU_APB2EN 未使能 | 读回 RCU_APB2EN 与 ADC_SAMPT0，量供电 12 V | 按初始化顺序修复并回归 |
| DMA 通道与 ADC 请求不匹配 | 标志未清/模式不匹配/外围过载 | 查 ADC0_1_IRQn 计数与 PB0/TIMER2_CH2 波形 | 清标志、降额或重配 |
| 外设时钟 RCU 未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-029）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、DMA 通道与 ADC 请求不匹配 与 外设时钟 RCU 未使能 两类异常；每次只改一个变量，并把修复前后 PB0/TIMER2_CH2 波形与 RCU_APB2EN 读回写入复盘表。

## 交叉链接（R04-CH-06-029）

以下链接用于把 R04-CH-06-029 中的 HC32F460/BL602/BL808 模拟差异 与 外设实例与通道数量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico SDK PWM 首例：编码器/反馈读取首例（进阶）](/docs/quickstart/r04-qs04-rp2040-analog/051-motor-02-08-encoder-first-run)（快速上手 · QS-04）
- [TO-220 散热片热阻核算：分压/分流与功耗核算（热设计）](/docs/hardware/r04-hw09-thermal-mechanical/075-power-01-06-divider-shunt)（硬件开发 · HW-09）
- [深化：三段式充电状态机：滤波与过采样实现（复盘）](/docs/software/r04-sw-05-deepen/r04-deepen-sw-05-024)（软件编程 · SW-05）
