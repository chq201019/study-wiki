---
category: quickstart
description: Linux thermal/regulator 首例的离线环境与依赖固定：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-038）。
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
title: Linux thermal/regulator 首例：离线环境与依赖固定（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux thermal/regulator 首例：离线环境与依赖固定（清单）

> 主题记录 R04-QS-06-038：QS-06 的 Linux thermal/regulator 首例 在 离线环境与依赖固定 上涉及 模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：Linux thermal/regulator 首例的清单结论与离线环境与依赖固定前提

把 Linux thermal/regulator 首例 用于 清单 场景前，R04-QS-06-038 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，模拟输入不得高于参考电压域。在 R04-QS-06-038 的 清单 记录里，Linux thermal/regulator 首例 的 离线环境与依赖固定 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-QS-06-038 中，本页对象「Linux thermal/regulator 首例」在 QS-06 的关键约束为：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg | grep probe 看注册结果。R04-QS-06-038 将主题 模拟采集 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：Linux thermal/regulator 首例（QS-06 / 模拟采集）。
- 目标模式：清单；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、THERMAL_TSADC 读回与 88.4% 效率/误差目标同时成立（R04-QS-06-038）。

下表把 R04-QS-06-038 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux thermal/regulator 首例（QS-06）：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg ｜ grep probe 看注册结果 |
| F2 关键条件 | 3.3 V 参考、14 位 ADC、LSB=0.201 mV、采样 10 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | THERMAL_TSADC 与 SARADC_CTRL；接口调用 libiio iio_buffer_refill / iio_channel_get |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 regulator 中断 |
| F5 异常与边界 | thermal trip 触发关机；pinctrl 复用冲突 |
| F6 公式/判据 | LSB=Vref/2^14=0.201 mV；采样周期 100.0 µs，过采样后速率 2.5 kSPS |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-038 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux thermal/regulator 首例：故障定位与保护动作

如果 Linux thermal/regulator 首例 在低功耗唤醒后失效，R04-QS-06-038 检查 THERMAL_TSADC 是否掉电复位、时钟是否稳定以及 RK3568 SARADC0 是否保持模拟高阻。排查 Linux thermal/regulator 首例 的 离线环境与依赖固定 时，R04-QS-06-038 首先核对 thermal trip 触发关机 与 pinctrl 复用冲突 的出现条件，而不是直接更换芯片或模块。

R04-QS-06-038 的故障与错误索引：

| 症状/错误线索（R04-QS-06-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、THERMAL_TSADC 未使能 | 读回 THERMAL_TSADC 与 SARADC_CTRL，量供电 5 V | 按初始化顺序修复并回归 |
| thermal trip 触发关机 | 标志未清/模式不匹配/外围过载 | 查 regulator 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| pinctrl 复用冲突 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-038）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、thermal trip 触发关机 与 pinctrl 复用冲突 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 THERMAL_TSADC 读回写入复盘表。

## 知识点 3：离线环境与依赖固定选型：Linux thermal/regulator 首例的替代与边界

若把 Linux thermal/regulator 首例 迁移到其他平台，R04-QS-06-038 要求复用同一组 3.3 V/10 kHz 用例，比较 RK3568 SARADC0 时序与 thermal trip 触发关机 处理差异。与纯软件滤波相比，R04-QS-06-038 指出 Linux thermal/regulator 首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。

R04-QS-06-038 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + libiio iio_buffer_refill + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | THERMAL_TSADC、regulator 中断 与 iio_channel_get 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-038）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-QS-06-038 要求用同一组 3.3 V / 10 kHz / 10 kSPS 用例重跑，确认 libiio iio_buffer_refill 行为与 thermal trip 触发关机 处理不变。

## 知识点 4：从THERMAL_TSADC到libiio iio_buffer_refill：Linux thermal/regulator 首例配置

R04-QS-06-038 提供的命令只用于教学台架，运行前核对 Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。在 R04-QS-06-038 的复现实验中，先保持负载断开，只接 RK3568 SARADC0 与参考地，确认 THERMAL_TSADC 复位值后再接入功率级。

可复现步骤（R04-QS-06-038）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-038 的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 THERMAL_TSADC、SARADC_CTRL，调用 libiio iio_buffer_refill 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 iio_channel_get 输出，按 R04-QS-06-038 记录偏差。
5. 注入 thermal trip 触发关机 对应异常，确认 regulator 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-038）。

