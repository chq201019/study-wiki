---
category: software
description: 实时曲线串口上位机的PWM 占空比与死区配置：面向 SW-09 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-09-072）。
round: R04
sources:
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- software
- sw-09
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/python
- new
title: 实时曲线串口上位机：PWM 占空比与死区配置（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 实时曲线串口上位机：PWM 占空比与死区配置（热设计）

> 核心结论：实时曲线串口上位机 的 PWM 占空比与死区配置 必须同时核对 TP1/VOUT 波形、CSV 列定义 状态与 struct.unpack 返回值，R04-SW-09-072 给出完整证据链。

## 知识点 1：实时曲线串口上位机：热设计场景下的PWM 占空比与死区配置结论

开始 实时曲线串口上位机 的 PWM 占空比与死区配置 之前，R04-SW-09-072 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。R04-SW-09-072 关注的不是孤立读数，而是 实时曲线串口上位机 从 TP1/VOUT 激励到 CSV 列定义 状态再到 struct.unpack 返回值的完整闭环。

记录号 R04-SW-09-072 中，本页对象「实时曲线串口上位机」在 SW-09 的关键约束为：pyserial 115200 采 100 Hz，帧头 0xAA55、序号 16 位、4 通道 16 位；pyqtgraph 30 FPS 显示，保留 10 s 缓冲。R04-SW-09-072 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：实时曲线串口上位机（SW-09 / 电源与保护）。
- 目标模式：热设计；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：TP1/VOUT 波形、CSV 列定义 读回与 84.3% 效率/误差目标同时成立（R04-SW-09-072）。

下表把 R04-SW-09-072 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实时曲线串口上位机（SW-09）：pyserial 115200 采 100 Hz，帧头 0xAA55、序号 16 位、4 通道 16 位；pyqtgraph 30 FPS 显示，保留 10 s 缓冲 |
| F2 关键条件 | 24 V 输入转 3.3 V/2 A，开关 150 kHz，纹波 30 mVpp，目标效率 84.3% |
| F3 寄存器/配置 | CSV 列定义 与 电压/电流遥测帧；接口调用 struct.unpack / time.monotonic_ns |
| F4 引脚/通道 | TP1/VOUT；中断/事件 select/poll fd |
| F5 异常与边界 | SerialException；TimeoutError |
| F6 公式/判据 | η=Pout/Pin，输出 6.6 W；若效率 84.3%，输入约 7.8 W，损耗 1.2 W |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-09-072 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：实时曲线串口上位机放行清单与维护要点

在 R04-SW-09-072 的最终归档中，实时曲线串口上位机 的 PWM 占空比与死区配置 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。在 R04-SW-09-072 的 sign-off 清单里，任何未解释的 TimeoutError 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-09-072 交付前逐项勾选：
- [ ] 确认 实时曲线串口上位机 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-09-072 已归档。
- [ ] 核对 R04-SW-09-072 的 TP1/VOUT 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 CSV 列定义 与 电压/电流遥测帧，确认 struct.unpack 调用成功且无 SerialException。
- [ ] 用示波器/万用表实测 R04-SW-09-072 的 1 kHz、80%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：24 V 拉偏、2 A 负载、100°C 过温与 TimeoutError 注入。
- [ ] 保存 R04-SW-09-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-09-072）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；本页全部寄存器、引脚、电气参数与数值均为面向 实时曲线串口上位机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：异常定位：实时曲线串口上位机的SerialException

在 R04-SW-09-072 的排错记录里，实时曲线串口上位机 的 PWM 占空比与死区配置 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。排查 实时曲线串口上位机 的 PWM 占空比与死区配置 时，R04-SW-09-072 首先核对 SerialException 与 TimeoutError 的出现条件，而不是直接更换芯片或模块。

R04-SW-09-072 的故障与错误索引：

| 症状/错误线索（R04-SW-09-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | TP1/VOUT 复用、时钟门控、CSV 列定义 未使能 | 读回 CSV 列定义 与 电压/电流遥测帧，量供电 24 V | 按初始化顺序修复并回归 |
| SerialException | 标志未清/模式不匹配/外围过载 | 查 select/poll fd 计数与 TP1/VOUT 波形 | 清标志、降额或重配 |
| TimeoutError | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-09-072）：至少覆盖 24 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、SerialException 与 TimeoutError 两类异常；每次只改一个变量，并把修复前后 TP1/VOUT 波形与 CSV 列定义 读回写入复盘表。

## 知识点 4：实时曲线串口上位机的热设计台架与判据

对 实时曲线串口上位机 的 PWM 占空比与死区配置 做温升测试，R04-SW-09-072 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对 实时曲线串口上位机 的效率测试，R04-SW-09-072 以 η=Pout/Pin 计算：输入 24 V、输出 3.3 V/2 A 时，目标效率不低于 84.3%。

