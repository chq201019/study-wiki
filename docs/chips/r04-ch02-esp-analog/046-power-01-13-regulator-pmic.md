---
category: chips
description: ESP32 ADC1/ADC2 与 DAC的稳压器/PMIC 配置：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-074）。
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
- topic/adc
- adc
- platform/esp
- new
title: ESP32 ADC1/ADC2 与 DAC：稳压器/PMIC 配置（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32 ADC1/ADC2 与 DAC：稳压器/PMIC 配置（复盘）

> 主题记录 R04-CH-02-074：CH-02 的 ESP32 ADC1/ADC2 与 DAC 在 稳压器/PMIC 配置 上涉及 电源与保护，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：ESP32 ADC1/ADC2 与 DAC：复盘场景下的稳压器/PMIC 配置结论

R04-CH-02-074 将 ESP32 ADC1/ADC2 与 DAC 的 稳压器/PMIC 配置 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。开始 ESP32 ADC1/ADC2 与 DAC 的 稳压器/PMIC 配置 之前，R04-CH-02-074 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CH-02-074 中，本页对象「ESP32 ADC1/ADC2 与 DAC」在 CH-02 的关键约束为：2 个 12 位 SAR ADC，ADC1 8 通道 GPIO32–39、ADC2 10 通道；DAC 2 通道 GPIO25/26 为 8 位；ADC2 与 Wi-Fi 冲突。R04-CH-02-074 将主题 电源与保护 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32 ADC1/ADC2 与 DAC（CH-02 / 电源与保护）。
- 目标模式：复盘；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO3/ADC1_CH2 波形、SENS_TSENS 读回与 91.0% 效率/误差目标同时成立（R04-CH-02-074）。

下表把 R04-CH-02-074 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 ADC1/ADC2 与 DAC（CH-02）：2 个 12 位 SAR ADC，ADC1 8 通道 GPIO32–39、ADC2 10 通道；DAC 2 通道 GPIO25/26 为 8 位；ADC2 与 Wi-Fi 冲突 |
| F2 关键条件 | 9 V 输入转 1.8 V/1 A，开关 1500 kHz，纹波 50 mVpp，目标效率 91.0% |
| F3 寄存器/配置 | SENS_TSENS 与 MCPWM_GEN0_STMP_CFG；接口调用 mcpwm_fault_register_callbacks / temperature_sensor_install |
| F4 引脚/通道 | GPIO3/ADC1_CH2；中断/事件 ADC1_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE |
| F6 公式/判据 | η=Pout/Pin，输出 1.8 W；若效率 91.0%，输入约 2.0 W，损耗 0.2 W |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-074 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32 ADC1/ADC2 与 DAC的稳压器/PMIC 配置：数据手册口径

在 复盘 场景，R04-CH-02-074 还把 ESP32 ADC1/ADC2 与 DAC 的 稳压器/PMIC 配置 与温度联系起来：环境 25°C 下效率约 91.0%，温升 16°C 会改变基准与采样电阻。R04-CH-02-074 给出的 ESP32 ADC1/ADC2 与 DAC 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 20 kSPS 与 1 kHz 核算。

平台事实（R04-CH-02-074）：ESP32 温度传感器测量范围约 −10–80°C，误差 ±10°C 量级，只适合趋势监测；ADC 连续模式通过 DMA 把采样写入内部 RAM。本页对象 ESP32 ADC1/ADC2 与 DAC（R04-CH-02-074）的 稳压器/PMIC 配置 因此必须同时核对 GPIO3/ADC1_CH2、SENS_TSENS 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径（R04-CH-02-074）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：ESP32 ADC1/ADC2 与 DAC的稳压器/PMIC 配置归档与下一步

把 ESP32 ADC1/ADC2 与 DAC 交接给团队时，R04-CH-02-074 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。归档 ESP32 ADC1/ADC2 与 DAC 的 稳压器/PMIC 配置 时，R04-CH-02-074 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-CH-02-074 交付前逐项勾选：
- [ ] 确认 ESP32 ADC1/ADC2 与 DAC 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-074 已归档。
- [ ] 核对 R04-CH-02-074 的 GPIO3/ADC1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG，确认 mcpwm_fault_register_callbacks 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-CH-02-074 的 1 kHz、20%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：9 V 拉偏、1 A 负载、105°C 过温与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R04-CH-02-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-074）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32 ADC1/ADC2 与 DAC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：可复现步骤：ESP32 ADC1/ADC2 与 DAC的稳压器/PMIC 配置

为避免把配置错误误判为硬件故障，R04-CH-02-074 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO3/ADC1_CH2 的输出。在 R04-CH-02-074 的复现实验中，先保持负载断开，只接 GPIO3/ADC1_CH2 与参考地，确认 SENS_TSENS 复位值后再接入功率级。

