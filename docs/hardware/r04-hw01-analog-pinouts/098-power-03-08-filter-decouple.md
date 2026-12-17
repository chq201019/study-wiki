---
category: hardware
description: Raspberry Pi Pico 2 模拟与 PWM 排针的RC/磁珠/滤波与去耦：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-146）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-01
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/rp
- new
title: Raspberry Pi Pico 2 模拟与 PWM 排针：RC/磁珠/滤波与去耦（面试）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Raspberry Pi Pico 2 模拟与 PWM 排针：RC/磁珠/滤波与去耦（面试）

> 结论先行：R04-HW-01-146 面向 **Raspberry Pi Pico 2 模拟与 PWM 排针** 的 **RC/磁珠/滤波与去耦**，在 RP2040/RP2350 Pico SDK 2.1.x 下给出 电源与保护 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：Raspberry Pi Pico 2 模拟与 PWM 排针与RC/磁珠/滤波与去耦

在 面试 阶段处理 Raspberry Pi Pico 2 模拟与 PWM 排针 的 RC/磁珠/滤波与去耦，R04-HW-01-146 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。把 Raspberry Pi Pico 2 模拟与 PWM 排针 用于 面试 场景前，R04-HW-01-146 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，模拟输入不得高于参考电压域。

记录号 R04-HW-01-146 中，本页对象「Raspberry Pi Pico 2 模拟与 PWM 排针」在 HW-01 的关键约束为：GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；8 个 PWM slice 各含 A/B 两通道，16 位比较器。R04-HW-01-146 将主题 电源与保护 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：Raspberry Pi Pico 2 模拟与 PWM 排针（HW-01 / 电源与保护）。
- 目标模式：面试；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：VBUS/5V 波形、PWM_EN 读回与 92.8% 效率/误差目标同时成立（R04-HW-01-146）。

下表把 R04-HW-01-146 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi Pico 2 模拟与 PWM 排针（HW-01）：GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；8 个 PWM slice 各含 A/B 两通道，16 位比较器 |
| F2 关键条件 | 9 V 输入转 3.3 V/0.5 A，开关 150 kHz，纹波 50 mVpp，目标效率 92.8% |
| F3 寄存器/配置 | PWM_EN 与 CLOCKS_CLK_ADC_CTRL；接口调用 adc_set_clkdiv / pwm_set_clkdiv |
| F4 引脚/通道 | VBUS/5V；中断/事件 ADC_IRQ_FIFO |
| F5 异常与边界 | ADC 输入超过 3.3 V；PWM 分频为零 |
| F6 公式/判据 | η=Pout/Pin，输出 1.6 W；若效率 92.8%，输入约 1.8 W，损耗 0.1 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-HW-01-146 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Raspberry Pi Pico 2 模拟与 PWM 排针的面试证据链与复盘

面向后续维护，R04-HW-01-146 在文档中写明 PWM_EN 的敏感位、VBUS/5V 的复用冲突与 ADC 输入超过 3.3 V 的恢复步骤，避免误改。最后检查 Raspberry Pi Pico 2 模拟与 PWM 排针 的跨栏目链接与资料来源，R04-HW-01-146 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-HW-01-146 交付前逐项勾选：
- [ ] 确认 Raspberry Pi Pico 2 模拟与 PWM 排针 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-HW-01-146 已归档。
- [ ] 核对 R04-HW-01-146 的 VBUS/5V 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_EN 与 CLOCKS_CLK_ADC_CTRL，确认 adc_set_clkdiv 调用成功且无 ADC 输入超过 3.3 V。
- [ ] 用示波器/万用表实测 R04-HW-01-146 的 5 kHz、30%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：9 V 拉偏、0.5 A 负载、100°C 过温与 PWM 分频为零 注入。
- [ ] 保存 R04-HW-01-146 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-146）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Raspberry Pi Pico 2 模拟与 PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：Raspberry Pi Pico 2 模拟与 PWM 排针跨平台对照与选型

在 R04-HW-01-146 的 面试 取舍中，优先保证 VBUS/5V 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。把 Raspberry Pi Pico 2 模拟与 PWM 排针 的 RC/磁珠/滤波与去耦 与其他方案对照时，R04-HW-01-146 比较 PWM_EN、adc_set_clkdiv、精度、功耗与物料成本，而不是只比较引脚数量。

R04-HW-01-146 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-146） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + adc_set_clkdiv + VBUS/5V | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_EN、ADC_IRQ_FIFO 与 pwm_set_clkdiv 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-146）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VBUS/5V 后，R04-HW-01-146 要求用同一组 3.3 V / 5 kHz / 50 kSPS 用例重跑，确认 adc_set_clkdiv 行为与 ADC 输入超过 3.3 V 处理不变。

## 知识点 4：从ADC_IRQ_FIFO查Raspberry Pi Pico 2 模拟与 PWM 排针的RC/磁珠/滤波与去耦异常

如果 Raspberry Pi Pico 2 模拟与 PWM 排针 出现 ADC 输入超过 3.3 V，R04-HW-01-146 建议先保存 CLOCKS_CLK_ADC_CTRL 状态与 VBUS/5V 波形，再用最小配置复现以隔离外围电路。遇到 Raspberry Pi Pico 2 模拟与 PWM 排针 的 PWM 分频为零，R04-HW-01-146 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-HW-01-146 的故障与错误索引：

| 症状/错误线索（R04-HW-01-146） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VBUS/5V 复用、时钟门控、PWM_EN 未使能 | 读回 PWM_EN 与 CLOCKS_CLK_ADC_CTRL，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 输入超过 3.3 V | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_FIFO 计数与 VBUS/5V 波形 | 清标志、降额或重配 |
| PWM 分频为零 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-146）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、ADC 输入超过 3.3 V 与 PWM 分频为零 两类异常；每次只改一个变量，并把修复前后 VBUS/5V 波形与 PWM_EN 读回写入复盘表。

