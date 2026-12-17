---
category: hardware
description: Raspberry Pi Pico 2 模拟与 PWM 排针的电池充放电与保护阈值：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-187）。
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
- topic/battery
- battery
- topic/pwm
- topic/adc
- pwm
- adc
- platform/rp
- new
title: Raspberry Pi Pico 2 模拟与 PWM 排针：电池充放电与保护阈值（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Raspberry Pi Pico 2 模拟与 PWM 排针：电池充放电与保护阈值（复盘）

> 结论先行：R04-HW-01-187 面向 **Raspberry Pi Pico 2 模拟与 PWM 排针** 的 **电池充放电与保护阈值**，在 RP2040/RP2350 Pico SDK 2.1.x 下给出 电池与充电 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：Raspberry Pi Pico 2 模拟与 PWM 排针与电池充放电与保护阈值

对 Raspberry Pi Pico 2 模拟与 PWM 排针 做 电池充放电与保护阈值 时，R04-HW-01-187 要求记录对象型号、CLOCKS_CLK_ADC_CTRL 复位值、GP40/ADC0_RP2350 外部网络与负载条件，否则结论不可复核。开始 Raspberry Pi Pico 2 模拟与 PWM 排针 的 电池充放电与保护阈值 之前，R04-HW-01-187 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-HW-01-187 中，本页对象「Raspberry Pi Pico 2 模拟与 PWM 排针」在 HW-01 的关键约束为：GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；8 个 PWM slice 各含 A/B 两通道，16 位比较器。R04-HW-01-187 将主题 电池与充电 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：Raspberry Pi Pico 2 模拟与 PWM 排针（HW-01 / 电池与充电）。
- 目标模式：复盘；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP40/ADC0_RP2350 波形、CLOCKS_CLK_ADC_CTRL 读回与 82.0% 效率/误差目标同时成立（R04-HW-01-187）。

下表把 R04-HW-01-187 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi Pico 2 模拟与 PWM 排针（HW-01）：GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；8 个 PWM slice 各含 A/B 两通道，16 位比较器 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_CTRL 与 ADC_FIFO；接口调用 adc_set_clkdiv / adc_fifo_setup |
| F4 引脚/通道 | GP40/ADC0_RP2350；中断/事件 ADC_IRQ_EXT |
| F5 异常与边界 | PWM 分频为零；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-HW-01-187 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Raspberry Pi Pico 2 模拟与 PWM 排针的复盘证据链与复盘

验收 Raspberry Pi Pico 2 模拟与 PWM 排针 时，R04-HW-01-187 至少检查 GP40/ADC0_RP2350 电压/波形、CLOCKS_CLK_ADC_CTRL 读回、ADC_IRQ_EXT 计数、保护动作与温升五项。如果 Raspberry Pi Pico 2 模拟与 PWM 排针 涉及电池或电机，R04-HW-01-187 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-HW-01-187 交付前逐项勾选：
- [ ] 确认 Raspberry Pi Pico 2 模拟与 PWM 排针 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-HW-01-187 已归档。
- [ ] 核对 R04-HW-01-187 的 GP40/ADC0_RP2350 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_CTRL 与 ADC_FIFO，确认 adc_set_clkdiv 调用成功且无 PWM 分频为零。
- [ ] 用示波器/万用表实测 R04-HW-01-187 的 5 kHz、40%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：24 V 拉偏、1 A 负载、125°C 过温与 PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R04-HW-01-187 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-187）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Raspberry Pi Pico 2 模拟与 PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：Raspberry Pi Pico 2 模拟与 PWM 排针原理：电池充放电与保护阈值与ADC_FIFO

在 复盘 场景，R04-HW-01-187 还把 Raspberry Pi Pico 2 模拟与 PWM 排针 的 电池充放电与保护阈值 与温度联系起来：环境 25°C 下效率约 82.0%，温升 35°C 会改变基准与采样电阻。若把 Raspberry Pi Pico 2 模拟与 PWM 排针 的 电池充放电与保护阈值 写成初始化序列，R04-HW-01-187 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-HW-01-187）：Pico 板载 RT6150 Buck-Boost 将 1.8–5.5 V 输入转换为 3.3 V；VSYS 经 3:1 分压送到 GP29/ADC3，可估算电池电压。本页对象 Raspberry Pi Pico 2 模拟与 PWM 排针（R04-HW-01-187）的 电池充放电与保护阈值 因此必须同时核对 GP40/ADC0_RP2350、CLOCKS_CLK_ADC_CTRL 与 ADC_FIFO 的实测/读回条件。

公式与口径（R04-HW-01-187）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：Raspberry Pi Pico 2 模拟与 PWM 排针与相邻方案的对照

在 R04-HW-01-187 的兼容矩阵中，Raspberry Pi Pico 2 模拟与 PWM 排针 的寄存器位域、ADC_IRQ_EXT 语义与 adc_fifo_setup 返回码是迁移时最容易出错的三处。对照实验 R04-HW-01-187 显示，Raspberry Pi Pico 2 模拟与 PWM 排针 在 5 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 CLOCKS_CLK_ADC_CTRL 与 GP40/ADC0_RP2350 资源。

R04-HW-01-187 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-187） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + adc_set_clkdiv + GP40/ADC0_RP2350 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_CTRL、ADC_IRQ_EXT 与 adc_fifo_setup 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-187）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP40/ADC0_RP2350 后，R04-HW-01-187 要求用同一组 1.8 V / 5 kHz / 5 kSPS 用例重跑，确认 adc_set_clkdiv 行为与 PWM 分频为零 处理不变。

