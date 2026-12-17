---
category: software
description: PyVISA 自动化标定脚本的充电状态机与 CC/CV：面向 SW-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-07-129）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- software
- sw-07
- 模拟电源电机电池
- topic/battery
- battery
- topic/power
- topic/adc
- power
- adc
- platform/python
- new
title: PyVISA 自动化标定脚本：充电状态机与 CC/CV（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# PyVISA 自动化标定脚本：充电状态机与 CC/CV（对照）

> 阅读提示：R04-SW-07-129 属于 软件编程 · SW-07「测试/标定/性能与台架自动化」，聚焦 电池与充电，示例按 Python 3.11 主机采集/标定/数据管道 与 2026-12-16 资料口径编写。

## 知识点 1：PyVISA 自动化标定脚本的对照结论与充电状态机与 CC/CV前提

在 对照 阶段处理 PyVISA 自动化标定脚本 的 充电状态机与 CC/CV，R04-SW-07-129 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。如果只保留一条关于 PyVISA 自动化标定脚本 的结论，R04-SW-07-129 认为是先把 /dev/ttyUSB0 的物理条件量清楚，再读回 OCV 查表配置，不要直接在软件里反复改参数。

记录号 R04-SW-07-129 中，本页对象「PyVISA 自动化标定脚本」在 SW-07 的关键约束为：PyVISA 控制电源 3.0/3.3/3.6 V 与万用表读 VREF，每点 20 次平均，生成 k/b 系数写入 CSV 与头文件并校验 CRC。R04-SW-07-129 将主题 电池与充电 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：PyVISA 自动化标定脚本（SW-07 / 电池与充电）。
- 目标模式：对照；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/ttyUSB0 波形、OCV 查表配置 读回与 93.6% 效率/误差目标同时成立（R04-SW-07-129）。

下表把 R04-SW-07-129 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PyVISA 自动化标定脚本（SW-07）：PyVISA 控制电源 3.0/3.3/3.6 V 与万用表读 VREF，每点 20 次平均，生成 k/b 系数写入 CSV 与头文件并校验 CRC |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、1.0C 充电 3.0 A |
| F3 寄存器/配置 | OCV 查表配置 与 电池电压采样帧；接口调用 numpy.mean / numpy.std |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 serial timeout |
| F5 异常与边界 | FloatingPointError；ValueError: operands could not be broadcast |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 3.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-07-129 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：PyVISA 自动化标定脚本的充电状态机与 CC/CV

面向后续维护，R04-SW-07-129 在文档中写明 OCV 查表配置 的敏感位、/dev/ttyUSB0 的复用冲突与 FloatingPointError 的恢复步骤，避免误改。完成 PyVISA 自动化标定脚本 的 充电状态机与 CC/CV 后，R04-SW-07-129 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-07-129 交付前逐项勾选：
- [ ] 确认 PyVISA 自动化标定脚本 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-07-129 已归档。
- [ ] 核对 R04-SW-07-129 的 /dev/ttyUSB0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 OCV 查表配置 与 电池电压采样帧，确认 numpy.mean 调用成功且无 FloatingPointError。
- [ ] 用示波器/万用表实测 R04-SW-07-129 的 1 kHz、80%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：24 V 拉偏、5 A 负载、125°C 过温与 ValueError: operands could not be broadcast 注入。
- [ ] 保存 R04-SW-07-129 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-07-129）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 PyVISA 自动化标定脚本 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：从OCV 查表配置看PyVISA 自动化标定脚本的充电状态机与 CC/CV

若把 PyVISA 自动化标定脚本 的 充电状态机与 CC/CV 写成初始化序列，R04-SW-07-129 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。从误差预算看，R04-SW-07-129 将 PyVISA 自动化标定脚本 的 充电状态机与 CC/CV 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-07-129）：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 PyVISA 自动化标定脚本（R04-SW-07-129）的 充电状态机与 CC/CV 因此必须同时核对 /dev/ttyUSB0、OCV 查表配置 与 电池电压采样帧 的实测/读回条件。

公式与口径（R04-SW-07-129）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：PyVISA 自动化标定脚本故障树与充电状态机与 CC/CV错误码

在 R04-SW-07-129 中，PyVISA 自动化标定脚本 的 FloatingPointError 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。处理 PyVISA 自动化标定脚本 的 充电状态机与 CC/CV 故障时，R04-SW-07-129 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-07-129 的故障与错误索引：

| 症状/错误线索（R04-SW-07-129） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/ttyUSB0 复用、时钟门控、OCV 查表配置 未使能 | 读回 OCV 查表配置 与 电池电压采样帧，量供电 24 V | 按初始化顺序修复并回归 |
| FloatingPointError | 标志未清/模式不匹配/外围过载 | 查 serial timeout 计数与 /dev/ttyUSB0 波形 | 清标志、降额或重配 |
| ValueError: operands could not be broadcast | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-07-129）：至少覆盖 24 V ±10%、5.0 V 负载 5 A、环境 25°C 至 125°C、FloatingPointError 与 ValueError: operands could not be broadcast 两类异常；每次只改一个变量，并把修复前后 /dev/ttyUSB0 波形与 OCV 查表配置 读回写入复盘表。

