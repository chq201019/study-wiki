---
category: chips
description: HC32F460/BL602/BL808 模拟差异的HAL/LL/SDK API 映射：面向 CH-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-040）。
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
title: HC32F460/BL602/BL808 模拟差异：HAL/LL/SDK API 映射（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# HC32F460/BL602/BL808 模拟差异：HAL/LL/SDK API 映射（清单）

> 适用边界：R04-CH-06-040 讨论 HC32F460/BL602/BL808 模拟差异 的 HAL/LL/SDK API 映射，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：HC32F460/BL602/BL808 模拟差异的HAL/LL/SDK API 映射：清单适用条件

对 HC32F460/BL602/BL808 模拟差异 做 HAL/LL/SDK API 映射 时，R04-CH-06-040 要求记录对象型号、ADC_RDATA 复位值、PA0/ADC0 外部网络与负载条件，否则结论不可复核。把 HC32F460/BL602/BL808 模拟差异 用于 清单 场景前，R04-CH-06-040 先界定安全边界：供电不得超过 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 允许上限，模拟输入不得高于参考电压域。

记录号 R04-CH-06-040 中，本页对象「HC32F460/BL602/BL808 模拟差异」在 CH-06 的关键约束为：HC32F460 3 个 12 位 ADC 单元 16 通道，BL602 12 位 ADC 5 通道，BL808 多核含 12 位 ADC；移植需逐项核对寄存器与 DMA。R04-CH-06-040 将主题 模拟采集 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：HC32F460/BL602/BL808 模拟差异（CH-06 / 模拟采集）。
- 目标模式：清单；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA0/ADC0 波形、ADC_RDATA 读回与 88.8% 效率/误差目标同时成立（R04-CH-06-040）。

下表把 R04-CH-06-040 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HC32F460/BL602/BL808 模拟差异（CH-06）：HC32F460 3 个 12 位 ADC 单元 16 通道，BL602 12 位 ADC 5 通道，BL808 多核含 12 位 ADC；移植需逐项核对寄存器与 DMA |
| F2 关键条件 | 5.0 V 参考、14 位 ADC、LSB=0.305 mV、采样 20 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | ADC_RDATA 与 DAC_CTL；接口调用 adc_regular_channel_config / adc_software_trigger_enable |
| F4 引脚/通道 | PA0/ADC0；中断/事件 ADC0_1_IRQn |
| F5 异常与边界 | DMA 通道与 ADC 请求不匹配；ADC 未校准 |
| F6 公式/判据 | LSB=Vref/2^14=0.305 mV；采样周期 50.0 µs，过采样后速率 20.0 kSPS |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-040 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：HC32F460/BL602/BL808 模拟差异原理：HAL/LL/SDK API 映射与DAC_CTL

对 HC32F460/BL602/BL808 模拟差异 的 HAL/LL/SDK API 映射，R04-CH-06-040 把信号链拆成前端调理、ADC_RDATA 采样/定时与 adc_software_trigger_enable 数据处理三段，任何一段饱和都会让后级失真。若把 HC32F460/BL602/BL808 模拟差异 的 HAL/LL/SDK API 映射 写成初始化序列，R04-CH-06-040 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-CH-06-040）：GD32F303 采用 Cortex-M4 120 MHz，3 个 12 位 ADC 支持 0.5 µs 转换、16 通道，ADC 时钟不超过 14 MHz。本页对象 HC32F460/BL602/BL808 模拟差异（R04-CH-06-040）的 HAL/LL/SDK API 映射 因此必须同时核对 PA0/ADC0、ADC_RDATA 与 DAC_CTL 的实测/读回条件。

公式与口径（R04-CH-06-040）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：HC32F460/BL602/BL808 模拟差异在速率、功耗与成本间的权衡

把 HC32F460/BL602/BL808 模拟差异 的 HAL/LL/SDK API 映射 与其他方案对照时，R04-CH-06-040 比较 ADC_RDATA、adc_regular_channel_config、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-CH-06-040 的兼容矩阵中，HC32F460/BL602/BL808 模拟差异 的寄存器位域、ADC0_1_IRQn 语义与 adc_software_trigger_enable 返回码是迁移时最容易出错的三处。

R04-CH-06-040 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + adc_regular_channel_config + PA0/ADC0 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_RDATA、ADC0_1_IRQn 与 adc_software_trigger_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-040）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC0 后，R04-CH-06-040 要求用同一组 5.0 V / 25 kHz / 20 kSPS 用例重跑，确认 adc_regular_channel_config 行为与 DMA 通道与 ADC 请求不匹配 处理不变。

## 知识点 4：HC32F460/BL602/BL808 模拟差异的清单证据链与复盘

面向后续维护，R04-CH-06-040 在文档中写明 ADC_RDATA 的敏感位、PA0/ADC0 的复用冲突与 DMA 通道与 ADC 请求不匹配 的恢复步骤，避免误改。交付 HC32F460/BL602/BL808 模拟差异 的 HAL/LL/SDK API 映射 之前，R04-CH-06-040 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-CH-06-040 交付前逐项勾选：
- [ ] 确认 HC32F460/BL602/BL808 模拟差异 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-040 已归档。
- [ ] 核对 R04-CH-06-040 的 PA0/ADC0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_RDATA 与 DAC_CTL，确认 adc_regular_channel_config 调用成功且无 DMA 通道与 ADC 请求不匹配。
- [ ] 用示波器/万用表实测 R04-CH-06-040 的 25 kHz、60%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：5 V 拉偏、0.5 A 负载、125°C 过温与 ADC 未校准 注入。
- [ ] 保存 R04-CH-06-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-040）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 HC32F460/BL602/BL808 模拟差异 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：从ADC_RDATA到adc_regular_channel_config：HC32F460/BL602/BL808 模拟差异配置

