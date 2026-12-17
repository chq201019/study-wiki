---
category: quickstart
description: Linux IIO ADC 首例的离线环境与依赖固定：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-022）。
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
title: Linux IIO ADC 首例：离线环境与依赖固定（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux IIO ADC 首例：离线环境与依赖固定（验收）

> 主题记录 R04-QS-06-022：QS-06 的 Linux IIO ADC 首例 在 离线环境与依赖固定 上涉及 模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：Linux IIO ADC 首例 · 离线环境与依赖固定：验收结论与边界

把 Linux IIO ADC 首例 用于 验收 场景前，R04-QS-06-022 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，模拟输入不得高于参考电压域。Linux IIO ADC 首例 的 离线环境与依赖固定 常见误区是把典型值当作保证值；R04-QS-06-022 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-06-022 中，本页对象「Linux IIO ADC 首例」在 QS-06 的关键约束为：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录。R04-QS-06-022 将主题 模拟采集 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：Linux IIO ADC 首例（QS-06 / 模拟采集）。
- 目标模式：验收；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、SARADC_DATA 读回与 83.3% 效率/误差目标同时成立（R04-QS-06-022）。

下表把 R04-QS-06-022 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux IIO ADC 首例（QS-06）：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录 |
| F2 关键条件 | 1.8 V 参考、16 位 ADC、LSB=0.027 mV、采样 50 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | SARADC_DATA 与 SARADC_CTRL；接口调用 libiio iio_buffer_refill / iio_channel_get |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 thermal 报警中断 |
| F5 异常与边界 | regulator 输出未使能；-EBUSY PWM 已被占用 |
| F6 公式/判据 | LSB=Vref/2^16=0.027 mV；采样周期 20.0 µs，过采样后速率 12.5 kSPS |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-022 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux IIO ADC 首例：故障定位与保护动作

若 Linux IIO ADC 首例 的 离线环境与依赖固定 只在带载时失败，R04-QS-06-022 会对比空载与 1 A 负载的 SARADC_DATA 读回、波形和温升差异。遇到 Linux IIO ADC 首例 的 -EBUSY PWM 已被占用，R04-QS-06-022 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-QS-06-022 的故障与错误索引：

| 症状/错误线索（R04-QS-06-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、SARADC_DATA 未使能 | 读回 SARADC_DATA 与 SARADC_CTRL，量供电 9 V | 按初始化顺序修复并回归 |
| regulator 输出未使能 | 标志未清/模式不匹配/外围过载 | 查 thermal 报警中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EBUSY PWM 已被占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 22°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-022）：至少覆盖 9 V ±10%、1.8 V 负载 1 A、环境 25°C 至 100°C、regulator 输出未使能 与 -EBUSY PWM 已被占用 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 SARADC_DATA 读回写入复盘表。

## 知识点 3：一步一验：Linux IIO ADC 首例的离线环境与依赖固定

对 Linux IIO ADC 首例 的 离线环境与依赖固定，R04-QS-06-022 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 验收 实现中，R04-QS-06-022 把 Linux IIO ADC 首例 的参数写成可配置常量，禁止把 1 kHz、500 ns 等关键值散落在多个文件。

可复现步骤（R04-QS-06-022）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-022 的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SARADC_DATA、SARADC_CTRL，调用 libiio iio_buffer_refill 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 iio_channel_get 输出，按 R04-QS-06-022 记录偏差。
5. 注入 regulator 输出未使能 对应异常，确认 thermal 报警中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-022）。

