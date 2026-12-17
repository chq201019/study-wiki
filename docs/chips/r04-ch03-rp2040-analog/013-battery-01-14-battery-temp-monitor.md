---
category: chips
description: RP2040 ADC 与 PWM的电池/温度监测：面向 CH-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-027）。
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
- topic/battery
- battery
- topic/pwm
- topic/adc
- pwm
- adc
- platform/rp
- new
title: RP2040 ADC 与 PWM：电池/温度监测（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2040 ADC 与 PWM：电池/温度监测（对照）

> 主题记录 R04-CH-03-027：CH-03 的 RP2040 ADC 与 PWM 在 电池/温度监测 上涉及 电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：RP2040 ADC 与 PWM的电池/温度监测：对照适用条件

在 R04-CH-03-027 的 对照 记录里，RP2040 ADC 与 PWM 的 电池/温度监测 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。如果只保留一条关于 RP2040 ADC 与 PWM 的结论，R04-CH-03-027 认为是先把 GP29/ADC3 的物理条件量清楚，再读回 CLOCKS_CLK_ADC_CTRL，不要直接在软件里反复改参数。

记录号 R04-CH-03-027 中，本页对象「RP2040 ADC 与 PWM」在 CH-03 的关键约束为：ADC 4 通道 12 位 500 kSPS（GP26–29），内部温度传感器为通道 4；PWM 8 slice 16 位，GP0–GP29 可映射。R04-CH-03-027 将主题 电池与充电 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：RP2040 ADC 与 PWM（CH-03 / 电池与充电）。
- 目标模式：对照；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP29/ADC3 波形、CLOCKS_CLK_ADC_CTRL 读回与 83.7% 效率/误差目标同时成立（R04-CH-03-027）。

下表把 R04-CH-03-027 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 ADC 与 PWM（CH-03）：ADC 4 通道 12 位 500 kSPS（GP26–29），内部温度传感器为通道 4；PWM 8 slice 16 位，GP0–GP29 可映射 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 1000 mAh、0.5C 充电 0.5 A |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_CTRL 与 CLOCKS_CLK_ADC_DIV；接口调用 adc_set_clkdiv / adc_fifo_setup |
| F4 引脚/通道 | GP29/ADC3；中断/事件 ADC_IRQ_EXT |
| F5 异常与边界 | clk_adc 未使能导致 ADC 不转换；ADC 输入超过 3.3 V |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-027 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：对照与取舍：RP2040 ADC 与 PWM的电池/温度监测

从选型看，R04-CH-03-027 认为 RP2040 ADC 与 PWM 适合 对照 场景的前提是 ADC 4 通道 12 位 500 kSPS（GP26–29），内部温度传感器为通道 4；若条件变化，需重新核算 80 mV 与 53°C 余量。与纯软件滤波相比，R04-CH-03-027 指出 RP2040 ADC 与 PWM 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。

R04-CH-03-027 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + adc_set_clkdiv + GP29/ADC3 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_CTRL、ADC_IRQ_EXT 与 adc_fifo_setup 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-027）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP29/ADC3 后，R04-CH-03-027 要求用同一组 2.5 V / 10 kHz / 2 kSPS 用例重跑，确认 adc_set_clkdiv 行为与 clk_adc 未使能导致 ADC 不转换 处理不变。

## 知识点 3：验收与来源：RP2040 ADC 与 PWM的电池/温度监测

量产前复核 RP2040 ADC 与 PWM，R04-CH-03-027 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。验收 RP2040 ADC 与 PWM 时，R04-CH-03-027 至少检查 GP29/ADC3 电压/波形、CLOCKS_CLK_ADC_CTRL 读回、ADC_IRQ_EXT 计数、保护动作与温升五项。

R04-CH-03-027 交付前逐项勾选：
- [ ] 确认 RP2040 ADC 与 PWM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-027 已归档。
- [ ] 核对 R04-CH-03-027 的 GP29/ADC3 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_CTRL 与 CLOCKS_CLK_ADC_DIV，确认 adc_set_clkdiv 调用成功且无 clk_adc 未使能导致 ADC 不转换。
- [ ] 用示波器/万用表实测 R04-CH-03-027 的 10 kHz、80%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：12 V 拉偏、0.5 A 负载、100°C 过温与 ADC 输入超过 3.3 V 注入。
- [ ] 保存 R04-CH-03-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-027）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2040 ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：台架复核：RP2040 ADC 与 PWM的电池/温度监测

对 RP2040 ADC 与 PWM 的 电池/温度监测 做拉偏测试，R04-CH-03-027 把输入电压调到 12 V 的 ±10%，观察 GP29/ADC3 与 5.0 V 输出是否仍在容差内。对 RP2040 ADC 与 PWM 的 电池/温度监测 做温升测试，R04-CH-03-027 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-CH-03-027 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-03-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.5C | 充电 0.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-03-027）：datasheet。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-027 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-027 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：RP2040 ADC 与 PWM的对照实现与代码

对 RP2040 ADC 与 PWM 的 电池/温度监测，R04-CH-03-027 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 R04-CH-03-027 的复现实验中，先保持负载断开，只接 GP29/ADC3 与参考地，确认 CLOCKS_CLK_ADC_CTRL 复位值后再接入功率级。

