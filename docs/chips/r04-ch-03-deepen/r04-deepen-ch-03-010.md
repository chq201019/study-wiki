---
category: chips
description: Pico 2 W 无线电源差异的采样时间与输入阻抗：面向 CH-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- chips
- ch-03
- 模拟电源电机电池
- topic/power
- power
- topic/adc
- adc
- platform/rp
- extra_deepen
title: 深化：Pico 2 W 无线电源差异：采样时间与输入阻抗
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico 2 W 无线电源差异：采样时间与输入阻抗

> 先看结论：Pico 2 W 无线电源差异在基础场景下做采样时间与输入阻抗，关键不是单次读数，而是 PWM_EN、GP29/ADC3 与 ADC_IRQ_FIFO 三者同时可复现。

## 知识点 1：Pico 2 W 无线电源差异：基础场景下的采样时间与输入阻抗结论

开始 Pico 2 W 无线电源差异的采样时间与输入阻抗之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。在中，Pico 2 W 无线电源差异的采样时间与输入阻抗被量化成可测指标：3.3 V 参考、10 kHz 开关频率与 30 mV 级纹波预算。

记录号中，本页对象「Pico 2 W 无线电源差异」在 CH-03 的关键约束为：Pico 2 W 增加 CYW43439 无线模块，占用 SPI/控制引脚且 3.3 V 峰值电流约 300 mA；GP26–28 仍可作 ADC，GP29 用于 VSYS 检测。将主题电源与保护与基础模式绑定，所有结论都带适用条件。

- 适用对象：Pico 2 W 无线电源差异（CH-03 / 电源与保护）。
- 目标模式：基础；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP29/ADC3 波形、PWM_EN 读回与 93.9% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico 2 W 无线电源差异（CH-03）：Pico 2 W 增加 CYW43439 无线模块，占用 SPI/控制引脚且 3.3 V 峰值电流约 300 mA；GP26–28 仍可作 ADC，GP29 用于 VSYS 检测 |
| F2 关键条件 | 9 V 输入转 1.8 V/5 A，开关 500 kHz，纹波 30 mVpp，目标效率 93.9% |
| F3 寄存器/配置 | PWM_EN 与 CLOCKS_CLK_ADC_DIV；接口调用 pwm_set_clkdiv / adc_set_clkdiv |
| F4 引脚/通道 | GP29/ADC3；中断/事件 ADC_IRQ_FIFO |
| F5 异常与边界 | PWM wrap 为 0 无输出；DMA 缓冲未对齐 |
| F6 公式/判据 | η=Pout/Pin，输出 9.0 W；若效率 93.9%，输入约 9.6 W，损耗 0.6 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Pico 2 W 无线电源差异与相邻方案的对照

在中比较 Pico 2 W 无线电源差异的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在的兼容矩阵中，Pico 2 W 无线电源差异的寄存器位域、ADC_IRQ_FIFO 语义与 adc_set_clkdiv 返回码是迁移时最容易出错的三处。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_clkdiv + GP29/ADC3 | Pico SDK + CMake/Ninja + picotool + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_EN、ADC_IRQ_FIFO 与 adc_set_clkdiv 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP29/ADC3 后，要求用同一组 3.3 V / 10 kHz / 2 kSPS 用例重跑，确认 pwm_set_clkdiv 行为与 PWM wrap 为 0 无输出处理不变。

## 知识点 3：Pico 2 W 无线电源差异验收清单与归档

在的 sign-off 清单里，任何未解释的 DMA 缓冲未对齐日志、未关闭的警告或临时跳线都不得进入下一阶段。完成 Pico 2 W 无线电源差异的采样时间与输入阻抗后，复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

 交付前逐项勾选：
- [ ] 确认 Pico 2 W 无线电源差异型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号已归档。
- [ ] 核对的 GP29/ADC3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_EN 与 CLOCKS_CLK_ADC_DIV，确认 pwm_set_clkdiv 调用成功且无 PWM wrap 为 0 无输出。
- [ ] 用示波器/万用表实测的 10 kHz、40%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成基础边界测试：9 V 拉偏、5 A 负载、100°C 过温与 DMA 缓冲未对齐注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico 2 W 无线电源差异的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：Pico 2 W 无线电源差异原理：采样时间与输入阻抗与CLOCKS_CLK_ADC_DIV

Pico W/Pico 2 W 的 CYW43439 无线模块占用 SPI 与控制引脚，3.3 V 峰值电流约 300 mA，电池供电需留足余量；因此在中检查 Pico 2 W 无线电源差异时，GP29/ADC3 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。在基础场景，还把 Pico 2 W 无线电源差异的采样时间与输入阻抗与温度联系起来：环境 25°C 下效率约 93.9%，温升 54°C 会改变基准与采样电阻。

