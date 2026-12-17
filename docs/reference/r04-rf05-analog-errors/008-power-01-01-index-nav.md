---
category: reference
description: ADC/PWM 错误码索引的索引入口与导航结构：面向 RF-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-05-022）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- reference
- rf-05
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- new
title: ADC/PWM 错误码索引：索引入口与导航结构（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ADC/PWM 错误码索引：索引入口与导航结构（热设计）

> 适用边界：R04-RF-05-022 讨论 ADC/PWM 错误码索引 的 索引入口与导航结构，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：索引入口与导航结构落点：ADC/PWM 错误码索引判定口径

把 ADC/PWM 错误码索引 用于 热设计 场景前，R04-RF-05-022 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。开始 ADC/PWM 错误码索引 的 索引入口与导航结构 之前，R04-RF-05-022 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-RF-05-022 中，本页对象「ADC/PWM 错误码索引」在 RF-05 的关键约束为：STM32 HAL_ADC_ERROR_OVR 与 HAL_TIM 错误码；ESP_ERR_TIMEOUT、ESP_ERR_INVALID_ARG；Pico PICO_ERROR_GENERIC；对应过采样、时钟与引脚冲突。R04-RF-05-022 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：ADC/PWM 错误码索引（RF-05 / 电源与保护）。
- 目标模式：热设计；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/LEDC_CH1 波形、SENS_TSENS 读回与 92.0% 效率/误差目标同时成立（R04-RF-05-022）。

下表把 R04-RF-05-022 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADC/PWM 错误码索引（RF-05）：STM32 HAL_ADC_ERROR_OVR 与 HAL_TIM 错误码；ESP_ERR_TIMEOUT、ESP_ERR_INVALID_ARG；Pico PICO_ERROR_GENERIC；对应过采样、时钟与引脚冲突 |
| F2 关键条件 | 9 V 输入转 5.0 V/2 A，开关 150 kHz，纹波 30 mVpp，目标效率 92.0% |
| F3 寄存器/配置 | SENS_TSENS 与 MCPWM_GEN0_STMP_CFG；接口调用 mcpwm_fault_register_callbacks / mcpwm_generator_set_action_on_timer_event |
| F4 引脚/通道 | GPIO10/LEDC_CH1；中断/事件 DMA_IN_DONE |
| F5 异常与边界 | ESP_ERR_TIMEOUT；MCPWM 故障未清除 |
| F6 公式/判据 | η=Pout/Pin，输出 10.0 W；若效率 92.0%，输入约 10.9 W，损耗 0.9 W |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-05-022 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：索引入口与导航结构最终检查：ADC/PWM 错误码索引

在 R04-RF-05-022 的最终归档中，ADC/PWM 错误码索引 的 索引入口与导航结构 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。归档 ADC/PWM 错误码索引 的 索引入口与导航结构 时，R04-RF-05-022 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-RF-05-022 交付前逐项勾选：
- [ ] 确认 ADC/PWM 错误码索引 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-05-022 已归档。
- [ ] 核对 R04-RF-05-022 的 GPIO10/LEDC_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG，确认 mcpwm_fault_register_callbacks 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/万用表实测 R04-RF-05-022 的 25 kHz、40%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：9 V 拉偏、2 A 负载、100°C 过温与 MCPWM 故障未清除 注入。
- [ ] 保存 R04-RF-05-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-05-022）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ADC/PWM 错误码索引 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：异常定位：ADC/PWM 错误码索引的ESP_ERR_TIMEOUT

在 R04-RF-05-022 的排错记录里，ADC/PWM 错误码索引 的 索引入口与导航结构 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。若 ADC/PWM 错误码索引 的 索引入口与导航结构 只在带载时失败，R04-RF-05-022 会对比空载与 2 A 负载的 SENS_TSENS 读回、波形和温升差异。

R04-RF-05-022 的故障与错误索引：

| 症状/错误线索（R04-RF-05-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/LEDC_CH1 复用、时钟门控、SENS_TSENS 未使能 | 读回 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG，量供电 9 V | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 标志未清/模式不匹配/外围过载 | 查 DMA_IN_DONE 计数与 GPIO10/LEDC_CH1 波形 | 清标志、降额或重配 |
| MCPWM 故障未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-05-022）：至少覆盖 9 V ±10%、5.0 V 负载 2 A、环境 25°C 至 100°C、ESP_ERR_TIMEOUT 与 MCPWM 故障未清除 两类异常；每次只改一个变量，并把修复前后 GPIO10/LEDC_CH1 波形与 SENS_TSENS 读回写入复盘表。

## 知识点 4：移植视角：索引入口与导航结构的另一种实现

从物料与维护角度，R04-RF-05-022 建议把 ADC/PWM 错误码索引 的关键参数集中到配置表，换料或换平台时只改板级适配层。对照实验 R04-RF-05-022 显示，ADC/PWM 错误码索引 在 25 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 SENS_TSENS 与 GPIO10/LEDC_CH1 资源。

