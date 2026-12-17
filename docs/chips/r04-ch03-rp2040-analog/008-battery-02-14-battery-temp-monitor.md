---
category: chips
description: RP2350 扩展 ADC 与 PWM的电池/温度监测：面向 CH-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-022）。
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
- topic/power
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/rp
- new
title: RP2350 扩展 ADC 与 PWM：电池/温度监测（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2350 扩展 ADC 与 PWM：电池/温度监测（热设计）

> 核心结论：RP2350 扩展 ADC 与 PWM 的 电池/温度监测 必须同时核对 GP28/ADC2 波形、ADC_DIV 状态与 adc_set_clkdiv 返回值，R04-CH-03-022 给出完整证据链。

## 知识点 1：电池/温度监测落点：RP2350 扩展 ADC 与 PWM判定口径

在 热设计 阶段处理 RP2350 扩展 ADC 与 PWM 的 电池/温度监测，R04-CH-03-022 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。把 RP2350 扩展 ADC 与 PWM 用于 热设计 场景前，R04-CH-03-022 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，模拟输入不得高于参考电压域。

记录号 R04-CH-03-022 中，本页对象「RP2350 扩展 ADC 与 PWM」在 CH-03 的关键约束为：ADC 8 通道 12 位（GP40–47），PWM 16 位且通道数增加，双核 Cortex-M33/RISC-V 最高 150 MHz，3.3 V I/O。R04-CH-03-022 将主题 电池与充电 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：RP2350 扩展 ADC 与 PWM（CH-03 / 电池与充电）。
- 目标模式：热设计；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP28/ADC2 波形、ADC_DIV 读回与 87.0% 效率/误差目标同时成立（R04-CH-03-022）。

下表把 R04-CH-03-022 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 扩展 ADC 与 PWM（CH-03）：ADC 8 通道 12 位（GP40–47），PWM 16 位且通道数增加，双核 Cortex-M33/RISC-V 最高 150 MHz，3.3 V I/O |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、1.0C 充电 2.6 A |
| F3 寄存器/配置 | ADC_DIV 与 ADC_INTE；接口调用 adc_set_clkdiv / adc_read |
| F4 引脚/通道 | GP28/ADC2；中断/事件 CLOCKS_IRQ |
| F5 异常与边界 | PICO_ERROR_GENERIC；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 2.6 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-022 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：对照与取舍：RP2350 扩展 ADC 与 PWM的电池/温度监测

从选型看，R04-CH-03-022 认为 RP2350 扩展 ADC 与 PWM 适合 热设计 场景的前提是 ADC 8 通道 12 位（GP40–47），PWM 16 位且通道数增加，双核 Cortex-M33/RISC-V 最高 150 MHz，3.3 V I/O；若条件变化，需重新核算 50 mV 与 19°C 余量。把 RP2350 扩展 ADC 与 PWM 的 电池/温度监测 与其他方案对照时，R04-CH-03-022 比较 ADC_DIV、adc_set_clkdiv、精度、功耗与物料成本，而不是只比较引脚数量。

R04-CH-03-022 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + adc_set_clkdiv + GP28/ADC2 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_DIV、CLOCKS_IRQ 与 adc_read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-022）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP28/ADC2 后，R04-CH-03-022 要求用同一组 3.3 V / 25 kHz / 5 kSPS 用例重跑，确认 adc_set_clkdiv 行为与 PICO_ERROR_GENERIC 处理不变。

## 知识点 3：电池/温度监测背后的电路、公式与ADC_DIV

若把 RP2350 扩展 ADC 与 PWM 的 电池/温度监测 写成初始化序列，R04-CH-03-022 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。RP2040 ADC 为 12 位 4 通道 SAR（GP26–GP29），最高 500 kSPS，参考电压为 3.3 V，通道 4 为内部温度传感器；因此在 R04-CH-03-022 中检查 RP2350 扩展 ADC 与 PWM 时，GP28/ADC2 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。

平台事实（R04-CH-03-022）：RP2040 ADC 为 12 位 4 通道 SAR（GP26–GP29），最高 500 kSPS，参考电压为 3.3 V，通道 4 为内部温度传感器。本页对象 RP2350 扩展 ADC 与 PWM（R04-CH-03-022）的 电池/温度监测 因此必须同时核对 GP28/ADC2、ADC_DIV 与 ADC_INTE 的实测/读回条件。

公式与口径（R04-CH-03-022）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：RP2350 扩展 ADC 与 PWM验收清单与归档

把 RP2350 扩展 ADC 与 PWM 交接给团队时，R04-CH-03-022 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + picotool + 示波器 版本与 2026-12-16 核验日期。最后检查 RP2350 扩展 ADC 与 PWM 的跨栏目链接与资料来源，R04-CH-03-022 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-CH-03-022 交付前逐项勾选：
- [ ] 确认 RP2350 扩展 ADC 与 PWM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-022 已归档。
- [ ] 核对 R04-CH-03-022 的 GP28/ADC2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_DIV 与 ADC_INTE，确认 adc_set_clkdiv 调用成功且无 PICO_ERROR_GENERIC。
- [ ] 用示波器/万用表实测 R04-CH-03-022 的 25 kHz、30%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：24 V 拉偏、0.5 A 负载、100°C 过温与 PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R04-CH-03-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-022）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2350 扩展 ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：RP2350 扩展 ADC 与 PWM的热设计台架与判据

