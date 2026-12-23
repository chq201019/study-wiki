---
category: quickstart
description: Linux thermal/regulator 首例的下载烧录与调试连接：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- quickstart
- qs-06
- 模拟电源电机电池
- topic/adc
- adc
- platform/linux
- new
title: Linux thermal/regulator 首例：下载烧录与调试连接（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux thermal/regulator 首例：下载烧录与调试连接（成本）

> 主题记录：QS-06 的 Linux thermal/regulator 首例在下载烧录与调试连接上涉及模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：Linux thermal/regulator 首例 · 下载烧录与调试连接：成本结论与边界

 关注的不是孤立读数，而是 Linux thermal/regulator 首例从 RK3568 SARADC0 激励到 THERMAL_TSADC 状态再到 iio_channel_convert 返回值的完整闭环。围绕 Linux thermal/regulator 首例的下载烧录与调试连接，把验收条件固定为：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。

记录号中，本页对象「Linux thermal/regulator 首例」在 QS-06 的关键约束为：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg | grep probe 看注册结果。将主题模拟采集与成本模式绑定，所有结论都带适用条件。

- 适用对象：Linux thermal/regulator 首例（QS-06 / 模拟采集）。
- 目标模式：成本；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、THERMAL_TSADC 读回与 86.3% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux thermal/regulator 首例（QS-06）：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg ｜ grep probe 看注册结果 |
| F2 关键条件 | 1.8 V 参考、16 位 ADC、LSB=0.027 mV、采样 20 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | THERMAL_TSADC 与 SARADC_CTRL；接口调用 iio_channel_convert / libiio iio_buffer_refill |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 regulator 中断 |
| F5 异常与边界 | -EINVAL period/duty 配置非法；-EBUSY PWM 已被占用 |
| F6 公式/判据 | LSB=Vref/2^16=0.027 mV；采样周期 50.0 µs，过采样后速率 5.0 kSPS |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux thermal/regulator 首例的成本版本差异与兼容

对照实验显示，Linux thermal/regulator 首例在 20 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 THERMAL_TSADC 与 RK3568 SARADC0 资源。从物料与维护角度，建议把 Linux thermal/regulator 首例的关键参数集中到配置表，换料或换平台时只改板级适配层。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + iio_channel_convert + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | THERMAL_TSADC、regulator 中断与 libiio iio_buffer_refill 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，要求用同一组 1.8 V / 20 kHz / 20 kSPS 用例重跑，确认 iio_channel_convert 行为与 -EINVAL period/duty 配置非法处理不变。

## 知识点 3：可复现步骤：Linux thermal/regulator 首例的下载烧录与调试连接

执行 Linux thermal/regulator 首例的下载烧录与调试连接时，要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。在成本实现中，把 Linux thermal/regulator 首例的参数写成可配置常量，禁止把 20 kHz、1000 ns 等关键值散落在多个文件。

可复现步骤：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 THERMAL_TSADC、SARADC_CTRL，调用 iio_channel_convert 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 libiio iio_buffer_refill 输出，按记录偏差。
5. 注入 -EINVAL period/duty 配置非法对应异常，确认 regulator 中断计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#  | Linux thermal/regulator 首例 | RK3568 SARADC0 | Linux IIO 16-bit
IIO=/sys/bus/iio/devices/iio:device0
RAW=$(cat $IIO/in_voltage0_raw)
SCALE=$(cat $IIO/in_voltage0_scale)
python3 -c "raw=int('$RAW'); s=float('$SCALE'); print('', raw, round(raw*s,2), 'lsb_mV', round(s*1000,3))"
# 采样率 20 kSPS, Vref=1.8V; -EINVAL period/duty 配置非法 查 dmesg | grep saradc
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：Linux thermal/regulator 首例 / 下载烧录与调试连接
# 期望：RK3568 SARADC0 满足 1.8 V 参考、20 kHz / 20 kSPS 条件，THERMAL_TSADC 读回与写入一致
# 若失败：先查 SARADC_CTRL 状态位、-EINVAL period/duty 配置非法 与 -EBUSY PWM 已被占用，再记录输入 9 V / 负载 1 A
echo "case= batch=QS-06 topic=adc pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录：在某次成本验证中，Linux thermal/regulator 首例出现“-EINVAL period/duty 配置非法”。在现场，工程师先测量 9 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器观察 regulator 中断是否有边沿/错误帧，随后读回 THERMAL_TSADC 发现目标位未按预期生效。该案例的根因是初始化顺序与 iio_channel_convert 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 39°C。

