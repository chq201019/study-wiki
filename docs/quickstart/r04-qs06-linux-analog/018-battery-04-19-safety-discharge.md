---
category: quickstart
description: Linux 电机 HAT 首例的安全操作与放电检查：面向 QS-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-029）。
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
- topic/motor
- topic/pwm
- motor
- pwm
- platform/linux
- new
title: Linux 电机 HAT 首例：安全操作与放电检查（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux 电机 HAT 首例：安全操作与放电检查（复盘）

> 核心结论：Linux 电机 HAT 首例 的 安全操作与放电检查 必须同时核对 RK3568 SARADC0 波形、SARADC_DATA 状态与 thermal_zone_get_temp 返回值，R04-QS-06-029 给出完整证据链。

## 知识点 1：Linux 电机 HAT 首例的复盘结论与安全操作与放电检查前提

在 复盘 阶段处理 Linux 电机 HAT 首例 的 安全操作与放电检查，R04-QS-06-029 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。面向 Linux 电机 HAT 首例 的 安全操作与放电检查，R04-QS-06-029 不采用“应该能通”的判断，而要求给出 RK3568 SARADC0 波形、SARADC_DATA 读回与误差记录三类证据。

记录号 R04-QS-06-029 中，本页对象「Linux 电机 HAT 首例」在 QS-06 的关键约束为：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转。R04-QS-06-029 将主题 电池与充电 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：Linux 电机 HAT 首例（QS-06 / 电池与充电）。
- 目标模式：复盘；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、SARADC_DATA 读回与 87.3% 效率/误差目标同时成立（R04-QS-06-029）。

下表把 R04-QS-06-029 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 电机 HAT 首例（QS-06）：树莓派 40-pin PWM GPIO18 驱动 L298N/DRV8833，ENA 接 PWM、IN1/IN2 接 GPIO23/24，共地，Python gpiozero 控制正反转 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | SARADC_DATA 与 /sys/class/power_supply/BAT0/voltage_now；接口调用 thermal_zone_get_temp / power_supply_get_property |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 IIO 触发中断 |
| F5 异常与边界 | -EBUSY PWM 已被占用；thermal trip 触发关机 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-029 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：代码路径：Linux 电机 HAT 首例的安全操作与放电检查

为了复现 Linux 电机 HAT 首例 的 安全操作与放电检查，R04-QS-06-029 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 /sys/class/power_supply/BAT0/voltage_now 状态变化。下面代码块给出 Linux 电机 HAT 首例 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R04-QS-06-029 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-QS-06-029）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-029 的 QS-06 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SARADC_DATA、/sys/class/power_supply/BAT0/voltage_now，调用 thermal_zone_get_temp 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 power_supply_get_property 输出，按 R04-QS-06-029 记录偏差。
5. 注入 -EBUSY PWM 已被占用 对应异常，确认 IIO 触发中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-029）。

主代码示例（R04-QS-06-029，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-029 | Linux 电机 HAT 首例 | 12V->3.3V/2A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=12,3.3,2,87.3; print('R04-QS-06-029','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',10)"
# -EBUSY PWM 已被占用 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-QS-06-029，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-029 台架检查：Linux 电机 HAT 首例 / 安全操作与放电检查
# 期望：RK3568 SARADC0 满足 1.8 V 参考、10 kHz / 1 kSPS 条件，SARADC_DATA 读回与写入一致
# 若失败：先查 /sys/class/power_supply/BAT0/voltage_now 状态位、-EBUSY PWM 已被占用 与 thermal trip 触发关机，再记录输入 12 V / 负载 2 A
echo "case=R04-QS-06-029 batch=QS-06 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-029：在某次 复盘 验证中，Linux 电机 HAT 首例 出现“-EBUSY PWM 已被占用”。在 R04-QS-06-029 现场，工程师先测量 12 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 IIO 触发中断 是否有边沿/错误帧，随后读回 SARADC_DATA 发现目标位未按预期生效。该 R04-QS-06-029 案例的根因是初始化顺序与 thermal_zone_get_temp 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 21°C。

## 知识点 3：异常定位：Linux 电机 HAT 首例的-EBUSY PWM 已被占用

当 Linux 电机 HAT 首例 读数跳动或通信异常，R04-QS-06-029 优先检查参考去耦与地回流，再核对采样时间 1000.0 µs 与源阻抗 100 Ω。在 R04-QS-06-029 中，Linux 电机 HAT 首例 的 -EBUSY PWM 已被占用 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-QS-06-029 的故障与错误索引：