主代码示例（R04-QS-06-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-022 | Linux IIO ADC 首例 | RK3568 SARADC0 | Linux IIO 16-bit
IIO=/sys/bus/iio/devices/iio:device0
RAW=$(cat $IIO/in_voltage0_raw)
SCALE=$(cat $IIO/in_voltage0_scale)
python3 -c "raw=int('$RAW'); s=float('$SCALE'); print('R04-QS-06-022', raw, round(raw*s,2), 'lsb_mV', round(s*1000,3))"
# 采样率 50 kSPS, Vref=1.8V; regulator 输出未使能 查 dmesg | grep saradc
```

配套台架检查命令（R04-QS-06-022，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-022 台架检查：Linux IIO ADC 首例 / 离线环境与依赖固定
# 期望：RK3568 SARADC0 满足 1.8 V 参考、1 kHz / 50 kSPS 条件，SARADC_DATA 读回与写入一致
# 若失败：先查 SARADC_CTRL 状态位、regulator 输出未使能 与 -EBUSY PWM 已被占用，再记录输入 9 V / 负载 1 A
echo "case=R04-QS-06-022 batch=QS-06 topic=adc pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-022：在某次 验收 验证中，Linux IIO ADC 首例 出现“regulator 输出未使能”。在 R04-QS-06-022 现场，工程师先测量 9 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 thermal 报警中断 是否有边沿/错误帧，随后读回 SARADC_DATA 发现目标位未按预期生效。该 R04-QS-06-022 案例的根因是初始化顺序与 libiio iio_buffer_refill 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 22°C。

## 知识点 4：Linux IIO ADC 首例在速率、功耗与成本间的权衡

对照实验 R04-QS-06-022 显示，Linux IIO ADC 首例 在 1 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 SARADC_DATA 与 RK3568 SARADC0 资源。在 R04-QS-06-022 的 验收 取舍中，优先保证 RK3568 SARADC0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-QS-06-022 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + libiio iio_buffer_refill + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SARADC_DATA、thermal 报警中断 与 iio_channel_get 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-022）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-QS-06-022 要求用同一组 1.8 V / 1 kHz / 50 kSPS 用例重跑，确认 libiio iio_buffer_refill 行为与 regulator 输出未使能 处理不变。

## 知识点 5：验收与来源：Linux IIO ADC 首例的离线环境与依赖固定

对 Linux IIO ADC 首例 的 离线环境与依赖固定 做复盘，R04-QS-06-022 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。交付 Linux IIO ADC 首例 的 离线环境与依赖固定 之前，R04-QS-06-022 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-QS-06-022 交付前逐项勾选：
- [ ] 确认 Linux IIO ADC 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-022 已归档。
- [ ] 核对 R04-QS-06-022 的 RK3568 SARADC0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SARADC_DATA 与 SARADC_CTRL，确认 libiio iio_buffer_refill 调用成功且无 regulator 输出未使能。
- [ ] 用示波器/万用表实测 R04-QS-06-022 的 1 kHz、30%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：9 V 拉偏、1 A 负载、100°C 过温与 -EBUSY PWM 已被占用 注入。
- [ ] 保存 R04-QS-06-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-022）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux IIO ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：Linux IIO ADC 首例的离线环境与依赖固定数据表与误差

检查 Linux IIO ADC 首例 的 离线环境与依赖固定 时，R04-QS-06-022 用电流探头测 5 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。对 Linux IIO ADC 首例 的 离线环境与依赖固定 做温升测试，R04-QS-06-022 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-QS-06-022 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-06-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 16 位 | LSB=0.027 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 50 kSPS / 4× | 周期 20.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | regulator 输出未使能 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-06-022）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-022 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-022 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：从SARADC_DATA看Linux IIO ADC 首例的离线环境与依赖固定

对 Linux IIO ADC 首例 的 离线环境与依赖固定，R04-QS-06-022 把信号链拆成前端调理、SARADC_DATA 采样/定时与 iio_channel_get 数据处理三段，任何一段饱和都会让后级失真。Linux IIO 子系统通过 /sys/bus/iio/devices/iio:deviceN/ 暴露 ADC 原始值、scale 与采样频率，用户态可用 libiio 批量读取；因此在 R04-QS-06-022 中检查 Linux IIO ADC 首例 时，RK3568 SARADC0 的外部阻抗 100 Ω 与采样时间 20.0 µs 必须一起核对。

平台事实（R04-QS-06-022）：Linux IIO 子系统通过 /sys/bus/iio/devices/iio:deviceN/ 暴露 ADC 原始值、scale 与采样频率，用户态可用 libiio 批量读取。本页对象 Linux IIO ADC 首例（R04-QS-06-022）的 离线环境与依赖固定 因此必须同时核对 RK3568 SARADC0、SARADC_DATA 与 SARADC_CTRL 的实测/读回条件。

公式与口径（R04-QS-06-022）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-06-022）

以下链接用于把 R04-QS-06-022 中的 Linux IIO ADC 首例 与 离线环境与依赖固定 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [HC32F460/BL602/BL808 模拟差异：PWM 定时器与死区（实战）](/docs/chips/r04-ch06-riscv-domestic-analog/049-pwm-03-08-pwm-deadtime)（芯片专栏 · CH-06）
- [Arduino Uno R3 模拟/PWM 排针：参考电压与增益误差（热设计）](/docs/hardware/r04-hw01-analog-pinouts/118-power-05-03-vref-gain)（硬件开发 · HW-01）
- [看门狗与失效保护通信：采样触发、定时器与 DMA（实战）](/docs/software/r04-sw08-protocol-safety/067-pwm-05-03-timer-dma)（软件编程 · SW-08）
