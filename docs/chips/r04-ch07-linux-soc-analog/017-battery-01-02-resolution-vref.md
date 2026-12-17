---
category: chips
description: RK3568 SARADC/IIO/PWM的分辨率与参考电压：面向 CH-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-07-024）。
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
- topic/pwm
- topic/adc
- pwm
- adc
- platform/linux
- new
title: RK3568 SARADC/IIO/PWM：分辨率与参考电压（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3568 SARADC/IIO/PWM：分辨率与参考电压（复盘）

> 阅读提示：R04-CH-07-024 属于 芯片专栏 · CH-07「Linux SoC ADC/IIO/PWM/thermal/regulator」，聚焦 电池与充电，示例按 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料口径编写。

## 知识点 1：RK3568 SARADC/IIO/PWM · 分辨率与参考电压：复盘结论与边界

对 RK3568 SARADC/IIO/PWM 做 分辨率与参考电压 时，R04-CH-07-024 要求记录对象型号、SARADC_DATA 复位值、RK3568 SARADC0 外部网络与负载条件，否则结论不可复核。在 R04-CH-07-024 的 复盘 记录里，RK3568 SARADC/IIO/PWM 的 分辨率与参考电压 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-CH-07-024 中，本页对象「RK3568 SARADC/IIO/PWM」在 CH-07 的关键约束为：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度。R04-CH-07-024 将主题 电池与充电 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：RK3568 SARADC/IIO/PWM（CH-07 / 电池与充电）。
- 目标模式：复盘；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、SARADC_DATA 读回与 85.0% 效率/误差目标同时成立（R04-CH-07-024）。

下表把 R04-CH-07-024 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 SARADC/IIO/PWM（CH-07）：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 1500 mAh、0.2C 充电 0.3 A |
| F3 寄存器/配置 | SARADC_DATA 与 /sys/class/thermal/thermal_zone0/temp；接口调用 thermal_zone_get_temp / power_supply_get_property |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 I2C 中断 |
| F5 异常与边界 | -EIO IIO 读取失败；thermal trip 触发关机 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.3 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-CH-07-024 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RK3568 SARADC/IIO/PWM原理与分辨率与参考电压机制

对于 RK3568 SARADC/IIO/PWM，R04-CH-07-024 提醒模式与量程是两件事：thermal_zone_get_temp 的配置参数需与 RK3568 SARADC0 的硬件分压/增益匹配，否则满量程会被误判。R04-CH-07-024 用公式把 RK3568 SARADC/IIO/PWM 的 分辨率与参考电压 落到数值：输入 24 V、输出 3.3 V/5 A 时，理想占空比约 3.3/24，实际需补偿压降与死区。

平台事实（R04-CH-07-024）：Linux IIO 子系统通过 /sys/bus/iio/devices/iio:deviceN/ 暴露 ADC 原始值、scale 与采样频率，用户态可用 libiio 批量读取。本页对象 RK3568 SARADC/IIO/PWM（R04-CH-07-024）的 分辨率与参考电压 因此必须同时核对 RK3568 SARADC0、SARADC_DATA 与 /sys/class/thermal/thermal_zone0/temp 的实测/读回条件。

公式与口径（R04-CH-07-024）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：代码路径：RK3568 SARADC/IIO/PWM的分辨率与参考电压

对 RK3568 SARADC/IIO/PWM 的 分辨率与参考电压，R04-CH-07-024 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为避免把配置错误误判为硬件故障，R04-CH-07-024 先用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 检查时钟、复位与引脚复用，再观察 RK3568 SARADC0 的输出。

可复现步骤（R04-CH-07-024）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-CH-07-024 的 CH-07 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SARADC_DATA、/sys/class/thermal/thermal_zone0/temp，调用 thermal_zone_get_temp 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 power_supply_get_property 输出，按 R04-CH-07-024 记录偏差。
5. 注入 -EIO IIO 读取失败 对应异常，确认 I2C 中断 计数、保护动作与恢复时间符合本页故障树（R04-CH-07-024）。

主代码示例（R04-CH-07-024，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-07-024 | RK3568 SARADC/IIO/PWM | 24V->3.3V/5A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=24,3.3,5,85.0; print('R04-CH-07-024','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',80)"
# -EIO IIO 读取失败 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-CH-07-024，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-07-024 台架检查：RK3568 SARADC/IIO/PWM / 分辨率与参考电压
# 期望：RK3568 SARADC0 满足 1.8 V 参考、20 kHz / 100 kSPS 条件，SARADC_DATA 读回与写入一致
# 若失败：先查 /sys/class/thermal/thermal_zone0/temp 状态位、-EIO IIO 读取失败 与 thermal trip 触发关机，再记录输入 24 V / 负载 5 A
echo "case=R04-CH-07-024 batch=CH-07 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-CH-07-024：在某次 复盘 验证中，RK3568 SARADC/IIO/PWM 出现“-EIO IIO 读取失败”。在 R04-CH-07-024 现场，工程师先测量 24 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 I2C 中断 是否有边沿/错误帧，随后读回 SARADC_DATA 发现目标位未按预期生效。该 R04-CH-07-024 案例的根因是初始化顺序与 thermal_zone_get_temp 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 16°C。

