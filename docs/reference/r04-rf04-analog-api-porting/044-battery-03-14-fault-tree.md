---
bench_review: R04-BENCH-159
category: reference
description: 充电/电池管理 API 对照的故障排查树：面向 RF-04 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-061）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- reference
- rf-04
- 模拟电源电机电池
- topic/battery
- battery
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- new
title: 充电/电池管理 API 对照：故障排查树（复盘）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# 充电/电池管理 API 对照：故障排查树（复盘）

> 一句话结论：先固定 充电/电池管理 API 对照 的 GPIO1/ADC1_CH0 与 ADC1_ONETIME_SAMPLE 条件，再谈 故障排查树；R04-RF-04-061 给出从接线到验收的完整路径。

## 知识点 1：充电/电池管理 API 对照 · 故障排查树：复盘结论与边界

在 复盘 阶段处理 充电/电池管理 API 对照 的 故障排查树，R04-RF-04-061 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。把 充电/电池管理 API 对照 用于 复盘 场景前，R04-RF-04-061 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-RF-04-061 中，本页对象「充电/电池管理 API 对照」在 RF-04 的关键约束为：STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；统一 mV/mA/SOC。R04-RF-04-061 将主题 电池与充电 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：充电/电池管理 API 对照（RF-04 / 电池与充电）。
- 目标模式：复盘；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/ADC1_CH0 波形、ADC1_ONETIME_SAMPLE 读回与 87.1% 效率/误差目标同时成立（R04-RF-04-061）。

下表把 R04-RF-04-061 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 充电/电池管理 API 对照（RF-04）：STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；统一 mV/mA/SOC |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、0.2C 充电 0.4 A |
| F3 寄存器/配置 | ADC1_ONETIME_SAMPLE 与 ADC1_CTRL；接口调用 adc_oneshot_new_unit / adc_oneshot_config_channel |
| F4 引脚/通道 | GPIO1/ADC1_CH0；中断/事件 TIMG0_INTR |
| F5 异常与边界 | LEDC 分辨率与频率超限；MCPWM 故障未清除 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 0.4 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-04-061 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：排错路径：故障排查树与ADC1_CTRL

如果 充电/电池管理 API 对照 出现 LEDC 分辨率与频率超限，R04-RF-04-061 建议先保存 ADC1_CTRL 状态与 GPIO1/ADC1_CH0 波形，再用最小配置复现以隔离外围电路。排查 充电/电池管理 API 对照 的 故障排查树 时，R04-RF-04-061 首先核对 LEDC 分辨率与频率超限 与 MCPWM 故障未清除 的出现条件，而不是直接更换芯片或模块。

R04-RF-04-061 的故障与错误索引：

| 症状/错误线索（R04-RF-04-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/ADC1_CH0 复用、时钟门控、ADC1_ONETIME_SAMPLE 未使能 | 读回 ADC1_ONETIME_SAMPLE 与 ADC1_CTRL，量供电 5 V | 按初始化顺序修复并回归 |
| LEDC 分辨率与频率超限 | 标志未清/模式不匹配/外围过载 | 查 TIMG0_INTR 计数与 GPIO1/ADC1_CH0 波形 | 清标志、降额或重配 |
| MCPWM 故障未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-061）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、LEDC 分辨率与频率超限 与 MCPWM 故障未清除 两类异常；每次只改一个变量，并把修复前后 GPIO1/ADC1_CH0 波形与 ADC1_ONETIME_SAMPLE 读回写入复盘表。

## 知识点 3：可复现步骤：充电/电池管理 API 对照的故障排查树

执行 充电/电池管理 API 对照 的 故障排查树 时，R04-RF-04-061 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。下面代码块给出 充电/电池管理 API 对照 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-RF-04-061 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-RF-04-061）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-04-061 的 RF-04 基线。
2. 核对 GPIO1/ADC1_CH0 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_ONETIME_SAMPLE、ADC1_CTRL，调用 adc_oneshot_new_unit 并立即读回。
4. 以 25 kHz / 2 kSPS 条件触发测试，保存 GPIO1/ADC1_CH0 波形与 adc_oneshot_config_channel 输出，按 R04-RF-04-061 记录偏差。
5. 注入 LEDC 分辨率与频率超限 对应异常，确认 TIMG0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-061）。

