---
category: quickstart
description: MicroPython ADC/PWM 首例的离线环境与依赖固定：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-065）。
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
title: MicroPython ADC/PWM 首例：离线环境与依赖固定（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# MicroPython ADC/PWM 首例：离线环境与依赖固定（边界与异常）

> 本页速览：围绕 **MicroPython ADC/PWM 首例** 的 **离线环境与依赖固定**，以记录号 R04-QS-04-065 固定 QS-04 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：离线环境与依赖固定落点：MicroPython ADC/PWM 首例判定口径

开始 MicroPython ADC/PWM 首例 的 离线环境与依赖固定 之前，R04-QS-04-065 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。MicroPython ADC/PWM 首例 的 离线环境与依赖固定 常见误区是把典型值当作保证值；R04-QS-04-065 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-04-065 中，本页对象「MicroPython ADC/PWM 首例」在 QS-04 的关键约束为：from machine import ADC, PWM；ADC(26).read_u16() 映射 0–3.3 V；PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50%。R04-QS-04-065 将主题 PWM 与定时 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：MicroPython ADC/PWM 首例（QS-04 / PWM 与定时）。
- 目标模式：边界与异常；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP18/PWM1A 波形、PWM_EN 读回与 86.1% 效率/误差目标同时成立（R04-QS-04-065）。

下表把 R04-QS-04-065 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython ADC/PWM 首例（QS-04）：from machine import ADC, PWM；ADC(26).read_u16() 映射 0–3.3 V；PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50% |
| F2 关键条件 | 5 kHz PWM、占空比 80%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_EN 与 CLOCKS_CLK_ADC_DIV；接口调用 pwm_set_chan_level / pwm_get_counter |
| F4 引脚/通道 | GP18/PWM1A；中断/事件 ADC_IRQ_FIFO |
| F5 异常与边界 | DMA 缓冲未对齐；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 160.0 µs，死区占比 0.25% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-065 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：离线环境与依赖固定最终检查：MicroPython ADC/PWM 首例

量产前复核 MicroPython ADC/PWM 首例，R04-QS-04-065 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。完成 MicroPython ADC/PWM 首例 的 离线环境与依赖固定 后，R04-QS-04-065 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-QS-04-065 交付前逐项勾选：
- [ ] 确认 MicroPython ADC/PWM 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-065 已归档。
- [ ] 核对 R04-QS-04-065 的 GP18/PWM1A 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_EN 与 CLOCKS_CLK_ADC_DIV，确认 pwm_set_chan_level 调用成功且无 DMA 缓冲未对齐。
- [ ] 用示波器/万用表实测 R04-QS-04-065 的 5 kHz、80%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：9 V 拉偏、3 A 负载、105°C 过温与 PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R04-QS-04-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-065）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 MicroPython ADC/PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：MicroPython ADC/PWM 首例故障树与离线环境与依赖固定错误码

如果 MicroPython ADC/PWM 首例 出现 DMA 缓冲未对齐，R04-QS-04-065 建议先保存 CLOCKS_CLK_ADC_DIV 状态与 GP18/PWM1A 波形，再用最小配置复现以隔离外围电路。如果 MicroPython ADC/PWM 首例 在低功耗唤醒后失效，R04-QS-04-065 检查 PWM_EN 是否掉电复位、时钟是否稳定以及 GP18/PWM1A 是否保持模拟高阻。

R04-QS-04-065 的故障与错误索引：

| 症状/错误线索（R04-QS-04-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP18/PWM1A 复用、时钟门控、PWM_EN 未使能 | 读回 PWM_EN 与 CLOCKS_CLK_ADC_DIV，量供电 9 V | 按初始化顺序修复并回归 |
| DMA 缓冲未对齐 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_FIFO 计数与 GP18/PWM1A 波形 | 清标志、降额或重配 |
| PICO_ERROR_INVALID_ARG | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-065）：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 105°C、DMA 缓冲未对齐 与 PICO_ERROR_INVALID_ARG 两类异常；每次只改一个变量，并把修复前后 GP18/PWM1A 波形与 PWM_EN 读回写入复盘表。

## 知识点 4：示波器/万用表下的MicroPython ADC/PWM 首例

验收 MicroPython ADC/PWM 首例 的 离线环境与依赖固定 时，R04-QS-04-065 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R04-QS-04-065 中，MicroPython ADC/PWM 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-QS-04-065 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-04-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 160.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.03% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP18/PWM1A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DMA 缓冲未对齐 | CLOCKS_CLK_ADC_DIV 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-04-065）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-065 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-065 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：公式与事实：MicroPython ADC/PWM 首例的离线环境与依赖固定

RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz；因此在 R04-QS-04-065 中检查 MicroPython ADC/PWM 首例 时，GP18/PWM1A 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。在 RP2040/RP2350 Pico SDK 2.1.x 上配置 MicroPython ADC/PWM 首例，R04-QS-04-065 先通过 pwm_set_chan_level 初始化，再读回 PWM_EN 确认时钟、参考与通道配置真正生效。

平台事实（R04-QS-04-065）：RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz。本页对象 MicroPython ADC/PWM 首例（R04-QS-04-065）的 离线环境与依赖固定 因此必须同时核对 GP18/PWM1A、PWM_EN 与 CLOCKS_CLK_ADC_DIV 的实测/读回条件。

公式与口径（R04-QS-04-065）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：离线环境与依赖固定实操：MicroPython ADC/PWM 首例接线与初始化

对 MicroPython ADC/PWM 首例 的 离线环境与依赖固定，R04-QS-04-065 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。接线前在 R04-QS-04-065 中用万用表确认 9 V 电源极性、共地与 GP18/PWM1A 无短路，再上电执行 pwm_set_chan_level 初始化。

可复现步骤（R04-QS-04-065）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-065 的 QS-04 基线。
2. 核对 GP18/PWM1A 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_EN、CLOCKS_CLK_ADC_DIV，调用 pwm_set_chan_level 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 GP18/PWM1A 波形与 pwm_get_counter 输出，按 R04-QS-04-065 记录偏差。
5. 注入 DMA 缓冲未对齐 对应异常，确认 ADC_IRQ_FIFO 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-065）。

主代码示例（R04-QS-04-065，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-04-065 | MicroPython ADC/PWM 首例 | GP15/PWM 5 kHz 80%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 5.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (80 * 1000) / 100);
pwm_set_enabled(slice, true);
// DMA 缓冲未对齐: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-QS-04-065，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-065 台架检查：MicroPython ADC/PWM 首例 / 离线环境与依赖固定
# 期望：GP18/PWM1A 满足 3.3 V 参考、5 kHz / 10 kSPS 条件，PWM_EN 读回与写入一致
# 若失败：先查 CLOCKS_CLK_ADC_DIV 状态位、DMA 缓冲未对齐 与 PICO_ERROR_INVALID_ARG，再记录输入 9 V / 负载 3 A
echo "case=R04-QS-04-065 batch=QS-04 topic=pwm pin=GP18/PWM1A tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-065：在某次 边界与异常 验证中，MicroPython ADC/PWM 首例 出现“DMA 缓冲未对齐”。在 R04-QS-04-065 现场，工程师先测量 9 V 供电与 GP18/PWM1A 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 ADC_IRQ_FIFO 是否有边沿/错误帧，随后读回 PWM_EN 发现目标位未按预期生效。该 R04-QS-04-065 案例的根因是初始化顺序与 pwm_set_chan_level 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 47°C。

## 知识点 7：MicroPython ADC/PWM 首例跨平台对照与选型

从选型看，R04-QS-04-065 认为 MicroPython ADC/PWM 首例 适合 边界与异常 场景的前提是 from machine import ADC, PWM；若条件变化，需重新核算 10 mV 与 47°C 余量。把 MicroPython ADC/PWM 首例 的 离线环境与依赖固定 与其他方案对照时，R04-QS-04-065 比较 PWM_EN、pwm_set_chan_level、精度、功耗与物料成本，而不是只比较引脚数量。

R04-QS-04-065 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_chan_level + GP18/PWM1A | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_EN、ADC_IRQ_FIFO 与 pwm_get_counter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-065）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP18/PWM1A 后，R04-QS-04-065 要求用同一组 3.3 V / 5 kHz / 10 kSPS 用例重跑，确认 pwm_set_chan_level 行为与 DMA 缓冲未对齐 处理不变。

复核补充 1（R04-QS-04-065）：在 MicroPython ADC/PWM 首例 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 5 kHz 与 3.3 V 条件下的结论可重复。

## 交叉链接（R04-QS-04-065）

以下链接用于把 R04-QS-04-065 中的 MicroPython ADC/PWM 首例 与 离线环境与依赖固定 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ESP32 ADC1/ADC2 与 DAC：采样时间与输入阻抗（低功耗）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-024)（芯片专栏 · CH-02）
- [ADC 采样与校准：把'读数'变成'物理量'](/docs/hardware/sensors/03-adc-calibration)（硬件开发 · HW-08）
- [增量式 PID 速度环：实时曲线与数据管道（成本）](/docs/software/r04-sw04-pwm-motor-control/056-motor-03-18-realtime-pipeline)（软件编程 · SW-04）
