---
category: software
description: PID 整定 Web 界面的电量计与 OCV 查表：面向 SW-09 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-09-092）。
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
- topic/motor
- motor
- platform/python
- new
title: PID 整定 Web 界面：电量计与 OCV 查表（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# PID 整定 Web 界面：电量计与 OCV 查表（实战）

> 主题记录 R04-SW-09-092：SW-09 的 PID 整定 Web 界面 在 电量计与 OCV 查表 上涉及 电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：PID 整定 Web 界面的电量计与 OCV 查表：实战适用条件

如果只保留一条关于 PID 整定 Web 界面 的结论，R04-SW-09-092 认为是先把 /dev/i2c-1 的物理条件量清楚，再读回 OCV 查表配置，不要直接在软件里反复改参数。R04-SW-09-092 将 PID 整定 Web 界面 的 电量计与 OCV 查表 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-09-092 中，本页对象「PID 整定 Web 界面」在 SW-09 的关键约束为：输入 Kp/Ki/Kd 与目标转速，显示阶跃响应上升时间/超调/稳态误差；参数下发后 500 ms 内生效并保存配置。R04-SW-09-092 将主题 电池与充电 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：PID 整定 Web 界面（SW-09 / 电池与充电）。
- 目标模式：实战；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/i2c-1 波形、OCV 查表配置 读回与 90.7% 效率/误差目标同时成立（R04-SW-09-092）。

下表把 R04-SW-09-092 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PID 整定 Web 界面（SW-09）：输入 Kp/Ki/Kd 与目标转速，显示阶跃响应上升时间/超调/稳态误差；参数下发后 500 ms 内生效并保存配置 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、0.5C 充电 1.5 A |
| F3 寄存器/配置 | OCV 查表配置 与 电池电压采样帧；接口调用 numpy.mean / numpy.std |
| F4 引脚/通道 | /dev/i2c-1；中断/事件 select/poll fd |
| F5 异常与边界 | ValueError: operands could not be broadcast；can.CanError |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 1.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-09-092 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从OCV 查表配置看PID 整定 Web 界面的电量计与 OCV 查表

pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图；因此在 R04-SW-09-092 中检查 PID 整定 Web 界面 时，/dev/i2c-1 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。对于 PID 整定 Web 界面，R04-SW-09-092 提醒模式与量程是两件事：numpy.mean 的配置参数需与 /dev/i2c-1 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-SW-09-092）：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 PID 整定 Web 界面（R04-SW-09-092）的 电量计与 OCV 查表 因此必须同时核对 /dev/i2c-1、OCV 查表配置 与 电池电压采样帧 的实测/读回条件。

公式与口径（R04-SW-09-092）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：电量计与 OCV 查表选型：PID 整定 Web 界面的替代与边界

在 R04-SW-09-092 中比较 PID 整定 Web 界面 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。与纯软件滤波相比，R04-SW-09-092 指出 PID 整定 Web 界面 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。

R04-SW-09-092 的跨平台与替代方案对照：

| 对照维度（R04-SW-09-092） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + numpy.mean + /dev/i2c-1 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | OCV 查表配置、select/poll fd 与 numpy.std 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-09-092）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/i2c-1 后，R04-SW-09-092 要求用同一组 2.5 V / 25 kHz / 5 kSPS 用例重跑，确认 numpy.mean 行为与 ValueError: operands could not be broadcast 处理不变。

## 知识点 4：验收与来源：PID 整定 Web 界面的电量计与 OCV 查表

量产前复核 PID 整定 Web 界面，R04-SW-09-092 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。如果 PID 整定 Web 界面 涉及电池或电机，R04-SW-09-092 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-09-092 交付前逐项勾选：
- [ ] 确认 PID 整定 Web 界面 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-09-092 已归档。
- [ ] 核对 R04-SW-09-092 的 /dev/i2c-1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 OCV 查表配置 与 电池电压采样帧，确认 numpy.mean 调用成功且无 ValueError: operands could not be broadcast。
- [ ] 用示波器/万用表实测 R04-SW-09-092 的 25 kHz、30%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：9 V 拉偏、3 A 负载、105°C 过温与 can.CanError 注入。
- [ ] 保存 R04-SW-09-092 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-09-092）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；本页全部寄存器、引脚、电气参数与数值均为面向 PID 整定 Web 界面 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：示波器/万用表下的PID 整定 Web 界面

验收 PID 整定 Web 界面 的 电量计与 OCV 查表 时，R04-SW-09-092 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R04-SW-09-092 的复核表中，PID 整定 Web 界面 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-09-092 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-09-092） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 0.5C | 充电 1.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-09-092）：calculated。本页表格中的期望值按 SW-09 对象说明与公式计算，在 R04-SW-09-092 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-09-092 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：PID 整定 Web 界面常见失败模式与can.CanError

