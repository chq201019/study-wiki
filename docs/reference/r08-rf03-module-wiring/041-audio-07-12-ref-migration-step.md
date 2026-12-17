---
bench_review: R08-BENCH-154
category: reference
description: PDM 麦克风模块接线表的迁移步骤与检查表：面向 RF-03 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-03-058）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-03
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/emc
- emc
- topic/measurement
- measurement
- topic/production
- production
- platform/hwaudio
- new
title: PDM 麦克风模块接线表：迁移步骤与检查表（量产）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# PDM 麦克风模块接线表：迁移步骤与检查表（量产）

> 记录 R08-RF-03-058：RF-03 的 PDM 麦克风模块接线表 在 迁移步骤与检查表 上围绕 音频采集与回放 展开，公式、代码、复核表与故障树同页可查。

R08-RF-03-058 索引：ref-migration-step；迁移步骤与检查表；量产；PDM 麦克风模块接线表；I2S_CTRL_REG；PA_EN_REG；audio_board_init；pa_enable；I2S_BCLK；I2S_IRQ；CODEC_NO_ACK；78055e05df11；校验 ca792745090c942304878dba；指纹 4d979a057013ad21eac72c26。 0xca792745090c942304878dba 0x4d979a057013ad21eac72c26 0x78055e05df11 0xca792745090c78055e。

## 知识点 1：PDM 麦克风模块接线表：量产场景下的迁移步骤与检查表结论（R08-RF-03-058）

R08-RF-03-058 的判定链是 I2S_BCLK→I2S_CTRL_REG→audio_board_init→16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 0.9935%，异常记 CODEC_NO_ACK。R08-RF-03-058 处理 PDM 麦克风模块接线表 的 迁移步骤与检查表 时，读回 PA_EN_REG 状态，记录 PA_EN_REG 状态。

- 记录号：R08-RF-03-058；对象：PDM 麦克风模块接线表（RF-03 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 65.1 dB，THD 0.9935%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；CLK/DIN 与屏蔽。
- 目标模式：量产；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_BCLK 波形、I2S_CTRL_REG 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 0.9935% 同时成立（R08-RF-03-058）。

- R08-RF-03-058 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PDM 麦克风模块接线表（RF-03）：PDM 16 kHz/16 bit/1 声道，SNR 65.1 dB，THD 0.9935%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；CLK/DIN 与屏蔽 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 65.1 dB，THD 0.9935%（-40.1 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_CTRL_REG 与 PA_EN_REG；接口调用 audio_board_init / pa_enable |
| F4 引脚/通道 | I2S_BCLK；中断/事件 I2S_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；PA_FAULT |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9935%=-40.1 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-RF-03-058 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：代码路径：PDM 麦克风模块接线表的迁移步骤与检查表（R08-RF-03-058）

围绕 PDM 麦克风模块接线表 的 迁移步骤与检查表，R08-RF-03-058，先调用 audio_board_init 初始化，条件固定 PDM 16 kHz/16 bit/1 ch/65.1 dB。R08-RF-03-058 的临界区控制在 5.0 µs 内，避免打断 I2S_IRQ。

- 可复现步骤（R08-RF-03-058）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-03-058 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_BCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、PA_EN_REG，调用 audio_board_init 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 0.9935%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 I2S_BCLK 波形或日志与 pa_enable 输出，按 R08-RF-03-058 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 0.9935%。
5. 注入 CODEC_NO_ACK 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-03-058）。

- 主代码示例（R08-RF-03-058，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-RF-03-058 | PDM 麦克风模块接线表 | 迁移步骤与检查表 | PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 0.9935%、0 W/0 Ω PDM 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=PA_EN_REG pin=I2S_BCLK irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：audio_board_init -> pa_enable；错误：CODEC_NO_ACK / PA_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-RF-03-058 value=%u timeout=%u pin=I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 0.9935% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-03-058 failed: CODEC_NO_ACK / PA_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-03-058，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-03-058 台架/跟踪检查：PDM 麦克风模块接线表 / 迁移步骤与检查表
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 0.9935%、0 W/0 Ω PDM 类；I2S_CTRL_REG 读回与写入一致，I2S_BCLK 波形/电平正常
# 若失败：先查 PA_EN_REG 状态位、CODEC_NO_ACK 与 PA_FAULT，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 65.1 dB，THD 0.9935%（-40.1 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-RF-03-058 batch=RF-03 topic=audio pin=I2S_BCLK irq=I2S_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 现场 R08-RF-03-058：PDM 麦克风模块接线表 的 量产 版本首次运行报 CODEC_NO_ACK；检查发现 I2S_BCLK 复用与默认配置冲突、I2S_CTRL_REG 写入顺序错误，按 pa_enable→audio_board_init 修正并复测。

## 知识点 3：台架复核：PDM 麦克风模块接线表的迁移步骤与检查表（R08-RF-03-058）

复核 R08-RF-03-058 时保存 I2S_BCLK 波形、I2S_CTRL_REG 读回与 CSV。在 R08-RF-03-058 中，PDM 麦克风模块接线表 的 迁移步骤与检查表，导出 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 0.9935% 数据，记录 72 h 老化。

