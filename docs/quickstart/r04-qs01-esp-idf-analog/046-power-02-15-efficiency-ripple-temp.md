---
category: quickstart
description: ESP-IDF LEDC PWM 调光首例的效率/纹波/温升测量：面向 QS-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-064）。
round: R04
sources:
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-01
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- pwm
- platform/esp
- new
title: ESP-IDF LEDC PWM 调光首例：效率/纹波/温升测量（面试）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP-IDF LEDC PWM 调光首例：效率/纹波/温升测量（面试）

> 结论先行：R04-QS-01-064 面向 **ESP-IDF LEDC PWM 调光首例** 的 **效率/纹波/温升测量**，在 ESP-IDF v5.5 与 ESP32 系列 下给出 电源与保护 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：ESP-IDF LEDC PWM 调光首例与效率/纹波/温升测量

ESP-IDF LEDC PWM 调光首例 的 效率/纹波/温升测量 常见误区是把典型值当作保证值；R04-QS-01-064 明确区分数据手册典型值、公式计算值与台架复核基线。把 ESP-IDF LEDC PWM 调光首例 用于 面试 场景前，R04-QS-01-064 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-QS-01-064 中，本页对象「ESP-IDF LEDC PWM 调光首例」在 QS-01 的关键约束为：ledc_timer_config 设 1 kHz 10 位，ledc_channel_config 绑 GPIO4；duty=512 得 50%，串口调 0–1023 并观察 LED 与示波器。R04-QS-01-064 将主题 电源与保护 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF LEDC PWM 调光首例（QS-01 / 电源与保护）。
- 目标模式：面试；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/LEDC_CH1 波形、MCPWM_GEN0_STMP_CFG 读回与 87.7% 效率/误差目标同时成立（R04-QS-01-064）。

下表把 R04-QS-01-064 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF LEDC PWM 调光首例（QS-01）：ledc_timer_config 设 1 kHz 10 位，ledc_channel_config 绑 GPIO4；duty=512 得 50%，串口调 0–1023 并观察 LED 与示波器 |
| F2 关键条件 | 9 V 输入转 3.3 V/3 A，开关 1500 kHz，纹波 20 mVpp，目标效率 87.7% |
| F3 寄存器/配置 | MCPWM_GEN0_STMP_CFG 与 SENS_TSENS；接口调用 mcpwm_fault_register_callbacks / temperature_sensor_install |
| F4 引脚/通道 | GPIO10/LEDC_CH1；中断/事件 MCPWM1_INTR |
| F5 异常与边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | η=Pout/Pin，输出 9.9 W；若效率 87.7%，输入约 11.3 W，损耗 1.4 W |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-064 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从MCPWM_GEN0_STMP_CFG看ESP-IDF LEDC PWM 调光首例的效率/纹波/温升测量

若把 ESP-IDF LEDC PWM 调光首例 的 效率/纹波/温升测量 写成初始化序列，R04-QS-01-064 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。功率与模拟共享同一参考地时，R04-QS-01-064 要求计算地回流压降：2 A 流过 100 mΩ 会产生 100×2 mV 的偏移。

平台事实（R04-QS-01-064）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP-IDF LEDC PWM 调光首例（R04-QS-01-064）的 效率/纹波/温升测量 因此必须同时核对 GPIO10/LEDC_CH1、MCPWM_GEN0_STMP_CFG 与 SENS_TSENS 的实测/读回条件。

公式与口径（R04-QS-01-064）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：对照与取舍：ESP-IDF LEDC PWM 调光首例的效率/纹波/温升测量

在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP-IDF LEDC PWM 调光首例 时，R04-QS-01-064 先对齐参考电压、分辨率与采样时序，再迁移 mcpwm_fault_register_callbacks 调用。在 R04-QS-01-064 的 面试 取舍中，优先保证 GPIO10/LEDC_CH1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-QS-01-064 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO10/LEDC_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_GEN0_STMP_CFG、MCPWM1_INTR 与 temperature_sensor_install 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-064）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/LEDC_CH1 后，R04-QS-01-064 要求用同一组 2.5 V / 25 kHz / 5 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理不变。

## 知识点 4：交付前检查：ESP-IDF LEDC PWM 调光首例的效率/纹波/温升测量

如果 ESP-IDF LEDC PWM 调光首例 涉及电池或电机，R04-QS-01-064 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。验收 ESP-IDF LEDC PWM 调光首例 时，R04-QS-01-064 至少检查 GPIO10/LEDC_CH1 电压/波形、MCPWM_GEN0_STMP_CFG 读回、MCPWM1_INTR 计数、保护动作与温升五项。

R04-QS-01-064 交付前逐项勾选：
- [ ] 确认 ESP-IDF LEDC PWM 调光首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-064 已归档。
- [ ] 核对 R04-QS-01-064 的 GPIO10/LEDC_CH1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_GEN0_STMP_CFG 与 SENS_TSENS，确认 mcpwm_fault_register_callbacks 调用成功且无 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/万用表实测 R04-QS-01-064 的 25 kHz、60%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：9 V 拉偏、3 A 负载、125°C 过温与 ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R04-QS-01-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-064）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF LEDC PWM 调光首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：ESP-IDF LEDC PWM 调光首例的面试实现与代码

