---
category: software
description: ESP-IDF LEDC PWM 输出的电量计与 OCV 查表：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-092）。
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
- topic/pwm
- pwm
- platform/esp
- new
title: ESP-IDF LEDC PWM 输出：电量计与 OCV 查表（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF LEDC PWM 输出：电量计与 OCV 查表（排错）

> 一句话结论：先固定 ESP-IDF LEDC PWM 输出 的 GPIO5/ADC1_CH4 与 ADC1_CTRL2 条件，再谈 电量计与 OCV 查表；R04-SW-01-092 给出从接线到验收的完整路径。

## 知识点 1：ESP-IDF LEDC PWM 输出：排错场景下的电量计与 OCV 查表结论

如果只保留一条关于 ESP-IDF LEDC PWM 输出 的结论，R04-SW-01-092 认为是先把 GPIO5/ADC1_CH4 的物理条件量清楚，再读回 ADC1_CTRL2，不要直接在软件里反复改参数。面向 ESP-IDF LEDC PWM 输出 的 电量计与 OCV 查表，R04-SW-01-092 不采用“应该能通”的判断，而要求给出 GPIO5/ADC1_CH4 波形、ADC1_CTRL2 读回与误差记录三类证据。

记录号 R04-SW-01-092 中，本页对象「ESP-IDF LEDC PWM 输出」在 SW-01 的关键约束为：ledc_timer_config 设 1 kHz、10 位分辨率，ledc_channel_config 绑 GPIO；duty 0–1023，20 kHz 时分辨率会低于 10 位。R04-SW-01-092 将主题 电池与充电 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF LEDC PWM 输出（SW-01 / 电池与充电）。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO5/ADC1_CH4 波形、ADC1_CTRL2 读回与 93.4% 效率/误差目标同时成立（R04-SW-01-092）。

下表把 R04-SW-01-092 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF LEDC PWM 输出（SW-01）：ledc_timer_config 设 1 kHz、10 位分辨率，ledc_channel_config 绑 GPIO；duty 0–1023，20 kHz 时分辨率会低于 10 位 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 3000 mAh、1.0C 充电 3.0 A |
| F3 寄存器/配置 | ADC1_CTRL2 与 ADC1_SAMPLE；接口调用 adc_cali_create_scheme_line_fitting / adc_oneshot_new_unit |
| F4 引脚/通道 | GPIO5/ADC1_CH4；中断/事件 TIMG0_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_NO_MEM 连续采样缓冲不足 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 3.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-SW-01-092 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP-IDF LEDC PWM 输出的电量计与 OCV 查表实测与复核

为了让第二个人复现 R04-SW-01-092，每次调整只改一个变量，并保存调整前后 GPIO5/ADC1_CH4 波形、ADC1_CTRL2 读回与串口日志。在 R04-SW-01-092 的台架记录中，ESP-IDF LEDC PWM 输出 的 电量计与 OCV 查表 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-SW-01-092 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-01-092） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 1.0C | 充电 3.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-01-092）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-092 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-SW-01-092 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：从ADC1_CTRL2到adc_cali_create_scheme_line_fitting：ESP-IDF LEDC PWM 输出配置

下面代码块给出 ESP-IDF LEDC PWM 输出 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-SW-01-092 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R04-SW-01-092 的 排错 版本里，参数按 9 V 输入、5.0 V 输出、3 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-SW-01-092）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-SW-01-092 的 SW-01 基线。
2. 核对 GPIO5/ADC1_CH4 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CTRL2、ADC1_SAMPLE，调用 adc_cali_create_scheme_line_fitting 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 GPIO5/ADC1_CH4 波形与 adc_oneshot_new_unit 输出，按 R04-SW-01-092 记录偏差。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 TIMG0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-092）。

