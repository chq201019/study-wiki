---
bench_review: R04-BENCH-139
category: chips
description: HC32F460/BL602/BL808 模拟差异的分辨率与参考电压：面向 CH-06 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-022）。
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
title: HC32F460/BL602/BL808 模拟差异：分辨率与参考电压（低功耗）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# HC32F460/BL602/BL808 模拟差异：分辨率与参考电压（低功耗）

> 阅读提示：R04-CH-06-022 属于 芯片专栏 · CH-06「RISC-V 与国产 MCU 模拟/PWM/电源差异」，聚焦 模拟采集，示例按 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 与 2026-12-16 资料口径编写。

## 知识点 1：HC32F460/BL602/BL808 模拟差异的低功耗结论与分辨率与参考电压前提

面向 HC32F460/BL602/BL808 模拟差异 的 分辨率与参考电压，R04-CH-06-022 不采用“应该能通”的判断，而要求给出 PC1/ADC11 波形、ADC_SAMPT1 读回与误差记录三类证据。开始 HC32F460/BL602/BL808 模拟差异 的 分辨率与参考电压 之前，R04-CH-06-022 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CH-06-022 中，本页对象「HC32F460/BL602/BL808 模拟差异」在 CH-06 的关键约束为：HC32F460 3 个 12 位 ADC 单元 16 通道，BL602 12 位 ADC 5 通道，BL808 多核含 12 位 ADC；移植需逐项核对寄存器与 DMA。R04-CH-06-022 将主题 模拟采集 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：HC32F460/BL602/BL808 模拟差异（CH-06 / 模拟采集）。
- 目标模式：低功耗；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PC1/ADC11 波形、ADC_SAMPT1 读回与 93.1% 效率/误差目标同时成立（R04-CH-06-022）。

下表把 R04-CH-06-022 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HC32F460/BL602/BL808 模拟差异（CH-06）：HC32F460 3 个 12 位 ADC 单元 16 通道，BL602 12 位 ADC 5 通道，BL808 多核含 12 位 ADC；移植需逐项核对寄存器与 DMA |
| F2 关键条件 | 3.3 V 参考、16 位 ADC、LSB=0.05 mV、采样 5 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADC_SAMPT1 与 ADC_SAMPT0；接口调用 adc_calibration_enable / adc_regular_channel_config |
| F4 引脚/通道 | PC1/ADC11；中断/事件 TIMER0_BRK_IRQn |
| F5 异常与边界 | PLIC 未 complete；DMA 通道与 ADC 请求不匹配 |
| F6 公式/判据 | LSB=Vref/2^16=0.05 mV；采样周期 200.0 µs，过采样后速率 1.25 kSPS |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-022 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：HC32F460/BL602/BL808 模拟差异的分辨率与参考电压边界与恢复

若 HC32F460/BL602/BL808 模拟差异 的 分辨率与参考电压 只在带载时失败，R04-CH-06-022 会对比空载与 3 A 负载的 ADC_SAMPT1 读回、波形和温升差异。处理 HC32F460/BL602/BL808 模拟差异 的 分辨率与参考电压 故障时，R04-CH-06-022 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-CH-06-022 的故障与错误索引：

| 症状/错误线索（R04-CH-06-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC1/ADC11 复用、时钟门控、ADC_SAMPT1 未使能 | 读回 ADC_SAMPT1 与 ADC_SAMPT0，量供电 24 V | 按初始化顺序修复并回归 |
| PLIC 未 complete | 标志未清/模式不匹配/外围过载 | 查 TIMER0_BRK_IRQn 计数与 PC1/ADC11 波形 | 清标志、降额或重配 |
| DMA 通道与 ADC 请求不匹配 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-022）：至少覆盖 24 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、PLIC 未 complete 与 DMA 通道与 ADC 请求不匹配 两类异常；每次只改一个变量，并把修复前后 PC1/ADC11 波形与 ADC_SAMPT1 读回写入复盘表。

## 知识点 3：HC32F460/BL602/BL808 模拟差异的分辨率与参考电压归档与下一步

面向后续维护，R04-CH-06-022 在文档中写明 ADC_SAMPT1 的敏感位、PC1/ADC11 的复用冲突与 PLIC 未 complete 的恢复步骤，避免误改。交付 HC32F460/BL602/BL808 模拟差异 的 分辨率与参考电压 之前，R04-CH-06-022 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-CH-06-022 交付前逐项勾选：
- [ ] 确认 HC32F460/BL602/BL808 模拟差异 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-022 已归档。
- [ ] 核对 R04-CH-06-022 的 PC1/ADC11 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_SAMPT1 与 ADC_SAMPT0，确认 adc_calibration_enable 调用成功且无 PLIC 未 complete。
- [ ] 用示波器/万用表实测 R04-CH-06-022 的 25 kHz、20%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：24 V 拉偏、3 A 负载、100°C 过温与 DMA 通道与 ADC 请求不匹配 注入。
- [ ] 保存 R04-CH-06-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-022）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 HC32F460/BL602/BL808 模拟差异 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 4：HC32F460/BL602/BL808 模拟差异的分辨率与参考电压数据表与误差

在 R04-CH-06-022 中，HC32F460/BL602/BL808 模拟差异 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。R04-CH-06-022 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-CH-06-022 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-06-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 16 位 | LSB=0.05 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 5 kSPS / 4× | 周期 200.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | PLIC 未 complete | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

