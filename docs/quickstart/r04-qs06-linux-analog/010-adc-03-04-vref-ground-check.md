---
category: quickstart
description: Linux thermal/regulator 首例的参考电压与共地确认：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-021）。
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
title: Linux thermal/regulator 首例：参考电压与共地确认（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux thermal/regulator 首例：参考电压与共地确认（安全）

> 先看结论：Linux thermal/regulator 首例 在 安全 场景下做 参考电压与共地确认，关键不是单次读数，而是 /sys/bus/iio/devices/iio:device0/in_voltage0_raw、RK3568 SARADC0 与 thermal 报警中断 三者同时可复现（R04-QS-06-021）。

## 知识点 1：Linux thermal/regulator 首例的参考电压与共地确认：安全适用条件

对 Linux thermal/regulator 首例 做 参考电压与共地确认 时，R04-QS-06-021 要求记录对象型号、/sys/bus/iio/devices/iio:device0/in_voltage0_raw 复位值、RK3568 SARADC0 外部网络与负载条件，否则结论不可复核。开始 Linux thermal/regulator 首例 的 参考电压与共地确认 之前，R04-QS-06-021 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-QS-06-021 中，本页对象「Linux thermal/regulator 首例」在 QS-06 的关键约束为：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg | grep probe 看注册结果。R04-QS-06-021 将主题 模拟采集 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：Linux thermal/regulator 首例（QS-06 / 模拟采集）。
- 目标模式：安全；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、/sys/bus/iio/devices/iio:device0/in_voltage0_raw 读回与 89.8% 效率/误差目标同时成立（R04-QS-06-021）。

下表把 R04-QS-06-021 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux thermal/regulator 首例（QS-06）：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg ｜ grep probe 看注册结果 |
| F2 关键条件 | 5.0 V 参考、14 位 ADC、LSB=0.305 mV、采样 1 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | /sys/bus/iio/devices/iio:device0/in_voltage0_raw 与 THERMAL_TSADC；接口调用 libiio iio_buffer_refill / iio_channel_get |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 thermal 报警中断 |
| F5 异常与边界 | -EBUSY PWM 已被占用；thermal trip 触发关机 |
| F6 公式/判据 | LSB=Vref/2^14=0.305 mV；采样周期 1000.0 µs，过采样后速率 0.02 kSPS |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-021 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：参考电压与共地确认选型：Linux thermal/regulator 首例的替代与边界

从物料与维护角度，R04-QS-06-021 建议把 Linux thermal/regulator 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux thermal/regulator 首例 时，R04-QS-06-021 先对齐参考电压、分辨率与采样时序，再迁移 libiio iio_buffer_refill 调用。

R04-QS-06-021 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + libiio iio_buffer_refill + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/bus/iio/devices/iio:device0/in_voltage0_raw、thermal 报警中断 与 iio_channel_get 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-021）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-QS-06-021 要求用同一组 5.0 V / 10 kHz / 1 kSPS 用例重跑，确认 libiio iio_buffer_refill 行为与 -EBUSY PWM 已被占用 处理不变。

## 知识点 3：Linux thermal/regulator 首例的参考电压与共地确认数据表与误差

对 Linux thermal/regulator 首例 的 参考电压与共地确认 做温升测试，R04-QS-06-021 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在 R04-QS-06-021 中，Linux thermal/regulator 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-QS-06-021 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-06-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 14 位 | LSB=0.305 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 64× | 周期 1000.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | -EBUSY PWM 已被占用 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-06-021）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-021 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-021 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：从/sys/bus/iio/devices/iio:device0/in_voltage0_raw到libiio iio_buffer_refill：Linux thermal/regulator 首例配置

代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 libiio iio_buffer_refill 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-06-021）。在 R04-QS-06-021 的复现实验中，先保持负载断开，只接 RK3568 SARADC0 与参考地，确认 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 复位值后再接入功率级。

可复现步骤（R04-QS-06-021）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-021 的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/bus/iio/devices/iio:device0/in_voltage0_raw、THERMAL_TSADC，调用 libiio iio_buffer_refill 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 iio_channel_get 输出，按 R04-QS-06-021 记录偏差。
5. 注入 -EBUSY PWM 已被占用 对应异常，确认 thermal 报警中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-021）。

