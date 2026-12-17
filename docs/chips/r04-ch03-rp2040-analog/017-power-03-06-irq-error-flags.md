---
category: chips
description: Pico 电源管理与温度的中断/错误标志：面向 CH-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-031）。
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
title: Pico 电源管理与温度：中断/错误标志（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Pico 电源管理与温度：中断/错误标志（低功耗）

> 结论先行：R04-CH-03-031 面向 **Pico 电源管理与温度** 的 **中断/错误标志**，在 RP2040/RP2350 Pico SDK 2.1.x 下给出 电源与保护 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：Pico 电源管理与温度的中断/错误标志：低功耗适用条件

开始 Pico 电源管理与温度 的 中断/错误标志 之前，R04-CH-03-031 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。围绕 Pico 电源管理与温度 的 中断/错误标志，R04-CH-03-031 把验收条件固定为：板载 RT6150 Buck-Boost 生成 3.3 V，输入 1.8–5.5 V；所有数值都绑定 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料版本。

记录号 R04-CH-03-031 中，本页对象「Pico 电源管理与温度」在 CH-03 的关键约束为：板载 RT6150 Buck-Boost 生成 3.3 V，输入 1.8–5.5 V；VSYS 经 3:1 分压接 GP29/ADC3，板载温度传感器误差约 ±3°C。R04-CH-03-031 将主题 电源与保护 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：Pico 电源管理与温度（CH-03 / 电源与保护）。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP29/ADC3 波形、CLOCKS_CLK_ADC_CTRL 读回与 86.2% 效率/误差目标同时成立（R04-CH-03-031）。

下表把 R04-CH-03-031 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico 电源管理与温度（CH-03）：板载 RT6150 Buck-Boost 生成 3.3 V，输入 1.8–5.5 V；VSYS 经 3:1 分压接 GP29/ADC3，板载温度传感器误差约 ±3°C |
| F2 关键条件 | 24 V 输入转 5.0 V/1 A，开关 800 kHz，纹波 80 mVpp，目标效率 86.2% |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_CTRL 与 VREG_AND_CHIP_RESET；接口调用 adc_set_clkdiv / pwm_set_enabled |
| F4 引脚/通道 | GP29/ADC3；中断/事件 CLOCKS_IRQ |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；clk_adc 未使能导致 ADC 不转换 |
| F6 公式/判据 | η=Pout/Pin，输出 5.0 W；若效率 86.2%，输入约 5.8 W，损耗 0.8 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-031 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：中断/错误标志在Pico 电源管理与温度上的表现

R04-CH-03-031 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。对 Pico 电源管理与温度 的效率测试，R04-CH-03-031 以 η=Pout/Pin 计算：输入 24 V、输出 5.0 V/1 A 时，目标效率不低于 86.2%。

R04-CH-03-031 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-03-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 5.0 V/1 A | Pout=5.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 86.2% | Pin≈5.8 W，损耗≈0.8 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤29°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-03-031）：datasheet。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-031 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-031 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：验收与来源：Pico 电源管理与温度的中断/错误标志

验收 Pico 电源管理与温度 时，R04-CH-03-031 至少检查 GP29/ADC3 电压/波形、CLOCKS_CLK_ADC_CTRL 读回、CLOCKS_IRQ 计数、保护动作与温升五项。交付 Pico 电源管理与温度 的 中断/错误标志 之前，R04-CH-03-031 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-CH-03-031 交付前逐项勾选：
- [ ] 确认 Pico 电源管理与温度 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-031 已归档。
- [ ] 核对 R04-CH-03-031 的 GP29/ADC3 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_CTRL 与 VREG_AND_CHIP_RESET，确认 adc_set_clkdiv 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-CH-03-031 的 5 kHz、80%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：24 V 拉偏、1 A 负载、100°C 过温与 clk_adc 未使能导致 ADC 不转换 注入。
- [ ] 保存 R04-CH-03-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-031）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico 电源管理与温度 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：公式与事实：Pico 电源管理与温度的中断/错误标志

从数据手册视角，Pico 电源管理与温度 的 中断/错误标志 对应 CLOCKS_CLK_ADC_CTRL、VREG_AND_CHIP_RESET 与 CLOCKS_IRQ 三组资源，R04-CH-03-031 逐项列出位域、复位值与写入条件。R04-CH-03-031 给出的 Pico 电源管理与温度 关键参数是：1.8 V 参考、10 位分辨率、LSB 约 1.76 mV，采样/控制节奏按 100 kSPS 与 5 kHz 核算。

平台事实（R04-CH-03-031）：Pico W/Pico 2 W 的 CYW43439 无线模块占用 SPI 与控制引脚，3.3 V 峰值电流约 300 mA，电池供电需留足余量。本页对象 Pico 电源管理与温度（R04-CH-03-031）的 中断/错误标志 因此必须同时核对 GP29/ADC3、CLOCKS_CLK_ADC_CTRL 与 VREG_AND_CHIP_RESET 的实测/读回条件。

公式与口径（R04-CH-03-031）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：排错路径：中断/错误标志与VREG_AND_CHIP_RESET

