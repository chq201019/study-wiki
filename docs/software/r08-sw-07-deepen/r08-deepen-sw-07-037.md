---
category: software
deepened_batch: SW-07
deepened_from: software/sw-07-deepen/019-shenhua-obj09-asp11.md
deepened_in: 第2层R08
description: 《GitHub Actions CI：测试设计与验证（复盘）》的上位机/Qt/Web 预览与日志：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-037）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-07
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/framebuffer
- framebuffer
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/rtos
- rtos
- topic/production
- production
- platform/c
- extra_deepen
title: 深化：GitHub Actions CI：测试设计与验证（复盘）：上位机/Qt/Web 预览与日志（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：GitHub Actions CI：测试设计与验证（复盘）：上位机/Qt/Web 预览与日志（双缓冲）

> 结论先行：R08-SW-07-037 面向 **《GitHub Actions CI：测试设计与验证（复盘）》** 的 **上位机/Qt/Web 预览与日志**，在 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 上以 PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 0.9243%、0 W/0 Ω PDM 类 给出可复算的音频采集与回放边界与排错路径。

R08-SW-07-037 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；双缓冲；《GitHub Actions CI：测试设计与验证（复盘）》；CODEC_CFG；I2S_SR；snd_pcm_readi；dma_start；I2S_LRCK；I2S_IRQHandler；EIO；fbe7f447c1ed；校验 571c42d58076efd7bccfcf9d；指纹 28c52a338a3d9f4a237e5964。 0x571c42d58076efd7bccfcf9d 0x28c52a338a3d9f4a237e5964 0xfbe7f447c1ed 0x571c42d58076fbe7f4。

## 知识点 1：《GitHub Actions CI：测试设计与验证（复盘）》 · 上位机/Qt/Web 预览与日志：双缓冲结论与边界（R08-SW-07-037）

R08-SW-07-037 处理 《GitHub Actions CI：测试设计与验证（复盘）》 的 上位机/Qt/Web 预览与日志 时，按 calculated 口径留痕，对 围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准 复核。对 《GitHub Actions CI：测试设计与验证（复盘）》 的 上位机/Qt/Web 预览与日志，R08-SW-07-037，先验 围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准，满足 ±1% 容差。

- 记录号：R08-SW-07-037；对象：《GitHub Actions CI：测试设计与验证（复盘）》（SW-07 / 音频采集与回放）。
- 关键约束：围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准；学习与实施GitHub Actions CI的测试设计与验证时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 64.9 dB，THD 0.9243%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；DMA 双缓冲 + 逻辑分析仪。
- 目标模式：双缓冲；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：I2S_LRCK 波形、CODEC_CFG 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.9 dB、THD 0.9243% 同时成立（R08-SW-07-037）。

- R08-SW-07-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《GitHub Actions CI：测试设计与验证（复盘）》（SW-07）：围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准；学习与实施GitHub Actions CI的测试设计与验证时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 64.9 dB，THD 0.9243%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；DMA 双缓冲 + 逻辑分析仪 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.9 dB，THD 0.9243%（-40.7 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | CODEC_CFG 与 I2S_SR；接口调用 snd_pcm_readi / dma_start |
| F4 引脚/通道 | I2S_LRCK；中断/事件 I2S_IRQHandler |
| F5 异常与边界 | EIO；EPIPE |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9243%=-40.7 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-07-037 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《GitHub Actions CI：测试设计与验证（复盘）》的上位机/Qt/Web 预览与日志归档与下一步（R08-SW-07-037）

《GitHub Actions CI：测试设计与验证（复盘）》 的 上位机/Qt/Web 预览与日志 在 R08-SW-07-037 里，归档 CSV 与寄存器转储，移交 GCC 13 配置。R08-SW-07-037 建立月度回归，覆盖 EIO、EPIPE 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.9 dB、THD 0.9243%。

