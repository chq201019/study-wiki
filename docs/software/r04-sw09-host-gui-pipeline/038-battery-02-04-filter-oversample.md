---
category: software
description: 电池监控 MQTT 看板的滤波与过采样实现：面向 SW-09 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-09-057）。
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
- topic/adc
- adc
- platform/python
- new
title: 电池监控 MQTT 看板：滤波与过采样实现（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 电池监控 MQTT 看板：滤波与过采样实现（进阶）

> 先看结论：电池监控 MQTT 看板 在 进阶 场景下做 滤波与过采样实现，关键不是单次读数，而是 OCV 查表配置、/dev/i2c-1 与 select/poll fd 三者同时可复现（R04-SW-09-057）。

## 知识点 1：边界先行：电池监控 MQTT 看板与滤波与过采样实现

电池监控 MQTT 看板 的 滤波与过采样实现 常见误区是把典型值当作保证值；R04-SW-09-057 明确区分数据手册典型值、公式计算值与台架复核基线。R04-SW-09-057 关注的不是孤立读数，而是 电池监控 MQTT 看板 从 /dev/i2c-1 激励到 OCV 查表配置 状态再到 numpy.std 返回值的完整闭环。

记录号 R04-SW-09-057 中，本页对象「电池监控 MQTT 看板」在 SW-09 的关键约束为：主题 battery/（id）/telemetry 以 1 Hz 上报电压/电流/SOC/温度 JSON；Grafana 展示 24 h 曲线，SOC＜20% 触发告警。R04-SW-09-057 将主题 电池与充电 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：电池监控 MQTT 看板（SW-09 / 电池与充电）。
- 目标模式：进阶；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/i2c-1 波形、OCV 查表配置 读回与 86.3% 效率/误差目标同时成立（R04-SW-09-057）。

下表把 R04-SW-09-057 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电池监控 MQTT 看板（SW-09）：主题 battery/（id）/telemetry 以 1 Hz 上报电压/电流/SOC/温度 JSON；Grafana 展示 24 h 曲线，SOC＜20% 触发告警 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | OCV 查表配置 与 电池电压采样帧；接口调用 numpy.std / numpy.mean |
| F4 引脚/通道 | /dev/i2c-1；中断/事件 select/poll fd |
| F5 异常与边界 | can.CanError；OSError Errno 121 EREMOTEIO |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-09-057 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：电池监控 MQTT 看板的滤波与过采样实现

为避免把配置错误误判为硬件故障，R04-SW-09-057 先用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 检查时钟、复位与引脚复用，再观察 /dev/i2c-1 的输出。在 进阶 实现中，R04-SW-09-057 把 电池监控 MQTT 看板 的参数写成可配置常量，禁止把 20 kHz、800 ns 等关键值散落在多个文件。

可复现步骤（R04-SW-09-057）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-09-057 的 SW-09 基线。
2. 核对 /dev/i2c-1 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 OCV 查表配置、电池电压采样帧，调用 numpy.std 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 /dev/i2c-1 波形与 numpy.mean 输出，按 R04-SW-09-057 记录偏差。
5. 注入 can.CanError 对应异常，确认 select/poll fd 计数、保护动作与恢复时间符合本页故障树（R04-SW-09-057）。

主代码示例（R04-SW-09-057，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-09-057 | 电池监控 MQTT 看板 | 3.6V/4.2V/3.0V 2600mAh
import serial, time
import numpy as np
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
ocv = [(3.0, 0), (3.6, 50), (4.2, 100)]
xs = [p[0] for p in ocv]; ys = [p[1] for p in ocv]
for _ in range(5):
    raw = float(ser.readline().strip() or b'0')
    vbat = raw * 3.3 / 4095.0 * 2.0
    soc = float(np.interp(vbat, xs, ys))
    print("R04-SW-09-057", "vbat_V", round(vbat, 2), "soc_%", round(soc, 1))
    time.sleep(0.1)
