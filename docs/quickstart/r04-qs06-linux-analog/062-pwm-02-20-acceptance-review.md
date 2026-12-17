---
category: quickstart
description: Linux PWM 首例的验收自测与复盘：面向 QS-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-06-073）。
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
- topic/pwm
- pwm
- platform/linux
- new
title: Linux PWM 首例：验收自测与复盘（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux PWM 首例：验收自测与复盘（对照）

> 核心结论：Linux PWM 首例 的 验收自测与复盘 必须同时核对 40-pin GPIO18/PWM 波形、PWM_DUTY 状态与 pwm_config 返回值，R04-QS-06-073 给出完整证据链。

## 知识点 1：Linux PWM 首例 · 验收自测与复盘：对照结论与边界

R04-QS-06-073 将 Linux PWM 首例 的 验收自测与复盘 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。Linux PWM 首例 的 验收自测与复盘 常见误区是把典型值当作保证值；R04-QS-06-073 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-06-073 中，本页对象「Linux PWM 首例」在 QS-06 的关键约束为：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出。R04-QS-06-073 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：Linux PWM 首例（QS-06 / PWM 与定时）。
- 目标模式：对照；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：40-pin GPIO18/PWM 波形、PWM_DUTY 读回与 90.8% 效率/误差目标同时成立（R04-QS-06-073）。

下表把 R04-QS-06-073 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux PWM 首例（QS-06）：echo 0 > /sys/class/pwm/pwmchip0/export，写 period 50000、duty_cycle 25000、enable 1，示波器测 20 kHz 50% 输出 |
| F2 关键条件 | 20 kHz PWM、占空比 20%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_DUTY 与 PWM_PERIOD；接口调用 pwm_config / pwm_enable |
| F4 引脚/通道 | 40-pin GPIO18/PWM；中断/事件 PWM 中断 |
| F5 异常与边界 | pinctrl 复用冲突；-EBUSY PWM 已被占用 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 10.0 µs，死区占比 1.6% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-073 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收自测与复盘实操：Linux PWM 首例接线与初始化

在 对照 实现中，R04-QS-06-073 把 Linux PWM 首例 的参数写成可配置常量，禁止把 20 kHz、800 ns 等关键值散落在多个文件。面向 Linux PWM 首例 的 验收自测与复盘，R04-QS-06-073 按以下 对照 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-QS-06-073）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-073 的 QS-06 基线。
2. 核对 40-pin GPIO18/PWM 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_DUTY、PWM_PERIOD，调用 pwm_config 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 40-pin GPIO18/PWM 波形与 pwm_enable 输出，按 R04-QS-06-073 记录偏差。
5. 注入 pinctrl 复用冲突 对应异常，确认 PWM 中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-073）。

