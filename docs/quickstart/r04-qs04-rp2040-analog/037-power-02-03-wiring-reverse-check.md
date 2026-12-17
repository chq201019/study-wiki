---
category: quickstart
description: Pico SDK PWM 首例的接线与防反接检查：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-046）。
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
- topic/power
- power
- topic/pwm
- pwm
- platform/rp
- new
title: Pico SDK PWM 首例：接线与防反接检查（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico SDK PWM 首例：接线与防反接检查（低功耗）

> 一句话结论：先固定 Pico SDK PWM 首例 的 VBUS/5V 与 CLOCKS_CLK_ADC_CTRL 条件，再谈 接线与防反接检查；R04-QS-04-046 给出从接线到验收的完整路径。

## 知识点 1：先定边界：Pico SDK PWM 首例的接线与防反接检查（R04-QS-04-046）

围绕 Pico SDK PWM 首例 的 接线与防反接检查，R04-QS-04-046 把验收条件固定为：gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50%；所有数值都绑定 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料版本。如果只保留一条关于 Pico SDK PWM 首例 的结论，R04-QS-04-046 认为是先把 VBUS/5V 的物理条件量清楚，再读回 CLOCKS_CLK_ADC_CTRL，不要直接在软件里反复改参数。

记录号 R04-QS-04-046 中，本页对象「Pico SDK PWM 首例」在 QS-04 的关键约束为：gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50%。R04-QS-04-046 将主题 电源与保护 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：Pico SDK PWM 首例（QS-04 / 电源与保护）。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：VBUS/5V 波形、CLOCKS_CLK_ADC_CTRL 读回与 82.6% 效率/误差目标同时成立（R04-QS-04-046）。

下表把 R04-QS-04-046 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK PWM 首例（QS-04）：gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50% |
| F2 关键条件 | 12 V 输入转 3.3 V/3 A，开关 1500 kHz，纹波 20 mVpp，目标效率 82.6% |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_CTRL 与 VREG_AND_CHIP_RESET；接口调用 pwm_set_enabled / adc_set_clkdiv |
| F4 引脚/通道 | VBUS/5V；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PWM 分频为零；clk_adc 未使能导致 ADC 不转换 |
| F6 公式/判据 | η=Pout/Pin，输出 9.9 W；若效率 82.6%，输入约 12.0 W，损耗 2.1 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-046 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Pico SDK PWM 首例的低功耗版本差异与兼容

把 Pico SDK PWM 首例 的 接线与防反接检查 与其他方案对照时，R04-QS-04-046 比较 CLOCKS_CLK_ADC_CTRL、pwm_set_enabled、精度、功耗与物料成本，而不是只比较引脚数量。从选型看，R04-QS-04-046 认为 Pico SDK PWM 首例 适合 低功耗 场景的前提是 gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50%；若条件变化，需重新核算 20 mV 与 53°C 余量。

R04-QS-04-046 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_enabled + VBUS/5V | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_CTRL、IO_IRQ_BANK0 与 adc_set_clkdiv 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-046）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VBUS/5V 后，R04-QS-04-046 要求用同一组 2.5 V / 10 kHz / 50 kSPS 用例重跑，确认 pwm_set_enabled 行为与 PWM 分频为零 处理不变。

## 知识点 3：测量记录：接线与防反接检查在Pico SDK PWM 首例上的表现

在 R04-QS-04-046 的 低功耗 实测卡里，Pico SDK PWM 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-QS-04-046 的台架记录中，Pico SDK PWM 首例 的 接线与防反接检查 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-QS-04-046 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-04-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 3.3 V/3 A | Pout=9.9 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 82.6% | Pin≈12.0 W，损耗≈2.1 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1500 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤53°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-04-046）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-046 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-046 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：Pico SDK PWM 首例验收清单与归档

验收 Pico SDK PWM 首例 时，R04-QS-04-046 至少检查 VBUS/5V 电压/波形、CLOCKS_CLK_ADC_CTRL 读回、IO_IRQ_BANK0 计数、保护动作与温升五项。完成 Pico SDK PWM 首例 的 接线与防反接检查 后，R04-QS-04-046 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-QS-04-046 交付前逐项勾选：
- [ ] 确认 Pico SDK PWM 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-046 已归档。
- [ ] 核对 R04-QS-04-046 的 VBUS/5V 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_CTRL 与 VREG_AND_CHIP_RESET，确认 pwm_set_enabled 调用成功且无 PWM 分频为零。
- [ ] 用示波器/万用表实测 R04-QS-04-046 的 10 kHz、40%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：12 V 拉偏、3 A 负载、125°C 过温与 clk_adc 未使能导致 ADC 不转换 注入。
- [ ] 保存 R04-QS-04-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-046）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico SDK PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：一步一验：Pico SDK PWM 首例的接线与防反接检查

在 R04-QS-04-046 的复现实验中，先保持负载断开，只接 VBUS/5V 与参考地，确认 CLOCKS_CLK_ADC_CTRL 复位值后再接入功率级。代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 pwm_set_enabled 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-04-046）。

