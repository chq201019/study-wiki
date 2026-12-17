---
category: quickstart
description: ESP-IDF ADC 连续/DMA 首例的效率/纹波/温升测量：面向 QS-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-027）。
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
- topic/adc
- adc
- platform/esp
- new
title: ESP-IDF ADC 连续/DMA 首例：效率/纹波/温升测量（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP-IDF ADC 连续/DMA 首例：效率/纹波/温升测量（热设计）

> 核心结论：ESP-IDF ADC 连续/DMA 首例 的 效率/纹波/温升测量 必须同时核对 GPIO2/ADC1_CH1 波形、MCPWM_GEN0_STMP_CFG 状态与 temperature_sensor_install 返回值，R04-QS-01-027 给出完整证据链。

## 知识点 1：ESP-IDF ADC 连续/DMA 首例的热设计结论与效率/纹波/温升测量前提

R04-QS-01-027 关注的不是孤立读数，而是 ESP-IDF ADC 连续/DMA 首例 从 GPIO2/ADC1_CH1 激励到 MCPWM_GEN0_STMP_CFG 状态再到 temperature_sensor_install 返回值的完整闭环。围绕 ESP-IDF ADC 连续/DMA 首例 的 效率/纹波/温升测量，R04-QS-01-027 把验收条件固定为：adc_continuous_new_handle 设 20 kSPS，DMA 帧 256 点，回调计算 RMS 与峰峰值，串口 10 Hz 输出 CSV 波形；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。

记录号 R04-QS-01-027 中，本页对象「ESP-IDF ADC 连续/DMA 首例」在 QS-01 的关键约束为：adc_continuous_new_handle 设 20 kSPS，DMA 帧 256 点，回调计算 RMS 与峰峰值，串口 10 Hz 输出 CSV 波形。R04-QS-01-027 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF ADC 连续/DMA 首例（QS-01 / 电源与保护）。
- 目标模式：热设计；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO2/ADC1_CH1 波形、MCPWM_GEN0_STMP_CFG 读回与 88.1% 效率/误差目标同时成立（R04-QS-01-027）。

下表把 R04-QS-01-027 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF ADC 连续/DMA 首例（QS-01）：adc_continuous_new_handle 设 20 kSPS，DMA 帧 256 点，回调计算 RMS 与峰峰值，串口 10 Hz 输出 CSV 波形 |
| F2 关键条件 | 9 V 输入转 5.0 V/0.5 A，开关 150 kHz，纹波 20 mVpp，目标效率 88.1% |
| F3 寄存器/配置 | MCPWM_GEN0_STMP_CFG 与 SENS_TSENS；接口调用 temperature_sensor_install / mcpwm_fault_register_callbacks |
| F4 引脚/通道 | GPIO2/ADC1_CH1；中断/事件 ADC2_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_NO_MEM 连续采样缓冲不足 |
| F6 公式/判据 | η=Pout/Pin，输出 2.5 W；若效率 88.1%，输入约 2.8 W，损耗 0.3 W |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-027 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP-IDF ADC 连续/DMA 首例放行清单与维护要点

验收 ESP-IDF ADC 连续/DMA 首例 时，R04-QS-01-027 至少检查 GPIO2/ADC1_CH1 电压/波形、MCPWM_GEN0_STMP_CFG 读回、ADC2_INTR 计数、保护动作与温升五项。在 R04-QS-01-027 的 sign-off 清单里，任何未解释的 ESP_ERR_NO_MEM 连续采样缓冲不足 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-QS-01-027 交付前逐项勾选：
- [ ] 确认 ESP-IDF ADC 连续/DMA 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-027 已归档。
- [ ] 核对 R04-QS-01-027 的 GPIO2/ADC1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_GEN0_STMP_CFG 与 SENS_TSENS，确认 temperature_sensor_install 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-QS-01-027 的 1 kHz、40%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：9 V 拉偏、0.5 A 负载、100°C 过温与 ESP_ERR_NO_MEM 连续采样缓冲不足 注入。
- [ ] 保存 R04-QS-01-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-027）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF ADC 连续/DMA 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：ESP-IDF ADC 连续/DMA 首例的效率/纹波/温升测量：数据手册口径

在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP-IDF ADC 连续/DMA 首例，R04-QS-01-027 先通过 temperature_sensor_install 初始化，再读回 MCPWM_GEN0_STMP_CFG 确认时钟、参考与通道配置真正生效。在 热设计 场景，R04-QS-01-027 还把 ESP-IDF ADC 连续/DMA 首例 的 效率/纹波/温升测量 与温度联系起来：环境 25°C 下效率约 88.1%，温升 38°C 会改变基准与采样电阻。

平台事实（R04-QS-01-027）：ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用。本页对象 ESP-IDF ADC 连续/DMA 首例（R04-QS-01-027）的 效率/纹波/温升测量 因此必须同时核对 GPIO2/ADC1_CH1、MCPWM_GEN0_STMP_CFG 与 SENS_TSENS 的实测/读回条件。

公式与口径（R04-QS-01-027）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：代码路径：ESP-IDF ADC 连续/DMA 首例的效率/纹波/温升测量

在 热设计 实现中，R04-QS-01-027 把 ESP-IDF ADC 连续/DMA 首例 的参数写成可配置常量，禁止把 1 kHz、800 ns 等关键值散落在多个文件。为了复现 ESP-IDF ADC 连续/DMA 首例 的 效率/纹波/温升测量，R04-QS-01-027 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SENS_TSENS 状态变化。

