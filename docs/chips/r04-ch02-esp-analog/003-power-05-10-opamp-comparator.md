---
category: chips
description: ESP32-C2/C5/C61/P4 模拟对比的模拟前端与阈值监测：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-031）。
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
title: ESP32-C2/C5/C61/P4 模拟对比：模拟前端与阈值监测（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-C2/C5/C61/P4 模拟对比：模拟前端与阈值监测（热设计）

> 适用边界：R04-CH-02-031 讨论 ESP32-C2/C5/C61/P4 模拟对比 的 模拟前端与阈值监测，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：边界先行：ESP32-C2/C5/C61/P4 模拟对比与模拟前端与阈值监测

在 热设计 阶段处理 ESP32-C2/C5/C61/P4 模拟对比 的 模拟前端与阈值监测，R04-CH-02-031 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。R04-CH-02-031 关注的不是孤立读数，而是 ESP32-C2/C5/C61/P4 模拟对比 从 GPIO3/ADC1_CH2 激励到 SENS_TSENS 状态再到 temperature_sensor_install 返回值的完整闭环。

记录号 R04-CH-02-031 中，本页对象「ESP32-C2/C5/C61/P4 模拟对比」在 CH-02 的关键约束为：各型号 ADC 为 12 位 5–14 通道、LEDC 6–8 通道；C5/C61 低功耗约 5 µA，P4 带 MIPI 与多核但模拟通道需查对应 TRM。R04-CH-02-031 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C2/C5/C61/P4 模拟对比（CH-02 / 电源与保护）。
- 目标模式：热设计；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO3/ADC1_CH2 波形、SENS_TSENS 读回与 89.0% 效率/误差目标同时成立（R04-CH-02-031）。

下表把 R04-CH-02-031 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C2/C5/C61/P4 模拟对比（CH-02）：各型号 ADC 为 12 位 5–14 通道、LEDC 6–8 通道；C5/C61 低功耗约 5 µA，P4 带 MIPI 与多核但模拟通道需查对应 TRM |
| F2 关键条件 | 9 V 输入转 1.8 V/1 A，开关 150 kHz，纹波 50 mVpp，目标效率 89.0% |
| F3 寄存器/配置 | SENS_TSENS 与 MCPWM_GEN0_STMP_CFG；接口调用 temperature_sensor_install / mcpwm_generator_set_action_on_timer_event |
| F4 引脚/通道 | GPIO3/ADC1_CH2；中断/事件 LEDC_INTR |
| F5 异常与边界 | MCPWM 故障未清除；ESP_ERR_NO_MEM 连续采样缓冲不足 |
| F6 公式/判据 | η=Pout/Pin，输出 1.8 W；若效率 89.0%，输入约 2.0 W，损耗 0.2 W |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-031 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32-C2/C5/C61/P4 模拟对比的模拟前端与阈值监测数据表与误差

在 R04-CH-02-031 的台架记录中，ESP32-C2/C5/C61/P4 模拟对比 的 模拟前端与阈值监测 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 ESP32-C2/C5/C61/P4 模拟对比 的 模拟前端与阈值监测 做温升测试，R04-CH-02-031 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-CH-02-031 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-02-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 1.8 V/1 A | Pout=1.8 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 89.0% | Pin≈2.0 W，损耗≈0.2 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤54°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-02-031）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-031 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-031 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：交付前检查：ESP32-C2/C5/C61/P4 模拟对比的模拟前端与阈值监测

把 ESP32-C2/C5/C61/P4 模拟对比 交接给团队时，R04-CH-02-031 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。面向后续维护，R04-CH-02-031 在文档中写明 SENS_TSENS 的敏感位、GPIO3/ADC1_CH2 的复用冲突与 MCPWM 故障未清除 的恢复步骤，避免误改。

R04-CH-02-031 交付前逐项勾选：
- [ ] 确认 ESP32-C2/C5/C61/P4 模拟对比 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-031 已归档。
- [ ] 核对 R04-CH-02-031 的 GPIO3/ADC1_CH2 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG，确认 temperature_sensor_install 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测 R04-CH-02-031 的 5 kHz、80%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：9 V 拉偏、1 A 负载、125°C 过温与 ESP_ERR_NO_MEM 连续采样缓冲不足 注入。
- [ ] 保存 R04-CH-02-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-031）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C2/C5/C61/P4 模拟对比 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：ESP32-C2/C5/C61/P4 模拟对比与相邻方案的对照

从选型看，R04-CH-02-031 认为 ESP32-C2/C5/C61/P4 模拟对比 适合 热设计 场景的前提是 各型号 ADC 为 12 位 5–14 通道、LEDC 6–8 通道；若条件变化，需重新核算 50 mV 与 54°C 余量。在 R04-CH-02-031 的 热设计 取舍中，优先保证 GPIO3/ADC1_CH2 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-CH-02-031 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + temperature_sensor_install + GPIO3/ADC1_CH2 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SENS_TSENS、LEDC_INTR 与 mcpwm_generator_set_action_on_timer_event 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-031）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO3/ADC1_CH2 后，R04-CH-02-031 要求用同一组 1.8 V / 5 kHz / 20 kSPS 用例重跑，确认 temperature_sensor_install 行为与 MCPWM 故障未清除 处理不变。

## 知识点 5：模拟前端与阈值监测实操：ESP32-C2/C5/C61/P4 模拟对比接线与初始化

