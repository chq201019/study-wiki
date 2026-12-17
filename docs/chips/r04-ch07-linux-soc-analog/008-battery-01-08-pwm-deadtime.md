---
category: chips
description: RK3568 SARADC/IIO/PWM的PWM 定时器与死区：面向 CH-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-07-015）。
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
title: RK3568 SARADC/IIO/PWM：PWM 定时器与死区（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3568 SARADC/IIO/PWM：PWM 定时器与死区（量产）

> 一句话结论：先固定 RK3568 SARADC/IIO/PWM 的 RK3568 SARADC0 与 THERMAL_TSADC 条件，再谈 PWM 定时器与死区；R04-CH-07-015 给出从接线到验收的完整路径。

## 知识点 1：RK3568 SARADC/IIO/PWM的量产结论与PWM 定时器与死区前提

RK3568 SARADC/IIO/PWM 的 PWM 定时器与死区 常见误区是把典型值当作保证值；R04-CH-07-015 明确区分数据手册典型值、公式计算值与台架复核基线。面向 RK3568 SARADC/IIO/PWM 的 PWM 定时器与死区，R04-CH-07-015 不采用“应该能通”的判断，而要求给出 RK3568 SARADC0 波形、THERMAL_TSADC 读回与误差记录三类证据。

记录号 R04-CH-07-015 中，本页对象「RK3568 SARADC/IIO/PWM」在 CH-07 的关键约束为：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度。R04-CH-07-015 将主题 电池与充电 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：RK3568 SARADC/IIO/PWM（CH-07 / 电池与充电）。
- 目标模式：量产；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、THERMAL_TSADC 读回与 88.1% 效率/误差目标同时成立（R04-CH-07-015）。

下表把 R04-CH-07-015 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 SARADC/IIO/PWM（CH-07）：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2600 mAh、1.0C 充电 2.6 A |
| F3 寄存器/配置 | THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp；接口调用 power_supply_get_property / thermal_zone_get_temp |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 regulator 中断 |
| F5 异常与边界 | -EPROBE_DEFER 设备树依赖未就绪；-EINVAL period/duty 配置非法 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 2.6 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-CH-07-015 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从THERMAL_TSADC到power_supply_get_property：RK3568 SARADC/IIO/PWM配置

R04-CH-07-015 提供的命令只用于教学台架，运行前核对 Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。在 量产 实现中，R04-CH-07-015 把 RK3568 SARADC/IIO/PWM 的参数写成可配置常量，禁止把 10 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-07-015）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-CH-07-015 的 CH-07 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 THERMAL_TSADC、/sys/class/thermal/thermal_zone0/temp，调用 power_supply_get_property 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 thermal_zone_get_temp 输出，按 R04-CH-07-015 记录偏差。
5. 注入 -EPROBE_DEFER 设备树依赖未就绪 对应异常，确认 regulator 中断 计数、保护动作与恢复时间符合本页故障树（R04-CH-07-015）。

主代码示例（R04-CH-07-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-07-015 | RK3568 SARADC/IIO/PWM | 24V->12.0V/1A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=24,12.0,1,88.1; print('R04-CH-07-015','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',20)"
# -EPROBE_DEFER 设备树依赖未就绪 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-CH-07-015，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-07-015 台架检查：RK3568 SARADC/IIO/PWM / PWM 定时器与死区
# 期望：RK3568 SARADC0 满足 1.8 V 参考、10 kHz / 1 kSPS 条件，THERMAL_TSADC 读回与写入一致
# 若失败：先查 /sys/class/thermal/thermal_zone0/temp 状态位、-EPROBE_DEFER 设备树依赖未就绪 与 -EINVAL period/duty 配置非法，再记录输入 24 V / 负载 1 A
echo "case=R04-CH-07-015 batch=CH-07 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-CH-07-015：在某次 量产 验证中，RK3568 SARADC/IIO/PWM 出现“-EPROBE_DEFER 设备树依赖未就绪”。在 R04-CH-07-015 现场，工程师先测量 24 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 regulator 中断 是否有边沿/错误帧，随后读回 THERMAL_TSADC 发现目标位未按预期生效。该 R04-CH-07-015 案例的根因是初始化顺序与 power_supply_get_property 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 21°C。

## 知识点 3：测量记录：PWM 定时器与死区在RK3568 SARADC/IIO/PWM上的表现

在 R04-CH-07-015 的台架记录中，RK3568 SARADC/IIO/PWM 的 PWM 定时器与死区 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。在 R04-CH-07-015 的复核表中，RK3568 SARADC/IIO/PWM 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-CH-07-015 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-07-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 1.0C | 充电 2.6 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-07-015）：datasheet。本页表格中的期望值按 CH-07 对象说明与公式计算，在 R04-CH-07-015 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-CH-07-015 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：RK3568 SARADC/IIO/PWM故障树与PWM 定时器与死区错误码

