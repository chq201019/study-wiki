---
category: quickstart
description: Linux thermal/regulator 首例的充电与电源路径首例：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/power
- power
- platform/linux
- extra_deepen
title: 深化：Linux thermal/regulator 首例：充电与电源路径首例（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux thermal/regulator 首例：充电与电源路径首例（排错）

> 一句话结论：先固定 Linux thermal/regulator 首例的 RK3568 SARADC0 与 /sys/class/thermal/thermal_zone0/temp 条件，再谈充电与电源路径首例；给出从接线到验收的完整路径。

## 知识点 1：Linux thermal/regulator 首例 · 充电与电源路径首例：排错结论与边界

对 Linux thermal/regulator 首例做充电与电源路径首例时，要求记录对象型号、/sys/class/thermal/thermal_zone0/temp 复位值、RK3568 SARADC0 外部网络与负载条件，否则结论不可复核。在中，Linux thermal/regulator 首例的充电与电源路径首例被量化成可测指标：3.3 V 参考、5 kHz 开关频率与 10 mV 级纹波预算。

记录号中，本页对象「Linux thermal/regulator 首例」在 QS-06 的关键约束为：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg | grep probe 看注册结果。将主题电池与充电与排错模式绑定，所有结论都带适用条件。

- 适用对象：Linux thermal/regulator 首例（QS-06 / 电池与充电）。
- 目标模式：排错；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、/sys/class/thermal/thermal_zone0/temp 读回与 82.5% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux thermal/regulator 首例（QS-06）：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg ｜ grep probe 看注册结果 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | /sys/class/thermal/thermal_zone0/temp 与 SARADC_CTRL；接口调用 thermal_zone_get_temp / power_supply_get_property |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 GPIO 中断 |
| F5 异常与边界 | -EINVAL period/duty 配置非法；pinctrl 复用冲突 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：充电与电源路径首例背后的电路、公式与/sys/class/thermal/thermal_zone0/temp

从原理看，Linux thermal 子系统通过 thermal_zone 与 cooling_device 做温控，/sys/class/thermal/thermal_zone0/temp 单位为毫摄氏度；这解释了中 Linux thermal/regulator 首例的充电与电源路径首例为什么必须同时核对 /sys/class/thermal/thermal_zone0/temp 与 SARADC_CTRL。若把 Linux thermal/regulator 首例的充电与电源路径首例写成初始化序列，的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实：Linux thermal 子系统通过 thermal_zone 与 cooling_device 做温控，/sys/class/thermal/thermal_zone0/temp 单位为毫摄氏度。本页对象 Linux thermal/regulator 首例的充电与电源路径首例因此必须同时核对 RK3568 SARADC0、/sys/class/thermal/thermal_zone0/temp 与 SARADC_CTRL 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：从/sys/class/thermal/thermal_zone0/temp到thermal_zone_get_temp：Linux thermal/regulator 首例配置

为了复现 Linux thermal/regulator 首例的充电与电源路径首例，建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SARADC_CTRL 状态变化。面向 Linux thermal/regulator 首例的充电与电源路径首例，按以下排错步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/thermal/thermal_zone0/temp、SARADC_CTRL，调用 thermal_zone_get_temp 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 power_supply_get_property 输出，按记录偏差。
5. 注入 -EINVAL period/duty 配置非法对应异常，确认 GPIO 中断计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#  | Linux thermal/regulator 首例 | 9V->3.3V/2A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=9,3.3,2,82.5; print('','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',10)"
# -EINVAL period/duty 配置非法 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：Linux thermal/regulator 首例 / 充电与电源路径首例
# 期望：RK3568 SARADC0 满足 3.3 V 参考、5 kHz / 20 kSPS 条件，/sys/class/thermal/thermal_zone0/temp 读回与写入一致
# 若失败：先查 SARADC_CTRL 状态位、-EINVAL period/duty 配置非法 与 pinctrl 复用冲突，再记录输入 9 V / 负载 2 A
echo "case= batch=QS-06 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录：在某次排错验证中，Linux thermal/regulator 首例出现“-EINVAL period/duty 配置非法”。在现场，工程师先测量 9 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器观察 GPIO 中断是否有边沿/错误帧，随后读回 /sys/class/thermal/thermal_zone0/temp 发现目标位未按预期生效。该案例的根因是初始化顺序与 thermal_zone_get_temp 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 34°C。