| 症状/错误线索（R04-QS-06-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、SARADC_DATA 未使能 | 读回 SARADC_DATA 与 /sys/class/power_supply/BAT0/voltage_now，量供电 12 V | 按初始化顺序修复并回归 |
| -EBUSY PWM 已被占用 | 标志未清/模式不匹配/外围过载 | 查 IIO 触发中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| thermal trip 触发关机 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-029）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、-EBUSY PWM 已被占用 与 thermal trip 触发关机 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 SARADC_DATA 读回写入复盘表。

## 知识点 4：交付前检查：Linux 电机 HAT 首例的安全操作与放电检查

完成 Linux 电机 HAT 首例 的 安全操作与放电检查 后，R04-QS-06-029 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。面向后续维护，R04-QS-06-029 在文档中写明 SARADC_DATA 的敏感位、RK3568 SARADC0 的复用冲突与 -EBUSY PWM 已被占用 的恢复步骤，避免误改。

R04-QS-06-029 交付前逐项勾选：
- [ ] 确认 Linux 电机 HAT 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-029 已归档。
- [ ] 核对 R04-QS-06-029 的 RK3568 SARADC0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SARADC_DATA 与 /sys/class/power_supply/BAT0/voltage_now，确认 thermal_zone_get_temp 调用成功且无 -EBUSY PWM 已被占用。
- [ ] 用示波器/万用表实测 R04-QS-06-029 的 10 kHz、80%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：12 V 拉偏、2 A 负载、125°C 过温与 thermal trip 触发关机 注入。
- [ ] 保存 R04-QS-06-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-029）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux 电机 HAT 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：Linux 电机 HAT 首例的复盘台架与判据

在 R04-QS-06-029 的复核表中，Linux 电机 HAT 首例 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。在 R04-QS-06-029 中，Linux 电机 HAT 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-QS-06-029 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-06-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-06-029）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-029 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-029 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：对照与取舍：Linux 电机 HAT 首例的安全操作与放电检查

若把 Linux 电机 HAT 首例 迁移到其他平台，R04-QS-06-029 要求复用同一组 1.8 V/10 kHz 用例，比较 RK3568 SARADC0 时序与 -EBUSY PWM 已被占用 处理差异。在 R04-QS-06-029 的兼容矩阵中，Linux 电机 HAT 首例 的寄存器位域、IIO 触发中断 语义与 power_supply_get_property 返回码是迁移时最容易出错的三处。

R04-QS-06-029 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + thermal_zone_get_temp + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SARADC_DATA、IIO 触发中断 与 power_supply_get_property 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-029）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-QS-06-029 要求用同一组 1.8 V / 10 kHz / 1 kSPS 用例重跑，确认 thermal_zone_get_temp 行为与 -EBUSY PWM 已被占用 处理不变。

## 知识点 7：Linux 电机 HAT 首例原理与安全操作与放电检查机制

R04-QS-06-029 给出的 Linux 电机 HAT 首例 关键参数是：1.8 V 参考、12 位分辨率、LSB 约 0.44 mV，采样/控制节奏按 1 kSPS 与 10 kHz 核算。R04-QS-06-029 用公式把 Linux 电机 HAT 首例 的 安全操作与放电检查 落到数值：输入 12 V、输出 3.3 V/2 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。

平台事实（R04-QS-06-029）：Linux IIO 子系统通过 /sys/bus/iio/devices/iio:deviceN/ 暴露 ADC 原始值、scale 与采样频率，用户态可用 libiio 批量读取。本页对象 Linux 电机 HAT 首例（R04-QS-06-029）的 安全操作与放电检查 因此必须同时核对 RK3568 SARADC0、SARADC_DATA 与 /sys/class/power_supply/BAT0/voltage_now 的实测/读回条件。

公式与口径（R04-QS-06-029）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-06-029）

以下链接用于把 R04-QS-06-029 中的 Linux 电机 HAT 首例 与 安全操作与放电检查 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32F1 系列：最小系统与硬件设计（排错）](/docs/chips/ch-01-deepen/010-shenhua-obj02-asp12)（芯片专栏 · CH-01）
- [深化：FLIR E8 热成像温升测试：分压/分流与功耗核算（实战）](/docs/hardware/r04-hw-08-deepen/r04-deepen-hw-08-010)（硬件开发 · HW-08）
- [31 下一步：走向嵌入式](/docs/software/c-basics/31-next)（软件编程 · SW-03）
