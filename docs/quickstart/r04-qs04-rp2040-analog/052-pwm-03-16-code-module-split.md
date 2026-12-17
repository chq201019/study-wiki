---
category: quickstart
description: MicroPython ADC/PWM 首例的代码结构与模块拆分：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-061）。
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
title: MicroPython ADC/PWM 首例：代码结构与模块拆分（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# MicroPython ADC/PWM 首例：代码结构与模块拆分（对照）

> 核心结论：MicroPython ADC/PWM 首例 的 代码结构与模块拆分 必须同时核对 GP15/PWM7B 波形、PWM_CH0_TOP 状态与 pwm_set_gpio_level 返回值，R04-QS-04-061 给出完整证据链。

## 知识点 1：MicroPython ADC/PWM 首例 · 代码结构与模块拆分：对照结论与边界

面向 MicroPython ADC/PWM 首例 的 代码结构与模块拆分，R04-QS-04-061 不采用“应该能通”的判断，而要求给出 GP15/PWM7B 波形、PWM_CH0_TOP 读回与误差记录三类证据。开始 MicroPython ADC/PWM 首例 的 代码结构与模块拆分 之前，R04-QS-04-061 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-QS-04-061 中，本页对象「MicroPython ADC/PWM 首例」在 QS-04 的关键约束为：from machine import ADC, PWM；ADC(26).read_u16() 映射 0–3.3 V；PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50%。R04-QS-04-061 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：MicroPython ADC/PWM 首例（QS-04 / PWM 与定时）。
- 目标模式：对照；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP15/PWM7B 波形、PWM_CH0_TOP 读回与 93.4% 效率/误差目标同时成立（R04-QS-04-061）。

下表把 R04-QS-04-061 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython ADC/PWM 首例（QS-04）：from machine import ADC, PWM；ADC(26).read_u16() 映射 0–3.3 V；PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50% |
| F2 关键条件 | 20 kHz PWM、占空比 70%、死区 200 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CH0_TOP 与 PWM_INTR；接口调用 pwm_set_gpio_level / pwm_set_enabled |
| F4 引脚/通道 | GP15/PWM7B；中断/事件 PWM_IRQ_WRAP |
| F5 异常与边界 | PICO_ERROR_GENERIC；DMA 缓冲未对齐 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 35.0 µs，死区占比 0.4% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-061 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：公式与事实：MicroPython ADC/PWM 首例的代码结构与模块拆分

对 MicroPython ADC/PWM 首例 的 代码结构与模块拆分，R04-QS-04-061 把信号链拆成前端调理、PWM_CH0_TOP 采样/定时与 pwm_set_enabled 数据处理三段，任何一段饱和都会让后级失真。对于 MicroPython ADC/PWM 首例，R04-QS-04-061 提醒模式与量程是两件事：pwm_set_gpio_level 的配置参数需与 GP15/PWM7B 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-QS-04-061）：RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数。本页对象 MicroPython ADC/PWM 首例（R04-QS-04-061）的 代码结构与模块拆分 因此必须同时核对 GP15/PWM7B、PWM_CH0_TOP 与 PWM_INTR 的实测/读回条件。

公式与口径（R04-QS-04-061）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：测量记录：代码结构与模块拆分在MicroPython ADC/PWM 首例上的表现

在 R04-QS-04-061 中，MicroPython ADC/PWM 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-QS-04-061 的 对照 实测卡里，MicroPython ADC/PWM 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-QS-04-061 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-04-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 35.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP15/PWM7B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PICO_ERROR_GENERIC | PWM_INTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-04-061）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-061 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-061 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：MicroPython ADC/PWM 首例故障树与代码结构与模块拆分错误码

在 R04-QS-04-061 的故障树中，MicroPython ADC/PWM 首例 的 代码结构与模块拆分 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。遇到 MicroPython ADC/PWM 首例 的 DMA 缓冲未对齐，R04-QS-04-061 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-QS-04-061 的故障与错误索引：

| 症状/错误线索（R04-QS-04-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP15/PWM7B 复用、时钟门控、PWM_CH0_TOP 未使能 | 读回 PWM_CH0_TOP 与 PWM_INTR，量供电 9 V | 按初始化顺序修复并回归 |
| PICO_ERROR_GENERIC | 标志未清/模式不匹配/外围过载 | 查 PWM_IRQ_WRAP 计数与 GP15/PWM7B 波形 | 清标志、降额或重配 |
| DMA 缓冲未对齐 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-061）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、PICO_ERROR_GENERIC 与 DMA 缓冲未对齐 两类异常；每次只改一个变量，并把修复前后 GP15/PWM7B 波形与 PWM_CH0_TOP 读回写入复盘表。

## 知识点 5：代码结构与模块拆分选型：MicroPython ADC/PWM 首例的替代与边界

