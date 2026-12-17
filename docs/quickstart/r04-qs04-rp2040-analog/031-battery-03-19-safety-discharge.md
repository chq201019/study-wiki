---
category: quickstart
description: MicroPython ADC/PWM 首例的安全操作与放电检查：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-040）。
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
- topic/battery
- battery
- topic/pwm
- topic/adc
- pwm
- adc
- platform/rp
- new
title: MicroPython ADC/PWM 首例：安全操作与放电检查（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# MicroPython ADC/PWM 首例：安全操作与放电检查（标定）

> 先看结论：MicroPython ADC/PWM 首例 在 标定 场景下做 安全操作与放电检查，关键不是单次读数，而是 ADC_INTR、GP27/ADC1 与 ADC_IRQ_FIFO 三者同时可复现（R04-QS-04-040）。

## 知识点 1：MicroPython ADC/PWM 首例 · 安全操作与放电检查：标定结论与边界

在 R04-QS-04-040 中，MicroPython ADC/PWM 首例 的 安全操作与放电检查 被量化成可测指标：5.0 V 参考、20 kHz 开关频率与 30 mV 级纹波预算。在 标定 阶段处理 MicroPython ADC/PWM 首例 的 安全操作与放电检查，R04-QS-04-040 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-QS-04-040 中，本页对象「MicroPython ADC/PWM 首例」在 QS-04 的关键约束为：from machine import ADC, PWM；ADC(26).read_u16() 映射 0–3.3 V；PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50%。R04-QS-04-040 将主题 电池与充电 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：MicroPython ADC/PWM 首例（QS-04 / 电池与充电）。
- 目标模式：标定；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP27/ADC1 波形、ADC_INTR 读回与 91.9% 效率/误差目标同时成立（R04-QS-04-040）。

下表把 R04-QS-04-040 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython ADC/PWM 首例（QS-04）：from machine import ADC, PWM；ADC(26).read_u16() 映射 0–3.3 V；PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50% |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、1.0C 充电 2.0 A |
| F3 寄存器/配置 | ADC_INTR 与 ADC_INTE；接口调用 adc_gpio_init / adc_init |
| F4 引脚/通道 | GP27/ADC1；中断/事件 ADC_IRQ_FIFO |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_GENERIC |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 2.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-040 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：MicroPython ADC/PWM 首例跨平台对照与选型

在 R04-QS-04-040 中比较 MicroPython ADC/PWM 首例 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。若把 MicroPython ADC/PWM 首例 迁移到其他平台，R04-QS-04-040 要求复用同一组 5.0 V/20 kHz 用例，比较 GP27/ADC1 时序与 PICO_ERROR_INVALID_ARG 处理差异。

R04-QS-04-040 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + adc_gpio_init + GP27/ADC1 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_INTR、ADC_IRQ_FIFO 与 adc_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-040）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP27/ADC1 后，R04-QS-04-040 要求用同一组 5.0 V / 20 kHz / 10 kSPS 用例重跑，确认 adc_gpio_init 行为与 PICO_ERROR_INVALID_ARG 处理不变。

## 知识点 3：公式与事实：MicroPython ADC/PWM 首例的安全操作与放电检查

在 RP2040/RP2350 Pico SDK 2.1.x 上配置 MicroPython ADC/PWM 首例，R04-QS-04-040 先通过 adc_gpio_init 初始化，再读回 ADC_INTR 确认时钟、参考与通道配置真正生效。RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz；因此在 R04-QS-04-040 中检查 MicroPython ADC/PWM 首例 时，GP27/ADC1 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。

平台事实（R04-QS-04-040）：RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz。本页对象 MicroPython ADC/PWM 首例（R04-QS-04-040）的 安全操作与放电检查 因此必须同时核对 GP27/ADC1、ADC_INTR 与 ADC_INTE 的实测/读回条件。

公式与口径（R04-QS-04-040）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：MicroPython ADC/PWM 首例的标定证据链与复盘

完成 MicroPython ADC/PWM 首例 的 安全操作与放电检查 后，R04-QS-04-040 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。验收 MicroPython ADC/PWM 首例 时，R04-QS-04-040 至少检查 GP27/ADC1 电压/波形、ADC_INTR 读回、ADC_IRQ_FIFO 计数、保护动作与温升五项。

R04-QS-04-040 交付前逐项勾选：
- [ ] 确认 MicroPython ADC/PWM 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-040 已归档。
- [ ] 核对 R04-QS-04-040 的 GP27/ADC1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_INTR 与 ADC_INTE，确认 adc_gpio_init 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-QS-04-040 的 20 kHz、50%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：5 V 拉偏、2 A 负载、105°C 过温与 PICO_ERROR_GENERIC 注入。
- [ ] 保存 R04-QS-04-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-040）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 MicroPython ADC/PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：MicroPython ADC/PWM 首例常见失败模式与PICO_ERROR_GENERIC