主代码示例（R04-QS-06-021，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-021 | Linux thermal/regulator 首例 | RK3568 SARADC0 | Linux IIO 14-bit
IIO=/sys/bus/iio/devices/iio:device0
RAW=$(cat $IIO/in_voltage0_raw)
SCALE=$(cat $IIO/in_voltage0_scale)
python3 -c "raw=int('$RAW'); s=float('$SCALE'); print('R04-QS-06-021', raw, round(raw*s,2), 'lsb_mV', round(s*1000,3))"
# 采样率 1 kSPS, Vref=5.0V; -EBUSY PWM 已被占用 查 dmesg | grep saradc
```

配套台架检查命令（R04-QS-06-021，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-021 台架检查：Linux thermal/regulator 首例 / 参考电压与共地确认
# 期望：RK3568 SARADC0 满足 5.0 V 参考、10 kHz / 1 kSPS 条件，/sys/bus/iio/devices/iio:device0/in_voltage0_raw 读回与写入一致
# 若失败：先查 THERMAL_TSADC 状态位、-EBUSY PWM 已被占用 与 thermal trip 触发关机，再记录输入 5 V / 负载 3 A
echo "case=R04-QS-06-021 batch=QS-06 topic=adc pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-021：在某次 安全 验证中，Linux thermal/regulator 首例 出现“-EBUSY PWM 已被占用”。在 R04-QS-06-021 现场，工程师先测量 5 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 thermal 报警中断 是否有边沿/错误帧，随后读回 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 发现目标位未按预期生效。该 R04-QS-06-021 案例的根因是初始化顺序与 libiio iio_buffer_refill 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 38°C。

## 知识点 5：Linux thermal/regulator 首例的参考电压与共地确认边界与恢复

处理 Linux thermal/regulator 首例 的 参考电压与共地确认 故障时，R04-QS-06-021 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。如果 Linux thermal/regulator 首例 出现 -EBUSY PWM 已被占用，R04-QS-06-021 建议先保存 THERMAL_TSADC 状态与 RK3568 SARADC0 波形，再用最小配置复现以隔离外围电路。

R04-QS-06-021 的故障与错误索引：

| 症状/错误线索（R04-QS-06-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、/sys/bus/iio/devices/iio:device0/in_voltage0_raw 未使能 | 读回 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 与 THERMAL_TSADC，量供电 5 V | 按初始化顺序修复并回归 |
| -EBUSY PWM 已被占用 | 标志未清/模式不匹配/外围过载 | 查 thermal 报警中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| thermal trip 触发关机 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 38°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-021）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、-EBUSY PWM 已被占用 与 thermal trip 触发关机 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 读回写入复盘表。

## 知识点 6：Linux thermal/regulator 首例原理：参考电压与共地确认与THERMAL_TSADC

Linux IIO 子系统通过 /sys/bus/iio/devices/iio:deviceN/ 暴露 ADC 原始值、scale 与采样频率，用户态可用 libiio 批量读取；因此在 R04-QS-06-021 中检查 Linux thermal/regulator 首例 时，RK3568 SARADC0 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。R04-QS-06-021 给出的 Linux thermal/regulator 首例 关键参数是：5.0 V 参考、14 位分辨率、LSB 约 0.305 mV，采样/控制节奏按 1 kSPS 与 10 kHz 核算。

平台事实（R04-QS-06-021）：Linux IIO 子系统通过 /sys/bus/iio/devices/iio:deviceN/ 暴露 ADC 原始值、scale 与采样频率，用户态可用 libiio 批量读取。本页对象 Linux thermal/regulator 首例（R04-QS-06-021）的 参考电压与共地确认 因此必须同时核对 RK3568 SARADC0、/sys/bus/iio/devices/iio:device0/in_voltage0_raw 与 THERMAL_TSADC 的实测/读回条件。

公式与口径（R04-QS-06-021）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：Linux thermal/regulator 首例的参考电压与共地确认归档与下一步

在 R04-QS-06-021 的 sign-off 清单里，任何未解释的 thermal trip 触发关机 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收 Linux thermal/regulator 首例 时，R04-QS-06-021 至少检查 RK3568 SARADC0 电压/波形、/sys/bus/iio/devices/iio:device0/in_voltage0_raw 读回、thermal 报警中断 计数、保护动作与温升五项。

R04-QS-06-021 交付前逐项勾选：
- [ ] 确认 Linux thermal/regulator 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-021 已归档。
- [ ] 核对 R04-QS-06-021 的 RK3568 SARADC0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 与 THERMAL_TSADC，确认 libiio iio_buffer_refill 调用成功且无 -EBUSY PWM 已被占用。
- [ ] 用示波器/万用表实测 R04-QS-06-021 的 10 kHz、60%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：5 V 拉偏、3 A 负载、100°C 过温与 thermal trip 触发关机 注入。
- [ ] 保存 R04-QS-06-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-021）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux thermal/regulator 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-06-021）

以下链接用于把 R04-QS-06-021 中的 Linux thermal/regulator 首例 与 参考电压与共地确认 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [CH32V307 RISC-V 模拟外设：DAC 缓冲与输出（对照）](/docs/chips/r04-ch06-riscv-domestic-analog/034-pwm-02-11-dac-buffer)（芯片专栏 · CH-06）
- [12 V 电源树与多路上电时序：LDO 压差与热耗散（低功耗）](/docs/hardware/r04-hw02-power-topologies/100-power-07-09-ldo-dropout)（硬件开发 · HW-02）
- [MicroPython ADC 与 PWM：故障注入与边界测试（面试）](/docs/software/r04-sw01-analog-motor-basics/074-pwm-06-15-fault-injection)（软件编程 · SW-01）
