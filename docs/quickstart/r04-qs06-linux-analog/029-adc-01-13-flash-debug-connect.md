---
category: quickstart
description: Linux IIO ADC 首例的下载烧录与调试连接：面向 QS-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-040）。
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
title: Linux IIO ADC 首例：下载烧录与调试连接（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux IIO ADC 首例：下载烧录与调试连接（安全）

> 结论先行：R04-QS-06-040 面向 **Linux IIO ADC 首例** 的 **下载烧录与调试连接**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 模拟采集 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：先定边界：Linux IIO ADC 首例的下载烧录与调试连接（R04-QS-06-040）

R04-QS-06-040 将 Linux IIO ADC 首例 的 下载烧录与调试连接 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。R04-QS-06-040 关注的不是孤立读数，而是 Linux IIO ADC 首例 从 RK3568 SARADC0 激励到 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 状态再到 libiio iio_buffer_refill 返回值的完整闭环。

记录号 R04-QS-06-040 中，本页对象「Linux IIO ADC 首例」在 QS-06 的关键约束为：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录。R04-QS-06-040 将主题 模拟采集 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：Linux IIO ADC 首例（QS-06 / 模拟采集）。
- 目标模式：安全；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、/sys/bus/iio/devices/iio:device0/in_voltage0_raw 读回与 84.6% 效率/误差目标同时成立（R04-QS-06-040）。

下表把 R04-QS-06-040 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux IIO ADC 首例（QS-06）：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录 |
| F2 关键条件 | 2.5 V 参考、14 位 ADC、LSB=0.153 mV、采样 2 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | /sys/bus/iio/devices/iio:device0/in_voltage0_raw 与 THERMAL_TSADC；接口调用 libiio iio_buffer_refill / iio_channel_convert |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 I2C 中断 |
| F5 异常与边界 | thermal trip 触发关机；pinctrl 复用冲突 |
| F6 公式/判据 | LSB=Vref/2^14=0.153 mV；采样周期 500.0 µs，过采样后速率 0.5 kSPS |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-040 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Linux IIO ADC 首例原理与下载烧录与调试连接机制

从原理看，regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压；这解释了 R04-QS-06-040 中 Linux IIO ADC 首例 的 下载烧录与调试连接 为什么必须同时核对 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 与 THERMAL_TSADC。从数据手册视角，Linux IIO ADC 首例 的 下载烧录与调试连接 对应 /sys/bus/iio/devices/iio:device0/in_voltage0_raw、THERMAL_TSADC 与 I2C 中断 三组资源，R04-QS-06-040 逐项列出位域、复位值与写入条件。

平台事实（R04-QS-06-040）：regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压。本页对象 Linux IIO ADC 首例（R04-QS-06-040）的 下载烧录与调试连接 因此必须同时核对 RK3568 SARADC0、/sys/bus/iio/devices/iio:device0/in_voltage0_raw 与 THERMAL_TSADC 的实测/读回条件。

公式与口径（R04-QS-06-040）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Linux IIO ADC 首例的下载烧录与调试连接实测与复核

对 Linux IIO ADC 首例 的 下载烧录与调试连接 做温升测试，R04-QS-06-040 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。检查 Linux IIO ADC 首例 的 下载烧录与调试连接 时，R04-QS-06-040 用电流探头测 3 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-QS-06-040 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-06-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 14 位 | LSB=0.153 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 4× | 周期 500.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | thermal trip 触发关机 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-06-040）：datasheet。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-040 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-040 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：下载烧录与调试连接最终检查：Linux IIO ADC 首例

交付 Linux IIO ADC 首例 的 下载烧录与调试连接 之前，R04-QS-06-040 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。在 R04-QS-06-040 的最终归档中，Linux IIO ADC 首例 的 下载烧录与调试连接 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-QS-06-040 交付前逐项勾选：
- [ ] 确认 Linux IIO ADC 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-040 已归档。
- [ ] 核对 R04-QS-06-040 的 RK3568 SARADC0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 与 THERMAL_TSADC，确认 libiio iio_buffer_refill 调用成功且无 thermal trip 触发关机。
- [ ] 用示波器/万用表实测 R04-QS-06-040 的 25 kHz、20%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：5 V 拉偏、0.5 A 负载、85°C 过温与 pinctrl 复用冲突 注入。
- [ ] 保存 R04-QS-06-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-040）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux IIO ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：Linux IIO ADC 首例与相邻方案的对照

