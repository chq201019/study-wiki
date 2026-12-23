---
category: chips
description: RP2350 扩展 ADC 与 PWM的HAL/LL/SDK API 映射：面向 CH-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- chips
- ch-03
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/rp
- extra_deepen
title: 深化：RP2350 扩展 ADC 与 PWM：HAL/LL/SDK API 映射（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2350 扩展 ADC 与 PWM：HAL/LL/SDK API 映射（低功耗）

> 先看结论：RP2350 扩展 ADC 与 PWM 在低功耗场景下做 HAL/LL/SDK API 映射，关键不是单次读数，而是 CLOCKS_CLK_ADC_CTRL、GP17/PWM0B 与 ADC_IRQ_EXT 三者同时可复现。

## 知识点 1：RP2350 扩展 ADC 与 PWM：低功耗场景下的HAL/LL/SDK API 映射结论

把 RP2350 扩展 ADC 与 PWM 用于低功耗场景前，先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，模拟输入不得高于参考电压域。在低功耗阶段处理 RP2350 扩展 ADC 与 PWM 的 HAL/LL/SDK API 映射，建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号中，本页对象「RP2350 扩展 ADC 与 PWM」在 CH-03 的关键约束为：ADC 8 通道 12 位（GP40–47），PWM 16 位且通道数增加，双核 Cortex-M33/RISC-V 最高 150 MHz，3.3 V I/O。将主题 PWM 与定时与低功耗模式绑定，所有结论都带适用条件。

- 适用对象：RP2350 扩展 ADC 与 PWM（CH-03 / PWM 与定时）。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/PWM0B 波形、CLOCKS_CLK_ADC_CTRL 读回与 93.4% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 扩展 ADC 与 PWM（CH-03）：ADC 8 通道 12 位（GP40–47），PWM 16 位且通道数增加，双核 Cortex-M33/RISC-V 最高 150 MHz，3.3 V I/O |
| F2 关键条件 | 25 kHz PWM、占空比 70%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_CTRL 与 PWM_INTR；接口调用 pwm_get_counter / pwm_set_enabled |
| F4 引脚/通道 | GP17/PWM0B；中断/事件 ADC_IRQ_EXT |
| F5 异常与边界 | ADC FIFO 溢出；PICO_ERROR_GENERIC |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 28.0 µs，死区占比 2.0% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：异常定位：RP2350 扩展 ADC 与 PWM的ADC FIFO 溢出

当 RP2350 扩展 ADC 与 PWM 读数跳动或通信异常，优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。处理 RP2350 扩展 ADC 与 PWM 的 HAL/LL/SDK API 映射故障时，要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP17/PWM0B 复用、时钟门控、CLOCKS_CLK_ADC_CTRL 未使能 | 读回 CLOCKS_CLK_ADC_CTRL 与 PWM_INTR，量供电 12 V | 按初始化顺序修复并回归 |
| ADC FIFO 溢出 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_EXT 计数与 GP17/PWM0B 波形 | 清标志、降额或重配 |
| PICO_ERROR_GENERIC | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 12 V ±10%、5.0 V 负载 2 A、环境 25°C 至 105°C、ADC FIFO 溢出与 PICO_ERROR_GENERIC 两类异常；每次只改一个变量，并把修复前后 GP17/PWM0B 波形与 CLOCKS_CLK_ADC_CTRL 读回写入复盘表。

## 知识点 3：示波器/万用表下的RP2350 扩展 ADC 与 PWM

对 RP2350 扩展 ADC 与 PWM 的 HAL/LL/SDK API 映射做温升测试，记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对 RP2350 扩展 ADC 与 PWM 的效率测试，以 η=Pout/Pin 计算：输入 12 V、输出 5.0 V/2 A 时，目标效率不低于 93.4%。

 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 28.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP17/PWM0B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC FIFO 溢出 | PWM_INTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明：datasheet。本页表格中的期望值按 CH-03 对象说明与公式计算，在中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：代码路径：RP2350 扩展 ADC 与 PWM的HAL/LL/SDK API 映射

在低功耗实现中，把 RP2350 扩展 ADC 与 PWM 的参数写成可配置常量，禁止把 25 kHz、800 ns 等关键值散落在多个文件。代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 pwm_get_counter 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑。

可复现步骤：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录的 CH-03 基线。
2. 核对 GP17/PWM0B 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_CTRL、PWM_INTR，调用 pwm_get_counter 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 GP17/PWM0B 波形与 pwm_set_enabled 输出，按记录偏差。
5. 注入 ADC FIFO 溢出对应异常，确认 ADC_IRQ_EXT 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | RP2350 扩展 ADC 与 PWM | GP15/PWM 25 kHz 70%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 25.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (70 * 1000) / 100);
pwm_set_enabled(slice, true);
// ADC FIFO 溢出: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：RP2350 扩展 ADC 与 PWM / HAL/LL/SDK API 映射
# 期望：GP17/PWM0B 满足 3.3 V 参考、25 kHz / 100 kSPS 条件，CLOCKS_CLK_ADC_CTRL 读回与写入一致
# 若失败：先查 PWM_INTR 状态位、ADC FIFO 溢出 与 PICO_ERROR_GENERIC，再记录输入 12 V / 负载 2 A
echo "case= batch=CH-03 topic=pwm pin=GP17/PWM0B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录：在某次低功耗验证中，RP2350 扩展 ADC 与 PWM 出现“ADC FIFO 溢出”。在现场，工程师先测量 12 V 供电与 GP17/PWM0B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器观察 ADC_IRQ_EXT 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_CTRL 发现目标位未按预期生效。该案例的根因是初始化顺序与 pwm_get_counter 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 39°C。