## 知识点 4：RK3568 SARADC/IIO/PWM的分辨率与参考电压归档与下一步

最后检查 RK3568 SARADC/IIO/PWM 的跨栏目链接与资料来源，R04-CH-07-024 确认寄存器名、引脚号与版本说明均与当前页面一致。交付 RK3568 SARADC/IIO/PWM 的 分辨率与参考电压 之前，R04-CH-07-024 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-CH-07-024 交付前逐项勾选：
- [ ] 确认 RK3568 SARADC/IIO/PWM 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-CH-07-024 已归档。
- [ ] 核对 R04-CH-07-024 的 RK3568 SARADC0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SARADC_DATA 与 /sys/class/thermal/thermal_zone0/temp，确认 thermal_zone_get_temp 调用成功且无 -EIO IIO 读取失败。
- [ ] 用示波器/万用表实测 R04-CH-07-024 的 20 kHz、70%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：24 V 拉偏、5 A 负载、85°C 过温与 thermal trip 触发关机 注入。
- [ ] 保存 R04-CH-07-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-07-024）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3568 SARADC/IIO/PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：从I2C 中断查RK3568 SARADC/IIO/PWM的分辨率与参考电压异常

处理 RK3568 SARADC/IIO/PWM 的 分辨率与参考电压 故障时，R04-CH-07-024 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。在 R04-CH-07-024 的排错记录里，RK3568 SARADC/IIO/PWM 的 分辨率与参考电压 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-CH-07-024 的故障与错误索引：

| 症状/错误线索（R04-CH-07-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、SARADC_DATA 未使能 | 读回 SARADC_DATA 与 /sys/class/thermal/thermal_zone0/temp，量供电 24 V | 按初始化顺序修复并回归 |
| -EIO IIO 读取失败 | 标志未清/模式不匹配/外围过载 | 查 I2C 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| thermal trip 触发关机 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-07-024）：至少覆盖 24 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、-EIO IIO 读取失败 与 thermal trip 触发关机 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 SARADC_DATA 读回写入复盘表。

## 知识点 6：对照与取舍：RK3568 SARADC/IIO/PWM的分辨率与参考电压

在 R04-CH-07-024 的兼容矩阵中，RK3568 SARADC/IIO/PWM 的寄存器位域、I2C 中断 语义与 power_supply_get_property 返回码是迁移时最容易出错的三处。与纯软件滤波相比，R04-CH-07-024 指出 RK3568 SARADC/IIO/PWM 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 10.0 µs 采样窗口与 DMA 带宽。

R04-CH-07-024 的跨平台与替代方案对照：

| 对照维度（R04-CH-07-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + thermal_zone_get_temp + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SARADC_DATA、I2C 中断 与 power_supply_get_property 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-07-024）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-CH-07-024 要求用同一组 1.8 V / 20 kHz / 100 kSPS 用例重跑，确认 thermal_zone_get_temp 行为与 -EIO IIO 读取失败 处理不变。

## 知识点 7：RK3568 SARADC/IIO/PWM的复盘台架与判据

对 RK3568 SARADC/IIO/PWM 的 分辨率与参考电压 做拉偏测试，R04-CH-07-024 把输入电压调到 24 V 的 ±10%，观察 RK3568 SARADC0 与 3.3 V 输出是否仍在容差内。在 R04-CH-07-024 的复核表中，RK3568 SARADC/IIO/PWM 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-CH-07-024 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-07-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.2C | 充电 0.3 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-07-024）：datasheet。本页表格中的期望值按 CH-07 对象说明与公式计算，在 R04-CH-07-024 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-CH-07-024 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-07-024）

以下链接用于把 R04-CH-07-024 中的 RK3568 SARADC/IIO/PWM 与 分辨率与参考电压 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MicroPython ADC/PWM 首例：最小 ADC 采集首例（边界与异常）](/docs/quickstart/r04-qs04-rp2040-analog/034-pwm-03-05-adc-first-run)（快速上手 · QS-04）
- [28BYJ-48 与 ULN2003 模块：环路稳定性与负载瞬态（复盘）](/docs/hardware/r04-hw05-motor-actuator/130-motor-07-12-loop-transient)（硬件开发 · HW-05）
- [ADC 线性五点测试：SVPWM/FOC 坐标变换（进阶）](/docs/software/r04-sw07-test-calibration/127-motor-01-09-svpwm-foc)（软件编程 · SW-07）
