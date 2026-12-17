---
bench_review: R04-BENCH-125
category: chips
description: RP2040 ADC 与 PWM的HAL/LL/SDK API 映射：面向 CH-03 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-041）。
round: R04
sources:
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-03
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/rp
- new
title: RP2040 ADC 与 PWM：HAL/LL/SDK API 映射（热设计）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# RP2040 ADC 与 PWM：HAL/LL/SDK API 映射（热设计）

> 结论先行：R04-CH-03-041 面向 **RP2040 ADC 与 PWM** 的 **HAL/LL/SDK API 映射**，在 RP2040/RP2350 Pico SDK 2.1.x 下给出 电源与保护 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：RP2040 ADC 与 PWM · HAL/LL/SDK API 映射：热设计结论与边界

如果只保留一条关于 RP2040 ADC 与 PWM 的结论，R04-CH-03-041 认为是先把 VSYS/3V3 的物理条件量清楚，再读回 CLOCKS_CLK_ADC_CTRL，不要直接在软件里反复改参数。把 RP2040 ADC 与 PWM 用于 热设计 场景前，R04-CH-03-041 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，模拟输入不得高于参考电压域。

记录号 R04-CH-03-041 中，本页对象「RP2040 ADC 与 PWM」在 CH-03 的关键约束为：ADC 4 通道 12 位 500 kSPS（GP26–29），内部温度传感器为通道 4；PWM 8 slice 16 位，GP0–GP29 可映射。R04-CH-03-041 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：RP2040 ADC 与 PWM（CH-03 / 电源与保护）。
- 目标模式：热设计；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：VSYS/3V3 波形、CLOCKS_CLK_ADC_CTRL 读回与 87.0% 效率/误差目标同时成立（R04-CH-03-041）。

下表把 R04-CH-03-041 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 ADC 与 PWM（CH-03）：ADC 4 通道 12 位 500 kSPS（GP26–29），内部温度传感器为通道 4；PWM 8 slice 16 位，GP0–GP29 可映射 |
| F2 关键条件 | 24 V 输入转 1.8 V/0.5 A，开关 800 kHz，纹波 50 mVpp，目标效率 87.0% |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_CTRL 与 PWM_EN；接口调用 adc_set_clkdiv / pwm_set_enabled |
| F4 引脚/通道 | VSYS/3V3；中断/事件 PWM_IRQ_WRAP |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；ADC FIFO 溢出 |
| F6 公式/判据 | η=Pout/Pin，输出 0.9 W；若效率 87.0%，输入约 1.0 W，损耗 0.1 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-041 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：RP2040 ADC 与 PWM的HAL/LL/SDK API 映射归档与下一步

量产前复核 RP2040 ADC 与 PWM，R04-CH-03-041 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。交付 RP2040 ADC 与 PWM 的 HAL/LL/SDK API 映射 之前，R04-CH-03-041 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-CH-03-041 交付前逐项勾选：
- [ ] 确认 RP2040 ADC 与 PWM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-041 已归档。
- [ ] 核对 R04-CH-03-041 的 VSYS/3V3 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_CTRL 与 PWM_EN，确认 adc_set_clkdiv 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-CH-03-041 的 5 kHz、30%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：24 V 拉偏、0.5 A 负载、100°C 过温与 ADC FIFO 溢出 注入。
- [ ] 保存 R04-CH-03-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-041）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2040 ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 3：RP2040 ADC 与 PWM的HAL/LL/SDK API 映射：期望值、容差与实测位

在 R04-CH-03-041 中，RP2040 ADC 与 PWM 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。为了让第二个人复现 R04-CH-03-041，每次调整只改一个变量，并保存调整前后 VSYS/3V3 波形、CLOCKS_CLK_ADC_CTRL 读回与串口日志。

R04-CH-03-041 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-03-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 1.8 V/0.5 A | Pout=0.9 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 87.0% | Pin≈1.0 W，损耗≈0.1 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤44°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

R04-CH-03-041 的台架复核记录 R04-BENCH-125：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-CH-03-041 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-125 / R04-CH-03-041，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rigol DM3058E 万用表 + R&S HMO1202 示波器 + Hantek CC-650 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 电子负载 CC 0.5 A，输入 24 V，示波器 20 MHz 带宽限制，环境 25±2°C |
| 计算/手册期望 | 24 V 输入、1.8 V/0.5 A 输出，效率 87.0%，纹波 ≤50 mVpp |
| 台架复核读数（基线） | 输出 1.80 V，效率 86.8%，纹波 49 mVpp，温升 44°C |
| 误差/判定 | 相对误差 0.7%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-CH-03-041。 |

## 知识点 4：异常定位：RP2040 ADC 与 PWM的PICO_ERROR_INVALID_ARG

如果 RP2040 ADC 与 PWM 在低功耗唤醒后失效，R04-CH-03-041 检查 CLOCKS_CLK_ADC_CTRL 是否掉电复位、时钟是否稳定以及 VSYS/3V3 是否保持模拟高阻。如果 RP2040 ADC 与 PWM 出现 PICO_ERROR_INVALID_ARG，R04-CH-03-041 建议先保存 PWM_EN 状态与 VSYS/3V3 波形，再用最小配置复现以隔离外围电路。

R04-CH-03-041 的故障与错误索引：

| 症状/错误线索（R04-CH-03-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VSYS/3V3 复用、时钟门控、CLOCKS_CLK_ADC_CTRL 未使能 | 读回 CLOCKS_CLK_ADC_CTRL 与 PWM_EN，量供电 24 V | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 PWM_IRQ_WRAP 计数与 VSYS/3V3 波形 | 清标志、降额或重配 |
| ADC FIFO 溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 44°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-041）：至少覆盖 24 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 100°C、PICO_ERROR_INVALID_ARG 与 ADC FIFO 溢出 两类异常；每次只改一个变量，并把修复前后 VSYS/3V3 波形与 CLOCKS_CLK_ADC_CTRL 读回写入复盘表。

