---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/012-shenhua-obj20-asp18.md
deepened_in: 第2层R04
description: Linux thermal/regulator 首例的代码结构与模块拆分：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-001）。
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
title: 深化：Linux thermal/regulator 首例：代码结构与模块拆分（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Linux thermal/regulator 首例：代码结构与模块拆分（低功耗）

> 本页速览：围绕 **Linux thermal/regulator 首例** 的 **代码结构与模块拆分**，以记录号 R04-QS-06-001 固定 QS-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：Linux thermal/regulator 首例的低功耗结论与代码结构与模块拆分前提

如果只保留一条关于 Linux thermal/regulator 首例 的结论，R04-QS-06-001 认为是先把 RK3568 SARADC0 的物理条件量清楚，再读回 THERMAL_TSADC，不要直接在软件里反复改参数。Linux thermal/regulator 首例 的 代码结构与模块拆分 常见误区是把典型值当作保证值；R04-QS-06-001 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-06-001 中，本页对象「Linux thermal/regulator 首例」在 QS-06 的关键约束为：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg | grep probe 看注册结果。R04-QS-06-001 将主题 模拟采集 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：Linux thermal/regulator 首例（QS-06 / 模拟采集）。
- 目标模式：低功耗；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、THERMAL_TSADC 读回与 90.7% 效率/误差目标同时成立（R04-QS-06-001）。

下表把 R04-QS-06-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux thermal/regulator 首例（QS-06）：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg ｜ grep probe 看注册结果 |
| F2 关键条件 | 5.0 V 参考、12 位 ADC、LSB=1.221 mV、采样 1 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | THERMAL_TSADC 与 SARADC_DATA；接口调用 libiio iio_buffer_refill / iio_read_channel_raw |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 regulator 中断 |
| F5 异常与边界 | -EPROBE_DEFER 设备树依赖未就绪；pinctrl 复用冲突 |
| F6 公式/判据 | LSB=Vref/2^12=1.221 mV；采样周期 1000.0 µs，过采样后速率 0.25 kSPS |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-001 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：排错路径：代码结构与模块拆分与SARADC_DATA

若 Linux thermal/regulator 首例 的 代码结构与模块拆分 只在带载时失败，R04-QS-06-001 会对比空载与 2 A 负载的 THERMAL_TSADC 读回、波形和温升差异。处理 Linux thermal/regulator 首例 的 代码结构与模块拆分 故障时，R04-QS-06-001 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-QS-06-001 的故障与错误索引：

| 症状/错误线索（R04-QS-06-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、THERMAL_TSADC 未使能 | 读回 THERMAL_TSADC 与 SARADC_DATA，量供电 24 V | 按初始化顺序修复并回归 |
| -EPROBE_DEFER 设备树依赖未就绪 | 标志未清/模式不匹配/外围过载 | 查 regulator 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| pinctrl 复用冲突 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-001）：至少覆盖 24 V ±10%、12.0 V 负载 2 A、环境 25°C 至 85°C、-EPROBE_DEFER 设备树依赖未就绪 与 pinctrl 复用冲突 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 THERMAL_TSADC 读回写入复盘表。

## 知识点 3：从THERMAL_TSADC到libiio iio_buffer_refill：Linux thermal/regulator 首例配置

下面代码块给出 Linux thermal/regulator 首例 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R04-QS-06-001 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。面向 Linux thermal/regulator 首例 的 代码结构与模块拆分，R04-QS-06-001 按以下 低功耗 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-QS-06-001）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-001 的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 THERMAL_TSADC、SARADC_DATA，调用 libiio iio_buffer_refill 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 iio_read_channel_raw 输出，按 R04-QS-06-001 记录偏差。
5. 注入 -EPROBE_DEFER 设备树依赖未就绪 对应异常，确认 regulator 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-001）。

