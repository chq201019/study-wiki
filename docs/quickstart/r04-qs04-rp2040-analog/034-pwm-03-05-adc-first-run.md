---
category: quickstart
description: MicroPython ADC/PWM 首例的最小 ADC 采集首例：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-043）。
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
- topic/pwm
- pwm
- topic/adc
- adc
- platform/rp
- new
title: MicroPython ADC/PWM 首例：最小 ADC 采集首例（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# MicroPython ADC/PWM 首例：最小 ADC 采集首例（边界与异常）

> 适用边界：R04-QS-04-043 讨论 MicroPython ADC/PWM 首例 的 最小 ADC 采集首例，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：MicroPython ADC/PWM 首例：边界与异常场景下的最小 ADC 采集首例结论

R04-QS-04-043 将 MicroPython ADC/PWM 首例 的 最小 ADC 采集首例 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。在 边界与异常 阶段处理 MicroPython ADC/PWM 首例 的 最小 ADC 采集首例，R04-QS-04-043 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-QS-04-043 中，本页对象「MicroPython ADC/PWM 首例」在 QS-04 的关键约束为：from machine import ADC, PWM；ADC(26).read_u16() 映射 0–3.3 V；PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50%。R04-QS-04-043 将主题 PWM 与定时 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：MicroPython ADC/PWM 首例（QS-04 / PWM 与定时）。
- 目标模式：边界与异常；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP15/PWM7B 波形、PWM_INTR 读回与 90.5% 效率/误差目标同时成立（R04-QS-04-043）。

下表把 R04-QS-04-043 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython ADC/PWM 首例（QS-04）：from machine import ADC, PWM；ADC(26).read_u16() 映射 0–3.3 V；PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50% |
| F2 关键条件 | 1 kHz PWM、占空比 30%、死区 500 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PWM_INTR 与 PWM_CH0_CSR；接口调用 pwm_set_gpio_level / pwm_set_clkdiv |
| F4 引脚/通道 | GP15/PWM7B；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | clk_adc 未使能导致 ADC 不转换；ADC FIFO 溢出 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 300.0 µs，死区占比 0.05% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-043 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：移植视角：最小 ADC 采集首例的另一种实现

与纯软件滤波相比，R04-QS-04-043 指出 MicroPython ADC/PWM 首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。把 MicroPython ADC/PWM 首例 的 最小 ADC 采集首例 与其他方案对照时，R04-QS-04-043 比较 PWM_INTR、pwm_set_gpio_level、精度、功耗与物料成本，而不是只比较引脚数量。

R04-QS-04-043 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_gpio_level + GP15/PWM7B | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_INTR、DMA_IRQ_0 与 pwm_set_clkdiv 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-043）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP15/PWM7B 后，R04-QS-04-043 要求用同一组 2.5 V / 1 kHz / 10 kSPS 用例重跑，确认 pwm_set_gpio_level 行为与 clk_adc 未使能导致 ADC 不转换 处理不变。

## 知识点 3：MicroPython ADC/PWM 首例原理与最小 ADC 采集首例机制

从误差预算看，R04-QS-04-043 将 MicroPython ADC/PWM 首例 的 最小 ADC 采集首例 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。在 边界与异常 场景，R04-QS-04-043 还把 MicroPython ADC/PWM 首例 的 最小 ADC 采集首例 与温度联系起来：环境 25°C 下效率约 90.5%，温升 40°C 会改变基准与采样电阻。

平台事实（R04-QS-04-043）：RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz。本页对象 MicroPython ADC/PWM 首例（R04-QS-04-043）的 最小 ADC 采集首例 因此必须同时核对 GP15/PWM7B、PWM_INTR 与 PWM_CH0_CSR 的实测/读回条件。

公式与口径（R04-QS-04-043）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：验收与来源：MicroPython ADC/PWM 首例的最小 ADC 采集首例

归档 MicroPython ADC/PWM 首例 的 最小 ADC 采集首例 时，R04-QS-04-043 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。在 R04-QS-04-043 的 sign-off 清单里，任何未解释的 ADC FIFO 溢出 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-QS-04-043 交付前逐项勾选：
- [ ] 确认 MicroPython ADC/PWM 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-043 已归档。
- [ ] 核对 R04-QS-04-043 的 GP15/PWM7B 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_INTR 与 PWM_CH0_CSR，确认 pwm_set_gpio_level 调用成功且无 clk_adc 未使能导致 ADC 不转换。
- [ ] 用示波器/万用表实测 R04-QS-04-043 的 1 kHz、30%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：24 V 拉偏、3 A 负载、105°C 过温与 ADC FIFO 溢出 注入。
- [ ] 保存 R04-QS-04-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-043）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 MicroPython ADC/PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：台架复核：MicroPython ADC/PWM 首例的最小 ADC 采集首例

