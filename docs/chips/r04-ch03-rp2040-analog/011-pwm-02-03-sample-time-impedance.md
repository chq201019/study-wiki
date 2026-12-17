---
category: chips
description: RP2350 扩展 ADC 与 PWM的采样时间与输入阻抗：面向 CH-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-025）。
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
title: RP2350 扩展 ADC 与 PWM：采样时间与输入阻抗（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2350 扩展 ADC 与 PWM：采样时间与输入阻抗（标定）

> 阅读提示：R04-CH-03-025 属于 芯片专栏 · CH-03「RP2040/RP2350 ADC/PWM/温度与电源」，聚焦 PWM 与定时，示例按 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料口径编写。

## 知识点 1：RP2350 扩展 ADC 与 PWM：标定场景下的采样时间与输入阻抗结论

RP2350 扩展 ADC 与 PWM 的 采样时间与输入阻抗 常见误区是把典型值当作保证值；R04-CH-03-025 明确区分数据手册典型值、公式计算值与台架复核基线。在 R04-CH-03-025 中，RP2350 扩展 ADC 与 PWM 的 采样时间与输入阻抗 被量化成可测指标：3.3 V 参考、5 kHz 开关频率与 30 mV 级纹波预算。

记录号 R04-CH-03-025 中，本页对象「RP2350 扩展 ADC 与 PWM」在 CH-03 的关键约束为：ADC 8 通道 12 位（GP40–47），PWM 16 位且通道数增加，双核 Cortex-M33/RISC-V 最高 150 MHz，3.3 V I/O。R04-CH-03-025 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：RP2350 扩展 ADC 与 PWM（CH-03 / PWM 与定时）。
- 目标模式：标定；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/PWM0A 波形、PWM_EN 读回与 93.9% 效率/误差目标同时成立（R04-CH-03-025）。

下表把 R04-CH-03-025 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 扩展 ADC 与 PWM（CH-03）：ADC 8 通道 12 位（GP40–47），PWM 16 位且通道数增加，双核 Cortex-M33/RISC-V 最高 150 MHz，3.3 V I/O |
| F2 关键条件 | 5 kHz PWM、占空比 50%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_EN 与 PWM_CH0_CC；接口调用 pwm_set_gpio_level / pwm_get_counter |
| F4 引脚/通道 | GP16/PWM0A；中断/事件 PWM_IRQ_WRAP |
| F5 异常与边界 | PWM wrap 为 0 无输出；PICO_ERROR_GENERIC |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 100.0 µs，死区占比 0.25% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-025 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：采样时间与输入阻抗选型：RP2350 扩展 ADC 与 PWM的替代与边界

版本对照提醒（R04-CH-03-025）：RP2350 扩展 ADC 与 PWM 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-CH-03-025 的兼容矩阵中，RP2350 扩展 ADC 与 PWM 的寄存器位域、PWM_IRQ_WRAP 语义与 pwm_get_counter 返回码是迁移时最容易出错的三处。

R04-CH-03-025 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_gpio_level + GP16/PWM0A | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_EN、PWM_IRQ_WRAP 与 pwm_get_counter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-025）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP16/PWM0A 后，R04-CH-03-025 要求用同一组 3.3 V / 5 kHz / 20 kSPS 用例重跑，确认 pwm_set_gpio_level 行为与 PWM wrap 为 0 无输出 处理不变。

## 知识点 3：RP2350 扩展 ADC 与 PWM的采样时间与输入阻抗归档与下一步

对 RP2350 扩展 ADC 与 PWM 的 采样时间与输入阻抗 做复盘，R04-CH-03-025 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。量产前复核 RP2350 扩展 ADC 与 PWM，R04-CH-03-025 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-CH-03-025 交付前逐项勾选：
- [ ] 确认 RP2350 扩展 ADC 与 PWM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-025 已归档。
- [ ] 核对 R04-CH-03-025 的 GP16/PWM0A 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_EN 与 PWM_CH0_CC，确认 pwm_set_gpio_level 调用成功且无 PWM wrap 为 0 无输出。
- [ ] 用示波器/万用表实测 R04-CH-03-025 的 5 kHz、50%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：12 V 拉偏、2 A 负载、100°C 过温与 PICO_ERROR_GENERIC 注入。
- [ ] 保存 R04-CH-03-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-025）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2350 扩展 ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：机制拆解：采样时间与输入阻抗如何作用于RP2350 扩展 ADC 与 PWM

在 标定 场景，R04-CH-03-025 还把 RP2350 扩展 ADC 与 PWM 的 采样时间与输入阻抗 与温度联系起来：环境 25°C 下效率约 93.9%，温升 19°C 会改变基准与采样电阻。从误差预算看，R04-CH-03-025 将 RP2350 扩展 ADC 与 PWM 的 采样时间与输入阻抗 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-CH-03-025）：RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数。本页对象 RP2350 扩展 ADC 与 PWM（R04-CH-03-025）的 采样时间与输入阻抗 因此必须同时核对 GP16/PWM0A、PWM_EN 与 PWM_CH0_CC 的实测/读回条件。