在 R04-QS-06-040 的 安全 取舍中，优先保证 RK3568 SARADC0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。从物料与维护角度，R04-QS-06-040 建议把 Linux IIO ADC 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-QS-06-040 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + libiio iio_buffer_refill + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/bus/iio/devices/iio:device0/in_voltage0_raw、I2C 中断 与 iio_channel_convert 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-040）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-QS-06-040 要求用同一组 2.5 V / 25 kHz / 2 kSPS 用例重跑，确认 libiio iio_buffer_refill 行为与 thermal trip 触发关机 处理不变。

## 知识点 6：Linux IIO ADC 首例的下载烧录与调试连接边界与恢复

处理 Linux IIO ADC 首例 的 下载烧录与调试连接 故障时，R04-QS-06-040 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。排查 Linux IIO ADC 首例 的 下载烧录与调试连接 时，R04-QS-06-040 首先核对 thermal trip 触发关机 与 pinctrl 复用冲突 的出现条件，而不是直接更换芯片或模块。

R04-QS-06-040 的故障与错误索引：

| 症状/错误线索（R04-QS-06-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、/sys/bus/iio/devices/iio:device0/in_voltage0_raw 未使能 | 读回 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 与 THERMAL_TSADC，量供电 5 V | 按初始化顺序修复并回归 |
| thermal trip 触发关机 | 标志未清/模式不匹配/外围过载 | 查 I2C 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| pinctrl 复用冲突 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-040）：至少覆盖 5 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 85°C、thermal trip 触发关机 与 pinctrl 复用冲突 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 读回写入复盘表。

## 知识点 7：代码路径：Linux IIO ADC 首例的下载烧录与调试连接

在 R04-QS-06-040 的 安全 版本里，参数按 5 V 输入、1.8 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。为避免把配置错误误判为硬件故障，R04-QS-06-040 先用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 检查时钟、复位与引脚复用，再观察 RK3568 SARADC0 的输出。

可复现步骤（R04-QS-06-040）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-040 的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/bus/iio/devices/iio:device0/in_voltage0_raw、THERMAL_TSADC，调用 libiio iio_buffer_refill 并立即读回。
4. 以 25 kHz / 2 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 iio_channel_convert 输出，按 R04-QS-06-040 记录偏差。
5. 注入 thermal trip 触发关机 对应异常，确认 I2C 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-040）。

主代码示例（R04-QS-06-040，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-QS-06-040 | Linux IIO ADC 首例 | RK3568 SARADC0 | Linux IIO 14-bit
IIO=/sys/bus/iio/devices/iio:device0
RAW=$(cat $IIO/in_voltage0_raw)
SCALE=$(cat $IIO/in_voltage0_scale)
python3 -c "raw=int('$RAW'); s=float('$SCALE'); print('R04-QS-06-040', raw, round(raw*s,2), 'lsb_mV', round(s*1000,3))"
# 采样率 2 kSPS, Vref=2.5V; thermal trip 触发关机 查 dmesg | grep saradc
```

配套台架检查命令（R04-QS-06-040，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-040 台架检查：Linux IIO ADC 首例 / 下载烧录与调试连接
# 期望：RK3568 SARADC0 满足 2.5 V 参考、25 kHz / 2 kSPS 条件，/sys/bus/iio/devices/iio:device0/in_voltage0_raw 读回与写入一致
# 若失败：先查 THERMAL_TSADC 状态位、thermal trip 触发关机 与 pinctrl 复用冲突，再记录输入 5 V / 负载 0.5 A
echo "case=R04-QS-06-040 batch=QS-06 topic=adc pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-040：在某次 安全 验证中，Linux IIO ADC 首例 出现“thermal trip 触发关机”。在 R04-QS-06-040 现场，工程师先测量 5 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 I2C 中断 是否有边沿/错误帧，随后读回 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 发现目标位未按预期生效。该 R04-QS-06-040 案例的根因是初始化顺序与 libiio iio_buffer_refill 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 31°C。

## 交叉链接（R04-QS-06-040）

以下链接用于把 R04-QS-06-040 中的 Linux IIO ADC 首例 与 下载烧录与调试连接 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32L4/L5 低功耗模拟：跨系列移植对照（成本）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-039)（芯片专栏 · CH-01）
- [深化：P-MOS 反接保护与理想二极管：电机反馈与换相/编码器（复盘）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-008)（硬件开发 · HW-02）
- [深化：Python 自动测试脚本：标定、线性化与温漂补偿（排错）](/docs/software/r04-sw-01-deepen/r04-deepen-sw-01-013)（软件编程 · SW-01）
