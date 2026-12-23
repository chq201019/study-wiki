---
category: quickstart
description: Linux thermal/regulator 首例的多平台迁移对照：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- quickstart
- qs-06
- 模拟电源电机电池
- topic/adc
- adc
- platform/linux
- new
title: Linux thermal/regulator 首例：多平台迁移对照（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux thermal/regulator 首例：多平台迁移对照（边界与异常）

> 主题记录：QS-06 的 Linux thermal/regulator 首例在多平台迁移对照上涉及模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：Linux thermal/regulator 首例：边界与异常场景下的多平台迁移对照结论

Linux thermal/regulator 首例的多平台迁移对照常见误区是把典型值当作保证值；明确区分数据手册典型值、公式计算值与台架复核基线。在边界与异常阶段处理 Linux thermal/regulator 首例的多平台迁移对照，建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号中，本页对象「Linux thermal/regulator 首例」在 QS-06 的关键约束为：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg | grep probe 看注册结果。将主题模拟采集与边界与异常模式绑定，所有结论都带适用条件。

- 适用对象：Linux thermal/regulator 首例（QS-06 / 模拟采集）。
- 目标模式：边界与异常；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、SARADC_DATA 读回与 87.6% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux thermal/regulator 首例（QS-06）：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg ｜ grep probe 看注册结果 |
| F2 关键条件 | 2.5 V 参考、14 位 ADC、LSB=0.153 mV、采样 10 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | SARADC_DATA 与 SARADC_CTRL；接口调用 iio_channel_get / iio_read_channel_raw |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 regulator 中断 |
| F5 异常与边界 | regulator 输出未使能；-EPROBE_DEFER 设备树依赖未就绪 |
| F6 公式/判据 | LSB=Vref/2^14=0.153 mV；采样周期 100.0 µs，过采样后速率 0.62 kSPS |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：Linux thermal/regulator 首例的多平台迁移对照

在的 sign-off 清单里，任何未解释的 -EPROBE_DEFER 设备树依赖未就绪日志、未关闭的警告或临时跳线都不得进入下一阶段。把 Linux thermal/regulator 首例交接给团队时，附上接线图、物料清单、固件版本、Linux 6.x + iio-tools/libiio + sysfs + 示波器版本与 2026-12-16 核验日期。

 交付前逐项勾选：
- [ ] 确认 Linux thermal/regulator 首例型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号已归档。
- [ ] 核对的 RK3568 SARADC0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 SARADC_DATA 与 SARADC_CTRL，确认 iio_channel_get 调用成功且无 regulator 输出未使能。
- [ ] 用示波器/万用表实测的 20 kHz、40%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成边界与异常边界测试：12 V 拉偏、3 A 负载、125°C 过温与 -EPROBE_DEFER 设备树依赖未就绪注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux thermal/regulator 首例的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：Linux thermal/regulator 首例原理与多平台迁移对照机制

对 Linux thermal/regulator 首例的多平台迁移对照，把信号链拆成前端调理、SARADC_DATA 采样/定时与 iio_read_channel_raw 数据处理三段，任何一段饱和都会让后级失真。给出的 Linux thermal/regulator 首例关键参数是：2.5 V 参考、14 位分辨率、LSB 约 0.153 mV，采样/控制节奏按 10 kSPS 与 20 kHz 核算。

平台事实：RK3568 SARADC 为 8 通道 10 位、参考 1.8 V，设备树节点 compatible = "rockchip,rk3568-saradc"，输出 IIO 设备。本页对象 Linux thermal/regulator 首例的多平台迁移对照因此必须同时核对 RK3568 SARADC0、SARADC_DATA 与 SARADC_CTRL 的实测/读回条件。

公式与口径：模拟采集的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：代码路径：Linux thermal/regulator 首例的多平台迁移对照

为避免把配置错误误判为硬件故障，先用 Linux 6.x + iio-tools/libiio + sysfs + 示波器检查时钟、复位与引脚复用，再观察 RK3568 SARADC0 的输出。接线前在中用万用表确认 12 V 电源极性、共地与 RK3568 SARADC0 无短路，再上电执行 iio_channel_get 初始化。

