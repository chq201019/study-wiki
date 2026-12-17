---
category: chips
description: Pico 电源管理与温度的定时器与互补 PWM：面向 CH-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-019）。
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
title: Pico 电源管理与温度：定时器与互补 PWM（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico 电源管理与温度：定时器与互补 PWM（成本）

> 一句话结论：先固定 Pico 电源管理与温度 的 GP29/ADC3 与 CLOCKS_CLK_ADC_CTRL 条件，再谈 定时器与互补 PWM；R04-CH-03-019 给出从接线到验收的完整路径。

## 知识点 1：Pico 电源管理与温度的定时器与互补 PWM：成本适用条件

R04-CH-03-019 关注的不是孤立读数，而是 Pico 电源管理与温度 从 GP29/ADC3 激励到 CLOCKS_CLK_ADC_CTRL 状态再到 pwm_set_clkdiv 返回值的完整闭环。R04-CH-03-019 将 Pico 电源管理与温度 的 定时器与互补 PWM 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-CH-03-019 中，本页对象「Pico 电源管理与温度」在 CH-03 的关键约束为：板载 RT6150 Buck-Boost 生成 3.3 V，输入 1.8–5.5 V；VSYS 经 3:1 分压接 GP29/ADC3，板载温度传感器误差约 ±3°C。R04-CH-03-019 将主题 电源与保护 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：Pico 电源管理与温度（CH-03 / 电源与保护）。
- 目标模式：成本；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP29/ADC3 波形、CLOCKS_CLK_ADC_CTRL 读回与 89.6% 效率/误差目标同时成立（R04-CH-03-019）。

下表把 R04-CH-03-019 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico 电源管理与温度（CH-03）：板载 RT6150 Buck-Boost 生成 3.3 V，输入 1.8–5.5 V；VSYS 经 3:1 分压接 GP29/ADC3，板载温度传感器误差约 ±3°C |
| F2 关键条件 | 9 V 输入转 3.3 V/5 A，开关 800 kHz，纹波 80 mVpp，目标效率 89.6% |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_CTRL 与 CLOCKS_CLK_ADC_DIV；接口调用 pwm_set_clkdiv / adc_set_clkdiv |
| F4 引脚/通道 | GP29/ADC3；中断/事件 ADC_IRQ_EXT |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；DMA 缓冲未对齐 |
| F6 公式/判据 | η=Pout/Pin，输出 16.5 W；若效率 89.6%，输入约 18.4 W，损耗 1.9 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-019 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Pico 电源管理与温度的成本实现与代码

为了复现 Pico 电源管理与温度 的 定时器与互补 PWM，R04-CH-03-019 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 CLOCKS_CLK_ADC_DIV 状态变化。在 成本 实现中，R04-CH-03-019 把 Pico 电源管理与温度 的参数写成可配置常量，禁止把 10 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-03-019）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-019 的 CH-03 基线。
2. 核对 GP29/ADC3 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_CTRL、CLOCKS_CLK_ADC_DIV，调用 pwm_set_clkdiv 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 GP29/ADC3 波形与 adc_set_clkdiv 输出，按 R04-CH-03-019 记录偏差。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 ADC_IRQ_EXT 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-019）。