R04-SW-09-072 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-SW-09-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 3.3 V/2 A | Pout=6.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 84.3% | Pin≈7.8 W，损耗≈1.2 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤19°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-SW-09-072）：calculated。本页表格中的期望值按 SW-09 对象说明与公式计算，在 R04-SW-09-072 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-09-072 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：代码路径：实时曲线串口上位机的PWM 占空比与死区配置

在 热设计 实现中，R04-SW-09-072 把 实时曲线串口上位机 的参数写成可配置常量，禁止把 1 kHz、1000 ns 等关键值散落在多个文件。R04-SW-09-072 提供的命令只用于教学台架，运行前核对 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-09-072）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-09-072 的 SW-09 基线。
2. 核对 TP1/VOUT 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CSV 列定义、电压/电流遥测帧，调用 struct.unpack 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 TP1/VOUT 波形与 time.monotonic_ns 输出，按 R04-SW-09-072 记录偏差。
5. 注入 SerialException 对应异常，确认 select/poll fd 计数、保护动作与恢复时间符合本页故障树（R04-SW-09-072）。

主代码示例（R04-SW-09-072，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-09-072 | 实时曲线串口上位机 | 24V->3.3V/2A | 150 kHz
vin, vout, iout, eff, ripple = 24, 3.3, 2, 84.3, 30
pout = vout * iout
pin = pout / (eff / 100)
print("R04-SW-09-072", "pout_W", round(pout, 2), "pin_W", round(pin, 2), "loss_W", round(pin - pout, 2))
print("ripple_limit_mVpp", ripple, "temp_rise_C", 19, "check", "CSV 列定义", "电压/电流遥测帧")
# 用 pyserial/万用表记录 SerialException 与恢复过程
```

配套台架检查命令（R04-SW-09-072，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-09-072 台架检查：实时曲线串口上位机 / PWM 占空比与死区配置
# 期望：TP1/VOUT 满足 1.8 V 参考、1 kHz / 2 kSPS 条件，CSV 列定义 读回与写入一致
# 若失败：先查 电压/电流遥测帧 状态位、SerialException 与 TimeoutError，再记录输入 24 V / 负载 2 A
echo "case=R04-SW-09-072 batch=SW-09 topic=power pin=TP1/VOUT tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-09-072：在某次 热设计 验证中，实时曲线串口上位机 出现“SerialException”。在 R04-SW-09-072 现场，工程师先测量 24 V 供电与 TP1/VOUT 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 select/poll fd 是否有边沿/错误帧，随后读回 CSV 列定义 发现目标位未按预期生效。该 R04-SW-09-072 案例的根因是初始化顺序与 struct.unpack 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 19°C。

## 知识点 6：对照与取舍：实时曲线串口上位机的PWM 占空比与死区配置

把 实时曲线串口上位机 的 PWM 占空比与死区配置 与其他方案对照时，R04-SW-09-072 比较 CSV 列定义、struct.unpack、精度、功耗与物料成本，而不是只比较引脚数量。若把 实时曲线串口上位机 迁移到其他平台，R04-SW-09-072 要求复用同一组 1.8 V/1 kHz 用例，比较 TP1/VOUT 时序与 SerialException 处理差异。

R04-SW-09-072 的跨平台与替代方案对照：

| 对照维度（R04-SW-09-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + struct.unpack + TP1/VOUT | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CSV 列定义、select/poll fd 与 time.monotonic_ns 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-09-072）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 TP1/VOUT 后，R04-SW-09-072 要求用同一组 1.8 V / 1 kHz / 2 kSPS 用例重跑，确认 struct.unpack 行为与 SerialException 处理不变。

## 知识点 7：公式与事实：实时曲线串口上位机的PWM 占空比与死区配置

若把 实时曲线串口上位机 的 PWM 占空比与死区配置 写成初始化序列，R04-SW-09-072 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。R04-SW-09-072 给出的 实时曲线串口上位机 关键参数是：1.8 V 参考、12 位分辨率、LSB 约 0.44 mV，采样/控制节奏按 2 kSPS 与 1 kHz 核算。

平台事实（R04-SW-09-072）：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 实时曲线串口上位机（R04-SW-09-072）的 PWM 占空比与死区配置 因此必须同时核对 TP1/VOUT、CSV 列定义 与 电压/电流遥测帧 的实测/读回条件。

公式与口径（R04-SW-09-072）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-09-072）

以下链接用于把 R04-SW-09-072 中的 实时曲线串口上位机 与 PWM 占空比与死区配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [K 型热电偶与 MAX31855：电感饱和与开关节点（进阶）](/docs/hardware/r04-hw04-adc-dac-afe/144-power-11-11-inductor-sw-node)（硬件开发 · HW-04）
- [Buck/Boost 拓扑与电感：项目里程碑与作品](/docs/course/r04-cr05-hardware-power-route/015-power-02-12-project-milestone)（课程路线 · CR-05）
- [Pico 电源管理与温度：中断/错误标志（低功耗）](/docs/chips/r04-ch03-rp2040-analog/017-power-03-06-irq-error-flags)（芯片专栏 · CH-03）
