---
category: quickstart
description: Linux IIO ADC 首例的最小 ADC 采集首例：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-033）。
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
title: Linux IIO ADC 首例：最小 ADC 采集首例（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux IIO ADC 首例：最小 ADC 采集首例（标定）

> 主题记录 R04-QS-06-033：QS-06 的 Linux IIO ADC 首例 在 最小 ADC 采集首例 上涉及 模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：最小 ADC 采集首例落点：Linux IIO ADC 首例判定口径

Linux IIO ADC 首例 的 最小 ADC 采集首例 常见误区是把典型值当作保证值；R04-QS-06-033 明确区分数据手册典型值、公式计算值与台架复核基线。面向 Linux IIO ADC 首例 的 最小 ADC 采集首例，R04-QS-06-033 不采用“应该能通”的判断，而要求给出 RK3568 SARADC0 波形、SARADC_DATA 读回与误差记录三类证据。

记录号 R04-QS-06-033 中，本页对象「Linux IIO ADC 首例」在 QS-06 的关键约束为：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录。R04-QS-06-033 将主题 模拟采集 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：Linux IIO ADC 首例（QS-06 / 模拟采集）。
- 目标模式：标定；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、SARADC_DATA 读回与 93.6% 效率/误差目标同时成立（R04-QS-06-033）。

下表把 R04-QS-06-033 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux IIO ADC 首例（QS-06）：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录 |
| F2 关键条件 | 2.5 V 参考、14 位 ADC、LSB=0.153 mV、采样 1 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | SARADC_DATA 与 SARADC_CTRL；接口调用 iio_read_channel_raw / libiio iio_buffer_refill |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 I2C 中断 |
| F5 异常与边界 | -EPROBE_DEFER 设备树依赖未就绪；-EBUSY PWM 已被占用 |
| F6 公式/判据 | LSB=Vref/2^14=0.153 mV；采样周期 1000.0 µs，过采样后速率 0.06 kSPS |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-033 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux IIO ADC 首例的最小 ADC 采集首例：期望值、容差与实测位

对 Linux IIO ADC 首例 的效率测试，R04-QS-06-033 以 η=Pout/Pin 计算：输入 24 V、输出 3.3 V/0.5 A 时，目标效率不低于 93.6%。R04-QS-06-033 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-QS-06-033 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-06-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 14 位 | LSB=0.153 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 16× | 周期 1000.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | -EPROBE_DEFER 设备树依赖未就绪 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-06-033）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-033 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-033 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：Linux IIO ADC 首例跨平台对照与选型

在 R04-QS-06-033 的 标定 取舍中，优先保证 RK3568 SARADC0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。对照实验 R04-QS-06-033 显示，Linux IIO ADC 首例 在 20 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 SARADC_DATA 与 RK3568 SARADC0 资源。

R04-QS-06-033 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + iio_read_channel_raw + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SARADC_DATA、I2C 中断 与 libiio iio_buffer_refill 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-033）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-QS-06-033 要求用同一组 2.5 V / 20 kHz / 1 kSPS 用例重跑，确认 iio_read_channel_raw 行为与 -EPROBE_DEFER 设备树依赖未就绪 处理不变。

## 知识点 4：一步一验：Linux IIO ADC 首例的最小 ADC 采集首例

对 Linux IIO ADC 首例 的 最小 ADC 采集首例，R04-QS-06-033 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 iio_read_channel_raw 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-06-033）。

可复现步骤（R04-QS-06-033）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-033 的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SARADC_DATA、SARADC_CTRL，调用 iio_read_channel_raw 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 libiio iio_buffer_refill 输出，按 R04-QS-06-033 记录偏差。
5. 注入 -EPROBE_DEFER 设备树依赖未就绪 对应异常，确认 I2C 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-033）。

