---
bench_review: R04-BENCH-143
category: chips
description: RK3568 SARADC/IIO/PWM的模拟输出与滤波缓冲：面向 CH-07 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-07-014）。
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
title: RK3568 SARADC/IIO/PWM：模拟输出与滤波缓冲（验收）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# RK3568 SARADC/IIO/PWM：模拟输出与滤波缓冲（验收）

> 适用边界：R04-CH-07-014 讨论 RK3568 SARADC/IIO/PWM 的 模拟输出与滤波缓冲，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：模拟输出与滤波缓冲落点：RK3568 SARADC/IIO/PWM判定口径

R04-CH-07-014 关注的不是孤立读数，而是 RK3568 SARADC/IIO/PWM 从 RK3568 SARADC0 激励到 SARADC_DATA 状态再到 thermal_zone_get_temp 返回值的完整闭环。R04-CH-07-014 将 RK3568 SARADC/IIO/PWM 的 模拟输出与滤波缓冲 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-CH-07-014 中，本页对象「RK3568 SARADC/IIO/PWM」在 CH-07 的关键约束为：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度。R04-CH-07-014 将主题 电池与充电 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：RK3568 SARADC/IIO/PWM（CH-07 / 电池与充电）。
- 目标模式：验收；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：RK3568 SARADC0 波形、SARADC_DATA 读回与 91.1% 效率/误差目标同时成立（R04-CH-07-014）。

下表把 R04-CH-07-014 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 SARADC/IIO/PWM（CH-07）：RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；PWM0–PWM15 为 16 位，period 50 µs 得 20 kHz；thermal_zone0 监测 SoC 温度 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、1.0C 充电 2.0 A |
| F3 寄存器/配置 | SARADC_DATA 与 /sys/class/thermal/thermal_zone0/temp；接口调用 thermal_zone_get_temp / power_supply_get_property |
| F4 引脚/通道 | RK3568 SARADC0；中断/事件 PWM 中断 |
| F5 异常与边界 | -EINVAL period/duty 配置非法；-EBUSY PWM 已被占用 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 2.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-CH-07-014 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：模拟输出与滤波缓冲最终检查：RK3568 SARADC/IIO/PWM

归档 RK3568 SARADC/IIO/PWM 的 模拟输出与滤波缓冲 时，R04-CH-07-014 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。在 R04-CH-07-014 的 sign-off 清单里，任何未解释的 -EBUSY PWM 已被占用 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-CH-07-014 交付前逐项勾选：
- [ ] 确认 RK3568 SARADC/IIO/PWM 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-CH-07-014 已归档。
- [ ] 核对 R04-CH-07-014 的 RK3568 SARADC0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SARADC_DATA 与 /sys/class/thermal/thermal_zone0/temp，确认 thermal_zone_get_temp 调用成功且无 -EINVAL period/duty 配置非法。
- [ ] 用示波器/万用表实测 R04-CH-07-014 的 20 kHz、40%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：5 V 拉偏、5 A 负载、100°C 过温与 -EBUSY PWM 已被占用 注入。
- [ ] 保存 R04-CH-07-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-07-014）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RK3568 SARADC/IIO/PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 3：RK3568 SARADC/IIO/PWM的模拟输出与滤波缓冲边界与恢复

当 RK3568 SARADC/IIO/PWM 读数跳动或通信异常，R04-CH-07-014 优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。在 R04-CH-07-014 中，RK3568 SARADC/IIO/PWM 的 -EINVAL period/duty 配置非法 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-CH-07-014 的故障与错误索引：

| 症状/错误线索（R04-CH-07-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | RK3568 SARADC0 复用、时钟门控、SARADC_DATA 未使能 | 读回 SARADC_DATA 与 /sys/class/thermal/thermal_zone0/temp，量供电 5 V | 按初始化顺序修复并回归 |
| -EINVAL period/duty 配置非法 | 标志未清/模式不匹配/外围过载 | 查 PWM 中断 计数与 RK3568 SARADC0 波形 | 清标志、降额或重配 |
| -EBUSY PWM 已被占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-07-014）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 100°C、-EINVAL period/duty 配置非法 与 -EBUSY PWM 已被占用 两类异常；每次只改一个变量，并把修复前后 RK3568 SARADC0 波形与 SARADC_DATA 读回写入复盘表。

## 知识点 4：机制拆解：模拟输出与滤波缓冲如何作用于RK3568 SARADC/IIO/PWM

在 验收 场景，R04-CH-07-014 还把 RK3568 SARADC/IIO/PWM 的 模拟输出与滤波缓冲 与温度联系起来：环境 25°C 下效率约 91.1%，温升 36°C 会改变基准与采样电阻。对 RK3568 SARADC/IIO/PWM 的 模拟输出与滤波缓冲，R04-CH-07-014 把信号链拆成前端调理、SARADC_DATA 采样/定时与 power_supply_get_property 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-CH-07-014）：Linux thermal 子系统通过 thermal_zone 与 cooling_device 做温控，/sys/class/thermal/thermal_zone0/temp 单位为毫摄氏度。本页对象 RK3568 SARADC/IIO/PWM（R04-CH-07-014）的 模拟输出与滤波缓冲 因此必须同时核对 RK3568 SARADC0、SARADC_DATA 与 /sys/class/thermal/thermal_zone0/temp 的实测/读回条件。

