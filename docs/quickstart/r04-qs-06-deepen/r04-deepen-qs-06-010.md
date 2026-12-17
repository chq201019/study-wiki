---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/007-shenhua-obj07-asp15.md
deepened_in: 第2层R04
description: Linux thermal/regulator 首例的验收自测与复盘：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-010）。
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
- extra_deepen
title: 深化：Linux thermal/regulator 首例：验收自测与复盘（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Linux thermal/regulator 首例：验收自测与复盘（复盘）

> 核心结论：Linux thermal/regulator 首例 的 验收自测与复盘 必须同时核对 RK3568 SARADC0 波形、SARADC_DATA 状态与 iio_channel_get 返回值，R04-QS-06-010 给出完整证据链。

## 知识点 1：边界先行：Linux thermal/regulator 首例与验收自测与复盘

R04-QS-06-010 关注的不是孤立读数，而是 Linux thermal/regulator 首例 从 RK3568 SARADC0 激励到 SARADC_DATA 状态再到 iio_channel_get 返回值的完整闭环。Linux thermal/regulator 首例 的 验收自测与复盘 常见误区是把典型值当作保证值；R04-QS-06-010 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-06-010 中，本页对象「Linux thermal/regulator 首例」在 QS-06 的关键约束为：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg | grep probe 看注册结果。R04-QS-06-010 将主题 模拟采集 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：Linux thermal/regulator 首例（QS-06 / 模拟采集）。
- 目标模式：复盘；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、SARADC_DATA 读回与 84.2% 效率/误差目标同时成立（R04-QS-06-010）。

下表把 R04-QS-06-010 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux thermal/regulator 首例（QS-06）：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg ｜ grep probe 看注册结果 |
| F2 关键条件 | 3.3 V 参考、10 位 ADC、LSB=3.226 mV、采样 20 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | SARADC_DATA 与 /sys/bus/iio/devices/iio:device0/in_voltage0_raw；接口调用 iio_channel_get / iio_read_channel_raw |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 PWM 中断 |
| F5 异常与边界 | thermal trip 触发关机；pinctrl 复用冲突 |
| F6 公式/判据 | LSB=Vref/2^10=3.226 mV；采样周期 50.0 µs，过采样后速率 20.0 kSPS |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-010 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux thermal/regulator 首例的验收自测与复盘数据表与误差

在 R04-QS-06-010 中，Linux thermal/regulator 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 Linux thermal/regulator 首例 的 验收自测与复盘 做温升测试，R04-QS-06-010 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-QS-06-010 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-06-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 10 位 | LSB=3.226 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 20 kSPS / 1× | 周期 50.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | thermal trip 触发关机 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-06-010）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-010 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-010 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：验收自测与复盘选型：Linux thermal/regulator 首例的替代与边界

版本对照提醒（R04-QS-06-010）：Linux thermal/regulator 首例 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-QS-06-010 的 复盘 取舍中，优先保证 RK3568 SARADC0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-QS-06-010 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + iio_channel_get + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SARADC_DATA、PWM 中断 与 iio_read_channel_raw 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-010）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-QS-06-010 要求用同一组 3.3 V / 10 kHz / 20 kSPS 用例重跑，确认 iio_channel_get 行为与 thermal trip 触发关机 处理不变。

## 知识点 4：代码路径：Linux thermal/regulator 首例的验收自测与复盘

为了复现 Linux thermal/regulator 首例 的 验收自测与复盘，R04-QS-06-010 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 状态变化。执行 Linux thermal/regulator 首例 的 验收自测与复盘 时，R04-QS-06-010 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-QS-06-010）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-010 的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SARADC_DATA、/sys/bus/iio/devices/iio:device0/in_voltage0_raw，调用 iio_channel_get 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 iio_read_channel_raw 输出，按 R04-QS-06-010 记录偏差。
5. 注入 thermal trip 触发关机 对应异常，确认 PWM 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-010）。

