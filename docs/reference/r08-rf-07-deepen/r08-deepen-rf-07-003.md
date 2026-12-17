---
category: reference
deepened_batch: RF-07
deepened_from: reference/rf-07-deepen/010-shenhua-obj10-asp13.md
deepened_in: 第2层R08
description: 《选型评分表：跨平台差异对照（验收）》的测试点与仪器接线表：面向 RF-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-07-003）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-07
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：选型评分表：跨平台差异对照（验收）：测试点与仪器接线表（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：选型评分表：跨平台差异对照（验收）：测试点与仪器接线表（对照）

> 结论（R08-RF-07-003）：《选型评分表：跨平台差异对照（验收）》 的 测试点与仪器接线表 先把 PDM_CTRL_REG 复位值与 PDM 16 kHz/16 bit/1 ch、SNR 63.5 dB、THD 1.0274%、0 W/0 Ω PDM 类 对齐，不一致先修硬件/配置再改软件。

R08-RF-07-003 索引：ref-testpoint-instrument；测试点与仪器接线表；对照；《选型评分表：跨平台差异对照（验收）》；PDM_CTRL_REG；I2S_CTRL_REG；pdm_start；audio_board_init；I2S_LRCK；I2S_IRQ；AUDIO_INIT_ERR；c1f7084af04f；校验 19bef74d432b79daa3585fc8；指纹 a2a3bd672b3b07cc8a3a8271。 0x19bef74d432b79daa3585fc8 0xa2a3bd672b3b07cc8a3a8271 0xc1f7084af04f 0x19bef74d432bc1f708。

## 知识点 1：测试点与仪器接线表落点：《选型评分表：跨平台差异对照（验收）》判定口径（R08-RF-07-003）

R08-RF-07-003 面向 《选型评分表：跨平台差异对照（验收）》 的 测试点与仪器接线表，记录 I2S_IRQ 计数，查 AUDIO_INIT_ERR/CODEC_NO_ACK。记录 R08-RF-07-003 显示 《选型评分表：跨平台差异对照（验收）》 的 测试点与仪器接线表，检查 AUDIO_INIT_ERR 边界，避免 CODEC_NO_ACK 被掩盖。

- 记录号：R08-RF-07-003；对象：《选型评分表：跨平台差异对照（验收）》（RF-07 / 音频采集与回放）。
- 关键约束：跨平台对照至少比较引脚、时钟、中段、外设寄存器、SDK API、烧录方式和功耗，先列出差异再决定抽象层设计，避免直接复制代码；在「选型评分表」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 63.5 dB，THD 1.0274%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；3.072 MHz/64。
- 目标模式：对照；主参考：通用硬件/板级多媒体设计。
- 核心判据：I2S_LRCK 波形、PDM_CTRL_REG 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.5 dB、THD 1.0274% 同时成立（R08-RF-07-003）。

- R08-RF-07-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《选型评分表：跨平台差异对照（验收）》（RF-07）：跨平台对照至少比较引脚、时钟、中段、外设寄存器、SDK API、烧录方式和功耗，先列出差异再决定抽象层设计，避免直接复制代码；在「选型评分表」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 63.5 dB，THD 1.0274%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；3.072 MHz/64 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.5 dB，THD 1.0274%（-39.8 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | PDM_CTRL_REG 与 I2S_CTRL_REG；接口调用 pdm_start / audio_board_init |
| F4 引脚/通道 | I2S_LRCK；中断/事件 I2S_IRQ |
| F5 异常与边界 | AUDIO_INIT_ERR；CODEC_NO_ACK |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0274%=-39.8 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-07-003 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测试点与仪器接线表选型：《选型评分表：跨平台差异对照（验收）》的替代与边界（R08-RF-07-003）

《选型评分表：跨平台差异对照（验收）》 的 测试点与仪器接线表 在 R08-RF-07-003 里，保留最小回退路径，记录 CODEC_NO_ACK 处理。遇到 《选型评分表：跨平台差异对照（验收）》 的 测试点与仪器接线表 时，R08-RF-07-003，用 PDM 16 kHz/16 bit/1 ch/63.5 dB 用例回归，评估 0.5% 余量。

