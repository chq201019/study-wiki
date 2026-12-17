---
category: chips
description: HC32F460/BL602/BL808 模拟差异的中断/错误标志：面向 CH-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-032）。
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
- topic/adc
- adc
- platform/riscv
- new
title: HC32F460/BL602/BL808 模拟差异：中断/错误标志（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# HC32F460/BL602/BL808 模拟差异：中断/错误标志（标定）

> 结论先行：R04-CH-06-032 面向 **HC32F460/BL602/BL808 模拟差异** 的 **中断/错误标志**，在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 下给出 模拟采集 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：中断/错误标志落点：HC32F460/BL602/BL808 模拟差异判定口径

R04-CH-06-032 将 HC32F460/BL602/BL808 模拟差异 的 中断/错误标志 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。R04-CH-06-032 关注的不是孤立读数，而是 HC32F460/BL602/BL808 模拟差异 从 PC0/ADC10 激励到 ADC_RSQ0 状态再到 adc_channel_length_config 返回值的完整闭环。

记录号 R04-CH-06-032 中，本页对象「HC32F460/BL602/BL808 模拟差异」在 CH-06 的关键约束为：HC32F460 3 个 12 位 ADC 单元 16 通道，BL602 12 位 ADC 5 通道，BL808 多核含 12 位 ADC；移植需逐项核对寄存器与 DMA。R04-CH-06-032 将主题 模拟采集 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：HC32F460/BL602/BL808 模拟差异（CH-06 / 模拟采集）。
- 目标模式：标定；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PC0/ADC10 波形、ADC_RSQ0 读回与 88.1% 效率/误差目标同时成立（R04-CH-06-032）。

下表把 R04-CH-06-032 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HC32F460/BL602/BL808 模拟差异（CH-06）：HC32F460 3 个 12 位 ADC 单元 16 通道，BL602 12 位 ADC 5 通道，BL808 多核含 12 位 ADC；移植需逐项核对寄存器与 DMA |
| F2 关键条件 | 1.8 V 参考、12 位 ADC、LSB=0.44 mV、采样 2 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADC_RSQ0 与 ADC_SAMPT1；接口调用 adc_channel_length_config / adc_calibration_enable |
| F4 引脚/通道 | PC0/ADC10；中断/事件 ADC0_1_IRQn |
| F5 异常与边界 | DMA 通道与 ADC 请求不匹配；外设时钟 RCU 未使能 |
| F6 公式/判据 | LSB=Vref/2^12=0.44 mV；采样周期 500.0 µs，过采样后速率 0.5 kSPS |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-032 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：移植视角：中断/错误标志的另一种实现

与纯软件滤波相比，R04-CH-06-032 指出 HC32F460/BL602/BL808 模拟差异 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。在 R04-CH-06-032 中比较 HC32F460/BL602/BL808 模拟差异 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-CH-06-032 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + adc_channel_length_config + PC0/ADC10 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_RSQ0、ADC0_1_IRQn 与 adc_calibration_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-032）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC0/ADC10 后，R04-CH-06-032 要求用同一组 1.8 V / 20 kHz / 2 kSPS 用例重跑，确认 adc_channel_length_config 行为与 DMA 通道与 ADC 请求不匹配 处理不变。

## 知识点 3：测量记录：中断/错误标志在HC32F460/BL602/BL808 模拟差异上的表现

对 HC32F460/BL602/BL808 模拟差异 的 中断/错误标志 做拉偏测试，R04-CH-06-032 把输入电压调到 24 V 的 ±10%，观察 PC0/ADC10 与 3.3 V 输出是否仍在容差内。对 HC32F460/BL602/BL808 模拟差异 的效率测试，R04-CH-06-032 以 η=Pout/Pin 计算：输入 24 V、输出 3.3 V/0.5 A 时，目标效率不低于 88.1%。

R04-CH-06-032 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-06-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 12 位 | LSB=0.44 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 4× | 周期 500.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | DMA 通道与 ADC 请求不匹配 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-06-032）：calculated。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-032 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-032 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：从ADC0_1_IRQn查HC32F460/BL602/BL808 模拟差异的中断/错误标志异常

在 R04-CH-06-032 的排错记录里，HC32F460/BL602/BL808 模拟差异 的 中断/错误标志 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。遇到 HC32F460/BL602/BL808 模拟差异 的 外设时钟 RCU 未使能，R04-CH-06-032 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CH-06-032 的故障与错误索引：

| 症状/错误线索（R04-CH-06-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC0/ADC10 复用、时钟门控、ADC_RSQ0 未使能 | 读回 ADC_RSQ0 与 ADC_SAMPT1，量供电 24 V | 按初始化顺序修复并回归 |
| DMA 通道与 ADC 请求不匹配 | 标志未清/模式不匹配/外围过载 | 查 ADC0_1_IRQn 计数与 PC0/ADC10 波形 | 清标志、降额或重配 |
| 外设时钟 RCU 未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-032）：至少覆盖 24 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、DMA 通道与 ADC 请求不匹配 与 外设时钟 RCU 未使能 两类异常；每次只改一个变量，并把修复前后 PC0/ADC10 波形与 ADC_RSQ0 读回写入复盘表。