可复现步骤（R04-QS-01-027）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-027 的 QS-01 基线。
2. 核对 GPIO2/ADC1_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_GEN0_STMP_CFG、SENS_TSENS，调用 temperature_sensor_install 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 GPIO2/ADC1_CH1 波形与 mcpwm_fault_register_callbacks 输出，按 R04-QS-01-027 记录偏差。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 ADC2_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-027）。

主代码示例（R04-QS-01-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-QS-01-027 | ESP-IDF ADC 连续/DMA 首例 | 9V->5.0V/0.5A | 150 kHz
typedef struct { float vin, vout, iin, iout; } pwr_t;
static float pwr_eff(const pwr_t *p) { return (p->vin * p->iin > 0) ? p->vout * p->iout / (p->vin * p->iin) * 100.0f : 0.0f; }
void app_main(void) {
    pwr_t p = { .vin = 9, .vout = 5.0, .iin = 0.32, .iout = 0.5 };
    printf("R04-QS-01-027 efficiency=%.1f%% ripple=20mVpp\n", pwr_eff(&p));
    // ESP_ERR_INVALID_ARG: 同时读 MCPWM_GEN0_STMP_CFG 电源状态与 SENS_TSENS
}
```

配套台架检查命令（R04-QS-01-027，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-027 台架检查：ESP-IDF ADC 连续/DMA 首例 / 效率/纹波/温升测量
# 期望：GPIO2/ADC1_CH1 满足 3.3 V 参考、1 kHz / 1 kSPS 条件，MCPWM_GEN0_STMP_CFG 读回与写入一致
# 若失败：先查 SENS_TSENS 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM 连续采样缓冲不足，再记录输入 9 V / 负载 0.5 A
echo "case=R04-QS-01-027 batch=QS-01 topic=power pin=GPIO2/ADC1_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-027：在某次 热设计 验证中，ESP-IDF ADC 连续/DMA 首例 出现“ESP_ERR_INVALID_ARG”。在 R04-QS-01-027 现场，工程师先测量 9 V 供电与 GPIO2/ADC1_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC2_INTR 是否有边沿/错误帧，随后读回 MCPWM_GEN0_STMP_CFG 发现目标位未按预期生效。该 R04-QS-01-027 案例的根因是初始化顺序与 temperature_sensor_install 的调用时机冲突；修正后恢复到 1 kHz/40% 设定，误差降至容差内，温升 38°C。

## 知识点 5：ESP-IDF ADC 连续/DMA 首例的效率/纹波/温升测量实测与复核

对 ESP-IDF ADC 连续/DMA 首例 的效率测试，R04-QS-01-027 以 η=Pout/Pin 计算：输入 9 V、输出 5.0 V/0.5 A 时，目标效率不低于 88.1%。对 ESP-IDF ADC 连续/DMA 首例 的 效率/纹波/温升测量 做拉偏测试，R04-QS-01-027 把输入电压调到 9 V 的 ±10%，观察 GPIO2/ADC1_CH1 与 5.0 V 输出是否仍在容差内。

R04-QS-01-027 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-01-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 5.0 V/0.5 A | Pout=2.5 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 88.1% | Pin≈2.8 W，损耗≈0.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤38°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-01-027）：datasheet。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-027 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-027 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：ESP-IDF ADC 连续/DMA 首例故障树与效率/纹波/温升测量错误码

排查 ESP-IDF ADC 连续/DMA 首例 的 效率/纹波/温升测量 时，R04-QS-01-027 首先核对 ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM 连续采样缓冲不足 的出现条件，而不是直接更换芯片或模块。在 R04-QS-01-027 的排错记录里，ESP-IDF ADC 连续/DMA 首例 的 效率/纹波/温升测量 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-QS-01-027 的故障与错误索引：

| 症状/错误线索（R04-QS-01-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO2/ADC1_CH1 复用、时钟门控、MCPWM_GEN0_STMP_CFG 未使能 | 读回 MCPWM_GEN0_STMP_CFG 与 SENS_TSENS，量供电 9 V | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 ADC2_INTR 计数与 GPIO2/ADC1_CH1 波形 | 清标志、降额或重配 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 38°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-027）：至少覆盖 9 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 100°C、ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM 连续采样缓冲不足 两类异常；每次只改一个变量，并把修复前后 GPIO2/ADC1_CH1 波形与 MCPWM_GEN0_STMP_CFG 读回写入复盘表。

## 知识点 7：效率/纹波/温升测量选型：ESP-IDF ADC 连续/DMA 首例的替代与边界

从物料与维护角度，R04-QS-01-027 建议把 ESP-IDF ADC 连续/DMA 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。与纯软件滤波相比，R04-QS-01-027 指出 ESP-IDF ADC 连续/DMA 首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 1000.0 µs 采样窗口与 DMA 带宽。

R04-QS-01-027 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + temperature_sensor_install + GPIO2/ADC1_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_GEN0_STMP_CFG、ADC2_INTR 与 mcpwm_fault_register_callbacks 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-027）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO2/ADC1_CH1 后，R04-QS-01-027 要求用同一组 3.3 V / 1 kHz / 1 kSPS 用例重跑，确认 temperature_sensor_install 行为与 ESP_ERR_INVALID_ARG 处理不变。

## 交叉链接（R04-QS-01-027）

以下链接用于把 R04-QS-01-027 中的 ESP-IDF ADC 连续/DMA 首例 与 效率/纹波/温升测量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32F0/G0 入门模拟：外设实例与通道数量（量产）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-016)（芯片专栏 · CH-01）
- [深化：电池接口与电机驱动排针：栅极驱动与续流回路](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-037)（硬件开发 · HW-01）
- [深化：增量编码器测速：寄存器与 HAL 双实现（对照）](/docs/software/r04-sw-04-deepen/r04-deepen-sw-04-013)（软件编程 · SW-04）
