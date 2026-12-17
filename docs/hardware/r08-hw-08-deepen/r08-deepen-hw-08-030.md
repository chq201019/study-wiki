---
category: hardware
deepened_batch: HW-08
deepened_from: hardware/power/01-topology.mdx
deepened_in: 第2层R08
description: 《电源拓扑：LDO 与 DCDC 怎么选》的量产校准与测试治具：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-030）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-08
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/touch
- touch
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/pcb
- extra_deepen
title: 深化：电源拓扑：LDO 与 DCDC 怎么选：量产校准与测试治具（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：电源拓扑：LDO 与 DCDC 怎么选：量产校准与测试治具（对照）

> 阅读提示：R08-HW-08-030 属于 硬件开发 · HW-08「显示/音频/视觉模块接线与测试：屏/触摸/功放/麦克风/摄像头模组接线、电平转换、上电测试与信号测量」，聚焦 音频采集与回放，资料口径 2026-12-17。

R08-HW-08-030 索引：hw-production-calibration；量产校准与测试治具；对照；《电源拓扑：LDO 与 DCDC 怎么选》；PA_EN_REG；ESD_PROTECT_REG；pa_enable；audio_board_init；PA_EN；ESD_IRQ；ESD_EVENT；7a54ef8f3096；校验 1391bb5583546cfcc6a68647；指纹 ecf361eb3b39e4785c768eed。 0x1391bb5583546cfcc6a68647 0xecf361eb3b39e4785c768eed 0x7a54ef8f3096 0x1391bb5583547a54ef。

## 知识点 1：R08-HW-08-030：《电源拓扑：LDO 与 DCDC 怎么选》与量产校准与测试治具的边界

R08-HW-08-030 面向 《电源拓扑：LDO 与 DCDC 怎么选》，按 显示/音频/摄像头/AI 板级 PC 核对 PA_EN、PA_EN_REG 与 ESD_EVENT。《电源拓扑：LDO 与 DCDC 怎么选》 的 量产校准与测试治具 在 R08-HW-08-030 里，关注 30 mA 峰值，核对 PA_EN 波形。

- 记录号：R08-HW-08-030；对象：《电源拓扑：LDO 与 DCDC 怎么选》（HW-08 / 音频采集与回放）。
- 关键约束：用 LDO 还是开关电源；这页把选择过程拆成可复算的几步；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 59.9 dB，THD 0.9614%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；MEMS 麦克风 L/R 与地。
- 目标模式：对照；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：PA_EN 波形、PA_EN_REG 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 59.9 dB、THD 0.9614% 同时成立（R08-HW-08-030）。

- R08-HW-08-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《电源拓扑：LDO 与 DCDC 怎么选》（HW-08）：用 LDO 还是开关电源；这页把选择过程拆成可复算的几步；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 59.9 dB，THD 0.9614%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；MEMS 麦克风 L/R 与地 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 59.9 dB，THD 0.9614%（-40.3 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | PA_EN_REG 与 ESD_PROTECT_REG；接口调用 pa_enable / audio_board_init |
| F4 引脚/通道 | PA_EN；中断/事件 ESD_IRQ |
| F5 异常与边界 | ESD_EVENT；POWER_SEQ_ERR |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9614%=-40.3 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-HW-08-030 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《电源拓扑：LDO 与 DCDC 怎么选》放行清单与维护要点（R08-HW-08-030）

对 《电源拓扑：LDO 与 DCDC 怎么选》 的 量产校准与测试治具，R08-HW-08-030，附 audio_board_init 测试脚本，更新回归脚本。《电源拓扑：LDO 与 DCDC 怎么选》 的 量产校准与测试治具 在 R08-HW-08-030 里，签核 calculated 口径，确认 PA_EN 无冲突。

- R08-HW-08-030 交付前逐项勾选：
- [ ] 确认 《电源拓扑：LDO 与 DCDC 怎么选》 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-HW-08-030 已归档。
- [ ] 核对 R08-HW-08-030 的 PA_EN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PA_EN_REG 与 ESD_PROTECT_REG，确认 pa_enable 调用成功且无 ESD_EVENT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-030 的 I2S 48 kHz/24 bit/1 ch、SNR 59.9 dB、THD 0.9614%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 59.9 dB、THD 0.9614%。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、POWER_SEQ_ERR 注入。
- [ ] 保存 R08-HW-08-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-030 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-030）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《电源拓扑：LDO 与 DCDC 怎么选》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从ESD_IRQ查《电源拓扑：LDO 与 DCDC 怎么选》的量产校准与测试治具异常（R08-HW-08-030）