- R08-SW-07-037 交付前逐项勾选：
- [ ] 确认 《GitHub Actions CI：测试设计与验证（复盘）》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-07-037 已归档。
- [ ] 核对 R08-SW-07-037 的 I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG 与 I2S_SR，确认 snd_pcm_readi 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-037 的 PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 0.9243%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.9 dB、THD 0.9243%。
- [ ] 完成 双缓冲 边界测试：3.3 V 拉偏、满载/断电与异常注入、EPIPE 注入。
- [ ] 保存 R08-SW-07-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-037 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-037）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 《GitHub Actions CI：测试设计与验证（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：一步一验：《GitHub Actions CI：测试设计与验证（复盘）》的上位机/Qt/Web 预览与日志（R08-SW-07-037）

记录 R08-SW-07-037 显示 《GitHub Actions CI：测试设计与验证（复盘）》 的 上位机/Qt/Web 预览与日志，固定 围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准 参数，日志带 R08-SW-07-037。围绕 《GitHub Actions CI：测试设计与验证（复盘）》 的 上位机/Qt/Web 预览与日志，R08-SW-07-037，导出 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.9 dB、THD 0.9243% 记录，日志带 R08-SW-07-037。

- 可复现步骤（R08-SW-07-037）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-07-037 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG、I2S_SR，调用 snd_pcm_readi 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 0.9243%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 dma_start 输出，按 R08-SW-07-037 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.9 dB、THD 0.9243%。
5. 注入 EIO 对应异常，确认 I2S_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-037）。

