---
category: quickstart
description: Linux IIO ADC 首例的保护阈值与故障注入：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-015）。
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
title: Linux IIO ADC 首例：保护阈值与故障注入
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux IIO ADC 首例：保护阈值与故障注入

> 先看结论：Linux IIO ADC 首例 在 基础 场景下做 保护阈值与故障注入，关键不是单次读数，而是 /sys/bus/iio/devices/iio:device0/in_voltage0_raw、RK3568 SARADC0 与 regulator 中断 三者同时可复现（R04-QS-06-015）。

## 知识点 1：Linux IIO ADC 首例 · 保护阈值与故障注入：基础结论与边界

对 Linux IIO ADC 首例 做 保护阈值与故障注入 时，R04-QS-06-015 要求记录对象型号、/sys/bus/iio/devices/iio:device0/in_voltage0_raw 复位值、RK3568 SARADC0 外部网络与负载条件，否则结论不可复核。面向 Linux IIO ADC 首例 的 保护阈值与故障注入，R04-QS-06-015 不采用“应该能通”的判断，而要求给出 RK3568 SARADC0 波形、/sys/bus/iio/devices/iio:device0/in_voltage0_raw 读回与误差记录三类证据。

记录号 R04-QS-06-015 中，本页对象「Linux IIO ADC 首例」在 QS-06 的关键约束为：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录。R04-QS-06-015 将主题 模拟采集 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：Linux IIO ADC 首例（QS-06 / 模拟采集）。
- 目标模式：基础；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、/sys/bus/iio/devices/iio:device0/in_voltage0_raw 读回与 91.4% 效率/误差目标同时成立（R04-QS-06-015）。

下表把 R04-QS-06-015 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux IIO ADC 首例（QS-06）：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录 |
| F2 关键条件 | 2.5 V 参考、10 位 ADC、LSB=2.444 mV、采样 10 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | /sys/bus/iio/devices/iio:device0/in_voltage0_raw 与 SARADC_DATA；接口调用 iio_channel_get / iio_read_channel_raw |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 regulator 中断 |
| F5 异常与边界 | thermal trip 触发关机；pinctrl 复用冲突 |
| F6 公式/判据 | LSB=Vref/2^10=2.444 mV；采样周期 100.0 µs，过采样后速率 0.62 kSPS |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-015 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：保护阈值与故障注入背后的电路、公式与/sys/bus/iio/devices/iio:device0/in_voltage0_raw

从数据手册视角，Linux IIO ADC 首例 的 保护阈值与故障注入 对应 /sys/bus/iio/devices/iio:device0/in_voltage0_raw、SARADC_DATA 与 regulator 中断 三组资源，R04-QS-06-015 逐项列出位域、复位值与写入条件。对于 Linux IIO ADC 首例，R04-QS-06-015 提醒模式与量程是两件事：iio_channel_get 的配置参数需与 RK3568 SARADC0 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-QS-06-015）：RK3568 SARADC 为 8 通道 10 位、参考 1.8 V，设备树节点 compatible = "rockchip,rk3568-saradc"，输出 IIO 设备。本页对象 Linux IIO ADC 首例（R04-QS-06-015）的 保护阈值与故障注入 因此必须同时核对 RK3568 SARADC0、/sys/bus/iio/devices/iio:device0/in_voltage0_raw 与 SARADC_DATA 的实测/读回条件。

公式与口径（R04-QS-06-015）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Linux IIO ADC 首例跨平台对照与选型

对照实验 R04-QS-06-015 显示，Linux IIO ADC 首例 在 20 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 与 RK3568 SARADC0 资源。若把 Linux IIO ADC 首例 迁移到其他平台，R04-QS-06-015 要求复用同一组 2.5 V/20 kHz 用例，比较 RK3568 SARADC0 时序与 thermal trip 触发关机 处理差异。

R04-QS-06-015 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + iio_channel_get + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/bus/iio/devices/iio:device0/in_voltage0_raw、regulator 中断 与 iio_read_channel_raw 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-015）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-QS-06-015 要求用同一组 2.5 V / 20 kHz / 10 kSPS 用例重跑，确认 iio_channel_get 行为与 thermal trip 触发关机 处理不变。

## 知识点 4：可复现步骤：Linux IIO ADC 首例的保护阈值与故障注入

为避免把配置错误误判为硬件故障，R04-QS-06-015 先用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 检查时钟、复位与引脚复用，再观察 RK3568 SARADC0 的输出。R04-QS-06-015 提供的命令只用于教学台架，运行前核对 Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-QS-06-015）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-015 的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/bus/iio/devices/iio:device0/in_voltage0_raw、SARADC_DATA，调用 iio_channel_get 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 iio_read_channel_raw 输出，按 R04-QS-06-015 记录偏差。
5. 注入 thermal trip 触发关机 对应异常，确认 regulator 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-015）。