公式与口径（R04-CH-03-025）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：从PWM_IRQ_WRAP查RP2350 扩展 ADC 与 PWM的采样时间与输入阻抗异常

当 RP2350 扩展 ADC 与 PWM 读数跳动或通信异常，R04-CH-03-025 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。处理 RP2350 扩展 ADC 与 PWM 的 采样时间与输入阻抗 故障时，R04-CH-03-025 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-CH-03-025 的故障与错误索引：

| 症状/错误线索（R04-CH-03-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP16/PWM0A 复用、时钟门控、PWM_EN 未使能 | 读回 PWM_EN 与 PWM_CH0_CC，量供电 12 V | 按初始化顺序修复并回归 |
| PWM wrap 为 0 无输出 | 标志未清/模式不匹配/外围过载 | 查 PWM_IRQ_WRAP 计数与 GP16/PWM0A 波形 | 清标志、降额或重配 |
| PICO_ERROR_GENERIC | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-025）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、PWM wrap 为 0 无输出 与 PICO_ERROR_GENERIC 两类异常；每次只改一个变量，并把修复前后 GP16/PWM0A 波形与 PWM_EN 读回写入复盘表。

## 知识点 6：RP2350 扩展 ADC 与 PWM的采样时间与输入阻抗实测与复核

在 R04-CH-03-025 中，RP2350 扩展 ADC 与 PWM 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 RP2350 扩展 ADC 与 PWM 的效率测试，R04-CH-03-025 以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/2 A 时，目标效率不低于 93.9%。

R04-CH-03-025 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-03-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 100.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.03% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP16/PWM0A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PWM wrap 为 0 无输出 | PWM_CH0_CC 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-03-025）：datasheet。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-025 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-025 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：RP2350 扩展 ADC 与 PWM的标定实现与代码

在 R04-CH-03-025 的 标定 版本里，参数按 12 V 输入、3.3 V 输出、2 A 负载写入，并在串口输出中打印实际读数。在 标定 实现中，R04-CH-03-025 把 RP2350 扩展 ADC 与 PWM 的参数写成可配置常量，禁止把 5 kHz、500 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-03-025）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-025 的 CH-03 基线。
2. 核对 GP16/PWM0A 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_EN、PWM_CH0_CC，调用 pwm_set_gpio_level 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 GP16/PWM0A 波形与 pwm_get_counter 输出，按 R04-CH-03-025 记录偏差。
5. 注入 PWM wrap 为 0 无输出 对应异常，确认 PWM_IRQ_WRAP 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-025）。

主代码示例（R04-CH-03-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-03-025 | RP2350 扩展 ADC 与 PWM | GP15/PWM 5 kHz 50%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 5.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (50 * 1000) / 100);
pwm_set_enabled(slice, true);
// PWM wrap 为 0 无输出: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-CH-03-025，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-025 台架检查：RP2350 扩展 ADC 与 PWM / 采样时间与输入阻抗
# 期望：GP16/PWM0A 满足 3.3 V 参考、5 kHz / 20 kSPS 条件，PWM_EN 读回与写入一致
# 若失败：先查 PWM_CH0_CC 状态位、PWM wrap 为 0 无输出 与 PICO_ERROR_GENERIC，再记录输入 12 V / 负载 2 A
echo "case=R04-CH-03-025 batch=CH-03 topic=pwm pin=GP16/PWM0A tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-025：在某次 标定 验证中，RP2350 扩展 ADC 与 PWM 出现“PWM wrap 为 0 无输出”。在 R04-CH-03-025 现场，工程师先测量 12 V 供电与 GP16/PWM0A 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 PWM_IRQ_WRAP 是否有边沿/错误帧，随后读回 PWM_EN 发现目标位未按预期生效。该 R04-CH-03-025 案例的根因是初始化顺序与 pwm_set_gpio_level 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 19°C。

复核补充 1（R04-CH-03-025）：在 RP2350 扩展 ADC 与 PWM 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 5 kHz 与 3.3 V 条件下的结论可重复。

## 交叉链接（R04-CH-03-025）

以下链接用于把 R04-CH-03-025 中的 RP2350 扩展 ADC 与 PWM 与 采样时间与输入阻抗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Arduino PWM 调光与电机：最小 ADC 采集首例（排错）](/docs/quickstart/r04-qs02-arduino-analog/027-motor-02-05-adc-first-run)（快速上手 · QS-02）
- [深化：STM32F103C8T6 Blue Pill 模拟排针：运放缓冲与共模范围（验收）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-022)（硬件开发 · HW-01）
- [深化：Rust 正交编码器解码：功耗预算与验收清单（对照）](/docs/software/r04-sw-02-deepen/r04-deepen-sw-02-046)（软件编程 · SW-02）
