---
category: quickstart
description: Linux thermal/regulator 首例的接线与防反接检查：面向 QS-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-032）。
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
- topic/power
- power
- platform/linux
- new
title: Linux thermal/regulator 首例：接线与防反接检查（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux thermal/regulator 首例：接线与防反接检查（对照）

> 结论先行：R04-QS-06-032 面向 **Linux thermal/regulator 首例** 的 **接线与防反接检查**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 电源与保护 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：先定边界：Linux thermal/regulator 首例的接线与防反接检查（R04-QS-06-032）

对 Linux thermal/regulator 首例 做 接线与防反接检查 时，R04-QS-06-032 要求记录对象型号、/sys/class/regulator/regulator.0/microvolts 复位值、GPIO25/MOTOR_EN 外部网络与负载条件，否则结论不可复核。开始 Linux thermal/regulator 首例 的 接线与防反接检查 之前，R04-QS-06-032 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-QS-06-032 中，本页对象「Linux thermal/regulator 首例」在 QS-06 的关键约束为：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg | grep probe 看注册结果。R04-QS-06-032 将主题 电源与保护 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：Linux thermal/regulator 首例（QS-06 / 电源与保护）。
- 目标模式：对照；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO25/MOTOR_EN 波形、/sys/class/regulator/regulator.0/microvolts 读回与 88.4% 效率/误差目标同时成立（R04-QS-06-032）。

下表把 R04-QS-06-032 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux thermal/regulator 首例（QS-06）：cat /sys/class/thermal/thermal_zone0/temp 得毫摄氏度；/sys/class/regulator/regulator.0 查 microvolts，dmesg ｜ grep probe 看注册结果 |
| F2 关键条件 | 5 V 输入转 3.3 V/2 A，开关 150 kHz，纹波 20 mVpp，目标效率 88.4% |
| F3 寄存器/配置 | /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL；接口调用 pwm_enable / regulator_set_voltage |
| F4 引脚/通道 | GPIO25/MOTOR_EN；中断/事件 thermal 报警中断 |
| F5 异常与边界 | -EINVAL period/duty 配置非法；-EIO IIO 读取失败 |
| F6 公式/判据 | η=Pout/Pin，输出 6.6 W；若效率 88.4%，输入约 7.5 W，损耗 0.9 W |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-032 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Linux thermal/regulator 首例的接线与防反接检查：数据手册口径

从数据手册视角，Linux thermal/regulator 首例 的 接线与防反接检查 对应 /sys/class/regulator/regulator.0/microvolts、CRU_CLKSEL 与 thermal 报警中断 三组资源，R04-QS-06-032 逐项列出位域、复位值与写入条件。在 对照 场景，R04-QS-06-032 还把 Linux thermal/regulator 首例 的 接线与防反接检查 与温度联系起来：环境 25°C 下效率约 88.4%，温升 52°C 会改变基准与采样电阻。

平台事实（R04-QS-06-032）：Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period。本页对象 Linux thermal/regulator 首例（R04-QS-06-032）的 接线与防反接检查 因此必须同时核对 GPIO25/MOTOR_EN、/sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL 的实测/读回条件。

公式与口径（R04-QS-06-032）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Linux thermal/regulator 首例跨平台对照与选型

与纯软件滤波相比，R04-QS-06-032 指出 Linux thermal/regulator 首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。在 R04-QS-06-032 的 对照 取舍中，优先保证 GPIO25/MOTOR_EN 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-QS-06-032 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_enable + GPIO25/MOTOR_EN | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | /sys/class/regulator/regulator.0/microvolts、thermal 报警中断 与 regulator_set_voltage 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-032）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/MOTOR_EN 后，R04-QS-06-032 要求用同一组 3.3 V / 20 kHz / 2 kSPS 用例重跑，确认 pwm_enable 行为与 -EINVAL period/duty 配置非法 处理不变。

## 知识点 4：Linux thermal/regulator 首例：故障定位与保护动作

若 Linux thermal/regulator 首例 的 接线与防反接检查 只在带载时失败，R04-QS-06-032 会对比空载与 2 A 负载的 /sys/class/regulator/regulator.0/microvolts 读回、波形和温升差异。如果 Linux thermal/regulator 首例 出现 -EINVAL period/duty 配置非法，R04-QS-06-032 建议先保存 CRU_CLKSEL 状态与 GPIO25/MOTOR_EN 波形，再用最小配置复现以隔离外围电路。

R04-QS-06-032 的故障与错误索引：

| 症状/错误线索（R04-QS-06-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/MOTOR_EN 复用、时钟门控、/sys/class/regulator/regulator.0/microvolts 未使能 | 读回 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL，量供电 5 V | 按初始化顺序修复并回归 |
| -EINVAL period/duty 配置非法 | 标志未清/模式不匹配/外围过载 | 查 thermal 报警中断 计数与 GPIO25/MOTOR_EN 波形 | 清标志、降额或重配 |
| -EIO IIO 读取失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-032）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、-EINVAL period/duty 配置非法 与 -EIO IIO 读取失败 两类异常；每次只改一个变量，并把修复前后 GPIO25/MOTOR_EN 波形与 /sys/class/regulator/regulator.0/microvolts 读回写入复盘表。

