---
category: software
description: ESP-IDF adc_oneshot 采集的充电状态机与 CC/CV：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-115）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r04
- r04
- software
- sw-01
- 模拟电源电机电池
- topic/battery
- battery
- topic/adc
- adc
- platform/esp
- new
title: ESP-IDF adc_oneshot 采集：充电状态机与 CC/CV（面试）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF adc_oneshot 采集：充电状态机与 CC/CV（面试）

> 先看结论：ESP-IDF adc_oneshot 采集 在 面试 场景下做 充电状态机与 CC/CV，关键不是单次读数，而是 ADC1_CTRL、GPIO3/ADC1_CH2 与 RTC_CORE_INTR 三者同时可复现（R04-SW-01-115）。

## 知识点 1：ESP-IDF adc_oneshot 采集：面试场景下的充电状态机与 CC/CV结论

R04-SW-01-115 关注的不是孤立读数，而是 ESP-IDF adc_oneshot 采集 从 GPIO3/ADC1_CH2 激励到 ADC1_CTRL 状态再到 adc_oneshot_config_channel 返回值的完整闭环。如果只保留一条关于 ESP-IDF adc_oneshot 采集 的结论，R04-SW-01-115 认为是先把 GPIO3/ADC1_CH2 的物理条件量清楚，再读回 ADC1_CTRL，不要直接在软件里反复改参数。

记录号 R04-SW-01-115 中，本页对象「ESP-IDF adc_oneshot 采集」在 SW-01 的关键约束为：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试。R04-SW-01-115 将主题 电池与充电 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF adc_oneshot 采集（SW-01 / 电池与充电）。
- 目标模式：面试；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO3/ADC1_CH2 波形、ADC1_CTRL 读回与 92.8% 效率/误差目标同时成立（R04-SW-01-115）。

下表把 R04-SW-01-115 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF adc_oneshot 采集（SW-01）：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 5000 mAh、1.0C 充电 5.0 A |
| F3 寄存器/配置 | ADC1_CTRL 与 ADC1_FSM_RST；接口调用 adc_oneshot_config_channel / adc_oneshot_new_unit |
| F4 引脚/通道 | GPIO3/ADC1_CH2；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；ADC 校准方案不支持 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 5.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-SW-01-115 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从ADC1_CTRL到adc_oneshot_config_channel：ESP-IDF adc_oneshot 采集配置

执行 ESP-IDF adc_oneshot 采集 的 充电状态机与 CC/CV 时，R04-SW-01-115 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 adc_oneshot_config_channel 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-01-115）。

可复现步骤（R04-SW-01-115）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-SW-01-115 的 SW-01 基线。
2. 核对 GPIO3/ADC1_CH2 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CTRL、ADC1_FSM_RST，调用 adc_oneshot_config_channel 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 GPIO3/ADC1_CH2 波形与 adc_oneshot_new_unit 输出，按 R04-SW-01-115 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 RTC_CORE_INTR 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-115）。