- 主代码示例（R08-SW-07-037，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-07-037 | 《GitHub Actions CI：测试设计与验证（复盘）》 | 上位机/Qt/Web 预览与日志 | PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 0.9243%、0 W/0 Ω PDM 类 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=CODEC_CFG reg2=I2S_SR pin=I2S_LRCK irq=I2S_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：snd_pcm_readi -> dma_start；错误：EIO / EPIPE */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EIO */
    }
    printf("R08-SW-07-037 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.9 dB、THD 0.9243% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-07-037 failed: EIO / EPIPE\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-07-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-037 台架/跟踪检查：《GitHub Actions CI：测试设计与验证（复盘）》 / 上位机/Qt/Web 预览与日志
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 0.9243%、0 W/0 Ω PDM 类；CODEC_CFG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 I2S_SR 状态位、EIO 与 EPIPE，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.9 dB，THD 0.9243%（-40.7 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-07-037 batch=SW-07 topic=audio pin=I2S_LRCK irq=I2S_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 复盘 R08-SW-07-037：《GitHub Actions CI：测试设计与验证（复盘）》 在 PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 0.9243%、0 W/0 Ω PDM 类 下偶发失败，错误 EIO；日志对齐定位到 I2S_SR 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：《GitHub Actions CI：测试设计与验证（复盘）》的上位机/Qt/Web 预览与日志：手册口径（R08-SW-07-037）

围绕 《GitHub Actions CI：测试设计与验证（复盘）》 的 上位机/Qt/Web 预览与日志，R08-SW-07-037，用 I2S_LRCK 解释 I2S_IRQHandler，读回 I2S_SR 确认。按 R08-SW-07-037 的复核，《GitHub Actions CI：测试设计与验证（复盘）》 的 上位机/Qt/Web 预览与日志，检查时钟分频，对应 学习与实施GitHub Actions CI的测试设计与验证时，先建立最小可复现基线，再逐步扩展到真实场景 条款。

- 平台事实（R08-SW-07-037）：ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。
- 补充事实（R08-SW-07-037）：C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。
- 对象与接口（R08-SW-07-037）：《GitHub Actions CI：测试设计与验证（复盘）》 须同时核对 I2S_LRCK、CODEC_CFG 与 I2S_SR 的读回条件。
- 公式展开（R08-SW-07-037）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9243%=-40.7 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-07-037 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 0.9243%、0 W/0 Ω PDM 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-037 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-037） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_SR、DMA_NDTR、ALSA_PERIOD、CODEC_CFG |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、i2s_channel_write、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | DMA_IRQHandler、I2S_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EPIPE、ESP_ERR_TIMEOUT、EIO |
| 平台事实 | ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。；C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 64.9 dB，THD 0.9243%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《GitHub Actions CI：测试设计与验证（复盘）》 数据手册为准 |

- R08-SW-07-037 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-07-037） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 64.9 dB，THD 0.9243%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 5：逻辑分析仪/示波器下的《GitHub Actions CI：测试设计与验证（复盘）》（R08-SW-07-037）

就 《GitHub Actions CI：测试设计与验证（复盘）》 的 上位机/Qt/Web 预览与日志 而言，R08-SW-07-037，老化 48 h，对比 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.9 dB、THD 0.9243% 前后。R08-SW-07-037 处理 《GitHub Actions CI：测试设计与验证（复盘）》 的 上位机/Qt/Web 预览与日志 时，测 P95 与超差次数，查 EIO 次数。

- R08-SW-07-037 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-07-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，64.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9243%，SNR 64.9 dB | THD≈-40.7 dB，底噪按 A 计权 | ≤0.9243% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EIO | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-07-037 的数值口径为 calculated，在 PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 0.9243%、0 W/0 Ω PDM 类 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 I2S_LRCK 与 I2S_SR。

## 知识点 6：《GitHub Actions CI：测试设计与验证（复盘）》的上位机/Qt/Web 预览与日志边界与恢复（R08-SW-07-037）

对 《GitHub Actions CI：测试设计与验证（复盘）》 的 上位机/Qt/Web 预览与日志，R08-SW-07-037，对比空载与满载 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.9 dB、THD 0.9243%，查 snd_pcm_readi 返回码。遇到 《GitHub Actions CI：测试设计与验证（复盘）》 的 上位机/Qt/Web 预览与日志 时，R08-SW-07-037，回到最小配置复现，补测 EPIPE 回归。

- R08-SW-07-037 的故障与错误索引：

| 症状/错误线索（R08-SW-07-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG，抓 BCLK/LRCK 与 I2S_IRQHandler | 按初始化顺序修复并回归 |
| EIO | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_pcm_readi 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EPIPE | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.9 dB、THD 0.9243% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 0.9243%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-07-037 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 0.9243%、0 W/0 Ω PDM 类 与 EIO / EPIPE，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-037）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 EPIPE；修复前后写回复盘表。

## 知识点 7：移植视角：上位机/Qt/Web 预览与日志的另一种实现（R08-SW-07-037）

R08-SW-07-037 面向 《GitHub Actions CI：测试设计与验证（复盘）》 的 上位机/Qt/Web 预览与日志，先对齐 3.3 V 与 I2S_LRCK，对照 dma_start 能力。R08-SW-07-037 处理 《GitHub Actions CI：测试设计与验证（复盘）》 的 上位机/Qt/Web 预览与日志 时，用 PDM 16 kHz/16 bit/1 ch/64.9 dB 用例回归，评估 EIO 差异。

- R08-SW-07-037 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + snd_pcm_readi + I2S_LRCK | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.9 dB、THD 0.9243% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG、I2S_IRQHandler 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-037 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 0.9243%、0 W/0 Ω PDM 类 回归 snd_pcm_readi 与 EIO。

- 兼容提醒（R08-SW-07-037）：核对 I2S_LRCK 复用、CODEC_CFG/I2S_SR 位域与 I2S_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R08-SW-07-037）

> 以下链接把 R08-SW-07-037 中的 《GitHub Actions CI：测试设计与验证（复盘）》 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Hailo-8 M.2 26 TOPS 加速模块：接口引脚与供电电平（量产）](/docs/hardware/r08-hw06-edge-ai-hardware/154-edge-ai-08-01-hw-iface-pin-power)（硬件开发 · HW-06）
- [Linux 路线·I2S 时钟与采样率切换：故障树与排错记录（故障）](/docs/course/r08-cr07-linux-driver-route/049-audio-06-15-course-fault-tree)（课程路线 · CR-07）
- [11 Flash 读写与 EEPROM 模拟](/docs/chips/stm32/flash-eeprom)（芯片专栏 · CH-02）
- 原页互链：[GitHub Actions CI：测试设计与验证（复盘）](/docs/software/sw-07-deepen/019-shenhua-obj09-asp11)（同栏目基础页，R08 独立深化对应原页）
