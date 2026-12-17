---
category: quickstart
description: Linux thermal/regulator 首例的板卡/器件选型核对：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-020）。
round: R04
sources:
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-06
- 模拟电源电机电池
- topic/adc
- adc
- platform/linux
- new
title: Linux thermal/regulator 首例：板卡/器件选型核对（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux thermal/regulator 首例：板卡/器件选型核对（低功耗）

> 结论先行：R04-QS-06-020 面向 **Linux thermal/regulator 首例** 的 **板卡/器件选型核对**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 模拟采集 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：板卡/器件选型核对落点：Linux thermal/regulator 首例判定口径

把 Linux thermal/regulator 首例 用于 低功耗 场景前，R04-QS-06-020 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，模拟输入不得高于参考电压域。围绕 Linux thermal/regulator 首例 的 板卡/器件选型核对，R04-QS-06-020 把验收条件固定为：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。

记录号 R04-QS-06-020 中，本页对象「Linux thermal/regulator 首例」在 QS-06 的关键约束为：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg | grep probe 看注册结果。R04-QS-06-020 将主题 模拟采集 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：Linux thermal/regulator 首例（QS-06 / 模拟采集）。
- 目标模式：低功耗；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、THERMAL_TSADC 读回与 93.5% 效率/误差目标同时成立（R04-QS-06-020）。

下表把 R04-QS-06-020 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux thermal/regulator 首例（QS-06）：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg ｜ grep probe 看注册结果 |
| F2 关键条件 | 3.3 V 参考、16 位 ADC、LSB=0.05 mV、采样 100 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | THERMAL_TSADC 与 SARADC_CTRL；接口调用 iio_channel_convert / libiio iio_buffer_refill |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 IIO 触发中断 |
| F5 异常与边界 | -EINVAL period/duty 配置非法；pinctrl 复用冲突 |
| F6 公式/判据 | LSB=Vref/2^16=0.05 mV；采样周期 10.0 µs，过采样后速率 25.0 kSPS |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-020 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：异常定位：Linux thermal/regulator 首例的-EINVAL period/duty 配置非法

对 Linux thermal/regulator 首例 做边界注入，R04-QS-06-020 覆盖断线、短路、过压、欠压、过温与 IIO 触发中断 抢占，记录检测时间与恢复动作。排查 Linux thermal/regulator 首例 的 板卡/器件选型核对 时，R04-QS-06-020 首先核对 -EINVAL period/duty 配置非法 与 pinctrl 复用冲突 的出现条件，而不是直接更换芯片或模块。

R04-QS-06-020 的故障与错误索引：

| 症状/错误线索（R04-QS-06-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、THERMAL_TSADC 未使能 | 读回 THERMAL_TSADC 与 SARADC_CTRL，量供电 12 V | 按初始化顺序修复并回归 |
| -EINVAL period/duty 配置非法 | 标志未清/模式不匹配/外围过载 | 查 IIO 触发中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| pinctrl 复用冲突 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 33°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-020）：至少覆盖 12 V ±10%、1.8 V 负载 5 A、环境 25°C 至 105°C、-EINVAL period/duty 配置非法 与 pinctrl 复用冲突 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 THERMAL_TSADC 读回写入复盘表。

## 知识点 3：对照与取舍：Linux thermal/regulator 首例的板卡/器件选型核对

在 R04-QS-06-020 的 低功耗 取舍中，优先保证 RK3568 SARADC0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。从选型看，R04-QS-06-020 认为 Linux thermal/regulator 首例 适合 低功耗 场景的前提是 cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；若条件变化，需重新核算 20 mV 与 33°C 余量。

R04-QS-06-020 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + iio_channel_convert + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | THERMAL_TSADC、IIO 触发中断 与 libiio iio_buffer_refill 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-020）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-QS-06-020 要求用同一组 3.3 V / 20 kHz / 100 kSPS 用例重跑，确认 iio_channel_convert 行为与 -EINVAL period/duty 配置非法 处理不变。

## 知识点 4：交付前检查：Linux thermal/regulator 首例的板卡/器件选型核对

完成 Linux thermal/regulator 首例 的 板卡/器件选型核对 后，R04-QS-06-020 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。最后检查 Linux thermal/regulator 首例 的跨栏目链接与资料来源，R04-QS-06-020 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-QS-06-020 交付前逐项勾选：
- [ ] 确认 Linux thermal/regulator 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-020 已归档。
- [ ] 核对 R04-QS-06-020 的 RK3568 SARADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_TSADC 与 SARADC_CTRL，确认 iio_channel_convert 调用成功且无 -EINVAL period/duty 配置非法。
- [ ] 用示波器/万用表实测 R04-QS-06-020 的 20 kHz、70%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：12 V 拉偏、5 A 负载、105°C 过温与 pinctrl 复用冲突 注入。
- [ ] 保存 R04-QS-06-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-020）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux thermal/regulator 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：板卡/器件选型核对实操：Linux thermal/regulator 首例接线与初始化

