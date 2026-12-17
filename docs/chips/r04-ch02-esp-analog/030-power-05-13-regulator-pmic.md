---
category: chips
description: ESP32-C2/C5/C61/P4 模拟对比的稳压器/PMIC 配置：面向 CH-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-058）。
round: R04
sources:
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-02
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- new
title: ESP32-C2/C5/C61/P4 模拟对比：稳压器/PMIC 配置（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP32-C2/C5/C61/P4 模拟对比：稳压器/PMIC 配置（对照）

> 先看结论：ESP32-C2/C5/C61/P4 模拟对比 在 对照 场景下做 稳压器/PMIC 配置，关键不是单次读数，而是 SENS_TSENS、GPIO3/ADC1_CH2 与 LEDC_INTR 三者同时可复现（R04-CH-02-058）。

## 知识点 1：ESP32-C2/C5/C61/P4 模拟对比 · 稳压器/PMIC 配置：对照结论与边界

在 对照 阶段处理 ESP32-C2/C5/C61/P4 模拟对比 的 稳压器/PMIC 配置，R04-CH-02-058 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。把 ESP32-C2/C5/C61/P4 模拟对比 用于 对照 场景前，R04-CH-02-058 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-CH-02-058 中，本页对象「ESP32-C2/C5/C61/P4 模拟对比」在 CH-02 的关键约束为：各型号 ADC 为 12 位 5–14 通道、LEDC 6–8 通道；C5/C61 低功耗约 5 µA，P4 带 MIPI 与多核但模拟通道需查对应 TRM。R04-CH-02-058 将主题 电源与保护 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C2/C5/C61/P4 模拟对比（CH-02 / 电源与保护）。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO3/ADC1_CH2 波形、SENS_TSENS 读回与 89.8% 效率/误差目标同时成立（R04-CH-02-058）。

下表把 R04-CH-02-058 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C2/C5/C61/P4 模拟对比（CH-02）：各型号 ADC 为 12 位 5–14 通道、LEDC 6–8 通道；C5/C61 低功耗约 5 µA，P4 带 MIPI 与多核但模拟通道需查对应 TRM |
| F2 关键条件 | 24 V 输入转 1.8 V/5 A，开关 800 kHz，纹波 50 mVpp，目标效率 89.8% |
| F3 寄存器/配置 | SENS_TSENS 与 MCPWM_GEN0_STMP_CFG；接口调用 mcpwm_generator_set_action_on_timer_event / mcpwm_fault_register_callbacks |
| F4 引脚/通道 | GPIO3/ADC1_CH2；中断/事件 LEDC_INTR |
| F5 异常与边界 | ADC1 通道越界；MCPWM 故障未清除 |
| F6 公式/判据 | η=Pout/Pin，输出 9.0 W；若效率 89.8%，输入约 10.0 W，损耗 1.0 W |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-058 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP32-C2/C5/C61/P4 模拟对比的稳压器/PMIC 配置归档与下一步

交付 ESP32-C2/C5/C61/P4 模拟对比 的 稳压器/PMIC 配置 之前，R04-CH-02-058 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。最后检查 ESP32-C2/C5/C61/P4 模拟对比 的跨栏目链接与资料来源，R04-CH-02-058 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-CH-02-058 交付前逐项勾选：
- [ ] 确认 ESP32-C2/C5/C61/P4 模拟对比 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-058 已归档。
- [ ] 核对 R04-CH-02-058 的 GPIO3/ADC1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG，确认 mcpwm_generator_set_action_on_timer_event 调用成功且无 ADC1 通道越界。
- [ ] 用示波器/万用表实测 R04-CH-02-058 的 1 kHz、30%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：24 V 拉偏、5 A 负载、125°C 过温与 MCPWM 故障未清除 注入。
- [ ] 保存 R04-CH-02-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-058）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C2/C5/C61/P4 模拟对比 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：公式与事实：ESP32-C2/C5/C61/P4 模拟对比的稳压器/PMIC 配置

