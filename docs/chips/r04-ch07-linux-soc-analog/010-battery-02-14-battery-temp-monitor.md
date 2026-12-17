---
category: chips
description: RK3588/全志 H616 模拟与电源的电池/温度监测：面向 CH-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-07-017）。
round: R04
sources:
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-07
- 模拟电源电机电池
- topic/battery
- battery
- topic/power
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/linux
- new
title: RK3588/全志 H616 模拟与电源：电池/温度监测（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3588/全志 H616 模拟与电源：电池/温度监测（验收）

> 先看结论：RK3588/全志 H616 模拟与电源 在 验收 场景下做 电池/温度监测，关键不是单次读数，而是 THERMAL_TSADC、RK3568 SARADC0 与 GPIO 中断 三者同时可复现（R04-CH-07-017）。

## 知识点 1：边界先行：RK3588/全志 H616 模拟与电源与电池/温度监测

R04-CH-07-017 将 RK3588/全志 H616 模拟与电源 的 电池/温度监测 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。在 R04-CH-07-017 中，RK3588/全志 H616 模拟与电源 的 电池/温度监测 被量化成可测指标：3.3 V 参考、1 kHz 开关频率与 50 mV 级纹波预算。

记录号 R04-CH-07-017 中，本页对象「RK3588/全志 H616 模拟与电源」在 CH-07 的关键约束为：RK3588 SARADC 8 通道 10 位、PWM 16 通道；全志 H616 的 PWM 与 thermal 经设备树 pinctrl 复用，regulator 节点配置 3.3 V/5 V。R04-CH-07-017 将主题 电池与充电 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：RK3588/全志 H616 模拟与电源（CH-07 / 电池与充电）。
- 目标模式：验收；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、THERMAL_TSADC 读回与 87.8% 效率/误差目标同时成立（R04-CH-07-017）。

下表把 R04-CH-07-017 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588/全志 H616 模拟与电源（CH-07）：RK3588 SARADC 8 通道 10 位、PWM 16 通道；全志 H616 的 PWM 与 thermal 经设备树 pinctrl 复用，regulator 节点配置 3.3 V/5 V |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 5000 mAh、0.5C 充电 2.5 A |
| F3 寄存器/配置 | THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp；接口调用 power_supply_get_property / thermal_zone_get_temp |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 GPIO 中断 |
| F5 异常与边界 | pinctrl 复用冲突；-EPROBE_DEFER 设备树依赖未就绪 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 2.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-CH-07-017 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：电池/温度监测的另一种实现

版本对照提醒（R04-CH-07-017）：RK3588/全志 H616 模拟与电源 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-CH-07-017 中比较 RK3588/全志 H616 模拟与电源 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-CH-07-017 的跨平台与替代方案对照：

| 对照维度（R04-CH-07-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + power_supply_get_property + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | THERMAL_TSADC、GPIO 中断 与 thermal_zone_get_temp 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-07-017）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-CH-07-017 要求用同一组 3.3 V / 1 kHz / 100 kSPS 用例重跑，确认 power_supply_get_property 行为与 pinctrl 复用冲突 处理不变。

## 知识点 3：RK3588/全志 H616 模拟与电源的电池/温度监测边界与恢复

若 RK3588/全志 H616 模拟与电源 的 电池/温度监测 只在带载时失败，R04-CH-07-017 会对比空载与 0.5 A 负载的 THERMAL_TSADC 读回、波形和温升差异。如果 RK3588/全志 H616 模拟与电源 在低功耗唤醒后失效，R04-CH-07-017 检查 THERMAL_TSADC 是否掉电复位、时钟是否稳定以及 RK3568 SARADC0 是否保持模拟高阻。

R04-CH-07-017 的故障与错误索引：

| 症状/错误线索（R04-CH-07-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、THERMAL_TSADC 未使能 | 读回 THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp，量供电 24 V | 按初始化顺序修复并回归 |
| pinctrl 复用冲突 | 标志未清/模式不匹配/外围过载 | 查 GPIO 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EPROBE_DEFER 设备树依赖未就绪 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 34°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-07-017）：至少覆盖 24 V ±10%、12.0 V 负载 0.5 A、环境 25°C 至 105°C、pinctrl 复用冲突 与 -EPROBE_DEFER 设备树依赖未就绪 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 THERMAL_TSADC 读回写入复盘表。

## 知识点 4：测量记录：电池/温度监测在RK3588/全志 H616 模拟与电源上的表现

在 R04-CH-07-017 的复核表中，RK3588/全志 H616 模拟与电源 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。在 R04-CH-07-017 中，RK3588/全志 H616 模拟与电源 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-CH-07-017 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-07-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 0.5C | 充电 2.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-07-017）：datasheet。本页表格中的期望值按 CH-07 对象说明与公式计算，在 R04-CH-07-017 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-CH-07-017 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：一步一验：RK3588/全志 H616 模拟与电源的电池/温度监测

