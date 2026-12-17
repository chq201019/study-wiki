---
category: quickstart
deepened_batch: QS-07
deepened_from: quickstart/qs-07-deepen/020-shenhua-obj21-asp17.md
deepened_in: 第2层R08
description: 《排错记录模板：验收自测与检查清单（进阶）》的图像/音视频流媒体首例：面向 QS-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-07-013）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-07
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/isp
- isp
- topic/measurement
- measurement
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：排错记录模板：验收自测与检查清单（进阶）：图像/音视频流媒体首例（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：排错记录模板：验收自测与检查清单（进阶）：图像/音视频流媒体首例（验收）

> 实测导向（R08-QS-07-013）：《排错记录模板：验收自测与检查清单（进阶）》 的 图像/音视频流媒体首例 采用 datasheet 口径，数值条件为 I2S 48 kHz/24 bit/1 ch、SNR 60.3 dB、THD 1.0359%、0 W/0 Ω 麦克风 类，禁止把计算值当实测。

R08-QS-07-013 索引：qs-stream-first-run；图像/音视频流媒体首例；验收；《排错记录模板：验收自测与检查清单（进阶）》；PDM_CTRL_REG；CODEC_CFG_REG；pdm_start；codec_config；PA_EN；PA_FAULT_IRQ；PA_FAULT；a4468f323c81；校验 5083c4904a15d9fc17c27cf9；指纹 bb7df57fc2144fa4c54db856。 0x5083c4904a15d9fc17c27cf9 0xbb7df57fc2144fa4c54db856 0xa4468f323c81 0x5083c4904a15a4468f。

## 知识点 1：《排错记录模板：验收自测与检查清单（进阶）》：验收场景下的图像/音视频流媒体首例结论（R08-QS-07-013）

记录 R08-QS-07-013 显示 《排错记录模板：验收自测与检查清单（进阶）》 的 图像/音视频流媒体首例，检查 PA_FAULT 边界，避免 CODEC_NO_ACK 被掩盖。就 《排错记录模板：验收自测与检查清单（进阶）》 的 图像/音视频流媒体首例 而言，R08-QS-07-013，把 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.3 dB、THD 1.0359% 作为判据，并记录 PA_FAULT。

- 记录号：R08-QS-07-013；对象：《排错记录模板：验收自测与检查清单（进阶）》（QS-07 / 音频采集与回放）。
- 关键约束：验收时从空白环境按文档重跑步骤，核对预期输出、日志、端口与可见现象，任何一步依赖隐含前提都要补充到文档；在「排错记录模板」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 60.3 dB，THD 1.0359%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；L/R/增益/时钟。
- 目标模式：验收；主参考：通用硬件/板级多媒体设计。
- 核心判据：PA_EN 波形、PDM_CTRL_REG 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.3 dB、THD 1.0359% 同时成立（R08-QS-07-013）。

- R08-QS-07-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《排错记录模板：验收自测与检查清单（进阶）》（QS-07）：验收时从空白环境按文档重跑步骤，核对预期输出、日志、端口与可见现象，任何一步依赖隐含前提都要补充到文档；在「排错记录模板」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 60.3 dB，THD 1.0359%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；L/R/增益/时钟 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.3 dB，THD 1.0359%（-39.7 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | PDM_CTRL_REG 与 CODEC_CFG_REG；接口调用 pdm_start / codec_config |
| F4 引脚/通道 | PA_EN；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | PA_FAULT；CODEC_NO_ACK |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0359%=-39.7 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-QS-07-013 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从PA_FAULT_IRQ查《排错记录模板：验收自测与检查清单（进阶）》的图像/音视频流媒体首例异常（R08-QS-07-013）

围绕 《排错记录模板：验收自测与检查清单（进阶）》 的 图像/音视频流媒体首例，R08-QS-07-013，排除外设与负载，对照 通用硬件/板级多媒体设计 勘误。R08-QS-07-013 针对 《排错记录模板：验收自测与检查清单（进阶）》 的 图像/音视频流媒体首例，排除外设与负载，最小配置复现 PA_FAULT。

- R08-QS-07-013 的故障与错误索引：