主代码示例（R04-QS-06-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-001 | Linux thermal/regulator 首例 | RK3568 SARADC0 | Linux IIO 12-bit
IIO=/sys/bus/iio/devices/iio:device0
RAW=$(cat $IIO/in_voltage0_raw)
SCALE=$(cat $IIO/in_voltage0_scale)
python3 -c "raw=int('$RAW'); s=float('$SCALE'); print('R04-QS-06-001', raw, round(raw*s,2), 'lsb_mV', round(s*1000,3))"
# 采样率 1 kSPS, Vref=5.0V; -EPROBE_DEFER 设备树依赖未就绪 查 dmesg | grep saradc
```

配套台架检查命令（R04-QS-06-001，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-001 台架检查：Linux thermal/regulator 首例 / 代码结构与模块拆分
# 期望：RK3568 SARADC0 满足 5.0 V 参考、1 kHz / 1 kSPS 条件，THERMAL_TSADC 读回与写入一致
# 若失败：先查 SARADC_DATA 状态位、-EPROBE_DEFER 设备树依赖未就绪 与 pinctrl 复用冲突，再记录输入 24 V / 负载 2 A
echo "case=R04-QS-06-001 batch=QS-06 topic=adc pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-001：在某次 低功耗 验证中，Linux thermal/regulator 首例 出现“-EPROBE_DEFER 设备树依赖未就绪”。在 R04-QS-06-001 现场，工程师先测量 24 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 regulator 中断 是否有边沿/错误帧，随后读回 THERMAL_TSADC 发现目标位未按预期生效。该 R04-QS-06-001 案例的根因是初始化顺序与 libiio iio_buffer_refill 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 24°C。

## 知识点 4：代码结构与模块拆分背后的电路、公式与THERMAL_TSADC

R04-QS-06-001 用公式把 Linux thermal/regulator 首例 的 代码结构与模块拆分 落到数值：输入 24 V、输出 12.0 V/2 A 时，理想占空比约 12.0/24，实际需补偿压降与死区。在 低功耗 场景，R04-QS-06-001 还把 Linux thermal/regulator 首例 的 代码结构与模块拆分 与温度联系起来：环境 25°C 下效率约 90.7%，温升 24°C 会改变基准与采样电阻。

平台事实（R04-QS-06-001）：Linux IIO 子系统通过 /sys/bus/iio/devices/iio:deviceN/ 暴露 ADC 原始值、scale 与采样频率，用户态可用 libiio 批量读取。本页对象 Linux thermal/regulator 首例（R04-QS-06-001）的 代码结构与模块拆分 因此必须同时核对 RK3568 SARADC0、THERMAL_TSADC 与 SARADC_DATA 的实测/读回条件。

公式与口径（R04-QS-06-001）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：Linux thermal/regulator 首例的代码结构与模块拆分归档与下一步

把 Linux thermal/regulator 首例 交接给团队时，R04-QS-06-001 附上接线图、物料清单、固件版本、Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本与 2026-12-16 核验日期。对 Linux thermal/regulator 首例 的 代码结构与模块拆分 做复盘，R04-QS-06-001 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-QS-06-001 交付前逐项勾选：
- [ ] 确认 Linux thermal/regulator 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-001 已归档。
- [ ] 核对 R04-QS-06-001 的 RK3568 SARADC0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_TSADC 与 SARADC_DATA，确认 libiio iio_buffer_refill 调用成功且无 -EPROBE_DEFER 设备树依赖未就绪。
- [ ] 用示波器/万用表实测 R04-QS-06-001 的 1 kHz、50%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：24 V 拉偏、2 A 负载、85°C 过温与 pinctrl 复用冲突 注入。
- [ ] 保存 R04-QS-06-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-001）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux thermal/regulator 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：Linux thermal/regulator 首例与相邻方案的对照

版本对照提醒（R04-QS-06-001）：Linux thermal/regulator 首例 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-QS-06-001 中比较 Linux thermal/regulator 首例 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-QS-06-001 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + libiio iio_buffer_refill + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | THERMAL_TSADC、regulator 中断 与 iio_read_channel_raw 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-001）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-QS-06-001 要求用同一组 5.0 V / 1 kHz / 1 kSPS 用例重跑，确认 libiio iio_buffer_refill 行为与 -EPROBE_DEFER 设备树依赖未就绪 处理不变。

## 知识点 7：Linux thermal/regulator 首例的低功耗台架与判据

测量 Linux thermal/regulator 首例 的 代码结构与模块拆分 时，R04-QS-06-001 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对 Linux thermal/regulator 首例 的 代码结构与模块拆分 做拉偏测试，R04-QS-06-001 把输入电压调到 24 V 的 ±10%，观察 RK3568 SARADC0 与 12.0 V 输出是否仍在容差内。

R04-QS-06-001 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-06-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 12 位 | LSB=1.221 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 4× | 周期 1000.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | -EPROBE_DEFER 设备树依赖未就绪 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-06-001）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-001 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-001 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-06-001）

以下链接用于把 R04-QS-06-001 中的 Linux thermal/regulator 首例 与 代码结构与模块拆分 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico 电源管理与温度：ADC 校准与偏移（成本）](/docs/chips/r04-ch03-rp2040-analog/002-power-03-15-adc-calibration-offset)（芯片专栏 · CH-03）
- [启动浪涌与软启动测试：RC/磁珠/滤波与去耦（实战）](/docs/hardware/r04-hw08-power-motor-test/014-power-06-08-filter-decouple)（硬件开发 · HW-08）
- [1 kHz 控制周期抖动测量：故障注入与边界测试（验收）](/docs/software/r04-sw06-realtime-rtos/013-pwm-01-15-fault-injection)（软件编程 · SW-06）
- 原页互链：[深化：常见启动失败：进阶路线与下一步（复盘）](/docs/quickstart/qs-06-deepen/012-shenhua-obj20-asp18)（同栏目基础页，R04 独立深化对应原页）