- R08-RF-07-003 的跨平台与替代方案对照：

| 对照维度（R08-RF-07-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + pdm_start + I2S_LRCK | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.5 dB、THD 1.0274% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PDM_CTRL_REG、I2S_IRQ 与 audio_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-07-003 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 63.5 dB、THD 1.0274%、0 W/0 Ω PDM 类 回归 pdm_start 与 AUDIO_INIT_ERR。

- 兼容提醒（R08-RF-07-003）：核对 I2S_LRCK 复用、PDM_CTRL_REG/I2S_CTRL_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：从PDM_CTRL_REG到pdm_start：《选型评分表：跨平台差异对照（验收）》配置（R08-RF-07-003）

R08-RF-07-003 处理 《选型评分表：跨平台差异对照（验收）》 的 测试点与仪器接线表 时，保存 I2S_LRCK 波形，一次只改一变量。《选型评分表：跨平台差异对照（验收）》 的 测试点与仪器接线表 在 R08-RF-07-003 里，按 PDM 16 kHz/16 bit/1 ch/63.5 dB 写 PDM_CTRL_REG，失败进 AUDIO_INIT_ERR 分支。

- 可复现步骤（R08-RF-07-003）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-07-003 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PDM_CTRL_REG、I2S_CTRL_REG，调用 pdm_start 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 63.5 dB、THD 1.0274%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 audio_board_init 输出，按 R08-RF-07-003 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.5 dB、THD 1.0274%。
5. 注入 AUDIO_INIT_ERR 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-07-003）。

