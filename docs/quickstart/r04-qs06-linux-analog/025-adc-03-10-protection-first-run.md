---
category: quickstart
description: Linux thermal/regulator 首例的保护阈值与故障注入：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-036）。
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
title: Linux thermal/regulator 首例：保护阈值与故障注入（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux thermal/regulator 首例：保护阈值与故障注入（边界与异常）

> 核心结论：Linux thermal/regulator 首例 的 保护阈值与故障注入 必须同时核对 RK3568 SARADC0 波形、SARADC_CTRL 状态与 libiio iio_buffer_refill 返回值，R04-QS-06-036 给出完整证据链。

## 知识点 1：Linux thermal/regulator 首例的边界与异常结论与保护阈值与故障注入前提

在 R04-QS-06-036 中，Linux thermal/regulator 首例 的 保护阈值与故障注入 被量化成可测指标：5.0 V 参考、20 kHz 开关频率与 80 mV 级纹波预算。面向 Linux thermal/regulator 首例 的 保护阈值与故障注入，R04-QS-06-036 不采用“应该能通”的判断，而要求给出 RK3568 SARADC0 波形、SARADC_CTRL 读回与误差记录三类证据。

记录号 R04-QS-06-036 中，本页对象「Linux thermal/regulator 首例」在 QS-06 的关键约束为：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg | grep probe 看注册结果。R04-QS-06-036 将主题 模拟采集 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：Linux thermal/regulator 首例（QS-06 / 模拟采集）。
- 目标模式：边界与异常；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、SARADC_CTRL 读回与 86.9% 效率/误差目标同时成立（R04-QS-06-036）。

下表把 R04-QS-06-036 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux thermal/regulator 首例（QS-06）：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg ｜ grep probe 看注册结果 |
| F2 关键条件 | 5.0 V 参考、16 位 ADC、LSB=0.076 mV、采样 2 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | SARADC_CTRL 与 THERMAL_TSADC；接口调用 libiio iio_buffer_refill / iio_channel_get |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 IIO 触发中断 |
| F5 异常与边界 | thermal trip 触发关机；-EPROBE_DEFER 设备树依赖未就绪 |
| F6 公式/判据 | LSB=Vref/2^16=0.076 mV；采样周期 500.0 µs，过采样后速率 0.5 kSPS |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-036 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：Linux thermal/regulator 首例的保护阈值与故障注入

面向后续维护，R04-QS-06-036 在文档中写明 SARADC_CTRL 的敏感位、RK3568 SARADC0 的复用冲突与 thermal trip 触发关机 的恢复步骤，避免误改。验收 Linux thermal/regulator 首例 时，R04-QS-06-036 至少检查 RK3568 SARADC0 电压/波形、SARADC_CTRL 读回、IIO 触发中断 计数、保护动作与温升五项。

R04-QS-06-036 交付前逐项勾选：
- [ ] 确认 Linux thermal/regulator 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-036 已归档。
- [ ] 核对 R04-QS-06-036 的 RK3568 SARADC0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SARADC_CTRL 与 THERMAL_TSADC，确认 libiio iio_buffer_refill 调用成功且无 thermal trip 触发关机。
- [ ] 用示波器/万用表实测 R04-QS-06-036 的 20 kHz、20%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：24 V 拉偏、2 A 负载、85°C 过温与 -EPROBE_DEFER 设备树依赖未就绪 注入。
- [ ] 保存 R04-QS-06-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-036）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux thermal/regulator 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：Linux thermal/regulator 首例：故障定位与保护动作

若 Linux thermal/regulator 首例 的 保护阈值与故障注入 只在带载时失败，R04-QS-06-036 会对比空载与 2 A 负载的 SARADC_CTRL 读回、波形和温升差异。当 Linux thermal/regulator 首例 读数跳动或通信异常，R04-QS-06-036 优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。

R04-QS-06-036 的故障与错误索引：

| 症状/错误线索（R04-QS-06-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、SARADC_CTRL 未使能 | 读回 SARADC_CTRL 与 THERMAL_TSADC，量供电 24 V | 按初始化顺序修复并回归 |
| thermal trip 触发关机 | 标志未清/模式不匹配/外围过载 | 查 IIO 触发中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EPROBE_DEFER 设备树依赖未就绪 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 32°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-036）：至少覆盖 24 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、thermal trip 触发关机 与 -EPROBE_DEFER 设备树依赖未就绪 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 SARADC_CTRL 读回写入复盘表。

## 知识点 4：保护阈值与故障注入背后的电路、公式与SARADC_CTRL

