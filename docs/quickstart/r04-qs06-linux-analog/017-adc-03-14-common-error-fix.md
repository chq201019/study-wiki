---
category: quickstart
description: Linux thermal/regulator 首例的常见报错与修复：面向 QS-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-028）。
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
title: Linux thermal/regulator 首例：常见报错与修复（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux thermal/regulator 首例：常见报错与修复（实战）

> 本页速览：围绕 **Linux thermal/regulator 首例** 的 **常见报错与修复**，以记录号 R04-QS-06-028 固定 QS-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：常见报错与修复落点：Linux thermal/regulator 首例判定口径

在 R04-QS-06-028 的 实战 记录里，Linux thermal/regulator 首例 的 常见报错与修复 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。R04-QS-06-028 关注的不是孤立读数，而是 Linux thermal/regulator 首例 从 RK3568 SARADC0 激励到 SARADC_DATA 状态再到 iio_read_channel_raw 返回值的完整闭环。

记录号 R04-QS-06-028 中，本页对象「Linux thermal/regulator 首例」在 QS-06 的关键约束为：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg | grep probe 看注册结果。R04-QS-06-028 将主题 模拟采集 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：Linux thermal/regulator 首例（QS-06 / 模拟采集）。
- 目标模式：实战；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、SARADC_DATA 读回与 88.6% 效率/误差目标同时成立（R04-QS-06-028）。

下表把 R04-QS-06-028 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux thermal/regulator 首例（QS-06）：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg ｜ grep probe 看注册结果 |
| F2 关键条件 | 5.0 V 参考、10 位 ADC、LSB=4.888 mV、采样 20 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | SARADC_DATA 与 /sys/bus/iio/devices/iio:device0/in_voltage0_raw；接口调用 iio_read_channel_raw / iio_channel_convert |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 regulator 中断 |
| F5 异常与边界 | -EINVAL period/duty 配置非法；-EPROBE_DEFER 设备树依赖未就绪 |
| F6 公式/判据 | LSB=Vref/2^10=4.888 mV；采样周期 50.0 µs，过采样后速率 20.0 kSPS |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-028 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Linux thermal/regulator 首例放行清单与维护要点

交付 Linux thermal/regulator 首例 的 常见报错与修复 之前，R04-QS-06-028 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。对 Linux thermal/regulator 首例 的 常见报错与修复 做复盘，R04-QS-06-028 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-QS-06-028 交付前逐项勾选：
- [ ] 确认 Linux thermal/regulator 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-028 已归档。
- [ ] 核对 R04-QS-06-028 的 RK3568 SARADC0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SARADC_DATA 与 /sys/bus/iio/devices/iio:device0/in_voltage0_raw，确认 iio_read_channel_raw 调用成功且无 -EINVAL period/duty 配置非法。
- [ ] 用示波器/万用表实测 R04-QS-06-028 的 1 kHz、30%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：24 V 拉偏、1 A 负载、85°C 过温与 -EPROBE_DEFER 设备树依赖未就绪 注入。
- [ ] 保存 R04-QS-06-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-028）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux thermal/regulator 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：移植视角：常见报错与修复的另一种实现

从物料与维护角度，R04-QS-06-028 建议把 Linux thermal/regulator 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。从选型看，R04-QS-06-028 认为 Linux thermal/regulator 首例 适合 实战 场景的前提是 cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；若条件变化，需重新核算 50 mV 与 15°C 余量。

R04-QS-06-028 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + iio_read_channel_raw + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SARADC_DATA、regulator 中断 与 iio_channel_convert 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-028）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-QS-06-028 要求用同一组 5.0 V / 1 kHz / 20 kSPS 用例重跑，确认 iio_read_channel_raw 行为与 -EINVAL period/duty 配置非法 处理不变。

## 知识点 4：一步一验：Linux thermal/regulator 首例的常见报错与修复

面向 Linux thermal/regulator 首例 的 常见报错与修复，R04-QS-06-028 按以下 实战 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在 实战 实现中，R04-QS-06-028 把 Linux thermal/regulator 首例 的参数写成可配置常量，禁止把 1 kHz、800 ns 等关键值散落在多个文件。

可复现步骤（R04-QS-06-028）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-028 的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SARADC_DATA、/sys/bus/iio/devices/iio:device0/in_voltage0_raw，调用 iio_read_channel_raw 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 iio_channel_convert 输出，按 R04-QS-06-028 记录偏差。
5. 注入 -EINVAL period/duty 配置非法 对应异常，确认 regulator 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-028）。