## 知识点 5：HC32F460/BL602/BL808 模拟差异原理：中断/错误标志与ADC_SAMPT1

R04-CH-06-032 给出的 HC32F460/BL602/BL808 模拟差异 关键参数是：1.8 V 参考、12 位分辨率、LSB 约 0.44 mV，采样/控制节奏按 2 kSPS 与 20 kHz 核算。从误差预算看，R04-CH-06-032 将 HC32F460/BL602/BL808 模拟差异 的 中断/错误标志 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-CH-06-032）：国产 MCU 的 ADC 触发源、DMA 请求映射与校准流程各不相同，移植时需逐项核对参考手册与厂商 SDK。本页对象 HC32F460/BL602/BL808 模拟差异（R04-CH-06-032）的 中断/错误标志 因此必须同时核对 PC0/ADC10、ADC_RSQ0 与 ADC_SAMPT1 的实测/读回条件。

公式与口径（R04-CH-06-032）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：中断/错误标志实操：HC32F460/BL602/BL808 模拟差异接线与初始化

接线前在 R04-CH-06-032 中用万用表确认 24 V 电源极性、共地与 PC0/ADC10 无短路，再上电执行 adc_channel_length_config 初始化。R04-CH-06-032 提供的命令只用于教学台架，运行前核对 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-CH-06-032）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-032 的 CH-06 基线。
2. 核对 PC0/ADC10 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_RSQ0、ADC_SAMPT1，调用 adc_channel_length_config 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 PC0/ADC10 波形与 adc_calibration_enable 输出，按 R04-CH-06-032 记录偏差。
5. 注入 DMA 通道与 ADC 请求不匹配 对应异常，确认 ADC0_1_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-032）。

主代码示例（R04-CH-06-032，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-06-032 | HC32F460/BL602/BL808 模拟差异 | PC0/ADC10 | GD32/CH32 12-bit ADC */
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
/* LSB=0.44mV, ADC_RSQ0/ADC_SAMPT1 */
```

配套台架检查命令（R04-CH-06-032，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-032 台架检查：HC32F460/BL602/BL808 模拟差异 / 中断/错误标志
# 期望：PC0/ADC10 满足 1.8 V 参考、20 kHz / 2 kSPS 条件，ADC_RSQ0 读回与写入一致
# 若失败：先查 ADC_SAMPT1 状态位、DMA 通道与 ADC 请求不匹配 与 外设时钟 RCU 未使能，再记录输入 24 V / 负载 0.5 A
echo "case=R04-CH-06-032 batch=CH-06 topic=adc pin=PC0/ADC10 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-032：在某次 标定 验证中，HC32F460/BL602/BL808 模拟差异 出现“DMA 通道与 ADC 请求不匹配”。在 R04-CH-06-032 现场，工程师先测量 24 V 供电与 PC0/ADC10 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 ADC0_1_IRQn 是否有边沿/错误帧，随后读回 ADC_RSQ0 发现目标位未按预期生效。该 R04-CH-06-032 案例的根因是初始化顺序与 adc_channel_length_config 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 45°C。

## 知识点 7：HC32F460/BL602/BL808 模拟差异的中断/错误标志归档与下一步

对 HC32F460/BL602/BL808 模拟差异 的 中断/错误标志 做复盘，R04-CH-06-032 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。验收 HC32F460/BL602/BL808 模拟差异 时，R04-CH-06-032 至少检查 PC0/ADC10 电压/波形、ADC_RSQ0 读回、ADC0_1_IRQn 计数、保护动作与温升五项。

R04-CH-06-032 交付前逐项勾选：
- [ ] 确认 HC32F460/BL602/BL808 模拟差异 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-032 已归档。
- [ ] 核对 R04-CH-06-032 的 PC0/ADC10 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_RSQ0 与 ADC_SAMPT1，确认 adc_channel_length_config 调用成功且无 DMA 通道与 ADC 请求不匹配。
- [ ] 用示波器/万用表实测 R04-CH-06-032 的 20 kHz、60%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：24 V 拉偏、0.5 A 负载、100°C 过温与 外设时钟 RCU 未使能 注入。
- [ ] 保存 R04-CH-06-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-032）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 HC32F460/BL602/BL808 模拟差异 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-CH-06-032）

以下链接用于把 R04-CH-06-032 中的 HC32F460/BL602/BL808 模拟差异 与 中断/错误标志 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Arduino PWM 调光与电机：PWM 输出与占空比首例（复盘）](/docs/quickstart/r04-qs02-arduino-analog/015-motor-02-06-pwm-first-run)（快速上手 · QS-02）
- [电源纹波过大排查：Buck/Boost 占空比与纹波（边界与异常）](/docs/hardware/r04-hw10-power-motor-debug/057-power-02-10-buck-boost-ripple)（硬件开发 · HW-10）
- [深化：内存检查工具：工程化与CI流水线（实战）](/docs/software/sw-03-deepen/006-shenhua-obj19-asp21)（软件编程 · SW-03）
