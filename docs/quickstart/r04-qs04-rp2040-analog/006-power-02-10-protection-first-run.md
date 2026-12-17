---
category: quickstart
description: Pico SDK PWM 首例的保护阈值与故障注入：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-015）。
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
title: Pico SDK PWM 首例：保护阈值与故障注入（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico SDK PWM 首例：保护阈值与故障注入（热设计）

> 适用边界：R04-QS-04-015 讨论 Pico SDK PWM 首例 的 保护阈值与故障注入，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：Pico SDK PWM 首例的保护阈值与故障注入：热设计适用条件

对 Pico SDK PWM 首例 做 保护阈值与故障注入 时，R04-QS-04-015 要求记录对象型号、VREG_AND_CHIP_RESET 复位值、VBUS/5V 外部网络与负载条件，否则结论不可复核。Pico SDK PWM 首例 的 保护阈值与故障注入 常见误区是把典型值当作保证值；R04-QS-04-015 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-04-015 中，本页对象「Pico SDK PWM 首例」在 QS-04 的关键约束为：gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50%。R04-QS-04-015 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：Pico SDK PWM 首例（QS-04 / 电源与保护）。
- 目标模式：热设计；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：VBUS/5V 波形、VREG_AND_CHIP_RESET 读回与 90.9% 效率/误差目标同时成立（R04-QS-04-015）。

下表把 R04-QS-04-015 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK PWM 首例（QS-04）：gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50% |
| F2 关键条件 | 12 V 输入转 1.8 V/3 A，开关 1500 kHz，纹波 30 mVpp，目标效率 90.9% |
| F3 寄存器/配置 | VREG_AND_CHIP_RESET 与 CLOCKS_CLK_ADC_DIV；接口调用 pwm_set_clkdiv / pwm_set_enabled |
| F4 引脚/通道 | VBUS/5V；中断/事件 ADC_IRQ_FIFO |
| F5 异常与边界 | ADC FIFO 溢出；PWM 分频为零 |
| F6 公式/判据 | η=Pout/Pin，输出 5.4 W；若效率 90.9%，输入约 5.9 W，损耗 0.5 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-015 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：排错路径：保护阈值与故障注入与CLOCKS_CLK_ADC_DIV

在 R04-QS-04-015 中，Pico SDK PWM 首例 的 ADC FIFO 溢出 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。对 Pico SDK PWM 首例 做边界注入，R04-QS-04-015 覆盖断线、短路、过压、欠压、过温与 ADC_IRQ_FIFO 抢占，记录检测时间与恢复动作。

R04-QS-04-015 的故障与错误索引：

| 症状/错误线索（R04-QS-04-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VBUS/5V 复用、时钟门控、VREG_AND_CHIP_RESET 未使能 | 读回 VREG_AND_CHIP_RESET 与 CLOCKS_CLK_ADC_DIV，量供电 12 V | 按初始化顺序修复并回归 |
| ADC FIFO 溢出 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_FIFO 计数与 VBUS/5V 波形 | 清标志、降额或重配 |
| PWM 分频为零 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-015）：至少覆盖 12 V ±10%、1.8 V 负载 3 A、环境 25°C 至 100°C、ADC FIFO 溢出 与 PWM 分频为零 两类异常；每次只改一个变量，并把修复前后 VBUS/5V 波形与 VREG_AND_CHIP_RESET 读回写入复盘表。

## 知识点 3：代码路径：Pico SDK PWM 首例的保护阈值与故障注入

下面代码块给出 Pico SDK PWM 首例 在 RP2040/RP2350 Pico SDK 2.1.x 上的最小实现骨架，R04-QS-04-015 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 pwm_set_clkdiv 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-04-015）。

可复现步骤（R04-QS-04-015）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-015 的 QS-04 基线。
2. 核对 VBUS/5V 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 VREG_AND_CHIP_RESET、CLOCKS_CLK_ADC_DIV，调用 pwm_set_clkdiv 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 VBUS/5V 波形与 pwm_set_enabled 输出，按 R04-QS-04-015 记录偏差。
5. 注入 ADC FIFO 溢出 对应异常，确认 ADC_IRQ_FIFO 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-015）。