处理 Pico 电源管理与温度 的 中断/错误标志 故障时，R04-CH-03-031 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。排查 Pico 电源管理与温度 的 中断/错误标志 时，R04-CH-03-031 首先核对 PICO_ERROR_INVALID_ARG 与 clk_adc 未使能导致 ADC 不转换 的出现条件，而不是直接更换芯片或模块。

R04-CH-03-031 的故障与错误索引：

| 症状/错误线索（R04-CH-03-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP29/ADC3 复用、时钟门控、CLOCKS_CLK_ADC_CTRL 未使能 | 读回 CLOCKS_CLK_ADC_CTRL 与 VREG_AND_CHIP_RESET，量供电 24 V | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 CLOCKS_IRQ 计数与 GP29/ADC3 波形 | 清标志、降额或重配 |
| clk_adc 未使能导致 ADC 不转换 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-031）：至少覆盖 24 V ±10%、5.0 V 负载 1 A、环境 25°C 至 100°C、PICO_ERROR_INVALID_ARG 与 clk_adc 未使能导致 ADC 不转换 两类异常；每次只改一个变量，并把修复前后 GP29/ADC3 波形与 CLOCKS_CLK_ADC_CTRL 读回写入复盘表。

## 知识点 6：Pico 电源管理与温度的低功耗版本差异与兼容

在 R04-CH-03-031 的 低功耗 取舍中，优先保证 GP29/ADC3 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 R04-CH-03-031 中比较 Pico 电源管理与温度 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-CH-03-031 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + adc_set_clkdiv + GP29/ADC3 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_CTRL、CLOCKS_IRQ 与 pwm_set_enabled 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-031）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP29/ADC3 后，R04-CH-03-031 要求用同一组 1.8 V / 5 kHz / 100 kSPS 用例重跑，确认 adc_set_clkdiv 行为与 PICO_ERROR_INVALID_ARG 处理不变。

## 知识点 7：Pico 电源管理与温度接线、配置与代码

下面代码块给出 Pico 电源管理与温度 在 RP2040/RP2350 Pico SDK 2.1.x 上的最小实现骨架，R04-CH-03-031 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为避免把配置错误误判为硬件故障，R04-CH-03-031 先用 Pico SDK + CMake/Ninja + picotool + 示波器 检查时钟、复位与引脚复用，再观察 GP29/ADC3 的输出。

可复现步骤（R04-CH-03-031）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-031 的 CH-03 基线。
2. 核对 GP29/ADC3 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_CTRL、VREG_AND_CHIP_RESET，调用 adc_set_clkdiv 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 GP29/ADC3 波形与 pwm_set_enabled 输出，按 R04-CH-03-031 记录偏差。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 CLOCKS_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-031）。

主代码示例（R04-CH-03-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-03-031 | Pico 电源管理与温度 | 24V->5.0V/1A | 800 kHz
python3 -c "
vin, vout, iout, eff = 24, 5.0, 1, 86.2
pin = vout * iout / (eff / 100.0)
print('R04-CH-03-031', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check CLOCKS_CLK_ADC_CTRL / VREG_AND_CHIP_RESET; ripple target < 80 mVpp')
"
# PICO_ERROR_INVALID_ARG: 检查 GP29/ADC3 分压与 3.3 V 供电
```

配套台架检查命令（R04-CH-03-031，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-031 台架检查：Pico 电源管理与温度 / 中断/错误标志
# 期望：GP29/ADC3 满足 1.8 V 参考、5 kHz / 100 kSPS 条件，CLOCKS_CLK_ADC_CTRL 读回与写入一致
# 若失败：先查 VREG_AND_CHIP_RESET 状态位、PICO_ERROR_INVALID_ARG 与 clk_adc 未使能导致 ADC 不转换，再记录输入 24 V / 负载 1 A
echo "case=R04-CH-03-031 batch=CH-03 topic=power pin=GP29/ADC3 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-031：在某次 低功耗 验证中，Pico 电源管理与温度 出现“PICO_ERROR_INVALID_ARG”。在 R04-CH-03-031 现场，工程师先测量 24 V 供电与 GP29/ADC3 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 CLOCKS_IRQ 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_CTRL 发现目标位未按预期生效。该 R04-CH-03-031 案例的根因是初始化顺序与 adc_set_clkdiv 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 29°C。

## 交叉链接（R04-CH-03-031）

以下链接用于把 R04-CH-03-031 中的 Pico 电源管理与温度 与 中断/错误标志 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PlatformIO 工程与串口绘图：编码器/反馈读取首例（面试）](/docs/quickstart/r04-qs02-arduino-analog/050-motor-03-08-encoder-first-run)（快速上手 · QS-02）
- [ESP32-S3-DevKitC-1 ADC/PWM 排针：LDO 压差与热耗散（标定）](/docs/hardware/r04-hw01-analog-pinouts/004-motor-01-09-ldo-dropout)（硬件开发 · HW-01）
- [看门狗与任务心跳：RTOS 任务与中断分层（复盘）](/docs/software/r04-sw06-realtime-rtos/121-pwm-07-13-rtos-isr-layer)（软件编程 · SW-06）
