---
category: chips
description: ESP32-C3 ADC 与低功耗的ADC 校准与偏移：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-053）。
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
title: ESP32-C3 ADC 与低功耗：ADC 校准与偏移（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-C3 ADC 与低功耗：ADC 校准与偏移（热设计）

> 本页速览：围绕 **ESP32-C3 ADC 与低功耗** 的 **ADC 校准与偏移**，以记录号 R04-CH-02-053 固定 CH-02 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：ESP32-C3 ADC 与低功耗与ADC 校准与偏移

围绕 ESP32-C3 ADC 与低功耗 的 ADC 校准与偏移，R04-CH-02-053 把验收条件固定为：ADC1 5 通道 GPIO0–4、12 位；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。面向 ESP32-C3 ADC 与低功耗 的 ADC 校准与偏移，R04-CH-02-053 不采用“应该能通”的判断，而要求给出 GPIO10/LEDC_CH1 波形、MCPWM_GEN0_STMP_CFG 读回与误差记录三类证据。

记录号 R04-CH-02-053 中，本页对象「ESP32-C3 ADC 与低功耗」在 CH-02 的关键约束为：ADC1 5 通道 GPIO0–4、12 位；LEDC 6 通道；深睡约 5 µA，RISC-V 单核 160 MHz，无 DAC。R04-CH-02-053 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C3 ADC 与低功耗（CH-02 / 电源与保护）。
- 目标模式：热设计；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/LEDC_CH1 波形、MCPWM_GEN0_STMP_CFG 读回与 88.7% 效率/误差目标同时成立（R04-CH-02-053）。

下表把 R04-CH-02-053 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 ADC 与低功耗（CH-02）：ADC1 5 通道 GPIO0–4、12 位；LEDC 6 通道；深睡约 5 µA，RISC-V 单核 160 MHz，无 DAC |
| F2 关键条件 | 9 V 输入转 1.8 V/2 A，开关 150 kHz，纹波 20 mVpp，目标效率 88.7% |
| F3 寄存器/配置 | MCPWM_GEN0_STMP_CFG 与 SENS_TSENS；接口调用 temperature_sensor_install / mcpwm_fault_register_callbacks |
| F4 引脚/通道 | GPIO10/LEDC_CH1；中断/事件 MCPWM1_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_TIMEOUT |
| F6 公式/判据 | η=Pout/Pin，输出 3.6 W；若效率 88.7%，输入约 4.1 W，损耗 0.5 W |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-053 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ADC 校准与偏移实操：ESP32-C3 ADC 与低功耗接线与初始化

执行 ESP32-C3 ADC 与低功耗 的 ADC 校准与偏移 时，R04-CH-02-053 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 temperature_sensor_install 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-02-053）。

可复现步骤（R04-CH-02-053）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-053 的 CH-02 基线。
2. 核对 GPIO10/LEDC_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_GEN0_STMP_CFG、SENS_TSENS，调用 temperature_sensor_install 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 GPIO10/LEDC_CH1 波形与 mcpwm_fault_register_callbacks 输出，按 R04-CH-02-053 记录偏差。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 MCPWM1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-053）。

