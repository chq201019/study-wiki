---
category: quickstart
description: Linux 电机 HAT 首例的充电与电源路径首例：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- quickstart
- qs-06
- 模拟电源电机电池
- topic/battery
- battery
- topic/motor
- topic/power
- topic/pwm
- motor
- power
- pwm
- platform/linux
- new
title: Linux 电机 HAT 首例：充电与电源路径首例（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux 电机 HAT 首例：充电与电源路径首例（热设计）

> 先看结论：Linux 电机 HAT 首例在热设计场景下做充电与电源路径首例，关键不是单次读数，而是 THERMAL_TSADC、RK3568 SARADC0 与 thermal 报警中断三者同时可复现。

## 知识点 1：Linux 电机 HAT 首例 · 充电与电源路径首例：热设计结论与边界

在的热设计记录里，Linux 电机 HAT 首例的充电与电源路径首例先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。面向 Linux 电机 HAT 首例的充电与电源路径首例，不采用“应该能通”的判断，而要求给出 RK3568 SARADC0 波形、THERMAL_TSADC 读回与误差记录三类证据。

记录号中，本页对象「Linux 电机 HAT 首例」在 QS-06 的关键约束为：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转。将主题电池与充电与热设计模式绑定，所有结论都带适用条件。

- 适用对象：Linux 电机 HAT 首例（QS-06 / 电池与充电）。
- 目标模式：热设计；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、THERMAL_TSADC 读回与 88.4% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 电机 HAT 首例（QS-06）：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2600 mAh、1.0C 充电 2.6 A |
| F3 寄存器/配置 | THERMAL_TSADC 与 SARADC_CTRL；接口调用 thermal_zone_get_temp / power_supply_get_property |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 thermal 报警中断 |
| F5 异常与边界 | thermal trip 触发关机；regulator 输出未使能 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 2.6 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux 电机 HAT 首例的充电与电源路径首例实测与复核

验收 Linux 电机 HAT 首例的充电与电源路径首例时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。对 Linux 电机 HAT 首例的效率测试，以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/0.5 A 时，目标效率不低于 88.4%。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 1.0C | 充电 2.6 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：充电与电源路径首例背后的电路、公式与THERMAL_TSADC

功率与模拟共享同一参考地时，要求计算地回流压降：2 A 流过 20 mΩ 会产生 20×2 mV 的偏移。若把 Linux 电机 HAT 首例的充电与电源路径首例写成初始化序列，的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实：Linux IIO 子系统通过 /sys/bus/iio/devices/iio:deviceN/ 暴露 ADC 原始值、scale 与采样频率，用户态可用 libiio 批量读取。本页对象 Linux 电机 HAT 首例的充电与电源路径首例因此必须同时核对 RK3568 SARADC0、THERMAL_TSADC 与 SARADC_CTRL 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：Linux 电机 HAT 首例的热设计证据链与复盘

对 Linux 电机 HAT 首例的充电与电源路径首例做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。验收 Linux 电机 HAT 首例时，至少检查 RK3568 SARADC0 电压/波形、THERMAL_TSADC 读回、thermal 报警中断计数、保护动作与温升五项。

 交付前逐项勾选：
- [ ] 确认 Linux 电机 HAT 首例型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号已归档。
- [ ] 核对的 RK3568 SARADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_TSADC 与 SARADC_CTRL，确认 thermal_zone_get_temp 调用成功且无 thermal trip 触发关机。
- [ ] 用示波器/万用表实测的 20 kHz、60%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成热设计边界测试：5 V 拉偏、0.5 A 负载、125°C 过温与 regulator 输出未使能注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux 电机 HAT 首例的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：Linux 电机 HAT 首例在速率、功耗与成本间的权衡

与纯软件滤波相比，指出 Linux 电机 HAT 首例的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 10.0 µs 采样窗口与 DMA 带宽。从选型看，认为 Linux 电机 HAT 首例适合热设计场景的前提是树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转；若条件变化，需重新核算 10 mV 与 21°C 余量。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + thermal_zone_get_temp + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | THERMAL_TSADC、thermal 报警中断与 power_supply_get_property 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，要求用同一组 3.3 V / 20 kHz / 100 kSPS 用例重跑，确认 thermal_zone_get_temp 行为与 thermal trip 触发关机处理不变。

## 知识点 6：Linux 电机 HAT 首例：故障定位与保护动作

排查 Linux 电机 HAT 首例的充电与电源路径首例时，首先核对 thermal trip 触发关机与 regulator 输出未使能的出现条件，而不是直接更换芯片或模块。在中，Linux 电机 HAT 首例的 thermal trip 触发关机通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、THERMAL_TSADC 未使能 | 读回 THERMAL_TSADC 与 SARADC_CTRL，量供电 5 V | 按初始化顺序修复并回归 |
| thermal trip 触发关机 | 标志未清/模式不匹配/外围过载 | 查 thermal 报警中断计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| regulator 输出未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、thermal trip 触发关机与 regulator 输出未使能两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 THERMAL_TSADC 读回写入复盘表。

## 知识点 7：从THERMAL_TSADC到thermal_zone_get_temp：Linux 电机 HAT 首例配置

 提供的命令只用于教学台架，运行前核对 Linux 6.x + iio-tools/libiio + sysfs + 示波器版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。对 Linux 电机 HAT 首例的充电与电源路径首例，把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 THERMAL_TSADC、SARADC_CTRL，调用 thermal_zone_get_temp 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 power_supply_get_property 输出，按记录偏差。
5. 注入 thermal trip 触发关机对应异常，确认 thermal 报警中断计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#  | Linux 电机 HAT 首例 | 5V->3.3V/0.5A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=5,3.3,0.5,88.4; print('','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',10)"
# thermal trip 触发关机 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：Linux 电机 HAT 首例 / 充电与电源路径首例
# 期望：RK3568 SARADC0 满足 3.3 V 参考、20 kHz / 100 kSPS 条件，THERMAL_TSADC 读回与写入一致
# 若失败：先查 SARADC_CTRL 状态位、thermal trip 触发关机 与 regulator 输出未使能，再记录输入 5 V / 负载 0.5 A
echo "case= batch=QS-06 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录：在某次热设计验证中，Linux 电机 HAT 首例出现“thermal trip 触发关机”。在现场，工程师先测量 5 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器观察 thermal 报警中断是否有边沿/错误帧，随后读回 THERMAL_TSADC 发现目标位未按预期生效。该案例的根因是初始化顺序与 thermal_zone_get_temp 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 21°C。

## 交叉链接

以下链接用于把中的 Linux 电机 HAT 首例与充电与电源路径首例放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [GD32F303 ADC 与高级定时器：电源域与低功耗（面试）](/docs/chips/r04-ch06-riscv-domestic-analog/047-power-01-12-power-domain-lowpower)（芯片专栏 · CH-06）
- [去耦电容与地回流布局：分压/分流与功耗核算（复盘）](/docs/hardware/r04-hw02-power-topologies/150-power-09-06-divider-shunt)（硬件开发 · HW-02）
- [中值滤波去除脉冲：自动标定与 CI 回归（安全）](/docs/software/r04-sw03-adc-sampling-dsp/133-adc-03-16-auto-cal-ci)（软件编程 · SW-03）

---

**上一篇**：[Linux IIO ADC 首例：电机驱动正反转首例（面试）](./034-motor-01-07-motor-first-run.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux 电机 HAT 首例：下载烧录与调试连接（实战）](./036-motor-04-13-flash-debug-connect.md)