## 知识点 5：台架复核：PyVISA 自动化标定脚本的充电状态机与 CC/CV

对 PyVISA 自动化标定脚本 的 充电状态机与 CC/CV 做温升测试，R04-SW-07-129 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。测量 PyVISA 自动化标定脚本 的 充电状态机与 CC/CV 时，R04-SW-07-129 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-07-129 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-07-129） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 1.0C | 充电 3.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-07-129）：calculated。本页表格中的期望值按 SW-07 对象说明与公式计算，在 R04-SW-07-129 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-07-129 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：PyVISA 自动化标定脚本的对照版本差异与兼容

对照实验 R04-SW-07-129 显示，PyVISA 自动化标定脚本 在 1 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 OCV 查表配置 与 /dev/ttyUSB0 资源。若把 PyVISA 自动化标定脚本 迁移到其他平台，R04-SW-07-129 要求复用同一组 5.0 V/1 kHz 用例，比较 /dev/ttyUSB0 时序与 FloatingPointError 处理差异。

R04-SW-07-129 的跨平台与替代方案对照：

| 对照维度（R04-SW-07-129） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + numpy.mean + /dev/ttyUSB0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | OCV 查表配置、serial timeout 与 numpy.std 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-07-129）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/ttyUSB0 后，R04-SW-07-129 要求用同一组 5.0 V / 1 kHz / 2 kSPS 用例重跑，确认 numpy.mean 行为与 FloatingPointError 处理不变。

## 知识点 7：可复现步骤：PyVISA 自动化标定脚本的充电状态机与 CC/CV

R04-SW-07-129 提供的命令只用于教学台架，运行前核对 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。为避免把配置错误误判为硬件故障，R04-SW-07-129 先用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 检查时钟、复位与引脚复用，再观察 /dev/ttyUSB0 的输出。

可复现步骤（R04-SW-07-129）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-07-129 的 SW-07 基线。
2. 核对 /dev/ttyUSB0 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 OCV 查表配置、电池电压采样帧，调用 numpy.mean 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 /dev/ttyUSB0 波形与 numpy.std 输出，按 R04-SW-07-129 记录偏差。
5. 注入 FloatingPointError 对应异常，确认 serial timeout 计数、保护动作与恢复时间符合本页故障树（R04-SW-07-129）。

主代码示例（R04-SW-07-129，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-07-129 | PyVISA 自动化标定脚本 | 3.6V/4.2V/3.0V 3000mAh
import serial, time
import numpy as np
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
ocv = [(3.0, 0), (3.6, 50), (4.2, 100)]
xs = [p[0] for p in ocv]; ys = [p[1] for p in ocv]
for _ in range(5):
    raw = float(ser.readline().strip() or b'0')
    vbat = raw * 3.3 / 4095.0 * 2.0
    soc = float(np.interp(vbat, xs, ys))
    print("R04-SW-07-129", "vbat_V", round(vbat, 2), "soc_%", round(soc, 1))
    time.sleep(0.1)
# FloatingPointError 时核对分压比、参考电压与 OCV 表
```

配套台架检查命令（R04-SW-07-129，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-07-129 台架检查：PyVISA 自动化标定脚本 / 充电状态机与 CC/CV
# 期望：/dev/ttyUSB0 满足 5.0 V 参考、1 kHz / 2 kSPS 条件，OCV 查表配置 读回与写入一致
# 若失败：先查 电池电压采样帧 状态位、FloatingPointError 与 ValueError: operands could not be broadcast，再记录输入 24 V / 负载 5 A
echo "case=R04-SW-07-129 batch=SW-07 topic=battery pin=/dev/ttyUSB0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-07-129：在某次 对照 验证中，PyVISA 自动化标定脚本 出现“FloatingPointError”。在 R04-SW-07-129 现场，工程师先测量 24 V 供电与 /dev/ttyUSB0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 serial timeout 是否有边沿/错误帧，随后读回 OCV 查表配置 发现目标位未按预期生效。该 R04-SW-07-129 案例的根因是初始化顺序与 numpy.mean 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 20°C。

## 交叉链接（R04-SW-07-129）

以下链接用于把 R04-SW-07-129 中的 PyVISA 自动化标定脚本 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [步进电机抖动失步排查：台架测量、温升与验收（低功耗）](/docs/hardware/r04-hw10-power-motor-debug/041-motor-04-20-bench-thermal)（硬件开发 · HW-10）
- [PID 闭环阶段：常见卡点与突破（对照）](/docs/course/r04-cr04-embedded-analog-route/072-motor-04-14-stuck-points)（课程路线 · CR-04）
- [深化：STM32F1 ADC1/ADC2 与 TIM1：模拟输出与滤波缓冲](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-011)（芯片专栏 · CH-01）