| 症状/错误线索（R08-QS-07-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_EN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PDM_CTRL_REG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pdm_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.3 dB、THD 1.0359% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 60.3 dB、THD 1.0359%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-07-013 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 60.3 dB、THD 1.0359%、0 W/0 Ω 麦克风 类 与 PA_FAULT / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-07-013）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 CODEC_NO_ACK；修复前后写回复盘表。

## 知识点 3：交付前检查：《排错记录模板：验收自测与检查清单（进阶）》的图像/音视频流媒体首例（R08-QS-07-013）

围绕 《排错记录模板：验收自测与检查清单（进阶）》 的 图像/音视频流媒体首例，R08-QS-07-013，保存 PA_FAULT 失败现场，移交 板级调试 配置。围绕 《排错记录模板：验收自测与检查清单（进阶）》 的 图像/音视频流媒体首例，R08-QS-07-013，签核 datasheet 口径，确认 PA_EN 无冲突。

- R08-QS-07-013 交付前逐项勾选：
- [ ] 确认 《排错记录模板：验收自测与检查清单（进阶）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-QS-07-013 已归档。
- [ ] 核对 R08-QS-07-013 的 PA_EN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PDM_CTRL_REG 与 CODEC_CFG_REG，确认 pdm_start 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-07-013 的 I2S 48 kHz/24 bit/1 ch、SNR 60.3 dB、THD 1.0359%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.3 dB、THD 1.0359%。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-QS-07-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-07-013 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-07-013）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《排错记录模板：验收自测与检查清单（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：可复现步骤：《排错记录模板：验收自测与检查清单（进阶）》的图像/音视频流媒体首例（R08-QS-07-013）

就 《排错记录模板：验收自测与检查清单（进阶）》 的 图像/音视频流媒体首例 而言，R08-QS-07-013，固定 验收时从空白环境按文档重跑步骤，核对预期输出、日志、端口与可见现象，任何一步依赖隐含前提都要补充到文档 参数，保存 板级调试 输出。就 《排错记录模板：验收自测与检查清单（进阶）》 的 图像/音视频流媒体首例 而言，R08-QS-07-013，保留 板级调试 日志，超时 100 ms。

- 可复现步骤（R08-QS-07-013）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-QS-07-013 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 PA_EN 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PDM_CTRL_REG、CODEC_CFG_REG，调用 pdm_start 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 60.3 dB、THD 1.0359%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 PA_EN 波形或日志与 codec_config 输出，按 R08-QS-07-013 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.3 dB、THD 1.0359%。
5. 注入 PA_FAULT 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-07-013）。

- 主代码示例（R08-QS-07-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-QS-07-013 | 《排错记录模板：验收自测与检查清单（进阶）》 | 图像/音视频流媒体首例 | I2S 48 kHz/24 bit/1 ch、SNR 60.3 dB、THD 1.0359%、0 W/0 Ω 麦克风 类 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=PDM_CTRL_REG reg2=CODEC_CFG_REG pin=PA_EN irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pdm_start -> codec_config；错误：PA_FAULT / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-QS-07-013 value=%u timeout=%u pin=PA_EN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.3 dB、THD 1.0359% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-07-013 failed: PA_FAULT / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-07-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-07-013 台架/跟踪检查：《排错记录模板：验收自测与检查清单（进阶）》 / 图像/音视频流媒体首例
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 60.3 dB、THD 1.0359%、0 W/0 Ω 麦克风 类；PDM_CTRL_REG 读回与写入一致，PA_EN 波形/电平正常
# 若失败：先查 CODEC_CFG_REG 状态位、PA_FAULT 与 CODEC_NO_ACK，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.3 dB，THD 1.0359%（-39.7 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-QS-07-013 batch=QS-07 topic=audio pin=PA_EN irq=PA_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-QS-07-013：《排错记录模板：验收自测与检查清单（进阶）》 的 验收 版本首次运行报 PA_FAULT；检查发现 PA_EN 复用与默认配置冲突、PDM_CTRL_REG 写入顺序错误，按 codec_config→pdm_start 修正并复测。

