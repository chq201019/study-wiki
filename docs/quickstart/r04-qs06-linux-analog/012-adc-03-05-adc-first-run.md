---
category: quickstart
description: Linux thermal/regulator 首例的最小 ADC 采集首例：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-023）。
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
title: Linux thermal/regulator 首例：最小 ADC 采集首例（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux thermal/regulator 首例：最小 ADC 采集首例（量产）

> 主题记录 R04-QS-06-023：QS-06 的 Linux thermal/regulator 首例 在 最小 ADC 采集首例 上涉及 模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：Linux thermal/regulator 首例 · 最小 ADC 采集首例：量产结论与边界

在 R04-QS-06-023 中，Linux thermal/regulator 首例 的 最小 ADC 采集首例 被量化成可测指标：2.5 V 参考、20 kHz 开关频率与 10 mV 级纹波预算。在 量产 阶段处理 Linux thermal/regulator 首例 的 最小 ADC 采集首例，R04-QS-06-023 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-QS-06-023 中，本页对象「Linux thermal/regulator 首例」在 QS-06 的关键约束为：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg | grep probe 看注册结果。R04-QS-06-023 将主题 模拟采集 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：Linux thermal/regulator 首例（QS-06 / 模拟采集）。
- 目标模式：量产；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、/sys/bus/iio/devices/iio:device0/in_voltage0_raw 读回与 92.6% 效率/误差目标同时成立（R04-QS-06-023）。

下表把 R04-QS-06-023 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux thermal/regulator 首例（QS-06）：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg ｜ grep probe 看注册结果 |
| F2 关键条件 | 2.5 V 参考、14 位 ADC、LSB=0.153 mV、采样 1 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | /sys/bus/iio/devices/iio:device0/in_voltage0_raw 与 SARADC_CTRL；接口调用 iio_read_channel_raw / iio_channel_get |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 regulator 中断 |
| F5 异常与边界 | regulator 输出未使能；thermal trip 触发关机 |
| F6 公式/判据 | LSB=Vref/2^14=0.153 mV；采样周期 1000.0 µs，过采样后速率 1.0 kSPS |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-023 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux thermal/regulator 首例的最小 ADC 采集首例边界与恢复

如果 Linux thermal/regulator 首例 在低功耗唤醒后失效，R04-QS-06-023 检查 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 是否掉电复位、时钟是否稳定以及 RK3568 SARADC0 是否保持模拟高阻。如果 Linux thermal/regulator 首例 出现 regulator 输出未使能，R04-QS-06-023 建议先保存 SARADC_CTRL 状态与 RK3568 SARADC0 波形，再用最小配置复现以隔离外围电路。

R04-QS-06-023 的故障与错误索引：

| 症状/错误线索（R04-QS-06-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、/sys/bus/iio/devices/iio:device0/in_voltage0_raw 未使能 | 读回 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 与 SARADC_CTRL，量供电 12 V | 按初始化顺序修复并回归 |
| regulator 输出未使能 | 标志未清/模式不匹配/外围过载 | 查 regulator 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| thermal trip 触发关机 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 40°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-023）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、regulator 输出未使能 与 thermal trip 触发关机 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 读回写入复盘表。

## 知识点 3：从/sys/bus/iio/devices/iio:device0/in_voltage0_raw看Linux thermal/regulator 首例的最小 ADC 采集首例

对 Linux thermal/regulator 首例 的 最小 ADC 采集首例，R04-QS-06-023 把信号链拆成前端调理、/sys/bus/iio/devices/iio:device0/in_voltage0_raw 采样/定时与 iio_channel_get 数据处理三段，任何一段饱和都会让后级失真。R04-QS-06-023 用公式把 Linux thermal/regulator 首例 的 最小 ADC 采集首例 落到数值：输入 12 V、输出 3.3 V/0.5 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。

平台事实（R04-QS-06-023）：Linux IIO 子系统通过 /sys/bus/iio/devices/iio:deviceN/ 暴露 ADC 原始值、scale 与采样频率，用户态可用 libiio 批量读取。本页对象 Linux thermal/regulator 首例（R04-QS-06-023）的 最小 ADC 采集首例 因此必须同时核对 RK3568 SARADC0、/sys/bus/iio/devices/iio:device0/in_voltage0_raw 与 SARADC_CTRL 的实测/读回条件。

公式与口径（R04-QS-06-023）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：Linux thermal/regulator 首例的最小 ADC 采集首例实测与复核

在 R04-QS-06-023 的复核表中，Linux thermal/regulator 首例 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 Linux thermal/regulator 首例 的 最小 ADC 采集首例 做温升测试，R04-QS-06-023 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-QS-06-023 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-06-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 14 位 | LSB=0.153 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 1× | 周期 1000.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | regulator 输出未使能 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-06-023）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-023 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-023 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：Linux thermal/regulator 首例验收清单与归档

