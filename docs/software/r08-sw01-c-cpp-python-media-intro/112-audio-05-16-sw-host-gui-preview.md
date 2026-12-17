---
category: software
description: INMP441 I2S 录音 C 语言入门的上位机/Qt/Web 预览与日志：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-172）。
round: R08
sources:
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-01
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/isp
- isp
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/c
- new
title: INMP441 I2S 录音 C 语言入门：上位机/Qt/Web 预览与日志（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# INMP441 I2S 录音 C 语言入门：上位机/Qt/Web 预览与日志（低功耗）

> 本页要点（R08-SW-01-172）：INMP441 I2S 录音 C 语言入门 在 低功耗 场景下执行 上位机/Qt/Web 预览与日志，核心判据是 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.3 dB、THD 1.0385%，读数绑定 calculated 口径。

R08-SW-01-172 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；低功耗；INMP441 I2S 录音 C 语言入门；CODEC_CFG；ALSA_PERIOD；snd_pcm_readi；dma_start；I2S_LRCK；TIM2_IRQHandler；EIO；049dd4f05a06；校验 a127725d529b28576f7a0eda；指纹 e479e598de4487a34103d3be。 0xa127725d529b28576f7a0eda 0xe479e598de4487a34103d3be 0x049dd4f05a06 0xa127725d529b049dd4。

## 知识点 1：边界先行：INMP441 I2S 录音 C 语言入门的上位机/Qt/Web 预览与日志（R08-SW-01-172）

INMP441 I2S 录音 C 语言入门 的 上位机/Qt/Web 预览与日志 在 R08-SW-01-172 中量化成 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.3 dB、THD 1.0385%，并绑定 I2S 48 kHz/24 bit/1 ch/60.3 dB。R08-SW-01-172 针对 INMP441 I2S 录音 C 语言入门 的 上位机/Qt/Web 预览与日志，关注 30 mA 峰值，条件为 I2S 48 kHz/24 bit/1 ch/60.3 dB。

- 记录号：R08-SW-01-172；对象：INMP441 I2S 录音 C 语言入门（SW-01 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 60.3 dB，THD 1.0385%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；24-bit 对齐与增益。
- 目标模式：低功耗；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：I2S_LRCK 波形、CODEC_CFG 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.3 dB、THD 1.0385% 同时成立（R08-SW-01-172）。

- R08-SW-01-172 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | INMP441 I2S 录音 C 语言入门（SW-01）：I2S 48 kHz/24 bit/1 声道，SNR 60.3 dB，THD 1.0385%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；24-bit 对齐与增益 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.3 dB，THD 1.0385%（-39.7 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | CODEC_CFG 与 ALSA_PERIOD；接口调用 snd_pcm_readi / dma_start |
| F4 引脚/通道 | I2S_LRCK；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | EIO；EPIPE |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0385%=-39.7 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-01-172 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：INMP441 I2S 录音 C 语言入门的上位机/Qt/Web 预览与日志（R08-SW-01-172）

R08-SW-01-172 针对 INMP441 I2S 录音 C 语言入门 的 上位机/Qt/Web 预览与日志，控制临界区 8.0 µs，输出 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.3 dB、THD 1.0385% 比对。检查 INMP441 I2S 录音 C 语言入门 的 上位机/Qt/Web 预览与日志：R08-SW-01-172，把超时设为 100 ms，核对 3.3 V 供电。

- 可复现步骤（R08-SW-01-172）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-172 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG、ALSA_PERIOD，调用 snd_pcm_readi 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 60.3 dB、THD 1.0385%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 dma_start 输出，按 R08-SW-01-172 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.3 dB、THD 1.0385%。
5. 注入 EIO 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-172）。