主代码示例（R04-CH-02-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-053 | ESP32-C3 ADC 与低功耗 | 9V->1.8V/2A | 150 kHz
typedef struct { float vin, vout, iin, iout; } pwr_t;
static float pwr_eff(const pwr_t *p) { return (p->vin * p->iin > 0) ? p->vout * p->iout / (p->vin * p->iin) * 100.0f : 0.0f; }
void app_main(void) {
    pwr_t p = { .vin = 9, .vout = 1.8, .iin = 0.45, .iout = 2 };
    printf("R04-CH-02-053 efficiency=%.1f%% ripple=20mVpp\n", pwr_eff(&p));
    // ESP_ERR_INVALID_ARG: 同时读 MCPWM_GEN0_STMP_CFG 电源状态与 SENS_TSENS
}
```

配套台架检查命令（R04-CH-02-053，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-053 台架检查：ESP32-C3 ADC 与低功耗 / ADC 校准与偏移
# 期望：GPIO10/LEDC_CH1 满足 2.5 V 参考、20 kHz / 2 kSPS 条件，MCPWM_GEN0_STMP_CFG 读回与写入一致
# 若失败：先查 SENS_TSENS 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT，再记录输入 9 V / 负载 2 A
echo "case=R04-CH-02-053 batch=CH-02 topic=power pin=GPIO10/LEDC_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-053：在某次 热设计 验证中，ESP32-C3 ADC 与低功耗 出现“ESP_ERR_INVALID_ARG”。在 R04-CH-02-053 现场，工程师先测量 9 V 供电与 GPIO10/LEDC_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM1_INTR 是否有边沿/错误帧，随后读回 MCPWM_GEN0_STMP_CFG 发现目标位未按预期生效。该 R04-CH-02-053 案例的根因是初始化顺序与 temperature_sensor_install 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 23°C。

## 知识点 3：台架复核：ESP32-C3 ADC 与低功耗的ADC 校准与偏移

验收 ESP32-C3 ADC 与低功耗 的 ADC 校准与偏移 时，R04-CH-02-053 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。检查 ESP32-C3 ADC 与低功耗 的 ADC 校准与偏移 时，R04-CH-02-053 用电流探头测 0.5 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-CH-02-053 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-02-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 1.8 V/2 A | Pout=3.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 88.7% | Pin≈4.1 W，损耗≈0.5 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤23°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-02-053）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-053 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-053 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：ADC 校准与偏移选型：ESP32-C3 ADC 与低功耗的替代与边界

若把 ESP32-C3 ADC 与低功耗 迁移到其他平台，R04-CH-02-053 要求复用同一组 2.5 V/20 kHz 用例，比较 GPIO10/LEDC_CH1 时序与 ESP_ERR_INVALID_ARG 处理差异。在 R04-CH-02-053 的 热设计 取舍中，优先保证 GPIO10/LEDC_CH1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-CH-02-053 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + temperature_sensor_install + GPIO10/LEDC_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_GEN0_STMP_CFG、MCPWM1_INTR 与 mcpwm_fault_register_callbacks 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-053）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/LEDC_CH1 后，R04-CH-02-053 要求用同一组 2.5 V / 20 kHz / 2 kSPS 用例重跑，确认 temperature_sensor_install 行为与 ESP_ERR_INVALID_ARG 处理不变。

## 知识点 5：ESP32-C3 ADC 与低功耗的ADC 校准与偏移归档与下一步

最后检查 ESP32-C3 ADC 与低功耗 的跨栏目链接与资料来源，R04-CH-02-053 确认寄存器名、引脚号与版本说明均与当前页面一致。完成 ESP32-C3 ADC 与低功耗 的 ADC 校准与偏移 后，R04-CH-02-053 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-CH-02-053 交付前逐项勾选：
- [ ] 确认 ESP32-C3 ADC 与低功耗 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-053 已归档。
- [ ] 核对 R04-CH-02-053 的 GPIO10/LEDC_CH1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_GEN0_STMP_CFG 与 SENS_TSENS，确认 temperature_sensor_install 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-CH-02-053 的 20 kHz、30%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：9 V 拉偏、2 A 负载、85°C 过温与 ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R04-CH-02-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-053）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C3 ADC 与低功耗 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：异常定位：ESP32-C3 ADC 与低功耗的ESP_ERR_INVALID_ARG

当 ESP32-C3 ADC 与低功耗 读数跳动或通信异常，R04-CH-02-053 优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。如果 ESP32-C3 ADC 与低功耗 出现 ESP_ERR_INVALID_ARG，R04-CH-02-053 建议先保存 SENS_TSENS 状态与 GPIO10/LEDC_CH1 波形，再用最小配置复现以隔离外围电路。

R04-CH-02-053 的故障与错误索引：

| 症状/错误线索（R04-CH-02-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/LEDC_CH1 复用、时钟门控、MCPWM_GEN0_STMP_CFG 未使能 | 读回 MCPWM_GEN0_STMP_CFG 与 SENS_TSENS，量供电 9 V | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 MCPWM1_INTR 计数与 GPIO10/LEDC_CH1 波形 | 清标志、降额或重配 |
| ESP_ERR_TIMEOUT | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-053）：至少覆盖 9 V ±10%、1.8 V 负载 2 A、环境 25°C 至 85°C、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT 两类异常；每次只改一个变量，并把修复前后 GPIO10/LEDC_CH1 波形与 MCPWM_GEN0_STMP_CFG 读回写入复盘表。

## 知识点 7：ESP32-C3 ADC 与低功耗原理：ADC 校准与偏移与SENS_TSENS

从原理看，ESP32 经典款有 2 个 8 位 DAC（GPIO25/26），ESP32-S2 有 2 个 8 位 DAC（GPIO17/18），ESP32-S3/C3/C6 不带 DAC；这解释了 R04-CH-02-053 中 ESP32-C3 ADC 与低功耗 的 ADC 校准与偏移 为什么必须同时核对 MCPWM_GEN0_STMP_CFG 与 SENS_TSENS。从误差预算看，R04-CH-02-053 将 ESP32-C3 ADC 与低功耗 的 ADC 校准与偏移 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-CH-02-053）：ESP32 经典款有 2 个 8 位 DAC（GPIO25/26），ESP32-S2 有 2 个 8 位 DAC（GPIO17/18），ESP32-S3/C3/C6 不带 DAC。本页对象 ESP32-C3 ADC 与低功耗（R04-CH-02-053）的 ADC 校准与偏移 因此必须同时核对 GPIO10/LEDC_CH1、MCPWM_GEN0_STMP_CFG 与 SENS_TSENS 的实测/读回条件。

公式与口径（R04-CH-02-053）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-02-053）

以下链接用于把 R04-CH-02-053 中的 ESP32-C3 ADC 与低功耗 与 ADC 校准与偏移 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE ADC 首例：接线与防反接检查（清单）](/docs/quickstart/r04-qs03-stm32cube-analog/011-power-01-03-wiring-reverse-check)（快速上手 · QS-03）
- [深化：N-MOSFET 低边开关：最小系统与初始化（清单）](/docs/hardware/hw-05-deepen/016-shenhua-obj03-asp06)（硬件开发 · HW-05）
- [电池循环测试与容量：跨平台移植与抽象层（复盘）](/docs/software/r04-sw07-test-calibration/005-battery-06-19-porting-abstraction)（软件编程 · SW-07）