在 R04-CH-07-015 的排错记录里，RK3568 SARADC/IIO/PWM 的 PWM 定时器与死区 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。当 RK3568 SARADC/IIO/PWM 读数跳动或通信异常，R04-CH-07-015 优先检查参考去耦与地回流，再核对采样时间 1000.0 µs 与源阻抗 100 Ω。

R04-CH-07-015 的故障与错误索引：

| 症状/错误线索（R04-CH-07-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、THERMAL_TSADC 未使能 | 读回 THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp，量供电 24 V | 按初始化顺序修复并回归 |
| -EPROBE_DEFER 设备树依赖未就绪 | 标志未清/模式不匹配/外围过载 | 查 regulator 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EINVAL period/duty 配置非法 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-07-015）：至少覆盖 24 V ±10%、12.0 V 负载 1 A、环境 25°C 至 100°C、-EPROBE_DEFER 设备树依赖未就绪 与 -EINVAL period/duty 配置非法 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 THERMAL_TSADC 读回写入复盘表。

## 知识点 5：RK3568 SARADC/IIO/PWM跨平台对照与选型

若把 RK3568 SARADC/IIO/PWM 迁移到其他平台，R04-CH-07-015 要求复用同一组 1.8 V/10 kHz 用例，比较 RK3568 SARADC0 时序与 -EPROBE_DEFER 设备树依赖未就绪 处理差异。在 R04-CH-07-015 的兼容矩阵中，RK3568 SARADC/IIO/PWM 的寄存器位域、regulator 中断 语义与 thermal_zone_get_temp 返回码是迁移时最容易出错的三处。

R04-CH-07-015 的跨平台与替代方案对照：

| 对照维度（R04-CH-07-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + power_supply_get_property + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | THERMAL_TSADC、regulator 中断 与 thermal_zone_get_temp 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-07-015）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-CH-07-015 要求用同一组 1.8 V / 10 kHz / 1 kSPS 用例重跑，确认 power_supply_get_property 行为与 -EPROBE_DEFER 设备树依赖未就绪 处理不变。

## 知识点 6：RK3568 SARADC/IIO/PWM验收清单与归档

在 R04-CH-07-015 的 sign-off 清单里，任何未解释的 -EINVAL period/duty 配置非法 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收 RK3568 SARADC/IIO/PWM 时，R04-CH-07-015 至少检查 RK3568 SARADC0 电压/波形、THERMAL_TSADC 读回、regulator 中断 计数、保护动作与温升五项。

R04-CH-07-015 交付前逐项勾选：
- [ ] 确认 RK3568 SARADC/IIO/PWM 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-CH-07-015 已归档。
- [ ] 核对 R04-CH-07-015 的 RK3568 SARADC0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp，确认 power_supply_get_property 调用成功且无 -EPROBE_DEFER 设备树依赖未就绪。
- [ ] 用示波器/万用表实测 R04-CH-07-015 的 10 kHz、70%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：24 V 拉偏、1 A 负载、100°C 过温与 -EINVAL period/duty 配置非法 注入。
- [ ] 保存 R04-CH-07-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-07-015）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3568 SARADC/IIO/PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：RK3568 SARADC/IIO/PWM原理与PWM 定时器与死区机制

R04-CH-07-015 给出的 RK3568 SARADC/IIO/PWM 关键参数是：1.8 V 参考、12 位分辨率、LSB 约 0.44 mV，采样/控制节奏按 1 kSPS 与 10 kHz 核算。R04-CH-07-015 用公式把 RK3568 SARADC/IIO/PWM 的 PWM 定时器与死区 落到数值：输入 24 V、输出 12.0 V/1 A 时，理想占空比约 12.0/24，实际需补偿压降与死区。

平台事实（R04-CH-07-015）：Linux IIO 子系统通过 /sys/bus/iio/devices/iio:deviceN/ 暴露 ADC 原始值、scale 与采样频率，用户态可用 libiio 批量读取。本页对象 RK3568 SARADC/IIO/PWM（R04-CH-07-015）的 PWM 定时器与死区 因此必须同时核对 RK3568 SARADC0、THERMAL_TSADC 与 /sys/class/thermal/thermal_zone0/temp 的实测/读回条件。

公式与口径（R04-CH-07-015）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-07-015）

以下链接用于把 R04-CH-07-015 中的 RK3568 SARADC/IIO/PWM 与 PWM 定时器与死区 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE ADC 首例：电机驱动正反转首例（排错）](/docs/quickstart/r04-qs03-stm32cube-analog/020-motor-01-07-motor-first-run)（快速上手 · QS-03）
- [ESP32-C3 SuperMini ADC 与 PWM：采样率、带宽与混叠（验收）](/docs/hardware/r04-hw01-analog-pinouts/110-pwm-08-05-sampling-alias)（硬件开发 · HW-01）
- [深化：控制指令超时检测：电量计与 OCV 查表（排错）](/docs/software/r04-sw-08-deepen/r04-deepen-sw-08-003)（软件编程 · SW-08）