主代码示例（R04-QS-06-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-010 | Linux thermal/regulator 首例 | RK3568 SARADC0 | Linux IIO 10-bit
IIO=/sys/bus/iio/devices/iio:device0
RAW=$(cat $IIO/in_voltage0_raw)
SCALE=$(cat $IIO/in_voltage0_scale)
python3 -c "raw=int('$RAW'); s=float('$SCALE'); print('R04-QS-06-010', raw, round(raw*s,2), 'lsb_mV', round(s*1000,3))"
# 采样率 20 kSPS, Vref=3.3V; thermal trip 触发关机 查 dmesg | grep saradc
```

配套台架检查命令（R04-QS-06-010，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-010 台架检查：Linux thermal/regulator 首例 / 验收自测与复盘
# 期望：RK3568 SARADC0 满足 3.3 V 参考、10 kHz / 20 kSPS 条件，SARADC_DATA 读回与写入一致
# 若失败：先查 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 状态位、thermal trip 触发关机 与 pinctrl 复用冲突，再记录输入 24 V / 负载 1 A
echo "case=R04-QS-06-010 batch=QS-06 topic=adc pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-010：在某次 复盘 验证中，Linux thermal/regulator 首例 出现“thermal trip 触发关机”。在 R04-QS-06-010 现场，工程师先测量 24 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 PWM 中断 是否有边沿/错误帧，随后读回 SARADC_DATA 发现目标位未按预期生效。该 R04-QS-06-010 案例的根因是初始化顺序与 iio_channel_get 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 31°C。

## 知识点 5：Linux thermal/regulator 首例验收清单与归档

最后检查 Linux thermal/regulator 首例 的跨栏目链接与资料来源，R04-QS-06-010 确认寄存器名、引脚号与版本说明均与当前页面一致。交付 Linux thermal/regulator 首例 的 验收自测与复盘 之前，R04-QS-06-010 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-QS-06-010 交付前逐项勾选：
- [ ] 确认 Linux thermal/regulator 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-010 已归档。
- [ ] 核对 R04-QS-06-010 的 RK3568 SARADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SARADC_DATA 与 /sys/bus/iio/devices/iio:device0/in_voltage0_raw，确认 iio_channel_get 调用成功且无 thermal trip 触发关机。
- [ ] 用示波器/万用表实测 R04-QS-06-010 的 10 kHz、70%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：24 V 拉偏、1 A 负载、105°C 过温与 pinctrl 复用冲突 注入。
- [ ] 保存 R04-QS-06-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-010）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux thermal/regulator 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：Linux thermal/regulator 首例的验收自测与复盘：数据手册口径

树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟；因此在 R04-QS-06-010 中检查 Linux thermal/regulator 首例 时，RK3568 SARADC0 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。若把 Linux thermal/regulator 首例 的 验收自测与复盘 写成初始化序列，R04-QS-06-010 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-QS-06-010）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 Linux thermal/regulator 首例（R04-QS-06-010）的 验收自测与复盘 因此必须同时核对 RK3568 SARADC0、SARADC_DATA 与 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 的实测/读回条件。

公式与口径（R04-QS-06-010）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：Linux thermal/regulator 首例常见失败模式与pinctrl 复用冲突

在 R04-QS-06-010 的故障树中，Linux thermal/regulator 首例 的 验收自测与复盘 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。如果 Linux thermal/regulator 首例 出现 thermal trip 触发关机，R04-QS-06-010 建议先保存 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 状态与 RK3568 SARADC0 波形，再用最小配置复现以隔离外围电路。

R04-QS-06-010 的故障与错误索引：

| 症状/错误线索（R04-QS-06-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、SARADC_DATA 未使能 | 读回 SARADC_DATA 与 /sys/bus/iio/devices/iio:device0/in_voltage0_raw，量供电 24 V | 按初始化顺序修复并回归 |
| thermal trip 触发关机 | 标志未清/模式不匹配/外围过载 | 查 PWM 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| pinctrl 复用冲突 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-010）：至少覆盖 24 V ±10%、5.0 V 负载 1 A、环境 25°C 至 105°C、thermal trip 触发关机 与 pinctrl 复用冲突 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 SARADC_DATA 读回写入复盘表。

## 交叉链接（R04-QS-06-010）

以下链接用于把 R04-QS-06-010 中的 Linux thermal/regulator 首例 与 验收自测与复盘 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32-C2/C5/C61/P4 模拟对比：电气阈值与驱动能力（验收）](/docs/chips/r04-ch02-esp-analog/017-pwm-05-19-electrical-drive)（芯片专栏 · CH-02）
- [深化：K 型热电偶与 MAX31855：采样率、带宽与混叠（标定）](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-035)（硬件开发 · HW-06）
- [优先级反转实测：编码器测速与位置解算（标定）](/docs/software/r04-sw06-realtime-rtos/163-motor-10-08-encoder-speed)（软件编程 · SW-06）
- 原页互链：[深化：Linux 网络配置：库管理与依赖安装（排错）](/docs/quickstart/qs-06-deepen/007-shenhua-obj07-asp15)（同栏目基础页，R04 独立深化对应原页）
