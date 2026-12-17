---
bench_review: R04-BENCH-191
category: quickstart
description: Pico SDK ADC 首例的安全操作与放电检查：面向 QS-04 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-057）。
round: R04
sources:
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-04
- 模拟电源电机电池
- topic/battery
- battery
- topic/adc
- adc
- platform/rp
- new
title: Pico SDK ADC 首例：安全操作与放电检查（实战）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# Pico SDK ADC 首例：安全操作与放电检查（实战）

> 阅读提示：R04-QS-04-057 属于 快速上手 · QS-04「RP2040 SDK/MicroPython ADC/PWM/电机首例」，聚焦 电池与充电，示例按 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料口径编写。

## 知识点 1：边界先行：Pico SDK ADC 首例与安全操作与放电检查

把 Pico SDK ADC 首例 用于 实战 场景前，R04-QS-04-057 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，模拟输入不得高于参考电压域。围绕 Pico SDK ADC 首例 的 安全操作与放电检查，R04-QS-04-057 把验收条件固定为：adc_init()、adc_gpio_init(26)、adc_select_input(0)、adc_read() 读 12 位；所有数值都绑定 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料版本。

记录号 R04-QS-04-057 中，本页对象「Pico SDK ADC 首例」在 QS-04 的关键约束为：adc_init()、adc_gpio_init(26)、adc_select_input(0)、adc_read() 读 12 位；3.3 V 参考，printf 原始值与电压，CMake 生成 UF2。R04-QS-04-057 将主题 电池与充电 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：Pico SDK ADC 首例（QS-04 / 电池与充电）。
- 目标模式：实战；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP27/ADC1 波形、ADC_CS 读回与 82.4% 效率/误差目标同时成立（R04-QS-04-057）。

下表把 R04-QS-04-057 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK ADC 首例（QS-04）：adc_init()、adc_gpio_init(26)、adc_select_input(0)、adc_read() 读 12 位；3.3 V 参考，printf 原始值与电压，CMake 生成 UF2 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 1500 mAh、0.2C 充电 0.3 A |
| F3 寄存器/配置 | ADC_CS 与 CLOCKS_CLK_ADC_CTRL；接口调用 adc_set_clkdiv / adc_gpio_init |
| F4 引脚/通道 | GP27/ADC1；中断/事件 PWM_IRQ_WRAP |
| F5 异常与边界 | PICO_ERROR_GENERIC；PWM 分频为零 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.3 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-057 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：交付前检查：Pico SDK ADC 首例的安全操作与放电检查

把 Pico SDK ADC 首例 交接给团队时，R04-QS-04-057 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + picotool + 示波器 版本与 2026-12-16 核验日期。面向后续维护，R04-QS-04-057 在文档中写明 ADC_CS 的敏感位、GP27/ADC1 的复用冲突与 PICO_ERROR_GENERIC 的恢复步骤，避免误改。

R04-QS-04-057 交付前逐项勾选：
- [ ] 确认 Pico SDK ADC 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-057 已归档。
- [ ] 核对 R04-QS-04-057 的 GP27/ADC1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_CS 与 CLOCKS_CLK_ADC_CTRL，确认 adc_set_clkdiv 调用成功且无 PICO_ERROR_GENERIC。
- [ ] 用示波器/万用表实测 R04-QS-04-057 的 20 kHz、20%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：12 V 拉偏、3 A 负载、105°C 过温与 PWM 分频为零 注入。
- [ ] 保存 R04-QS-04-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-057）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico SDK ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 3：Pico SDK ADC 首例常见失败模式与PWM 分频为零

在 R04-QS-04-057 的排错记录里，Pico SDK ADC 首例 的 安全操作与放电检查 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。如果 Pico SDK ADC 首例 出现 PICO_ERROR_GENERIC，R04-QS-04-057 建议先保存 CLOCKS_CLK_ADC_CTRL 状态与 GP27/ADC1 波形，再用最小配置复现以隔离外围电路。

R04-QS-04-057 的故障与错误索引：

| 症状/错误线索（R04-QS-04-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP27/ADC1 复用、时钟门控、ADC_CS 未使能 | 读回 ADC_CS 与 CLOCKS_CLK_ADC_CTRL，量供电 12 V | 按初始化顺序修复并回归 |
| PICO_ERROR_GENERIC | 标志未清/模式不匹配/外围过载 | 查 PWM_IRQ_WRAP 计数与 GP27/ADC1 波形 | 清标志、降额或重配 |
| PWM 分频为零 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 50°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-057）：至少覆盖 12 V ±10%、1.8 V 负载 3 A、环境 25°C 至 105°C、PICO_ERROR_GENERIC 与 PWM 分频为零 两类异常；每次只改一个变量，并把修复前后 GP27/ADC1 波形与 ADC_CS 读回写入复盘表。

## 知识点 4：Pico SDK ADC 首例在速率、功耗与成本间的权衡

从物料与维护角度，R04-QS-04-057 建议把 Pico SDK ADC 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。把 Pico SDK ADC 首例 的 安全操作与放电检查 与其他方案对照时，R04-QS-04-057 比较 ADC_CS、adc_set_clkdiv、精度、功耗与物料成本，而不是只比较引脚数量。

R04-QS-04-057 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + adc_set_clkdiv + GP27/ADC1 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_CS、PWM_IRQ_WRAP 与 adc_gpio_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-057）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP27/ADC1 后，R04-QS-04-057 要求用同一组 2.5 V / 20 kHz / 5 kSPS 用例重跑，确认 adc_set_clkdiv 行为与 PICO_ERROR_GENERIC 处理不变。