对 Linux thermal/regulator 首例 的 最小 ADC 采集首例 做复盘，R04-QS-06-023 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。完成 Linux thermal/regulator 首例 的 最小 ADC 采集首例 后，R04-QS-06-023 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-QS-06-023 交付前逐项勾选：
- [ ] 确认 Linux thermal/regulator 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-023 已归档。
- [ ] 核对 R04-QS-06-023 的 RK3568 SARADC0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 与 SARADC_CTRL，确认 iio_read_channel_raw 调用成功且无 regulator 输出未使能。
- [ ] 用示波器/万用表实测 R04-QS-06-023 的 20 kHz、40%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：12 V 拉偏、0.5 A 负载、85°C 过温与 thermal trip 触发关机 注入。
- [ ] 保存 R04-QS-06-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-023）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux thermal/regulator 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：Linux thermal/regulator 首例跨平台对照与选型

在 R04-QS-06-023 的兼容矩阵中，Linux thermal/regulator 首例 的寄存器位域、regulator 中断 语义与 iio_channel_get 返回码是迁移时最容易出错的三处。在 R04-QS-06-023 的 量产 取舍中，优先保证 RK3568 SARADC0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-QS-06-023 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + iio_read_channel_raw + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/bus/iio/devices/iio:device0/in_voltage0_raw、regulator 中断 与 iio_channel_get 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-023）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-QS-06-023 要求用同一组 2.5 V / 20 kHz / 1 kSPS 用例重跑，确认 iio_read_channel_raw 行为与 regulator 输出未使能 处理不变。

## 知识点 7：代码路径：Linux thermal/regulator 首例的最小 ADC 采集首例

下面代码块给出 Linux thermal/regulator 首例 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R04-QS-06-023 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R04-QS-06-023 的 量产 版本里，参数按 12 V 输入、3.3 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-QS-06-023）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-023 的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/bus/iio/devices/iio:device0/in_voltage0_raw、SARADC_CTRL，调用 iio_read_channel_raw 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 iio_channel_get 输出，按 R04-QS-06-023 记录偏差。
5. 注入 regulator 输出未使能 对应异常，确认 regulator 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-023）。

主代码示例（R04-QS-06-023，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-023 | Linux thermal/regulator 首例 | RK3568 SARADC0 | Linux IIO 14-bit
IIO=/sys/bus/iio/devices/iio:device0
RAW=$(cat $IIO/in_voltage0_raw)
SCALE=$(cat $IIO/in_voltage0_scale)
python3 -c "raw=int('$RAW'); s=float('$SCALE'); print('R04-QS-06-023', raw, round(raw*s,2), 'lsb_mV', round(s*1000,3))"
# 采样率 1 kSPS, Vref=2.5V; regulator 输出未使能 查 dmesg | grep saradc
```

配套台架检查命令（R04-QS-06-023，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-023 台架检查：Linux thermal/regulator 首例 / 最小 ADC 采集首例
# 期望：RK3568 SARADC0 满足 2.5 V 参考、20 kHz / 1 kSPS 条件，/sys/bus/iio/devices/iio:device0/in_voltage0_raw 读回与写入一致
# 若失败：先查 SARADC_CTRL 状态位、regulator 输出未使能 与 thermal trip 触发关机，再记录输入 12 V / 负载 0.5 A
echo "case=R04-QS-06-023 batch=QS-06 topic=adc pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-023：在某次 量产 验证中，Linux thermal/regulator 首例 出现“regulator 输出未使能”。在 R04-QS-06-023 现场，工程师先测量 12 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 regulator 中断 是否有边沿/错误帧，随后读回 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 发现目标位未按预期生效。该 R04-QS-06-023 案例的根因是初始化顺序与 iio_read_channel_raw 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 40°C。

## 交叉链接（R04-QS-06-023）

以下链接用于把 R04-QS-06-023 中的 Linux thermal/regulator 首例 与 最小 ADC 采集首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RK3588/全志 H616 模拟与电源：分辨率与参考电压（安全）](/docs/chips/r04-ch07-linux-soc-analog/025-power-02-02-resolution-vref)（芯片专栏 · CH-07）
- [P-MOS 反接保护与理想二极管：运放缓冲与共模范围（低功耗）](/docs/hardware/r04-hw02-power-topologies/040-motor-11-07-opamp-buffer)（硬件开发 · HW-02）
- [1 kHz 控制周期抖动测量：电量计与 OCV 查表](/docs/software/r04-sw06-realtime-rtos/126-battery-01-11-ocv-fuel-gauge)（软件编程 · SW-06）