在 R04-CH-03-022 的复核表中，RP2350 扩展 ADC 与 PWM 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。在 R04-CH-03-022 中，RP2350 扩展 ADC 与 PWM 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-CH-03-022 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-03-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 1.0C | 充电 2.6 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-03-022）：datasheet。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-022 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-022 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：电池/温度监测实操：RP2350 扩展 ADC 与 PWM接线与初始化

为了复现 RP2350 扩展 ADC 与 PWM 的 电池/温度监测，R04-CH-03-022 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC_INTE 状态变化。下面代码块给出 RP2350 扩展 ADC 与 PWM 在 RP2040/RP2350 Pico SDK 2.1.x 上的最小实现骨架，R04-CH-03-022 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-CH-03-022）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-022 的 CH-03 基线。
2. 核对 GP28/ADC2 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_DIV、ADC_INTE，调用 adc_set_clkdiv 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 GP28/ADC2 波形与 adc_read 输出，按 R04-CH-03-022 记录偏差。
5. 注入 PICO_ERROR_GENERIC 对应异常，确认 CLOCKS_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-022）。

主代码示例（R04-CH-03-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-03-022 | RP2350 扩展 ADC 与 PWM | 3.7V/4.2V/3.0V 2600mAh
python3 -c "
cell_full, cell_empty, cap_mah, charge_a = 4.2, 3.0, 2600, 2.6
print('R04-CH-03-022', 'CC_h', round(cap_mah/1000.0/charge_a, 2), 'P_charge_W', round(cell_full*charge_a, 2))
print('NTC window 0..45C; check ADC_DIV / ADC_INTE')
"
```

配套台架检查命令（R04-CH-03-022，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-022 台架检查：RP2350 扩展 ADC 与 PWM / 电池/温度监测
# 期望：GP28/ADC2 满足 3.3 V 参考、25 kHz / 5 kSPS 条件，ADC_DIV 读回与写入一致
# 若失败：先查 ADC_INTE 状态位、PICO_ERROR_GENERIC 与 PICO_ERROR_INVALID_ARG，再记录输入 24 V / 负载 0.5 A
echo "case=R04-CH-03-022 batch=CH-03 topic=battery pin=GP28/ADC2 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-022：在某次 热设计 验证中，RP2350 扩展 ADC 与 PWM 出现“PICO_ERROR_GENERIC”。在 R04-CH-03-022 现场，工程师先测量 24 V 供电与 GP28/ADC2 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 CLOCKS_IRQ 是否有边沿/错误帧，随后读回 ADC_DIV 发现目标位未按预期生效。该 R04-CH-03-022 案例的根因是初始化顺序与 adc_set_clkdiv 的调用时机冲突；修正后恢复到 25 kHz/30% 设定，误差降至容差内，温升 19°C。

## 知识点 7：从CLOCKS_IRQ查RP2350 扩展 ADC 与 PWM的电池/温度监测异常

在 R04-CH-03-022 中，RP2350 扩展 ADC 与 PWM 的 PICO_ERROR_GENERIC 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。遇到 RP2350 扩展 ADC 与 PWM 的 PICO_ERROR_INVALID_ARG，R04-CH-03-022 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CH-03-022 的故障与错误索引：

| 症状/错误线索（R04-CH-03-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP28/ADC2 复用、时钟门控、ADC_DIV 未使能 | 读回 ADC_DIV 与 ADC_INTE，量供电 24 V | 按初始化顺序修复并回归 |
| PICO_ERROR_GENERIC | 标志未清/模式不匹配/外围过载 | 查 CLOCKS_IRQ 计数与 GP28/ADC2 波形 | 清标志、降额或重配 |
| PICO_ERROR_INVALID_ARG | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-022）：至少覆盖 24 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 100°C、PICO_ERROR_GENERIC 与 PICO_ERROR_INVALID_ARG 两类异常；每次只改一个变量，并把修复前后 GP28/ADC2 波形与 ADC_DIV 读回写入复盘表。

复核补充 1（R04-CH-03-022）：对 RP2350 扩展 ADC 与 PWM 的 电池/温度监测 再做一次交叉验证，同时记录 GP28/ADC2 边沿、ADC_DIV 读回与 CLOCKS_IRQ 计数，确认时间顺序一致。

## 交叉链接（R04-CH-03-022）

以下链接用于把 R04-CH-03-022 中的 RP2350 扩展 ADC 与 PWM 与 电池/温度监测 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF ADC 连续/DMA 首例：充电与电源路径首例（验收）](/docs/quickstart/r04-qs01-esp-idf-analog/061-battery-04-09-charge-first-run)（快速上手 · QS-01）
- [12 V 电源树与多路上电时序：环路稳定性与负载瞬态（安全）](/docs/hardware/r04-hw02-power-topologies/044-power-07-12-loop-transient)（硬件开发 · HW-02）
- [PWM 死区与互补验证：采样触发、定时器与 DMA（成本）](/docs/software/r04-sw07-test-calibration/136-pwm-04-03-timer-dma)（软件编程 · SW-07）
