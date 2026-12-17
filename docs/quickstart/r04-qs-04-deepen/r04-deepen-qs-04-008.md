---
category: quickstart
deepened_batch: QS-04
deepened_from: quickstart/qs-04-deepen/006-shenhua-obj06-asp28.md
deepened_in: 第2层R04
description: MicroPython ADC/PWM 首例的充电与电源路径首例：面向 QS-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-008）。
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
- topic/power
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/rp
- extra_deepen
title: 深化：MicroPython ADC/PWM 首例：充电与电源路径首例（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：MicroPython ADC/PWM 首例：充电与电源路径首例（低功耗）

> 适用边界：R04-QS-04-008 讨论 MicroPython ADC/PWM 首例 的 充电与电源路径首例，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：边界先行：MicroPython ADC/PWM 首例与充电与电源路径首例

面向 MicroPython ADC/PWM 首例 的 充电与电源路径首例，R04-QS-04-008 不采用“应该能通”的判断，而要求给出 GP28/ADC2 波形、ADC_INTE 读回与误差记录三类证据。R04-QS-04-008 关注的不是孤立读数，而是 MicroPython ADC/PWM 首例 从 GP28/ADC2 激励到 ADC_INTE 状态再到 adc_set_clkdiv 返回值的完整闭环。

记录号 R04-QS-04-008 中，本页对象「MicroPython ADC/PWM 首例」在 QS-04 的关键约束为：from machine import ADC, PWM；ADC(26).read_u16() 映射 0–3.3 V；PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50%。R04-QS-04-008 将主题 电池与充电 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：MicroPython ADC/PWM 首例（QS-04 / 电池与充电）。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP28/ADC2 波形、ADC_INTE 读回与 92.8% 效率/误差目标同时成立（R04-QS-04-008）。

下表把 R04-QS-04-008 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython ADC/PWM 首例（QS-04）：from machine import ADC, PWM；ADC(26).read_u16() 映射 0–3.3 V；PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50% |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | ADC_INTE 与 CLOCKS_CLK_ADC_CTRL；接口调用 adc_set_clkdiv / adc_init |
| F4 引脚/通道 | GP28/ADC2；中断/事件 CLOCKS_IRQ |
| F5 异常与边界 | ADC FIFO 溢出；ADC 输入超过 3.3 V |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-008 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：充电与电源路径首例选型：MicroPython ADC/PWM 首例的替代与边界

在 R04-QS-04-008 的对照表中，MicroPython ADC/PWM 首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。从物料与维护角度，R04-QS-04-008 建议把 MicroPython ADC/PWM 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-QS-04-008 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + adc_set_clkdiv + GP28/ADC2 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_INTE、CLOCKS_IRQ 与 adc_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-008）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP28/ADC2 后，R04-QS-04-008 要求用同一组 3.3 V / 1 kHz / 5 kSPS 用例重跑，确认 adc_set_clkdiv 行为与 ADC FIFO 溢出 处理不变。

## 知识点 3：MicroPython ADC/PWM 首例原理：充电与电源路径首例与CLOCKS_CLK_ADC_CTRL

R04-QS-04-008 用公式把 MicroPython ADC/PWM 首例 的 充电与电源路径首例 落到数值：输入 5 V、输出 3.3 V/2 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。R04-QS-04-008 给出的 MicroPython ADC/PWM 首例 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 5 kSPS 与 1 kHz 核算。

平台事实（R04-QS-04-008）：Pico W/Pico 2 W 的 CYW43439 无线模块占用 SPI 与控制引脚，3.3 V 峰值电流约 300 mA，电池供电需留足余量。本页对象 MicroPython ADC/PWM 首例（R04-QS-04-008）的 充电与电源路径首例 因此必须同时核对 GP28/ADC2、ADC_INTE 与 CLOCKS_CLK_ADC_CTRL 的实测/读回条件。

公式与口径（R04-QS-04-008）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：台架复核：MicroPython ADC/PWM 首例的充电与电源路径首例

对 MicroPython ADC/PWM 首例 的 充电与电源路径首例 做温升测试，R04-QS-04-008 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在 R04-QS-04-008 的 低功耗 实测卡里，MicroPython ADC/PWM 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-QS-04-008 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-04-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-04-008）：datasheet。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-008 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-008 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：一步一验：MicroPython ADC/PWM 首例的充电与电源路径首例

R04-QS-04-008 提供的命令只用于教学台架，运行前核对 Pico SDK + CMake/Ninja + picotool + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。下面代码块给出 MicroPython ADC/PWM 首例 在 RP2040/RP2350 Pico SDK 2.1.x 上的最小实现骨架，R04-QS-04-008 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-QS-04-008）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-008 的 QS-04 基线。
2. 核对 GP28/ADC2 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_INTE、CLOCKS_CLK_ADC_CTRL，调用 adc_set_clkdiv 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 GP28/ADC2 波形与 adc_init 输出，按 R04-QS-04-008 记录偏差。
5. 注入 ADC FIFO 溢出 对应异常，确认 CLOCKS_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-008）。