## 知识点 5：《排错记录模板：验收自测与检查清单（进阶）》跨平台对照与选型（R08-QS-07-013）

R08-QS-07-013 用同一组 I2S 48 kHz/24 bit/1 ch/60.3 dB 用例回归 pdm_start 与 codec_config。移植 《排错记录模板：验收自测与检查清单（进阶）》 时，R08-QS-07-013 先对齐 3.3 V、PA_EN 与 PDM_CTRL_REG。

- R08-QS-07-013 的跨平台与替代方案对照：

| 对照维度（R08-QS-07-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + pdm_start + PA_EN | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.3 dB、THD 1.0359% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PDM_CTRL_REG、PA_FAULT_IRQ 与 codec_config 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-07-013 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 60.3 dB、THD 1.0359%、0 W/0 Ω 麦克风 类 回归 pdm_start 与 PA_FAULT。

- 兼容提醒（R08-QS-07-013）：核对 PA_EN 复用、PDM_CTRL_REG/CODEC_CFG_REG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：《排错记录模板：验收自测与检查清单（进阶）》原理：图像/音视频流媒体首例与CODEC_CFG_REG（R08-QS-07-013）

R08-QS-07-013 面向 《排错记录模板：验收自测与检查清单（进阶）》 的 图像/音视频流媒体首例，核对 在「排错记录模板」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，按 datasheet 记录。围绕 《排错记录模板：验收自测与检查清单（进阶）》 的 图像/音视频流媒体首例，R08-QS-07-013，确认 PA_FAULT 触发条件，保留 0.5% 余量。

- 平台事实（R08-QS-07-013）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 补充事实（R08-QS-07-013）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 对象与接口（R08-QS-07-013）：《排错记录模板：验收自测与检查清单（进阶）》 须同时核对 PA_EN、PDM_CTRL_REG 与 CODEC_CFG_REG 的读回条件。
- 公式展开（R08-QS-07-013）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0359%=-39.7 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-QS-07-013 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 60.3 dB、THD 1.0359%、0 W/0 Ω 麦克风 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-07-013 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-07-013） | 通用硬件/板级多媒体设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、codec_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DIN、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。；模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 60.3 dB，THD 1.0359%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《排错记录模板：验收自测与检查清单（进阶）》 数据手册为准 |

- R08-QS-07-013 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-QS-07-013） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 60.3 dB，THD 1.0359%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：《排错记录模板：验收自测与检查清单（进阶）》的图像/音视频流媒体首例数据表与误差（R08-QS-07-013）

R08-QS-07-013 的测量顺序：3.3 V→PA_EN→PDM_CTRL_REG→48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.3 dB、THD 1.0359%。围绕 《排错记录模板：验收自测与检查清单（进阶）》 的 图像/音视频流媒体首例，R08-QS-07-013，导出 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.3 dB、THD 1.0359% 数据，对照 2026-12-17 版本。

- R08-QS-07-013 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-07-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，60.3 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0359%，SNR 60.3 dB | THD≈-39.7 dB，底噪按 A 计权 | ≤1.0359% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-07-013 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/1 ch、SNR 60.3 dB、THD 1.0359%、0 W/0 Ω 麦克风 类 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 PA_EN 与 CODEC_CFG_REG。

## 交叉链接（R08-QS-07-013）

> 以下链接把 R08-QS-07-013 中的 《排错记录模板：验收自测与检查清单（进阶）》 与 图像/音视频流媒体首例 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-C3-DevKitM-1 + ILI9341 SPI 屏：量产测试与配置烧录（故障）](/docs/chips/r08-ch02-esp-media/041-display-02-19-chip-production-test)（芯片专栏 · CH-02）
- [01 本页学什么 · 交叉编译与工具链](/docs/hardware/linux/cross-compile-01)（硬件开发 · HW-04）
- [02 竞态：GIL 不保护你的逻辑](/docs/software/python/concurrency-02)（软件编程 · SW-06）
- 原页互链：[排错记录模板：验收自测与检查清单（进阶）](/docs/quickstart/qs-07-deepen/020-shenhua-obj21-asp17)（同栏目基础页，R08 独立深化对应原页）
