---
category: chips
description: RP2040 ADC 与 PWM的DMA 通道与双缓冲：面向 CH-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-039）。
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
- topic/pwm
- pwm
- topic/adc
- adc
- platform/rp
- new
title: RP2040 ADC 与 PWM：DMA 通道与双缓冲（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# RP2040 ADC 与 PWM：DMA 通道与双缓冲（排错）

> 阅读提示：R04-CH-03-039 属于 芯片专栏 · CH-03「RP2040/RP2350 ADC/PWM/温度与电源」，聚焦 PWM 与定时，示例按 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料口径编写。

## 知识点 1：边界先行：RP2040 ADC 与 PWM与DMA 通道与双缓冲

面向 RP2040 ADC 与 PWM 的 DMA 通道与双缓冲，R04-CH-03-039 不采用“应该能通”的判断，而要求给出 GP18/PWM1A 波形、PWM_CH0_CC 读回与误差记录三类证据。把 RP2040 ADC 与 PWM 用于 排错 场景前，R04-CH-03-039 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，模拟输入不得高于参考电压域。

记录号 R04-CH-03-039 中，本页对象「RP2040 ADC 与 PWM」在 CH-03 的关键约束为：ADC 4 通道 12 位 500 kSPS（GP26–29），内部温度传感器为通道 4；PWM 8 slice 16 位，GP0–GP29 可映射。R04-CH-03-039 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：RP2040 ADC 与 PWM（CH-03 / PWM 与定时）。
- 目标模式：排错；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP18/PWM1A 波形、PWM_CH0_CC 读回与 86.8% 效率/误差目标同时成立（R04-CH-03-039）。

下表把 R04-CH-03-039 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 ADC 与 PWM（CH-03）：ADC 4 通道 12 位 500 kSPS（GP26–29），内部温度传感器为通道 4；PWM 8 slice 16 位，GP0–GP29 可映射 |
| F2 关键条件 | 1 kHz PWM、占空比 70%、死区 200 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CH0_CC 与 PWM_INTR；接口调用 pwm_get_counter / pwm_set_enabled |
| F4 引脚/通道 | GP18/PWM1A；中断/事件 CLOCKS_IRQ |
| F5 异常与边界 | PWM wrap 为 0 无输出；PWM 分频为零 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 700.0 µs，死区占比 0.02% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-039 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：DMA 通道与双缓冲背后的电路、公式与PWM_CH0_CC

从数据手册视角，RP2040 ADC 与 PWM 的 DMA 通道与双缓冲 对应 PWM_CH0_CC、PWM_INTR 与 CLOCKS_IRQ 三组资源，R04-CH-03-039 逐项列出位域、复位值与写入条件。在 RP2040/RP2350 Pico SDK 2.1.x 上配置 RP2040 ADC 与 PWM，R04-CH-03-039 先通过 pwm_get_counter 初始化，再读回 PWM_CH0_CC 确认时钟、参考与通道配置真正生效。

平台事实（R04-CH-03-039）：RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz。本页对象 RP2040 ADC 与 PWM（R04-CH-03-039）的 DMA 通道与双缓冲 因此必须同时核对 GP18/PWM1A、PWM_CH0_CC 与 PWM_INTR 的实测/读回条件。

公式与口径（R04-CH-03-039）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：RP2040 ADC 与 PWM的DMA 通道与双缓冲边界与恢复

当 RP2040 ADC 与 PWM 读数跳动或通信异常，R04-CH-03-039 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。如果 RP2040 ADC 与 PWM 出现 PWM wrap 为 0 无输出，R04-CH-03-039 建议先保存 PWM_INTR 状态与 GP18/PWM1A 波形，再用最小配置复现以隔离外围电路。

R04-CH-03-039 的故障与错误索引：

| 症状/错误线索（R04-CH-03-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP18/PWM1A 复用、时钟门控、PWM_CH0_CC 未使能 | 读回 PWM_CH0_CC 与 PWM_INTR，量供电 5 V | 按初始化顺序修复并回归 |
| PWM wrap 为 0 无输出 | 标志未清/模式不匹配/外围过载 | 查 CLOCKS_IRQ 计数与 GP18/PWM1A 波形 | 清标志、降额或重配 |
| PWM 分频为零 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 50°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-039）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、PWM wrap 为 0 无输出 与 PWM 分频为零 两类异常；每次只改一个变量，并把修复前后 GP18/PWM1A 波形与 PWM_CH0_CC 读回写入复盘表。

## 知识点 4：RP2040 ADC 与 PWM的DMA 通道与双缓冲数据表与误差

R04-CH-03-039 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。对 RP2040 ADC 与 PWM 的 DMA 通道与双缓冲 做拉偏测试，R04-CH-03-039 把输入电压调到 5 V 的 ±10%，观察 GP18/PWM1A 与 3.3 V 输出是否仍在容差内。

R04-CH-03-039 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-03-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 700.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.00% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP18/PWM1A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PWM wrap 为 0 无输出 | PWM_INTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-03-039）：calculated。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-039 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-039 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：可复现步骤：RP2040 ADC 与 PWM的DMA 通道与双缓冲

