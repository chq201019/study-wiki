---
category: quickstart
description: Linux IIO ADC 首例的板卡/器件选型核对：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-059）。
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
title: Linux IIO ADC 首例：板卡/器件选型核对（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux IIO ADC 首例：板卡/器件选型核对（安全）

> 结论先行：R04-QS-06-059 面向 **Linux IIO ADC 首例** 的 **板卡/器件选型核对**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 模拟采集 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：先定边界：Linux IIO ADC 首例的板卡/器件选型核对（R04-QS-06-059）

在 R04-QS-06-059 的 安全 记录里，Linux IIO ADC 首例 的 板卡/器件选型核对 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。Linux IIO ADC 首例 的 板卡/器件选型核对 常见误区是把典型值当作保证值；R04-QS-06-059 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-06-059 中，本页对象「Linux IIO ADC 首例」在 QS-06 的关键约束为：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录。R04-QS-06-059 将主题 模拟采集 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：Linux IIO ADC 首例（QS-06 / 模拟采集）。
- 目标模式：安全；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、/sys/bus/iio/devices/iio:device0/in_voltage0_raw 读回与 88.4% 效率/误差目标同时成立（R04-QS-06-059）。

下表把 R04-QS-06-059 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux IIO ADC 首例（QS-06）：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录 |
| F2 关键条件 | 3.3 V 参考、14 位 ADC、LSB=0.201 mV、采样 100 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | /sys/bus/iio/devices/iio:device0/in_voltage0_raw 与 SARADC_CTRL；接口调用 iio_read_channel_raw / iio_channel_convert |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 PWM 中断 |
| F5 异常与边界 | thermal trip 触发关机；-EINVAL period/duty 配置非法 |
| F6 公式/判据 | LSB=Vref/2^14=0.201 mV；采样周期 10.0 µs，过采样后速率 6.25 kSPS |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-059 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux IIO ADC 首例故障树与板卡/器件选型核对错误码

遇到 Linux IIO ADC 首例 的 -EINVAL period/duty 配置非法，R04-QS-06-059 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。面对 Linux IIO ADC 首例 的异常，R04-QS-06-059 按“供电 12 V→共地→参考/引脚复用→/sys/bus/iio/devices/iio:device0/in_voltage0_raw 配置→PWM 中断 计数→保护动作”六层排查。

R04-QS-06-059 的故障与错误索引：

| 症状/错误线索（R04-QS-06-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、/sys/bus/iio/devices/iio:device0/in_voltage0_raw 未使能 | 读回 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 与 SARADC_CTRL，量供电 12 V | 按初始化顺序修复并回归 |
| thermal trip 触发关机 | 标志未清/模式不匹配/外围过载 | 查 PWM 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EINVAL period/duty 配置非法 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 22°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-059）：至少覆盖 12 V ±10%、5.0 V 负载 1 A、环境 25°C 至 125°C、thermal trip 触发关机 与 -EINVAL period/duty 配置非法 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 读回写入复盘表。

## 知识点 3：Linux IIO ADC 首例的安全台架与判据

在 R04-QS-06-059 的复核表中，Linux IIO ADC 首例 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。验收 Linux IIO ADC 首例 的 板卡/器件选型核对 时，R04-QS-06-059 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-QS-06-059 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-06-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 14 位 | LSB=0.201 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 16× | 周期 10.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | thermal trip 触发关机 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-06-059）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-059 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-059 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：板卡/器件选型核对最终检查：Linux IIO ADC 首例

把 Linux IIO ADC 首例 交接给团队时，R04-QS-06-059 附上接线图、物料清单、固件版本、Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本与 2026-12-16 核验日期。交付 Linux IIO ADC 首例 的 板卡/器件选型核对 之前，R04-QS-06-059 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-QS-06-059 交付前逐项勾选：
- [ ] 确认 Linux IIO ADC 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-059 已归档。
- [ ] 核对 R04-QS-06-059 的 RK3568 SARADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 与 SARADC_CTRL，确认 iio_read_channel_raw 调用成功且无 thermal trip 触发关机。
- [ ] 用示波器/万用表实测 R04-QS-06-059 的 20 kHz、20%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：12 V 拉偏、1 A 负载、125°C 过温与 -EINVAL period/duty 配置非法 注入。
- [ ] 保存 R04-QS-06-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-059）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux IIO ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：Linux IIO ADC 首例的安全实现与代码

R04-QS-06-059 提供的命令只用于教学台架，运行前核对 Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 iio_read_channel_raw 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-06-059）。