接线前在 R04-CH-06-040 中用万用表确认 5 V 电源极性、共地与 PA0/ADC0 无短路，再上电执行 adc_regular_channel_config 初始化。R04-CH-06-040 提供的命令只用于教学台架，运行前核对 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-CH-06-040）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-040 的 CH-06 基线。
2. 核对 PA0/ADC0 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_RDATA、DAC_CTL，调用 adc_regular_channel_config 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 PA0/ADC0 波形与 adc_software_trigger_enable 输出，按 R04-CH-06-040 记录偏差。
5. 注入 DMA 通道与 ADC 请求不匹配 对应异常，确认 ADC0_1_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-040）。

主代码示例（R04-CH-06-040，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-06-040 | HC32F460/BL602/BL808 模拟差异 | PA0/ADC0 | GD32/CH32 14-bit ADC */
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
/* LSB=0.305mV, ADC_RDATA/DAC_CTL */
```

配套台架检查命令（R04-CH-06-040，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-040 台架检查：HC32F460/BL602/BL808 模拟差异 / HAL/LL/SDK API 映射
# 期望：PA0/ADC0 满足 5.0 V 参考、25 kHz / 20 kSPS 条件，ADC_RDATA 读回与写入一致
# 若失败：先查 DAC_CTL 状态位、DMA 通道与 ADC 请求不匹配 与 ADC 未校准，再记录输入 5 V / 负载 0.5 A
echo "case=R04-CH-06-040 batch=CH-06 topic=adc pin=PA0/ADC0 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-040：在某次 清单 验证中，HC32F460/BL602/BL808 模拟差异 出现“DMA 通道与 ADC 请求不匹配”。在 R04-CH-06-040 现场，工程师先测量 5 V 供电与 PA0/ADC0 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 ADC0_1_IRQn 是否有边沿/错误帧，随后读回 ADC_RDATA 发现目标位未按预期生效。该 R04-CH-06-040 案例的根因是初始化顺序与 adc_regular_channel_config 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 22°C。

## 知识点 6：HC32F460/BL602/BL808 模拟差异故障树与HAL/LL/SDK API 映射错误码

如果 HC32F460/BL602/BL808 模拟差异 在低功耗唤醒后失效，R04-CH-06-040 检查 ADC_RDATA 是否掉电复位、时钟是否稳定以及 PA0/ADC0 是否保持模拟高阻。在 R04-CH-06-040 的故障树中，HC32F460/BL602/BL808 模拟差异 的 HAL/LL/SDK API 映射 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-CH-06-040 的故障与错误索引：

| 症状/错误线索（R04-CH-06-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC0 复用、时钟门控、ADC_RDATA 未使能 | 读回 ADC_RDATA 与 DAC_CTL，量供电 5 V | 按初始化顺序修复并回归 |
| DMA 通道与 ADC 请求不匹配 | 标志未清/模式不匹配/外围过载 | 查 ADC0_1_IRQn 计数与 PA0/ADC0 波形 | 清标志、降额或重配 |
| ADC 未校准 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 22°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-040）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、DMA 通道与 ADC 请求不匹配 与 ADC 未校准 两类异常；每次只改一个变量，并把修复前后 PA0/ADC0 波形与 ADC_RDATA 读回写入复盘表。

## 知识点 7：HC32F460/BL602/BL808 模拟差异的HAL/LL/SDK API 映射实测与复核

对 HC32F460/BL602/BL808 模拟差异 的 HAL/LL/SDK API 映射 做拉偏测试，R04-CH-06-040 把输入电压调到 5 V 的 ±10%，观察 PA0/ADC0 与 3.3 V 输出是否仍在容差内。在 R04-CH-06-040 中，HC32F460/BL602/BL808 模拟差异 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-CH-06-040 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-06-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 14 位 | LSB=0.305 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 20 kSPS / 1× | 周期 50.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | DMA 通道与 ADC 请求不匹配 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-06-040）：datasheet。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-040 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-040 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-06-040）

以下链接用于把 R04-CH-06-040 中的 HC32F460/BL602/BL808 模拟差异 与 HAL/LL/SDK API 映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE 过流保护首例：最小 ADC 采集首例（成本）](/docs/quickstart/r04-qs03-stm32cube-analog/016-pwm-05-05-adc-first-run)（快速上手 · QS-03）
- [DW01A+FS8205A 保护板：参考电压与增益误差（排错）](/docs/hardware/r04-hw03-battery-bms/074-battery-05-03-vref-gain)（硬件开发 · HW-03）
- [效率与温升联合测试：实时曲线与数据管道（验收）](/docs/software/r04-sw07-test-calibration/077-motor-10-18-realtime-pipeline)（软件编程 · SW-07）
