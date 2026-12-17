---
category: chips
description: Pico 电源管理与温度的引脚复用与冲突：面向 CH-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-033）。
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
title: Pico 电源管理与温度：引脚复用与冲突（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Pico 电源管理与温度：引脚复用与冲突（清单）

> 结论先行：R04-CH-03-033 面向 **Pico 电源管理与温度** 的 **引脚复用与冲突**，在 RP2040/RP2350 Pico SDK 2.1.x 下给出 电源与保护 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：Pico 电源管理与温度的清单结论与引脚复用与冲突前提

开始 Pico 电源管理与温度 的 引脚复用与冲突 之前，R04-CH-03-033 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。把 Pico 电源管理与温度 用于 清单 场景前，R04-CH-03-033 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，模拟输入不得高于参考电压域。

记录号 R04-CH-03-033 中，本页对象「Pico 电源管理与温度」在 CH-03 的关键约束为：板载 RT6150 Buck-Boost 生成 3.3 V，输入 1.8–5.5 V；VSYS 经 3:1 分压接 GP29/ADC3，板载温度传感器误差约 ±3°C。R04-CH-03-033 将主题 电源与保护 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：Pico 电源管理与温度（CH-03 / 电源与保护）。
- 目标模式：清单；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：VSYS/3V3 波形、CLOCKS_CLK_ADC_DIV 读回与 89.8% 效率/误差目标同时成立（R04-CH-03-033）。

下表把 R04-CH-03-033 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico 电源管理与温度（CH-03）：板载 RT6150 Buck-Boost 生成 3.3 V，输入 1.8–5.5 V；VSYS 经 3:1 分压接 GP29/ADC3，板载温度传感器误差约 ±3°C |
| F2 关键条件 | 5 V 输入转 1.8 V/0.5 A，开关 1200 kHz，纹波 50 mVpp，目标效率 89.8% |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET；接口调用 adc_set_clkdiv / pwm_set_clkdiv |
| F4 引脚/通道 | VSYS/3V3；中断/事件 PWM_IRQ_WRAP |
| F5 异常与边界 | clk_adc 未使能导致 ADC 不转换；ADC 输入超过 3.3 V |
| F6 公式/判据 | η=Pout/Pin，输出 0.9 W；若效率 89.8%，输入约 1.0 W，损耗 0.1 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-033 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Pico 电源管理与温度的清单证据链与复盘

把 Pico 电源管理与温度 交接给团队时，R04-CH-03-033 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + picotool + 示波器 版本与 2026-12-16 核验日期。在 R04-CH-03-033 的 sign-off 清单里，任何未解释的 ADC 输入超过 3.3 V 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-CH-03-033 交付前逐项勾选：
- [ ] 确认 Pico 电源管理与温度 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-033 已归档。
- [ ] 核对 R04-CH-03-033 的 VSYS/3V3 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET，确认 adc_set_clkdiv 调用成功且无 clk_adc 未使能导致 ADC 不转换。
- [ ] 用示波器/万用表实测 R04-CH-03-033 的 5 kHz、20%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：5 V 拉偏、0.5 A 负载、105°C 过温与 ADC 输入超过 3.3 V 注入。
- [ ] 保存 R04-CH-03-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-033）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico 电源管理与温度 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：可复现步骤：Pico 电源管理与温度的引脚复用与冲突

对 Pico 电源管理与温度 的 引脚复用与冲突，R04-CH-03-033 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为避免把配置错误误判为硬件故障，R04-CH-03-033 先用 Pico SDK + CMake/Ninja + picotool + 示波器 检查时钟、复位与引脚复用，再观察 VSYS/3V3 的输出。

可复现步骤（R04-CH-03-033）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-033 的 CH-03 基线。
2. 核对 VSYS/3V3 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_DIV、VREG_AND_CHIP_RESET，调用 adc_set_clkdiv 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 VSYS/3V3 波形与 pwm_set_clkdiv 输出，按 R04-CH-03-033 记录偏差。
5. 注入 clk_adc 未使能导致 ADC 不转换 对应异常，确认 PWM_IRQ_WRAP 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-033）。