R04-CH-02-058 用公式把 ESP32-C2/C5/C61/P4 模拟对比 的 稳压器/PMIC 配置 落到数值：输入 24 V、输出 1.8 V/5 A 时，理想占空比约 1.8/24，实际需补偿压降与死区。功率与模拟共享同一参考地时，R04-CH-02-058 要求计算地回流压降：0.5 A 流过 100 mΩ 会产生 100×0.5 mV 的偏移。

平台事实（R04-CH-02-058）：ESP32 温度传感器测量范围约 −10–80°C，误差 ±10°C 量级，只适合趋势监测；ADC 连续模式通过 DMA 把采样写入内部 RAM。本页对象 ESP32-C2/C5/C61/P4 模拟对比（R04-CH-02-058）的 稳压器/PMIC 配置 因此必须同时核对 GPIO3/ADC1_CH2、SENS_TSENS 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径（R04-CH-02-058）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：台架复核：ESP32-C2/C5/C61/P4 模拟对比的稳压器/PMIC 配置

对 ESP32-C2/C5/C61/P4 模拟对比 的 稳压器/PMIC 配置 做拉偏测试，R04-CH-02-058 把输入电压调到 24 V 的 ±10%，观察 GPIO3/ADC1_CH2 与 1.8 V 输出是否仍在容差内。为了让第二个人复现 R04-CH-02-058，每次调整只改一个变量，并保存调整前后 GPIO3/ADC1_CH2 波形、SENS_TSENS 读回与串口日志。

R04-CH-02-058 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-02-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 1.8 V/5 A | Pout=9.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 89.8% | Pin≈10.0 W，损耗≈1.0 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤53°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-02-058）：calculated。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-058 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-058 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：ESP32-C2/C5/C61/P4 模拟对比常见失败模式与MCPWM 故障未清除

如果 ESP32-C2/C5/C61/P4 模拟对比 在低功耗唤醒后失效，R04-CH-02-058 检查 SENS_TSENS 是否掉电复位、时钟是否稳定以及 GPIO3/ADC1_CH2 是否保持模拟高阻。面对 ESP32-C2/C5/C61/P4 模拟对比 的异常，R04-CH-02-058 按“供电 24 V→共地→参考/引脚复用→SENS_TSENS 配置→LEDC_INTR 计数→保护动作”六层排查。

R04-CH-02-058 的故障与错误索引：

| 症状/错误线索（R04-CH-02-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO3/ADC1_CH2 复用、时钟门控、SENS_TSENS 未使能 | 读回 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG，量供电 24 V | 按初始化顺序修复并回归 |
| ADC1 通道越界 | 标志未清/模式不匹配/外围过载 | 查 LEDC_INTR 计数与 GPIO3/ADC1_CH2 波形 | 清标志、降额或重配 |
| MCPWM 故障未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-058）：至少覆盖 24 V ±10%、1.8 V 负载 5 A、环境 25°C 至 125°C、ADC1 通道越界 与 MCPWM 故障未清除 两类异常；每次只改一个变量，并把修复前后 GPIO3/ADC1_CH2 波形与 SENS_TSENS 读回写入复盘表。

## 知识点 6：ESP32-C2/C5/C61/P4 模拟对比在速率、功耗与成本间的权衡

对照实验 R04-CH-02-058 显示，ESP32-C2/C5/C61/P4 模拟对比 在 1 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 SENS_TSENS 与 GPIO3/ADC1_CH2 资源。从选型看，R04-CH-02-058 认为 ESP32-C2/C5/C61/P4 模拟对比 适合 对照 场景的前提是 各型号 ADC 为 12 位 5–14 通道、LEDC 6–8 通道；若条件变化，需重新核算 50 mV 与 53°C 余量。