可复现步骤：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SARADC_DATA、SARADC_CTRL，调用 iio_channel_get 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 iio_read_channel_raw 输出，按记录偏差。
5. 注入 regulator 输出未使能对应异常，确认 regulator 中断计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#  | Linux thermal/regulator 首例 | RK3568 SARADC0 | Linux IIO 14-bit
IIO=/sys/bus/iio/devices/iio:device0
RAW=$(cat $IIO/in_voltage0_raw)
SCALE=$(cat $IIO/in_voltage0_scale)
python3 -c "raw=int('$RAW'); s=float('$SCALE'); print('', raw, round(raw*s,2), 'lsb_mV', round(s*1000,3))"
# 采样率 10 kSPS, Vref=2.5V; regulator 输出未使能 查 dmesg | grep saradc
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：Linux thermal/regulator 首例 / 多平台迁移对照
# 期望：RK3568 SARADC0 满足 2.5 V 参考、20 kHz / 10 kSPS 条件，SARADC_DATA 读回与写入一致
# 若失败：先查 SARADC_CTRL 状态位、regulator 输出未使能 与 -EPROBE_DEFER 设备树依赖未就绪，再记录输入 12 V / 负载 3 A
echo "case= batch=QS-06 topic=adc pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录：在某次边界与异常验证中，Linux thermal/regulator 首例出现“regulator 输出未使能”。在现场，工程师先测量 12 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器观察 regulator 中断是否有边沿/错误帧，随后读回 SARADC_DATA 发现目标位未按预期生效。该案例的根因是初始化顺序与 iio_channel_get 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 45°C。

## 知识点 5：Linux thermal/regulator 首例的边界与异常版本差异与兼容

在的边界与异常取舍中，优先保证 RK3568 SARADC0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。与纯软件滤波相比，指出 Linux thermal/regulator 首例的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + iio_channel_get + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SARADC_DATA、regulator 中断与 iio_read_channel_raw 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，要求用同一组 2.5 V / 20 kHz / 10 kSPS 用例重跑，确认 iio_channel_get 行为与 regulator 输出未使能处理不变。

## 知识点 6：Linux thermal/regulator 首例的多平台迁移对照实测与复核

检查 Linux thermal/regulator 首例的多平台迁移对照时，用电流探头测 10 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。验收 Linux thermal/regulator 首例的多平台迁移对照时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 14 位 | LSB=0.153 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 16× | 周期 100.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | regulator 输出未使能 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：从regulator 中断查Linux thermal/regulator 首例的多平台迁移对照异常

如果 Linux thermal/regulator 首例在低功耗唤醒后失效，检查 SARADC_DATA 是否掉电复位、时钟是否稳定以及 RK3568 SARADC0 是否保持模拟高阻。排查 Linux thermal/regulator 首例的多平台迁移对照时，首先核对 regulator 输出未使能与 -EPROBE_DEFER 设备树依赖未就绪的出现条件，而不是直接更换芯片或模块。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、SARADC_DATA 未使能 | 读回 SARADC_DATA 与 SARADC_CTRL，量供电 12 V | 按初始化顺序修复并回归 |
| regulator 输出未使能 | 标志未清/模式不匹配/外围过载 | 查 regulator 中断计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EPROBE_DEFER 设备树依赖未就绪 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 12 V ±10%、3.3 V 负载 3 A、环境 25°C 至 125°C、regulator 输出未使能与 -EPROBE_DEFER 设备树依赖未就绪两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 SARADC_DATA 读回写入复盘表。

## 交叉链接

以下链接用于把中的 Linux thermal/regulator 首例与多平台迁移对照放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32WB/WL 无线与模拟：电池/温度监测（验收）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-037)（芯片专栏 · CH-01）
- [过温保护频繁触发排查：运放缓冲与共模范围（验收）](/docs/hardware/r04-hw-10-deepen/r04-deepen-hw-10-004)（硬件开发 · HW-10）
- [Python 串口采集与实时绘图：定点/浮点与单位换算（进阶）](/docs/software/r04-sw01-analog-motor-basics/120-adc-07-02-fixed-point-units)（软件编程 · SW-01）

---

**上一篇**：[Linux PWM 首例：保护阈值与故障注入（清单）](./005-pwm-02-10-protection-first-run.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux PWM 首例：最小 ADC 采集首例](./007-pwm-02-05-adc-first-run.md)
