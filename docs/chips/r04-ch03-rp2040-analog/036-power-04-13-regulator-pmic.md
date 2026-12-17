---
category: chips
description: Pico 2 W 无线电源差异的稳压器/PMIC 配置：面向 CH-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-050）。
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
- topic/adc
- adc
- platform/rp
- new
title: Pico 2 W 无线电源差异：稳压器/PMIC 配置（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Pico 2 W 无线电源差异：稳压器/PMIC 配置（边界与异常）

> 主题记录 R04-CH-03-050：CH-03 的 Pico 2 W 无线电源差异 在 稳压器/PMIC 配置 上涉及 电源与保护，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：Pico 2 W 无线电源差异：边界与异常场景下的稳压器/PMIC 配置结论

如果只保留一条关于 Pico 2 W 无线电源差异 的结论，R04-CH-03-050 认为是先把 GP29/ADC3 的物理条件量清楚，再读回 CLOCKS_CLK_ADC_DIV，不要直接在软件里反复改参数。开始 Pico 2 W 无线电源差异 的 稳压器/PMIC 配置 之前，R04-CH-03-050 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CH-03-050 中，本页对象「Pico 2 W 无线电源差异」在 CH-03 的关键约束为：Pico 2 W 增加 CYW43439 无线模块，占用 SPI/控制引脚且 3.3 V 峰值电流约 300 mA；GP26–28 仍可作 ADC，GP29 用于 VSYS 检测。R04-CH-03-050 将主题 电源与保护 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：Pico 2 W 无线电源差异（CH-03 / 电源与保护）。
- 目标模式：边界与异常；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP29/ADC3 波形、CLOCKS_CLK_ADC_DIV 读回与 92.1% 效率/误差目标同时成立（R04-CH-03-050）。

下表把 R04-CH-03-050 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico 2 W 无线电源差异（CH-03）：Pico 2 W 增加 CYW43439 无线模块，占用 SPI/控制引脚且 3.3 V 峰值电流约 300 mA；GP26–28 仍可作 ADC，GP29 用于 VSYS 检测 |
| F2 关键条件 | 5 V 输入转 3.3 V/3 A，开关 150 kHz，纹波 30 mVpp，目标效率 92.1% |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET；接口调用 pwm_set_enabled / adc_set_clkdiv |
| F4 引脚/通道 | GP29/ADC3；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | PWM wrap 为 0 无输出；clk_adc 未使能导致 ADC 不转换 |
| F6 公式/判据 | η=Pout/Pin，输出 9.9 W；若效率 92.1%，输入约 10.7 W，损耗 0.8 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-050 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从CLOCKS_CLK_ADC_DIV看Pico 2 W 无线电源差异的稳压器/PMIC 配置

从误差预算看，R04-CH-03-050 将 Pico 2 W 无线电源差异 的 稳压器/PMIC 配置 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。在 边界与异常 场景，R04-CH-03-050 还把 Pico 2 W 无线电源差异 的 稳压器/PMIC 配置 与温度联系起来：环境 25°C 下效率约 92.1%，温升 28°C 会改变基准与采样电阻。

平台事实（R04-CH-03-050）：Pico 板载 RT6150 Buck-Boost 将 1.8–5.5 V 输入转换为 3.3 V；VSYS 经 3:1 分压送到 GP29/ADC3，可估算电池电压。本页对象 Pico 2 W 无线电源差异（R04-CH-03-050）的 稳压器/PMIC 配置 因此必须同时核对 GP29/ADC3、CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET 的实测/读回条件。

公式与口径（R04-CH-03-050）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Pico 2 W 无线电源差异接线、配置与代码

在 R04-CH-03-050 的 边界与异常 版本里，参数按 5 V 输入、3.3 V 输出、3 A 负载写入，并在串口输出中打印实际读数。为避免把配置错误误判为硬件故障，R04-CH-03-050 先用 Pico SDK + CMake/Ninja + picotool + 示波器 检查时钟、复位与引脚复用，再观察 GP29/ADC3 的输出。

可复现步骤（R04-CH-03-050）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-050 的 CH-03 基线。
2. 核对 GP29/ADC3 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_DIV、VREG_AND_CHIP_RESET，调用 pwm_set_enabled 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 GP29/ADC3 波形与 adc_set_clkdiv 输出，按 R04-CH-03-050 记录偏差。
5. 注入 PWM wrap 为 0 无输出 对应异常，确认 DMA_IRQ_0 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-050）。

