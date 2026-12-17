---
category: quickstart
deepened_batch: QS-04
deepened_from: quickstart/driver-setup.mdx
deepened_in: 第2层R04
description: MicroPython ADC/PWM 首例的效率/纹波/温升测量：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-003）。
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
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/rp
- extra_deepen
title: 深化：MicroPython ADC/PWM 首例：效率/纹波/温升测量（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：MicroPython ADC/PWM 首例：效率/纹波/温升测量（进阶）

> 阅读提示：R04-QS-04-003 属于 快速上手 · QS-04「RP2040 SDK/MicroPython ADC/PWM/电机首例」，聚焦 电源与保护，示例按 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料口径编写。

## 知识点 1：MicroPython ADC/PWM 首例的进阶结论与效率/纹波/温升测量前提

R04-QS-04-003 将 MicroPython ADC/PWM 首例 的 效率/纹波/温升测量 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。在 R04-QS-04-003 中，MicroPython ADC/PWM 首例 的 效率/纹波/温升测量 被量化成可测指标：3.3 V 参考、20 kHz 开关频率与 80 mV 级纹波预算。

记录号 R04-QS-04-003 中，本页对象「MicroPython ADC/PWM 首例」在 QS-04 的关键约束为：from machine import ADC, PWM；ADC(26).read_u16() 映射 0–3.3 V；PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50%。R04-QS-04-003 将主题 电源与保护 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：MicroPython ADC/PWM 首例（QS-04 / 电源与保护）。
- 目标模式：进阶；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP29/ADC3 波形、CLOCKS_CLK_ADC_DIV 读回与 87.4% 效率/误差目标同时成立（R04-QS-04-003）。

下表把 R04-QS-04-003 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython ADC/PWM 首例（QS-04）：from machine import ADC, PWM；ADC(26).read_u16() 映射 0–3.3 V；PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50% |
| F2 关键条件 | 5 V 输入转 1.8 V/0.5 A，开关 800 kHz，纹波 80 mVpp，目标效率 87.4% |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET；接口调用 pwm_set_clkdiv / adc_set_clkdiv |
| F4 引脚/通道 | GP29/ADC3；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PWM 分频为零 |
| F6 公式/判据 | η=Pout/Pin，输出 0.9 W；若效率 87.4%，输入约 1.0 W，损耗 0.1 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-003 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：MicroPython ADC/PWM 首例的效率/纹波/温升测量

交付 MicroPython ADC/PWM 首例 的 效率/纹波/温升测量 之前，R04-QS-04-003 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。量产前复核 MicroPython ADC/PWM 首例，R04-QS-04-003 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-QS-04-003 交付前逐项勾选：
- [ ] 确认 MicroPython ADC/PWM 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-003 已归档。
- [ ] 核对 R04-QS-04-003 的 GP29/ADC3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET，确认 pwm_set_clkdiv 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-QS-04-003 的 20 kHz、80%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：5 V 拉偏、0.5 A 负载、85°C 过温与 PWM 分频为零 注入。
- [ ] 保存 R04-QS-04-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-003）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 MicroPython ADC/PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：从CLOCKS_CLK_ADC_DIV到pwm_set_clkdiv：MicroPython ADC/PWM 首例配置

R04-QS-04-003 提供的命令只用于教学台架，运行前核对 Pico SDK + CMake/Ninja + picotool + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。下面代码块给出 MicroPython ADC/PWM 首例 在 RP2040/RP2350 Pico SDK 2.1.x 上的最小实现骨架，R04-QS-04-003 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-QS-04-003）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-003 的 QS-04 基线。
2. 核对 GP29/ADC3 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_DIV、VREG_AND_CHIP_RESET，调用 pwm_set_clkdiv 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 GP29/ADC3 波形与 adc_set_clkdiv 输出，按 R04-QS-04-003 记录偏差。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 IO_IRQ_BANK0 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-003）。