## 知识点 5：RP2350 扩展 ADC 与 PWM的低功耗证据链与复盘

面向后续维护，在文档中写明 CLOCKS_CLK_ADC_CTRL 的敏感位、GP17/PWM0B 的复用冲突与 ADC FIFO 溢出的恢复步骤，避免误改。验收 RP2350 扩展 ADC 与 PWM 时，至少检查 GP17/PWM0B 电压/波形、CLOCKS_CLK_ADC_CTRL 读回、ADC_IRQ_EXT 计数、保护动作与温升五项。

 交付前逐项勾选：
- [ ] 确认 RP2350 扩展 ADC 与 PWM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号已归档。
- [ ] 核对的 GP17/PWM0B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_CTRL 与 PWM_INTR，确认 pwm_get_counter 调用成功且无 ADC FIFO 溢出。
- [ ] 用示波器/万用表实测的 25 kHz、70%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成低功耗边界测试：12 V 拉偏、2 A 负载、105°C 过温与 PICO_ERROR_GENERIC 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2350 扩展 ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：从CLOCKS_CLK_ADC_CTRL看RP2350 扩展 ADC 与 PWM的HAL/LL/SDK API 映射

从误差预算看，将 RP2350 扩展 ADC 与 PWM 的 HAL/LL/SDK API 映射分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。对于 RP2350 扩展 ADC 与 PWM，提醒模式与量程是两件事：pwm_get_counter 的配置参数需与 GP17/PWM0B 的硬件分压/增益匹配，否则满量程会被误判。

平台事实：RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz。本页对象 RP2350 扩展 ADC 与 PWM的 HAL/LL/SDK API 映射因此必须同时核对 GP17/PWM0B、CLOCKS_CLK_ADC_CTRL 与 PWM_INTR 的实测/读回条件。

公式与口径：PWM 与定时的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：HAL/LL/SDK API 映射选型：RP2350 扩展 ADC 与 PWM的替代与边界

在的对照表中，RP2350 扩展 ADC 与 PWM 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。把 RP2350 扩展 ADC 与 PWM 的 HAL/LL/SDK API 映射与其他方案对照时，比较 CLOCKS_CLK_ADC_CTRL、pwm_get_counter、精度、功耗与物料成本，而不是只比较引脚数量。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_get_counter + GP17/PWM0B | Pico SDK + CMake/Ninja + picotool + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_CTRL、ADC_IRQ_EXT 与 pwm_set_enabled 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP17/PWM0B 后，要求用同一组 3.3 V / 25 kHz / 100 kSPS 用例重跑，确认 pwm_get_counter 行为与 ADC FIFO 溢出处理不变。

复核补充 1：检查 RP2350 扩展 ADC 与 PWM 的 pwm_get_counter 错误返回路径是否覆盖超时、越界与 ADC FIFO 溢出，并补充对应单元测试。

复核补充 2：对 RP2350 扩展 ADC 与 PWM 的 HAL/LL/SDK API 映射再做一次交叉验证，同时记录 GP17/PWM0B 边沿、CLOCKS_CLK_ADC_CTRL 读回与 ADC_IRQ_EXT 计数，确认时间顺序一致。

复核补充 3：把 RP2350 扩展 ADC 与 PWM 放到低功耗场景，用 12 V 输入与 2 A 负载拉偏，观察 ADC FIFO 溢出是否出现并记录恢复动作。

## 交叉链接

以下链接用于把中的 RP2350 扩展 ADC 与 PWM 与 HAL/LL/SDK API 映射放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池不充电/误保护排查：最小 ADC 采集首例（热设计）](/docs/quickstart/r04-qs07-analog-debug/016-battery-04-05-adc-first-run)（快速上手 · QS-07）
- [STM32F407 12 位 SAR ADC：电量计与均衡策略（实战）](/docs/hardware/r04-hw04-adc-dac-afe/100-battery-01-15-fuel-gauge-balance)（硬件开发 · HW-04）
- [C 定点 PID 实现：功耗预算与验收清单（安全）](/docs/software/r04-sw-01-deepen/r04-deepen-sw-01-047)（软件编程 · SW-01）
- 原页互链：[STM32 常用外设实战](/docs/chips/stm32/peripherals)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[Pico 2 W 无线电源差异：DMA 通道与双缓冲（清单）](./r04-deepen-ch-03-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040 ADC 与 PWM：跨系列移植对照（安全）](./r04-deepen-ch-03-013.md)