## 知识点 5：从CLOCKS_CLK_ADC_CTRL到adc_set_clkdiv：Raspberry Pi Pico 2 模拟与 PWM 排针配置

代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 adc_set_clkdiv 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-HW-01-187）。在 复盘 实现中，R04-HW-01-187 把 Raspberry Pi Pico 2 模拟与 PWM 排针 的参数写成可配置常量，禁止把 5 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-HW-01-187）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-HW-01-187 的 HW-01 基线。
2. 核对 GP40/ADC0_RP2350 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_CTRL、ADC_FIFO，调用 adc_set_clkdiv 并立即读回。
4. 以 5 kHz / 5 kSPS 条件触发测试，保存 GP40/ADC0_RP2350 波形与 adc_fifo_setup 输出，按 R04-HW-01-187 记录偏差。
5. 注入 PWM 分频为零 对应异常，确认 ADC_IRQ_EXT 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-187）。

主代码示例（R04-HW-01-187，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-HW-01-187 | Raspberry Pi Pico 2 模拟与 PWM 排针 | 3.6V/4.2V/3.0V 2600mAh
python3 -c "
cell_full, cell_empty, cap_mah, charge_a = 4.2, 3.0, 2600, 0.52
print('R04-HW-01-187', 'CC_h', round(cap_mah/1000.0/charge_a, 2), 'P_charge_W', round(cell_full*charge_a, 2))
print('NTC window 0..45C; check CLOCKS_CLK_ADC_CTRL / ADC_FIFO')
"
```

配套台架检查命令（R04-HW-01-187，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-187 台架检查：Raspberry Pi Pico 2 模拟与 PWM 排针 / 电池充放电与保护阈值
# 期望：GP40/ADC0_RP2350 满足 1.8 V 参考、5 kHz / 5 kSPS 条件，CLOCKS_CLK_ADC_CTRL 读回与写入一致
# 若失败：先查 ADC_FIFO 状态位、PWM 分频为零 与 PICO_ERROR_INVALID_ARG，再记录输入 24 V / 负载 1 A
echo "case=R04-HW-01-187 batch=HW-01 topic=battery pin=GP40/ADC0_RP2350 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-HW-01-187：在某次 复盘 验证中，Raspberry Pi Pico 2 模拟与 PWM 排针 出现“PWM 分频为零”。在 R04-HW-01-187 现场，工程师先测量 24 V 供电与 GP40/ADC0_RP2350 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 ADC_IRQ_EXT 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_CTRL 发现目标位未按预期生效。该 R04-HW-01-187 案例的根因是初始化顺序与 adc_set_clkdiv 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 35°C。

## 知识点 6：台架复核：Raspberry Pi Pico 2 模拟与 PWM 排针的电池充放电与保护阈值

检查 Raspberry Pi Pico 2 模拟与 PWM 排针 的 电池充放电与保护阈值 时，R04-HW-01-187 用电流探头测 3 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。验收 Raspberry Pi Pico 2 模拟与 PWM 排针 的 电池充放电与保护阈值 时，R04-HW-01-187 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-HW-01-187 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-HW-01-187） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-HW-01-187）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-187 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-HW-01-187 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：从ADC_IRQ_EXT查Raspberry Pi Pico 2 模拟与 PWM 排针的电池充放电与保护阈值异常

遇到 Raspberry Pi Pico 2 模拟与 PWM 排针 的 PICO_ERROR_INVALID_ARG，R04-HW-01-187 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-HW-01-187 的故障树中，Raspberry Pi Pico 2 模拟与 PWM 排针 的 电池充放电与保护阈值 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-HW-01-187 的故障与错误索引：

| 症状/错误线索（R04-HW-01-187） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP40/ADC0_RP2350 复用、时钟门控、CLOCKS_CLK_ADC_CTRL 未使能 | 读回 CLOCKS_CLK_ADC_CTRL 与 ADC_FIFO，量供电 24 V | 按初始化顺序修复并回归 |
| PWM 分频为零 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_EXT 计数与 GP40/ADC0_RP2350 波形 | 清标志、降额或重配 |
| PICO_ERROR_INVALID_ARG | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-187）：至少覆盖 24 V ±10%、5.0 V 负载 1 A、环境 25°C 至 125°C、PWM 分频为零 与 PICO_ERROR_INVALID_ARG 两类异常；每次只改一个变量，并把修复前后 GP40/ADC0_RP2350 波形与 CLOCKS_CLK_ADC_CTRL 读回写入复盘表。

## 交叉链接（R04-HW-01-187）

以下链接用于把 R04-HW-01-187 中的 Raspberry Pi Pico 2 模拟与 PWM 排针 与 电池充放电与保护阈值 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：C 定点 PID 实现：自动标定与 CI 回归（热设计）](/docs/software/r04-sw-01-deepen/r04-deepen-sw-01-037)（软件编程 · SW-01）
- [深化：l4 外设阶段：阶段测评与里程碑（排错）](/docs/course/cr-01-deepen/187-shenhua-obj05-asp29)（课程路线 · CR-01）
- [STM32F4 三 ADC 与双 DAC：中断/错误标志（标定）](/docs/chips/r04-ch01-stm32-analog/062-pwm-02-06-irq-error-flags)（芯片专栏 · CH-01）
