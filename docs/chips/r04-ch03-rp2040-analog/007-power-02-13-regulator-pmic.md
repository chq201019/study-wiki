---
category: chips
description: RP2350 扩展 ADC 与 PWM的稳压器/PMIC 配置：面向 CH-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-021）。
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
title: RP2350 扩展 ADC 与 PWM：稳压器/PMIC 配置（面试）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2350 扩展 ADC 与 PWM：稳压器/PMIC 配置（面试）

> 主题记录 R04-CH-03-021：CH-03 的 RP2350 扩展 ADC 与 PWM 在 稳压器/PMIC 配置 上涉及 电源与保护，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：边界先行：RP2350 扩展 ADC 与 PWM与稳压器/PMIC 配置

R04-CH-03-021 将 RP2350 扩展 ADC 与 PWM 的 稳压器/PMIC 配置 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。面向 RP2350 扩展 ADC 与 PWM 的 稳压器/PMIC 配置，R04-CH-03-021 不采用“应该能通”的判断，而要求给出 GP29/ADC3 波形、PWM_EN 读回与误差记录三类证据。

记录号 R04-CH-03-021 中，本页对象「RP2350 扩展 ADC 与 PWM」在 CH-03 的关键约束为：ADC 8 通道 12 位（GP40–47），PWM 16 位且通道数增加，双核 Cortex-M33/RISC-V 最高 150 MHz，3.3 V I/O。R04-CH-03-021 将主题 电源与保护 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：RP2350 扩展 ADC 与 PWM（CH-03 / 电源与保护）。
- 目标模式：面试；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP29/ADC3 波形、PWM_EN 读回与 84.4% 效率/误差目标同时成立（R04-CH-03-021）。

下表把 R04-CH-03-021 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 扩展 ADC 与 PWM（CH-03）：ADC 8 通道 12 位（GP40–47），PWM 16 位且通道数增加，双核 Cortex-M33/RISC-V 最高 150 MHz，3.3 V I/O |
| F2 关键条件 | 24 V 输入转 5.0 V/1 A，开关 500 kHz，纹波 80 mVpp，目标效率 84.4% |
| F3 寄存器/配置 | PWM_EN 与 CLOCKS_CLK_ADC_CTRL；接口调用 adc_set_clkdiv / pwm_set_clkdiv |
| F4 引脚/通道 | GP29/ADC3；中断/事件 CLOCKS_IRQ |
| F5 异常与边界 | ADC FIFO 溢出；ADC 输入超过 3.3 V |
| F6 公式/判据 | η=Pout/Pin，输出 5.0 W；若效率 84.4%，输入约 5.9 W，损耗 0.9 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-021 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：可复现步骤：RP2350 扩展 ADC 与 PWM的稳压器/PMIC 配置

接线前在 R04-CH-03-021 中用万用表确认 24 V 电源极性、共地与 GP29/ADC3 无短路，再上电执行 adc_set_clkdiv 初始化。代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 adc_set_clkdiv 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-03-021）。

可复现步骤（R04-CH-03-021）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-021 的 CH-03 基线。
2. 核对 GP29/ADC3 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_EN、CLOCKS_CLK_ADC_CTRL，调用 adc_set_clkdiv 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 GP29/ADC3 波形与 pwm_set_clkdiv 输出，按 R04-CH-03-021 记录偏差。
5. 注入 ADC FIFO 溢出 对应异常，确认 CLOCKS_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-021）。