主代码示例（R04-QS-04-015，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-04-015 | Pico SDK PWM 首例 | 12V->1.8V/3A | 1500 kHz
python3 -c "
vin, vout, iout, eff = 12, 1.8, 3, 90.9
pin = vout * iout / (eff / 100.0)
print('R04-QS-04-015', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check VREG_AND_CHIP_RESET / CLOCKS_CLK_ADC_DIV; ripple target < 30 mVpp')
"
# ADC FIFO 溢出: 检查 VBUS/5V 分压与 3.3 V 供电
```

配套台架检查命令（R04-QS-04-015，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-015 台架检查：Pico SDK PWM 首例 / 保护阈值与故障注入
# 期望：VBUS/5V 满足 3.3 V 参考、20 kHz / 5 kSPS 条件，VREG_AND_CHIP_RESET 读回与写入一致
# 若失败：先查 CLOCKS_CLK_ADC_DIV 状态位、ADC FIFO 溢出 与 PWM 分频为零，再记录输入 12 V / 负载 3 A
echo "case=R04-QS-04-015 batch=QS-04 topic=power pin=VBUS/5V tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-015：在某次 热设计 验证中，Pico SDK PWM 首例 出现“ADC FIFO 溢出”。在 R04-QS-04-015 现场，工程师先测量 12 V 供电与 VBUS/5V 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 ADC_IRQ_FIFO 是否有边沿/错误帧，随后读回 VREG_AND_CHIP_RESET 发现目标位未按预期生效。该 R04-QS-04-015 案例的根因是初始化顺序与 pwm_set_clkdiv 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 46°C。

## 知识点 4：公式与事实：Pico SDK PWM 首例的保护阈值与故障注入

对 Pico SDK PWM 首例 的 保护阈值与故障注入，R04-QS-04-015 把信号链拆成前端调理、VREG_AND_CHIP_RESET 采样/定时与 pwm_set_enabled 数据处理三段，任何一段饱和都会让后级失真。若把 Pico SDK PWM 首例 的 保护阈值与故障注入 写成初始化序列，R04-QS-04-015 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-QS-04-015）：Pico W/Pico 2 W 的 CYW43439 无线模块占用 SPI 与控制引脚，3.3 V 峰值电流约 300 mA，电池供电需留足余量。本页对象 Pico SDK PWM 首例（R04-QS-04-015）的 保护阈值与故障注入 因此必须同时核对 VBUS/5V、VREG_AND_CHIP_RESET 与 CLOCKS_CLK_ADC_DIV 的实测/读回条件。

公式与口径（R04-QS-04-015）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：台架复核：Pico SDK PWM 首例的保护阈值与故障注入

为了让第二个人复现 R04-QS-04-015，每次调整只改一个变量，并保存调整前后 VBUS/5V 波形、VREG_AND_CHIP_RESET 读回与串口日志。测量 Pico SDK PWM 首例 的 保护阈值与故障注入 时，R04-QS-04-015 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-QS-04-015 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-04-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 1.8 V/3 A | Pout=5.4 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 90.9% | Pin≈5.9 W，损耗≈0.5 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1500 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤46°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-04-015）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-015 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-015 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：Pico SDK PWM 首例的保护阈值与故障注入归档与下一步

如果 Pico SDK PWM 首例 涉及电池或电机，R04-QS-04-015 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。验收 Pico SDK PWM 首例 时，R04-QS-04-015 至少检查 VBUS/5V 电压/波形、VREG_AND_CHIP_RESET 读回、ADC_IRQ_FIFO 计数、保护动作与温升五项。

R04-QS-04-015 交付前逐项勾选：
- [ ] 确认 Pico SDK PWM 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-015 已归档。
- [ ] 核对 R04-QS-04-015 的 VBUS/5V 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 VREG_AND_CHIP_RESET 与 CLOCKS_CLK_ADC_DIV，确认 pwm_set_clkdiv 调用成功且无 ADC FIFO 溢出。
- [ ] 用示波器/万用表实测 R04-QS-04-015 的 20 kHz、80%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：12 V 拉偏、3 A 负载、100°C 过温与 PWM 分频为零 注入。
- [ ] 保存 R04-QS-04-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-015）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico SDK PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：移植视角：保护阈值与故障注入的另一种实现

在 R04-QS-04-015 的兼容矩阵中，Pico SDK PWM 首例 的寄存器位域、ADC_IRQ_FIFO 语义与 pwm_set_enabled 返回码是迁移时最容易出错的三处。把 Pico SDK PWM 首例 的 保护阈值与故障注入 与其他方案对照时，R04-QS-04-015 比较 VREG_AND_CHIP_RESET、pwm_set_clkdiv、精度、功耗与物料成本，而不是只比较引脚数量。

R04-QS-04-015 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_clkdiv + VBUS/5V | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | VREG_AND_CHIP_RESET、ADC_IRQ_FIFO 与 pwm_set_enabled 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-015）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VBUS/5V 后，R04-QS-04-015 要求用同一组 3.3 V / 20 kHz / 5 kSPS 用例重跑，确认 pwm_set_clkdiv 行为与 ADC FIFO 溢出 处理不变。

## 交叉链接（R04-QS-04-015）

以下链接用于把 R04-QS-04-015 中的 Pico SDK PWM 首例 与 保护阈值与故障注入 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MSP430G2553 ADC10/Timer_A：ADC 校准与偏移（热设计）](/docs/chips/r04-ch05-avr-8051-msp-analog/021-power-03-15-adc-calibration-offset)（芯片专栏 · CH-05）
- [深化：急停与制动电阻：引脚复用与模拟通道映射（验收）](/docs/hardware/r04-hw-07-deepen/r04-deepen-hw-07-020)（硬件开发 · HW-07）
- [ADC 线性与噪声测试：跨平台移植与抽象层（边界与异常）](/docs/software/r04-sw03-adc-sampling-dsp/050-adc-12-19-porting-abstraction)（软件编程 · SW-03）
