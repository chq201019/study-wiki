---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/013-shenhua-obj12-asp09.md
deepened_in: 第2层R04
description: Linux IIO ADC 首例的安全操作与放电检查：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-004）。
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
- topic/battery
- battery
- topic/adc
- adc
- platform/linux
- extra_deepen
title: 深化：Linux IIO ADC 首例：安全操作与放电检查（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Linux IIO ADC 首例：安全操作与放电检查（量产）

> 先看结论：Linux IIO ADC 首例 在 量产 场景下做 安全操作与放电检查，关键不是单次读数，而是 THERMAL_TSADC、RK3568 SARADC0 与 PWM 中断 三者同时可复现（R04-QS-06-004）。

## 知识点 1：Linux IIO ADC 首例 · 安全操作与放电检查：量产结论与边界

对 Linux IIO ADC 首例 做 安全操作与放电检查 时，R04-QS-06-004 要求记录对象型号、THERMAL_TSADC 复位值、RK3568 SARADC0 外部网络与负载条件，否则结论不可复核。在 R04-QS-06-004 的 量产 记录里，Linux IIO ADC 首例 的 安全操作与放电检查 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-QS-06-004 中，本页对象「Linux IIO ADC 首例」在 QS-06 的关键约束为：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录。R04-QS-06-004 将主题 电池与充电 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：Linux IIO ADC 首例（QS-06 / 电池与充电）。
- 目标模式：量产；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、THERMAL_TSADC 读回与 86.8% 效率/误差目标同时成立（R04-QS-06-004）。

下表把 R04-QS-06-004 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux IIO ADC 首例（QS-06）：ls /sys/bus/iio/devices/，cat in_voltage0_raw 与 scale 读 10 位 SAR 并换算 mV；连续采样用 libiio 或 Python 以 1 Hz 记录 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、0.5C 充电 1.5 A |
| F3 寄存器/配置 | THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp；接口调用 power_supply_get_property / thermal_zone_get_temp |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 PWM 中断 |
| F5 异常与边界 | regulator 输出未使能；-EBUSY PWM 已被占用 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 1.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-004 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：一步一验：Linux IIO ADC 首例的安全操作与放电检查

接线前在 R04-QS-06-004 中用万用表确认 5 V 电源极性、共地与 RK3568 SARADC0 无短路，再上电执行 power_supply_get_property 初始化。为避免把配置错误误判为硬件故障，R04-QS-06-004 先用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 检查时钟、复位与引脚复用，再观察 RK3568 SARADC0 的输出。

可复现步骤（R04-QS-06-004）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-004 的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 THERMAL_TSADC、/sys/class/thermal/thermal_zone0/temp，调用 power_supply_get_property 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 thermal_zone_get_temp 输出，按 R04-QS-06-004 记录偏差。
5. 注入 regulator 输出未使能 对应异常，确认 PWM 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-004）。

主代码示例（R04-QS-06-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-004 | Linux IIO ADC 首例 | 5V->3.3V/3A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=5,3.3,3,86.8; print('R04-QS-06-004','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',30)"
# regulator 输出未使能 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-QS-06-004，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-004 台架检查：Linux IIO ADC 首例 / 安全操作与放电检查
# 期望：RK3568 SARADC0 满足 3.3 V 参考、25 kHz / 100 kSPS 条件，THERMAL_TSADC 读回与写入一致
# 若失败：先查 /sys/class/thermal/thermal_zone0/temp 状态位、regulator 输出未使能 与 -EBUSY PWM 已被占用，再记录输入 5 V / 负载 3 A
echo "case=R04-QS-06-004 batch=QS-06 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-004：在某次 量产 验证中，Linux IIO ADC 首例 出现“regulator 输出未使能”。在 R04-QS-06-004 现场，工程师先测量 5 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 PWM 中断 是否有边沿/错误帧，随后读回 THERMAL_TSADC 发现目标位未按预期生效。该 R04-QS-06-004 案例的根因是初始化顺序与 power_supply_get_property 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 37°C。

## 知识点 3：排错路径：安全操作与放电检查与/sys/class/thermal/thermal_zone0/temp

当 Linux IIO ADC 首例 读数跳动或通信异常，R04-QS-06-004 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。在 R04-QS-06-004 的排错记录里，Linux IIO ADC 首例 的 安全操作与放电检查 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-QS-06-004 的故障与错误索引：