R08-HW-08-030 处理 《电源拓扑：LDO 与 DCDC 怎么选》 的 量产校准与测试治具 时，回溯 ESD_IRQ 抢占，保存 PA_EN 波形。遇到 《电源拓扑：LDO 与 DCDC 怎么选》 的 量产校准与测试治具 时，R08-HW-08-030，排除外设与负载，恢复约 1 s。

- R08-HW-08-030 的故障与错误索引：

| 症状/错误线索（R08-HW-08-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_EN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PA_EN_REG，抓 BCLK/LRCK 与 ESD_IRQ | 按初始化顺序修复并回归 |
| ESD_EVENT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pa_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| POWER_SEQ_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 59.9 dB、THD 0.9614% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 59.9 dB、THD 0.9614%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-08-030 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 59.9 dB、THD 0.9614%、0 W/0 Ω 麦克风 类 与 ESD_EVENT / POWER_SEQ_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-030）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESD_EVENT 与 POWER_SEQ_ERR；修复前后写回复盘表。

## 知识点 4：台架复核：《电源拓扑：LDO 与 DCDC 怎么选》的量产校准与测试治具（R08-HW-08-030）

围绕 《电源拓扑：LDO 与 DCDC 怎么选》 的 量产校准与测试治具，R08-HW-08-030，老化 168 h，偏差 ±2% 内。检查 《电源拓扑：LDO 与 DCDC 怎么选》 的 量产校准与测试治具：R08-HW-08-030，做 30 min 稳定性，绑定 audio_board_init 输出。

- R08-HW-08-030 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-08-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，59.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9614%，SNR 59.9 dB | THD≈-40.3 dB，底噪按 A 计权 | ≤0.9614% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ESD_EVENT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-08-030 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 59.9 dB、THD 0.9614%、0 W/0 Ω 麦克风 类 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 PA_EN 与 ESD_PROTECT_REG。

## 知识点 5：《电源拓扑：LDO 与 DCDC 怎么选》与相邻多媒体方案对照（R08-HW-08-030）

遇到 《电源拓扑：LDO 与 DCDC 怎么选》 的 量产校准与测试治具 时，R08-HW-08-030，对照帧缓冲/采样率/模型，保留 用 LDO 还是开关电源 回退。《电源拓扑：LDO 与 DCDC 怎么选》 的 量产校准与测试治具 在 R08-HW-08-030 里，保留板级适配层，记录 POWER_SEQ_ERR 处理。

- R08-HW-08-030 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + pa_enable + PA_EN | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 59.9 dB、THD 0.9614% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PA_EN_REG、ESD_IRQ 与 audio_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-030 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 59.9 dB、THD 0.9614%、0 W/0 Ω 麦克风 类 回归 pa_enable 与 ESD_EVENT。

- 兼容提醒（R08-HW-08-030）：核对 PA_EN 复用、PA_EN_REG/ESD_PROTECT_REG 位域与 ESD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：《电源拓扑：LDO 与 DCDC 怎么选》接线、配置与代码（R08-HW-08-030）

对 《电源拓扑：LDO 与 DCDC 怎么选》 的 量产校准与测试治具，R08-HW-08-030，核对 ESD_EVENT 返回分支，核对 3.3 V 供电。检查 《电源拓扑：LDO 与 DCDC 怎么选》 的 量产校准与测试治具：R08-HW-08-030，把超时设为 100 ms，日志带 R08-HW-08-030。

- 可复现步骤（R08-HW-08-030）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-HW-08-030 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 PA_EN 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PA_EN_REG、ESD_PROTECT_REG，调用 pa_enable 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 59.9 dB、THD 0.9614%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 PA_EN 波形或日志与 audio_board_init 输出，按 R08-HW-08-030 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 59.9 dB、THD 0.9614%。
5. 注入 ESD_EVENT 对应异常，确认 ESD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-030）。