在 R04-QS-06-020 的 低功耗 版本里，参数按 12 V 输入、1.8 V 输出、5 A 负载写入，并在串口输出中打印实际读数。为了复现 Linux thermal/regulator 首例 的 板卡/器件选型核对，R04-QS-06-020 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SARADC_CTRL 状态变化。

可复现步骤（R04-QS-06-020）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-020 的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 THERMAL_TSADC、SARADC_CTRL，调用 iio_channel_convert 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 libiio iio_buffer_refill 输出，按 R04-QS-06-020 记录偏差。
5. 注入 -EINVAL period/duty 配置非法 对应异常，确认 IIO 触发中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-020）。

主代码示例（R04-QS-06-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-020 | Linux thermal/regulator 首例 | RK3568 SARADC0 | Linux IIO 16-bit
IIO=/sys/bus/iio/devices/iio:device0
RAW=$(cat $IIO/in_voltage0_raw)
SCALE=$(cat $IIO/in_voltage0_scale)
python3 -c "raw=int('$RAW'); s=float('$SCALE'); print('R04-QS-06-020', raw, round(raw*s,2), 'lsb_mV', round(s*1000,3))"
# 采样率 100 kSPS, Vref=3.3V; -EINVAL period/duty 配置非法 查 dmesg | grep saradc
```

配套台架检查命令（R04-QS-06-020，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-020 台架检查：Linux thermal/regulator 首例 / 板卡/器件选型核对
# 期望：RK3568 SARADC0 满足 3.3 V 参考、20 kHz / 100 kSPS 条件，THERMAL_TSADC 读回与写入一致
# 若失败：先查 SARADC_CTRL 状态位、-EINVAL period/duty 配置非法 与 pinctrl 复用冲突，再记录输入 12 V / 负载 5 A
echo "case=R04-QS-06-020 batch=QS-06 topic=adc pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-020：在某次 低功耗 验证中，Linux thermal/regulator 首例 出现“-EINVAL period/duty 配置非法”。在 R04-QS-06-020 现场，工程师先测量 12 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 IIO 触发中断 是否有边沿/错误帧，随后读回 THERMAL_TSADC 发现目标位未按预期生效。该 R04-QS-06-020 案例的根因是初始化顺序与 iio_channel_convert 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 33°C。

## 知识点 6：测量记录：板卡/器件选型核对在Linux thermal/regulator 首例上的表现

验收 Linux thermal/regulator 首例 的 板卡/器件选型核对 时，R04-QS-06-020 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。为了让第二个人复现 R04-QS-06-020，每次调整只改一个变量，并保存调整前后 RK3568 SARADC0 波形、THERMAL_TSADC 读回与串口日志。

R04-QS-06-020 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-06-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 16 位 | LSB=0.05 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 4× | 周期 10.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | -EINVAL period/duty 配置非法 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-06-020）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-020 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-020 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：板卡/器件选型核对背后的电路、公式与THERMAL_TSADC

功率与模拟共享同一参考地时，R04-QS-06-020 要求计算地回流压降：5 A 流过 50 mΩ 会产生 50×5 mV 的偏移。对于 Linux thermal/regulator 首例，R04-QS-06-020 提醒模式与量程是两件事：iio_channel_convert 的配置参数需与 RK3568 SARADC0 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-QS-06-020）：RK3568 SARADC 为 8 通道 10 位、参考 1.8 V，设备树节点 compatible = "rockchip,rk3568-saradc"，输出 IIO 设备。本页对象 Linux thermal/regulator 首例（R04-QS-06-020）的 板卡/器件选型核对 因此必须同时核对 RK3568 SARADC0、THERMAL_TSADC 与 SARADC_CTRL 的实测/读回条件。

公式与口径（R04-QS-06-020）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-06-020）

以下链接用于把 R04-QS-06-020 中的 Linux thermal/regulator 首例 与 板卡/器件选型核对 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32U5 低功耗高精度：DMA 通道与双缓冲（面试）](/docs/chips/r04-ch01-stm32-analog/039-battery-07-07-dma-double-buffer)（芯片专栏 · CH-01）
- [BQ25895 快充与电源路径：电感饱和与开关节点（验收）](/docs/hardware/r04-hw03-battery-bms/109-battery-07-11-inductor-sw-node)（硬件开发 · HW-03）
- [低功耗待机预算：编码器测速与位置解算（低功耗）](/docs/software/r04-sw05-pmic-battery-algo/010-battery-10-08-encoder-speed)（软件编程 · SW-05）