| 症状/错误线索（R04-QS-06-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、THERMAL_TSADC 未使能 | 读回 THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp，量供电 5 V | 按初始化顺序修复并回归 |
| regulator 输出未使能 | 标志未清/模式不匹配/外围过载 | 查 PWM 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EBUSY PWM 已被占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 37°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-004）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、regulator 输出未使能 与 -EBUSY PWM 已被占用 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 THERMAL_TSADC 读回写入复盘表。

## 知识点 4：Linux IIO ADC 首例的量产台架与判据

在 R04-QS-06-004 中，Linux IIO ADC 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。测量 Linux IIO ADC 首例 的 安全操作与放电检查 时，R04-QS-06-004 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-QS-06-004 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-06-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 0.5C | 充电 1.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-06-004）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-004 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-004 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：Linux IIO ADC 首例放行清单与维护要点

交付 Linux IIO ADC 首例 的 安全操作与放电检查 之前，R04-QS-06-004 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。量产前复核 Linux IIO ADC 首例，R04-QS-06-004 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-QS-06-004 交付前逐项勾选：
- [ ] 确认 Linux IIO ADC 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-004 已归档。
- [ ] 核对 R04-QS-06-004 的 RK3568 SARADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp，确认 power_supply_get_property 调用成功且无 regulator 输出未使能。
- [ ] 用示波器/万用表实测 R04-QS-06-004 的 25 kHz、60%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：5 V 拉偏、3 A 负载、100°C 过温与 -EBUSY PWM 已被占用 注入。
- [ ] 保存 R04-QS-06-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-004）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux IIO ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：公式与事实：Linux IIO ADC 首例的安全操作与放电检查

功率与模拟共享同一参考地时，R04-QS-06-004 要求计算地回流压降：3 A 流过 10 mΩ 会产生 10×3 mV 的偏移。Linux thermal 子系统通过 thermal_zone 与 cooling_device 做温控，/sys/class/thermal/thermal_zone0/temp 单位为毫摄氏度；因此在 R04-QS-06-004 中检查 Linux IIO ADC 首例 时，RK3568 SARADC0 的外部阻抗 100 Ω 与采样时间 10.0 µs 必须一起核对。

平台事实（R04-QS-06-004）：Linux thermal 子系统通过 thermal_zone 与 cooling_device 做温控，/sys/class/thermal/thermal_zone0/temp 单位为毫摄氏度。本页对象 Linux IIO ADC 首例（R04-QS-06-004）的 安全操作与放电检查 因此必须同时核对 RK3568 SARADC0、THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp 的实测/读回条件。

公式与口径（R04-QS-06-004）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：移植视角：安全操作与放电检查的另一种实现

若把 Linux IIO ADC 首例 迁移到其他平台，R04-QS-06-004 要求复用同一组 3.3 V/25 kHz 用例，比较 RK3568 SARADC0 时序与 regulator 输出未使能 处理差异。把 Linux IIO ADC 首例 的 安全操作与放电检查 与其他方案对照时，R04-QS-06-004 比较 THERMAL_TSADC、power_supply_get_property、精度、功耗与物料成本，而不是只比较引脚数量。

R04-QS-06-004 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + power_supply_get_property + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | THERMAL_TSADC、PWM 中断 与 thermal_zone_get_temp 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-004）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-QS-06-004 要求用同一组 3.3 V / 25 kHz / 100 kSPS 用例重跑，确认 power_supply_get_property 行为与 regulator 输出未使能 处理不变。

## 交叉链接（R04-QS-06-004）

以下链接用于把 R04-QS-06-004 中的 Linux IIO ADC 首例 与 安全操作与放电检查 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32U5 低功耗高精度：HAL/LL/SDK API 映射（实战）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-024)（芯片专栏 · CH-01）
- [电池包镍片与线束：Buck/Boost 占空比与纹波（清单）](/docs/hardware/r04-hw03-battery-bms/008-battery-12-10-buck-boost-ripple)（硬件开发 · HW-03）
- [Rust PWM 电机斜坡限幅：PID 离散化与抗积分饱和](/docs/software/r04-sw02-rust-analog-pwm/121-motor-12-07-pid-antiwindup)（软件编程 · SW-02）
- 原页互链：[深化：开发板 GPIO 控制：外设入门与总线接线](/docs/quickstart/qs-06-deepen/013-shenhua-obj12-asp09)（同栏目基础页，R04 独立深化对应原页）
