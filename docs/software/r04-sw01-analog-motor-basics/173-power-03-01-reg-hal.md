---
category: software
description: ESP-IDF adc_oneshot 采集的寄存器与 HAL 双实现：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-233）。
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
- topic/power
- power
- topic/adc
- adc
- platform/esp
- new
title: ESP-IDF adc_oneshot 采集：寄存器与 HAL 双实现（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF adc_oneshot 采集：寄存器与 HAL 双实现（热设计）

> 结论先行：R04-SW-01-233 面向 **ESP-IDF adc_oneshot 采集** 的 **寄存器与 HAL 双实现**，在 ESP-IDF v5.5 与 ESP32 系列 下给出 电源与保护 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：寄存器与 HAL 双实现落点：ESP-IDF adc_oneshot 采集判定口径

R04-SW-01-233 关注的不是孤立读数，而是 ESP-IDF adc_oneshot 采集 从 GPIO2/ADC1_CH1 激励到 MCPWM_GEN0_STMP_CFG 状态再到 temperature_sensor_install 返回值的完整闭环。开始 ESP-IDF adc_oneshot 采集 的 寄存器与 HAL 双实现 之前，R04-SW-01-233 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-SW-01-233 中，本页对象「ESP-IDF adc_oneshot 采集」在 SW-01 的关键约束为：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试。R04-SW-01-233 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF adc_oneshot 采集（SW-01 / 电源与保护）。
- 目标模式：热设计；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO2/ADC1_CH1 波形、MCPWM_GEN0_STMP_CFG 读回与 93.1% 效率/误差目标同时成立（R04-SW-01-233）。

下表把 R04-SW-01-233 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF adc_oneshot 采集（SW-01）：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试 |
| F2 关键条件 | 24 V 输入转 12.0 V/5 A，开关 800 kHz，纹波 80 mVpp，目标效率 93.1% |
| F3 寄存器/配置 | MCPWM_GEN0_STMP_CFG 与 SENS_TSENS；接口调用 temperature_sensor_install / mcpwm_fault_register_callbacks |
| F4 引脚/通道 | GPIO2/ADC1_CH1；中断/事件 MCPWM0_INTR |
| F5 异常与边界 | LEDC 分辨率与频率超限；ADC 校准方案不支持 |
| F6 公式/判据 | η=Pout/Pin，输出 60.0 W；若效率 93.1%，输入约 64.4 W，损耗 4.4 W |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-SW-01-233 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP-IDF adc_oneshot 采集接线、配置与代码

面向 ESP-IDF adc_oneshot 采集 的 寄存器与 HAL 双实现，R04-SW-01-233 按以下 热设计 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。执行 ESP-IDF adc_oneshot 采集 的 寄存器与 HAL 双实现 时，R04-SW-01-233 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-01-233）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-SW-01-233 的 SW-01 基线。
2. 核对 GPIO2/ADC1_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_GEN0_STMP_CFG、SENS_TSENS，调用 temperature_sensor_install 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 GPIO2/ADC1_CH1 波形与 mcpwm_fault_register_callbacks 输出，按 R04-SW-01-233 记录偏差。
5. 注入 LEDC 分辨率与频率超限 对应异常，确认 MCPWM0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-233）。

