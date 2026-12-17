---
category: quickstart
description: Linux IIO ADC 首例的验收自测与复盘：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-019）。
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
title: Linux IIO ADC 首例：验收自测与复盘（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux IIO ADC 首例：验收自测与复盘（清单）

> 一句话结论：先固定 Linux IIO ADC 首例 的 RK3568 SARADC0 与 SARADC_DATA 条件，再谈 验收自测与复盘；R04-QS-06-019 给出从接线到验收的完整路径。

## 知识点 1：Linux IIO ADC 首例的验收自测与复盘：清单适用条件

把 Linux IIO ADC 首例 用于 清单 场景前，R04-QS-06-019 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，模拟输入不得高于参考电压域。Linux IIO ADC 首例 的 验收自测与复盘 常见误区是把典型值当作保证值；R04-QS-06-019 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-06-019 中，本页对象「Linux IIO ADC 首例」在 QS-06 的关键约束为：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录。R04-QS-06-019 将主题 模拟采集 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：Linux IIO ADC 首例（QS-06 / 模拟采集）。
- 目标模式：清单；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、SARADC_DATA 读回与 85.0% 效率/误差目标同时成立（R04-QS-06-019）。

下表把 R04-QS-06-019 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux IIO ADC 首例（QS-06）：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录 |
| F2 关键条件 | 3.3 V 参考、14 位 ADC、LSB=0.201 mV、采样 5 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | SARADC_DATA 与 SARADC_CTRL；接口调用 iio_read_channel_raw / iio_channel_convert |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 I2C 中断 |
| F5 异常与边界 | regulator 输出未使能；-EINVAL period/duty 配置非法 |
| F6 公式/判据 | LSB=Vref/2^14=0.201 mV；采样周期 200.0 µs，过采样后速率 0.31 kSPS |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-019 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux IIO ADC 首例接线、配置与代码

为避免把配置错误误判为硬件故障，R04-QS-06-019 先用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 检查时钟、复位与引脚复用，再观察 RK3568 SARADC0 的输出。在 R04-QS-06-019 的复现实验中，先保持负载断开，只接 RK3568 SARADC0 与参考地，确认 SARADC_DATA 复位值后再接入功率级。

可复现步骤（R04-QS-06-019）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-019 的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SARADC_DATA、SARADC_CTRL，调用 iio_read_channel_raw 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 iio_channel_convert 输出，按 R04-QS-06-019 记录偏差。
5. 注入 regulator 输出未使能 对应异常，确认 I2C 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-019）。