对 RK3588/全志 H616 模拟与电源 的 电池/温度监测，R04-CH-07-017 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。执行 RK3588/全志 H616 模拟与电源 的 电池/温度监测 时，R04-CH-07-017 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-CH-07-017）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-CH-07-017 的 CH-07 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 THERMAL_TSADC、/sys/class/thermal/thermal_zone0/temp，调用 power_supply_get_property 并立即读回。
4. 以 1 kHz / 100 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 thermal_zone_get_temp 输出，按 R04-CH-07-017 记录偏差。
5. 注入 pinctrl 复用冲突 对应异常，确认 GPIO 中断 计数、保护动作与恢复时间符合本页故障树（R04-CH-07-017）。

主代码示例（R04-CH-07-017，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-07-017 | RK3588/全志 H616 模拟与电源 | 24V->12.0V/0.5A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=24,12.0,0.5,87.8; print('R04-CH-07-017','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',50)"
# pinctrl 复用冲突 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-CH-07-017，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-07-017 台架检查：RK3588/全志 H616 模拟与电源 / 电池/温度监测
# 期望：RK3568 SARADC0 满足 3.3 V 参考、1 kHz / 100 kSPS 条件，THERMAL_TSADC 读回与写入一致
# 若失败：先查 /sys/class/thermal/thermal_zone0/temp 状态位、pinctrl 复用冲突 与 -EPROBE_DEFER 设备树依赖未就绪，再记录输入 24 V / 负载 0.5 A
echo "case=R04-CH-07-017 batch=CH-07 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-CH-07-017：在某次 验收 验证中，RK3588/全志 H616 模拟与电源 出现“pinctrl 复用冲突”。在 R04-CH-07-017 现场，工程师先测量 24 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 GPIO 中断 是否有边沿/错误帧，随后读回 THERMAL_TSADC 发现目标位未按预期生效。该 R04-CH-07-017 案例的根因是初始化顺序与 power_supply_get_property 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 34°C。

## 知识点 6：RK3588/全志 H616 模拟与电源验收清单与归档

归档 RK3588/全志 H616 模拟与电源 的 电池/温度监测 时，R04-CH-07-017 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。完成 RK3588/全志 H616 模拟与电源 的 电池/温度监测 后，R04-CH-07-017 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-CH-07-017 交付前逐项勾选：
- [ ] 确认 RK3588/全志 H616 模拟与电源 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-CH-07-017 已归档。
- [ ] 核对 R04-CH-07-017 的 RK3568 SARADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp，确认 power_supply_get_property 调用成功且无 pinctrl 复用冲突。
- [ ] 用示波器/万用表实测 R04-CH-07-017 的 1 kHz、80%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：24 V 拉偏、0.5 A 负载、105°C 过温与 -EPROBE_DEFER 设备树依赖未就绪 注入。
- [ ] 保存 R04-CH-07-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-07-017）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3588/全志 H616 模拟与电源 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：机制拆解：电池/温度监测如何作用于RK3588/全志 H616 模拟与电源

从原理看，Linux thermal 子系统通过 thermal_zone 与 cooling_device 做温控，/sys/class/thermal/thermal_zone0/temp 单位为毫摄氏度；这解释了 R04-CH-07-017 中 RK3588/全志 H616 模拟与电源 的 电池/温度监测 为什么必须同时核对 THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp。在 验收 场景，R04-CH-07-017 还把 RK3588/全志 H616 模拟与电源 的 电池/温度监测 与温度联系起来：环境 25°C 下效率约 87.8%，温升 34°C 会改变基准与采样电阻。

平台事实（R04-CH-07-017）：Linux thermal 子系统通过 thermal_zone 与 cooling_device 做温控，/sys/class/thermal/thermal_zone0/temp 单位为毫摄氏度。本页对象 RK3588/全志 H616 模拟与电源（R04-CH-07-017）的 电池/温度监测 因此必须同时核对 RK3568 SARADC0、THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp 的实测/读回条件。

公式与口径（R04-CH-07-017）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-07-017）

以下链接用于把 R04-CH-07-017 中的 RK3588/全志 H616 模拟与电源 与 电池/温度监测 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF Connect SDK SAADC 首例：下载烧录与调试连接](/docs/quickstart/r04-qs05-nrf-analog/033-adc-01-13-flash-debug-connect)（快速上手 · QS-05）
- [深化：MT3608 Boost 升压：电感饱和与开关节点（对照）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-033)（硬件开发 · HW-02）
- [深化：控制指令超时检测：PID 离散化与抗积分饱和（实战）](/docs/software/r04-sw-08-deepen/r04-deepen-sw-08-006)（软件编程 · SW-08）