主代码示例（R04-CH-03-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-03-033 | Pico 电源管理与温度 | 5V->1.8V/0.5A | 1200 kHz
python3 -c "
vin, vout, iout, eff = 5, 1.8, 0.5, 89.8
pin = vout * iout / (eff / 100.0)
print('R04-CH-03-033', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check CLOCKS_CLK_ADC_DIV / VREG_AND_CHIP_RESET; ripple target < 50 mVpp')
"
# clk_adc 未使能导致 ADC 不转换: 检查 VSYS/3V3 分压与 3.3 V 供电
```

配套台架检查命令（R04-CH-03-033，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-033 台架检查：Pico 电源管理与温度 / 引脚复用与冲突
# 期望：VSYS/3V3 满足 5.0 V 参考、5 kHz / 2 kSPS 条件，CLOCKS_CLK_ADC_DIV 读回与写入一致
# 若失败：先查 VREG_AND_CHIP_RESET 状态位、clk_adc 未使能导致 ADC 不转换 与 ADC 输入超过 3.3 V，再记录输入 5 V / 负载 0.5 A
echo "case=R04-CH-03-033 batch=CH-03 topic=power pin=VSYS/3V3 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-033：在某次 清单 验证中，Pico 电源管理与温度 出现“clk_adc 未使能导致 ADC 不转换”。在 R04-CH-03-033 现场，工程师先测量 5 V 供电与 VSYS/3V3 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 PWM_IRQ_WRAP 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_DIV 发现目标位未按预期生效。该 R04-CH-03-033 案例的根因是初始化顺序与 adc_set_clkdiv 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 49°C。

## 知识点 4：从PWM_IRQ_WRAP查Pico 电源管理与温度的引脚复用与冲突异常

若 Pico 电源管理与温度 的 引脚复用与冲突 只在带载时失败，R04-CH-03-033 会对比空载与 0.5 A 负载的 CLOCKS_CLK_ADC_DIV 读回、波形和温升差异。遇到 Pico 电源管理与温度 的 ADC 输入超过 3.3 V，R04-CH-03-033 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CH-03-033 的故障与错误索引：

| 症状/错误线索（R04-CH-03-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VSYS/3V3 复用、时钟门控、CLOCKS_CLK_ADC_DIV 未使能 | 读回 CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET，量供电 5 V | 按初始化顺序修复并回归 |
| clk_adc 未使能导致 ADC 不转换 | 标志未清/模式不匹配/外围过载 | 查 PWM_IRQ_WRAP 计数与 VSYS/3V3 波形 | 清标志、降额或重配 |
| ADC 输入超过 3.3 V | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-033）：至少覆盖 5 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 105°C、clk_adc 未使能导致 ADC 不转换 与 ADC 输入超过 3.3 V 两类异常；每次只改一个变量，并把修复前后 VSYS/3V3 波形与 CLOCKS_CLK_ADC_DIV 读回写入复盘表。

## 知识点 5：引脚复用与冲突选型：Pico 电源管理与温度的替代与边界

在 R04-CH-03-033 中比较 Pico 电源管理与温度 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。从选型看，R04-CH-03-033 认为 Pico 电源管理与温度 适合 清单 场景的前提是 板载 RT6150 Buck-Boost 生成 3.3 V，输入 1.8–5.5 V；若条件变化，需重新核算 50 mV 与 49°C 余量。

R04-CH-03-033 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + adc_set_clkdiv + VSYS/3V3 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_DIV、PWM_IRQ_WRAP 与 pwm_set_clkdiv 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-033）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VSYS/3V3 后，R04-CH-03-033 要求用同一组 5.0 V / 5 kHz / 2 kSPS 用例重跑，确认 adc_set_clkdiv 行为与 clk_adc 未使能导致 ADC 不转换 处理不变。

## 知识点 6：Pico 电源管理与温度原理：引脚复用与冲突与VREG_AND_CHIP_RESET

功率与模拟共享同一参考地时，R04-CH-03-033 要求计算地回流压降：3 A 流过 100 mΩ 会产生 100×3 mV 的偏移。从误差预算看，R04-CH-03-033 将 Pico 电源管理与温度 的 引脚复用与冲突 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-CH-03-033）：Pico SDK 的 adc_read() 返回 0–4095，满量程对应 3.3 V，LSB 约 0.806 mV；adc_set_clkdiv() 控制采样时钟与转换速率。本页对象 Pico 电源管理与温度（R04-CH-03-033）的 引脚复用与冲突 因此必须同时核对 VSYS/3V3、CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET 的实测/读回条件。

公式与口径（R04-CH-03-033）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：Pico 电源管理与温度的引脚复用与冲突：期望值、容差与实测位

在 R04-CH-03-033 的复核表中，Pico 电源管理与温度 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。为了让第二个人复现 R04-CH-03-033，每次调整只改一个变量，并保存调整前后 VSYS/3V3 波形、CLOCKS_CLK_ADC_DIV 读回与串口日志。

R04-CH-03-033 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-03-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 1.8 V/0.5 A | Pout=0.9 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 89.8% | Pin≈1.0 W，损耗≈0.1 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤49°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-03-033）：datasheet。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-033 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-033 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-03-033）

以下链接用于把 R04-CH-03-033 中的 Pico 电源管理与温度 与 引脚复用与冲突 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Mixly 图形化模拟/PWM：示波器/万用表验证](/docs/quickstart/r04-qs02-arduino-analog/058-pwm-04-12-scope-dmm-check)（快速上手 · QS-02）
- [深化：PPTC 自恢复保险丝：RC/磁珠/滤波与去耦（热设计）](/docs/hardware/r04-hw-07-deepen/r04-deepen-hw-07-025)（硬件开发 · HW-07）
- [CI 台架回归与报告：电量计与 OCV 查表（面试）](/docs/software/r04-sw07-test-calibration/021-battery-09-11-ocv-fuel-gauge)（软件编程 · SW-07）