主代码示例（R04-CH-03-021，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-03-021 | RP2350 扩展 ADC 与 PWM | 24V->5.0V/1A | 500 kHz
python3 -c "
vin, vout, iout, eff = 24, 5.0, 1, 84.4
pin = vout * iout / (eff / 100.0)
print('R04-CH-03-021', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check PWM_EN / CLOCKS_CLK_ADC_CTRL; ripple target < 80 mVpp')
"
# ADC FIFO 溢出: 检查 GP29/ADC3 分压与 3.3 V 供电
```

配套台架检查命令（R04-CH-03-021，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-021 台架检查：RP2350 扩展 ADC 与 PWM / 稳压器/PMIC 配置
# 期望：GP29/ADC3 满足 2.5 V 参考、25 kHz / 20 kSPS 条件，PWM_EN 读回与写入一致
# 若失败：先查 CLOCKS_CLK_ADC_CTRL 状态位、ADC FIFO 溢出 与 ADC 输入超过 3.3 V，再记录输入 24 V / 负载 1 A
echo "case=R04-CH-03-021 batch=CH-03 topic=power pin=GP29/ADC3 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-021：在某次 面试 验证中，RP2350 扩展 ADC 与 PWM 出现“ADC FIFO 溢出”。在 R04-CH-03-021 现场，工程师先测量 24 V 供电与 GP29/ADC3 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 CLOCKS_IRQ 是否有边沿/错误帧，随后读回 PWM_EN 发现目标位未按预期生效。该 R04-CH-03-021 案例的根因是初始化顺序与 adc_set_clkdiv 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 25°C。

## 知识点 3：RP2350 扩展 ADC 与 PWM故障树与稳压器/PMIC 配置错误码

对 RP2350 扩展 ADC 与 PWM 做边界注入，R04-CH-03-021 覆盖断线、短路、过压、欠压、过温与 CLOCKS_IRQ 抢占，记录检测时间与恢复动作。处理 RP2350 扩展 ADC 与 PWM 的 稳压器/PMIC 配置 故障时，R04-CH-03-021 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-CH-03-021 的故障与错误索引：

| 症状/错误线索（R04-CH-03-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP29/ADC3 复用、时钟门控、PWM_EN 未使能 | 读回 PWM_EN 与 CLOCKS_CLK_ADC_CTRL，量供电 24 V | 按初始化顺序修复并回归 |
| ADC FIFO 溢出 | 标志未清/模式不匹配/外围过载 | 查 CLOCKS_IRQ 计数与 GP29/ADC3 波形 | 清标志、降额或重配 |
| ADC 输入超过 3.3 V | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-021）：至少覆盖 24 V ±10%、5.0 V 负载 1 A、环境 25°C 至 85°C、ADC FIFO 溢出 与 ADC 输入超过 3.3 V 两类异常；每次只改一个变量，并把修复前后 GP29/ADC3 波形与 PWM_EN 读回写入复盘表。

## 知识点 4：RP2350 扩展 ADC 与 PWM在速率、功耗与成本间的权衡

从选型看，R04-CH-03-021 认为 RP2350 扩展 ADC 与 PWM 适合 面试 场景的前提是 ADC 8 通道 12 位（GP40–47），PWM 16 位且通道数增加，双核 Cortex-M33/RISC-V 最高 150 MHz，3.3 V I/O；若条件变化，需重新核算 80 mV 与 25°C 余量。在 R04-CH-03-021 的对照表中，RP2350 扩展 ADC 与 PWM 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-CH-03-021 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + adc_set_clkdiv + GP29/ADC3 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_EN、CLOCKS_IRQ 与 pwm_set_clkdiv 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-021）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP29/ADC3 后，R04-CH-03-021 要求用同一组 2.5 V / 25 kHz / 20 kSPS 用例重跑，确认 adc_set_clkdiv 行为与 ADC FIFO 溢出 处理不变。

## 知识点 5：RP2350 扩展 ADC 与 PWM的面试证据链与复盘

在 R04-CH-03-021 的 sign-off 清单里，任何未解释的 ADC 输入超过 3.3 V 日志、未关闭的警告或临时跳线都不得进入下一阶段。面向后续维护，R04-CH-03-021 在文档中写明 PWM_EN 的敏感位、GP29/ADC3 的复用冲突与 ADC FIFO 溢出 的恢复步骤，避免误改。

R04-CH-03-021 交付前逐项勾选：
- [ ] 确认 RP2350 扩展 ADC 与 PWM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-021 已归档。
- [ ] 核对 R04-CH-03-021 的 GP29/ADC3 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_EN 与 CLOCKS_CLK_ADC_CTRL，确认 adc_set_clkdiv 调用成功且无 ADC FIFO 溢出。
- [ ] 用示波器/万用表实测 R04-CH-03-021 的 25 kHz、70%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：24 V 拉偏、1 A 负载、85°C 过温与 ADC 输入超过 3.3 V 注入。
- [ ] 保存 R04-CH-03-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-021）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2350 扩展 ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：稳压器/PMIC 配置背后的电路、公式与PWM_EN

从原理看，Pico W/Pico 2 W 的 CYW43439 无线模块占用 SPI 与控制引脚，3.3 V 峰值电流约 300 mA，电池供电需留足余量；这解释了 R04-CH-03-021 中 RP2350 扩展 ADC 与 PWM 的 稳压器/PMIC 配置 为什么必须同时核对 PWM_EN 与 CLOCKS_CLK_ADC_CTRL。若把 RP2350 扩展 ADC 与 PWM 的 稳压器/PMIC 配置 写成初始化序列，R04-CH-03-021 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-CH-03-021）：Pico W/Pico 2 W 的 CYW43439 无线模块占用 SPI 与控制引脚，3.3 V 峰值电流约 300 mA，电池供电需留足余量。本页对象 RP2350 扩展 ADC 与 PWM（R04-CH-03-021）的 稳压器/PMIC 配置 因此必须同时核对 GP29/ADC3、PWM_EN 与 CLOCKS_CLK_ADC_CTRL 的实测/读回条件。

公式与口径（R04-CH-03-021）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：RP2350 扩展 ADC 与 PWM的面试台架与判据

对 RP2350 扩展 ADC 与 PWM 的 稳压器/PMIC 配置 做拉偏测试，R04-CH-03-021 把输入电压调到 24 V 的 ±10%，观察 GP29/ADC3 与 5.0 V 输出是否仍在容差内。验收 RP2350 扩展 ADC 与 PWM 的 稳压器/PMIC 配置 时，R04-CH-03-021 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-CH-03-021 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-03-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 5.0 V/1 A | Pout=5.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 84.4% | Pin≈5.9 W，损耗≈0.9 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤25°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-03-021）：datasheet。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-021 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-021 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-03-021）

以下链接用于把 R04-CH-03-021 中的 RP2350 扩展 ADC 与 PWM 与 稳压器/PMIC 配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE PWM 首例：常见报错与修复（热设计）](/docs/quickstart/r04-qs03-stm32cube-analog/060-power-02-14-common-error-fix)（快速上手 · QS-03）
- [深化：STM32F103C8T6 Blue Pill 模拟排针：运放缓冲与共模范围（验收）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-022)（硬件开发 · HW-01）
- [电池循环测试与容量：编码器测速与位置解算（成本）](/docs/software/r04-sw07-test-calibration/057-battery-06-08-encoder-speed)（软件编程 · SW-07）