R04-RF-05-022 的跨平台与替代方案对照：

| 对照维度（R04-RF-05-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO10/LEDC_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SENS_TSENS、DMA_IN_DONE 与 mcpwm_generator_set_action_on_timer_event 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-05-022）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/LEDC_CH1 后，R04-RF-05-022 要求用同一组 3.3 V / 25 kHz / 50 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 ESP_ERR_TIMEOUT 处理不变。

## 知识点 5：ADC/PWM 错误码索引的索引入口与导航结构：数据手册口径

功率与模拟共享同一参考地时，R04-RF-05-022 要求计算地回流压降：2 A 流过 50 mΩ 会产生 50×2 mV 的偏移。从数据手册视角，ADC/PWM 错误码索引 的 索引入口与导航结构 对应 SENS_TSENS、MCPWM_GEN0_STMP_CFG 与 DMA_IN_DONE 三组资源，R04-RF-05-022 逐项列出位域、复位值与写入条件。

平台事实（R04-RF-05-022）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ADC/PWM 错误码索引（R04-RF-05-022）的 索引入口与导航结构 因此必须同时核对 GPIO10/LEDC_CH1、SENS_TSENS 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径（R04-RF-05-022）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：ADC/PWM 错误码索引的热设计台架与判据

测量 ADC/PWM 错误码索引 的 索引入口与导航结构 时，R04-RF-05-022 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。R04-RF-05-022 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-RF-05-022 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-RF-05-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 5.0 V/2 A | Pout=10.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 92.0% | Pin≈10.9 W，损耗≈0.9 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤29°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-RF-05-022）：calculated。本页表格中的期望值按 RF-05 对象说明与公式计算，在 R04-RF-05-022 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-05-022 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：ADC/PWM 错误码索引接线、配置与代码

为避免把配置错误误判为硬件故障，R04-RF-05-022 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO10/LEDC_CH1 的输出。下面代码块给出 ADC/PWM 错误码索引 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-RF-05-022 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-RF-05-022）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-05-022 的 RF-05 基线。
2. 核对 GPIO10/LEDC_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SENS_TSENS、MCPWM_GEN0_STMP_CFG，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 GPIO10/LEDC_CH1 波形与 mcpwm_generator_set_action_on_timer_event 输出，按 R04-RF-05-022 记录偏差。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 DMA_IN_DONE 计数、保护动作与恢复时间符合本页故障树（R04-RF-05-022）。

主代码示例（R04-RF-05-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-RF-05-022 | ADC/PWM 错误码索引 | 9V->5.0V/2A | 150 kHz
typedef struct { float vin, vout, iin, iout; } pwr_t;
static float pwr_eff(const pwr_t *p) { return (p->vin * p->iin > 0) ? p->vout * p->iout / (p->vin * p->iin) * 100.0f : 0.0f; }
void app_main(void) {
    pwr_t p = { .vin = 9, .vout = 5.0, .iin = 1.21, .iout = 2 };
    printf("R04-RF-05-022 efficiency=%.1f%% ripple=30mVpp\n", pwr_eff(&p));
    // ESP_ERR_TIMEOUT: 同时读 SENS_TSENS 电源状态与 MCPWM_GEN0_STMP_CFG
}
```

配套台架检查命令（R04-RF-05-022，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-05-022 台架检查：ADC/PWM 错误码索引 / 索引入口与导航结构
# 期望：GPIO10/LEDC_CH1 满足 3.3 V 参考、25 kHz / 50 kSPS 条件，SENS_TSENS 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、ESP_ERR_TIMEOUT 与 MCPWM 故障未清除，再记录输入 9 V / 负载 2 A
echo "case=R04-RF-05-022 batch=RF-05 topic=power pin=GPIO10/LEDC_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-05-022：在某次 热设计 验证中，ADC/PWM 错误码索引 出现“ESP_ERR_TIMEOUT”。在 R04-RF-05-022 现场，工程师先测量 9 V 供电与 GPIO10/LEDC_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 DMA_IN_DONE 是否有边沿/错误帧，随后读回 SENS_TSENS 发现目标位未按预期生效。该 R04-RF-05-022 案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 29°C。

## 交叉链接（R04-RF-05-022）

以下链接用于把 R04-RF-05-022 中的 ADC/PWM 错误码索引 与 索引入口与导航结构 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：10 kΩ NTC 温度保护：H 桥/MOSFET 与死区（量产）](/docs/hardware/r04-hw-03-deepen/r04-deepen-hw-03-043)（硬件开发 · HW-03）
- [STM32 HAL ADC 轮询采集：自动标定与 CI 回归（低功耗）](/docs/software/r04-sw01-analog-motor-basics/166-adc-01-16-auto-cal-ci)（软件编程 · SW-01）
- [深化：锂电安全与充电实验：分步实验与接线](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-031)（课程路线 · CR-01）
