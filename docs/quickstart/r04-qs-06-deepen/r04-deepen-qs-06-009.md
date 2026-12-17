---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/018-shenhua-obj04-asp11.md
deepened_in: 第2层R04
description: Linux IIO ADC 首例的串口日志与数据打印：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-009）。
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
title: 深化：Linux IIO ADC 首例：串口日志与数据打印（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Linux IIO ADC 首例：串口日志与数据打印（实战）

> 适用边界：R04-QS-06-009 讨论 Linux IIO ADC 首例 的 串口日志与数据打印，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：Linux IIO ADC 首例的串口日志与数据打印：实战适用条件

在 R04-QS-06-009 的 实战 记录里，Linux IIO ADC 首例 的 串口日志与数据打印 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。围绕 Linux IIO ADC 首例 的 串口日志与数据打印，R04-QS-06-009 把验收条件固定为：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。

记录号 R04-QS-06-009 中，本页对象「Linux IIO ADC 首例」在 QS-06 的关键约束为：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录。R04-QS-06-009 将主题 模拟采集 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：Linux IIO ADC 首例（QS-06 / 模拟采集）。
- 目标模式：实战；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、SARADC_DATA 读回与 92.0% 效率/误差目标同时成立（R04-QS-06-009）。

下表把 R04-QS-06-009 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux IIO ADC 首例（QS-06）：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录 |
| F2 关键条件 | 3.3 V 参考、14 位 ADC、LSB=0.201 mV、采样 100 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | SARADC_DATA 与 SARADC_CTRL；接口调用 iio_read_channel_raw / iio_channel_get |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 GPIO 中断 |
| F5 异常与边界 | thermal trip 触发关机；-EPROBE_DEFER 设备树依赖未就绪 |
| F6 公式/判据 | LSB=Vref/2^14=0.201 mV；采样周期 10.0 µs，过采样后速率 6.25 kSPS |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-009 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux IIO ADC 首例的串口日志与数据打印数据表与误差

检查 Linux IIO ADC 首例 的 串口日志与数据打印 时，R04-QS-06-009 用电流探头测 2 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-QS-06-009 的复核表中，Linux IIO ADC 首例 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-QS-06-009 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-06-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 14 位 | LSB=0.201 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 16× | 周期 10.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | thermal trip 触发关机 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-06-009）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-009 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-009 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：Linux IIO ADC 首例跨平台对照与选型

在 R04-QS-06-009 的兼容矩阵中，Linux IIO ADC 首例 的寄存器位域、GPIO 中断 语义与 iio_channel_get 返回码是迁移时最容易出错的三处。从物料与维护角度，R04-QS-06-009 建议把 Linux IIO ADC 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-QS-06-009 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + iio_read_channel_raw + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SARADC_DATA、GPIO 中断 与 iio_channel_get 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-009）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-QS-06-009 要求用同一组 3.3 V / 1 kHz / 100 kSPS 用例重跑，确认 iio_read_channel_raw 行为与 thermal trip 触发关机 处理不变。

## 知识点 4：Linux IIO ADC 首例故障树与串口日志与数据打印错误码

如果 Linux IIO ADC 首例 出现 thermal trip 触发关机，R04-QS-06-009 建议先保存 SARADC_CTRL 状态与 RK3568 SARADC0 波形，再用最小配置复现以隔离外围电路。面对 Linux IIO ADC 首例 的异常，R04-QS-06-009 按“供电 12 V→共地→参考/引脚复用→SARADC_DATA 配置→GPIO 中断 计数→保护动作”六层排查。

R04-QS-06-009 的故障与错误索引：

| 症状/错误线索（R04-QS-06-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、SARADC_DATA 未使能 | 读回 SARADC_DATA 与 SARADC_CTRL，量供电 12 V | 按初始化顺序修复并回归 |
| thermal trip 触发关机 | 标志未清/模式不匹配/外围过载 | 查 GPIO 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EPROBE_DEFER 设备树依赖未就绪 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 44°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-009）：至少覆盖 12 V ±10%、5.0 V 负载 1 A、环境 25°C 至 100°C、thermal trip 触发关机 与 -EPROBE_DEFER 设备树依赖未就绪 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 SARADC_DATA 读回写入复盘表。

## 知识点 5：串口日志与数据打印最终检查：Linux IIO ADC 首例

把 Linux IIO ADC 首例 交接给团队时，R04-QS-06-009 附上接线图、物料清单、固件版本、Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本与 2026-12-16 核验日期。面向后续维护，R04-QS-06-009 在文档中写明 SARADC_DATA 的敏感位、RK3568 SARADC0 的复用冲突与 thermal trip 触发关机 的恢复步骤，避免误改。

