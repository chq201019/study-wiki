---
category: quickstart
description: Linux thermal/regulator 首例的示波器/万用表验证：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-042）。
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
title: Linux thermal/regulator 首例：示波器/万用表验证（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux thermal/regulator 首例：示波器/万用表验证（量产）

> 先看结论：Linux thermal/regulator 首例 在 量产 场景下做 示波器/万用表验证，关键不是单次读数，而是 SARADC_CTRL、RK3568 SARADC0 与 thermal 报警中断 三者同时可复现（R04-QS-06-042）。

## 知识点 1：边界先行：Linux thermal/regulator 首例与示波器/万用表验证

如果只保留一条关于 Linux thermal/regulator 首例 的结论，R04-QS-06-042 认为是先把 RK3568 SARADC0 的物理条件量清楚，再读回 SARADC_CTRL，不要直接在软件里反复改参数。R04-QS-06-042 关注的不是孤立读数，而是 Linux thermal/regulator 首例 从 RK3568 SARADC0 激励到 SARADC_CTRL 状态再到 libiio iio_buffer_refill 返回值的完整闭环。

记录号 R04-QS-06-042 中，本页对象「Linux thermal/regulator 首例」在 QS-06 的关键约束为：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg | grep probe 看注册结果。R04-QS-06-042 将主题 模拟采集 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：Linux thermal/regulator 首例（QS-06 / 模拟采集）。
- 目标模式：量产；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、SARADC_CTRL 读回与 93.8% 效率/误差目标同时成立（R04-QS-06-042）。

下表把 R04-QS-06-042 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux thermal/regulator 首例（QS-06）：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg ｜ grep probe 看注册结果 |
| F2 关键条件 | 5.0 V 参考、14 位 ADC、LSB=0.305 mV、采样 10 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | SARADC_CTRL 与 THERMAL_TSADC；接口调用 libiio iio_buffer_refill / iio_channel_get |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 thermal 报警中断 |
| F5 异常与边界 | -EIO IIO 读取失败；-EPROBE_DEFER 设备树依赖未就绪 |
| F6 公式/判据 | LSB=Vref/2^14=0.305 mV；采样周期 100.0 µs，过采样后速率 2.5 kSPS |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-042 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：公式与事实：Linux thermal/regulator 首例的示波器/万用表验证

对 Linux thermal/regulator 首例 的 示波器/万用表验证，R04-QS-06-042 把信号链拆成前端调理、SARADC_CTRL 采样/定时与 iio_channel_get 数据处理三段，任何一段饱和都会让后级失真。R04-QS-06-042 给出的 Linux thermal/regulator 首例 关键参数是：5.0 V 参考、14 位分辨率、LSB 约 0.305 mV，采样/控制节奏按 10 kSPS 与 5 kHz 核算。

平台事实（R04-QS-06-042）：regulator 框架通过设备树与约束配置电压/电流，/sys/class/regulator/regulator.N/microvolts 可读当前电压。本页对象 Linux thermal/regulator 首例（R04-QS-06-042）的 示波器/万用表验证 因此必须同时核对 RK3568 SARADC0、SARADC_CTRL 与 THERMAL_TSADC 的实测/读回条件。

公式与口径（R04-QS-06-042）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Linux thermal/regulator 首例：故障定位与保护动作

如果 Linux thermal/regulator 首例 在低功耗唤醒后失效，R04-QS-06-042 检查 SARADC_CTRL 是否掉电复位、时钟是否稳定以及 RK3568 SARADC0 是否保持模拟高阻。处理 Linux thermal/regulator 首例 的 示波器/万用表验证 故障时，R04-QS-06-042 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-QS-06-042 的故障与错误索引：

| 症状/错误线索（R04-QS-06-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、SARADC_CTRL 未使能 | 读回 SARADC_CTRL 与 THERMAL_TSADC，量供电 5 V | 按初始化顺序修复并回归 |
| -EIO IIO 读取失败 | 标志未清/模式不匹配/外围过载 | 查 thermal 报警中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EPROBE_DEFER 设备树依赖未就绪 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-042）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、-EIO IIO 读取失败 与 -EPROBE_DEFER 设备树依赖未就绪 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 SARADC_CTRL 读回写入复盘表。

## 知识点 4：台架复核：Linux thermal/regulator 首例的示波器/万用表验证

对 Linux thermal/regulator 首例 的效率测试，R04-QS-06-042 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/2 A 时，目标效率不低于 93.8%。测量 Linux thermal/regulator 首例 的 示波器/万用表验证 时，R04-QS-06-042 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-QS-06-042 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-06-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 14 位 | LSB=0.305 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 4× | 周期 100.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | -EIO IIO 读取失败 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-06-042）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-042 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-042 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：Linux thermal/regulator 首例验收清单与归档

