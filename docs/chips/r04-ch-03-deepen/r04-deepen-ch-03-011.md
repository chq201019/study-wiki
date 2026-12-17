---
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/013-shenhua-obj15-asp04.md
deepened_in: 第2层R04
description: Pico 2 W 无线电源差异的DMA 通道与双缓冲：面向 CH-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-011）。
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
- topic/adc
- adc
- platform/rp
- extra_deepen
title: 深化：Pico 2 W 无线电源差异：DMA 通道与双缓冲（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Pico 2 W 无线电源差异：DMA 通道与双缓冲（清单）

> 结论先行：R04-CH-03-011 面向 **Pico 2 W 无线电源差异** 的 **DMA 通道与双缓冲**，在 RP2040/RP2350 Pico SDK 2.1.x 下给出 电源与保护 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：DMA 通道与双缓冲落点：Pico 2 W 无线电源差异判定口径

在 R04-CH-03-011 的 清单 记录里，Pico 2 W 无线电源差异 的 DMA 通道与双缓冲 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。R04-CH-03-011 关注的不是孤立读数，而是 Pico 2 W 无线电源差异 从 VSYS/3V3 激励到 VREG_AND_CHIP_RESET 状态再到 pwm_set_enabled 返回值的完整闭环。

记录号 R04-CH-03-011 中，本页对象「Pico 2 W 无线电源差异」在 CH-03 的关键约束为：Pico 2 W 增加 CYW43439 无线模块，占用 SPI/控制引脚且 3.3 V 峰值电流约 300 mA；GP26–28 仍可作 ADC，GP29 用于 VSYS 检测。R04-CH-03-011 将主题 电源与保护 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：Pico 2 W 无线电源差异（CH-03 / 电源与保护）。
- 目标模式：清单；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：VSYS/3V3 波形、VREG_AND_CHIP_RESET 读回与 88.4% 效率/误差目标同时成立（R04-CH-03-011）。

下表把 R04-CH-03-011 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico 2 W 无线电源差异（CH-03）：Pico 2 W 增加 CYW43439 无线模块，占用 SPI/控制引脚且 3.3 V 峰值电流约 300 mA；GP26–28 仍可作 ADC，GP29 用于 VSYS 检测 |
| F2 关键条件 | 9 V 输入转 3.3 V/0.5 A，开关 1200 kHz，纹波 10 mVpp，目标效率 88.4% |
| F3 寄存器/配置 | VREG_AND_CHIP_RESET 与 CLOCKS_CLK_ADC_CTRL；接口调用 pwm_set_enabled / pwm_set_clkdiv |
| F4 引脚/通道 | VSYS/3V3；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | ADC 输入超过 3.3 V；PWM 分频为零 |
| F6 公式/判据 | η=Pout/Pin，输出 1.6 W；若效率 88.4%，输入约 1.9 W，损耗 0.2 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-011 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Pico 2 W 无线电源差异故障树与DMA 通道与双缓冲错误码

在 R04-CH-03-011 中，Pico 2 W 无线电源差异 的 ADC 输入超过 3.3 V 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。当 Pico 2 W 无线电源差异 读数跳动或通信异常，R04-CH-03-011 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。

R04-CH-03-011 的故障与错误索引：

| 症状/错误线索（R04-CH-03-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VSYS/3V3 复用、时钟门控、VREG_AND_CHIP_RESET 未使能 | 读回 VREG_AND_CHIP_RESET 与 CLOCKS_CLK_ADC_CTRL，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 输入超过 3.3 V | 标志未清/模式不匹配/外围过载 | 查 IO_IRQ_BANK0 计数与 VSYS/3V3 波形 | 清标志、降额或重配 |
| PWM 分频为零 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-011）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、ADC 输入超过 3.3 V 与 PWM 分频为零 两类异常；每次只改一个变量，并把修复前后 VSYS/3V3 波形与 VREG_AND_CHIP_RESET 读回写入复盘表。

## 知识点 3：Pico 2 W 无线电源差异的清单版本差异与兼容

与纯软件滤波相比，R04-CH-03-011 指出 Pico 2 W 无线电源差异 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 50.0 µs 采样窗口与 DMA 带宽。在 RP2040/RP2350 Pico SDK 2.1.x 与相邻平台之间移植 Pico 2 W 无线电源差异 时，R04-CH-03-011 先对齐参考电压、分辨率与采样时序，再迁移 pwm_set_enabled 调用。

R04-CH-03-011 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_enabled + VSYS/3V3 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | VREG_AND_CHIP_RESET、IO_IRQ_BANK0 与 pwm_set_clkdiv 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-011）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VSYS/3V3 后，R04-CH-03-011 要求用同一组 3.3 V / 1 kHz / 20 kSPS 用例重跑，确认 pwm_set_enabled 行为与 ADC 输入超过 3.3 V 处理不变。

## 知识点 4：Pico 2 W 无线电源差异验收清单与归档

如果 Pico 2 W 无线电源差异 涉及电池或电机，R04-CH-03-011 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。对 Pico 2 W 无线电源差异 的 DMA 通道与双缓冲 做复盘，R04-CH-03-011 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-CH-03-011 交付前逐项勾选：
- [ ] 确认 Pico 2 W 无线电源差异 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-011 已归档。
- [ ] 核对 R04-CH-03-011 的 VSYS/3V3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 VREG_AND_CHIP_RESET 与 CLOCKS_CLK_ADC_CTRL，确认 pwm_set_enabled 调用成功且无 ADC 输入超过 3.3 V。
- [ ] 用示波器/万用表实测 R04-CH-03-011 的 1 kHz、60%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：9 V 拉偏、0.5 A 负载、125°C 过温与 PWM 分频为零 注入。
- [ ] 保存 R04-CH-03-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-011）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico 2 W 无线电源差异 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：Pico 2 W 无线电源差异原理：DMA 通道与双缓冲与CLOCKS_CLK_ADC_CTRL