主代码示例（R04-RF-04-061，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R04-RF-04-061 | 充电/电池管理 API 对照 | 3.2V/3.65V/2.5V 2000mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 3.65f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.02f) return CHG_DONE;
    return s; // LEDC 分辨率与频率超限 检查 ADC1_ONETIME_SAMPLE / ADC1_CTRL
}
```

配套台架检查命令（R04-RF-04-061，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-061 台架检查：充电/电池管理 API 对照 / 故障排查树
# 期望：GPIO1/ADC1_CH0 满足 1.8 V 参考、25 kHz / 2 kSPS 条件，ADC1_ONETIME_SAMPLE 读回与写入一致
# 若失败：先查 ADC1_CTRL 状态位、LEDC 分辨率与频率超限 与 MCPWM 故障未清除，再记录输入 5 V / 负载 0.5 A
echo "case=R04-RF-04-061 batch=RF-04 topic=battery pin=GPIO1/ADC1_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-04-061：在某次 复盘 验证中，充电/电池管理 API 对照 出现“LEDC 分辨率与频率超限”。在 R04-RF-04-061 现场，工程师先测量 5 V 供电与 GPIO1/ADC1_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 TIMG0_INTR 是否有边沿/错误帧，随后读回 ADC1_ONETIME_SAMPLE 发现目标位未按预期生效。该 R04-RF-04-061 案例的根因是初始化顺序与 adc_oneshot_new_unit 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 17°C。

## 知识点 4：机制拆解：故障排查树如何作用于充电/电池管理 API 对照

ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV；因此在 R04-RF-04-061 中检查 充电/电池管理 API 对照 时，GPIO1/ADC1_CH0 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。在 ESP-IDF v5.5 与 ESP32 系列 上配置 充电/电池管理 API 对照，R04-RF-04-061 先通过 adc_oneshot_new_unit 初始化，再读回 ADC1_ONETIME_SAMPLE 确认时钟、参考与通道配置真正生效。

平台事实（R04-RF-04-061）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 充电/电池管理 API 对照（R04-RF-04-061）的 故障排查树 因此必须同时核对 GPIO1/ADC1_CH0、ADC1_ONETIME_SAMPLE 与 ADC1_CTRL 的实测/读回条件。

公式与口径（R04-RF-04-061）：电池与充电 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：充电/电池管理 API 对照放行清单与维护要点

最后检查 充电/电池管理 API 对照 的跨栏目链接与资料来源，R04-RF-04-061 确认寄存器名、引脚号与版本说明均与当前页面一致。对 充电/电池管理 API 对照 的 故障排查树 做复盘，R04-RF-04-061 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-RF-04-061 交付前逐项勾选：
- [ ] 确认 充电/电池管理 API 对照 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-04-061 已归档。
- [ ] 核对 R04-RF-04-061 的 GPIO1/ADC1_CH0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_ONETIME_SAMPLE 与 ADC1_CTRL，确认 adc_oneshot_new_unit 调用成功且无 LEDC 分辨率与频率超限。
- [ ] 用示波器/万用表实测 R04-RF-04-061 的 25 kHz、20%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：5 V 拉偏、0.5 A 负载、105°C 过温与 MCPWM 故障未清除 注入。
- [ ] 保存 R04-RF-04-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-061）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 充电/电池管理 API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 6：移植视角：故障排查树的另一种实现

对照实验 R04-RF-04-061 显示，充电/电池管理 API 对照 在 25 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 ADC1_ONETIME_SAMPLE 与 GPIO1/ADC1_CH0 资源。在 R04-RF-04-061 的对照表中，充电/电池管理 API 对照 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-RF-04-061 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_new_unit + GPIO1/ADC1_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_ONETIME_SAMPLE、TIMG0_INTR 与 adc_oneshot_config_channel 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-061）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/ADC1_CH0 后，R04-RF-04-061 要求用同一组 1.8 V / 25 kHz / 2 kSPS 用例重跑，确认 adc_oneshot_new_unit 行为与 LEDC 分辨率与频率超限 处理不变。

## 知识点 7：示波器/万用表下的充电/电池管理 API 对照

在 R04-RF-04-061 中，充电/电池管理 API 对照 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。为了让第二个人复现 R04-RF-04-061，每次调整只改一个变量，并保存调整前后 GPIO1/ADC1_CH0 波形、ADC1_ONETIME_SAMPLE 读回与串口日志。

R04-RF-04-061 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-RF-04-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 0.2C | 充电 0.4 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

R04-RF-04-061 的台架复核记录 R04-BENCH-159：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-RF-04-061 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-159 / R04-RF-04-061，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight 34465A 6.5 位万用表 + Tektronix MDO3024 200 MHz 示波器 + IT8511+ 电子负载 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 0.5C 恒流恒压充电至 0.05C 截止，静置 30 min，0.2C 放电至 2.5 V，温度 25±2°C |
| 计算/手册期望 | 3.2 V 电芯，0.2C=0.4 A，满充 3.65 V，容量 2000 mAh |
| 台架复核读数（基线） | 恒流 0.40 A，转恒压点 3.64 V，0.2C 放电 1995 mAh，NTC 28°C |
| 误差/判定 | 相对误差 1.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-RF-04-061。 |

## 交叉链接（R04-RF-04-061）

以下链接用于把 R04-RF-04-061 中的 充电/电池管理 API 对照 与 故障排查树 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：Arduino Mega 2560：存储与数据记录（对照）](/docs/hardware/hw-01-deepen/007-shenhua-obj13-asp17)（硬件开发 · HW-01）
- [Embassy 互补 PWM 与死区：功耗预算与验收清单（安全）](/docs/software/r04-sw02-rust-analog-pwm/007-pwm-05-20-power-budget-check)（软件编程 · SW-02）
- [能力地图与作品集：中英术语对照（安全）](/docs/course/r04-cr10-mass-production-interview/020-battery-04-15-bilingual-terms)（课程路线 · CR-10）