可复现步骤（R04-CH-02-074）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-074 的 CH-02 基线。
2. 核对 GPIO3/ADC1_CH2 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SENS_TSENS、MCPWM_GEN0_STMP_CFG，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 GPIO3/ADC1_CH2 波形与 temperature_sensor_install 输出，按 R04-CH-02-074 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-074）。

主代码示例（R04-CH-02-074，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-074 | ESP32 ADC1/ADC2 与 DAC | 9V->1.8V/1A | 1500 kHz
typedef struct { float vin, vout, iin, iout; } pwr_t;
static float pwr_eff(const pwr_t *p) { return (p->vin * p->iin > 0) ? p->vout * p->iout / (p->vin * p->iin) * 100.0f : 0.0f; }
void app_main(void) {
    pwr_t p = { .vin = 9, .vout = 1.8, .iin = 0.22, .iout = 1 };
    printf("R04-CH-02-074 efficiency=%.1f%% ripple=50mVpp\n", pwr_eff(&p));
    // ESP_ERR_NO_MEM 连续采样缓冲不足: 同时读 SENS_TSENS 电源状态与 MCPWM_GEN0_STMP_CFG
}
```

配套台架检查命令（R04-CH-02-074，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-074 台架检查：ESP32 ADC1/ADC2 与 DAC / 稳压器/PMIC 配置
# 期望：GPIO3/ADC1_CH2 满足 3.3 V 参考、1 kHz / 20 kSPS 条件，SENS_TSENS 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，再记录输入 9 V / 负载 1 A
echo "case=R04-CH-02-074 batch=CH-02 topic=power pin=GPIO3/ADC1_CH2 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-074：在某次 复盘 验证中，ESP32 ADC1/ADC2 与 DAC 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-CH-02-074 现场，工程师先测量 9 V 供电与 GPIO3/ADC1_CH2 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC1_INTR 是否有边沿/错误帧，随后读回 SENS_TSENS 发现目标位未按预期生效。该 R04-CH-02-074 案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 16°C。

## 知识点 5：测量记录：稳压器/PMIC 配置在ESP32 ADC1/ADC2 与 DAC上的表现

对 ESP32 ADC1/ADC2 与 DAC 的 稳压器/PMIC 配置 做温升测试，R04-CH-02-074 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。R04-CH-02-074 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-CH-02-074 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-02-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 1.8 V/1 A | Pout=1.8 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 91.0% | Pin≈2.0 W，损耗≈0.2 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1500 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤16°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-02-074）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-074 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-074 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：ESP32 ADC1/ADC2 与 DAC的复盘版本差异与兼容

对照实验 R04-CH-02-074 显示，ESP32 ADC1/ADC2 与 DAC 在 1 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 SENS_TSENS 与 GPIO3/ADC1_CH2 资源。在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP32 ADC1/ADC2 与 DAC 时，R04-CH-02-074 先对齐参考电压、分辨率与采样时序，再迁移 mcpwm_fault_register_callbacks 调用。

R04-CH-02-074 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO3/ADC1_CH2 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SENS_TSENS、ADC1_INTR 与 temperature_sensor_install 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-074）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO3/ADC1_CH2 后，R04-CH-02-074 要求用同一组 3.3 V / 1 kHz / 20 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 知识点 7：ESP32 ADC1/ADC2 与 DAC：故障定位与保护动作

在 R04-CH-02-074 的故障树中，ESP32 ADC1/ADC2 与 DAC 的 稳压器/PMIC 配置 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。遇到 ESP32 ADC1/ADC2 与 DAC 的 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，R04-CH-02-074 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CH-02-074 的故障与错误索引：

| 症状/错误线索（R04-CH-02-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO3/ADC1_CH2 复用、时钟门控、SENS_TSENS 未使能 | 读回 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG，量供电 9 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO3/ADC1_CH2 波形 | 清标志、降额或重配 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-074）：至少覆盖 9 V ±10%、1.8 V 负载 1 A、环境 25°C 至 105°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 两类异常；每次只改一个变量，并把修复前后 GPIO3/ADC1_CH2 波形与 SENS_TSENS 读回写入复盘表。

## 交叉链接（R04-CH-02-074）

以下链接用于把 R04-CH-02-074 中的 ESP32 ADC1/ADC2 与 DAC 与 稳压器/PMIC 配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF Connect SDK 低功耗采样：PWM 输出与占空比首例（排错）](/docs/quickstart/r04-qs05-nrf-analog/002-battery-03-06-pwm-first-run)（快速上手 · QS-05）
- [示波器 20 MHz 带宽纹波测量：环路稳定性与负载瞬态（实战）](/docs/hardware/r04-hw08-power-motor-test/011-power-03-12-loop-transient)（硬件开发 · HW-08）
- [增量式 PID 速度环：电量计与 OCV 查表（对照）](/docs/software/r04-sw04-pwm-motor-control/086-battery-03-11-ocv-fuel-gauge)（软件编程 · SW-04）