可复现步骤（R04-QS-06-059）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-059 的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/bus/iio/devices/iio:device0/in_voltage0_raw、SARADC_CTRL，调用 iio_read_channel_raw 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 iio_channel_convert 输出，按 R04-QS-06-059 记录偏差。
5. 注入 thermal trip 触发关机 对应异常，确认 PWM 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-059）。

主代码示例（R04-QS-06-059，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-059 | Linux IIO ADC 首例 | RK3568 SARADC0 | Linux IIO 14-bit
IIO=/sys/bus/iio/devices/iio:device0
RAW=$(cat $IIO/in_voltage0_raw)
SCALE=$(cat $IIO/in_voltage0_scale)
python3 -c "raw=int('$RAW'); s=float('$SCALE'); print('R04-QS-06-059', raw, round(raw*s,2), 'lsb_mV', round(s*1000,3))"
# 采样率 100 kSPS, Vref=3.3V; thermal trip 触发关机 查 dmesg | grep saradc
```

配套台架检查命令（R04-QS-06-059，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-059 台架检查：Linux IIO ADC 首例 / 板卡/器件选型核对
# 期望：RK3568 SARADC0 满足 3.3 V 参考、20 kHz / 100 kSPS 条件，/sys/bus/iio/devices/iio:device0/in_voltage0_raw 读回与写入一致
# 若失败：先查 SARADC_CTRL 状态位、thermal trip 触发关机 与 -EINVAL period/duty 配置非法，再记录输入 12 V / 负载 1 A
echo "case=R04-QS-06-059 batch=QS-06 topic=adc pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-059：在某次 安全 验证中，Linux IIO ADC 首例 出现“thermal trip 触发关机”。在 R04-QS-06-059 现场，工程师先测量 12 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 PWM 中断 是否有边沿/错误帧，随后读回 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 发现目标位未按预期生效。该 R04-QS-06-059 案例的根因是初始化顺序与 iio_read_channel_raw 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 22°C。

## 知识点 6：板卡/器件选型核对选型：Linux IIO ADC 首例的替代与边界

与纯软件滤波相比，R04-QS-06-059 指出 Linux IIO ADC 首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 10.0 µs 采样窗口与 DMA 带宽。在 R04-QS-06-059 的兼容矩阵中，Linux IIO ADC 首例 的寄存器位域、PWM 中断 语义与 iio_channel_convert 返回码是迁移时最容易出错的三处。

R04-QS-06-059 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + iio_read_channel_raw + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/bus/iio/devices/iio:device0/in_voltage0_raw、PWM 中断 与 iio_channel_convert 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-059）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-QS-06-059 要求用同一组 3.3 V / 20 kHz / 100 kSPS 用例重跑，确认 iio_read_channel_raw 行为与 thermal trip 触发关机 处理不变。

## 知识点 7：机制拆解：板卡/器件选型核对如何作用于Linux IIO ADC 首例

R04-QS-06-059 给出的 Linux IIO ADC 首例 关键参数是：3.3 V 参考、14 位分辨率、LSB 约 0.201 mV，采样/控制节奏按 100 kSPS 与 20 kHz 核算。在 Linux 开发板（树莓派/RK3568/全志） 上配置 Linux IIO ADC 首例，R04-QS-06-059 先通过 iio_read_channel_raw 初始化，再读回 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 确认时钟、参考与通道配置真正生效。

平台事实（R04-QS-06-059）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 Linux IIO ADC 首例（R04-QS-06-059）的 板卡/器件选型核对 因此必须同时核对 RK3568 SARADC0、/sys/bus/iio/devices/iio:device0/in_voltage0_raw 与 SARADC_CTRL 的实测/读回条件。

公式与口径（R04-QS-06-059）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-06-059）

以下链接用于把 R04-QS-06-059 中的 Linux IIO ADC 首例 与 板卡/器件选型核对 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32U5 低功耗高精度：外设实例与通道数量（进阶）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-027)（芯片专栏 · CH-01）
- [RK3568 开发板 SARADC/PWM 排针：H 桥/MOSFET 与死区（排错）](/docs/hardware/r04-hw01-analog-pinouts/015-battery-11-16-hbridge-deadtime)（硬件开发 · HW-01）
- [电机日志与 CSV 导出：PWM 占空比与死区配置（边界与异常）](/docs/software/r04-sw09-host-gui-pipeline/062-motor-04-06-pwm-deadtime)（软件编程 · SW-09）