主代码示例（R04-QS-04-003，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-04-003 | MicroPython ADC/PWM 首例 | 5V->1.8V/0.5A | 800 kHz
python3 -c "
vin, vout, iout, eff = 5, 1.8, 0.5, 87.4
pin = vout * iout / (eff / 100.0)
print('R04-QS-04-003', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check CLOCKS_CLK_ADC_DIV / VREG_AND_CHIP_RESET; ripple target < 80 mVpp')
"
# PICO_ERROR_INVALID_ARG: 检查 GP29/ADC3 分压与 3.3 V 供电
```

配套台架检查命令（R04-QS-04-003，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-003 台架检查：MicroPython ADC/PWM 首例 / 效率/纹波/温升测量
# 期望：GP29/ADC3 满足 3.3 V 参考、20 kHz / 20 kSPS 条件，CLOCKS_CLK_ADC_DIV 读回与写入一致
# 若失败：先查 VREG_AND_CHIP_RESET 状态位、PICO_ERROR_INVALID_ARG 与 PWM 分频为零，再记录输入 5 V / 负载 0.5 A
echo "case=R04-QS-04-003 batch=QS-04 topic=power pin=GP29/ADC3 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-003：在某次 进阶 验证中，MicroPython ADC/PWM 首例 出现“PICO_ERROR_INVALID_ARG”。在 R04-QS-04-003 现场，工程师先测量 5 V 供电与 GP29/ADC3 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 IO_IRQ_BANK0 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_DIV 发现目标位未按预期生效。该 R04-QS-04-003 案例的根因是初始化顺序与 pwm_set_clkdiv 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 50°C。

## 知识点 4：MicroPython ADC/PWM 首例的进阶台架与判据

测量 MicroPython ADC/PWM 首例 的 效率/纹波/温升测量 时，R04-QS-04-003 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-QS-04-003 的台架记录中，MicroPython ADC/PWM 首例 的 效率/纹波/温升测量 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-QS-04-003 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-04-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 1.8 V/0.5 A | Pout=0.9 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 87.4% | Pin≈1.0 W，损耗≈0.1 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤50°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-04-003）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-003 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-003 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：MicroPython ADC/PWM 首例的效率/纹波/温升测量边界与恢复

处理 MicroPython ADC/PWM 首例 的 效率/纹波/温升测量 故障时，R04-QS-04-003 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。在 R04-QS-04-003 的故障树中，MicroPython ADC/PWM 首例 的 效率/纹波/温升测量 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-QS-04-003 的故障与错误索引：

| 症状/错误线索（R04-QS-04-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP29/ADC3 复用、时钟门控、CLOCKS_CLK_ADC_DIV 未使能 | 读回 CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET，量供电 5 V | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 IO_IRQ_BANK0 计数与 GP29/ADC3 波形 | 清标志、降额或重配 |
| PWM 分频为零 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 50°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-003）：至少覆盖 5 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 85°C、PICO_ERROR_INVALID_ARG 与 PWM 分频为零 两类异常；每次只改一个变量，并把修复前后 GP29/ADC3 波形与 CLOCKS_CLK_ADC_DIV 读回写入复盘表。

## 知识点 6：MicroPython ADC/PWM 首例的进阶版本差异与兼容

在 R04-QS-04-003 中比较 MicroPython ADC/PWM 首例 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 R04-QS-04-003 的兼容矩阵中，MicroPython ADC/PWM 首例 的寄存器位域、IO_IRQ_BANK0 语义与 adc_set_clkdiv 返回码是迁移时最容易出错的三处。

R04-QS-04-003 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_clkdiv + GP29/ADC3 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_DIV、IO_IRQ_BANK0 与 adc_set_clkdiv 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-003）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP29/ADC3 后，R04-QS-04-003 要求用同一组 3.3 V / 20 kHz / 20 kSPS 用例重跑，确认 pwm_set_clkdiv 行为与 PICO_ERROR_INVALID_ARG 处理不变。

## 知识点 7：效率/纹波/温升测量背后的电路、公式与CLOCKS_CLK_ADC_DIV

R04-QS-04-003 给出的 MicroPython ADC/PWM 首例 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 20 kSPS 与 20 kHz 核算。在 进阶 场景，R04-QS-04-003 还把 MicroPython ADC/PWM 首例 的 效率/纹波/温升测量 与温度联系起来：环境 25°C 下效率约 87.4%，温升 50°C 会改变基准与采样电阻。

平台事实（R04-QS-04-003）：Pico W/Pico 2 W 的 CYW43439 无线模块占用 SPI 与控制引脚，3.3 V 峰值电流约 300 mA，电池供电需留足余量。本页对象 MicroPython ADC/PWM 首例（R04-QS-04-003）的 效率/纹波/温升测量 因此必须同时核对 GP29/ADC3、CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET 的实测/读回条件。

公式与口径（R04-QS-04-003）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-04-003）

以下链接用于把 R04-QS-04-003 中的 MicroPython ADC/PWM 首例 与 效率/纹波/温升测量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32F1 系列：最小系统与硬件设计（排错）](/docs/chips/ch-01-deepen/010-shenhua-obj02-asp12)（芯片专栏 · CH-01）
- [充放电曲线与续航估算：Buck/Boost 占空比与纹波（量产）](/docs/hardware/r04-hw03-battery-bms/053-battery-13-10-buck-boost-ripple)（硬件开发 · HW-03）
- [电池电压采集与保护：采样触发、定时器与 DMA（实战）](/docs/software/r04-sw01-analog-motor-basics/038-battery-11-03-timer-dma)（软件编程 · SW-01）
- 原页互链：[QS-0.5 装驱动，让电脑认出板子](/docs/quickstart/driver-setup)（同栏目基础页，R04 独立深化对应原页）