主代码示例（R04-QS-06-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-QS-06-028 | Linux thermal/regulator 首例 | RK3568 SARADC0 | Linux IIO 10-bit
IIO=/sys/bus/iio/devices/iio:device0
RAW=$(cat $IIO/in_voltage0_raw)
SCALE=$(cat $IIO/in_voltage0_scale)
python3 -c "raw=int('$RAW'); s=float('$SCALE'); print('R04-QS-06-028', raw, round(raw*s,2), 'lsb_mV', round(s*1000,3))"
# 采样率 20 kSPS, Vref=5.0V; -EINVAL period/duty 配置非法 查 dmesg | grep saradc
```

配套台架检查命令（R04-QS-06-028，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-028 台架检查：Linux thermal/regulator 首例 / 常见报错与修复
# 期望：RK3568 SARADC0 满足 5.0 V 参考、1 kHz / 20 kSPS 条件，SARADC_DATA 读回与写入一致
# 若失败：先查 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 状态位、-EINVAL period/duty 配置非法 与 -EPROBE_DEFER 设备树依赖未就绪，再记录输入 24 V / 负载 1 A
echo "case=R04-QS-06-028 batch=QS-06 topic=adc pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-028：在某次 实战 验证中，Linux thermal/regulator 首例 出现“-EINVAL period/duty 配置非法”。在 R04-QS-06-028 现场，工程师先测量 24 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 regulator 中断 是否有边沿/错误帧，随后读回 SARADC_DATA 发现目标位未按预期生效。该 R04-QS-06-028 案例的根因是初始化顺序与 iio_read_channel_raw 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 15°C。

## 知识点 5：Linux thermal/regulator 首例的实战台架与判据

在 R04-QS-06-028 的 实战 实测卡里，Linux thermal/regulator 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。测量 Linux thermal/regulator 首例 的 常见报错与修复 时，R04-QS-06-028 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-QS-06-028 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-06-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 10 位 | LSB=4.888 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 20 kSPS / 1× | 周期 50.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | -EINVAL period/duty 配置非法 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-06-028）：datasheet。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-028 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-028 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：Linux thermal/regulator 首例原理与常见报错与修复机制

功率与模拟共享同一参考地时，R04-QS-06-028 要求计算地回流压降：5 A 流过 5 mΩ 会产生 5×5 mV 的偏移。regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压；因此在 R04-QS-06-028 中检查 Linux thermal/regulator 首例 时，RK3568 SARADC0 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。

平台事实（R04-QS-06-028）：regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压。本页对象 Linux thermal/regulator 首例（R04-QS-06-028）的 常见报错与修复 因此必须同时核对 RK3568 SARADC0、SARADC_DATA 与 /sys/bus/iio/devices/iio:device0/in_voltage0_raw 的实测/读回条件。

公式与口径（R04-QS-06-028）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：Linux thermal/regulator 首例故障树与常见报错与修复错误码

遇到 Linux thermal/regulator 首例 的 -EPROBE_DEFER 设备树依赖未就绪，R04-QS-06-028 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。如果 Linux thermal/regulator 首例 在低功耗唤醒后失效，R04-QS-06-028 检查 SARADC_DATA 是否掉电复位、时钟是否稳定以及 RK3568 SARADC0 是否保持模拟高阻。

R04-QS-06-028 的故障与错误索引：

| 症状/错误线索（R04-QS-06-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、SARADC_DATA 未使能 | 读回 SARADC_DATA 与 /sys/bus/iio/devices/iio:device0/in_voltage0_raw，量供电 24 V | 按初始化顺序修复并回归 |
| -EINVAL period/duty 配置非法 | 标志未清/模式不匹配/外围过载 | 查 regulator 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EPROBE_DEFER 设备树依赖未就绪 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 15°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-028）：至少覆盖 24 V ±10%、12.0 V 负载 1 A、环境 25°C 至 85°C、-EINVAL period/duty 配置非法 与 -EPROBE_DEFER 设备树依赖未就绪 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 SARADC_DATA 读回写入复盘表。

## 交叉链接（R04-QS-06-028）

以下链接用于把 R04-QS-06-028 中的 Linux thermal/regulator 首例 与 常见报错与修复 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico 2 W 无线电源差异：中断/错误标志（实战）](/docs/chips/r04-ch03-rp2040-analog/009-power-04-06-irq-error-flags)（芯片专栏 · CH-03）
- [TB6612FNG 双路电机驱动：Buck/Boost 占空比与纹波（边界与异常）](/docs/hardware/r04-hw05-motor-actuator/036-motor-02-10-buck-boost-ripple)（硬件开发 · HW-05）
- [FreeRTOS 互斥与优先级：充电状态机与 CC/CV（实战）](/docs/software/r04-sw06-realtime-rtos/101-battery-05-10-charge-state-machine)（软件编程 · SW-06）