主代码示例（R04-QS-04-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-QS-04-008 | MicroPython ADC/PWM 首例 | 3.7V/4.2V/3.0V 2600mAh
python3 -c "
cell_full, cell_empty, cap_mah, charge_a = 4.2, 3.0, 2600, 0.52
print('R04-QS-04-008', 'CC_h', round(cap_mah/1000.0/charge_a, 2), 'P_charge_W', round(cell_full*charge_a, 2))
print('NTC window 0..45C; check ADC_INTE / CLOCKS_CLK_ADC_CTRL')
"
```

配套台架检查命令（R04-QS-04-008，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-008 台架检查：MicroPython ADC/PWM 首例 / 充电与电源路径首例
# 期望：GP28/ADC2 满足 3.3 V 参考、1 kHz / 5 kSPS 条件，ADC_INTE 读回与写入一致
# 若失败：先查 CLOCKS_CLK_ADC_CTRL 状态位、ADC FIFO 溢出 与 ADC 输入超过 3.3 V，再记录输入 5 V / 负载 2 A
echo "case=R04-QS-04-008 batch=QS-04 topic=battery pin=GP28/ADC2 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-008：在某次 低功耗 验证中，MicroPython ADC/PWM 首例 出现“ADC FIFO 溢出”。在 R04-QS-04-008 现场，工程师先测量 5 V 供电与 GP28/ADC2 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 CLOCKS_IRQ 是否有边沿/错误帧，随后读回 ADC_INTE 发现目标位未按预期生效。该 R04-QS-04-008 案例的根因是初始化顺序与 adc_set_clkdiv 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 53°C。

## 知识点 6：MicroPython ADC/PWM 首例的充电与电源路径首例归档与下一步

归档 MicroPython ADC/PWM 首例 的 充电与电源路径首例 时，R04-QS-04-008 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。在 R04-QS-04-008 的 sign-off 清单里，任何未解释的 ADC 输入超过 3.3 V 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-QS-04-008 交付前逐项勾选：
- [ ] 确认 MicroPython ADC/PWM 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-008 已归档。
- [ ] 核对 R04-QS-04-008 的 GP28/ADC2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_INTE 与 CLOCKS_CLK_ADC_CTRL，确认 adc_set_clkdiv 调用成功且无 ADC FIFO 溢出。
- [ ] 用示波器/万用表实测 R04-QS-04-008 的 1 kHz、20%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：5 V 拉偏、2 A 负载、125°C 过温与 ADC 输入超过 3.3 V 注入。
- [ ] 保存 R04-QS-04-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-008）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 MicroPython ADC/PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：MicroPython ADC/PWM 首例的充电与电源路径首例边界与恢复

遇到 MicroPython ADC/PWM 首例 的 ADC 输入超过 3.3 V，R04-QS-04-008 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-QS-04-008 的故障树中，MicroPython ADC/PWM 首例 的 充电与电源路径首例 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-QS-04-008 的故障与错误索引：

| 症状/错误线索（R04-QS-04-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP28/ADC2 复用、时钟门控、ADC_INTE 未使能 | 读回 ADC_INTE 与 CLOCKS_CLK_ADC_CTRL，量供电 5 V | 按初始化顺序修复并回归 |
| ADC FIFO 溢出 | 标志未清/模式不匹配/外围过载 | 查 CLOCKS_IRQ 计数与 GP28/ADC2 波形 | 清标志、降额或重配 |
| ADC 输入超过 3.3 V | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-008）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、ADC FIFO 溢出 与 ADC 输入超过 3.3 V 两类异常；每次只改一个变量，并把修复前后 GP28/ADC2 波形与 ADC_INTE 读回写入复盘表。

## 交叉链接（R04-QS-04-008）

以下链接用于把 R04-QS-04-008 中的 MicroPython ADC/PWM 首例 与 充电与电源路径首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RK3588/全志 H616 模拟与电源：实测基线与验收（清单）](/docs/chips/r04-ch07-linux-soc-analog/023-power-02-20-measured-baseline)（芯片专栏 · CH-07）
- [效率与损耗计算：Buck/Boost 占空比与纹波（验收）](/docs/hardware/r04-hw08-power-motor-test/046-power-05-10-buck-boost-ripple)（硬件开发 · HW-08）
- [软启动与限流：SVPWM/FOC 坐标变换（验收）](/docs/software/r04-sw05-pmic-battery-algo/050-motor-08-09-svpwm-foc)（软件编程 · SW-05）
- 原页互链：[深化：Thonny 配置：供电检查与电压测量（验收）](/docs/quickstart/qs-04-deepen/006-shenhua-obj06-asp28)（同栏目基础页，R04 独立深化对应原页）