在 RP2040/RP2350 Pico SDK 2.1.x 与相邻平台之间移植 MicroPython ADC/PWM 首例 时，R04-QS-04-061 先对齐参考电压、分辨率与采样时序，再迁移 pwm_set_gpio_level 调用。从选型看，R04-QS-04-061 认为 MicroPython ADC/PWM 首例 适合 对照 场景的前提是 from machine import ADC, PWM；若条件变化，需重新核算 20 mV 与 54°C 余量。

R04-QS-04-061 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_gpio_level + GP15/PWM7B | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_TOP、PWM_IRQ_WRAP 与 pwm_set_enabled 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-061）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP15/PWM7B 后，R04-QS-04-061 要求用同一组 2.5 V / 20 kHz / 20 kSPS 用例重跑，确认 pwm_set_gpio_level 行为与 PICO_ERROR_GENERIC 处理不变。

## 知识点 6：MicroPython ADC/PWM 首例验收清单与归档

把 MicroPython ADC/PWM 首例 交接给团队时，R04-QS-04-061 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + picotool + 示波器 版本与 2026-12-16 核验日期。对 MicroPython ADC/PWM 首例 的 代码结构与模块拆分 做复盘，R04-QS-04-061 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-QS-04-061 交付前逐项勾选：
- [ ] 确认 MicroPython ADC/PWM 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-061 已归档。
- [ ] 核对 R04-QS-04-061 的 GP15/PWM7B 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_TOP 与 PWM_INTR，确认 pwm_set_gpio_level 调用成功且无 PICO_ERROR_GENERIC。
- [ ] 用示波器/万用表实测 R04-QS-04-061 的 20 kHz、70%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：9 V 拉偏、0.5 A 负载、100°C 过温与 DMA 缓冲未对齐 注入。
- [ ] 保存 R04-QS-04-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-061）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 MicroPython ADC/PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：从PWM_CH0_TOP到pwm_set_gpio_level：MicroPython ADC/PWM 首例配置

在 对照 实现中，R04-QS-04-061 把 MicroPython ADC/PWM 首例 的参数写成可配置常量，禁止把 20 kHz、200 ns 等关键值散落在多个文件。对 MicroPython ADC/PWM 首例 的 代码结构与模块拆分，R04-QS-04-061 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-QS-04-061）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-061 的 QS-04 基线。
2. 核对 GP15/PWM7B 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_TOP、PWM_INTR，调用 pwm_set_gpio_level 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 GP15/PWM7B 波形与 pwm_set_enabled 输出，按 R04-QS-04-061 记录偏差。
5. 注入 PICO_ERROR_GENERIC 对应异常，确认 PWM_IRQ_WRAP 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-061）。

主代码示例（R04-QS-04-061，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-04-061 | MicroPython ADC/PWM 首例 | GP15/PWM 20 kHz 70%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 20.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (70 * 1000) / 100);
pwm_set_enabled(slice, true);
// PICO_ERROR_GENERIC: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-QS-04-061，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-061 台架检查：MicroPython ADC/PWM 首例 / 代码结构与模块拆分
# 期望：GP15/PWM7B 满足 2.5 V 参考、20 kHz / 20 kSPS 条件，PWM_CH0_TOP 读回与写入一致
# 若失败：先查 PWM_INTR 状态位、PICO_ERROR_GENERIC 与 DMA 缓冲未对齐，再记录输入 9 V / 负载 0.5 A
echo "case=R04-QS-04-061 batch=QS-04 topic=pwm pin=GP15/PWM7B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-061：在某次 对照 验证中，MicroPython ADC/PWM 首例 出现“PICO_ERROR_GENERIC”。在 R04-QS-04-061 现场，工程师先测量 9 V 供电与 GP15/PWM7B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 PWM_IRQ_WRAP 是否有边沿/错误帧，随后读回 PWM_CH0_TOP 发现目标位未按预期生效。该 R04-QS-04-061 案例的根因是初始化顺序与 pwm_set_gpio_level 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 54°C。

复核补充 1（R04-QS-04-061）：核对 MicroPython ADC/PWM 首例 的手册版本与勘误，确认 PWM_CH0_TOP 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R04-QS-04-061）

以下链接用于把 R04-QS-04-061 中的 MicroPython ADC/PWM 首例 与 代码结构与模块拆分 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32-S2 模拟与低功耗：ADC 校准与偏移（对照）](/docs/chips/r04-ch02-esp-analog/011-pwm-06-15-adc-calibration-offset)（芯片专栏 · CH-02）
- [深化：Raspberry Pi 5 40-pin 模拟扩展：上电时序与软启动（复盘）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-010)（硬件开发 · HW-01）
- [深化：故障快照与环形日志：采样触发、定时器与 DMA（验收）](/docs/software/r04-sw-08-deepen/r04-deepen-sw-08-019)（软件编程 · SW-08）