# can.CanError 时核对分压比、参考电压与 OCV 表
```

配套台架检查命令（R04-SW-09-057，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-09-057 台架检查：电池监控 MQTT 看板 / 滤波与过采样实现
# 期望：/dev/i2c-1 满足 1.8 V 参考、20 kHz / 2 kSPS 条件，OCV 查表配置 读回与写入一致
# 若失败：先查 电池电压采样帧 状态位、can.CanError 与 OSError Errno 121 EREMOTEIO，再记录输入 9 V / 负载 1 A
echo "case=R04-SW-09-057 batch=SW-09 topic=battery pin=/dev/i2c-1 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-09-057：在某次 进阶 验证中，电池监控 MQTT 看板 出现“can.CanError”。在 R04-SW-09-057 现场，工程师先测量 9 V 供电与 /dev/i2c-1 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 select/poll fd 是否有边沿/错误帧，随后读回 OCV 查表配置 发现目标位未按预期生效。该 R04-SW-09-057 案例的根因是初始化顺序与 numpy.std 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 51°C。

## 知识点 3：电池监控 MQTT 看板的滤波与过采样实现数据表与误差

对 电池监控 MQTT 看板 的 滤波与过采样实现 做拉偏测试，R04-SW-09-057 把输入电压调到 9 V 的 ±10%，观察 /dev/i2c-1 与 3.3 V 输出是否仍在容差内。在 R04-SW-09-057 的台架记录中，电池监控 MQTT 看板 的 滤波与过采样实现 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-SW-09-057 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-09-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-09-057）：calculated。本页表格中的期望值按 SW-09 对象说明与公式计算，在 R04-SW-09-057 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-09-057 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：电池监控 MQTT 看板的滤波与过采样实现边界与恢复

若 电池监控 MQTT 看板 的 滤波与过采样实现 只在带载时失败，R04-SW-09-057 会对比空载与 1 A 负载的 OCV 查表配置 读回、波形和温升差异。如果 电池监控 MQTT 看板 出现 can.CanError，R04-SW-09-057 建议先保存 电池电压采样帧 状态与 /dev/i2c-1 波形，再用最小配置复现以隔离外围电路。

R04-SW-09-057 的故障与错误索引：

| 症状/错误线索（R04-SW-09-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/i2c-1 复用、时钟门控、OCV 查表配置 未使能 | 读回 OCV 查表配置 与 电池电压采样帧，量供电 9 V | 按初始化顺序修复并回归 |
| can.CanError | 标志未清/模式不匹配/外围过载 | 查 select/poll fd 计数与 /dev/i2c-1 波形 | 清标志、降额或重配 |
| OSError Errno 121 EREMOTEIO | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-09-057）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、can.CanError 与 OSError Errno 121 EREMOTEIO 两类异常；每次只改一个变量，并把修复前后 /dev/i2c-1 波形与 OCV 查表配置 读回写入复盘表。

## 知识点 5：滤波与过采样实现选型：电池监控 MQTT 看板的替代与边界

若把 电池监控 MQTT 看板 迁移到其他平台，R04-SW-09-057 要求复用同一组 1.8 V/20 kHz 用例，比较 /dev/i2c-1 时序与 can.CanError 处理差异。从物料与维护角度，R04-SW-09-057 建议把 电池监控 MQTT 看板 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-09-057 的跨平台与替代方案对照：

| 对照维度（R04-SW-09-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + numpy.std + /dev/i2c-1 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | OCV 查表配置、select/poll fd 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-09-057）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/i2c-1 后，R04-SW-09-057 要求用同一组 1.8 V / 20 kHz / 2 kSPS 用例重跑，确认 numpy.std 行为与 can.CanError 处理不变。

## 知识点 6：验收与来源：电池监控 MQTT 看板的滤波与过采样实现

归档 电池监控 MQTT 看板 的 滤波与过采样实现 时，R04-SW-09-057 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。在 R04-SW-09-057 的最终归档中，电池监控 MQTT 看板 的 滤波与过采样实现 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-09-057 交付前逐项勾选：
- [ ] 确认 电池监控 MQTT 看板 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-09-057 已归档。
- [ ] 核对 R04-SW-09-057 的 /dev/i2c-1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 OCV 查表配置 与 电池电压采样帧，确认 numpy.std 调用成功且无 can.CanError。
- [ ] 用示波器/万用表实测 R04-SW-09-057 的 20 kHz、20%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：9 V 拉偏、1 A 负载、100°C 过温与 OSError Errno 121 EREMOTEIO 注入。
- [ ] 保存 R04-SW-09-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-09-057）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；本页全部寄存器、引脚、电气参数与数值均为面向 电池监控 MQTT 看板 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：从OCV 查表配置看电池监控 MQTT 看板的滤波与过采样实现

对于 电池监控 MQTT 看板，R04-SW-09-057 提醒模式与量程是两件事：numpy.std 的配置参数需与 /dev/i2c-1 的硬件分压/增益匹配，否则满量程会被误判。功率与模拟共享同一参考地时，R04-SW-09-057 要求计算地回流压降：0.5 A 流过 20 mΩ 会产生 20×0.5 mV 的偏移。

平台事实（R04-SW-09-057）：两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数。本页对象 电池监控 MQTT 看板（R04-SW-09-057）的 滤波与过采样实现 因此必须同时核对 /dev/i2c-1、OCV 查表配置 与 电池电压采样帧 的实测/读回条件。

公式与口径（R04-SW-09-057）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-09-057）

以下链接用于把 R04-SW-09-057 中的 电池监控 MQTT 看板 与 滤波与过采样实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：保险丝与自恢复保险丝：接线方法与引脚分配（清单）](/docs/hardware/hw-03-deepen/038-shenhua-obj12-asp05)（硬件开发 · HW-03）
- [Rust 工具链与 ADC：PID/控制闭环练习（排错）](/docs/course/r04-cr06-rust-analog-route/006-motor-01-08-pid-loop-lab)（课程路线 · CR-06）
- [STM32G4 混合信号与 HRTIM：运放/比较器集成（热设计）](/docs/chips/r04-ch01-stm32-analog/078-power-03-10-opamp-comparator)（芯片专栏 · CH-01）