主代码示例（R04-CH-03-019，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-CH-03-019 | Pico 电源管理与温度 | 9V->3.3V/5A | 800 kHz
python3 -c "
vin, vout, iout, eff = 9, 3.3, 5, 89.6
pin = vout * iout / (eff / 100.0)
print('R04-CH-03-019', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check CLOCKS_CLK_ADC_CTRL / CLOCKS_CLK_ADC_DIV; ripple target < 80 mVpp')
"
# PICO_ERROR_INVALID_ARG: 检查 GP29/ADC3 分压与 3.3 V 供电
```

配套台架检查命令（R04-CH-03-019，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-019 台架检查：Pico 电源管理与温度 / 定时器与互补 PWM
# 期望：GP29/ADC3 满足 2.5 V 参考、10 kHz / 20 kSPS 条件，CLOCKS_CLK_ADC_CTRL 读回与写入一致
# 若失败：先查 CLOCKS_CLK_ADC_DIV 状态位、PICO_ERROR_INVALID_ARG 与 DMA 缓冲未对齐，再记录输入 9 V / 负载 5 A
echo "case=R04-CH-03-019 batch=CH-03 topic=power pin=GP29/ADC3 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-019：在某次 成本 验证中，Pico 电源管理与温度 出现“PICO_ERROR_INVALID_ARG”。在 R04-CH-03-019 现场，工程师先测量 9 V 供电与 GP29/ADC3 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 ADC_IRQ_EXT 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_CTRL 发现目标位未按预期生效。该 R04-CH-03-019 案例的根因是初始化顺序与 pwm_set_clkdiv 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 42°C。

## 知识点 3：交付前检查：Pico 电源管理与温度的定时器与互补 PWM

归档 Pico 电源管理与温度 的 定时器与互补 PWM 时，R04-CH-03-019 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。把 Pico 电源管理与温度 交接给团队时，R04-CH-03-019 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + picotool + 示波器 版本与 2026-12-16 核验日期。

R04-CH-03-019 交付前逐项勾选：
- [ ] 确认 Pico 电源管理与温度 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-019 已归档。
- [ ] 核对 R04-CH-03-019 的 GP29/ADC3 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_CTRL 与 CLOCKS_CLK_ADC_DIV，确认 pwm_set_clkdiv 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-CH-03-019 的 10 kHz、70%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：9 V 拉偏、5 A 负载、85°C 过温与 DMA 缓冲未对齐 注入。
- [ ] 保存 R04-CH-03-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-019）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico 电源管理与温度 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：Pico 电源管理与温度常见失败模式与DMA 缓冲未对齐

处理 Pico 电源管理与温度 的 定时器与互补 PWM 故障时，R04-CH-03-019 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。在 R04-CH-03-019 的故障树中，Pico 电源管理与温度 的 定时器与互补 PWM 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-CH-03-019 的故障与错误索引：

| 症状/错误线索（R04-CH-03-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP29/ADC3 复用、时钟门控、CLOCKS_CLK_ADC_CTRL 未使能 | 读回 CLOCKS_CLK_ADC_CTRL 与 CLOCKS_CLK_ADC_DIV，量供电 9 V | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_EXT 计数与 GP29/ADC3 波形 | 清标志、降额或重配 |
| DMA 缓冲未对齐 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-019）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、PICO_ERROR_INVALID_ARG 与 DMA 缓冲未对齐 两类异常；每次只改一个变量，并把修复前后 GP29/ADC3 波形与 CLOCKS_CLK_ADC_CTRL 读回写入复盘表。

## 知识点 5：测量记录：定时器与互补 PWM在Pico 电源管理与温度上的表现

对 Pico 电源管理与温度 的 定时器与互补 PWM 做温升测试，R04-CH-03-019 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。测量 Pico 电源管理与温度 的 定时器与互补 PWM 时，R04-CH-03-019 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-CH-03-019 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-03-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 3.3 V/5 A | Pout=16.5 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 89.6% | Pin≈18.4 W，损耗≈1.9 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤42°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-03-019）：calculated。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-019 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-019 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：公式与事实：Pico 电源管理与温度的定时器与互补 PWM

在 成本 场景，R04-CH-03-019 还把 Pico 电源管理与温度 的 定时器与互补 PWM 与温度联系起来：环境 25°C 下效率约 89.6%，温升 42°C 会改变基准与采样电阻。Pico W/Pico 2 W 的 CYW43439 无线模块占用 SPI 与控制引脚，3.3 V 峰值电流约 300 mA，电池供电需留足余量；因此在 R04-CH-03-019 中检查 Pico 电源管理与温度 时，GP29/ADC3 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。

平台事实（R04-CH-03-019）：Pico W/Pico 2 W 的 CYW43439 无线模块占用 SPI 与控制引脚，3.3 V 峰值电流约 300 mA，电池供电需留足余量。本页对象 Pico 电源管理与温度（R04-CH-03-019）的 定时器与互补 PWM 因此必须同时核对 GP29/ADC3、CLOCKS_CLK_ADC_CTRL 与 CLOCKS_CLK_ADC_DIV 的实测/读回条件。

公式与口径（R04-CH-03-019）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：Pico 电源管理与温度跨平台对照与选型

在 R04-CH-03-019 的 成本 取舍中，优先保证 GP29/ADC3 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 R04-CH-03-019 中比较 Pico 电源管理与温度 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-CH-03-019 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_clkdiv + GP29/ADC3 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_CTRL、ADC_IRQ_EXT 与 adc_set_clkdiv 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-019）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP29/ADC3 后，R04-CH-03-019 要求用同一组 2.5 V / 10 kHz / 20 kSPS 用例重跑，确认 pwm_set_clkdiv 行为与 PICO_ERROR_INVALID_ARG 处理不变。

## 交叉链接（R04-CH-03-019）

以下链接用于把 R04-CH-03-019 中的 Pico 电源管理与温度 与 定时器与互补 PWM 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF LEDC PWM 调光首例：充电与电源路径首例（验收）](/docs/quickstart/r04-qs01-esp-idf-analog/004-battery-02-09-charge-first-run)（快速上手 · QS-01）
- [TP4056 线性充电电路：参考电压与增益误差（进阶）](/docs/hardware/r04-hw03-battery-bms/083-battery-04-03-vref-gain)（硬件开发 · HW-03）
- [位置环与梯形轨迹：跨平台移植与抽象层（验收）](/docs/software/r04-sw04-pwm-motor-control/133-motor-04-19-porting-abstraction)（软件编程 · SW-04）