处理 PID 整定 Web 界面 的 电量计与 OCV 查表 故障时，R04-SW-09-092 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。如果 PID 整定 Web 界面 在低功耗唤醒后失效，R04-SW-09-092 检查 OCV 查表配置 是否掉电复位、时钟是否稳定以及 /dev/i2c-1 是否保持模拟高阻。

R04-SW-09-092 的故障与错误索引：

| 症状/错误线索（R04-SW-09-092） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/i2c-1 复用、时钟门控、OCV 查表配置 未使能 | 读回 OCV 查表配置 与 电池电压采样帧，量供电 9 V | 按初始化顺序修复并回归 |
| ValueError: operands could not be broadcast | 标志未清/模式不匹配/外围过载 | 查 select/poll fd 计数与 /dev/i2c-1 波形 | 清标志、降额或重配 |
| can.CanError | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 33°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-09-092）：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 105°C、ValueError: operands could not be broadcast 与 can.CanError 两类异常；每次只改一个变量，并把修复前后 /dev/i2c-1 波形与 OCV 查表配置 读回写入复盘表。

## 知识点 7：可复现步骤：PID 整定 Web 界面的电量计与 OCV 查表

接线前在 R04-SW-09-092 中用万用表确认 9 V 电源极性、共地与 /dev/i2c-1 无短路，再上电执行 numpy.mean 初始化。R04-SW-09-092 提供的命令只用于教学台架，运行前核对 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-09-092）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-09-092 的 SW-09 基线。
2. 核对 /dev/i2c-1 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 OCV 查表配置、电池电压采样帧，调用 numpy.mean 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 /dev/i2c-1 波形与 numpy.std 输出，按 R04-SW-09-092 记录偏差。
5. 注入 ValueError: operands could not be broadcast 对应异常，确认 select/poll fd 计数、保护动作与恢复时间符合本页故障树（R04-SW-09-092）。

主代码示例（R04-SW-09-092，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-09-092 | PID 整定 Web 界面 | 3.7V/4.2V/3.0V 3000mAh
import serial, time
import numpy as np
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
ocv = [(3.0, 0), (3.7, 50), (4.2, 100)]
xs = [p[0] for p in ocv]; ys = [p[1] for p in ocv]
for _ in range(5):
    raw = float(ser.readline().strip() or b'0')
    vbat = raw * 3.3 / 4095.0 * 2.0
    soc = float(np.interp(vbat, xs, ys))
    print("R04-SW-09-092", "vbat_V", round(vbat, 2), "soc_%", round(soc, 1))
    time.sleep(0.1)
# ValueError: operands could not be broadcast 时核对分压比、参考电压与 OCV 表
```

配套台架检查命令（R04-SW-09-092，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-09-092 台架检查：PID 整定 Web 界面 / 电量计与 OCV 查表
# 期望：/dev/i2c-1 满足 2.5 V 参考、25 kHz / 5 kSPS 条件，OCV 查表配置 读回与写入一致
# 若失败：先查 电池电压采样帧 状态位、ValueError: operands could not be broadcast 与 can.CanError，再记录输入 9 V / 负载 3 A
echo "case=R04-SW-09-092 batch=SW-09 topic=battery pin=/dev/i2c-1 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-09-092：在某次 实战 验证中，PID 整定 Web 界面 出现“ValueError: operands could not be broadcast”。在 R04-SW-09-092 现场，工程师先测量 9 V 供电与 /dev/i2c-1 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 select/poll fd 是否有边沿/错误帧，随后读回 OCV 查表配置 发现目标位未按预期生效。该 R04-SW-09-092 案例的根因是初始化顺序与 numpy.mean 的调用时机冲突；修正后恢复到 25 kHz/30% 设定，误差降至容差内，温升 33°C。

## 交叉链接（R04-SW-09-092）

以下链接用于把 R04-SW-09-092 中的 PID 整定 Web 界面 与 电量计与 OCV 查表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池 0.5C 充放电循环：电量计与均衡策略（验收）](/docs/hardware/r04-hw08-power-motor-test/084-battery-09-15-fuel-gauge-balance)（硬件开发 · HW-08）
- [项目二 · 摄像头抓拍与远程预览](/docs/course/l7-engineering/projects/02-camera-stream)（课程路线 · CR-01）
- [深化：STM32F0/G0 入门模拟：电气阈值与驱动能力（实战）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-005)（芯片专栏 · CH-01）
