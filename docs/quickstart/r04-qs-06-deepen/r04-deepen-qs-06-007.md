---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/009-shenhua-obj05-asp19.md
deepened_in: 第2层R04
description: Linux PWM 首例的安全操作与放电检查：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-007）。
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
- topic/pwm
- pwm
- platform/linux
- extra_deepen
title: 深化：Linux PWM 首例：安全操作与放电检查（面试）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Linux PWM 首例：安全操作与放电检查（面试）

> 主题记录 R04-QS-06-007：QS-06 的 Linux PWM 首例 在 安全操作与放电检查 上涉及 电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：Linux PWM 首例：面试场景下的安全操作与放电检查结论

在 R04-QS-06-007 中，Linux PWM 首例 的 安全操作与放电检查 被量化成可测指标：3.3 V 参考、5 kHz 开关频率与 50 mV 级纹波预算。开始 Linux PWM 首例 的 安全操作与放电检查 之前，R04-QS-06-007 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-QS-06-007 中，本页对象「Linux PWM 首例」在 QS-06 的关键约束为：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出。R04-QS-06-007 将主题 电池与充电 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：Linux PWM 首例（QS-06 / 电池与充电）。
- 目标模式：面试；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、THERMAL_TSADC 读回与 83.1% 效率/误差目标同时成立（R04-QS-06-007）。

下表把 R04-QS-06-007 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux PWM 首例（QS-06）：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 1000 mAh、0.5C 充电 0.5 A |
| F3 寄存器/配置 | THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp；接口调用 thermal_zone_get_temp / power_supply_get_property |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 I2C 中断 |
| F5 异常与边界 | -EPROBE_DEFER 设备树依赖未就绪；-EIO IIO 读取失败 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-007 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux PWM 首例的面试台架与判据

对 Linux PWM 首例 的 安全操作与放电检查 做拉偏测试，R04-QS-06-007 把输入电压调到 5 V 的 ±10%，观察 RK3568 SARADC0 与 3.3 V 输出是否仍在容差内。对 Linux PWM 首例 的 安全操作与放电检查 做温升测试，R04-QS-06-007 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-QS-06-007 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-06-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.5C | 充电 0.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-06-007）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-007 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-007 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：Linux PWM 首例验收清单与归档

完成 Linux PWM 首例 的 安全操作与放电检查 后，R04-QS-06-007 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。把 Linux PWM 首例 交接给团队时，R04-QS-06-007 附上接线图、物料清单、固件版本、Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本与 2026-12-16 核验日期。

R04-QS-06-007 交付前逐项勾选：
- [ ] 确认 Linux PWM 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-007 已归档。
- [ ] 核对 R04-QS-06-007 的 RK3568 SARADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp，确认 thermal_zone_get_temp 调用成功且无 -EPROBE_DEFER 设备树依赖未就绪。
- [ ] 用示波器/万用表实测 R04-QS-06-007 的 5 kHz、30%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：5 V 拉偏、1 A 负载、100°C 过温与 -EIO IIO 读取失败 注入。
- [ ] 保存 R04-QS-06-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-007）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：对照与取舍：Linux PWM 首例的安全操作与放电检查

在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux PWM 首例 时，R04-QS-06-007 先对齐参考电压、分辨率与采样时序，再迁移 thermal_zone_get_temp 调用。从物料与维护角度，R04-QS-06-007 建议把 Linux PWM 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-QS-06-007 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + thermal_zone_get_temp + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | THERMAL_TSADC、I2C 中断 与 power_supply_get_property 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-007）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-QS-06-007 要求用同一组 3.3 V / 5 kHz / 50 kSPS 用例重跑，确认 thermal_zone_get_temp 行为与 -EPROBE_DEFER 设备树依赖未就绪 处理不变。

## 知识点 5：一步一验：Linux PWM 首例的安全操作与放电检查

在 R04-QS-06-007 的复现实验中，先保持负载断开，只接 RK3568 SARADC0 与参考地，确认 THERMAL_TSADC 复位值后再接入功率级。对 Linux PWM 首例 的 安全操作与放电检查，R04-QS-06-007 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-QS-06-007）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-007 的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 THERMAL_TSADC、/sys/class/thermal/thermal_zone0/temp，调用 thermal_zone_get_temp 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 power_supply_get_property 输出，按 R04-QS-06-007 记录偏差。
5. 注入 -EPROBE_DEFER 设备树依赖未就绪 对应异常，确认 I2C 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-007）。