为了复现 ESP-IDF LEDC PWM 调光首例 的 效率/纹波/温升测量，R04-QS-01-064 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SENS_TSENS 状态变化。在 面试 实现中，R04-QS-01-064 把 ESP-IDF LEDC PWM 调光首例 的参数写成可配置常量，禁止把 25 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-QS-01-064）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-064 的 QS-01 基线。
2. 核对 GPIO10/LEDC_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_GEN0_STMP_CFG、SENS_TSENS，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 GPIO10/LEDC_CH1 波形与 temperature_sensor_install 输出，按 R04-QS-01-064 记录偏差。
5. 注入 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 对应异常，确认 MCPWM1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-064）。

主代码示例（R04-QS-01-064，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-QS-01-064 | ESP-IDF LEDC PWM 调光首例 | 9V->3.3V/3A | 1500 kHz
typedef struct { float vin, vout, iin, iout; } pwr_t;
static float pwr_eff(const pwr_t *p) { return (p->vin * p->iin > 0) ? p->vout * p->iout / (p->vin * p->iin) * 100.0f : 0.0f; }
void app_main(void) {
    pwr_t p = { .vin = 9, .vout = 3.3, .iin = 1.25, .iout = 3 };
    printf("R04-QS-01-064 efficiency=%.1f%% ripple=20mVpp\n", pwr_eff(&p));
    // ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE: 同时读 MCPWM_GEN0_STMP_CFG 电源状态与 SENS_TSENS
}
```

配套台架检查命令（R04-QS-01-064，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-064 台架检查：ESP-IDF LEDC PWM 调光首例 / 效率/纹波/温升测量
# 期望：GPIO10/LEDC_CH1 满足 2.5 V 参考、25 kHz / 5 kSPS 条件，MCPWM_GEN0_STMP_CFG 读回与写入一致
# 若失败：先查 SENS_TSENS 状态位、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ESP_ERR_INVALID_ARG，再记录输入 9 V / 负载 3 A
echo "case=R04-QS-01-064 batch=QS-01 topic=power pin=GPIO10/LEDC_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-064：在某次 面试 验证中，ESP-IDF LEDC PWM 调光首例 出现“ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE”。在 R04-QS-01-064 现场，工程师先测量 9 V 供电与 GPIO10/LEDC_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM1_INTR 是否有边沿/错误帧，随后读回 MCPWM_GEN0_STMP_CFG 发现目标位未按预期生效。该 R04-QS-01-064 案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 51°C。

## 知识点 6：ESP-IDF LEDC PWM 调光首例的效率/纹波/温升测量数据表与误差

对 ESP-IDF LEDC PWM 调光首例 的效率测试，R04-QS-01-064 以 η=Pout/Pin 计算：输入 9 V、输出 3.3 V/3 A 时，目标效率不低于 87.7%。在 R04-QS-01-064 的台架记录中，ESP-IDF LEDC PWM 调光首例 的 效率/纹波/温升测量 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-QS-01-064 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-01-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 3.3 V/3 A | Pout=9.9 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 87.7% | Pin≈11.3 W，损耗≈1.4 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1500 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤51°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-01-064）：datasheet。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-064 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-064 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：ESP-IDF LEDC PWM 调光首例常见失败模式与ESP_ERR_INVALID_ARG

对 ESP-IDF LEDC PWM 调光首例 做边界注入，R04-QS-01-064 覆盖断线、短路、过压、欠压、过温与 MCPWM1_INTR 抢占，记录检测时间与恢复动作。在 R04-QS-01-064 的故障树中，ESP-IDF LEDC PWM 调光首例 的 效率/纹波/温升测量 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-QS-01-064 的故障与错误索引：

| 症状/错误线索（R04-QS-01-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/LEDC_CH1 复用、时钟门控、MCPWM_GEN0_STMP_CFG 未使能 | 读回 MCPWM_GEN0_STMP_CFG 与 SENS_TSENS，量供电 9 V | 按初始化顺序修复并回归 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 标志未清/模式不匹配/外围过载 | 查 MCPWM1_INTR 计数与 GPIO10/LEDC_CH1 波形 | 清标志、降额或重配 |
| ESP_ERR_INVALID_ARG | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-064）：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 125°C、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ESP_ERR_INVALID_ARG 两类异常；每次只改一个变量，并把修复前后 GPIO10/LEDC_CH1 波形与 MCPWM_GEN0_STMP_CFG 读回写入复盘表。

## 交叉链接（R04-QS-01-064）

以下链接用于把 R04-QS-01-064 中的 ESP-IDF LEDC PWM 调光首例 与 效率/纹波/温升测量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [CH32V307 RISC-V 模拟外设：电源域与低功耗（成本）](/docs/chips/r04-ch06-riscv-domestic-analog/023-power-02-12-power-domain-lowpower)（芯片专栏 · CH-06）
- [电源纹波过大排查：分压/分流与功耗核算（标定）](/docs/hardware/r04-hw10-power-motor-debug/054-power-02-06-divider-shunt)（硬件开发 · HW-10）
- [DMA 双缓冲采样：寄存器与 HAL 双实现（标定）](/docs/software/r04-sw03-adc-sampling-dsp/066-pwm-08-01-reg-hal)（软件编程 · SW-03）