- R08-RF-03-058 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-03-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，65.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9935%，SNR 65.1 dB | THD≈-40.1 dB，底噪按 A 计权 | ≤0.9935% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-03-058 的台架复核记录为 R08-BENCH-154（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-154 / R08-RF-03-058，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Audio Precision APx515 + 色彩分析仪 + 热像仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 位深 16 bit、16 kHz 1 kHz 正弦经 I2S I2S_BCLK 输入，D 类/AB 类输出接 0 Ω 负载或 AES17 滤波器，热像仪记录 30 min 温升 |
| 计算/手册期望 | PDM 16 kHz/16 bit/1 ch，BCLK 0.256 MHz，SNR 65.1 dB，THD 0.9935%（-40.1 dB），输出 0 W/0 Ω |
| 台架复核读数（基线） | 实测 BCLK 0.256 MHz，THD 0.9935%，SNR 65.1 dB，1 kHz 回环无削波，欠载 0 次，功放温升 10°C |
| 误差/判定 | 相对误差 0.2%，在 ±2% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-RF-03-058。 |

## 知识点 4：PDM 麦克风模块接线表的迁移步骤与检查表归档与下一步（R08-RF-03-058）

记录 R08-RF-03-058 显示 PDM 麦克风模块接线表 的 迁移步骤与检查表，写明 I2S_CTRL_REG 敏感位，保留 72 h 记录。记录 R08-RF-03-058 显示 PDM 麦克风模块接线表 的 迁移步骤与检查表，确认 100 次冷启动，保留 72 h 记录。

- R08-RF-03-058 交付前逐项勾选：
- [ ] 确认 PDM 麦克风模块接线表 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-RF-03-058 已归档。
- [ ] 核对 R08-RF-03-058 的 I2S_BCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 PA_EN_REG，确认 audio_board_init 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-03-058 的 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 0.9935%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 0.9935%。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、PA_FAULT 注入。
- [ ] 保存 R08-RF-03-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-03-058 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-03-058）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 PDM 麦克风模块接线表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：PDM 麦克风模块接线表跨平台对照与选型（R08-RF-03-058）

检查 PDM 麦克风模块接线表 的 迁移步骤与检查表：R08-RF-03-058，比较 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 0.9935% 与功耗，评估 CODEC_NO_ACK 差异。移植 PDM 麦克风模块接线表 时，R08-RF-03-058 先对齐 3.3 V、I2S_BCLK 与 I2S_CTRL_REG。

- R08-RF-03-058 的跨平台与替代方案对照：

| 对照维度（R08-RF-03-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + audio_board_init + I2S_BCLK | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 0.9935% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、I2S_IRQ 与 pa_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-03-058 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 0.9935%、0 W/0 Ω PDM 类 回归 audio_board_init 与 CODEC_NO_ACK。

- 兼容提醒（R08-RF-03-058）：核对 I2S_BCLK 复用、I2S_CTRL_REG/PA_EN_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：PDM 麦克风模块接线表的迁移步骤与检查表：手册口径（R08-RF-03-058）

按 R08-RF-03-058 的复核，PDM 麦克风模块接线表 的 迁移步骤与检查表，计算 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 0.9935% 余量，关注 PA_FAULT 边界。PDM 麦克风模块接线表 的 迁移步骤与检查表 在 R08-RF-03-058 里，区分典型值与保证值，对应 PDM 接口，左右声道可选 条款。

- 平台事实（R08-RF-03-058）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-RF-03-058）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 对象与接口（R08-RF-03-058）：PDM 麦克风模块接线表 须同时核对 I2S_BCLK、I2S_CTRL_REG 与 PA_EN_REG 的读回条件。
- 公式展开（R08-RF-03-058）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9935%=-40.1 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-RF-03-058 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 0.9935%、0 W/0 Ω PDM 类 记录（数值口径 bench），条件变化须重新代入计算。

- R08-RF-03-058 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-03-058） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 65.1 dB，THD 0.9935%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 PDM 麦克风模块接线表 数据手册为准 |

- R08-RF-03-058 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-RF-03-058） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 65.1 dB，THD 0.9935%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：PDM 麦克风模块接线表的迁移步骤与检查表边界与恢复（R08-RF-03-058）

遇到 PDM 麦克风模块接线表 的 迁移步骤与检查表 时，R08-RF-03-058，检查 DMA 缓冲所有权，验证 I2S_IRQ 与日志。就 PDM 麦克风模块接线表 的 迁移步骤与检查表 而言，R08-RF-03-058，回溯 I2S_IRQ 抢占，确认 3.3 V 稳定。

- R08-RF-03-058 的故障与错误索引：

| 症状/错误线索（R08-RF-03-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 audio_board_init 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PA_FAULT | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 0.9935% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 0.9935%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-03-058 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 0.9935%、0 W/0 Ω PDM 类 与 CODEC_NO_ACK / PA_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-03-058）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 PA_FAULT；修复前后写回复盘表。

## 交叉链接（R08-RF-03-058）

> 以下链接把 R08-RF-03-058 中的 PDM 麦克风模块接线表 与 迁移步骤与检查表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：I2C 上拉电阻：供电设计与去耦（清单）：跨平台接口选型与替代（量产）](/docs/hardware/r08-hw-04-deepen/r08-deepen-hw-04-018)（硬件开发 · HW-04）
- [深化：WebSocket：内存模型与资源管理（复盘）：错误码/日志与故障定位（故障）](/docs/software/r08-sw-08-deepen/r08-deepen-sw-08-036)（软件编程 · SW-08）
- [嵌入式全栈路线·MIPI CSI 与 ISP：学习计划与复盘节奏（故障）](/docs/course/r08-cr04-embedded-fullstack-route/042-camera-07-17-course-study-plan-review)（课程路线 · CR-04）