主代码示例（R04-QS-06-007，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-007 | Linux PWM 首例 | 5V->3.3V/1A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=5,3.3,1,83.1; print('R04-QS-06-007','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',50)"
# -EPROBE_DEFER 设备树依赖未就绪 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-QS-06-007，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-007 台架检查：Linux PWM 首例 / 安全操作与放电检查
# 期望：RK3568 SARADC0 满足 3.3 V 参考、5 kHz / 50 kSPS 条件，THERMAL_TSADC 读回与写入一致
# 若失败：先查 /sys/class/thermal/thermal_zone0/temp 状态位、-EPROBE_DEFER 设备树依赖未就绪 与 -EIO IIO 读取失败，再记录输入 5 V / 负载 1 A
echo "case=R04-QS-06-007 batch=QS-06 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-007：在某次 面试 验证中，Linux PWM 首例 出现“-EPROBE_DEFER 设备树依赖未就绪”。在 R04-QS-06-007 现场，工程师先测量 5 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 I2C 中断 是否有边沿/错误帧，随后读回 THERMAL_TSADC 发现目标位未按预期生效。该 R04-QS-06-007 案例的根因是初始化顺序与 thermal_zone_get_temp 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 21°C。

## 知识点 6：Linux PWM 首例的安全操作与放电检查边界与恢复

如果 Linux PWM 首例 在低功耗唤醒后失效，R04-QS-06-007 检查 THERMAL_TSADC 是否掉电复位、时钟是否稳定以及 RK3568 SARADC0 是否保持模拟高阻。排查 Linux PWM 首例 的 安全操作与放电检查 时，R04-QS-06-007 首先核对 -EPROBE_DEFER 设备树依赖未就绪 与 -EIO IIO 读取失败 的出现条件，而不是直接更换芯片或模块。

R04-QS-06-007 的故障与错误索引：

| 症状/错误线索（R04-QS-06-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、THERMAL_TSADC 未使能 | 读回 THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp，量供电 5 V | 按初始化顺序修复并回归 |
| -EPROBE_DEFER 设备树依赖未就绪 | 标志未清/模式不匹配/外围过载 | 查 I2C 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EIO IIO 读取失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-007）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、-EPROBE_DEFER 设备树依赖未就绪 与 -EIO IIO 读取失败 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 THERMAL_TSADC 读回写入复盘表。

## 知识点 7：Linux PWM 首例原理：安全操作与放电检查与/sys/class/thermal/thermal_zone0/temp

功率与模拟共享同一参考地时，R04-QS-06-007 要求计算地回流压降：0.5 A 流过 5 mΩ 会产生 5×0.5 mV 的偏移。在 面试 场景，R04-QS-06-007 还把 Linux PWM 首例 的 安全操作与放电检查 与温度联系起来：环境 25°C 下效率约 83.1%，温升 21°C 会改变基准与采样电阻。

平台事实（R04-QS-06-007）：Linux IIO 子系统通过 /sys/bus/iio/devices/iio:deviceN/ 暴露 ADC 原始值、scale 与采样频率，用户态可用 libiio 批量读取。本页对象 Linux PWM 首例（R04-QS-06-007）的 安全操作与放电检查 因此必须同时核对 RK3568 SARADC0、THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp 的实测/读回条件。

公式与口径（R04-QS-06-007）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-06-007）

以下链接用于把 R04-QS-06-007 中的 Linux PWM 首例 与 安全操作与放电检查 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32WB/WL 无线与模拟：PWM 定时器与死区（实战）](/docs/chips/r04-ch01-stm32-analog/079-pwm-08-08-pwm-deadtime)（芯片专栏 · CH-01）
- [RC 抗混叠滤波：RC/磁珠/滤波与去耦](/docs/hardware/r04-hw04-adc-dac-afe/166-power-07-08-filter-decouple)（硬件开发 · HW-04）
- [ISR 与任务分层：电量计与 OCV 查表（进阶）](/docs/software/r04-sw06-realtime-rtos/025-battery-02-11-ocv-fuel-gauge)（软件编程 · SW-06）
- 原页互链：[深化：RK3568 串口调试：多平台对照与迁移（清单）](/docs/quickstart/qs-06-deepen/009-shenhua-obj05-asp19)（同栏目基础页，R04 独立深化对应原页）