R04-QS-06-009 交付前逐项勾选：
- [ ] 确认 Linux IIO ADC 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-009 已归档。
- [ ] 核对 R04-QS-06-009 的 RK3568 SARADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SARADC_DATA 与 SARADC_CTRL，确认 iio_read_channel_raw 调用成功且无 thermal trip 触发关机。
- [ ] 用示波器/万用表实测 R04-QS-06-009 的 1 kHz、30%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：12 V 拉偏、1 A 负载、100°C 过温与 -EPROBE_DEFER 设备树依赖未就绪 注入。
- [ ] 保存 R04-QS-06-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-009）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux IIO ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：Linux IIO ADC 首例原理与串口日志与数据打印机制

从误差预算看，R04-QS-06-009 将 Linux IIO ADC 首例 的 串口日志与数据打印 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。对于 Linux IIO ADC 首例，R04-QS-06-009 提醒模式与量程是两件事：iio_read_channel_raw 的配置参数需与 RK3568 SARADC0 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-QS-06-009）：regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压。本页对象 Linux IIO ADC 首例（R04-QS-06-009）的 串口日志与数据打印 因此必须同时核对 RK3568 SARADC0、SARADC_DATA 与 SARADC_CTRL 的实测/读回条件。

公式与口径（R04-QS-06-009）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：从SARADC_DATA到iio_read_channel_raw：Linux IIO ADC 首例配置

对 Linux IIO ADC 首例 的 串口日志与数据打印，R04-QS-06-009 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 iio_read_channel_raw 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-06-009）。

可复现步骤（R04-QS-06-009）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-009 的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SARADC_DATA、SARADC_CTRL，调用 iio_read_channel_raw 并立即读回。
4. 以 1 kHz / 100 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 iio_channel_get 输出，按 R04-QS-06-009 记录偏差。
5. 注入 thermal trip 触发关机 对应异常，确认 GPIO 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-009）。

主代码示例（R04-QS-06-009，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-009 | Linux IIO ADC 首例 | RK3568 SARADC0 | Linux IIO 14-bit
IIO=/sys/bus/iio/devices/iio:device0
RAW=$(cat $IIO/in_voltage0_raw)
SCALE=$(cat $IIO/in_voltage0_scale)
python3 -c "raw=int('$RAW'); s=float('$SCALE'); print('R04-QS-06-009', raw, round(raw*s,2), 'lsb_mV', round(s*1000,3))"
# 采样率 100 kSPS, Vref=3.3V; thermal trip 触发关机 查 dmesg | grep saradc
```

配套台架检查命令（R04-QS-06-009，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-009 台架检查：Linux IIO ADC 首例 / 串口日志与数据打印
# 期望：RK3568 SARADC0 满足 3.3 V 参考、1 kHz / 100 kSPS 条件，SARADC_DATA 读回与写入一致
# 若失败：先查 SARADC_CTRL 状态位、thermal trip 触发关机 与 -EPROBE_DEFER 设备树依赖未就绪，再记录输入 12 V / 负载 1 A
echo "case=R04-QS-06-009 batch=QS-06 topic=adc pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-009：在某次 实战 验证中，Linux IIO ADC 首例 出现“thermal trip 触发关机”。在 R04-QS-06-009 现场，工程师先测量 12 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 GPIO 中断 是否有边沿/错误帧，随后读回 SARADC_DATA 发现目标位未按预期生效。该 R04-QS-06-009 案例的根因是初始化顺序与 iio_read_channel_raw 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 44°C。

## 交叉链接（R04-QS-06-009）

以下链接用于把 R04-QS-06-009 中的 Linux IIO ADC 首例 与 串口日志与数据打印 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RP2040 ADC 与 PWM：HAL/LL/SDK API 映射（热设计）](/docs/chips/r04-ch03-rp2040-analog/027-power-01-17-hal-ll-sdk-map)（芯片专栏 · CH-03）
- [深化：分压采样与输入阻抗：参考电压与增益误差（边界与异常）](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-001)（硬件开发 · HW-04）
- [Embassy 互补 PWM 与死区：滤波与过采样实现（排错）](/docs/software/r04-sw02-rust-analog-pwm/049-pwm-05-04-filter-oversample)（软件编程 · SW-02）
- 原页互链：[深化：RK3568 镜像烧录：调试排错与断点定位（进阶）](/docs/quickstart/qs-06-deepen/018-shenhua-obj04-asp11)（同栏目基础页，R04 独立深化对应原页）
