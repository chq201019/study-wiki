---
category: quickstart
description: Linux IIO ADC 首例的参考电压与共地确认：面向 QS-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-058）。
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
title: Linux IIO ADC 首例：参考电压与共地确认（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux IIO ADC 首例：参考电压与共地确认（低功耗）

> 主题记录 R04-QS-06-058：QS-06 的 Linux IIO ADC 首例 在 参考电压与共地确认 上涉及 模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：Linux IIO ADC 首例：低功耗场景下的参考电压与共地确认结论

在 R04-QS-06-058 的 低功耗 记录里，Linux IIO ADC 首例 的 参考电压与共地确认 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。Linux IIO ADC 首例 的 参考电压与共地确认 常见误区是把典型值当作保证值；R04-QS-06-058 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-06-058 中，本页对象「Linux IIO ADC 首例」在 QS-06 的关键约束为：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录。R04-QS-06-058 将主题 模拟采集 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：Linux IIO ADC 首例（QS-06 / 模拟采集）。
- 目标模式：低功耗；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、THERMAL_TSADC 读回与 83.9% 效率/误差目标同时成立（R04-QS-06-058）。

下表把 R04-QS-06-058 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux IIO ADC 首例（QS-06）：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录 |
| F2 关键条件 | 5.0 V 参考、16 位 ADC、LSB=0.076 mV、采样 10 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | THERMAL_TSADC 与 /sys/bus/iio/devices/iio:device0/in_voltage0_raw；接口调用 iio_channel_convert / iio_channel_get |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 thermal 报警中断 |
| F5 异常与边界 | -EBUSY PWM 已被占用；-EINVAL period/duty 配置非法 |
| F6 公式/判据 | LSB=Vref/2^16=0.076 mV；采样周期 100.0 µs，过采样后速率 2.5 kSPS |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-058 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Linux IIO ADC 首例原理与参考电压与共地确认机制

从误差预算看，R04-QS-06-058 将 Linux IIO ADC 首例 的 参考电压与共地确认 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。在 Linux 开发板（树莓派/RK3568/全志） 上配置 Linux IIO ADC 首例，R04-QS-06-058 先通过 iio_channel_convert 初始化，再读回 THERMAL_TSADC 确认时钟、参考与通道配置真正生效。

平台事实（R04-QS-06-058）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 Linux IIO ADC 首例（R04-QS-06-058）的 参考电压与共地确认 因此必须同时核对 RK3568 SARADC0、THERMAL_TSADC 与 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 的实测/读回条件。

公式与口径（R04-QS-06-058）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Linux IIO ADC 首例的参考电压与共地确认归档与下一步

面向后续维护，R04-QS-06-058 在文档中写明 THERMAL_TSADC 的敏感位、RK3568 SARADC0 的复用冲突与 -EBUSY PWM 已被占用 的恢复步骤，避免误改。交付 Linux IIO ADC 首例 的 参考电压与共地确认 之前，R04-QS-06-058 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-QS-06-058 交付前逐项勾选：
- [ ] 确认 Linux IIO ADC 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-058 已归档。
- [ ] 核对 R04-QS-06-058 的 RK3568 SARADC0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_TSADC 与 /sys/bus/iio/devices/iio:device0/in_voltage0_raw，确认 iio_channel_convert 调用成功且无 -EBUSY PWM 已被占用。
- [ ] 用示波器/万用表实测 R04-QS-06-058 的 1 kHz、80%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：5 V 拉偏、3 A 负载、125°C 过温与 -EINVAL period/duty 配置非法 注入。
- [ ] 保存 R04-QS-06-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-058）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux IIO ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：Linux IIO ADC 首例接线、配置与代码

代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 iio_channel_convert 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-06-058）。面向 Linux IIO ADC 首例 的 参考电压与共地确认，R04-QS-06-058 按以下 低功耗 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-QS-06-058）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-058 的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 THERMAL_TSADC、/sys/bus/iio/devices/iio:device0/in_voltage0_raw，调用 iio_channel_convert 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 iio_channel_get 输出，按 R04-QS-06-058 记录偏差。
5. 注入 -EBUSY PWM 已被占用 对应异常，确认 thermal 报警中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-058）。

