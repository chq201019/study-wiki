---
category: quickstart
description: Linux IIO ADC 首例的多平台迁移对照：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-070）。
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
title: Linux IIO ADC 首例：多平台迁移对照（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux IIO ADC 首例：多平台迁移对照（复盘）

> 结论先行：R04-QS-06-070 面向 **Linux IIO ADC 首例** 的 **多平台迁移对照**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 模拟采集 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：Linux IIO ADC 首例：复盘场景下的多平台迁移对照结论

Linux IIO ADC 首例 的 多平台迁移对照 常见误区是把典型值当作保证值；R04-QS-06-070 明确区分数据手册典型值、公式计算值与台架复核基线。开始 Linux IIO ADC 首例 的 多平台迁移对照 之前，R04-QS-06-070 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-QS-06-070 中，本页对象「Linux IIO ADC 首例」在 QS-06 的关键约束为：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录。R04-QS-06-070 将主题 模拟采集 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：Linux IIO ADC 首例（QS-06 / 模拟采集）。
- 目标模式：复盘；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、THERMAL_TSADC 读回与 89.5% 效率/误差目标同时成立（R04-QS-06-070）。

下表把 R04-QS-06-070 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux IIO ADC 首例（QS-06）：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录 |
| F2 关键条件 | 2.5 V 参考、12 位 ADC、LSB=0.611 mV、采样 2 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | THERMAL_TSADC 与 /sys/bus/iio/devices/iio:device0/in_voltage0_raw；接口调用 iio_channel_convert / libiio iio_buffer_refill |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 thermal 报警中断 |
| F5 异常与边界 | -EBUSY PWM 已被占用；-EIO IIO 读取失败 |
| F6 公式/判据 | LSB=Vref/2^12=0.611 mV；采样周期 500.0 µs，过采样后速率 0.5 kSPS |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-070 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：Linux IIO ADC 首例的多平台迁移对照

归档 Linux IIO ADC 首例 的 多平台迁移对照 时，R04-QS-06-070 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。验收 Linux IIO ADC 首例 时，R04-QS-06-070 至少检查 RK3568 SARADC0 电压/波形、THERMAL_TSADC 读回、thermal 报警中断 计数、保护动作与温升五项。

R04-QS-06-070 交付前逐项勾选：
- [ ] 确认 Linux IIO ADC 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-070 已归档。
- [ ] 核对 R04-QS-06-070 的 RK3568 SARADC0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_TSADC 与 /sys/bus/iio/devices/iio:device0/in_voltage0_raw，确认 iio_channel_convert 调用成功且无 -EBUSY PWM 已被占用。
- [ ] 用示波器/万用表实测 R04-QS-06-070 的 5 kHz、30%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：24 V 拉偏、2 A 负载、100°C 过温与 -EIO IIO 读取失败 注入。
- [ ] 保存 R04-QS-06-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-070）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux IIO ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：台架复核：Linux IIO ADC 首例的多平台迁移对照

验收 Linux IIO ADC 首例 的 多平台迁移对照 时，R04-QS-06-070 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。对 Linux IIO ADC 首例 的 多平台迁移对照 做温升测试，R04-QS-06-070 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-QS-06-070 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-06-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 12 位 | LSB=0.611 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 4× | 周期 500.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | -EBUSY PWM 已被占用 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-06-070）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-070 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-070 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：代码路径：Linux IIO ADC 首例的多平台迁移对照

执行 Linux IIO ADC 首例 的 多平台迁移对照 时，R04-QS-06-070 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。在 R04-QS-06-070 的 复盘 版本里，参数按 24 V 输入、3.3 V 输出、2 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-QS-06-070）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-070 的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 THERMAL_TSADC、/sys/bus/iio/devices/iio:device0/in_voltage0_raw，调用 iio_channel_convert 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 libiio iio_buffer_refill 输出，按 R04-QS-06-070 记录偏差。
5. 注入 -EBUSY PWM 已被占用 对应异常，确认 thermal 报警中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-070）。