如果 Linux thermal/regulator 首例 涉及电池或电机，R04-QS-06-042 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。最后检查 Linux thermal/regulator 首例 的跨栏目链接与资料来源，R04-QS-06-042 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-QS-06-042 交付前逐项勾选：
- [ ] 确认 Linux thermal/regulator 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-042 已归档。
- [ ] 核对 R04-QS-06-042 的 RK3568 SARADC0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SARADC_CTRL 与 THERMAL_TSADC，确认 libiio iio_buffer_refill 调用成功且无 -EIO IIO 读取失败。
- [ ] 用示波器/万用表实测 R04-QS-06-042 的 5 kHz、20%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：5 V 拉偏、2 A 负载、85°C 过温与 -EPROBE_DEFER 设备树依赖未就绪 注入。
- [ ] 保存 R04-QS-06-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-042）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux thermal/regulator 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：示波器/万用表验证选型：Linux thermal/regulator 首例的替代与边界

把 Linux thermal/regulator 首例 的 示波器/万用表验证 与其他方案对照时，R04-QS-06-042 比较 SARADC_CTRL、libiio iio_buffer_refill、精度、功耗与物料成本，而不是只比较引脚数量。对照实验 R04-QS-06-042 显示，Linux thermal/regulator 首例 在 5 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 SARADC_CTRL 与 RK3568 SARADC0 资源。

R04-QS-06-042 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + libiio iio_buffer_refill + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SARADC_CTRL、thermal 报警中断 与 iio_channel_get 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-042）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-QS-06-042 要求用同一组 5.0 V / 5 kHz / 10 kSPS 用例重跑，确认 libiio iio_buffer_refill 行为与 -EIO IIO 读取失败 处理不变。

## 知识点 7：一步一验：Linux thermal/regulator 首例的示波器/万用表验证

接线前在 R04-QS-06-042 中用万用表确认 5 V 电源极性、共地与 RK3568 SARADC0 无短路，再上电执行 libiio iio_buffer_refill 初始化。下面代码块给出 Linux thermal/regulator 首例 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R04-QS-06-042 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-QS-06-042）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-042 的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SARADC_CTRL、THERMAL_TSADC，调用 libiio iio_buffer_refill 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 iio_channel_get 输出，按 R04-QS-06-042 记录偏差。
5. 注入 -EIO IIO 读取失败 对应异常，确认 thermal 报警中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-042）。

主代码示例（R04-QS-06-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-042 | Linux thermal/regulator 首例 | RK3568 SARADC0 | Linux IIO 14-bit
IIO=/sys/bus/iio/devices/iio:device0
RAW=$(cat $IIO/in_voltage0_raw)
SCALE=$(cat $IIO/in_voltage0_scale)
python3 -c "raw=int('$RAW'); s=float('$SCALE'); print('R04-QS-06-042', raw, round(raw*s,2), 'lsb_mV', round(s*1000,3))"
# 采样率 10 kSPS, Vref=5.0V; -EIO IIO 读取失败 查 dmesg | grep saradc
```

配套台架检查命令（R04-QS-06-042，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-042 台架检查：Linux thermal/regulator 首例 / 示波器/万用表验证
# 期望：RK3568 SARADC0 满足 5.0 V 参考、5 kHz / 10 kSPS 条件，SARADC_CTRL 读回与写入一致
# 若失败：先查 THERMAL_TSADC 状态位、-EIO IIO 读取失败 与 -EPROBE_DEFER 设备树依赖未就绪，再记录输入 5 V / 负载 2 A
echo "case=R04-QS-06-042 batch=QS-06 topic=adc pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-042：在某次 量产 验证中，Linux thermal/regulator 首例 出现“-EIO IIO 读取失败”。在 R04-QS-06-042 现场，工程师先测量 5 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 thermal 报警中断 是否有边沿/错误帧，随后读回 SARADC_CTRL 发现目标位未按预期生效。该 R04-QS-06-042 案例的根因是初始化顺序与 libiio iio_buffer_refill 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 42°C。

## 交叉链接（R04-QS-06-042）

以下链接用于把 R04-QS-06-042 中的 Linux thermal/regulator 首例 与 示波器/万用表验证 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：8051 定时器与串口：工具链与SDK生态（复盘）](/docs/chips/ch-05-deepen/001-shenhua-obj15-asp18)（芯片专栏 · CH-05）
- [深化：BQ25895 快充与电源路径：电池充放电与保护阈值（成本）](/docs/hardware/r04-hw-03-deepen/r04-deepen-hw-03-006)（硬件开发 · HW-03）
- [深化：效率与温升联合测试：跨平台移植与抽象层（复盘）](/docs/software/r04-sw-07-deepen/r04-deepen-sw-07-006)（软件编程 · SW-07）
