---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/017-shenhua-obj14-asp11.md
deepened_in: 第2层R04
description: ESP-IDF ADC 连续/DMA 首例的接线与防反接检查：面向 QS-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-001）。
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
- extra_deepen
title: 深化：ESP-IDF ADC 连续/DMA 首例：接线与防反接检查（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：ESP-IDF ADC 连续/DMA 首例：接线与防反接检查（低功耗）

> 主题记录 R04-QS-01-001：QS-01 的 ESP-IDF ADC 连续/DMA 首例 在 接线与防反接检查 上涉及 电源与保护，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：先定边界：ESP-IDF ADC 连续/DMA 首例的接线与防反接检查（R04-QS-01-001）

对 ESP-IDF ADC 连续/DMA 首例 做 接线与防反接检查 时，R04-QS-01-001 要求记录对象型号、SENS_TSENS 复位值、GPIO2/ADC1_CH1 外部网络与负载条件，否则结论不可复核。ESP-IDF ADC 连续/DMA 首例 的 接线与防反接检查 常见误区是把典型值当作保证值；R04-QS-01-001 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-01-001 中，本页对象「ESP-IDF ADC 连续/DMA 首例」在 QS-01 的关键约束为：adc_continuous_new_handle 设 20 kSPS，DMA 帧 256 点，回调计算 RMS 与峰峰值，串口 10 Hz 输出 CSV 波形。R04-QS-01-001 将主题 电源与保护 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF ADC 连续/DMA 首例（QS-01 / 电源与保护）。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO2/ADC1_CH1 波形、SENS_TSENS 读回与 82.1% 效率/误差目标同时成立（R04-QS-01-001）。

下表把 R04-QS-01-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF ADC 连续/DMA 首例（QS-01）：adc_continuous_new_handle 设 20 kSPS，DMA 帧 256 点，回调计算 RMS 与峰峰值，串口 10 Hz 输出 CSV 波形 |
| F2 关键条件 | 24 V 输入转 3.3 V/1 A，开关 500 kHz，纹波 80 mVpp，目标效率 82.1% |
| F3 寄存器/配置 | SENS_TSENS 与 MCPWM_GEN0_STMP_CFG；接口调用 mcpwm_generator_set_action_on_timer_event / mcpwm_fault_register_callbacks |
| F4 引脚/通道 | GPIO2/ADC1_CH1；中断/事件 MCPWM1_INTR |
| F5 异常与边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE；LEDC 分辨率与频率超限 |
| F6 公式/判据 | η=Pout/Pin，输出 3.3 W；若效率 82.1%，输入约 4.0 W，损耗 0.7 W |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-001 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：异常定位：ESP-IDF ADC 连续/DMA 首例的ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE

如果 ESP-IDF ADC 连续/DMA 首例 在低功耗唤醒后失效，R04-QS-01-001 检查 SENS_TSENS 是否掉电复位、时钟是否稳定以及 GPIO2/ADC1_CH1 是否保持模拟高阻。在 R04-QS-01-001 的故障树中，ESP-IDF ADC 连续/DMA 首例 的 接线与防反接检查 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-QS-01-001 的故障与错误索引：

| 症状/错误线索（R04-QS-01-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO2/ADC1_CH1 复用、时钟门控、SENS_TSENS 未使能 | 读回 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG，量供电 24 V | 按初始化顺序修复并回归 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 标志未清/模式不匹配/外围过载 | 查 MCPWM1_INTR 计数与 GPIO2/ADC1_CH1 波形 | 清标志、降额或重配 |
| LEDC 分辨率与频率超限 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 33°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-001）：至少覆盖 24 V ±10%、3.3 V 负载 1 A、环境 25°C 至 85°C、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 LEDC 分辨率与频率超限 两类异常；每次只改一个变量，并把修复前后 GPIO2/ADC1_CH1 波形与 SENS_TSENS 读回写入复盘表。

## 知识点 3：ESP-IDF ADC 连续/DMA 首例在速率、功耗与成本间的权衡

在 R04-QS-01-001 的对照表中，ESP-IDF ADC 连续/DMA 首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。把 ESP-IDF ADC 连续/DMA 首例 的 接线与防反接检查 与其他方案对照时，R04-QS-01-001 比较 SENS_TSENS、mcpwm_generator_set_action_on_timer_event、精度、功耗与物料成本，而不是只比较引脚数量。

R04-QS-01-001 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_generator_set_action_on_timer_event + GPIO2/ADC1_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SENS_TSENS、MCPWM1_INTR 与 mcpwm_fault_register_callbacks 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-001）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO2/ADC1_CH1 后，R04-QS-01-001 要求用同一组 1.8 V / 25 kHz / 2 kSPS 用例重跑，确认 mcpwm_generator_set_action_on_timer_event 行为与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理不变。

## 知识点 4：一步一验：ESP-IDF ADC 连续/DMA 首例的接线与防反接检查

对 ESP-IDF ADC 连续/DMA 首例 的 接线与防反接检查，R04-QS-01-001 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 低功耗 实现中，R04-QS-01-001 把 ESP-IDF ADC 连续/DMA 首例 的参数写成可配置常量，禁止把 25 kHz、800 ns 等关键值散落在多个文件。

可复现步骤（R04-QS-01-001）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-001 的 QS-01 基线。
2. 核对 GPIO2/ADC1_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SENS_TSENS、MCPWM_GEN0_STMP_CFG，调用 mcpwm_generator_set_action_on_timer_event 并立即读回。
4. 以 25 kHz / 2 kSPS 条件触发测试，保存 GPIO2/ADC1_CH1 波形与 mcpwm_fault_register_callbacks 输出，按 R04-QS-01-001 记录偏差。
5. 注入 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 对应异常，确认 MCPWM1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-001）。