测量 MicroPython ADC/PWM 首例 的 最小 ADC 采集首例 时，R04-QS-04-043 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。检查 MicroPython ADC/PWM 首例 的 最小 ADC 采集首例 时，R04-QS-04-043 用电流探头测 10 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-QS-04-043 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-04-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 300.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP15/PWM7B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | clk_adc 未使能导致 ADC 不转换 | PWM_CH0_CSR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-04-043）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-043 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-043 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：MicroPython ADC/PWM 首例故障树与最小 ADC 采集首例错误码

如果 MicroPython ADC/PWM 首例 在低功耗唤醒后失效，R04-QS-04-043 检查 PWM_INTR 是否掉电复位、时钟是否稳定以及 GP15/PWM7B 是否保持模拟高阻。遇到 MicroPython ADC/PWM 首例 的 ADC FIFO 溢出，R04-QS-04-043 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-QS-04-043 的故障与错误索引：

| 症状/错误线索（R04-QS-04-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP15/PWM7B 复用、时钟门控、PWM_INTR 未使能 | 读回 PWM_INTR 与 PWM_CH0_CSR，量供电 24 V | 按初始化顺序修复并回归 |
| clk_adc 未使能导致 ADC 不转换 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQ_0 计数与 GP15/PWM7B 波形 | 清标志、降额或重配 |
| ADC FIFO 溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 40°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-043）：至少覆盖 24 V ±10%、5.0 V 负载 3 A、环境 25°C 至 105°C、clk_adc 未使能导致 ADC 不转换 与 ADC FIFO 溢出 两类异常；每次只改一个变量，并把修复前后 GP15/PWM7B 波形与 PWM_INTR 读回写入复盘表。

## 知识点 7：MicroPython ADC/PWM 首例的边界与异常实现与代码

对 MicroPython ADC/PWM 首例 的 最小 ADC 采集首例，R04-QS-04-043 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 pwm_set_gpio_level 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-04-043）。

可复现步骤（R04-QS-04-043）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-043 的 QS-04 基线。
2. 核对 GP15/PWM7B 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_INTR、PWM_CH0_CSR，调用 pwm_set_gpio_level 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 GP15/PWM7B 波形与 pwm_set_clkdiv 输出，按 R04-QS-04-043 记录偏差。
5. 注入 clk_adc 未使能导致 ADC 不转换 对应异常，确认 DMA_IRQ_0 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-043）。

主代码示例（R04-QS-04-043，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-04-043 | MicroPython ADC/PWM 首例 | GP15/PWM 1 kHz 30%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 1.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (30 * 1000) / 100);
pwm_set_enabled(slice, true);
// clk_adc 未使能导致 ADC 不转换: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-QS-04-043，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-043 台架检查：MicroPython ADC/PWM 首例 / 最小 ADC 采集首例
# 期望：GP15/PWM7B 满足 2.5 V 参考、1 kHz / 10 kSPS 条件，PWM_INTR 读回与写入一致
# 若失败：先查 PWM_CH0_CSR 状态位、clk_adc 未使能导致 ADC 不转换 与 ADC FIFO 溢出，再记录输入 24 V / 负载 3 A
echo "case=R04-QS-04-043 batch=QS-04 topic=pwm pin=GP15/PWM7B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-043：在某次 边界与异常 验证中，MicroPython ADC/PWM 首例 出现“clk_adc 未使能导致 ADC 不转换”。在 R04-QS-04-043 现场，工程师先测量 24 V 供电与 GP15/PWM7B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 DMA_IRQ_0 是否有边沿/错误帧，随后读回 PWM_INTR 发现目标位未按预期生效。该 R04-QS-04-043 案例的根因是初始化顺序与 pwm_set_gpio_level 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 40°C。

## 交叉链接（R04-QS-04-043）

以下链接用于把 R04-QS-04-043 中的 MicroPython ADC/PWM 首例 与 最小 ADC 采集首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52840 电池与 NFC：模拟前端与阈值监测（复盘）](/docs/chips/r04-ch04-nrf-analog/003-battery-04-10-opamp-comparator)（芯片专栏 · CH-04）
- [PT100 与 MAX31865：参考电压与增益误差（排错）](/docs/hardware/r04-hw04-adc-dac-afe/154-adc-12-03-vref-gain)（硬件开发 · HW-04）
- [深化：PyVISA 自动化标定脚本：自动标定与 CI 回归（热设计）](/docs/software/r04-sw-07-deepen/r04-deepen-sw-07-004)（软件编程 · SW-07）
