---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/025-shenhua-obj10-asp16.md
deepened_in: 第2层R04
description: ESP32-C2/C5/C61/P4 模拟对比的电源域与低功耗：面向 CH-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-020）。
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
- extra_deepen
title: 深化：ESP32-C2/C5/C61/P4 模拟对比：电源域与低功耗（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：ESP32-C2/C5/C61/P4 模拟对比：电源域与低功耗（对照）

> 本页速览：围绕 **ESP32-C2/C5/C61/P4 模拟对比** 的 **电源域与低功耗**，以记录号 R04-CH-02-020 固定 CH-02 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：ESP32-C2/C5/C61/P4 模拟对比：对照场景下的电源域与低功耗结论

R04-CH-02-020 关注的不是孤立读数，而是 ESP32-C2/C5/C61/P4 模拟对比 从 GPIO2/ADC1_CH1 激励到 SENS_TSENS 状态再到 mcpwm_generator_set_action_on_timer_event 返回值的完整闭环。开始 ESP32-C2/C5/C61/P4 模拟对比 的 电源域与低功耗 之前，R04-CH-02-020 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CH-02-020 中，本页对象「ESP32-C2/C5/C61/P4 模拟对比」在 CH-02 的关键约束为：各型号 ADC 为 12 位 5–14 通道、LEDC 6–8 通道；C5/C61 低功耗约 5 µA，P4 带 MIPI 与多核但模拟通道需查对应 TRM。R04-CH-02-020 将主题 电源与保护 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C2/C5/C61/P4 模拟对比（CH-02 / 电源与保护）。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO2/ADC1_CH1 波形、SENS_TSENS 读回与 93.7% 效率/误差目标同时成立（R04-CH-02-020）。

下表把 R04-CH-02-020 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C2/C5/C61/P4 模拟对比（CH-02）：各型号 ADC 为 12 位 5–14 通道、LEDC 6–8 通道；C5/C61 低功耗约 5 µA，P4 带 MIPI 与多核但模拟通道需查对应 TRM |
| F2 关键条件 | 12 V 输入转 1.8 V/0.5 A，开关 500 kHz，纹波 20 mVpp，目标效率 93.7% |
| F3 寄存器/配置 | SENS_TSENS 与 MCPWM_GEN0_STMP_CFG；接口调用 mcpwm_generator_set_action_on_timer_event / temperature_sensor_install |
| F4 引脚/通道 | GPIO2/ADC1_CH1；中断/事件 LEDC_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE |
| F6 公式/判据 | η=Pout/Pin，输出 0.9 W；若效率 93.7%，输入约 1.0 W，损耗 0.1 W |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-020 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：异常定位：ESP32-C2/C5/C61/P4 模拟对比的ESP_ERR_TIMEOUT

在 R04-CH-02-020 中，ESP32-C2/C5/C61/P4 模拟对比 的 ESP_ERR_TIMEOUT 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。排查 ESP32-C2/C5/C61/P4 模拟对比 的 电源域与低功耗 时，R04-CH-02-020 首先核对 ESP_ERR_TIMEOUT 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 的出现条件，而不是直接更换芯片或模块。

R04-CH-02-020 的故障与错误索引：

| 症状/错误线索（R04-CH-02-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO2/ADC1_CH1 复用、时钟门控、SENS_TSENS 未使能 | 读回 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG，量供电 12 V | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 标志未清/模式不匹配/外围过载 | 查 LEDC_INTR 计数与 GPIO2/ADC1_CH1 波形 | 清标志、降额或重配 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-020）：至少覆盖 12 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 100°C、ESP_ERR_TIMEOUT 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 两类异常；每次只改一个变量，并把修复前后 GPIO2/ADC1_CH1 波形与 SENS_TSENS 读回写入复盘表。

## 知识点 3：电源域与低功耗背后的电路、公式与SENS_TSENS

ESP32 经典款有 2 个 8 位 DAC（GPIO25/26），ESP32-S2 有 2 个 8 位 DAC（GPIO17/18），ESP32-S3/C3/C6 不带 DAC；因此在 R04-CH-02-020 中检查 ESP32-C2/C5/C61/P4 模拟对比 时，GPIO2/ADC1_CH1 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。从原理看，ESP32 经典款有 2 个 8 位 DAC（GPIO25/26），ESP32-S2 有 2 个 8 位 DAC（GPIO17/18），ESP32-S3/C3/C6 不带 DAC；这解释了 R04-CH-02-020 中 ESP32-C2/C5/C61/P4 模拟对比 的 电源域与低功耗 为什么必须同时核对 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG。

平台事实（R04-CH-02-020）：ESP32 经典款有 2 个 8 位 DAC（GPIO25/26），ESP32-S2 有 2 个 8 位 DAC（GPIO17/18），ESP32-S3/C3/C6 不带 DAC。本页对象 ESP32-C2/C5/C61/P4 模拟对比（R04-CH-02-020）的 电源域与低功耗 因此必须同时核对 GPIO2/ADC1_CH1、SENS_TSENS 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径（R04-CH-02-020）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：ESP32-C2/C5/C61/P4 模拟对比接线、配置与代码

在 对照 实现中，R04-CH-02-020 把 ESP32-C2/C5/C61/P4 模拟对比 的参数写成可配置常量，禁止把 10 kHz、1000 ns 等关键值散落在多个文件。为避免把配置错误误判为硬件故障，R04-CH-02-020 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO2/ADC1_CH1 的输出。