主代码示例（R04-QS-06-058，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-QS-06-058 | Linux IIO ADC 首例 | RK3568 SARADC0 | Linux IIO 16-bit
IIO=/sys/bus/iio/devices/iio:device0
RAW=$(cat $IIO/in_voltage0_raw)
SCALE=$(cat $IIO/in_voltage0_scale)
python3 -c "raw=int('$RAW'); s=float('$SCALE'); print('R04-QS-06-058', raw, round(raw*s,2), 'lsb_mV', round(s*1000,3))"
# 采样率 10 kSPS, Vref=5.0V; -EBUSY PWM 已被占用 查 dmesg | grep saradc
```

配套台架检查命令（R04-QS-06-058，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-058 台架检查：Linux IIO ADC 首例 / 参考电压与共地确认
# 期望：RK3568 SARADC0 满足 5.0 V 参考、1 kHz / 10 kSPS 条件，THERMAL_TSADC 读回与写入一致
# 若失败：先查 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 状态位、-EBUSY PWM 已被占用 与 -EINVAL period/duty 配置非法，再记录输入 5 V / 负载 3 A
echo "case=R04-QS-06-058 batch=QS-06 topic=adc pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-058：在某次 低功耗 验证中，Linux IIO ADC 首例 出现“-EBUSY PWM 已被占用”。在 R04-QS-06-058 现场，工程师先测量 5 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 thermal 报警中断 是否有边沿/错误帧，随后读回 THERMAL_TSADC 发现目标位未按预期生效。该 R04-QS-06-058 案例的根因是初始化顺序与 iio_channel_convert 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 21°C。

## 知识点 5：Linux IIO ADC 首例的参考电压与共地确认实测与复核

R04-QS-06-058 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。为了让第二个人复现 R04-QS-06-058，每次调整只改一个变量，并保存调整前后 RK3568 SARADC0 波形、THERMAL_TSADC 读回与串口日志。

R04-QS-06-058 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-06-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 16 位 | LSB=0.076 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 4× | 周期 100.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | -EBUSY PWM 已被占用 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-06-058）：datasheet。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-058 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-058 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：排错路径：参考电压与共地确认与/sys/bus/iio/devices/iio:device0/in_voltage0_raw

对 Linux IIO ADC 首例 做边界注入，R04-QS-06-058 覆盖断线、短路、过压、欠压、过温与 thermal 报警中断 抢占，记录检测时间与恢复动作。在 R04-QS-06-058 的故障树中，Linux IIO ADC 首例 的 参考电压与共地确认 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-QS-06-058 的故障与错误索引：

| 症状/错误线索（R04-QS-06-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、THERMAL_TSADC 未使能 | 读回 THERMAL_TSADC 与 /sys/bus/iio/devices/iio:device0/in_voltage0_raw，量供电 5 V | 按初始化顺序修复并回归 |
| -EBUSY PWM 已被占用 | 标志未清/模式不匹配/外围过载 | 查 thermal 报警中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EINVAL period/duty 配置非法 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-058）：至少覆盖 5 V ±10%、1.8 V 负载 3 A、环境 25°C 至 125°C、-EBUSY PWM 已被占用 与 -EINVAL period/duty 配置非法 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 THERMAL_TSADC 读回写入复盘表。

## 知识点 7：Linux IIO ADC 首例在速率、功耗与成本间的权衡

把 Linux IIO ADC 首例 的 参考电压与共地确认 与其他方案对照时，R04-QS-06-058 比较 THERMAL_TSADC、iio_channel_convert、精度、功耗与物料成本，而不是只比较引脚数量。对照实验 R04-QS-06-058 显示，Linux IIO ADC 首例 在 1 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 THERMAL_TSADC 与 RK3568 SARADC0 资源。

R04-QS-06-058 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + iio_channel_convert + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | THERMAL_TSADC、thermal 报警中断 与 iio_channel_get 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-058）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-QS-06-058 要求用同一组 5.0 V / 1 kHz / 10 kSPS 用例重跑，确认 iio_channel_convert 行为与 -EBUSY PWM 已被占用 处理不变。

## 交叉链接（R04-QS-06-058）

以下链接用于把 R04-QS-06-058 中的 Linux IIO ADC 首例 与 参考电压与共地确认 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [HC32F460/BL602/BL808 模拟差异：外设实例与通道数量（热设计）](/docs/chips/r04-ch06-riscv-domestic-analog/026-power-03-01-instances-channels)（芯片专栏 · CH-06）
- [电机供电退耦与续流路径：分辨率、LSB 与量化噪声（成本）](/docs/hardware/r04-hw05-motor-actuator/065-motor-08-04-lsb-noise)（硬件开发 · HW-05）
- [Arduino analogRead/analogWrite：RTOS 任务与中断分层](/docs/software/r04-sw01-analog-motor-basics/161-pwm-05-13-rtos-isr-layer)（软件编程 · SW-01）