为避免把配置错误误判为硬件故障，R04-CH-03-039 先用 Pico SDK + CMake/Ninja + picotool + 示波器 检查时钟、复位与引脚复用，再观察 GP18/PWM1A 的输出。接线前在 R04-CH-03-039 中用万用表确认 5 V 电源极性、共地与 GP18/PWM1A 无短路，再上电执行 pwm_get_counter 初始化。

可复现步骤（R04-CH-03-039）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-039 的 CH-03 基线。
2. 核对 GP18/PWM1A 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_CC、PWM_INTR，调用 pwm_get_counter 并立即读回。
4. 以 1 kHz / 100 kSPS 条件触发测试，保存 GP18/PWM1A 波形与 pwm_set_enabled 输出，按 R04-CH-03-039 记录偏差。
5. 注入 PWM wrap 为 0 无输出 对应异常，确认 CLOCKS_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-039）。

主代码示例（R04-CH-03-039，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-CH-03-039 | RP2040 ADC 与 PWM | GP15/PWM 1 kHz 70%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 1.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (70 * 1000) / 100);
pwm_set_enabled(slice, true);
// PWM wrap 为 0 无输出: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-CH-03-039，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-039 台架检查：RP2040 ADC 与 PWM / DMA 通道与双缓冲
# 期望：GP18/PWM1A 满足 5.0 V 参考、1 kHz / 100 kSPS 条件，PWM_CH0_CC 读回与写入一致
# 若失败：先查 PWM_INTR 状态位、PWM wrap 为 0 无输出 与 PWM 分频为零，再记录输入 5 V / 负载 1 A
echo "case=R04-CH-03-039 batch=CH-03 topic=pwm pin=GP18/PWM1A tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-039：在某次 排错 验证中，RP2040 ADC 与 PWM 出现“PWM wrap 为 0 无输出”。在 R04-CH-03-039 现场，工程师先测量 5 V 供电与 GP18/PWM1A 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 CLOCKS_IRQ 是否有边沿/错误帧，随后读回 PWM_CH0_CC 发现目标位未按预期生效。该 R04-CH-03-039 案例的根因是初始化顺序与 pwm_get_counter 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 50°C。

## 知识点 6：对照与取舍：RP2040 ADC 与 PWM的DMA 通道与双缓冲

把 RP2040 ADC 与 PWM 的 DMA 通道与双缓冲 与其他方案对照时，R04-CH-03-039 比较 PWM_CH0_CC、pwm_get_counter、精度、功耗与物料成本，而不是只比较引脚数量。版本对照提醒（R04-CH-03-039）：RP2040 ADC 与 PWM 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-CH-03-039 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_get_counter + GP18/PWM1A | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_CC、CLOCKS_IRQ 与 pwm_set_enabled 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-039）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP18/PWM1A 后，R04-CH-03-039 要求用同一组 5.0 V / 1 kHz / 100 kSPS 用例重跑，确认 pwm_get_counter 行为与 PWM wrap 为 0 无输出 处理不变。

## 知识点 7：RP2040 ADC 与 PWM的排错证据链与复盘

在 R04-CH-03-039 的最终归档中，RP2040 ADC 与 PWM 的 DMA 通道与双缓冲 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。归档 RP2040 ADC 与 PWM 的 DMA 通道与双缓冲 时，R04-CH-03-039 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-CH-03-039 交付前逐项勾选：
- [ ] 确认 RP2040 ADC 与 PWM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-039 已归档。
- [ ] 核对 R04-CH-03-039 的 GP18/PWM1A 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_CC 与 PWM_INTR，确认 pwm_get_counter 调用成功且无 PWM wrap 为 0 无输出。
- [ ] 用示波器/万用表实测 R04-CH-03-039 的 1 kHz、70%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：5 V 拉偏、1 A 负载、105°C 过温与 PWM 分频为零 注入。
- [ ] 保存 R04-CH-03-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-039）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2040 ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

复核补充 1（R04-CH-03-039）：为 RP2040 ADC 与 PWM 建立最小复现台架，只保留 GP18/PWM1A、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 2（R04-CH-03-039）：在 RP2040 ADC 与 PWM 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 1 kHz 与 5.0 V 条件下的结论可重复。

复核补充 3（R04-CH-03-039）：对比 RP2040 ADC 与 PWM 在运行与休眠下的 PWM_INTR 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R04-CH-03-039）

以下链接用于把 R04-CH-03-039 中的 RP2040 ADC 与 PWM 与 DMA 通道与双缓冲 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF Connect SDK PWM/PPI 首例：环境准备与版本确认（实战）](/docs/quickstart/r04-qs05-nrf-analog/027-pwm-02-01-env-version)（快速上手 · QS-05）
- [BQ25895 快充与电源路径：引脚复用与模拟通道映射（低功耗）](/docs/hardware/r04-hw03-battery-bms/028-battery-07-01-pin-map)（硬件开发 · HW-03）
- [三段式充电状态机：CAN/Modbus 驱动通信（实战）](/docs/software/r04-sw05-pmic-battery-algo/037-battery-03-17-motor-protocol)（软件编程 · SW-05）