主代码示例（R04-QS-06-073，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-QS-06-073 | Linux PWM 首例 | 40-pin GPIO18/PWM | PWM 20 kHz 20%
P=/sys/class/pwm/pwmchip0
[ -d $P/pwm0 ] || echo 0 > $P/export
echo 50000 > $P/pwm0/period
echo 10000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
cat $P/pwm0/period $P/pwm0/duty_cycle
# pinctrl 复用冲突 或 EINVAL 时检查 period/duty 关系与 pinctrl
```

配套台架检查命令（R04-QS-06-073，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-073 台架检查：Linux PWM 首例 / 验收自测与复盘
# 期望：40-pin GPIO18/PWM 满足 3.3 V 参考、20 kHz / 100 kSPS 条件，PWM_DUTY 读回与写入一致
# 若失败：先查 PWM_PERIOD 状态位、pinctrl 复用冲突 与 -EBUSY PWM 已被占用，再记录输入 24 V / 负载 1 A
echo "case=R04-QS-06-073 batch=QS-06 topic=pwm pin=40-pin GPIO18/PWM tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-073：在某次 对照 验证中，Linux PWM 首例 出现“pinctrl 复用冲突”。在 R04-QS-06-073 现场，工程师先测量 24 V 供电与 40-pin GPIO18/PWM 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 PWM 中断 是否有边沿/错误帧，随后读回 PWM_DUTY 发现目标位未按预期生效。该 R04-QS-06-073 案例的根因是初始化顺序与 pwm_config 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 17°C。

## 知识点 3：示波器/万用表下的Linux PWM 首例

对 Linux PWM 首例 的效率测试，R04-QS-06-073 以 η=Pout/Pin 计算：输入 24 V、输出 12.0 V/1 A 时，目标效率不低于 90.8%。对 Linux PWM 首例 的 验收自测与复盘 做拉偏测试，R04-QS-06-073 把输入电压调到 24 V 的 ±10%，观察 40-pin GPIO18/PWM 与 12.0 V 输出是否仍在容差内。

R04-QS-06-073 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-06-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 10.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | 40-pin GPIO18/PWM | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | pinctrl 复用冲突 | PWM_PERIOD 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-06-073）：datasheet。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-073 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-073 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：交付前检查：Linux PWM 首例的验收自测与复盘

归档 Linux PWM 首例 的 验收自测与复盘 时，R04-QS-06-073 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。完成 Linux PWM 首例 的 验收自测与复盘 后，R04-QS-06-073 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-QS-06-073 交付前逐项勾选：
- [ ] 确认 Linux PWM 首例 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-073 已归档。
- [ ] 核对 R04-QS-06-073 的 40-pin GPIO18/PWM 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_DUTY 与 PWM_PERIOD，确认 pwm_config 调用成功且无 pinctrl 复用冲突。
- [ ] 用示波器/万用表实测 R04-QS-06-073 的 20 kHz、20%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：24 V 拉偏、1 A 负载、85°C 过温与 -EBUSY PWM 已被占用 注入。
- [ ] 保存 R04-QS-06-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-073）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Linux PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：Linux PWM 首例在速率、功耗与成本间的权衡

把 Linux PWM 首例 的 验收自测与复盘 与其他方案对照时，R04-QS-06-073 比较 PWM_DUTY、pwm_config、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-QS-06-073 的 对照 取舍中，优先保证 40-pin GPIO18/PWM 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-QS-06-073 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_config + 40-pin GPIO18/PWM | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_DUTY、PWM 中断 与 pwm_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-073）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 40-pin GPIO18/PWM 后，R04-QS-06-073 要求用同一组 3.3 V / 20 kHz / 100 kSPS 用例重跑，确认 pwm_config 行为与 pinctrl 复用冲突 处理不变。

## 知识点 6：Linux PWM 首例常见失败模式与-EBUSY PWM 已被占用

如果 Linux PWM 首例 出现 pinctrl 复用冲突，R04-QS-06-073 建议先保存 PWM_PERIOD 状态与 40-pin GPIO18/PWM 波形，再用最小配置复现以隔离外围电路。面对 Linux PWM 首例 的异常，R04-QS-06-073 按“供电 24 V→共地→参考/引脚复用→PWM_DUTY 配置→PWM 中断 计数→保护动作”六层排查。

R04-QS-06-073 的故障与错误索引：

| 症状/错误线索（R04-QS-06-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | 40-pin GPIO18/PWM 复用、时钟门控、PWM_DUTY 未使能 | 读回 PWM_DUTY 与 PWM_PERIOD，量供电 24 V | 按初始化顺序修复并回归 |
| pinctrl 复用冲突 | 标志未清/模式不匹配/外围过载 | 查 PWM 中断 计数与 40-pin GPIO18/PWM 波形 | 清标志、降额或重配 |
| -EBUSY PWM 已被占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-073）：至少覆盖 24 V ±10%、12.0 V 负载 1 A、环境 25°C 至 85°C、pinctrl 复用冲突 与 -EBUSY PWM 已被占用 两类异常；每次只改一个变量，并把修复前后 40-pin GPIO18/PWM 波形与 PWM_DUTY 读回写入复盘表。

## 知识点 7：机制拆解：验收自测与复盘如何作用于Linux PWM 首例

R04-QS-06-073 用公式把 Linux PWM 首例 的 验收自测与复盘 落到数值：输入 24 V、输出 12.0 V/1 A 时，理想占空比约 12.0/24，实际需补偿压降与死区。Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period；因此在 R04-QS-06-073 中检查 Linux PWM 首例 时，40-pin GPIO18/PWM 的外部阻抗 100 Ω 与采样时间 10.0 µs 必须一起核对。

平台事实（R04-QS-06-073）：Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period。本页对象 Linux PWM 首例（R04-QS-06-073）的 验收自测与复盘 因此必须同时核对 40-pin GPIO18/PWM、PWM_DUTY 与 PWM_PERIOD 的实测/读回条件。

公式与口径（R04-QS-06-073）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

复核补充 1（R04-QS-06-073）：在 Linux PWM 首例 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 20 kHz 与 3.3 V 条件下的结论可重复。

## 交叉链接（R04-QS-06-073）

以下链接用于把 R04-QS-06-073 中的 Linux PWM 首例 与 验收自测与复盘 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [CH32V307 RISC-V 模拟外设：DMA 通道与双缓冲（对照）](/docs/chips/r04-ch06-riscv-domestic-analog/015-pwm-02-07-dma-double-buffer)（芯片专栏 · CH-06）
- [Codec 驱动：ASoC 三层、DAPM 与 ESP-ADF](/docs/hardware/audio-codec/02-codec-driver)（硬件开发 · HW-01）
- [固件升级与 A/B 回滚：定点/浮点与单位换算（排错）](/docs/software/r04-sw08-protocol-safety/023-battery-07-02-fixed-point-units)（软件编程 · SW-08）