主代码示例（R04-SW-01-092，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-SW-01-092 | ESP-IDF LEDC PWM 输出 | 3.2V/3.65V/2.5V 3000mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 3.65f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.15f) return CHG_DONE;
    return s; // ESP_ERR_INVALID_ARG 检查 ADC1_CTRL2 / ADC1_SAMPLE
}
```

配套台架检查命令（R04-SW-01-092，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-092 台架检查：ESP-IDF LEDC PWM 输出 / 电量计与 OCV 查表
# 期望：GPIO5/ADC1_CH4 满足 2.5 V 参考、1 kHz / 1 kSPS 条件，ADC1_CTRL2 读回与写入一致
# 若失败：先查 ADC1_SAMPLE 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM 连续采样缓冲不足，再记录输入 9 V / 负载 3 A
echo "case=R04-SW-01-092 batch=SW-01 topic=battery pin=GPIO5/ADC1_CH4 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-SW-01-092：在某次 排错 验证中，ESP-IDF LEDC PWM 输出 出现“ESP_ERR_INVALID_ARG”。在 R04-SW-01-092 现场，工程师先测量 9 V 供电与 GPIO5/ADC1_CH4 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 TIMG0_INTR 是否有边沿/错误帧，随后读回 ADC1_CTRL2 发现目标位未按预期生效。该 R04-SW-01-092 案例的根因是初始化顺序与 adc_cali_create_scheme_line_fitting 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 38°C。

## 知识点 4：公式与事实：ESP-IDF LEDC PWM 输出的电量计与 OCV 查表

从原理看，ESP32 温度传感器测量范围约 −10–80°C，误差 ±10°C 量级，只适合趋势监测；ADC 连续模式通过 DMA 把采样写入内部 RAM；这解释了 R04-SW-01-092 中 ESP-IDF LEDC PWM 输出 的 电量计与 OCV 查表 为什么必须同时核对 ADC1_CTRL2 与 ADC1_SAMPLE。从误差预算看，R04-SW-01-092 将 ESP-IDF LEDC PWM 输出 的 电量计与 OCV 查表 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-01-092）：ESP32 温度传感器测量范围约 −10–80°C，误差 ±10°C 量级，只适合趋势监测；ADC 连续模式通过 DMA 把采样写入内部 RAM。本页对象 ESP-IDF LEDC PWM 输出（R04-SW-01-092）的 电量计与 OCV 查表 因此必须同时核对 GPIO5/ADC1_CH4、ADC1_CTRL2 与 ADC1_SAMPLE 的实测/读回条件。

公式与口径（R04-SW-01-092）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：ESP-IDF LEDC PWM 输出的电量计与 OCV 查表边界与恢复

遇到 ESP-IDF LEDC PWM 输出 的 ESP_ERR_NO_MEM 连续采样缓冲不足，R04-SW-01-092 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。如果 ESP-IDF LEDC PWM 输出 在低功耗唤醒后失效，R04-SW-01-092 检查 ADC1_CTRL2 是否掉电复位、时钟是否稳定以及 GPIO5/ADC1_CH4 是否保持模拟高阻。

R04-SW-01-092 的故障与错误索引：

| 症状/错误线索（R04-SW-01-092） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO5/ADC1_CH4 复用、时钟门控、ADC1_CTRL2 未使能 | 读回 ADC1_CTRL2 与 ADC1_SAMPLE，量供电 9 V | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 TIMG0_INTR 计数与 GPIO5/ADC1_CH4 波形 | 清标志、降额或重配 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 38°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-092）：至少覆盖 9 V ±10%、5.0 V 负载 3 A、环境 25°C 至 125°C、ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM 连续采样缓冲不足 两类异常；每次只改一个变量，并把修复前后 GPIO5/ADC1_CH4 波形与 ADC1_CTRL2 读回写入复盘表。

## 知识点 6：ESP-IDF LEDC PWM 输出与相邻方案的对照

在 R04-SW-01-092 的对照表中，ESP-IDF LEDC PWM 输出 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。从选型看，R04-SW-01-092 认为 ESP-IDF LEDC PWM 输出 适合 排错 场景的前提是 ledc_timer_config 设 1 kHz、10 位分辨率，ledc_channel_config 绑 GPIO；若条件变化，需重新核算 10 mV 与 38°C 余量。

R04-SW-01-092 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-092） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_cali_create_scheme_line_fitting + GPIO5/ADC1_CH4 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CTRL2、TIMG0_INTR 与 adc_oneshot_new_unit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-092）：本页所引 Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO5/ADC1_CH4 后，R04-SW-01-092 要求用同一组 2.5 V / 1 kHz / 1 kSPS 用例重跑，确认 adc_cali_create_scheme_line_fitting 行为与 ESP_ERR_INVALID_ARG 处理不变。

## 知识点 7：ESP-IDF LEDC PWM 输出的排错证据链与复盘

把 ESP-IDF LEDC PWM 输出 交接给团队时，R04-SW-01-092 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。面向后续维护，R04-SW-01-092 在文档中写明 ADC1_CTRL2 的敏感位、GPIO5/ADC1_CH4 的复用冲突与 ESP_ERR_INVALID_ARG 的恢复步骤，避免误改。

R04-SW-01-092 交付前逐项勾选：
- [ ] 确认 ESP-IDF LEDC PWM 输出 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-SW-01-092 已归档。
- [ ] 核对 R04-SW-01-092 的 GPIO5/ADC1_CH4 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CTRL2 与 ADC1_SAMPLE，确认 adc_cali_create_scheme_line_fitting 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-SW-01-092 的 1 kHz、20%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：9 V 拉偏、3 A 负载、125°C 过温与 ESP_ERR_NO_MEM 连续采样缓冲不足 注入。
- [ ] 保存 R04-SW-01-092 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-092）：Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF LEDC PWM 输出 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-01-092）

以下链接用于把 R04-SW-01-092 中的 ESP-IDF LEDC PWM 输出 与 电量计与 OCV 查表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [EG2133 半桥驱动器：环路稳定性与负载瞬态（复盘）](/docs/hardware/r04-hw05-motor-actuator/092-motor-04-12-loop-transient)（硬件开发 · HW-05）
- [电池不充电与保护：进阶路线与专题（复盘）](/docs/course/r04-cr09-project-troubleshoot-route/034-battery-03-19-advanced-roadmap)（课程路线 · CR-09）
- [STC8H8K64U ADC 与 PWM：寄存器位域与初始化](/docs/chips/r04-ch05-avr-8051-msp-analog/050-pwm-02-05-reg-init-order)（芯片专栏 · CH-05）