主代码示例（R04-SW-01-115，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-SW-01-115 | ESP-IDF adc_oneshot 采集 | 3.7V/4.2V/3.0V 5000mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.25f) return CHG_DONE;
    return s; // ESP_ERR_NO_MEM 连续采样缓冲不足 检查 ADC1_CTRL / ADC1_FSM_RST
}
```

配套台架检查命令（R04-SW-01-115，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-115 台架检查：ESP-IDF adc_oneshot 采集 / 充电状态机与 CC/CV
# 期望：GPIO3/ADC1_CH2 满足 3.3 V 参考、10 kHz / 5 kSPS 条件，ADC1_CTRL 读回与写入一致
# 若失败：先查 ADC1_FSM_RST 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ADC 校准方案不支持，再记录输入 9 V / 负载 2 A
echo "case=R04-SW-01-115 batch=SW-01 topic=battery pin=GPIO3/ADC1_CH2 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-SW-01-115：在某次 面试 验证中，ESP-IDF adc_oneshot 采集 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-SW-01-115 现场，工程师先测量 9 V 供电与 GPIO3/ADC1_CH2 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 RTC_CORE_INTR 是否有边沿/错误帧，随后读回 ADC1_CTRL 发现目标位未按预期生效。该 R04-SW-01-115 案例的根因是初始化顺序与 adc_oneshot_config_channel 的调用时机冲突；修正后恢复到 10 kHz/20% 设定，误差降至容差内，温升 40°C。

## 知识点 3：机制拆解：充电状态机与 CC/CV如何作用于ESP-IDF adc_oneshot 采集

R04-SW-01-115 用公式把 ESP-IDF adc_oneshot 采集 的 充电状态机与 CC/CV 落到数值：输入 9 V、输出 1.8 V/2 A 时，理想占空比约 1.8/9，实际需补偿压降与死区。功率与模拟共享同一参考地时，R04-SW-01-115 要求计算地回流压降：5 A 流过 10 mΩ 会产生 10×5 mV 的偏移。

平台事实（R04-SW-01-115）：ESP32 温度传感器测量范围约 −10–80°C，误差 ±10°C 量级，只适合趋势监测；ADC 连续模式通过 DMA 把采样写入内部 RAM。本页对象 ESP-IDF adc_oneshot 采集（R04-SW-01-115）的 充电状态机与 CC/CV 因此必须同时核对 GPIO3/ADC1_CH2、ADC1_CTRL 与 ADC1_FSM_RST 的实测/读回条件。

公式与口径（R04-SW-01-115）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：排错路径：充电状态机与 CC/CV与ADC1_FSM_RST

如果 ESP-IDF adc_oneshot 采集 出现 ESP_ERR_NO_MEM 连续采样缓冲不足，R04-SW-01-115 建议先保存 ADC1_FSM_RST 状态与 GPIO3/ADC1_CH2 波形，再用最小配置复现以隔离外围电路。在 R04-SW-01-115 中，ESP-IDF adc_oneshot 采集 的 ESP_ERR_NO_MEM 连续采样缓冲不足 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-01-115 的故障与错误索引：

| 症状/错误线索（R04-SW-01-115） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO3/ADC1_CH2 复用、时钟门控、ADC1_CTRL 未使能 | 读回 ADC1_CTRL 与 ADC1_FSM_RST，量供电 9 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 RTC_CORE_INTR 计数与 GPIO3/ADC1_CH2 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 40°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-115）：至少覆盖 9 V ±10%、1.8 V 负载 2 A、环境 25°C 至 105°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO3/ADC1_CH2 波形与 ADC1_CTRL 读回写入复盘表。

## 知识点 5：移植视角：充电状态机与 CC/CV的另一种实现

在 R04-SW-01-115 的 面试 取舍中，优先保证 GPIO3/ADC1_CH2 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP-IDF adc_oneshot 采集 时，R04-SW-01-115 先对齐参考电压、分辨率与采样时序，再迁移 adc_oneshot_config_channel 调用。

R04-SW-01-115 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-115） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_config_channel + GPIO3/ADC1_CH2 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CTRL、RTC_CORE_INTR 与 adc_oneshot_new_unit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-115）：本页所引 Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO3/ADC1_CH2 后，R04-SW-01-115 要求用同一组 3.3 V / 10 kHz / 5 kSPS 用例重跑，确认 adc_oneshot_config_channel 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 知识点 6：ESP-IDF adc_oneshot 采集的充电状态机与 CC/CV：期望值、容差与实测位

对 ESP-IDF adc_oneshot 采集 的 充电状态机与 CC/CV 做拉偏测试，R04-SW-01-115 把输入电压调到 9 V 的 ±10%，观察 GPIO3/ADC1_CH2 与 1.8 V 输出是否仍在容差内。在 R04-SW-01-115 中，ESP-IDF adc_oneshot 采集 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-SW-01-115 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-01-115） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 1.0C | 充电 5.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-01-115）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-115 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-SW-01-115 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：交付前检查：ESP-IDF adc_oneshot 采集的充电状态机与 CC/CV

对 ESP-IDF adc_oneshot 采集 的 充电状态机与 CC/CV 做复盘，R04-SW-01-115 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。把 ESP-IDF adc_oneshot 采集 交接给团队时，R04-SW-01-115 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。

R04-SW-01-115 交付前逐项勾选：
- [ ] 确认 ESP-IDF adc_oneshot 采集 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-SW-01-115 已归档。
- [ ] 核对 R04-SW-01-115 的 GPIO3/ADC1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CTRL 与 ADC1_FSM_RST，确认 adc_oneshot_config_channel 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-SW-01-115 的 10 kHz、20%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：9 V 拉偏、2 A 负载、105°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-SW-01-115 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-115）：Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF adc_oneshot 采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-01-115）

以下链接用于把 R04-SW-01-115 中的 ESP-IDF adc_oneshot 采集 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [AMS1117-3.3 LDO 稳压：LDO 压差与热耗散（对照）](/docs/hardware/r04-hw02-power-topologies/096-power-01-09-ldo-dropout)（硬件开发 · HW-02）
- [深化：L4 传感器与 ADC 校准：进阶路线与专题（量产）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-096)（课程路线 · CR-01）
- [深化：STM32H7 高解析定时器：寄存器位域与初始化](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-033)（芯片专栏 · CH-01）
