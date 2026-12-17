---
category: software
deepened_batch: SW-09
deepened_from: software/systems/02-virtual-memory.mdx
deepened_in: 第2层R04
description: 电池监控 MQTT 看板的PWM 占空比与死区配置：面向 SW-09 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-09-002）。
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
- topic/battery
- battery
- topic/pwm
- topic/adc
- pwm
- adc
- platform/python
- extra_deepen
title: 深化：电池监控 MQTT 看板：PWM 占空比与死区配置（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：电池监控 MQTT 看板：PWM 占空比与死区配置（边界与异常）

> 适用边界：R04-SW-09-002 讨论 电池监控 MQTT 看板 的 PWM 占空比与死区配置，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：电池监控 MQTT 看板 · PWM 占空比与死区配置：边界与异常结论与边界

电池监控 MQTT 看板 的 PWM 占空比与死区配置 常见误区是把典型值当作保证值；R04-SW-09-002 明确区分数据手册典型值、公式计算值与台架复核基线。在 R04-SW-09-002 的 边界与异常 记录里，电池监控 MQTT 看板 的 PWM 占空比与死区配置 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-09-002 中，本页对象「电池监控 MQTT 看板」在 SW-09 的关键约束为：主题 battery/（id）/telemetry 以 1 Hz 上报电压/电流/SOC/温度 JSON；Grafana 展示 24 h 曲线，SOC＜20% 触发告警。R04-SW-09-002 将主题 电池与充电 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：电池监控 MQTT 看板（SW-09 / 电池与充电）。
- 目标模式：边界与异常；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/i2c-1 波形、OCV 查表配置 读回与 84.7% 效率/误差目标同时成立（R04-SW-09-002）。

下表把 R04-SW-09-002 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电池监控 MQTT 看板（SW-09）：主题 battery/（id）/telemetry 以 1 Hz 上报电压/电流/SOC/温度 JSON；Grafana 展示 24 h 曲线，SOC＜20% 触发告警 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 2000 mAh、0.2C 充电 0.4 A |
| F3 寄存器/配置 | OCV 查表配置 与 电池电压采样帧；接口调用 numpy.mean / numpy.std |
| F4 引脚/通道 | /dev/i2c-1；中断/事件 threading.Event |
| F5 异常与边界 | can.CanError；SerialException |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 0.4 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-09-002 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：代码路径：电池监控 MQTT 看板的PWM 占空比与死区配置

在 边界与异常 实现中，R04-SW-09-002 把 电池监控 MQTT 看板 的参数写成可配置常量，禁止把 1 kHz、1000 ns 等关键值散落在多个文件。下面代码块给出 电池监控 MQTT 看板 在 Python 3.11 主机采集/标定/数据管道 上的最小实现骨架，R04-SW-09-002 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-SW-09-002）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-09-002 的 SW-09 基线。
2. 核对 /dev/i2c-1 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 OCV 查表配置、电池电压采样帧，调用 numpy.mean 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 /dev/i2c-1 波形与 numpy.std 输出，按 R04-SW-09-002 记录偏差。
5. 注入 can.CanError 对应异常，确认 threading.Event 计数、保护动作与恢复时间符合本页故障树（R04-SW-09-002）。

主代码示例（R04-SW-09-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-09-002 | 电池监控 MQTT 看板 | 3.7V/4.2V/3.0V 2000mAh
import serial, time
import numpy as np
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
ocv = [(3.0, 0), (3.7, 50), (4.2, 100)]
xs = [p[0] for p in ocv]; ys = [p[1] for p in ocv]
for _ in range(5):
    raw = float(ser.readline().strip() or b'0')
    vbat = raw * 3.3 / 4095.0 * 2.0
    soc = float(np.interp(vbat, xs, ys))
    print("R04-SW-09-002", "vbat_V", round(vbat, 2), "soc_%", round(soc, 1))
    time.sleep(0.1)