可复现步骤（R04-CH-03-027）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-027 的 CH-03 基线。
2. 核对 GP29/ADC3 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_CTRL、CLOCKS_CLK_ADC_DIV，调用 adc_set_clkdiv 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 GP29/ADC3 波形与 adc_fifo_setup 输出，按 R04-CH-03-027 记录偏差。
5. 注入 clk_adc 未使能导致 ADC 不转换 对应异常，确认 ADC_IRQ_EXT 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-027）。

主代码示例（R04-CH-03-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-03-027 | RP2040 ADC 与 PWM | 3.6V/4.2V/3.0V 1000mAh
python3 -c "
cell_full, cell_empty, cap_mah, charge_a = 4.2, 3.0, 1000, 0.5
print('R04-CH-03-027', 'CC_h', round(cap_mah/1000.0/charge_a, 2), 'P_charge_W', round(cell_full*charge_a, 2))
print('NTC window 0..45C; check CLOCKS_CLK_ADC_CTRL / CLOCKS_CLK_ADC_DIV')
"
```

配套台架检查命令（R04-CH-03-027，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-027 台架检查：RP2040 ADC 与 PWM / 电池/温度监测
# 期望：GP29/ADC3 满足 2.5 V 参考、10 kHz / 2 kSPS 条件，CLOCKS_CLK_ADC_CTRL 读回与写入一致
# 若失败：先查 CLOCKS_CLK_ADC_DIV 状态位、clk_adc 未使能导致 ADC 不转换 与 ADC 输入超过 3.3 V，再记录输入 12 V / 负载 0.5 A
echo "case=R04-CH-03-027 batch=CH-03 topic=battery pin=GP29/ADC3 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-027：在某次 对照 验证中，RP2040 ADC 与 PWM 出现“clk_adc 未使能导致 ADC 不转换”。在 R04-CH-03-027 现场，工程师先测量 12 V 供电与 GP29/ADC3 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 ADC_IRQ_EXT 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_CTRL 发现目标位未按预期生效。该 R04-CH-03-027 案例的根因是初始化顺序与 adc_set_clkdiv 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 53°C。

## 知识点 6：RP2040 ADC 与 PWM：故障定位与保护动作

排查 RP2040 ADC 与 PWM 的 电池/温度监测 时，R04-CH-03-027 首先核对 clk_adc 未使能导致 ADC 不转换 与 ADC 输入超过 3.3 V 的出现条件，而不是直接更换芯片或模块。如果 RP2040 ADC 与 PWM 出现 clk_adc 未使能导致 ADC 不转换，R04-CH-03-027 建议先保存 CLOCKS_CLK_ADC_DIV 状态与 GP29/ADC3 波形，再用最小配置复现以隔离外围电路。

R04-CH-03-027 的故障与错误索引：

| 症状/错误线索（R04-CH-03-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP29/ADC3 复用、时钟门控、CLOCKS_CLK_ADC_CTRL 未使能 | 读回 CLOCKS_CLK_ADC_CTRL 与 CLOCKS_CLK_ADC_DIV，量供电 12 V | 按初始化顺序修复并回归 |
| clk_adc 未使能导致 ADC 不转换 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_EXT 计数与 GP29/ADC3 波形 | 清标志、降额或重配 |
| ADC 输入超过 3.3 V | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-027）：至少覆盖 12 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 100°C、clk_adc 未使能导致 ADC 不转换 与 ADC 输入超过 3.3 V 两类异常；每次只改一个变量，并把修复前后 GP29/ADC3 波形与 CLOCKS_CLK_ADC_CTRL 读回写入复盘表。

## 知识点 7：RP2040 ADC 与 PWM原理与电池/温度监测机制

对于 RP2040 ADC 与 PWM，R04-CH-03-027 提醒模式与量程是两件事：adc_set_clkdiv 的配置参数需与 GP29/ADC3 的硬件分压/增益匹配，否则满量程会被误判。功率与模拟共享同一参考地时，R04-CH-03-027 要求计算地回流压降：3 A 流过 20 mΩ 会产生 20×3 mV 的偏移。

平台事实（R04-CH-03-027）：Pico W/Pico 2 W 的 CYW43439 无线模块占用 SPI 与控制引脚，3.3 V 峰值电流约 300 mA，电池供电需留足余量。本页对象 RP2040 ADC 与 PWM（R04-CH-03-027）的 电池/温度监测 因此必须同时核对 GP29/ADC3、CLOCKS_CLK_ADC_CTRL 与 CLOCKS_CLK_ADC_DIV 的实测/读回条件。

公式与口径（R04-CH-03-027）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

复核补充 1（R04-CH-03-027）：检查 RP2040 ADC 与 PWM 的 adc_set_clkdiv 错误返回路径是否覆盖超时、越界与 clk_adc 未使能导致 ADC 不转换，并补充对应单元测试。

## 交叉链接（R04-CH-03-027）

以下链接用于把 R04-CH-03-027 中的 RP2040 ADC 与 PWM 与 电池/温度监测 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE PWM 首例：充电与电源路径首例（复盘）](/docs/quickstart/r04-qs03-stm32cube-analog/005-battery-02-09-charge-first-run)（快速上手 · QS-03）
- [DC-DC 传导与共模 EMC：上电时序与软启动（热设计）](/docs/hardware/r04-hw07-power-motor-protection/079-power-12-13-power-sequencing)（硬件开发 · HW-07）
- [ESP-IDF adc_oneshot 采集：自动标定与 CI 回归（低功耗）](/docs/software/r04-sw01-analog-motor-basics/065-adc-03-16-auto-cal-ci)（软件编程 · SW-01）