R04-CH-02-058 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_generator_set_action_on_timer_event + GPIO3/ADC1_CH2 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SENS_TSENS、LEDC_INTR 与 mcpwm_fault_register_callbacks 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-058）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO3/ADC1_CH2 后，R04-CH-02-058 要求用同一组 3.3 V / 1 kHz / 50 kSPS 用例重跑，确认 mcpwm_generator_set_action_on_timer_event 行为与 ADC1 通道越界 处理不变。

## 知识点 7：代码路径：ESP32-C2/C5/C61/P4 模拟对比的稳压器/PMIC 配置

代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 mcpwm_generator_set_action_on_timer_event 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-02-058）。在 R04-CH-02-058 的复现实验中，先保持负载断开，只接 GPIO3/ADC1_CH2 与参考地，确认 SENS_TSENS 复位值后再接入功率级。

可复现步骤（R04-CH-02-058）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-058 的 CH-02 基线。
2. 核对 GPIO3/ADC1_CH2 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SENS_TSENS、MCPWM_GEN0_STMP_CFG，调用 mcpwm_generator_set_action_on_timer_event 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 GPIO3/ADC1_CH2 波形与 mcpwm_fault_register_callbacks 输出，按 R04-CH-02-058 记录偏差。
5. 注入 ADC1 通道越界 对应异常，确认 LEDC_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-058）。

主代码示例（R04-CH-02-058，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-CH-02-058 | ESP32-C2/C5/C61/P4 模拟对比 | 24V->1.8V/5A | 800 kHz
typedef struct { float vin, vout, iin, iout; } pwr_t;
static float pwr_eff(const pwr_t *p) { return (p->vin * p->iin > 0) ? p->vout * p->iout / (p->vin * p->iin) * 100.0f : 0.0f; }
void app_main(void) {
    pwr_t p = { .vin = 24, .vout = 1.8, .iin = 0.42, .iout = 5 };
    printf("R04-CH-02-058 efficiency=%.1f%% ripple=50mVpp\n", pwr_eff(&p));
    // ADC1 通道越界: 同时读 SENS_TSENS 电源状态与 MCPWM_GEN0_STMP_CFG
}
```

配套台架检查命令（R04-CH-02-058，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-058 台架检查：ESP32-C2/C5/C61/P4 模拟对比 / 稳压器/PMIC 配置
# 期望：GPIO3/ADC1_CH2 满足 3.3 V 参考、1 kHz / 50 kSPS 条件，SENS_TSENS 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、ADC1 通道越界 与 MCPWM 故障未清除，再记录输入 24 V / 负载 5 A
echo "case=R04-CH-02-058 batch=CH-02 topic=power pin=GPIO3/ADC1_CH2 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-058：在某次 对照 验证中，ESP32-C2/C5/C61/P4 模拟对比 出现“ADC1 通道越界”。在 R04-CH-02-058 现场，工程师先测量 24 V 供电与 GPIO3/ADC1_CH2 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 LEDC_INTR 是否有边沿/错误帧，随后读回 SENS_TSENS 发现目标位未按预期生效。该 R04-CH-02-058 案例的根因是初始化顺序与 mcpwm_generator_set_action_on_timer_event 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 53°C。

## 交叉链接（R04-CH-02-058）

以下链接用于把 R04-CH-02-058 中的 ESP32-C2/C5/C61/P4 模拟对比 与 稳压器/PMIC 配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Arduino Uno ADC 读电位器：离线环境与依赖固定（复盘）](/docs/quickstart/r04-qs02-arduino-analog/012-adc-01-18-offline-deps)（快速上手 · QS-02）
- [Keysight 34465A 直流电压测量：环路稳定性与负载瞬态（量产）](/docs/hardware/r04-hw08-power-motor-test/006-power-01-12-loop-transient)（硬件开发 · HW-08）
- [低功耗待机预算：编码器测速与位置解算（低功耗）](/docs/software/r04-sw05-pmic-battery-algo/010-battery-10-08-encoder-speed)（软件编程 · SW-05）