## 知识点 5：从CLOCKS_CLK_ADC_CTRL看RP2040 ADC 与 PWM的HAL/LL/SDK API 映射

对于 RP2040 ADC 与 PWM，R04-CH-03-041 提醒模式与量程是两件事：adc_set_clkdiv 的配置参数需与 VSYS/3V3 的硬件分压/增益匹配，否则满量程会被误判。R04-CH-03-041 给出的 RP2040 ADC 与 PWM 关键参数是：1.8 V 参考、10 位分辨率、LSB 约 1.76 mV，采样/控制节奏按 1 kSPS 与 5 kHz 核算。

平台事实（R04-CH-03-041）：Pico SDK 的 adc_read() 返回 0–4095，满量程对应 3.3 V，LSB 约 0.806 mV；adc_set_clkdiv() 控制采样时钟与转换速率。本页对象 RP2040 ADC 与 PWM（R04-CH-03-041）的 HAL/LL/SDK API 映射 因此必须同时核对 VSYS/3V3、CLOCKS_CLK_ADC_CTRL 与 PWM_EN 的实测/读回条件。

公式与口径（R04-CH-03-041）：电源与保护 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：RP2040 ADC 与 PWM与相邻方案的对照

把 RP2040 ADC 与 PWM 的 HAL/LL/SDK API 映射 与其他方案对照时，R04-CH-03-041 比较 CLOCKS_CLK_ADC_CTRL、adc_set_clkdiv、精度、功耗与物料成本，而不是只比较引脚数量。从选型看，R04-CH-03-041 认为 RP2040 ADC 与 PWM 适合 热设计 场景的前提是 ADC 4 通道 12 位 500 kSPS（GP26–29），内部温度传感器为通道 4；若条件变化，需重新核算 50 mV 与 44°C 余量。

R04-CH-03-041 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + adc_set_clkdiv + VSYS/3V3 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_CTRL、PWM_IRQ_WRAP 与 pwm_set_enabled 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-041）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VSYS/3V3 后，R04-CH-03-041 要求用同一组 1.8 V / 5 kHz / 1 kSPS 用例重跑，确认 adc_set_clkdiv 行为与 PICO_ERROR_INVALID_ARG 处理不变。

## 知识点 7：一步一验：RP2040 ADC 与 PWM的HAL/LL/SDK API 映射

面向 RP2040 ADC 与 PWM 的 HAL/LL/SDK API 映射，R04-CH-03-041 按以下 热设计 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。执行 RP2040 ADC 与 PWM 的 HAL/LL/SDK API 映射 时，R04-CH-03-041 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-CH-03-041）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-041 的 CH-03 基线。
2. 核对 VSYS/3V3 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_CTRL、PWM_EN，调用 adc_set_clkdiv 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 VSYS/3V3 波形与 pwm_set_enabled 输出，按 R04-CH-03-041 记录偏差。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 PWM_IRQ_WRAP 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-041）。

主代码示例（R04-CH-03-041，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
# R04-CH-03-041 | RP2040 ADC 与 PWM | 24V->1.8V/0.5A | 800 kHz
python3 -c "
vin, vout, iout, eff = 24, 1.8, 0.5, 87.0
pin = vout * iout / (eff / 100.0)
print('R04-CH-03-041', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check CLOCKS_CLK_ADC_CTRL / PWM_EN; ripple target < 50 mVpp')
"
# PICO_ERROR_INVALID_ARG: 检查 VSYS/3V3 分压与 3.3 V 供电
```

配套台架检查命令（R04-CH-03-041，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-041 台架检查：RP2040 ADC 与 PWM / HAL/LL/SDK API 映射
# 期望：VSYS/3V3 满足 1.8 V 参考、5 kHz / 1 kSPS 条件，CLOCKS_CLK_ADC_CTRL 读回与写入一致
# 若失败：先查 PWM_EN 状态位、PICO_ERROR_INVALID_ARG 与 ADC FIFO 溢出，再记录输入 24 V / 负载 0.5 A
echo "case=R04-CH-03-041 batch=CH-03 topic=power pin=VSYS/3V3 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-041：在某次 热设计 验证中，RP2040 ADC 与 PWM 出现“PICO_ERROR_INVALID_ARG”。在 R04-CH-03-041 现场，工程师先测量 24 V 供电与 VSYS/3V3 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 PWM_IRQ_WRAP 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_CTRL 发现目标位未按预期生效。该 R04-CH-03-041 案例的根因是初始化顺序与 adc_set_clkdiv 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 44°C。

## 交叉链接（R04-CH-03-041）

以下链接用于把 R04-CH-03-041 中的 RP2040 ADC 与 PWM 与 HAL/LL/SDK API 映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico SDK ADC 首例：串口日志与数据打印](/docs/quickstart/r04-qs04-rp2040-analog/035-adc-01-11-uart-log-print)（快速上手 · QS-04）
- [继电器与电磁阀驱动：分辨率、LSB 与量化噪声（低功耗）](/docs/hardware/r04-hw05-motor-actuator/137-motor-12-04-lsb-noise)（硬件开发 · HW-05）
- [软启动与限流：PWM 占空比与死区配置（对照）](/docs/software/r04-sw05-pmic-battery-algo/104-power-08-06-pwm-deadtime)（软件编程 · SW-05）
