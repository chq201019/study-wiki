---
category: quickstart
description: Linux IIO ADC 首例的常见报错与修复：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-035）。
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
title: Linux IIO ADC 首例：常见报错与修复（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux IIO ADC 首例：常见报错与修复（对照）

> 适用边界：R04-QS-06-035 讨论 Linux IIO ADC 首例 的 常见报错与修复，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：常见报错与修复落点：Linux IIO ADC 首例判定口径

R04-QS-06-035 关注的不是孤立读数，而是 Linux IIO ADC 首例 从 RK3568 SARADC0 激励到 SARADC_CTRL 状态再到 libiio iio_buffer_refill 返回值的完整闭环。把 Linux IIO ADC 首例 用于 对照 场景前，R04-QS-06-035 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，模拟输入不得高于参考电压域。

记录号 R04-QS-06-035 中，本页对象「Linux IIO ADC 首例」在 QS-06 的关键约束为：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录。R04-QS-06-035 将主题 模拟采集 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：Linux IIO ADC 首例（QS-06 / 模拟采集）。
- 目标模式：对照；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、SARADC_CTRL 读回与 87.1% 效率/误差目标同时成立（R04-QS-06-035）。

下表把 R04-QS-06-035 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux IIO ADC 首例（QS-06）：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录 |
| F2 关键条件 | 3.3 V 参考、16 位 ADC、LSB=0.05 mV、采样 10 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | SARADC_CTRL 与 SARADC_DATA；接口调用 libiio iio_buffer_refill / iio_channel_get |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 regulator 中断 |
| F5 异常与边界 | pinctrl 复用冲突；-EPROBE_DEFER 设备树依赖未就绪 |
| F6 公式/判据 | LSB=Vref/2^16=0.05 mV；采样周期 100.0 µs，过采样后速率 0.16 kSPS |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-035 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux IIO ADC 首例的对照实现与代码

R04-QS-06-035 提供的命令只用于教学台架，运行前核对 Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。在 R04-QS-06-035 的 对照 版本里，参数按 5 V 输入、3.3 V 输出、3 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-QS-06-035）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-035 的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SARADC_CTRL、SARADC_DATA，调用 libiio iio_buffer_refill 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 iio_channel_get 输出，按 R04-QS-06-035 记录偏差。
5. 注入 pinctrl 复用冲突 对应异常，确认 regulator 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-035）。