R04-QS-06-036 用公式把 Linux thermal/regulator 首例 的 保护阈值与故障注入 落到数值：输入 24 V、输出 3.3 V/2 A 时，理想占空比约 3.3/24，实际需补偿压降与死区。对 Linux thermal/regulator 首例 的 保护阈值与故障注入，R04-QS-06-036 把信号链拆成前端调理、SARADC_CTRL 采样/定时与 iio_channel_get 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-QS-06-036）：regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压。本页对象 Linux thermal/regulator 首例（R04-QS-06-036）的 保护阈值与故障注入 因此必须同时核对 RK3568 SARADC0、SARADC_CTRL 与 THERMAL_TSADC 的实测/读回条件。

公式与口径（R04-QS-06-036）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：Linux thermal/regulator 首例接线、配置与代码

代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 libiio iio_buffer_refill 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-06-036）。接线前在 R04-QS-06-036 中用万用表确认 24 V 电源极性、共地与 RK3568 SARADC0 无短路，再上电执行 libiio iio_buffer_refill 初始化。

可复现步骤（R04-QS-06-036）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-036 的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SARADC_CTRL、THERMAL_TSADC，调用 libiio iio_buffer_refill 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 iio_channel_get 输出，按 R04-QS-06-036 记录偏差。
5. 注入 thermal trip 触发关机 对应异常，确认 IIO 触发中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-036）。

主代码示例（R04-QS-06-036，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-036 | Linux thermal/regulator 首例 | RK3568 SARADC0 | Linux IIO 16-bit
IIO=/sys/bus/iio/devices/iio:device0
RAW=$(cat $IIO/in_voltage0_raw)
SCALE=$(cat $IIO/in_voltage0_scale)
python3 -c "raw=int('$RAW'); s=float('$SCALE'); print('R04-QS-06-036', raw, round(raw*s,2), 'lsb_mV', round(s*1000,3))"
# 采样率 2 kSPS, Vref=5.0V; thermal trip 触发关机 查 dmesg | grep saradc
```

配套台架检查命令（R04-QS-06-036，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-036 台架检查：Linux thermal/regulator 首例 / 保护阈值与故障注入
# 期望：RK3568 SARADC0 满足 5.0 V 参考、20 kHz / 2 kSPS 条件，SARADC_CTRL 读回与写入一致
# 若失败：先查 THERMAL_TSADC 状态位、thermal trip 触发关机 与 -EPROBE_DEFER 设备树依赖未就绪，再记录输入 24 V / 负载 2 A
echo "case=R04-QS-06-036 batch=QS-06 topic=adc pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-036：在某次 边界与异常 验证中，Linux thermal/regulator 首例 出现“thermal trip 触发关机”。在 R04-QS-06-036 现场，工程师先测量 24 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 IIO 触发中断 是否有边沿/错误帧，随后读回 SARADC_CTRL 发现目标位未按预期生效。该 R04-QS-06-036 案例的根因是初始化顺序与 libiio iio_buffer_refill 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 32°C。

## 知识点 6：移植视角：保护阈值与故障注入的另一种实现

从选型看，R04-QS-06-036 认为 Linux thermal/regulator 首例 适合 边界与异常 场景的前提是 cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；若条件变化，需重新核算 80 mV 与 32°C 余量。若把 Linux thermal/regulator 首例 迁移到其他平台，R04-QS-06-036 要求复用同一组 5.0 V/20 kHz 用例，比较 RK3568 SARADC0 时序与 thermal trip 触发关机 处理差异。

R04-QS-06-036 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + libiio iio_buffer_refill + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SARADC_CTRL、IIO 触发中断 与 iio_channel_get 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-036）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-QS-06-036 要求用同一组 5.0 V / 20 kHz / 2 kSPS 用例重跑，确认 libiio iio_buffer_refill 行为与 thermal trip 触发关机 处理不变。

## 知识点 7：Linux thermal/regulator 首例的边界与异常台架与判据

验收 Linux thermal/regulator 首例 的 保护阈值与故障注入 时，R04-QS-06-036 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R04-QS-06-036 的 边界与异常 实测卡里，Linux thermal/regulator 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-QS-06-036 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-06-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 16 位 | LSB=0.076 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 4× | 周期 500.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | thermal trip 触发关机 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-06-036）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-036 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-036 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-06-036）

以下链接用于把 R04-QS-06-036 中的 Linux thermal/regulator 首例 与 保护阈值与故障注入 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32F4 三 ADC 与双 DAC：DMA 通道与双缓冲（复盘）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-025)（芯片专栏 · CH-01）
- [深化：INA219/INA226 电流检测：电量计与均衡策略（量产）](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-026)（硬件开发 · HW-04）
- [电流环与下桥分流采样：定点/浮点与单位换算（成本）](/docs/software/r04-sw04-pwm-motor-control/075-pwm-06-02-fixed-point-units)（软件编程 · SW-04）