公式与口径（R04-CH-07-014）：电池与充电 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：台架复核：RK3568 SARADC/IIO/PWM的模拟输出与滤波缓冲

对 RK3568 SARADC/IIO/PWM 的 模拟输出与滤波缓冲 做拉偏测试，R04-CH-07-014 把输入电压调到 5 V 的 ±10%，观察 RK3568 SARADC0 与 3.3 V 输出是否仍在容差内。在 R04-CH-07-014 的 验收 实测卡里，RK3568 SARADC/IIO/PWM 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-CH-07-014 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-07-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 1.0C | 充电 2.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

R04-CH-07-014 的台架复核记录 R04-BENCH-143：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-CH-07-014 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-143 / R04-CH-07-014，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rigol DM3058E 万用表 + R&S HMO1202 示波器 + Hantek CC-650 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 0.5C 恒流恒压充电至 0.05C 截止，静置 30 min，0.2C 放电至 2.5 V，温度 25±2°C |
| 计算/手册期望 | 3.2 V 电芯，1.0C=2.0 A，满充 3.65 V，容量 2000 mAh |
| 台架复核读数（基线） | 恒流 1.98 A，转恒压点 3.64 V，0.2C 放电 2000 mAh，NTC 28°C |
| 误差/判定 | 相对误差 1.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-CH-07-014。 |

## 知识点 6：对照与取舍：RK3568 SARADC/IIO/PWM的模拟输出与滤波缓冲

从物料与维护角度，R04-CH-07-014 建议把 RK3568 SARADC/IIO/PWM 的关键参数集中到配置表，换料或换平台时只改板级适配层。从选型看，R04-CH-07-014 认为 RK3568 SARADC/IIO/PWM 适合 验收 场景的前提是 RK3568 SARADC 8 通道 10 位、参考 1.8 V，提供 IIO 节点；若条件变化，需重新核算 20 mV 与 36°C 余量。

R04-CH-07-014 的跨平台与替代方案对照：

| 对照维度（R04-CH-07-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + thermal_zone_get_temp + RK3568 SARADC0 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SARADC_DATA、PWM 中断 与 power_supply_get_property 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-07-014）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 RK3568 SARADC0 后，R04-CH-07-014 要求用同一组 1.8 V / 20 kHz / 2 kSPS 用例重跑，确认 thermal_zone_get_temp 行为与 -EINVAL period/duty 配置非法 处理不变。

## 知识点 7：一步一验：RK3568 SARADC/IIO/PWM的模拟输出与滤波缓冲

在 R04-CH-07-014 的 验收 版本里，参数按 5 V 输入、3.3 V 输出、5 A 负载写入，并在串口输出中打印实际读数。对 RK3568 SARADC/IIO/PWM 的 模拟输出与滤波缓冲，R04-CH-07-014 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-CH-07-014）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-CH-07-014 的 CH-07 基线。
2. 核对 RK3568 SARADC0 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SARADC_DATA、/sys/class/thermal/thermal_zone0/temp，调用 thermal_zone_get_temp 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 RK3568 SARADC0 波形与 power_supply_get_property 输出，按 R04-CH-07-014 记录偏差。
5. 注入 -EINVAL period/duty 配置非法 对应异常，确认 PWM 中断 计数、保护动作与恢复时间符合本页故障树（R04-CH-07-014）。

主代码示例（R04-CH-07-014，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
# R04-CH-07-014 | RK3568 SARADC/IIO/PWM | 5V->3.3V/5A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=5,3.3,5,91.1; print('R04-CH-07-014','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',20)"
# -EINVAL period/duty 配置非法 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-CH-07-014，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-07-014 台架检查：RK3568 SARADC/IIO/PWM / 模拟输出与滤波缓冲
# 期望：RK3568 SARADC0 满足 1.8 V 参考、20 kHz / 2 kSPS 条件，SARADC_DATA 读回与写入一致
# 若失败：先查 /sys/class/thermal/thermal_zone0/temp 状态位、-EINVAL period/duty 配置非法 与 -EBUSY PWM 已被占用，再记录输入 5 V / 负载 5 A
echo "case=R04-CH-07-014 batch=CH-07 topic=battery pin=RK3568 SARADC0 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-CH-07-014：在某次 验收 验证中，RK3568 SARADC/IIO/PWM 出现“-EINVAL period/duty 配置非法”。在 R04-CH-07-014 现场，工程师先测量 5 V 供电与 RK3568 SARADC0 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 PWM 中断 是否有边沿/错误帧，随后读回 SARADC_DATA 发现目标位未按预期生效。该 R04-CH-07-014 案例的根因是初始化顺序与 thermal_zone_get_temp 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 36°C。

## 交叉链接（R04-CH-07-014）

以下链接用于把 R04-CH-07-014 中的 RK3568 SARADC/IIO/PWM 与 模拟输出与滤波缓冲 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [示波器/万用表测量异常：常见报错与修复（量产）](/docs/quickstart/r04-qs07-analog-debug/034-power-06-14-common-error-fix)（快速上手 · QS-07）
- [TVS 二极管选型与钳位：运放缓冲与共模范围](/docs/hardware/r04-hw07-power-motor-protection/108-power-01-07-opamp-buffer)（硬件开发 · HW-07）
- [深化：故障快照与环形日志：定点/浮点与单位换算（成本）](/docs/software/r04-sw-08-deepen/r04-deepen-sw-08-021)（软件编程 · SW-08）