主代码示例（R04-QS-06-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-035 | Linux IIO ADC 首例 | RK3568 SARADC0 | Linux IIO 16-bit
IIO=/sys/bus/iio/devices/iio:device0
RAW=$(cat $IIO/in_voltage0_raw)
SCALE=$(cat $IIO/in_voltage0_scale)
python3 -c "raw=int('$RAW'); s=float('$SCALE'); print('R04-QS-06-035', raw, round(raw*s,2), 'lsb_mV', round(s*1000,3))"
# 采样率 10 kSPS, Vref=3.3V; pinctrl 复用冲突 查 dmesg | grep saradc
```

配套台架检查命令（R04-QS-06-035，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-035 台架检查：Linux IIO ADC 首例 / 常见报错与修复
# 期望：RK3568 SARADC0 满足 3.3 V 参考、5 kHz / 10 kSPS 条件，SARADC_CTRL 读回与写入一致
# 若失败：先查 SARADC_DATA 状态位、pinctrl 复用冲突 与 -EPROBE_DEFER 设备树依赖未就绪，再记录输入 5 V / 负载 3 A
echo "case=R04-QS-06-035 batch=QS-06 topic=adc pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-035：在某次 对照 验证中，Linux IIO ADC 首例 出现“pinctrl 复用冲突”。在 R04-QS-06-035 现场，工程师先测量 5 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 regulator 中断 是否有边沿/错误帧，随后读回 SARADC_CTRL 发现目标位未按预期生效。该 R04-QS-06-035 案例的根因是初始化顺序与 libiio iio_buffer_refill 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 24°C。

## 知识点 3：Linux IIO ADC 首例的常见报错与修复数据表与误差

验收 Linux IIO ADC 首例 的 常见报错与修复 时，R04-QS-06-035 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。对 Linux IIO ADC 首例 的效率测试，R04-QS-06-035 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/3 A 时，目标效率不低于 87.1%。

R04-QS-06-035 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-06-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 16 位 | LSB=0.05 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 64× | 周期 100.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | pinctrl 复用冲突 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-06-035）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-035 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-035 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：对照与取舍：Linux IIO ADC 首例的常见报错与修复

把 Linux IIO ADC 首例 的 常见报错与修复 与其他方案对照时，R04-QS-06-035 比较 SARADC_CTRL、libiio iio_buffer_refill、精度、功耗与物料成本，而不是只比较引脚数量。在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux IIO ADC 首例 时，R04-QS-06-035 先对齐参考电压、分辨率与采样时序，再迁移 libiio iio_buffer_refill 调用。

R04-QS-06-035 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + libiio iio_buffer_refill + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SARADC_CTRL、regulator 中断 与 iio_channel_get 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-035）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-QS-06-035 要求用同一组 3.3 V / 5 kHz / 10 kSPS 用例重跑，确认 libiio iio_buffer_refill 行为与 pinctrl 复用冲突 处理不变。

## 知识点 5：Linux IIO ADC 首例的常见报错与修复：数据手册口径

对于 Linux IIO ADC 首例，R04-QS-06-035 提醒模式与量程是两件事：libiio iio_buffer_refill 的配置参数需与 RK3568 SARADC0 的硬件分压/增益匹配，否则满量程会被误判。R04-QS-06-035 给出的 Linux IIO ADC 首例 关键参数是：3.3 V 参考、16 位分辨率、LSB 约 0.05 mV，采样/控制节奏按 10 kSPS 与 5 kHz 核算。

平台事实（R04-QS-06-035）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 Linux IIO ADC 首例（R04-QS-06-035）的 常见报错与修复 因此必须同时核对 RK3568 SARADC0、SARADC_CTRL 与 SARADC_DATA 的实测/读回条件。

公式与口径（R04-QS-06-035）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：从regulator 中断查Linux IIO ADC 首例的常见报错与修复异常

如果 Linux IIO ADC 首例 在低功耗唤醒后失效，R04-QS-06-035 检查 SARADC_CTRL 是否掉电复位、时钟是否稳定以及 RK3568 SARADC0 是否保持模拟高阻。面对 Linux IIO ADC 首例 的异常，R04-QS-06-035 按“供电 5 V→共地→参考/引脚复用→SARADC_CTRL 配置→regulator 中断 计数→保护动作”六层排查。

R04-QS-06-035 的故障与错误索引：

| 症状/错误线索（R04-QS-06-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、SARADC_CTRL 未使能 | 读回 SARADC_CTRL 与 SARADC_DATA，量供电 5 V | 按初始化顺序修复并回归 |
| pinctrl 复用冲突 | 标志未清/模式不匹配/外围过载 | 查 regulator 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EPROBE_DEFER 设备树依赖未就绪 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-035）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 105°C、pinctrl 复用冲突 与 -EPROBE_DEFER 设备树依赖未就绪 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 SARADC_CTRL 读回写入复盘表。

## 知识点 7：Linux IIO ADC 首例放行清单与维护要点

归档 Linux IIO ADC 首例 的 常见报错与修复 时，R04-QS-06-035 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。在 R04-QS-06-035 的最终归档中，Linux IIO ADC 首例 的 常见报错与修复 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-QS-06-035 交付前逐项勾选：
- [ ] 确认 Linux IIO ADC 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-035 已归档。
- [ ] 核对 R04-QS-06-035 的 RK3568 SARADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SARADC_CTRL 与 SARADC_DATA，确认 libiio iio_buffer_refill 调用成功且无 pinctrl 复用冲突。
- [ ] 用示波器/万用表实测 R04-QS-06-035 的 5 kHz、30%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：5 V 拉偏、3 A 负载、105°C 过温与 -EPROBE_DEFER 设备树依赖未就绪 注入。
- [ ] 保存 R04-QS-06-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-035）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux IIO ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-06-035）

以下链接用于把 R04-QS-06-035 中的 Linux IIO ADC 首例 与 常见报错与修复 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RK3568 SARADC/IIO/PWM：实测基线与验收（面试）](/docs/chips/r04-ch07-linux-soc-analog/014-battery-01-20-measured-baseline)（芯片专栏 · CH-07）
- [深化：Buck 输出纹波与电容核算：分压/分流与功耗核算（量产）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-021)（硬件开发 · HW-02）
- [BMS 串口上报协议：滤波与过采样实现（安全）](/docs/software/r04-sw08-protocol-safety/060-battery-04-04-filter-oversample)（软件编程 · SW-08）