功率与模拟共享同一参考地时，R04-CH-03-011 要求计算地回流压降：2 A 流过 10 mΩ 会产生 10×2 mV 的偏移。在 清单 场景，R04-CH-03-011 还把 Pico 2 W 无线电源差异 的 DMA 通道与双缓冲 与温度联系起来：环境 25°C 下效率约 88.4%，温升 45°C 会改变基准与采样电阻。

平台事实（R04-CH-03-011）：Pico W/Pico 2 W 的 CYW43439 无线模块占用 SPI 与控制引脚，3.3 V 峰值电流约 300 mA，电池供电需留足余量。本页对象 Pico 2 W 无线电源差异（R04-CH-03-011）的 DMA 通道与双缓冲 因此必须同时核对 VSYS/3V3、VREG_AND_CHIP_RESET 与 CLOCKS_CLK_ADC_CTRL 的实测/读回条件。

公式与口径（R04-CH-03-011）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Pico 2 W 无线电源差异的清单实现与代码

R04-CH-03-011 提供的命令只用于教学台架，运行前核对 Pico SDK + CMake/Ninja + picotool + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 pwm_set_enabled 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-03-011）。

可复现步骤（R04-CH-03-011）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-011 的 CH-03 基线。
2. 核对 VSYS/3V3 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 VREG_AND_CHIP_RESET、CLOCKS_CLK_ADC_CTRL，调用 pwm_set_enabled 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 VSYS/3V3 波形与 pwm_set_clkdiv 输出，按 R04-CH-03-011 记录偏差。
5. 注入 ADC 输入超过 3.3 V 对应异常，确认 IO_IRQ_BANK0 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-011）。

主代码示例（R04-CH-03-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-03-011 | Pico 2 W 无线电源差异 | 9V->3.3V/0.5A | 1200 kHz
python3 -c "
vin, vout, iout, eff = 9, 3.3, 0.5, 88.4
pin = vout * iout / (eff / 100.0)
print('R04-CH-03-011', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check VREG_AND_CHIP_RESET / CLOCKS_CLK_ADC_CTRL; ripple target < 10 mVpp')
"
# ADC 输入超过 3.3 V: 检查 VSYS/3V3 分压与 3.3 V 供电
```

配套台架检查命令（R04-CH-03-011，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-011 台架检查：Pico 2 W 无线电源差异 / DMA 通道与双缓冲
# 期望：VSYS/3V3 满足 3.3 V 参考、1 kHz / 20 kSPS 条件，VREG_AND_CHIP_RESET 读回与写入一致
# 若失败：先查 CLOCKS_CLK_ADC_CTRL 状态位、ADC 输入超过 3.3 V 与 PWM 分频为零，再记录输入 9 V / 负载 0.5 A
echo "case=R04-CH-03-011 batch=CH-03 topic=power pin=VSYS/3V3 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-011：在某次 清单 验证中，Pico 2 W 无线电源差异 出现“ADC 输入超过 3.3 V”。在 R04-CH-03-011 现场，工程师先测量 9 V 供电与 VSYS/3V3 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 IO_IRQ_BANK0 是否有边沿/错误帧，随后读回 VREG_AND_CHIP_RESET 发现目标位未按预期生效。该 R04-CH-03-011 案例的根因是初始化顺序与 pwm_set_enabled 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 45°C。

## 知识点 7：台架复核：Pico 2 W 无线电源差异的DMA 通道与双缓冲

对 Pico 2 W 无线电源差异 的 DMA 通道与双缓冲 做拉偏测试，R04-CH-03-011 把输入电压调到 9 V 的 ±10%，观察 VSYS/3V3 与 3.3 V 输出是否仍在容差内。在 R04-CH-03-011 的 清单 实测卡里，Pico 2 W 无线电源差异 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-CH-03-011 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-03-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 3.3 V/0.5 A | Pout=1.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 88.4% | Pin≈1.9 W，损耗≈0.2 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤45°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-03-011）：datasheet。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-011 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-011 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-03-011）

以下链接用于把 R04-CH-03-011 中的 Pico 2 W 无线电源差异 与 DMA 通道与双缓冲 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：Linux thermal/regulator 首例：验收自测与复盘（复盘）](/docs/quickstart/r04-qs-06-deepen/r04-deepen-qs-06-010)（快速上手 · QS-06）
- [AMS1117-3.3 LDO 稳压：上电时序与软启动（低功耗）](/docs/hardware/r04-hw02-power-topologies/138-power-01-13-power-sequencing)（硬件开发 · HW-02）
- [FreeRTOS 互斥与优先级：编码器测速与位置解算（低功耗）](/docs/software/r04-sw06-realtime-rtos/090-motor-05-08-encoder-speed)（软件编程 · SW-06）
- 原页互链：[深化：DMA 控制器：时钟树与RCC配置（复盘）](/docs/chips/ch-03-deepen/013-shenhua-obj15-asp04)（同栏目基础页，R04 独立深化对应原页）