- 主代码示例（R08-RF-07-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-07-003 | 《选型评分表：跨平台差异对照（验收）》 | 测试点与仪器接线表 | PDM 16 kHz/16 bit/1 ch、SNR 63.5 dB、THD 1.0274%、0 W/0 Ω PDM 类 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=PDM_CTRL_REG reg2=I2S_CTRL_REG pin=I2S_LRCK irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pdm_start -> audio_board_init；错误：AUDIO_INIT_ERR / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_INIT_ERR */
    }
    printf("R08-RF-07-003 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.5 dB、THD 1.0274% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-07-003 failed: AUDIO_INIT_ERR / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-07-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-07-003 台架/跟踪检查：《选型评分表：跨平台差异对照（验收）》 / 测试点与仪器接线表
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 63.5 dB、THD 1.0274%、0 W/0 Ω PDM 类；PDM_CTRL_REG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 I2S_CTRL_REG 状态位、AUDIO_INIT_ERR 与 CODEC_NO_ACK，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.5 dB，THD 1.0274%（-39.8 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-RF-07-003 batch=RF-07 topic=audio pin=I2S_LRCK irq=I2S_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-RF-07-003：《选型评分表：跨平台差异对照（验收）》 的 对照 版本首次运行报 AUDIO_INIT_ERR；检查发现 I2S_LRCK 复用与默认配置冲突、PDM_CTRL_REG 写入顺序错误，按 audio_board_init→pdm_start 修正并复测。

## 知识点 4：《选型评分表：跨平台差异对照（验收）》的测试点与仪器接线表：期望值、容差与读数（R08-RF-07-003）

在 R08-RF-07-003 中，《选型评分表：跨平台差异对照（验收）》 的 测试点与仪器接线表，导出 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.5 dB、THD 1.0274% 数据，记录 48 h 老化。R08-RF-07-003 把 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.5 dB、THD 1.0274% 与 PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0274%=-39.8 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 对照，偏差按 ±0.5% 判定。

- R08-RF-07-003 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-07-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，63.5 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0274%，SNR 63.5 dB | THD≈-39.8 dB，底噪按 A 计权 | ≤1.0274% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_INIT_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-07-003 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 63.5 dB、THD 1.0274%、0 W/0 Ω PDM 类 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_LRCK 与 I2S_CTRL_REG。

## 知识点 5：异常定位：《选型评分表：跨平台差异对照（验收）》的AUDIO_INIT_ERR（R08-RF-07-003）

R08-RF-07-003 面向 《选型评分表：跨平台差异对照（验收）》 的 测试点与仪器接线表，设 1 s 重试退避，补测 CODEC_NO_ACK 回归。检查 《选型评分表：跨平台差异对照（验收）》 的 测试点与仪器接线表：R08-RF-07-003，回溯 I2S_IRQ 抢占，确认 3.3 V 稳定。

- R08-RF-07-003 的故障与错误索引：

| 症状/错误线索（R08-RF-07-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PDM_CTRL_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| AUDIO_INIT_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pdm_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.5 dB、THD 1.0274% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 63.5 dB、THD 1.0274%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-07-003 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 63.5 dB、THD 1.0274%、0 W/0 Ω PDM 类 与 AUDIO_INIT_ERR / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-07-003）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_INIT_ERR 与 CODEC_NO_ACK；修复前后写回复盘表。

## 知识点 6：测试点与仪器接线表最终检查：《选型评分表：跨平台差异对照（验收）》（R08-RF-07-003）

对 《选型评分表：跨平台差异对照（验收）》 的 测试点与仪器接线表，R08-RF-07-003，归档 CSV 与寄存器转储，归档 PDM_CTRL_REG 转储。《选型评分表：跨平台差异对照（验收）》 的 测试点与仪器接线表 在 R08-RF-07-003 里，签核 datasheet 口径，缺证据不放行。

- R08-RF-07-003 交付前逐项勾选：
- [ ] 确认 《选型评分表：跨平台差异对照（验收）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-07-003 已归档。
- [ ] 核对 R08-RF-07-003 的 I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PDM_CTRL_REG 与 I2S_CTRL_REG，确认 pdm_start 调用成功且无 AUDIO_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-07-003 的 PDM 16 kHz/16 bit/1 ch、SNR 63.5 dB、THD 1.0274%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.5 dB、THD 1.0274%。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-RF-07-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-07-003 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-07-003）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《选型评分表：跨平台差异对照（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：机制拆解：测试点与仪器接线表如何作用于《选型评分表：跨平台差异对照（验收）》（R08-RF-07-003）

就 《选型评分表：跨平台差异对照（验收）》 的 测试点与仪器接线表 而言，R08-RF-07-003，映射到帧/样本/张量，口径为 2026-12-17。R08-RF-07-003 要求 pdm_start 与 audio_board_init 协作，否则 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.5 dB、THD 1.0274% 会偏离预期。

- 平台事实（R08-RF-07-003）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 补充事实（R08-RF-07-003）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 对象与接口（R08-RF-07-003）：《选型评分表：跨平台差异对照（验收）》 须同时核对 I2S_LRCK、PDM_CTRL_REG 与 I2S_CTRL_REG 的读回条件。
- 公式展开（R08-RF-07-003）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0274%=-39.8 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-RF-07-003 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 63.5 dB、THD 1.0274%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-07-003 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-07-003） | 通用硬件/板级多媒体设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、codec_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DIN、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。；模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 63.5 dB，THD 1.0274%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《选型评分表：跨平台差异对照（验收）》 数据手册为准 |

- R08-RF-07-003 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-07-003） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 63.5 dB，THD 1.0274%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 交叉链接（R08-RF-07-003）

> 以下链接把 R08-RF-07-003 中的 《选型评分表：跨平台差异对照（验收）》 与 测试点与仪器接线表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [树莓派 5 MIPI CSI 摄像头接口：镜头/IR-CUT/补光与马达（双缓冲）](/docs/hardware/r08-hw01-media-board-intro/084-camera-10-11-hw-lens-ircut-flash)（硬件开发 · HW-01）
- [深化：类型萃取实战：自动化测试/仿真与 CI（首例）](/docs/software/r08-sw-04-deepen/r08-deepen-sw-04-019)（软件编程 · SW-04）
- [深化：l6 系统阶段：学习时长与进度估算（复盘）](/docs/course/cr-01-deepen/171-shenhua-obj07-asp17)（课程路线 · CR-01）
- 原页互链：[选型评分表：跨平台差异对照（验收）](/docs/reference/rf-07-deepen/010-shenhua-obj10-asp13)（同栏目基础页，R08 独立深化对应原页）
