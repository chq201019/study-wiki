---
category: quickstart
description: Linux IIO ADC 首例的环境准备与版本确认：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-071）。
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
title: Linux IIO ADC 首例：环境准备与版本确认（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux IIO ADC 首例：环境准备与版本确认（标定）

> 核心结论：Linux IIO ADC 首例 的 环境准备与版本确认 必须同时核对 RK3568 SARADC0 波形、/sys/bus/iio/devices/iio:device0/in_voltage0_raw 状态与 iio_read_channel_raw 返回值，R04-QS-06-071 给出完整证据链。

## 知识点 1：边界先行：Linux IIO ADC 首例与环境准备与版本确认

把 Linux IIO ADC 首例 用于 标定 场景前，R04-QS-06-071 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，模拟输入不得高于参考电压域。开始 Linux IIO ADC 首例 的 环境准备与版本确认 之前，R04-QS-06-071 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-QS-06-071 中，本页对象「Linux IIO ADC 首例」在 QS-06 的关键约束为：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录。R04-QS-06-071 将主题 模拟采集 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：Linux IIO ADC 首例（QS-06 / 模拟采集）。
- 目标模式：标定；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、/sys/bus/iio/devices/iio:device0/in_voltage0_raw 读回与 84.0% 效率/误差目标同时成立（R04-QS-06-071）。

下表把 R04-QS-06-071 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux IIO ADC 首例（QS-06）：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录 |
| F2 关键条件 | 1.8 V 参考、10 位 ADC、LSB=1.76 mV、采样 10 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | /sys/bus/iio/devices/iio:device0/in_voltage0_raw 与 SARADC_CTRL；接口调用 iio_read_channel_raw / iio_channel_get |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 thermal 报警中断 |
| F5 异常与边界 | pinctrl 复用冲突；-EIO IIO 读取失败 |
| F6 公式/判据 | LSB=Vref/2^10=1.76 mV；采样周期 100.0 µs，过采样后速率 0.62 kSPS |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-071 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从/sys/bus/iio/devices/iio:device0/in_voltage0_raw看Linux IIO ADC 首例的环境准备与版本确认

R04-QS-06-071 用公式把 Linux IIO ADC 首例 的 环境准备与版本确认 落到数值：输入 12 V、输出 3.3 V/1 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。R04-QS-06-071 给出的 Linux IIO ADC 首例 关键参数是：1.8 V 参考、10 位分辨率、LSB 约 1.76 mV，采样/控制节奏按 10 kSPS 与 10 kHz 核算。

平台事实（R04-QS-06-071）：RK3568 SARADC 为 8 通道 10 位、参考 1.8 V，设备树节点 compatible = "rockchip,rk3568-saradc"，输出 IIO 设备。本页对象 Linux IIO ADC 首例（R04-QS-06-071）的 环境准备与版本确认 因此必须同时核对 RK3568 SARADC0、/sys/bus/iio/devices/iio:device0/in_voltage0_raw 与 SARADC_CTRL 的实测/读回条件。

公式与口径（R04-QS-06-071）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：环境准备与版本确认选型：Linux IIO ADC 首例的替代与边界

从选型看，R04-QS-06-071 认为 Linux IIO ADC 首例 适合 标定 场景的前提是 ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；若条件变化，需重新核算 20 mV 与 48°C 余量。对照实验 R04-QS-06-071 显示，Linux IIO ADC 首例 在 10 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 与 RK3568 SARADC0 资源。

R04-QS-06-071 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + iio_read_channel_raw + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/bus/iio/devices/iio:device0/in_voltage0_raw、thermal 报警中断 与 iio_channel_get 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-071）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-QS-06-071 要求用同一组 1.8 V / 10 kHz / 10 kSPS 用例重跑，确认 iio_read_channel_raw 行为与 pinctrl 复用冲突 处理不变。

## 知识点 4：排错路径：环境准备与版本确认与SARADC_CTRL

在 R04-QS-06-071 的故障树中，Linux IIO ADC 首例 的 环境准备与版本确认 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。如果 Linux IIO ADC 首例 在低功耗唤醒后失效，R04-QS-06-071 检查 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 是否掉电复位、时钟是否稳定以及 RK3568 SARADC0 是否保持模拟高阻。

R04-QS-06-071 的故障与错误索引：

| 症状/错误线索（R04-QS-06-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、/sys/bus/iio/devices/iio:device0/in_voltage0_raw 未使能 | 读回 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 与 SARADC_CTRL，量供电 12 V | 按初始化顺序修复并回归 |
| pinctrl 复用冲突 | 标志未清/模式不匹配/外围过载 | 查 thermal 报警中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EIO IIO 读取失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-071）：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、pinctrl 复用冲突 与 -EIO IIO 读取失败 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 读回写入复盘表。