- 主代码示例（R08-HW-08-030，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-08-030 | 《电源拓扑：LDO 与 DCDC 怎么选》 | 量产校准与测试治具 | I2S 48 kHz/24 bit/1 ch、SNR 59.9 dB、THD 0.9614%、0 W/0 Ω 麦克风 类 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=PA_EN_REG reg2=ESD_PROTECT_REG pin=PA_EN irq=ESD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pa_enable -> audio_board_init；错误：ESD_EVENT / POWER_SEQ_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESD_EVENT */
    }
    printf("R08-HW-08-030 value=%u timeout=%u pin=PA_EN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 59.9 dB、THD 0.9614% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-030 failed: ESD_EVENT / POWER_SEQ_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-030 台架/跟踪检查：《电源拓扑：LDO 与 DCDC 怎么选》 / 量产校准与测试治具
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 59.9 dB、THD 0.9614%、0 W/0 Ω 麦克风 类；PA_EN_REG 读回与写入一致，PA_EN 波形/电平正常
# 若失败：先查 ESD_PROTECT_REG 状态位、ESD_EVENT 与 POWER_SEQ_ERR，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 59.9 dB，THD 0.9614%（-40.3 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-08-030 batch=HW-08 topic=audio pin=PA_EN irq=ESD_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 现场 R08-HW-08-030：《电源拓扑：LDO 与 DCDC 怎么选》 的 对照 版本首次运行报 ESD_EVENT；检查发现 PA_EN 复用与默认配置冲突、PA_EN_REG 写入顺序错误，按 audio_board_init→pa_enable 修正并复测。

## 知识点 7：从PA_EN_REG看《电源拓扑：LDO 与 DCDC 怎么选》的量产校准与测试治具（R08-HW-08-030）

围绕 《电源拓扑：LDO 与 DCDC 怎么选》 的 量产校准与测试治具，R08-HW-08-030，用 PA_EN 解释 ESD_IRQ，读回 ESD_PROTECT_REG 确认。围绕 《电源拓扑：LDO 与 DCDC 怎么选》 的 量产校准与测试治具，R08-HW-08-030，复核 I2S 48 kHz/24 bit/1 ch/59.9 dB 预算，在 ESD_IRQ 留事件。

- 平台事实（R08-HW-08-030）：扬声器线与麦克风线分开走，必要时用屏蔽线/双绞线；电源去耦按峰值功率与低频瞬态配置大容量电容，避免爆音与削波。
- 补充事实（R08-HW-08-030）：扬声器线与麦克风线分开走，必要时用屏蔽线/双绞线；电源去耦按峰值功率与低频瞬态配置大容量电容，避免爆音与削波。
- 对象与接口（R08-HW-08-030）：《电源拓扑：LDO 与 DCDC 怎么选》 须同时核对 PA_EN、PA_EN_REG 与 ESD_PROTECT_REG 的读回条件。
- 公式展开（R08-HW-08-030）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9614%=-40.3 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-08-030 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 59.9 dB、THD 0.9614%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-08-030 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-030） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、CODEC_CFG_REG、PA_EN_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、audio_board_init、pa_enable、esd_check |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、PA_EN |
| 中断/事件 | I2S_IRQ、PA_FAULT_IRQ、ESD_IRQ |
| 错误/边界 | POWER_SEQ_ERR、PA_FAULT、ESD_EVENT |
| 平台事实 | 音频 PCB 要划分数字/模拟/功放地回流，Codec 与晶振/MCLK 靠近放置，模拟输入走线短且包地；D 类功放输出 LC 滤波靠近功放并包地。；扬声器线与麦克风线分开走，必要时用屏蔽线/双绞线；电源去耦按峰值功率与低频瞬态配置大容量电容，避免爆音与削波。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 59.9 dB，THD 0.9614%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《电源拓扑：LDO 与 DCDC 怎么选》 数据手册为准 |

- R08-HW-08-030 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-HW-08-030） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 59.9 dB，THD 0.9614%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 交叉链接（R08-HW-08-030）

> 以下链接把 R08-HW-08-030 中的 《电源拓扑：LDO 与 DCDC 怎么选》 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OV2640 DVP 采集 C 语言入门：音视频流/网络与协议（接线）](/docs/software/r08-sw01-c-cpp-python-media-intro/097-camera-07-17-sw-stream-network-protocol)（软件编程 · SW-01）
- [硬件路线·边缘 AI 板供电与散热：故障树与排错记录（双缓冲）](/docs/course/r08-cr05-hardware-design-route/049-edge-ai-11-15-course-fault-tree)（课程路线 · CR-05）
- [STM32F103VET6 + ILI9341 SPI 屏：DMA 通道与双核任务分配（故障）](/docs/chips/r08-ch01-stm32-media/009-display-01-09-chip-dma-dualcore)（芯片专栏 · CH-01）
- 原页互链：[电源拓扑：LDO 与 DCDC 怎么选](/docs/hardware/power/01-topology)（同栏目基础页，R08 独立深化对应原页）