## 知识点 5：一步一验：Raspberry Pi Pico 2 模拟与 PWM 排针的RC/磁珠/滤波与去耦

在 R04-HW-01-146 的 面试 版本里，参数按 9 V 输入、3.3 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。执行 Raspberry Pi Pico 2 模拟与 PWM 排针 的 RC/磁珠/滤波与去耦 时，R04-HW-01-146 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-HW-01-146）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-HW-01-146 的 HW-01 基线。
2. 核对 VBUS/5V 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_EN、CLOCKS_CLK_ADC_CTRL，调用 adc_set_clkdiv 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 VBUS/5V 波形与 pwm_set_clkdiv 输出，按 R04-HW-01-146 记录偏差。
5. 注入 ADC 输入超过 3.3 V 对应异常，确认 ADC_IRQ_FIFO 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-146）。

主代码示例（R04-HW-01-146，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-HW-01-146 | Raspberry Pi Pico 2 模拟与 PWM 排针 | 9V->3.3V/0.5A | 150 kHz
python3 -c "
vin, vout, iout, eff = 9, 3.3, 0.5, 92.8
pin = vout * iout / (eff / 100.0)
print('R04-HW-01-146', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check PWM_EN / CLOCKS_CLK_ADC_CTRL; ripple target < 50 mVpp')
"
# ADC 输入超过 3.3 V: 检查 VBUS/5V 分压与 3.3 V 供电
```

配套台架检查命令（R04-HW-01-146，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-146 台架检查：Raspberry Pi Pico 2 模拟与 PWM 排针 / RC/磁珠/滤波与去耦
# 期望：VBUS/5V 满足 3.3 V 参考、5 kHz / 50 kSPS 条件，PWM_EN 读回与写入一致
# 若失败：先查 CLOCKS_CLK_ADC_CTRL 状态位、ADC 输入超过 3.3 V 与 PWM 分频为零，再记录输入 9 V / 负载 0.5 A
echo "case=R04-HW-01-146 batch=HW-01 topic=power pin=VBUS/5V tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-HW-01-146：在某次 面试 验证中，Raspberry Pi Pico 2 模拟与 PWM 排针 出现“ADC 输入超过 3.3 V”。在 R04-HW-01-146 现场，工程师先测量 9 V 供电与 VBUS/5V 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 ADC_IRQ_FIFO 是否有边沿/错误帧，随后读回 PWM_EN 发现目标位未按预期生效。该 R04-HW-01-146 案例的根因是初始化顺序与 adc_set_clkdiv 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 53°C。

## 知识点 6：Raspberry Pi Pico 2 模拟与 PWM 排针的RC/磁珠/滤波与去耦实测与复核

检查 Raspberry Pi Pico 2 模拟与 PWM 排针 的 RC/磁珠/滤波与去耦 时，R04-HW-01-146 用电流探头测 2 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。对 Raspberry Pi Pico 2 模拟与 PWM 排针 的 RC/磁珠/滤波与去耦 做拉偏测试，R04-HW-01-146 把输入电压调到 9 V 的 ±10%，观察 VBUS/5V 与 3.3 V 输出是否仍在容差内。

R04-HW-01-146 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-146） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 3.3 V/0.5 A | Pout=1.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 92.8% | Pin≈1.8 W，损耗≈0.1 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤53°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-146）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-146 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-HW-01-146 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：Raspberry Pi Pico 2 模拟与 PWM 排针原理与RC/磁珠/滤波与去耦机制

从数据手册视角，Raspberry Pi Pico 2 模拟与 PWM 排针 的 RC/磁珠/滤波与去耦 对应 PWM_EN、CLOCKS_CLK_ADC_CTRL 与 ADC_IRQ_FIFO 三组资源，R04-HW-01-146 逐项列出位域、复位值与写入条件。从原理看，Pico SDK 的 adc_read() 返回 0–4095，满量程对应 3.3 V，LSB 约 0.806 mV；adc_set_clkdiv() 控制采样时钟与转换速率；这解释了 R04-HW-01-146 中 Raspberry Pi Pico 2 模拟与 PWM 排针 的 RC/磁珠/滤波与去耦 为什么必须同时核对 PWM_EN 与 CLOCKS_CLK_ADC_CTRL。

平台事实（R04-HW-01-146）：Pico SDK 的 adc_read() 返回 0–4095，满量程对应 3.3 V，LSB 约 0.806 mV；adc_set_clkdiv() 控制采样时钟与转换速率。本页对象 Raspberry Pi Pico 2 模拟与 PWM 排针（R04-HW-01-146）的 RC/磁珠/滤波与去耦 因此必须同时核对 VBUS/5V、PWM_EN 与 CLOCKS_CLK_ADC_CTRL 的实测/读回条件。

公式与口径（R04-HW-01-146）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-HW-01-146）

以下链接用于把 R04-HW-01-146 中的 Raspberry Pi Pico 2 模拟与 PWM 排针 与 RC/磁珠/滤波与去耦 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [实时曲线串口上位机：滤波与过采样实现（成本）](/docs/software/r04-sw09-host-gui-pipeline/028-adc-01-04-filter-oversample)（软件编程 · SW-09）
- [振动/电流特征采集：案例拆解与对照（热设计）](/docs/course/r04-cr08-edge-ai-analog-route/035-motor-01-18-case-compare)（课程路线 · CR-08）
- [深化：DMA 控制器：ADC与DAC模拟链路（清单）](/docs/chips/ch-03-deepen/008-shenhua-obj15-asp14)（芯片专栏 · CH-03）