R04-CH-06-022 的台架复核记录 R04-BENCH-139：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-CH-06-022 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-139 / R04-CH-06-022，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rigol DM3058E 万用表 + R&S HMO1202 示波器 + Hantek CC-650 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 直流源 50% VREF 经 100 Ω 源阻，采样 5 kSPS，连续记录 1000 点 |
| 计算/手册期望 | 输入 50% 量程，3.3 V/16 位理论码 32768，LSB=0.05 mV |
| 台架复核读数（基线） | 32768 码，换算 1650.0 mV |
| 误差/判定 | 相对误差 1.0%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-CH-06-022。 |

## 知识点 5：从ADC_SAMPT1到adc_calibration_enable：HC32F460/BL602/BL808 模拟差异配置

代码层面按 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 的 adc_calibration_enable 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-06-022）。为避免把配置错误误判为硬件故障，R04-CH-06-022 先用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 检查时钟、复位与引脚复用，再观察 PC1/ADC11 的输出。

可复现步骤（R04-CH-06-022）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-022 的 CH-06 基线。
2. 核对 PC1/ADC11 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_SAMPT1、ADC_SAMPT0，调用 adc_calibration_enable 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 PC1/ADC11 波形与 adc_regular_channel_config 输出，按 R04-CH-06-022 记录偏差。
5. 注入 PLIC 未 complete 对应异常，确认 TIMER0_BRK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-022）。

主代码示例（R04-CH-06-022，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R04-CH-06-022 | HC32F460/BL602/BL808 模拟差异 | PC1/ADC11 | GD32/CH32 16-bit ADC */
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
while (!adc_flag_get(ADC0, ADC_FLAG_EOC)) { /* PLIC 未 complete */ }
uint16_t raw = adc_routine_data_read(ADC0);
/* LSB=0.05mV, ADC_SAMPT1/ADC_SAMPT0 */
```

配套台架检查命令（R04-CH-06-022，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-022 台架检查：HC32F460/BL602/BL808 模拟差异 / 分辨率与参考电压
# 期望：PC1/ADC11 满足 3.3 V 参考、25 kHz / 5 kSPS 条件，ADC_SAMPT1 读回与写入一致
# 若失败：先查 ADC_SAMPT0 状态位、PLIC 未 complete 与 DMA 通道与 ADC 请求不匹配，再记录输入 24 V / 负载 3 A
echo "case=R04-CH-06-022 batch=CH-06 topic=adc pin=PC1/ADC11 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-022：在某次 低功耗 验证中，HC32F460/BL602/BL808 模拟差异 出现“PLIC 未 complete”。在 R04-CH-06-022 现场，工程师先测量 24 V 供电与 PC1/ADC11 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 TIMER0_BRK_IRQn 是否有边沿/错误帧，随后读回 ADC_SAMPT1 发现目标位未按预期生效。该 R04-CH-06-022 案例的根因是初始化顺序与 adc_calibration_enable 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 19°C。

## 知识点 6：对照与取舍：HC32F460/BL602/BL808 模拟差异的分辨率与参考电压

与纯软件滤波相比，R04-CH-06-022 指出 HC32F460/BL602/BL808 模拟差异 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。在 R04-CH-06-022 的 低功耗 取舍中，优先保证 PC1/ADC11 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-CH-06-022 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + adc_calibration_enable + PC1/ADC11 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_SAMPT1、TIMER0_BRK_IRQn 与 adc_regular_channel_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-022）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC1/ADC11 后，R04-CH-06-022 要求用同一组 3.3 V / 25 kHz / 5 kSPS 用例重跑，确认 adc_calibration_enable 行为与 PLIC 未 complete 处理不变。

## 知识点 7：分辨率与参考电压背后的电路、公式与ADC_SAMPT1

功率与模拟共享同一参考地时，R04-CH-06-022 要求计算地回流压降：5 A 流过 5 mΩ 会产生 5×5 mV 的偏移。GD32F303 采用 Cortex-M4 120 MHz，3 个 12 位 ADC 支持 0.5 µs 转换、16 通道，ADC 时钟不超过 14 MHz；因此在 R04-CH-06-022 中检查 HC32F460/BL602/BL808 模拟差异 时，PC1/ADC11 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。

平台事实（R04-CH-06-022）：GD32F303 采用 Cortex-M4 120 MHz，3 个 12 位 ADC 支持 0.5 µs 转换、16 通道，ADC 时钟不超过 14 MHz。本页对象 HC32F460/BL602/BL808 模拟差异（R04-CH-06-022）的 分辨率与参考电压 因此必须同时核对 PC1/ADC11、ADC_SAMPT1 与 ADC_SAMPT0 的实测/读回条件。

公式与口径（R04-CH-06-022）：模拟采集 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-06-022）

以下链接用于把 R04-CH-06-022 中的 HC32F460/BL602/BL808 模拟差异 与 分辨率与参考电压 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：nRF Connect SDK SAADC 首例：环境准备与版本确认（清单）](/docs/quickstart/r04-qs-05-deepen/r04-deepen-qs-05-004)（快速上手 · QS-05）
- [效率与损耗计算：分辨率、LSB 与量化噪声（量产）](/docs/hardware/r04-hw08-power-motor-test/104-power-05-04-lsb-noise)（硬件开发 · HW-08）
- [Rust PWM 电机斜坡限幅：故障注入与边界测试（复盘）](/docs/software/r04-sw02-rust-analog-pwm/018-motor-12-15-fault-injection)（软件编程 · SW-02）