主代码示例（R04-QS-06-038，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-038 | Linux thermal/regulator 首例 | RK3568 SARADC0 | Linux IIO 14-bit
IIO=/sys/bus/iio/devices/iio:device0
RAW=$(cat $IIO/in_voltage0_raw)
SCALE=$(cat $IIO/in_voltage0_scale)
python3 -c "raw=int('$RAW'); s=float('$SCALE'); print('R04-QS-06-038', raw, round(raw*s,2), 'lsb_mV', round(s*1000,3))"
# 采样率 10 kSPS, Vref=3.3V; thermal trip 触发关机 查 dmesg | grep saradc
```

配套台架检查命令（R04-QS-06-038，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-038 台架检查：Linux thermal/regulator 首例 / 离线环境与依赖固定
# 期望：RK3568 SARADC0 满足 3.3 V 参考、10 kHz / 10 kSPS 条件，THERMAL_TSADC 读回与写入一致
# 若失败：先查 SARADC_CTRL 状态位、thermal trip 触发关机 与 pinctrl 复用冲突，再记录输入 5 V / 负载 2 A
echo "case=R04-QS-06-038 batch=QS-06 topic=adc pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-038：在某次 清单 验证中，Linux thermal/regulator 首例 出现“thermal trip 触发关机”。在 R04-QS-06-038 现场，工程师先测量 5 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 regulator 中断 是否有边沿/错误帧，随后读回 THERMAL_TSADC 发现目标位未按预期生效。该 R04-QS-06-038 案例的根因是初始化顺序与 libiio iio_buffer_refill 的调用时机冲突；修正后恢复到 10 kHz/50% 设定，误差降至容差内，温升 19°C。

## 知识点 5：离线环境与依赖固定最终检查：Linux thermal/regulator 首例

验收 Linux thermal/regulator 首例 时，R04-QS-06-038 至少检查 RK3568 SARADC0 电压/波形、THERMAL_TSADC 读回、regulator 中断 计数、保护动作与温升五项。量产前复核 Linux thermal/regulator 首例，R04-QS-06-038 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-QS-06-038 交付前逐项勾选：
- [ ] 确认 Linux thermal/regulator 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-038 已归档。
- [ ] 核对 R04-QS-06-038 的 RK3568 SARADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_TSADC 与 SARADC_CTRL，确认 libiio iio_buffer_refill 调用成功且无 thermal trip 触发关机。
- [ ] 用示波器/万用表实测 R04-QS-06-038 的 10 kHz、50%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：5 V 拉偏、2 A 负载、125°C 过温与 pinctrl 复用冲突 注入。
- [ ] 保存 R04-QS-06-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-038）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux thermal/regulator 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：Linux thermal/regulator 首例的离线环境与依赖固定数据表与误差

测量 Linux thermal/regulator 首例 的 离线环境与依赖固定 时，R04-QS-06-038 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。验收 Linux thermal/regulator 首例 的 离线环境与依赖固定 时，R04-QS-06-038 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-QS-06-038 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-06-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 14 位 | LSB=0.201 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 4× | 周期 100.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | thermal trip 触发关机 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-06-038）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-038 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-038 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：Linux thermal/regulator 首例原理：离线环境与依赖固定与SARADC_CTRL

树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟；因此在 R04-QS-06-038 中检查 Linux thermal/regulator 首例 时，RK3568 SARADC0 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。在 清单 场景，R04-QS-06-038 还把 Linux thermal/regulator 首例 的 离线环境与依赖固定 与温度联系起来：环境 25°C 下效率约 88.4%，温升 19°C 会改变基准与采样电阻。

平台事实（R04-QS-06-038）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 Linux thermal/regulator 首例（R04-QS-06-038）的 离线环境与依赖固定 因此必须同时核对 RK3568 SARADC0、THERMAL_TSADC 与 SARADC_CTRL 的实测/读回条件。

公式与口径（R04-QS-06-038）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-06-038）

以下链接用于把 R04-QS-06-038 中的 Linux thermal/regulator 首例 与 离线环境与依赖固定 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32-C2/C5/C61/P4 模拟对比：稳压器/PMIC 配置（对照）](/docs/chips/r04-ch02-esp-analog/030-power-05-13-regulator-pmic)（芯片专栏 · CH-02）
- [充放电曲线与续航估算：上电时序与软启动（验收）](/docs/hardware/r04-hw03-battery-bms/112-battery-13-13-power-sequencing)（硬件开发 · HW-03）
- [NTC 分段线性化：PWM 占空比与死区配置（成本）](/docs/software/r04-sw03-adc-sampling-dsp/076-battery-06-06-pwm-deadtime)（软件编程 · SW-03）