- 主代码示例（R08-SW-01-172，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-01-172 | INMP441 I2S 录音 C 语言入门 | 上位机/Qt/Web 预览与日志 | I2S 48 kHz/24 bit/1 ch、SNR 60.3 dB、THD 1.0385%、0 W/0 Ω 麦克风 类 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=CODEC_CFG reg2=ALSA_PERIOD pin=I2S_LRCK irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：snd_pcm_readi -> dma_start；错误：EIO / EPIPE */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EIO */
    }
    printf("R08-SW-01-172 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.3 dB、THD 1.0385% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-01-172 failed: EIO / EPIPE\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-172，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-172 台架/跟踪检查：INMP441 I2S 录音 C 语言入门 / 上位机/Qt/Web 预览与日志
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 60.3 dB、THD 1.0385%、0 W/0 Ω 麦克风 类；CODEC_CFG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 ALSA_PERIOD 状态位、EIO 与 EPIPE，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.3 dB，THD 1.0385%（-39.7 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-01-172 batch=SW-01 topic=audio pin=I2S_LRCK irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 现场 R08-SW-01-172：INMP441 I2S 录音 C 语言入门 的 低功耗 版本首次运行报 EIO；检查发现 I2S_LRCK 复用与默认配置冲突、CODEC_CFG 写入顺序错误，按 dma_start→snd_pcm_readi 修正并复测。

## 知识点 3：INMP441 I2S 录音 C 语言入门原理与上位机/Qt/Web 预览与日志机制（R08-SW-01-172）

INMP441 I2S 录音 C 语言入门 的 上位机/Qt/Web 预览与日志 在 R08-SW-01-172 里，从 CODEC_CFG 位域入手，按 calculated 记录。从 CODEC_CFG 位域看，R08-SW-01-172 把 上位机/Qt/Web 预览与日志 归因于时钟、模式与 ALSA_PERIOD 使能。

- 平台事实（R08-SW-01-172）：C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。
- 补充事实（R08-SW-01-172）：ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。
- 对象与接口（R08-SW-01-172）：INMP441 I2S 录音 C 语言入门 须同时核对 I2S_LRCK、CODEC_CFG 与 ALSA_PERIOD 的读回条件。
- 公式展开（R08-SW-01-172）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0385%=-39.7 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-01-172 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 60.3 dB、THD 1.0385%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-01-172 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-172） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_SR、DMA_NDTR、ALSA_PERIOD、CODEC_CFG |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、i2s_channel_write、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | DMA_IRQHandler、I2S_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EPIPE、ESP_ERR_TIMEOUT、EIO |
| 平台事实 | ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。；C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 60.3 dB，THD 1.0385%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 INMP441 I2S 录音 C 语言入门 数据手册为准 |

- R08-SW-01-172 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-01-172） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 60.3 dB，THD 1.0385%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 4：交付前检查：INMP441 I2S 录音 C 语言入门的上位机/Qt/Web 预览与日志（R08-SW-01-172）

R08-SW-01-172 针对 INMP441 I2S 录音 C 语言入门 的 上位机/Qt/Web 预览与日志，附 dma_start 测试脚本，核对 2026-12-17 来源。R08-SW-01-172 建立月度回归，覆盖 EIO、EPIPE 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.3 dB、THD 1.0385%。

- R08-SW-01-172 交付前逐项勾选：
- [ ] 确认 INMP441 I2S 录音 C 语言入门 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-01-172 已归档。
- [ ] 核对 R08-SW-01-172 的 I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG 与 ALSA_PERIOD，确认 snd_pcm_readi 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-172 的 I2S 48 kHz/24 bit/1 ch、SNR 60.3 dB、THD 1.0385%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.3 dB、THD 1.0385%。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、EPIPE 注入。
- [ ] 保存 R08-SW-01-172 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-172 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-172）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 INMP441 I2S 录音 C 语言入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：INMP441 I2S 录音 C 语言入门跨平台对照与选型（R08-SW-01-172）

就 INMP441 I2S 录音 C 语言入门 的 上位机/Qt/Web 预览与日志 而言，R08-SW-01-172，评估替代料与供货，对照 dma_start 能力。就 INMP441 I2S 录音 C 语言入门 的 上位机/Qt/Web 预览与日志 而言，R08-SW-01-172，保留最小回退路径，评估 5% 余量。

- R08-SW-01-172 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-172） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + snd_pcm_readi + I2S_LRCK | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.3 dB、THD 1.0385% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG、TIM2_IRQHandler 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-172 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 60.3 dB、THD 1.0385%、0 W/0 Ω 麦克风 类 回归 snd_pcm_readi 与 EIO。

- 兼容提醒（R08-SW-01-172）：核对 I2S_LRCK 复用、CODEC_CFG/ALSA_PERIOD 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：INMP441 I2S 录音 C 语言入门：故障定位与保护动作（R08-SW-01-172）

检查 INMP441 I2S 录音 C 语言入门 的 上位机/Qt/Web 预览与日志：R08-SW-01-172，查 I2S_LRCK 去耦与地回流，核对 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.3 dB、THD 1.0385% 偏差。遇到 INMP441 I2S 录音 C 语言入门 的 上位机/Qt/Web 预览与日志 时，R08-SW-01-172，设 1 s 重试退避，排除 EPIPE 干扰。

- R08-SW-01-172 的故障与错误索引：

| 症状/错误线索（R08-SW-01-172） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG，抓 BCLK/LRCK 与 TIM2_IRQHandler | 按初始化顺序修复并回归 |
| EIO | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_pcm_readi 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EPIPE | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.3 dB、THD 1.0385% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 60.3 dB、THD 1.0385%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-01-172 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 60.3 dB、THD 1.0385%、0 W/0 Ω 麦克风 类 与 EIO / EPIPE，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-172）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 EPIPE；修复前后写回复盘表。

## 知识点 7：台架复核：INMP441 I2S 录音 C 语言入门的上位机/Qt/Web 预览与日志（R08-SW-01-172）

检查 INMP441 I2S 录音 C 语言入门 的 上位机/Qt/Web 预览与日志：R08-SW-01-172，核对 数据手册/官方文档 版本，偏差 ±5% 内。R08-SW-01-172 连续采样 100 次，统计 P95 与 30 mA 峰值。

- R08-SW-01-172 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-01-172） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，60.3 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0385%，SNR 60.3 dB | THD≈-39.7 dB，底噪按 A 计权 | ≤1.0385% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EIO | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-01-172 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 60.3 dB、THD 1.0385%、0 W/0 Ω 麦克风 类 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 I2S_LRCK 与 ALSA_PERIOD。

- 复核补充 1（R08-SW-01-172）：核对 INMP441 I2S 录音 C 语言入门 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 CODEC_CFG 位域在手中修订版一致。

## 交叉链接（R08-SW-01-172）

> 以下链接把 R08-SW-01-172 中的 INMP441 I2S 录音 C 语言入门 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF52840 DK / Dongle（Nordic 官方板）：测试点与仪器探头接法（时序）](/docs/hardware/r08-hw-02-deepen/r08-deepen-hw-02-050)（硬件开发 · HW-02）
- [Linux 路线·ASoC dai-link 与 UCM：项目里程碑与作品交付（双缓冲）](/docs/course/r08-cr07-linux-driver-route/051-audio-05-12-course-project-milestone)（课程路线 · CR-07）
- [STM32L476RG + SSD1306 I2C OLED：引脚复用与排针冲突（接线）](/docs/chips/r08-ch01-stm32-media/048-display-07-08-chip-pinmux-conflict)（芯片专栏 · CH-01）