可复现步骤（R04-CH-02-020）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-020 的 CH-02 基线。
2. 核对 GPIO2/ADC1_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SENS_TSENS、MCPWM_GEN0_STMP_CFG，调用 mcpwm_generator_set_action_on_timer_event 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 GPIO2/ADC1_CH1 波形与 temperature_sensor_install 输出，按 R04-CH-02-020 记录偏差。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 LEDC_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-020）。

主代码示例（R04-CH-02-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-CH-02-020 | ESP32-C2/C5/C61/P4 模拟对比 | 12V->1.8V/0.5A | 500 kHz
typedef struct { float vin, vout, iin, iout; } pwr_t;
static float pwr_eff(const pwr_t *p) { return (p->vin * p->iin > 0) ? p->vout * p->iout / (p->vin * p->iin) * 100.0f : 0.0f; }
void app_main(void) {
    pwr_t p = { .vin = 12, .vout = 1.8, .iin = 0.08, .iout = 0.5 };
    printf("R04-CH-02-020 efficiency=%.1f%% ripple=20mVpp\n", pwr_eff(&p));
    // ESP_ERR_TIMEOUT: 同时读 SENS_TSENS 电源状态与 MCPWM_GEN0_STMP_CFG
}
```

配套台架检查命令（R04-CH-02-020，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-020 台架检查：ESP32-C2/C5/C61/P4 模拟对比 / 电源域与低功耗
# 期望：GPIO2/ADC1_CH1 满足 5.0 V 参考、10 kHz / 1 kSPS 条件，SENS_TSENS 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、ESP_ERR_TIMEOUT 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，再记录输入 12 V / 负载 0.5 A
echo "case=R04-CH-02-020 batch=CH-02 topic=power pin=GPIO2/ADC1_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-020：在某次 对照 验证中，ESP32-C2/C5/C61/P4 模拟对比 出现“ESP_ERR_TIMEOUT”。在 R04-CH-02-020 现场，工程师先测量 12 V 供电与 GPIO2/ADC1_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 LEDC_INTR 是否有边沿/错误帧，随后读回 SENS_TSENS 发现目标位未按预期生效。该 R04-CH-02-020 案例的根因是初始化顺序与 mcpwm_generator_set_action_on_timer_event 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 19°C。

## 知识点 5：交付前检查：ESP32-C2/C5/C61/P4 模拟对比的电源域与低功耗

量产前复核 ESP32-C2/C5/C61/P4 模拟对比，R04-CH-02-020 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。在 R04-CH-02-020 的 sign-off 清单里，任何未解释的 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-CH-02-020 交付前逐项勾选：
- [ ] 确认 ESP32-C2/C5/C61/P4 模拟对比 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-020 已归档。
- [ ] 核对 R04-CH-02-020 的 GPIO2/ADC1_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG，确认 mcpwm_generator_set_action_on_timer_event 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/万用表实测 R04-CH-02-020 的 10 kHz、30%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：12 V 拉偏、0.5 A 负载、100°C 过温与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R04-CH-02-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-020）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C2/C5/C61/P4 模拟对比 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：ESP32-C2/C5/C61/P4 模拟对比跨平台对照与选型

在 R04-CH-02-020 的对照表中，ESP32-C2/C5/C61/P4 模拟对比 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 R04-CH-02-020 的兼容矩阵中，ESP32-C2/C5/C61/P4 模拟对比 的寄存器位域、LEDC_INTR 语义与 temperature_sensor_install 返回码是迁移时最容易出错的三处。

R04-CH-02-020 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_generator_set_action_on_timer_event + GPIO2/ADC1_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SENS_TSENS、LEDC_INTR 与 temperature_sensor_install 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-020）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO2/ADC1_CH1 后，R04-CH-02-020 要求用同一组 5.0 V / 10 kHz / 1 kSPS 用例重跑，确认 mcpwm_generator_set_action_on_timer_event 行为与 ESP_ERR_TIMEOUT 处理不变。

## 知识点 7：ESP32-C2/C5/C61/P4 模拟对比的电源域与低功耗实测与复核

对 ESP32-C2/C5/C61/P4 模拟对比 的效率测试，R04-CH-02-020 以 η=Pout/Pin 计算：输入 12 V、输出 1.8 V/0.5 A 时，目标效率不低于 93.7%。在 R04-CH-02-020 的复核表中，ESP32-C2/C5/C61/P4 模拟对比 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-CH-02-020 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-02-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 1.8 V/0.5 A | Pout=0.9 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 93.7% | Pin≈1.0 W，损耗≈0.1 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤19°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-02-020）：calculated。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-020 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-020 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-02-020）

以下链接用于把 R04-CH-02-020 中的 ESP32-C2/C5/C61/P4 模拟对比 与 电源域与低功耗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE PWM 首例：多平台迁移对照（复盘）](/docs/quickstart/r04-qs03-stm32cube-analog/043-pwm-02-17-multi-platform-port)（快速上手 · QS-03）
- [EG2133 半桥驱动器：环路稳定性与负载瞬态（复盘）](/docs/hardware/r04-hw05-motor-actuator/092-motor-04-12-loop-transient)（硬件开发 · HW-05）
- [Rust 类型状态电机配置：PWM 占空比与死区配置（复盘）](/docs/software/r04-sw02-rust-analog-pwm/015-motor-07-06-pwm-deadtime)（软件编程 · SW-02）
- 原页互链：[深化：ESP32-P4：安全特性与读保护（复盘）](/docs/chips/ch-02-deepen/025-shenhua-obj10-asp16)（同栏目基础页，R04 独立深化对应原页）