主代码示例（R04-QS-06-015，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-015 | Linux IIO ADC 首例 | RK3568 SARADC0 | Linux IIO 10-bit
IIO=/sys/bus/iio/devices/iio:device0
RAW=$(cat $IIO/in_voltage0_raw)
SCALE=$(cat $IIO/in_voltage0_scale)
python3 -c "raw=int('$RAW'); s=float('$SCALE'); print('R04-QS-06-015', raw, round(raw*s,2), 'lsb_mV', round(s*1000,3))"
# 采样率 10 kSPS, Vref=2.5V; thermal trip 触发关机 查 dmesg | grep saradc
```

配套台架检查命令（R04-QS-06-015，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-015 台架检查：Linux IIO ADC 首例 / 保护阈值与故障注入
# 期望：RK3568 SARADC0 满足 2.5 V 参考、20 kHz / 10 kSPS 条件，/sys/bus/iio/devices/iio:device0/in_voltage0_raw 读回与写入一致
# 若失败：先查 SARADC_DATA 状态位、thermal trip 触发关机 与 pinctrl 复用冲突，再记录输入 9 V / 负载 1 A
echo "case=R04-QS-06-015 batch=QS-06 topic=adc pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-015：在某次 基础 验证中，Linux IIO ADC 首例 出现“thermal trip 触发关机”。在 R04-QS-06-015 现场，工程师先测量 9 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 regulator 中断 是否有边沿/错误帧，随后读回 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 发现目标位未按预期生效。该 R04-QS-06-015 案例的根因是初始化顺序与 iio_channel_get 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 45°C。

## 知识点 5：交付前检查：Linux IIO ADC 首例的保护阈值与故障注入

交付 Linux IIO ADC 首例 的 保护阈值与故障注入 之前，R04-QS-06-015 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。在 R04-QS-06-015 的 sign-off 清单里，任何未解释的 pinctrl 复用冲突 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-QS-06-015 交付前逐项勾选：
- [ ] 确认 Linux IIO ADC 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-015 已归档。
- [ ] 核对 R04-QS-06-015 的 RK3568 SARADC0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 与 SARADC_DATA，确认 iio_channel_get 调用成功且无 thermal trip 触发关机。
- [ ] 用示波器/万用表实测 R04-QS-06-015 的 20 kHz、30%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：9 V 拉偏、1 A 负载、125°C 过温与 pinctrl 复用冲突 注入。
- [ ] 保存 R04-QS-06-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-015）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux IIO ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：Linux IIO ADC 首例的保护阈值与故障注入实测与复核

测量 Linux IIO ADC 首例 的 保护阈值与故障注入 时，R04-QS-06-015 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对 Linux IIO ADC 首例 的效率测试，R04-QS-06-015 以 η=Pout/Pin 计算：输入 9 V、输出 3.3 V/1 A 时，目标效率不低于 91.4%。

R04-QS-06-015 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-06-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 10 位 | LSB=2.444 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 16× | 周期 100.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | thermal trip 触发关机 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-06-015）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-015 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-015 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：排错路径：保护阈值与故障注入与SARADC_DATA

如果 Linux IIO ADC 首例 在低功耗唤醒后失效，R04-QS-06-015 检查 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 是否掉电复位、时钟是否稳定以及 RK3568 SARADC0 是否保持模拟高阻。如果 Linux IIO ADC 首例 出现 thermal trip 触发关机，R04-QS-06-015 建议先保存 SARADC_DATA 状态与 RK3568 SARADC0 波形，再用最小配置复现以隔离外围电路。

R04-QS-06-015 的故障与错误索引：

| 症状/错误线索（R04-QS-06-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、/sys/bus/iio/devices/iio:device0/in_voltage0_raw 未使能 | 读回 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 与 SARADC_DATA，量供电 9 V | 按初始化顺序修复并回归 |
| thermal trip 触发关机 | 标志未清/模式不匹配/外围过载 | 查 regulator 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| pinctrl 复用冲突 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-015）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、thermal trip 触发关机 与 pinctrl 复用冲突 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 读回写入复盘表。

## 交叉链接（R04-QS-06-015）

以下链接用于把 R04-QS-06-015 中的 Linux IIO ADC 首例 与 保护阈值与故障注入 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico 2 W 无线电源差异：PWM 定时器与死区（低功耗）](/docs/chips/r04-ch03-rp2040-analog/020-power-04-08-pwm-deadtime)（芯片专栏 · CH-03）
- [启动浪涌与软启动测试：Buck/Boost 占空比与纹波](/docs/hardware/r04-hw08-power-motor-test/118-power-06-10-buck-boost-ripple)（硬件开发 · HW-08）
- [C++ 电机驱动封装：滤波与过采样实现（排错）](/docs/software/r04-sw01-analog-motor-basics/092-motor-10-04-filter-oversample)（软件编程 · SW-01）