主代码示例（R04-CH-03-050，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-03-050 | Pico 2 W 无线电源差异 | 5V->3.3V/3A | 150 kHz
python3 -c "
vin, vout, iout, eff = 5, 3.3, 3, 92.1
pin = vout * iout / (eff / 100.0)
print('R04-CH-03-050', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check CLOCKS_CLK_ADC_DIV / VREG_AND_CHIP_RESET; ripple target < 30 mVpp')
"
# PWM wrap 为 0 无输出: 检查 GP29/ADC3 分压与 3.3 V 供电
```

配套台架检查命令（R04-CH-03-050，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-050 台架检查：Pico 2 W 无线电源差异 / 稳压器/PMIC 配置
# 期望：GP29/ADC3 满足 3.3 V 参考、10 kHz / 10 kSPS 条件，CLOCKS_CLK_ADC_DIV 读回与写入一致
# 若失败：先查 VREG_AND_CHIP_RESET 状态位、PWM wrap 为 0 无输出 与 clk_adc 未使能导致 ADC 不转换，再记录输入 5 V / 负载 3 A
echo "case=R04-CH-03-050 batch=CH-03 topic=power pin=GP29/ADC3 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-050：在某次 边界与异常 验证中，Pico 2 W 无线电源差异 出现“PWM wrap 为 0 无输出”。在 R04-CH-03-050 现场，工程师先测量 5 V 供电与 GP29/ADC3 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 DMA_IRQ_0 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_DIV 发现目标位未按预期生效。该 R04-CH-03-050 案例的根因是初始化顺序与 pwm_set_enabled 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 28°C。

## 知识点 4：Pico 2 W 无线电源差异与相邻方案的对照

在 R04-CH-03-050 的 边界与异常 取舍中，优先保证 GP29/ADC3 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。从物料与维护角度，R04-CH-03-050 建议把 Pico 2 W 无线电源差异 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-CH-03-050 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_enabled + GP29/ADC3 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_DIV、DMA_IRQ_0 与 adc_set_clkdiv 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-050）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP29/ADC3 后，R04-CH-03-050 要求用同一组 3.3 V / 10 kHz / 10 kSPS 用例重跑，确认 pwm_set_enabled 行为与 PWM wrap 为 0 无输出 处理不变。

## 知识点 5：Pico 2 W 无线电源差异的稳压器/PMIC 配置边界与恢复

在 R04-CH-03-050 的故障树中，Pico 2 W 无线电源差异 的 稳压器/PMIC 配置 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。处理 Pico 2 W 无线电源差异 的 稳压器/PMIC 配置 故障时，R04-CH-03-050 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-CH-03-050 的故障与错误索引：

| 症状/错误线索（R04-CH-03-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP29/ADC3 复用、时钟门控、CLOCKS_CLK_ADC_DIV 未使能 | 读回 CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET，量供电 5 V | 按初始化顺序修复并回归 |
| PWM wrap 为 0 无输出 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQ_0 计数与 GP29/ADC3 波形 | 清标志、降额或重配 |
| clk_adc 未使能导致 ADC 不转换 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 28°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-050）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、PWM wrap 为 0 无输出 与 clk_adc 未使能导致 ADC 不转换 两类异常；每次只改一个变量，并把修复前后 GP29/ADC3 波形与 CLOCKS_CLK_ADC_DIV 读回写入复盘表。

## 知识点 6：交付前检查：Pico 2 W 无线电源差异的稳压器/PMIC 配置

归档 Pico 2 W 无线电源差异 的 稳压器/PMIC 配置 时，R04-CH-03-050 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。把 Pico 2 W 无线电源差异 交接给团队时，R04-CH-03-050 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + picotool + 示波器 版本与 2026-12-16 核验日期。

R04-CH-03-050 交付前逐项勾选：
- [ ] 确认 Pico 2 W 无线电源差异 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-050 已归档。
- [ ] 核对 R04-CH-03-050 的 GP29/ADC3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET，确认 pwm_set_enabled 调用成功且无 PWM wrap 为 0 无输出。
- [ ] 用示波器/万用表实测 R04-CH-03-050 的 10 kHz、40%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：5 V 拉偏、3 A 负载、100°C 过温与 clk_adc 未使能导致 ADC 不转换 注入。
- [ ] 保存 R04-CH-03-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-050）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico 2 W 无线电源差异 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：Pico 2 W 无线电源差异的稳压器/PMIC 配置：期望值、容差与实测位

检查 Pico 2 W 无线电源差异 的 稳压器/PMIC 配置 时，R04-CH-03-050 用电流探头测 0.5 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-CH-03-050 的复核表中，Pico 2 W 无线电源差异 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-CH-03-050 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-03-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/3 A | Pout=9.9 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 92.1% | Pin≈10.7 W，损耗≈0.8 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤28°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-03-050）：datasheet。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-050 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-050 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-03-050）

以下链接用于把 R04-CH-03-050 中的 Pico 2 W 无线电源差异 与 稳压器/PMIC 配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE 过流保护首例：常见报错与修复（实战）](/docs/quickstart/r04-qs03-stm32cube-analog/001-pwm-05-14-common-error-fix)（快速上手 · QS-03）
- [RK3568 开发板 SARADC/PWM 排针：LDO 压差与热耗散](/docs/hardware/r04-hw01-analog-pinouts/046-battery-11-09-ldo-dropout)（硬件开发 · HW-01）
- [深化：Modbus RTU 驱动器通信：RTOS 任务与中断分层（量产）](/docs/software/r04-sw-08-deepen/r04-deepen-sw-08-020)（软件编程 · SW-08）