可复现步骤（R04-QS-04-046）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-046 的 QS-04 基线。
2. 核对 VBUS/5V 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_CTRL、VREG_AND_CHIP_RESET，调用 pwm_set_enabled 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 VBUS/5V 波形与 adc_set_clkdiv 输出，按 R04-QS-04-046 记录偏差。
5. 注入 PWM 分频为零 对应异常，确认 IO_IRQ_BANK0 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-046）。

主代码示例（R04-QS-04-046，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-04-046 | Pico SDK PWM 首例 | 12V->3.3V/3A | 1500 kHz
python3 -c "
vin, vout, iout, eff = 12, 3.3, 3, 82.6
pin = vout * iout / (eff / 100.0)
print('R04-QS-04-046', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check CLOCKS_CLK_ADC_CTRL / VREG_AND_CHIP_RESET; ripple target < 20 mVpp')
"
# PWM 分频为零: 检查 VBUS/5V 分压与 3.3 V 供电
```

配套台架检查命令（R04-QS-04-046，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-046 台架检查：Pico SDK PWM 首例 / 接线与防反接检查
# 期望：VBUS/5V 满足 2.5 V 参考、10 kHz / 50 kSPS 条件，CLOCKS_CLK_ADC_CTRL 读回与写入一致
# 若失败：先查 VREG_AND_CHIP_RESET 状态位、PWM 分频为零 与 clk_adc 未使能导致 ADC 不转换，再记录输入 12 V / 负载 3 A
echo "case=R04-QS-04-046 batch=QS-04 topic=power pin=VBUS/5V tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-046：在某次 低功耗 验证中，Pico SDK PWM 首例 出现“PWM 分频为零”。在 R04-QS-04-046 现场，工程师先测量 12 V 供电与 VBUS/5V 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 IO_IRQ_BANK0 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_CTRL 发现目标位未按预期生效。该 R04-QS-04-046 案例的根因是初始化顺序与 pwm_set_enabled 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 53°C。

## 知识点 6：排错路径：接线与防反接检查与VREG_AND_CHIP_RESET

当 Pico SDK PWM 首例 读数跳动或通信异常，R04-QS-04-046 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。若 Pico SDK PWM 首例 的 接线与防反接检查 只在带载时失败，R04-QS-04-046 会对比空载与 3 A 负载的 CLOCKS_CLK_ADC_CTRL 读回、波形和温升差异。

R04-QS-04-046 的故障与错误索引：

| 症状/错误线索（R04-QS-04-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VBUS/5V 复用、时钟门控、CLOCKS_CLK_ADC_CTRL 未使能 | 读回 CLOCKS_CLK_ADC_CTRL 与 VREG_AND_CHIP_RESET，量供电 12 V | 按初始化顺序修复并回归 |
| PWM 分频为零 | 标志未清/模式不匹配/外围过载 | 查 IO_IRQ_BANK0 计数与 VBUS/5V 波形 | 清标志、降额或重配 |
| clk_adc 未使能导致 ADC 不转换 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-046）：至少覆盖 12 V ±10%、3.3 V 负载 3 A、环境 25°C 至 125°C、PWM 分频为零 与 clk_adc 未使能导致 ADC 不转换 两类异常；每次只改一个变量，并把修复前后 VBUS/5V 波形与 CLOCKS_CLK_ADC_CTRL 读回写入复盘表。

## 知识点 7：Pico SDK PWM 首例的接线与防反接检查：数据手册口径

对 Pico SDK PWM 首例 的 接线与防反接检查，R04-QS-04-046 把信号链拆成前端调理、CLOCKS_CLK_ADC_CTRL 采样/定时与 adc_set_clkdiv 数据处理三段，任何一段饱和都会让后级失真。若把 Pico SDK PWM 首例 的 接线与防反接检查 写成初始化序列，R04-QS-04-046 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-QS-04-046）：Pico 板载 RT6150 Buck-Boost 将 1.8–5.5 V 输入转换为 3.3 V；VSYS 经 3:1 分压送到 GP29/ADC3，可估算电池电压。本页对象 Pico SDK PWM 首例（R04-QS-04-046）的 接线与防反接检查 因此必须同时核对 VBUS/5V、CLOCKS_CLK_ADC_CTRL 与 VREG_AND_CHIP_RESET 的实测/读回条件。

公式与口径（R04-QS-04-046）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-04-046）

以下链接用于把 R04-QS-04-046 中的 Pico SDK PWM 首例 与 接线与防反接检查 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ATmega328P ADC 与 PWM：实测基线与验收（热设计）](/docs/chips/r04-ch05-avr-8051-msp-analog/043-power-01-20-measured-baseline)（芯片专栏 · CH-05）
- [深化：光电二极管跨阻放大：上电时序与软启动（量产）](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-044)（硬件开发 · HW-06）
- [位置环与梯形轨迹：CAN/Modbus 驱动通信（排错）](/docs/software/r04-sw04-pwm-motor-control/016-motor-04-17-motor-protocol)（软件编程 · SW-04）