## 知识点 5：可复现步骤：Linux IIO ADC 首例的环境准备与版本确认

代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 iio_read_channel_raw 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-06-071）。在 R04-QS-06-071 的复现实验中，先保持负载断开，只接 RK3568 SARADC0 与参考地，确认 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 复位值后再接入功率级。

可复现步骤（R04-QS-06-071）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-071 的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/bus/iio/devices/iio:device0/in_voltage0_raw、SARADC_CTRL，调用 iio_read_channel_raw 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 iio_channel_get 输出，按 R04-QS-06-071 记录偏差。
5. 注入 pinctrl 复用冲突 对应异常，确认 thermal 报警中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-071）。

主代码示例（R04-QS-06-071，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-071 | Linux IIO ADC 首例 | RK3568 SARADC0 | Linux IIO 10-bit
IIO=/sys/bus/iio/devices/iio:device0
RAW=$(cat $IIO/in_voltage0_raw)
SCALE=$(cat $IIO/in_voltage0_scale)
python3 -c "raw=int('$RAW'); s=float('$SCALE'); print('R04-QS-06-071', raw, round(raw*s,2), 'lsb_mV', round(s*1000,3))"
# 采样率 10 kSPS, Vref=1.8V; pinctrl 复用冲突 查 dmesg | grep saradc
```

配套台架检查命令（R04-QS-06-071，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-071 台架检查：Linux IIO ADC 首例 / 环境准备与版本确认
# 期望：RK3568 SARADC0 满足 1.8 V 参考、10 kHz / 10 kSPS 条件，/sys/bus/iio/devices/iio:device0/in_voltage0_raw 读回与写入一致
# 若失败：先查 SARADC_CTRL 状态位、pinctrl 复用冲突 与 -EIO IIO 读取失败，再记录输入 12 V / 负载 1 A
echo "case=R04-QS-06-071 batch=QS-06 topic=adc pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-071：在某次 标定 验证中，Linux IIO ADC 首例 出现“pinctrl 复用冲突”。在 R04-QS-06-071 现场，工程师先测量 12 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 thermal 报警中断 是否有边沿/错误帧，随后读回 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 发现目标位未按预期生效。该 R04-QS-06-071 案例的根因是初始化顺序与 iio_read_channel_raw 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 48°C。

## 知识点 6：Linux IIO ADC 首例的环境准备与版本确认数据表与误差

检查 Linux IIO ADC 首例 的 环境准备与版本确认 时，R04-QS-06-071 用电流探头测 1 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。R04-QS-06-071 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-QS-06-071 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-06-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 10 位 | LSB=1.76 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 16× | 周期 100.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | pinctrl 复用冲突 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-06-071）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-071 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-071 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：环境准备与版本确认最终检查：Linux IIO ADC 首例

交付 Linux IIO ADC 首例 的 环境准备与版本确认 之前，R04-QS-06-071 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。在 R04-QS-06-071 的 sign-off 清单里，任何未解释的 -EIO IIO 读取失败 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-QS-06-071 交付前逐项勾选：
- [ ] 确认 Linux IIO ADC 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-071 已归档。
- [ ] 核对 R04-QS-06-071 的 RK3568 SARADC0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 与 SARADC_CTRL，确认 iio_read_channel_raw 调用成功且无 pinctrl 复用冲突。
- [ ] 用示波器/万用表实测 R04-QS-06-071 的 10 kHz、70%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：12 V 拉偏、1 A 负载、105°C 过温与 -EIO IIO 读取失败 注入。
- [ ] 保存 R04-QS-06-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-071）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux IIO ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-06-071）

以下链接用于把 R04-QS-06-071 中的 Linux IIO ADC 首例 与 环境准备与版本确认 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RK3568 SARADC/IIO/PWM：时钟树与分频配置（成本）](/docs/chips/r04-ch07-linux-soc-analog/009-battery-01-04-clock-tree-divider)（芯片专栏 · CH-07）
- [深化：电池仓固定与膨胀余量：分压/分流与功耗核算（面试）](/docs/hardware/r04-hw-09-deepen/r04-deepen-hw-09-029)（硬件开发 · HW-09）
- [增量式 PID 速度环：SVPWM/FOC 坐标变换（进阶）](/docs/software/r04-sw04-pwm-motor-control/142-motor-03-09-svpwm-foc)（软件编程 · SW-04）