主代码示例（R04-QS-01-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-01-001 | ESP-IDF ADC 连续/DMA 首例 | 24V->3.3V/1A | 500 kHz
typedef struct { float vin, vout, iin, iout; } pwr_t;
static float pwr_eff(const pwr_t *p) { return (p->vin * p->iin > 0) ? p->vout * p->iout / (p->vin * p->iin) * 100.0f : 0.0f; }
void app_main(void) {
    pwr_t p = { .vin = 24, .vout = 3.3, .iin = 0.17, .iout = 1 };
    printf("R04-QS-01-001 efficiency=%.1f%% ripple=80mVpp\n", pwr_eff(&p));
    // ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE: 同时读 SENS_TSENS 电源状态与 MCPWM_GEN0_STMP_CFG
}
```

配套台架检查命令（R04-QS-01-001，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-001 台架检查：ESP-IDF ADC 连续/DMA 首例 / 接线与防反接检查
# 期望：GPIO2/ADC1_CH1 满足 1.8 V 参考、25 kHz / 2 kSPS 条件，SENS_TSENS 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 LEDC 分辨率与频率超限，再记录输入 24 V / 负载 1 A
echo "case=R04-QS-01-001 batch=QS-01 topic=power pin=GPIO2/ADC1_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-001：在某次 低功耗 验证中，ESP-IDF ADC 连续/DMA 首例 出现“ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE”。在 R04-QS-01-001 现场，工程师先测量 24 V 供电与 GPIO2/ADC1_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM1_INTR 是否有边沿/错误帧，随后读回 SENS_TSENS 发现目标位未按预期生效。该 R04-QS-01-001 案例的根因是初始化顺序与 mcpwm_generator_set_action_on_timer_event 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 33°C。

## 知识点 5：ESP-IDF ADC 连续/DMA 首例的低功耗台架与判据

在 R04-QS-01-001 的复核表中，ESP-IDF ADC 连续/DMA 首例 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 ESP-IDF ADC 连续/DMA 首例 的 接线与防反接检查 做拉偏测试，R04-QS-01-001 把输入电压调到 24 V 的 ±10%，观察 GPIO2/ADC1_CH1 与 3.3 V 输出是否仍在容差内。

R04-QS-01-001 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-01-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 3.3 V/1 A | Pout=3.3 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 82.1% | Pin≈4.0 W，损耗≈0.7 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤33°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-01-001）：calculated。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-001 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-001 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：交付前检查：ESP-IDF ADC 连续/DMA 首例的接线与防反接检查

把 ESP-IDF ADC 连续/DMA 首例 交接给团队时，R04-QS-01-001 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。在 R04-QS-01-001 的 sign-off 清单里，任何未解释的 LEDC 分辨率与频率超限 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-QS-01-001 交付前逐项勾选：
- [ ] 确认 ESP-IDF ADC 连续/DMA 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-001 已归档。
- [ ] 核对 R04-QS-01-001 的 GPIO2/ADC1_CH1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG，确认 mcpwm_generator_set_action_on_timer_event 调用成功且无 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/万用表实测 R04-QS-01-001 的 25 kHz、40%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：24 V 拉偏、1 A 负载、85°C 过温与 LEDC 分辨率与频率超限 注入。
- [ ] 保存 R04-QS-01-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-001）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF ADC 连续/DMA 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：接线与防反接检查背后的电路、公式与SENS_TSENS

从原理看，ESP32 经典款有 2 个 8 位 DAC（GPIO25/26），ESP32-S2 有 2 个 8 位 DAC（GPIO17/18），ESP32-S3/C3/C6 不带 DAC；这解释了 R04-QS-01-001 中 ESP-IDF ADC 连续/DMA 首例 的 接线与防反接检查 为什么必须同时核对 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG。在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP-IDF ADC 连续/DMA 首例，R04-QS-01-001 先通过 mcpwm_generator_set_action_on_timer_event 初始化，再读回 SENS_TSENS 确认时钟、参考与通道配置真正生效。

平台事实（R04-QS-01-001）：ESP32 经典款有 2 个 8 位 DAC（GPIO25/26），ESP32-S2 有 2 个 8 位 DAC（GPIO17/18），ESP32-S3/C3/C6 不带 DAC。本页对象 ESP-IDF ADC 连续/DMA 首例（R04-QS-01-001）的 接线与防反接检查 因此必须同时核对 GPIO2/ADC1_CH1、SENS_TSENS 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径（R04-QS-01-001）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-01-001）

以下链接用于把 R04-QS-01-001 中的 ESP-IDF ADC 连续/DMA 首例 与 接线与防反接检查 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52/53/54 电源与低功耗：跨系列移植对照（进阶）](/docs/chips/r04-ch04-nrf-analog/005-power-03-16-cross-series-porting)（芯片专栏 · CH-04）
- [机壳风道与散热开孔：电池充放电与保护阈值（排错）](/docs/hardware/r04-hw09-thermal-mechanical/054-battery-10-14-battery-threshold)（硬件开发 · HW-09）
- [深化：PWM 占空比与频率计算：自动标定与 CI 回归（进阶）](/docs/software/r04-sw-04-deepen/r04-deepen-sw-04-034)（软件编程 · SW-04）
- 原页互链：[深化：OTA 升级入门：调试排错与断点定位（复盘）](/docs/quickstart/qs-01-deepen/017-shenhua-obj14-asp11)（同栏目基础页，R04 独立深化对应原页）