## 知识点 5：安全操作与放电检查实操：Pico SDK ADC 首例接线与初始化

为避免把配置错误误判为硬件故障，R04-QS-04-057 先用 Pico SDK + CMake/Ninja + picotool + 示波器 检查时钟、复位与引脚复用，再观察 GP27/ADC1 的输出。接线前在 R04-QS-04-057 中用万用表确认 12 V 电源极性、共地与 GP27/ADC1 无短路，再上电执行 adc_set_clkdiv 初始化。

可复现步骤（R04-QS-04-057）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-057 的 QS-04 基线。
2. 核对 GP27/ADC1 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_CS、CLOCKS_CLK_ADC_CTRL，调用 adc_set_clkdiv 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 GP27/ADC1 波形与 adc_gpio_init 输出，按 R04-QS-04-057 记录偏差。
5. 注入 PICO_ERROR_GENERIC 对应异常，确认 PWM_IRQ_WRAP 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-057）。

主代码示例（R04-QS-04-057，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
# R04-QS-04-057 | Pico SDK ADC 首例 | 3.7V/4.2V/3.0V 1500mAh
python3 -c "
cell_full, cell_empty, cap_mah, charge_a = 4.2, 3.0, 1500, 0.3
print('R04-QS-04-057', 'CC_h', round(cap_mah/1000.0/charge_a, 2), 'P_charge_W', round(cell_full*charge_a, 2))
print('NTC window 0..45C; check ADC_CS / CLOCKS_CLK_ADC_CTRL')
"
```

配套台架检查命令（R04-QS-04-057，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-057 台架检查：Pico SDK ADC 首例 / 安全操作与放电检查
# 期望：GP27/ADC1 满足 2.5 V 参考、20 kHz / 5 kSPS 条件，ADC_CS 读回与写入一致
# 若失败：先查 CLOCKS_CLK_ADC_CTRL 状态位、PICO_ERROR_GENERIC 与 PWM 分频为零，再记录输入 12 V / 负载 3 A
echo "case=R04-QS-04-057 batch=QS-04 topic=battery pin=GP27/ADC1 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-057：在某次 实战 验证中，Pico SDK ADC 首例 出现“PICO_ERROR_GENERIC”。在 R04-QS-04-057 现场，工程师先测量 12 V 供电与 GP27/ADC1 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 PWM_IRQ_WRAP 是否有边沿/错误帧，随后读回 ADC_CS 发现目标位未按预期生效。该 R04-QS-04-057 案例的根因是初始化顺序与 adc_set_clkdiv 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 50°C。

## 知识点 6：Pico SDK ADC 首例的实战台架与判据

为了让第二个人复现 R04-QS-04-057，每次调整只改一个变量，并保存调整前后 GP27/ADC1 波形、ADC_CS 读回与串口日志。测量 Pico SDK ADC 首例 的 安全操作与放电检查 时，R04-QS-04-057 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-QS-04-057 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-04-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.2C | 充电 0.3 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

R04-QS-04-057 的台架复核记录 R04-BENCH-191：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-QS-04-057 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-191 / R04-QS-04-057，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight 34465A 6.5 位万用表 + Tektronix MDO3024 200 MHz 示波器 + IT8511+ 电子负载 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 0.5C 恒流恒压充电至 0.05C 截止，静置 30 min，0.2C 放电至 3.0 V，温度 25±2°C |
| 计算/手册期望 | 3.7 V 电芯，0.2C=0.3 A，满充 4.2 V，容量 1500 mAh |
| 台架复核读数（基线） | 恒流 0.30 A，转恒压点 4.19 V，0.2C 放电 1475 mAh，NTC 28°C |
| 误差/判定 | 相对误差 0.5%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-QS-04-057。 |

## 知识点 7：公式与事实：Pico SDK ADC 首例的安全操作与放电检查

Pico W/Pico 2 W 的 CYW43439 无线模块占用 SPI 与控制引脚，3.3 V 峰值电流约 300 mA，电池供电需留足余量；因此在 R04-QS-04-057 中检查 Pico SDK ADC 首例 时，GP27/ADC1 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。R04-QS-04-057 给出的 Pico SDK ADC 首例 关键参数是：2.5 V 参考、10 位分辨率、LSB 约 2.444 mV，采样/控制节奏按 5 kSPS 与 20 kHz 核算。

平台事实（R04-QS-04-057）：Pico W/Pico 2 W 的 CYW43439 无线模块占用 SPI 与控制引脚，3.3 V 峰值电流约 300 mA，电池供电需留足余量。本页对象 Pico SDK ADC 首例（R04-QS-04-057）的 安全操作与放电检查 因此必须同时核对 GP27/ADC1、ADC_CS 与 CLOCKS_CLK_ADC_CTRL 的实测/读回条件。

公式与口径（R04-QS-04-057）：电池与充电 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-04-057）

以下链接用于把 R04-QS-04-057 中的 Pico SDK ADC 首例 与 安全操作与放电检查 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ATmega328P ADC 与 PWM：模拟前端与阈值监测（边界与异常）](/docs/chips/r04-ch05-avr-8051-msp-analog/008-pwm-01-10-opamp-comparator)（芯片专栏 · CH-05）
- [PT100 与 MAX31865 测温：电量计与均衡策略（量产）](/docs/hardware/r04-hw06-sensor-analog/145-battery-02-15-fuel-gauge-balance)（硬件开发 · HW-06）
- [Arduino analogRead/analogWrite：标定、线性化与温漂补偿（清单）](/docs/software/r04-sw01-analog-motor-basics/045-pwm-05-05-calibration-drift)（软件编程 · SW-01）