平台事实：Pico W/Pico 2 W 的 CYW43439 无线模块占用 SPI 与控制引脚，3.3 V 峰值电流约 300 mA，电池供电需留足余量。本页对象 Pico 2 W 无线电源差异的采样时间与输入阻抗因此必须同时核对 GP29/ADC3、PWM_EN 与 CLOCKS_CLK_ADC_DIV 的实测/读回条件。

公式与口径：电源与保护的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：从PWM_EN到pwm_set_clkdiv：Pico 2 W 无线电源差异配置

代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 pwm_set_clkdiv 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑。面向 Pico 2 W 无线电源差异的采样时间与输入阻抗，按以下基础步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录的 CH-03 基线。
2. 核对 GP29/ADC3 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_EN、CLOCKS_CLK_ADC_DIV，调用 pwm_set_clkdiv 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 GP29/ADC3 波形与 adc_set_clkdiv 输出，按记录偏差。
5. 注入 PWM wrap 为 0 无输出对应异常，确认 ADC_IRQ_FIFO 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#  | Pico 2 W 无线电源差异 | 9V->1.8V/5A | 500 kHz
python3 -c "
vin, vout, iout, eff = 9, 1.8, 5, 93.9
pin = vout * iout / (eff / 100.0)
print('', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check PWM_EN / CLOCKS_CLK_ADC_DIV; ripple target < 30 mVpp')
"
# PWM wrap 为 0 无输出: 检查 GP29/ADC3 分压与 3.3 V 供电
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：Pico 2 W 无线电源差异 / 采样时间与输入阻抗
# 期望：GP29/ADC3 满足 3.3 V 参考、10 kHz / 2 kSPS 条件，PWM_EN 读回与写入一致
# 若失败：先查 CLOCKS_CLK_ADC_DIV 状态位、PWM wrap 为 0 无输出 与 DMA 缓冲未对齐，再记录输入 9 V / 负载 5 A
echo "case= batch=CH-03 topic=power pin=GP29/ADC3 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录：在某次基础验证中，Pico 2 W 无线电源差异出现“PWM wrap 为 0 无输出”。在现场，工程师先测量 9 V 供电与 GP29/ADC3 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器观察 ADC_IRQ_FIFO 是否有边沿/错误帧，随后读回 PWM_EN 发现目标位未按预期生效。该案例的根因是初始化顺序与 pwm_set_clkdiv 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 54°C。

## 知识点 6：Pico 2 W 无线电源差异的采样时间与输入阻抗数据表与误差

 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。检查 Pico 2 W 无线电源差异的采样时间与输入阻抗时，用电流探头测 2 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。

 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 1.8 V/5 A | Pout=9.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 93.9% | Pin≈9.6 W，损耗≈0.6 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤54°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明：calculated。本页表格中的期望值按 CH-03 对象说明与公式计算，在中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：Pico 2 W 无线电源差异：故障定位与保护动作

如果 Pico 2 W 无线电源差异出现 PWM wrap 为 0 无输出，建议先保存 CLOCKS_CLK_ADC_DIV 状态与 GP29/ADC3 波形，再用最小配置复现以隔离外围电路。在中，Pico 2 W 无线电源差异的 PWM wrap 为 0 无输出通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP29/ADC3 复用、时钟门控、PWM_EN 未使能 | 读回 PWM_EN 与 CLOCKS_CLK_ADC_DIV，量供电 9 V | 按初始化顺序修复并回归 |
| PWM wrap 为 0 无输出 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_FIFO 计数与 GP29/ADC3 波形 | 清标志、降额或重配 |
| DMA 缓冲未对齐 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、1.8 V 负载 5 A、环境 25°C 至 100°C、PWM wrap 为 0 无输出与 DMA 缓冲未对齐两类异常；每次只改一个变量，并把修复前后 GP29/ADC3 波形与 PWM_EN 读回写入复盘表。

## 交叉链接

以下链接用于把中的 Pico 2 W 无线电源差异与采样时间与输入阻抗放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Arduino Uno ADC 读电位器：离线环境与依赖固定（复盘）](/docs/quickstart/r04-qs02-arduino-analog/012-adc-01-18-offline-deps)（快速上手 · QS-02）
- [电源纹波测量：测量与验证方法（清单）](/docs/hardware/hw-10-deepen/007-shenhua-obj08-asp14)（硬件开发 · HW-10）
- [22 面向对象进阶：继承](/docs/software/python-basics/22-inherit)（软件编程 · SW-08）
- 原页互链：[定时器与 PWM：DMA与数据搬运（对照）](/docs/chips/ch-03-deepen/005-shenhua-obj16-asp09)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[Pico 电源管理与温度：跨系列移植对照（边界与异常）](./r04-deepen-ch-03-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Pico 2 W 无线电源差异：DMA 通道与双缓冲（清单）](./r04-deepen-ch-03-011.md)