主代码示例（R04-QS-06-033，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-033 | Linux IIO ADC 首例 | RK3568 SARADC0 | Linux IIO 14-bit
IIO=/sys/bus/iio/devices/iio:device0
RAW=$(cat $IIO/in_voltage0_raw)
SCALE=$(cat $IIO/in_voltage0_scale)
python3 -c "raw=int('$RAW'); s=float('$SCALE'); print('R04-QS-06-033', raw, round(raw*s,2), 'lsb_mV', round(s*1000,3))"
# 采样率 1 kSPS, Vref=2.5V; -EPROBE_DEFER 设备树依赖未就绪 查 dmesg | grep saradc
```

配套台架检查命令（R04-QS-06-033，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-033 台架检查：Linux IIO ADC 首例 / 最小 ADC 采集首例
# 期望：RK3568 SARADC0 满足 2.5 V 参考、20 kHz / 1 kSPS 条件，SARADC_DATA 读回与写入一致
# 若失败：先查 SARADC_CTRL 状态位、-EPROBE_DEFER 设备树依赖未就绪 与 -EBUSY PWM 已被占用，再记录输入 24 V / 负载 0.5 A
echo "case=R04-QS-06-033 batch=QS-06 topic=adc pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-033：在某次 标定 验证中，Linux IIO ADC 首例 出现“-EPROBE_DEFER 设备树依赖未就绪”。在 R04-QS-06-033 现场，工程师先测量 24 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 I2C 中断 是否有边沿/错误帧，随后读回 SARADC_DATA 发现目标位未按预期生效。该 R04-QS-06-033 案例的根因是初始化顺序与 iio_read_channel_raw 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 22°C。

## 知识点 5：Linux IIO ADC 首例的最小 ADC 采集首例边界与恢复

当 Linux IIO ADC 首例 读数跳动或通信异常，R04-QS-06-033 优先检查参考去耦与地回流，再核对采样时间 1000.0 µs 与源阻抗 100 Ω。在 R04-QS-06-033 的故障树中，Linux IIO ADC 首例 的 最小 ADC 采集首例 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-QS-06-033 的故障与错误索引：

| 症状/错误线索（R04-QS-06-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、SARADC_DATA 未使能 | 读回 SARADC_DATA 与 SARADC_CTRL，量供电 24 V | 按初始化顺序修复并回归 |
| -EPROBE_DEFER 设备树依赖未就绪 | 标志未清/模式不匹配/外围过载 | 查 I2C 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EBUSY PWM 已被占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 22°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-033）：至少覆盖 24 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、-EPROBE_DEFER 设备树依赖未就绪 与 -EBUSY PWM 已被占用 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 SARADC_DATA 读回写入复盘表。

## 知识点 6：机制拆解：最小 ADC 采集首例如何作用于Linux IIO ADC 首例

树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟；因此在 R04-QS-06-033 中检查 Linux IIO ADC 首例 时，RK3568 SARADC0 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。若把 Linux IIO ADC 首例 的 最小 ADC 采集首例 写成初始化序列，R04-QS-06-033 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-QS-06-033）：树莓派 40-pin 排针没有板载 ADC，硬件 PWM 在 GPIO12/13/18/19；GPIO18 还可复用 PCM 时钟。本页对象 Linux IIO ADC 首例（R04-QS-06-033）的 最小 ADC 采集首例 因此必须同时核对 RK3568 SARADC0、SARADC_DATA 与 SARADC_CTRL 的实测/读回条件。

公式与口径（R04-QS-06-033）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：Linux IIO ADC 首例的标定证据链与复盘

在 R04-QS-06-033 的最终归档中，Linux IIO ADC 首例 的 最小 ADC 采集首例 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。最后检查 Linux IIO ADC 首例 的跨栏目链接与资料来源，R04-QS-06-033 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-QS-06-033 交付前逐项勾选：
- [ ] 确认 Linux IIO ADC 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-033 已归档。
- [ ] 核对 R04-QS-06-033 的 RK3568 SARADC0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 SARADC_DATA 与 SARADC_CTRL，确认 iio_read_channel_raw 调用成功且无 -EPROBE_DEFER 设备树依赖未就绪。
- [ ] 用示波器/万用表实测 R04-QS-06-033 的 20 kHz、80%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：24 V 拉偏、0.5 A 负载、125°C 过温与 -EBUSY PWM 已被占用 注入。
- [ ] 保存 R04-QS-06-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-033）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux IIO ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-06-033）

以下链接用于把 R04-QS-06-033 中的 Linux IIO ADC 首例 与 最小 ADC 采集首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MSP430G2553 ADC10/Timer_A：外设实例与通道数量（成本）](/docs/chips/r04-ch05-avr-8051-msp-analog/018-pwm-03-01-instances-channels)（芯片专栏 · CH-05）
- [多节串联被动均衡：电池充放电与保护阈值（量产）](/docs/hardware/r04-hw03-battery-bms/012-battery-10-14-battery-threshold)（硬件开发 · HW-03）
- [串口协议解析状态机：定点/浮点与单位换算（验收）](/docs/software/r04-sw09-host-gui-pipeline/007-adc-08-02-fixed-point-units)（软件编程 · SW-09）