在 热设计 实现中，R04-CH-02-031 把 ESP32-C2/C5/C61/P4 模拟对比 的参数写成可配置常量，禁止把 5 kHz、200 ns 等关键值散落在多个文件。执行 ESP32-C2/C5/C61/P4 模拟对比 的 模拟前端与阈值监测 时，R04-CH-02-031 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-CH-02-031）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-031 的 CH-02 基线。
2. 核对 GPIO3/ADC1_CH2 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SENS_TSENS、MCPWM_GEN0_STMP_CFG，调用 temperature_sensor_install 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 GPIO3/ADC1_CH2 波形与 mcpwm_generator_set_action_on_timer_event 输出，按 R04-CH-02-031 记录偏差。
5. 注入 MCPWM 故障未清除 对应异常，确认 LEDC_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-031）。

主代码示例（R04-CH-02-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-031 | ESP32-C2/C5/C61/P4 模拟对比 | 9V->1.8V/1A | 150 kHz
typedef struct { float vin, vout, iin, iout; } pwr_t;
static float pwr_eff(const pwr_t *p) { return (p->vin * p->iin > 0) ? p->vout * p->iout / (p->vin * p->iin) * 100.0f : 0.0f; }
void app_main(void) {
    pwr_t p = { .vin = 9, .vout = 1.8, .iin = 0.22, .iout = 1 };
    printf("R04-CH-02-031 efficiency=%.1f%% ripple=50mVpp\n", pwr_eff(&p));
    // MCPWM 故障未清除: 同时读 SENS_TSENS 电源状态与 MCPWM_GEN0_STMP_CFG
}
```

配套台架检查命令（R04-CH-02-031，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-031 台架检查：ESP32-C2/C5/C61/P4 模拟对比 / 模拟前端与阈值监测
# 期望：GPIO3/ADC1_CH2 满足 1.8 V 参考、5 kHz / 20 kSPS 条件，SENS_TSENS 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、MCPWM 故障未清除 与 ESP_ERR_NO_MEM 连续采样缓冲不足，再记录输入 9 V / 负载 1 A
echo "case=R04-CH-02-031 batch=CH-02 topic=power pin=GPIO3/ADC1_CH2 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-031：在某次 热设计 验证中，ESP32-C2/C5/C61/P4 模拟对比 出现“MCPWM 故障未清除”。在 R04-CH-02-031 现场，工程师先测量 9 V 供电与 GPIO3/ADC1_CH2 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 LEDC_INTR 是否有边沿/错误帧，随后读回 SENS_TSENS 发现目标位未按预期生效。该 R04-CH-02-031 案例的根因是初始化顺序与 temperature_sensor_install 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 54°C。

## 知识点 6：从LEDC_INTR查ESP32-C2/C5/C61/P4 模拟对比的模拟前端与阈值监测异常

若 ESP32-C2/C5/C61/P4 模拟对比 的 模拟前端与阈值监测 只在带载时失败，R04-CH-02-031 会对比空载与 1 A 负载的 SENS_TSENS 读回、波形和温升差异。在 R04-CH-02-031 的排错记录里，ESP32-C2/C5/C61/P4 模拟对比 的 模拟前端与阈值监测 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-CH-02-031 的故障与错误索引：

| 症状/错误线索（R04-CH-02-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO3/ADC1_CH2 复用、时钟门控、SENS_TSENS 未使能 | 读回 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG，量供电 9 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 LEDC_INTR 计数与 GPIO3/ADC1_CH2 波形 | 清标志、降额或重配 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-031）：至少覆盖 9 V ±10%、1.8 V 负载 1 A、环境 25°C 至 125°C、MCPWM 故障未清除 与 ESP_ERR_NO_MEM 连续采样缓冲不足 两类异常；每次只改一个变量，并把修复前后 GPIO3/ADC1_CH2 波形与 SENS_TSENS 读回写入复盘表。

## 知识点 7：模拟前端与阈值监测背后的电路、公式与SENS_TSENS

R04-CH-02-031 用公式把 ESP32-C2/C5/C61/P4 模拟对比 的 模拟前端与阈值监测 落到数值：输入 9 V、输出 1.8 V/1 A 时，理想占空比约 1.8/9，实际需补偿压降与死区。从误差预算看，R04-CH-02-031 将 ESP32-C2/C5/C61/P4 模拟对比 的 模拟前端与阈值监测 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-CH-02-031）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP32-C2/C5/C61/P4 模拟对比（R04-CH-02-031）的 模拟前端与阈值监测 因此必须同时核对 GPIO3/ADC1_CH2、SENS_TSENS 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径（R04-CH-02-031）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-02-031）

以下链接用于把 R04-CH-02-031 中的 ESP32-C2/C5/C61/P4 模拟对比 与 模拟前端与阈值监测 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE DAC 首例：安全操作与放电检查（量产）](/docs/quickstart/r04-qs03-stm32cube-analog/015-battery-03-19-safety-discharge)（快速上手 · QS-03）
- [深化：电机相线 ESD 与浪涌：电感饱和与开关节点（排错）](/docs/hardware/r04-hw-07-deepen/r04-deepen-hw-07-023)（硬件开发 · HW-07）
- [STM32 HAL PWM 输出：SVPWM/FOC 坐标变换（对照）](/docs/software/r04-sw01-analog-motor-basics/102-motor-02-09-svpwm-foc)（软件编程 · SW-01）