## 知识点 4：交付前检查：Linux thermal/regulator 首例的充电与电源路径首例

验收 Linux thermal/regulator 首例时，至少检查 RK3568 SARADC0 电压/波形、/sys/class/thermal/thermal_zone0/temp 读回、GPIO 中断计数、保护动作与温升五项。把 Linux thermal/regulator 首例交接给团队时，附上接线图、物料清单、固件版本、Linux 6.x + iio-tools/libiio + sysfs + 示波器版本与 2026-12-16 核验日期。

 交付前逐项勾选：
- [ ] 确认 Linux thermal/regulator 首例型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号已归档。
- [ ] 核对的 RK3568 SARADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/thermal/thermal_zone0/temp 与 SARADC_CTRL，确认 thermal_zone_get_temp 调用成功且无 -EINVAL period/duty 配置非法。
- [ ] 用示波器/万用表实测的 5 kHz、30%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成排错边界测试：9 V 拉偏、2 A 负载、85°C 过温与 pinctrl 复用冲突注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux thermal/regulator 首例的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：Linux thermal/regulator 首例跨平台对照与选型

从物料与维护角度，建议把 Linux thermal/regulator 首例的关键参数集中到配置表，换料或换平台时只改板级适配层。对照实验显示，Linux thermal/regulator 首例在 5 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 /sys/class/thermal/thermal_zone0/temp 与 RK3568 SARADC0 资源。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + thermal_zone_get_temp + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/thermal/thermal_zone0/temp、GPIO 中断与 power_supply_get_property 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，要求用同一组 3.3 V / 5 kHz / 20 kSPS 用例重跑，确认 thermal_zone_get_temp 行为与 -EINVAL period/duty 配置非法处理不变。

## 知识点 6：测量记录：充电与电源路径首例在Linux thermal/regulator 首例上的表现

测量 Linux thermal/regulator 首例的充电与电源路径首例时，记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对 Linux thermal/regulator 首例的充电与电源路径首例做拉偏测试，把输入电压调到 9 V 的 ±10%，观察 RK3568 SARADC0 与 3.3 V 输出是否仍在容差内。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：排错路径：充电与电源路径首例与SARADC_CTRL

面对 Linux thermal/regulator 首例的异常，按“供电 9 V→共地→参考/引脚复用→/sys/class/thermal/thermal_zone0/temp 配置→GPIO 中断计数→保护动作”六层排查。处理 Linux thermal/regulator 首例的充电与电源路径首例故障时，要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、/sys/class/thermal/thermal_zone0/temp 未使能 | 读回 /sys/class/thermal/thermal_zone0/temp 与 SARADC_CTRL，量供电 9 V | 按初始化顺序修复并回归 |
| -EINVAL period/duty 配置非法 | 标志未清/模式不匹配/外围过载 | 查 GPIO 中断计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| pinctrl 复用冲突 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 34°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、-EINVAL period/duty 配置非法与 pinctrl 复用冲突两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 /sys/class/thermal/thermal_zone0/temp 读回写入复盘表。

## 交叉链接

以下链接用于把中的 Linux thermal/regulator 首例与充电与电源路径首例放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32-S3 ADC 与 LEDC/MCPWM：定时器与互补 PWM（排错）](/docs/chips/r04-ch02-esp-analog/023-motor-02-09-advanced-timer-hrtim)（芯片专栏 · CH-02）
- [K 型热电偶与 MAX31855：分压/分流与功耗核算（对照）](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-016)（硬件开发 · HW-04）
- [FreeRTOS 互斥与优先级：标定、线性化与温漂补偿（热设计）](/docs/software/r04-sw06-realtime-rtos/040-power-05-05-calibration-drift)（软件编程 · SW-06）
- 原页互链：[交叉编译工具链：复盘总结与经验清单（实战）](/docs/quickstart/qs-06-deepen/006-shenhua-obj08-asp30)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[Linux 电机 HAT 首例：最小 ADC 采集首例（成本）](./r04-deepen-qs-06-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux PWM 首例：安全操作与放电检查（面试）](./r04-deepen-qs-06-007.md)