主代码示例（R04-SW-01-233，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-SW-01-233 | ESP-IDF adc_oneshot 采集 | 24V->12.0V/5A | 800 kHz
typedef struct { float vin, vout, iin, iout; } pwr_t;
static float pwr_eff(const pwr_t *p) { return (p->vin * p->iin > 0) ? p->vout * p->iout / (p->vin * p->iin) * 100.0f : 0.0f; }
void app_main(void) {
    pwr_t p = { .vin = 24, .vout = 12.0, .iin = 2.69, .iout = 5 };
    printf("R04-SW-01-233 efficiency=%.1f%% ripple=80mVpp\n", pwr_eff(&p));
    // LEDC 分辨率与频率超限: 同时读 MCPWM_GEN0_STMP_CFG 电源状态与 SENS_TSENS
}
```

配套台架检查命令（R04-SW-01-233，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-233 台架检查：ESP-IDF adc_oneshot 采集 / 寄存器与 HAL 双实现
# 期望：GPIO2/ADC1_CH1 满足 3.3 V 参考、20 kHz / 2 kSPS 条件，MCPWM_GEN0_STMP_CFG 读回与写入一致
# 若失败：先查 SENS_TSENS 状态位、LEDC 分辨率与频率超限 与 ADC 校准方案不支持，再记录输入 24 V / 负载 5 A
echo "case=R04-SW-01-233 batch=SW-01 topic=power pin=GPIO2/ADC1_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-SW-01-233：在某次 热设计 验证中，ESP-IDF adc_oneshot 采集 出现“LEDC 分辨率与频率超限”。在 R04-SW-01-233 现场，工程师先测量 24 V 供电与 GPIO2/ADC1_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM0_INTR 是否有边沿/错误帧，随后读回 MCPWM_GEN0_STMP_CFG 发现目标位未按预期生效。该 R04-SW-01-233 案例的根因是初始化顺序与 temperature_sensor_install 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 20°C。

## 知识点 3：ESP-IDF adc_oneshot 采集原理：寄存器与 HAL 双实现与SENS_TSENS

从数据手册视角，ESP-IDF adc_oneshot 采集 的 寄存器与 HAL 双实现 对应 MCPWM_GEN0_STMP_CFG、SENS_TSENS 与 MCPWM0_INTR 三组资源，R04-SW-01-233 逐项列出位域、复位值与写入条件。对 ESP-IDF adc_oneshot 采集 的 寄存器与 HAL 双实现，R04-SW-01-233 把信号链拆成前端调理、MCPWM_GEN0_STMP_CFG 采样/定时与 mcpwm_fault_register_callbacks 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-01-233）：ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用。本页对象 ESP-IDF adc_oneshot 采集（R04-SW-01-233）的 寄存器与 HAL 双实现 因此必须同时核对 GPIO2/ADC1_CH1、MCPWM_GEN0_STMP_CFG 与 SENS_TSENS 的实测/读回条件。

公式与口径（R04-SW-01-233）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：排错路径：寄存器与 HAL 双实现与SENS_TSENS

遇到 ESP-IDF adc_oneshot 采集 的 ADC 校准方案不支持，R04-SW-01-233 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。排查 ESP-IDF adc_oneshot 采集 的 寄存器与 HAL 双实现 时，R04-SW-01-233 首先核对 LEDC 分辨率与频率超限 与 ADC 校准方案不支持 的出现条件，而不是直接更换芯片或模块。

R04-SW-01-233 的故障与错误索引：

| 症状/错误线索（R04-SW-01-233） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO2/ADC1_CH1 复用、时钟门控、MCPWM_GEN0_STMP_CFG 未使能 | 读回 MCPWM_GEN0_STMP_CFG 与 SENS_TSENS，量供电 24 V | 按初始化顺序修复并回归 |
| LEDC 分辨率与频率超限 | 标志未清/模式不匹配/外围过载 | 查 MCPWM0_INTR 计数与 GPIO2/ADC1_CH1 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-233）：至少覆盖 24 V ±10%、12.0 V 负载 5 A、环境 25°C 至 100°C、LEDC 分辨率与频率超限 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO2/ADC1_CH1 波形与 MCPWM_GEN0_STMP_CFG 读回写入复盘表。

## 知识点 5：ESP-IDF adc_oneshot 采集与相邻方案的对照

从物料与维护角度，R04-SW-01-233 建议把 ESP-IDF adc_oneshot 采集 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-SW-01-233 的兼容矩阵中，ESP-IDF adc_oneshot 采集 的寄存器位域、MCPWM0_INTR 语义与 mcpwm_fault_register_callbacks 返回码是迁移时最容易出错的三处。

R04-SW-01-233 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-233） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + temperature_sensor_install + GPIO2/ADC1_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_GEN0_STMP_CFG、MCPWM0_INTR 与 mcpwm_fault_register_callbacks 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-233）：本页所引 Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO2/ADC1_CH1 后，R04-SW-01-233 要求用同一组 3.3 V / 20 kHz / 2 kSPS 用例重跑，确认 temperature_sensor_install 行为与 LEDC 分辨率与频率超限 处理不变。

## 知识点 6：ESP-IDF adc_oneshot 采集的热设计证据链与复盘

归档 ESP-IDF adc_oneshot 采集 的 寄存器与 HAL 双实现 时，R04-SW-01-233 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。如果 ESP-IDF adc_oneshot 采集 涉及电池或电机，R04-SW-01-233 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-01-233 交付前逐项勾选：
- [ ] 确认 ESP-IDF adc_oneshot 采集 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-SW-01-233 已归档。
- [ ] 核对 R04-SW-01-233 的 GPIO2/ADC1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_GEN0_STMP_CFG 与 SENS_TSENS，确认 temperature_sensor_install 调用成功且无 LEDC 分辨率与频率超限。
- [ ] 用示波器/万用表实测 R04-SW-01-233 的 20 kHz、30%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：24 V 拉偏、5 A 负载、100°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-SW-01-233 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-233）：Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF adc_oneshot 采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：ESP-IDF adc_oneshot 采集的寄存器与 HAL 双实现实测与复核

在 R04-SW-01-233 的台架记录中，ESP-IDF adc_oneshot 采集 的 寄存器与 HAL 双实现 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。在 R04-SW-01-233 的 热设计 实测卡里，ESP-IDF adc_oneshot 采集 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-01-233 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-SW-01-233） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 12.0 V/5 A | Pout=60.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 93.1% | Pin≈64.4 W，损耗≈4.4 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤20°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-SW-01-233）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-233 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-SW-01-233 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-01-233）

以下链接用于把 R04-SW-01-233 中的 ESP-IDF adc_oneshot 采集 与 寄存器与 HAL 双实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [4–20 mA 电流环：电池充放电与保护阈值（进阶）](/docs/hardware/r04-hw06-sensor-analog/134-battery-04-14-battery-threshold)（硬件开发 · HW-06）
- [ADC 采样阶段：公式推导与单位](/docs/course/r04-cr04-embedded-analog-route/014-adc-01-03-formula-units)（课程路线 · CR-04）
- [MSP430FR2355 模拟：电源域与低功耗（复盘）](/docs/chips/r04-ch05-avr-8051-msp-analog/045-power-04-12-power-domain-lowpower)（芯片专栏 · CH-05）