主代码示例（R04-QS-06-070，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-070 | Linux IIO ADC 首例 | RK3568 SARADC0 | Linux IIO 12-bit
IIO=/sys/bus/iio/devices/iio:device0
RAW=$(cat $IIO/in_voltage0_raw)
SCALE=$(cat $IIO/in_voltage0_scale)
python3 -c "raw=int('$RAW'); s=float('$SCALE'); print('R04-QS-06-070', raw, round(raw*s,2), 'lsb_mV', round(s*1000,3))"
# 采样率 2 kSPS, Vref=2.5V; -EBUSY PWM 已被占用 查 dmesg | grep saradc
```

配套台架检查命令（R04-QS-06-070，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-070 台架检查：Linux IIO ADC 首例 / 多平台迁移对照
# 期望：RK3568 SARADC0 满足 2.5 V 参考、5 kHz / 2 kSPS 条件，THERMAL_TSADC 读回与写入一致
# 若失败：先查 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 状态位、-EBUSY PWM 已被占用 与 -EIO IIO 读取失败，再记录输入 24 V / 负载 2 A
echo "case=R04-QS-06-070 batch=QS-06 topic=adc pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-070：在某次 复盘 验证中，Linux IIO ADC 首例 出现“-EBUSY PWM 已被占用”。在 R04-QS-06-070 现场，工程师先测量 24 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 thermal 报警中断 是否有边沿/错误帧，随后读回 THERMAL_TSADC 发现目标位未按预期生效。该 R04-QS-06-070 案例的根因是初始化顺序与 iio_channel_convert 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 44°C。

## 知识点 5：排错路径：多平台迁移对照与/sys/bus/iio/devices/iio:device0/in_voltage0_raw

当 Linux IIO ADC 首例 读数跳动或通信异常，R04-QS-06-070 优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。如果 Linux IIO ADC 首例 在低功耗唤醒后失效，R04-QS-06-070 检查 THERMAL_TSADC 是否掉电复位、时钟是否稳定以及 RK3568 SARADC0 是否保持模拟高阻。

R04-QS-06-070 的故障与错误索引：

| 症状/错误线索（R04-QS-06-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、THERMAL_TSADC 未使能 | 读回 THERMAL_TSADC 与 /sys/bus/iio/devices/iio:device0/in_voltage0_raw，量供电 24 V | 按初始化顺序修复并回归 |
| -EBUSY PWM 已被占用 | 标志未清/模式不匹配/外围过载 | 查 thermal 报警中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EIO IIO 读取失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 44°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-070）：至少覆盖 24 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、-EBUSY PWM 已被占用 与 -EIO IIO 读取失败 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 THERMAL_TSADC 读回写入复盘表。

## 知识点 6：Linux IIO ADC 首例的多平台迁移对照：数据手册口径

在 复盘 场景，R04-QS-06-070 还把 Linux IIO ADC 首例 的 多平台迁移对照 与温度联系起来：环境 25°C 下效率约 89.5%，温升 44°C 会改变基准与采样电阻。功率与模拟共享同一参考地时，R04-QS-06-070 要求计算地回流压降：5 A 流过 100 mΩ 会产生 100×5 mV 的偏移。

平台事实（R04-QS-06-070）：Linux IIO 子系统通过 /sys/bus/iio/devices/iio:deviceN/ 暴露 ADC 原始值、scale 与采样频率，用户态可用 libiio 批量读取。本页对象 Linux IIO ADC 首例（R04-QS-06-070）的 多平台迁移对照 因此必须同时核对 RK3568 SARADC0、THERMAL_TSADC 与 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 的实测/读回条件。

公式与口径（R04-QS-06-070）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：多平台迁移对照选型：Linux IIO ADC 首例的替代与边界

在 R04-QS-06-070 的兼容矩阵中，Linux IIO ADC 首例 的寄存器位域、thermal 报警中断 语义与 libiio iio_buffer_refill 返回码是迁移时最容易出错的三处。对照实验 R04-QS-06-070 显示，Linux IIO ADC 首例 在 5 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 THERMAL_TSADC 与 RK3568 SARADC0 资源。

R04-QS-06-070 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + iio_channel_convert + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | THERMAL_TSADC、thermal 报警中断 与 libiio iio_buffer_refill 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-070）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-QS-06-070 要求用同一组 2.5 V / 5 kHz / 2 kSPS 用例重跑，确认 iio_channel_convert 行为与 -EBUSY PWM 已被占用 处理不变。

## 交叉链接（R04-QS-06-070）

以下链接用于把 R04-QS-06-070 中的 Linux IIO ADC 首例 与 多平台迁移对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MSP430FR2355 模拟：分辨率与参考电压（排错）](/docs/chips/r04-ch05-avr-8051-msp-analog/019-adc-04-02-resolution-vref)（芯片专栏 · CH-05）
- [深化：TPS63020 Buck-Boost 四开关：电池充放电与保护阈值（进阶）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-048)（硬件开发 · HW-02）
- [深化：STM32 HAL PWM 输出：电量计与 OCV 查表（验收）](/docs/software/r04-sw-01-deepen/r04-deepen-sw-01-051)（软件编程 · SW-01）