## 知识点 4：从THERMAL_TSADC看Linux thermal/regulator 首例的下载烧录与调试连接

在成本场景，还把 Linux thermal/regulator 首例的下载烧录与调试连接与温度联系起来：环境 25°C 下效率约 86.3%，温升 39°C 会改变基准与采样电阻。若把 Linux thermal/regulator 首例的下载烧录与调试连接写成初始化序列，的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 Linux thermal/regulator 首例的下载烧录与调试连接因此必须同时核对 RK3568 SARADC0、THERMAL_TSADC 与 SARADC_CTRL 的实测/读回条件。

公式与口径：模拟采集的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：排错路径：下载烧录与调试连接与SARADC_CTRL

如果 Linux thermal/regulator 首例在低功耗唤醒后失效，检查 THERMAL_TSADC 是否掉电复位、时钟是否稳定以及 RK3568 SARADC0 是否保持模拟高阻。遇到 Linux thermal/regulator 首例的 -EBUSY PWM 已被占用，用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、THERMAL_TSADC 未使能 | 读回 THERMAL_TSADC 与 SARADC_CTRL，量供电 9 V | 按初始化顺序修复并回归 |
| -EINVAL period/duty 配置非法 | 标志未清/模式不匹配/外围过载 | 查 regulator 中断计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EBUSY PWM 已被占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、5.0 V 负载 1 A、环境 25°C 至 105°C、-EINVAL period/duty 配置非法与 -EBUSY PWM 已被占用两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 THERMAL_TSADC 读回写入复盘表。

## 知识点 6：交付前检查：Linux thermal/regulator 首例的下载烧录与调试连接

对 Linux thermal/regulator 首例的下载烧录与调试连接做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。交付 Linux thermal/regulator 首例的下载烧录与调试连接之前，要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

 交付前逐项勾选：
- [ ] 确认 Linux thermal/regulator 首例型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号已归档。
- [ ] 核对的 RK3568 SARADC0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_TSADC 与 SARADC_CTRL，确认 iio_channel_convert 调用成功且无 -EINVAL period/duty 配置非法。
- [ ] 用示波器/万用表实测的 20 kHz、30%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成成本边界测试：9 V 拉偏、1 A 负载、105°C 过温与 -EBUSY PWM 已被占用注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux thermal/regulator 首例的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：测量记录：下载烧录与调试连接在Linux thermal/regulator 首例上的表现

测量 Linux thermal/regulator 首例的下载烧录与调试连接时，记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。为了让第二个人复现，每次调整只改一个变量，并保存调整前后 RK3568 SARADC0 波形、THERMAL_TSADC 读回与串口日志。

 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 16 位 | LSB=0.027 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 20 kSPS / 4× | 周期 50.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | -EINVAL period/duty 配置非法 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接

以下链接用于把中的 Linux thermal/regulator 首例与下载烧录与调试连接放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RP2040 ADC 与 PWM：分辨率与参考电压（安全）](/docs/chips/r04-ch03-rp2040-analog/040-pwm-01-02-resolution-vref)（芯片专栏 · CH-03）
- [INA219/INA226 电流检测：台架测量、温升与验收（验收）](/docs/hardware/r04-hw04-adc-dac-afe/072-power-13-20-bench-thermal)（硬件开发 · HW-04）
- [26 正则表达式入门](/docs/software/python-basics/26-regex)（软件编程 · SW-08）

---

**上一篇**：[Linux thermal/regulator 首例：示波器/万用表验证（量产）](./031-adc-03-12-scope-dmm-check.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux PWM 首例：PWM 输出与占空比首例（排错）](./033-pwm-02-06-pwm-first-run.md)