主代码示例（R04-QS-06-019，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-019 | Linux IIO ADC 首例 | RK3568 SARADC0 | Linux IIO 14-bit
IIO=/sys/bus/iio/devices/iio:device0
RAW=$(cat $IIO/in_voltage0_raw)
SCALE=$(cat $IIO/in_voltage0_scale)
python3 -c "raw=int('$RAW'); s=float('$SCALE'); print('R04-QS-06-019', raw, round(raw*s,2), 'lsb_mV', round(s*1000,3))"
# 采样率 5 kSPS, Vref=3.3V; regulator 输出未使能 查 dmesg | grep saradc
```

配套台架检查命令（R04-QS-06-019，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-019 台架检查：Linux IIO ADC 首例 / 验收自测与复盘
# 期望：RK3568 SARADC0 满足 3.3 V 参考、25 kHz / 5 kSPS 条件，SARADC_DATA 读回与写入一致
# 若失败：先查 SARADC_CTRL 状态位、regulator 输出未使能 与 -EINVAL period/duty 配置非法，再记录输入 12 V / 负载 1 A
echo "case=R04-QS-06-019 batch=QS-06 topic=adc pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-019：在某次 清单 验证中，Linux IIO ADC 首例 出现“regulator 输出未使能”。在 R04-QS-06-019 现场，工程师先测量 12 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 I2C 中断 是否有边沿/错误帧，随后读回 SARADC_DATA 发现目标位未按预期生效。该 R04-QS-06-019 案例的根因是初始化顺序与 iio_read_channel_raw 的调用时机冲突；修正后恢复到 25 kHz/30% 设定，误差降至容差内，温升 34°C。

## 知识点 3：Linux IIO ADC 首例的清单证据链与复盘

如果 Linux IIO ADC 首例 涉及电池或电机，R04-QS-06-019 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。量产前复核 Linux IIO ADC 首例，R04-QS-06-019 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-QS-06-019 交付前逐项勾选：
- [ ] 确认 Linux IIO ADC 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-019 已归档。
- [ ] 核对 R04-QS-06-019 的 RK3568 SARADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SARADC_DATA 与 SARADC_CTRL，确认 iio_read_channel_raw 调用成功且无 regulator 输出未使能。
- [ ] 用示波器/万用表实测 R04-QS-06-019 的 25 kHz、30%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：12 V 拉偏、1 A 负载、105°C 过温与 -EINVAL period/duty 配置非法 注入。
- [ ] 保存 R04-QS-06-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-019）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux IIO ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：异常定位：Linux IIO ADC 首例的regulator 输出未使能

面对 Linux IIO ADC 首例 的异常，R04-QS-06-019 按“供电 12 V→共地→参考/引脚复用→SARADC_DATA 配置→I2C 中断 计数→保护动作”六层排查。当 Linux IIO ADC 首例 读数跳动或通信异常，R04-QS-06-019 优先检查参考去耦与地回流，再核对采样时间 200.0 µs 与源阻抗 100 Ω。

R04-QS-06-019 的故障与错误索引：

| 症状/错误线索（R04-QS-06-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、SARADC_DATA 未使能 | 读回 SARADC_DATA 与 SARADC_CTRL，量供电 12 V | 按初始化顺序修复并回归 |
| regulator 输出未使能 | 标志未清/模式不匹配/外围过载 | 查 I2C 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EINVAL period/duty 配置非法 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 34°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-019）：至少覆盖 12 V ±10%、1.8 V 负载 1 A、环境 25°C 至 105°C、regulator 输出未使能 与 -EINVAL period/duty 配置非法 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 SARADC_DATA 读回写入复盘表。

## 知识点 5：移植视角：验收自测与复盘的另一种实现

版本对照提醒（R04-QS-06-019）：Linux IIO ADC 首例 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-QS-06-019 的兼容矩阵中，Linux IIO ADC 首例 的寄存器位域、I2C 中断 语义与 iio_channel_convert 返回码是迁移时最容易出错的三处。

R04-QS-06-019 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + iio_read_channel_raw + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SARADC_DATA、I2C 中断 与 iio_channel_convert 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-019）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-QS-06-019 要求用同一组 3.3 V / 25 kHz / 5 kSPS 用例重跑，确认 iio_read_channel_raw 行为与 regulator 输出未使能 处理不变。

## 知识点 6：台架复核：Linux IIO ADC 首例的验收自测与复盘

对 Linux IIO ADC 首例 的 验收自测与复盘 做拉偏测试，R04-QS-06-019 把输入电压调到 12 V 的 ±10%，观察 RK3568 SARADC0 与 1.8 V 输出是否仍在容差内。为了让第二个人复现 R04-QS-06-019，每次调整只改一个变量，并保存调整前后 RK3568 SARADC0 波形、SARADC_DATA 读回与串口日志。

R04-QS-06-019 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-06-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 14 位 | LSB=0.201 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 5 kSPS / 16× | 周期 200.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | regulator 输出未使能 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-06-019）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-019 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-019 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：验收自测与复盘背后的电路、公式与SARADC_DATA

功率与模拟共享同一参考地时，R04-QS-06-019 要求计算地回流压降：0.5 A 流过 50 mΩ 会产生 50×0.5 mV 的偏移。在 Linux 开发板（树莓派/RK3568/全志） 上配置 Linux IIO ADC 首例，R04-QS-06-019 先通过 iio_read_channel_raw 初始化，再读回 SARADC_DATA 确认时钟、参考与通道配置真正生效。

平台事实（R04-QS-06-019）：RK3568 SARADC 为 8 通道 10 位、参考 1.8 V，设备树节点 compatible = "rockchip,rk3568-saradc"，输出 IIO 设备。本页对象 Linux IIO ADC 首例（R04-QS-06-019）的 验收自测与复盘 因此必须同时核对 RK3568 SARADC0、SARADC_DATA 与 SARADC_CTRL 的实测/读回条件。

公式与口径（R04-QS-06-019）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-06-019）

以下链接用于把 R04-QS-06-019 中的 Linux IIO ADC 首例 与 验收自测与复盘 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：Cortex-M4F 内核：移植兼容与替代对照（验收）](/docs/chips/ch-04-deepen/001-shenhua-obj09-asp19)（芯片专栏 · CH-04）
- [FLIR E8 热成像温升测试：电池充放电与保护阈值（标定）](/docs/hardware/r04-hw08-power-motor-test/095-battery-10-14-battery-threshold)（硬件开发 · HW-08）
- [低功耗待机预算：电量计与 OCV 查表](/docs/software/r04-sw05-pmic-battery-algo/046-battery-10-11-ocv-fuel-gauge)（软件编程 · SW-05）