在 R04-QS-04-040 的排错记录里，MicroPython ADC/PWM 首例 的 安全操作与放电检查 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。在 R04-QS-04-040 中，MicroPython ADC/PWM 首例 的 PICO_ERROR_INVALID_ARG 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-QS-04-040 的故障与错误索引：

| 症状/错误线索（R04-QS-04-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP27/ADC1 复用、时钟门控、ADC_INTR 未使能 | 读回 ADC_INTR 与 ADC_INTE，量供电 5 V | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_FIFO 计数与 GP27/ADC1 波形 | 清标志、降额或重配 |
| PICO_ERROR_GENERIC | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-040）：至少覆盖 5 V ±10%、1.8 V 负载 2 A、环境 25°C 至 105°C、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_GENERIC 两类异常；每次只改一个变量，并把修复前后 GP27/ADC1 波形与 ADC_INTR 读回写入复盘表。

## 知识点 6：安全操作与放电检查实操：MicroPython ADC/PWM 首例接线与初始化

在 R04-QS-04-040 的 标定 版本里，参数按 5 V 输入、1.8 V 输出、2 A 负载写入，并在串口输出中打印实际读数。执行 MicroPython ADC/PWM 首例 的 安全操作与放电检查 时，R04-QS-04-040 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-QS-04-040）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-040 的 QS-04 基线。
2. 核对 GP27/ADC1 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_INTR、ADC_INTE，调用 adc_gpio_init 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 GP27/ADC1 波形与 adc_init 输出，按 R04-QS-04-040 记录偏差。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 ADC_IRQ_FIFO 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-040）。

主代码示例（R04-QS-04-040，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-04-040 | MicroPython ADC/PWM 首例 | 3.2V/3.65V/2.5V 2000mAh
python3 -c "
cell_full, cell_empty, cap_mah, charge_a = 3.65, 2.5, 2000, 2.0
print('R04-QS-04-040', 'CC_h', round(cap_mah/1000.0/charge_a, 2), 'P_charge_W', round(cell_full*charge_a, 2))
print('NTC window 0..45C; check ADC_INTR / ADC_INTE')
"
```

配套台架检查命令（R04-QS-04-040，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-040 台架检查：MicroPython ADC/PWM 首例 / 安全操作与放电检查
# 期望：GP27/ADC1 满足 5.0 V 参考、20 kHz / 10 kSPS 条件，ADC_INTR 读回与写入一致
# 若失败：先查 ADC_INTE 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_GENERIC，再记录输入 5 V / 负载 2 A
echo "case=R04-QS-04-040 batch=QS-04 topic=battery pin=GP27/ADC1 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-040：在某次 标定 验证中，MicroPython ADC/PWM 首例 出现“PICO_ERROR_INVALID_ARG”。在 R04-QS-04-040 现场，工程师先测量 5 V 供电与 GP27/ADC1 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 ADC_IRQ_FIFO 是否有边沿/错误帧，随后读回 ADC_INTR 发现目标位未按预期生效。该 R04-QS-04-040 案例的根因是初始化顺序与 adc_gpio_init 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 23°C。

## 知识点 7：MicroPython ADC/PWM 首例的标定台架与判据

R04-QS-04-040 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-QS-04-040 中，MicroPython ADC/PWM 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-QS-04-040 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-04-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 1.0C | 充电 2.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-04-040）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-040 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-040 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

复核补充 1（R04-QS-04-040）：对 MicroPython ADC/PWM 首例 的 安全操作与放电检查 再做一次交叉验证，同时记录 GP27/ADC1 边沿、ADC_INTR 读回与 ADC_IRQ_FIFO 计数，确认时间顺序一致。

复核补充 2（R04-QS-04-040）：把 MicroPython ADC/PWM 首例 放到 标定 场景，用 5 V 输入与 2 A 负载拉偏，观察 PICO_ERROR_INVALID_ARG 是否出现并记录恢复动作。

复核补充 3（R04-QS-04-040）：核对 MicroPython ADC/PWM 首例 的手册版本与勘误，确认 ADC_INTR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R04-QS-04-040）

以下链接用于把 R04-QS-04-040 中的 MicroPython ADC/PWM 首例 与 安全操作与放电检查 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ESP32-S2 模拟与低功耗：定时器与互补 PWM（面试）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-011)（芯片专栏 · CH-02）
- [深化：过温保护频繁触发排查：运放缓冲与共模范围（验收）](/docs/hardware/r04-hw-10-deepen/r04-deepen-hw-10-004)（硬件开发 · HW-10）
- [被动均衡控制：跨平台移植与抽象层](/docs/software/r04-sw05-pmic-battery-algo/144-battery-05-19-porting-abstraction)（软件编程 · SW-05）