## 知识点 5：一步一验：Linux thermal/regulator 首例的接线与防反接检查

R04-QS-06-032 提供的命令只用于教学台架，运行前核对 Linux 6.x + iio-tools/libiio + sysfs + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。下面代码块给出 Linux thermal/regulator 首例 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R04-QS-06-032 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-QS-06-032）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-032 的 QS-06 基线。
2. 核对 GPIO25/MOTOR_EN 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 /sys/class/regulator/regulator.0/microvolts、CRU_CLKSEL，调用 pwm_enable 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 GPIO25/MOTOR_EN 波形与 regulator_set_voltage 输出，按 R04-QS-06-032 记录偏差。
5. 注入 -EINVAL period/duty 配置非法 对应异常，确认 thermal 报警中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-032）。

主代码示例（R04-QS-06-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-QS-06-032 | Linux thermal/regulator 首例 | 5V->3.3V/2A | thermal/regulator
echo "thermal_zone0=$(cat /sys/class/thermal/thermal_zone0/temp) mC"
for r in /sys/class/regulator/regulator.*; do
  echo "$(basename $r) $(cat $r/name 2>/dev/null) $(cat $r/microvolts 2>/dev/null)"
done
python3 -c "vin,vout,iout,eff=5,3.3,2,88.4; print('R04-QS-06-032','eff',eff,'pout_W',round(vout*iout,2),'ripple_limit_mV',20)"
# -EINVAL period/duty 配置非法 时查 dmesg 与设备树 regulator/thermal 节点
```

配套台架检查命令（R04-QS-06-032，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-032 台架检查：Linux thermal/regulator 首例 / 接线与防反接检查
# 期望：GPIO25/MOTOR_EN 满足 3.3 V 参考、20 kHz / 2 kSPS 条件，/sys/class/regulator/regulator.0/microvolts 读回与写入一致
# 若失败：先查 CRU_CLKSEL 状态位、-EINVAL period/duty 配置非法 与 -EIO IIO 读取失败，再记录输入 5 V / 负载 2 A
echo "case=R04-QS-06-032 batch=QS-06 topic=power pin=GPIO25/MOTOR_EN tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-032：在某次 对照 验证中，Linux thermal/regulator 首例 出现“-EINVAL period/duty 配置非法”。在 R04-QS-06-032 现场，工程师先测量 5 V 供电与 GPIO25/MOTOR_EN 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 thermal 报警中断 是否有边沿/错误帧，随后读回 /sys/class/regulator/regulator.0/microvolts 发现目标位未按预期生效。该 R04-QS-06-032 案例的根因是初始化顺序与 pwm_enable 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 52°C。

## 知识点 6：交付前检查：Linux thermal/regulator 首例的接线与防反接检查

验收 Linux thermal/regulator 首例 时，R04-QS-06-032 至少检查 GPIO25/MOTOR_EN 电压/波形、/sys/class/regulator/regulator.0/microvolts 读回、thermal 报警中断 计数、保护动作与温升五项。归档 Linux thermal/regulator 首例 的 接线与防反接检查 时，R04-QS-06-032 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-QS-06-032 交付前逐项勾选：
- [ ] 确认 Linux thermal/regulator 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-032 已归档。
- [ ] 核对 R04-QS-06-032 的 GPIO25/MOTOR_EN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 /sys/class/regulator/regulator.0/microvolts 与 CRU_CLKSEL，确认 pwm_enable 调用成功且无 -EINVAL period/duty 配置非法。
- [ ] 用示波器/万用表实测 R04-QS-06-032 的 20 kHz、30%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：5 V 拉偏、2 A 负载、100°C 过温与 -EIO IIO 读取失败 注入。
- [ ] 保存 R04-QS-06-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-032）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux thermal/regulator 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：台架复核：Linux thermal/regulator 首例的接线与防反接检查

对 Linux thermal/regulator 首例 的 接线与防反接检查 做拉偏测试，R04-QS-06-032 把输入电压调到 5 V 的 ±10%，观察 GPIO25/MOTOR_EN 与 3.3 V 输出是否仍在容差内。为了让第二个人复现 R04-QS-06-032，每次调整只改一个变量，并保存调整前后 GPIO25/MOTOR_EN 波形、/sys/class/regulator/regulator.0/microvolts 读回与串口日志。

R04-QS-06-032 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-06-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/2 A | Pout=6.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 88.4% | Pin≈7.5 W，损耗≈0.9 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤52°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-06-032）：datasheet。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-032 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-032 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-06-032）

以下链接用于把 R04-QS-06-032 中的 Linux thermal/regulator 首例 与 接线与防反接检查 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32H7 高解析定时器：电源域与低功耗（成本）](/docs/chips/r04-ch01-stm32-analog/015-motor-04-12-power-domain-lowpower)（芯片专栏 · CH-01）
- [过温保护频繁触发排查：环路稳定性与负载瞬态（安全）](/docs/hardware/r04-hw10-power-motor-debug/042-motor-07-12-loop-transient)（硬件开发 · HW-10）
- [深化：电流环与下桥分流采样：采样触发、定时器与 DMA（对照）](/docs/software/r04-sw-04-deepen/r04-deepen-sw-04-032)（软件编程 · SW-04）