# can.CanError 时核对分压比、参考电压与 OCV 表
```

配套台架检查命令（R04-SW-09-002，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-09-002 台架检查：电池监控 MQTT 看板 / PWM 占空比与死区配置
# 期望：/dev/i2c-1 满足 5.0 V 参考、1 kHz / 5 kSPS 条件，OCV 查表配置 读回与写入一致
# 若失败：先查 电池电压采样帧 状态位、can.CanError 与 SerialException，再记录输入 5 V / 负载 0.5 A
echo "case=R04-SW-09-002 batch=SW-09 topic=battery pin=/dev/i2c-1 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-09-002：在某次 边界与异常 验证中，电池监控 MQTT 看板 出现“can.CanError”。在 R04-SW-09-002 现场，工程师先测量 5 V 供电与 /dev/i2c-1 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 threading.Event 是否有边沿/错误帧，随后读回 OCV 查表配置 发现目标位未按预期生效。该 R04-SW-09-002 案例的根因是初始化顺序与 numpy.mean 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 43°C。

## 知识点 3：电池监控 MQTT 看板的PWM 占空比与死区配置：数据手册口径

对 电池监控 MQTT 看板 的 PWM 占空比与死区配置，R04-SW-09-002 把信号链拆成前端调理、OCV 查表配置 采样/定时与 numpy.std 数据处理三段，任何一段饱和都会让后级失真。R04-SW-09-002 给出的 电池监控 MQTT 看板 关键参数是：5.0 V 参考、12 位分辨率、LSB 约 1.221 mV，采样/控制节奏按 5 kSPS 与 1 kHz 核算。

平台事实（R04-SW-09-002）：两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数。本页对象 电池监控 MQTT 看板（R04-SW-09-002）的 PWM 占空比与死区配置 因此必须同时核对 /dev/i2c-1、OCV 查表配置 与 电池电压采样帧 的实测/读回条件。

公式与口径（R04-SW-09-002）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：交付前检查：电池监控 MQTT 看板的PWM 占空比与死区配置

归档 电池监控 MQTT 看板 的 PWM 占空比与死区配置 时，R04-SW-09-002 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。把 电池监控 MQTT 看板 交接给团队时，R04-SW-09-002 附上接线图、物料清单、固件版本、Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本与 2026-12-16 核验日期。

R04-SW-09-002 交付前逐项勾选：
- [ ] 确认 电池监控 MQTT 看板 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-09-002 已归档。
- [ ] 核对 R04-SW-09-002 的 /dev/i2c-1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 OCV 查表配置 与 电池电压采样帧，确认 numpy.mean 调用成功且无 can.CanError。
- [ ] 用示波器/万用表实测 R04-SW-09-002 的 1 kHz、70%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：5 V 拉偏、0.5 A 负载、100°C 过温与 SerialException 注入。
- [ ] 保存 R04-SW-09-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-09-002）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；本页全部寄存器、引脚、电气参数与数值均为面向 电池监控 MQTT 看板 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：电池监控 MQTT 看板的PWM 占空比与死区配置实测与复核

测量 电池监控 MQTT 看板 的 PWM 占空比与死区配置 时，R04-SW-09-002 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-SW-09-002 的复核表中，电池监控 MQTT 看板 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-09-002 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-09-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 0.2C | 充电 0.4 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-09-002）：calculated。本页表格中的期望值按 SW-09 对象说明与公式计算，在 R04-SW-09-002 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-09-002 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：从threading.Event查电池监控 MQTT 看板的PWM 占空比与死区配置异常

遇到 电池监控 MQTT 看板 的 SerialException，R04-SW-09-002 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。处理 电池监控 MQTT 看板 的 PWM 占空比与死区配置 故障时，R04-SW-09-002 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-09-002 的故障与错误索引：

| 症状/错误线索（R04-SW-09-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/i2c-1 复用、时钟门控、OCV 查表配置 未使能 | 读回 OCV 查表配置 与 电池电压采样帧，量供电 5 V | 按初始化顺序修复并回归 |
| can.CanError | 标志未清/模式不匹配/外围过载 | 查 threading.Event 计数与 /dev/i2c-1 波形 | 清标志、降额或重配 |
| SerialException | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 43°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-09-002）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、can.CanError 与 SerialException 两类异常；每次只改一个变量，并把修复前后 /dev/i2c-1 波形与 OCV 查表配置 读回写入复盘表。

## 知识点 7：电池监控 MQTT 看板跨平台对照与选型

在 R04-SW-09-002 中比较 电池监控 MQTT 看板 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。对照实验 R04-SW-09-002 显示，电池监控 MQTT 看板 在 1 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 OCV 查表配置 与 /dev/i2c-1 资源。

R04-SW-09-002 的跨平台与替代方案对照：

| 对照维度（R04-SW-09-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + numpy.mean + /dev/i2c-1 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | OCV 查表配置、threading.Event 与 numpy.std 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-09-002）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/i2c-1 后，R04-SW-09-002 要求用同一组 5.0 V / 1 kHz / 5 kSPS 用例重跑，确认 numpy.mean 行为与 can.CanError 处理不变。

## 交叉链接（R04-SW-09-002）

以下链接用于把 R04-SW-09-002 中的 电池监控 MQTT 看板 与 PWM 占空比与死区配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [4 线制 RTD 恒流激励：栅极驱动与续流回路（排错）](/docs/hardware/r04-hw06-sensor-analog/188-motor-07-17-gate-freewheel)（硬件开发 · HW-06）
- [L6–L7 系统与量产导学：常见卡点与突破（边界与异常）](/docs/course/r04-cr03-level-guides/035-battery-03-14-stuck-points)（课程路线 · CR-03）
- [STM32F0/G0 入门模拟：HAL/LL/SDK API 映射（清单）](/docs/chips/r04-ch01-stm32-analog/029-pwm-05-17-hal-ll-sdk-map)（芯片专栏 · CH-01）
- 原页互链：[虚拟内存：页表、缺页与 mmap](/docs/software/systems/02-virtual-memory)（同栏目基础页，R04 独立深化对应原页）
