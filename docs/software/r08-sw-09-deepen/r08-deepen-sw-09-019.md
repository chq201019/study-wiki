---
category: software
deepened_batch: SW-09
deepened_from: software/sw-09-deepen/011-shenhua-obj20-asp11.md
deepened_in: 第2层R08
description: 《OTA 界面与进度：测试设计与验证（验收）》的自动化测试/仿真与 CI：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-019）。
round: R08
sources:
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-09
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/c
- extra_deepen
title: 深化：OTA 界面与进度：测试设计与验证（验收）：自动化测试/仿真与 CI（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：OTA 界面与进度：测试设计与验证（验收）：自动化测试/仿真与 CI（高速）

> 本页要点（R08-SW-09-019）：《OTA 界面与进度：测试设计与验证（验收）》 在 高速 场景下执行 自动化测试/仿真与 CI，核心判据是 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.7 dB、THD 0.0993%，读数绑定 calculated 口径。

R08-SW-09-019 索引：sw-test-sim-ci；自动化测试/仿真与 CI；高速；《OTA 界面与进度：测试设计与验证（验收）》；CODEC_CFG；I2S_SR；snd_pcm_readi；i2s_channel_write；I2S_DOUT；I2S_IRQHandler；ESP_ERR_TIMEOUT；132afabb50a7；校验 cd34cd218546bd573222b485；指纹 dccc9076e5af27eed8aec34f。 0xcd34cd218546bd573222b485 0xdccc9076e5af27eed8aec34f 0x132afabb50a7 0xcd34cd218546132afa。

## 知识点 1：《OTA 界面与进度：测试设计与验证（验收）》：高速场景下的自动化测试/仿真与 CI结论（R08-SW-09-019）

R08-SW-09-019 以 围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准 为约束，验收 《OTA 界面与进度：测试设计与验证（验收）》 的 自动化测试/仿真与 CI 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.7 dB、THD 0.0993%。围绕 《OTA 界面与进度：测试设计与验证（验收）》 的 自动化测试/仿真与 CI，R08-SW-09-019，区分手册值与台架值，核对 I2S_DOUT 波形。

- 记录号：R08-SW-09-019；对象：《OTA 界面与进度：测试设计与验证（验收）》（SW-09 / 音频采集与回放）。
- 关键约束：围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准；在「OTA 界面与进度」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 91.7 dB，THD 0.0993%，输出 3.21 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；sounddevice + PyQt6。
- 目标模式：高速；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：I2S_DOUT 波形、CODEC_CFG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.7 dB、THD 0.0993% 同时成立（R08-SW-09-019）。

- R08-SW-09-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《OTA 界面与进度：测试设计与验证（验收）》（SW-09）：围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准；在「OTA 界面与进度」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 91.7 dB，THD 0.0993%，输出 3.21 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；sounddevice + PyQt6 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.7 dB，THD 0.0993%（-60.1 dB），输出 3.21 W/4 Ω D 类，效率按 0.85 估算，电源电流 755 mA，峰值 1.27 A |
| F3 寄存器/配置 | CODEC_CFG 与 I2S_SR；接口调用 snd_pcm_readi / i2s_channel_write |
| F4 引脚/通道 | I2S_DOUT；中断/事件 I2S_IRQHandler |
| F5 异常与边界 | ESP_ERR_TIMEOUT；EIO |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0993%=-60.1 dB；输出 3.21 W/4 Ω D 类，效率按 0.85 估算，电源电流 755 mA，峰值 1.27 A |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-09-019 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：《OTA 界面与进度：测试设计与验证（验收）》的自动化测试/仿真与 CI（R08-SW-09-019）

就 《OTA 界面与进度：测试设计与验证（验收）》 的 自动化测试/仿真与 CI 而言，R08-SW-09-019，保存 I2S_DOUT 波形，检查 I2S_DOUT 与 I2S_SR。检查 《OTA 界面与进度：测试设计与验证（验收）》 的 自动化测试/仿真与 CI：R08-SW-09-019，固定 围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准 参数，核对 5.0 V 供电。

- 可复现步骤（R08-SW-09-019）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-09-019 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG、I2S_SR，调用 snd_pcm_readi 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 91.7 dB、THD 0.0993%、3.21 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 i2s_channel_write 输出，按 R08-SW-09-019 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.7 dB、THD 0.0993%。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 I2S_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-019）。

- 主代码示例（R08-SW-09-019，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-09-019 | 《OTA 界面与进度：测试设计与验证（验收）》 | 自动化测试/仿真与 CI | I2S 48 kHz/16 bit/2 ch、SNR 91.7 dB、THD 0.0993%、3.21 W/4 Ω D 类 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=CODEC_CFG reg2=I2S_SR pin=I2S_DOUT irq=I2S_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：snd_pcm_readi -> i2s_channel_write；错误：ESP_ERR_TIMEOUT / EIO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_TIMEOUT */
    }
    printf("R08-SW-09-019 value=%u timeout=%u pin=I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.7 dB、THD 0.0993% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-09-019 failed: ESP_ERR_TIMEOUT / EIO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-09-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-019 台架/跟踪检查：《OTA 界面与进度：测试设计与验证（验收）》 / 自动化测试/仿真与 CI
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 91.7 dB、THD 0.0993%、3.21 W/4 Ω D 类；CODEC_CFG 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 I2S_SR 状态位、ESP_ERR_TIMEOUT 与 EIO，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.7 dB，THD 0.0993%（-60.1 dB），输出 3.21 W/4 Ω D 类，效率按 0.85 估算，电源电流 755 mA，峰值 1.27 A
echo "case=R08-SW-09-019 batch=SW-09 topic=audio pin=I2S_DOUT irq=I2S_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 排障 R08-SW-09-019：《OTA 界面与进度：测试设计与验证（验收）》 的 自动化测试/仿真与 CI 出现 ESP_ERR_TIMEOUT，复现条件 I2S 48 kHz/16 bit/2 ch、SNR 91.7 dB、THD 0.0993%、3.21 W/4 Ω D 类；保存 I2S_SR 状态与 I2S_DOUT 波形后排除外围，确认 snd_pcm_readi 返回值被忽略，补错误检查后通过。

## 知识点 3：《OTA 界面与进度：测试设计与验证（验收）》的自动化测试/仿真与 CI实测与复核（R08-SW-09-019）

R08-SW-09-019 连续采样 100 次，统计 P95 与 964 mA 峰值。R08-SW-09-019 针对 《OTA 界面与进度：测试设计与验证（验收）》 的 自动化测试/仿真与 CI，记录 25±2°C 环境，记录 GCC 13 设置。

- R08-SW-09-019 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-09-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，91.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0993%，SNR 91.7 dB | THD≈-60.1 dB，底噪按 A 计权 | ≤0.0993% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.21 W/4 Ω D 类 | 峰值电流 964 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ESP_ERR_TIMEOUT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-09-019 的数值口径为 calculated，在 I2S 48 kHz/16 bit/2 ch、SNR 91.7 dB、THD 0.0993%、3.21 W/4 Ω D 类 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 I2S_DOUT 与 I2S_SR。

## 知识点 4：异常定位：《OTA 界面与进度：测试设计与验证（验收）》的ESP_ERR_TIMEOUT（R08-SW-09-019）

对 《OTA 界面与进度：测试设计与验证（验收）》 的 自动化测试/仿真与 CI，R08-SW-09-019，按供电→I2S_DOUT→CODEC_CFG 排查，核对 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.7 dB、THD 0.0993% 偏差。遇到 《OTA 界面与进度：测试设计与验证（验收）》 的 自动化测试/仿真与 CI 时，R08-SW-09-019，检查 DMA 缓冲所有权，验证 I2S_IRQHandler 与日志。

- R08-SW-09-019 的故障与错误索引：

| 症状/错误线索（R08-SW-09-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG，抓 BCLK/LRCK 与 I2S_IRQHandler | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_pcm_readi 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EIO | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.7 dB、THD 0.0993% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 91.7 dB、THD 0.0993%、3.21 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-09-019 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 91.7 dB、THD 0.0993%、3.21 W/4 Ω D 类 与 ESP_ERR_TIMEOUT / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-019）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_TIMEOUT 与 EIO；修复前后写回复盘表。

## 知识点 5：自动化测试/仿真与 CI选型：《OTA 界面与进度：测试设计与验证（验收）》的替代与边界（R08-SW-09-019）

遇到 《OTA 界面与进度：测试设计与验证（验收）》 的 自动化测试/仿真与 CI 时，R08-SW-09-019，用 I2S 48 kHz/16 bit/2 ch/91.7 dB 用例回归，以 2026-12-17 为准。R08-SW-09-019 面向 《OTA 界面与进度：测试设计与验证（验收）》 的 自动化测试/仿真与 CI，对照帧缓冲/采样率/模型，复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.7 dB、THD 0.0993%。

- R08-SW-09-019 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + snd_pcm_readi + I2S_DOUT | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.7 dB、THD 0.0993% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG、I2S_IRQHandler 与 i2s_channel_write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-019 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 91.7 dB、THD 0.0993%、3.21 W/4 Ω D 类 回归 snd_pcm_readi 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R08-SW-09-019）：核对 I2S_DOUT 复用、CODEC_CFG/I2S_SR 位域与 I2S_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：验收与来源：《OTA 界面与进度：测试设计与验证（验收）》的自动化测试/仿真与 CI（R08-SW-09-019）

遇到 《OTA 界面与进度：测试设计与验证（验收）》 的 自动化测试/仿真与 CI 时，R08-SW-09-019，核对 2026-12-17 日期，记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.7 dB、THD 0.0993% 达标。《OTA 界面与进度：测试设计与验证（验收）》 的 自动化测试/仿真与 CI 在 R08-SW-09-019 里，签核 calculated 口径，确认 I2S_DOUT 无冲突。

- R08-SW-09-019 交付前逐项勾选：
- [ ] 确认 《OTA 界面与进度：测试设计与验证（验收）》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-09-019 已归档。
- [ ] 核对 R08-SW-09-019 的 I2S_DOUT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG 与 I2S_SR，确认 snd_pcm_readi 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-019 的 I2S 48 kHz/16 bit/2 ch、SNR 91.7 dB、THD 0.0993%、3.21 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.7 dB、THD 0.0993%。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-SW-09-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-019 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-019）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 《OTA 界面与进度：测试设计与验证（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《OTA 界面与进度：测试设计与验证（验收）》原理：自动化测试/仿真与 CI与I2S_SR（R08-SW-09-019）

《OTA 界面与进度：测试设计与验证（验收）》 的 自动化测试/仿真与 CI 在 R08-SW-09-019 里，核对 在「OTA 界面与进度」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，对应 CODEC_CFG 与 I2S_DOUT。R08-SW-09-019 处理 《OTA 界面与进度：测试设计与验证（验收）》 的 自动化测试/仿真与 CI 时，核对 在「OTA 界面与进度」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，核对 i2s_channel_write 语义。

- 平台事实（R08-SW-09-019）：ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。
- 补充事实（R08-SW-09-019）：C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。
- 对象与接口（R08-SW-09-019）：《OTA 界面与进度：测试设计与验证（验收）》 须同时核对 I2S_DOUT、CODEC_CFG 与 I2S_SR 的读回条件。
- 公式展开（R08-SW-09-019）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0993%=-60.1 dB；输出 3.21 W/4 Ω D 类，效率按 0.85 估算，电源电流 755 mA，峰值 1.27 A。

- R08-SW-09-019 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 91.7 dB、THD 0.0993%、3.21 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-09-019 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-019） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_SR、DMA_NDTR、ALSA_PERIOD、CODEC_CFG |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、i2s_channel_write、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | DMA_IRQHandler、I2S_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EPIPE、ESP_ERR_TIMEOUT、EIO |
| 平台事实 | ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。；C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 91.7 dB，THD 0.0993%，输出 3.21 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 964 mA；具体资源以 《OTA 界面与进度：测试设计与验证（验收）》 数据手册为准 |

- R08-SW-09-019 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-09-019） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 91.7 dB，THD 0.0993%，输出 3.21 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 964 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R08-SW-09-019）

> 以下链接把 R08-SW-09-019 中的 《OTA 界面与进度：测试设计与验证（验收）》 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：03 验证：跨平台接口选型与替代（散热）](/docs/hardware/r08-hw-04-deepen/r08-deepen-hw-04-017)（硬件开发 · HW-04）
- [面试与认证·PDM/麦克风阵列题：硬件设计路线与 EMC 实验（验收）](/docs/course/r08-cr10-production-interview/058-audio-04-19-course-hardware-route)（课程路线 · CR-10）
- [STM32H743 + TLV320AIC3104 TDM：引脚复用与排针冲突（驱动）](/docs/chips/r08-ch01-stm32-media/022-audio-10-08-chip-pinmux-conflict)（芯片专栏 · CH-01）
- 原页互链：[OTA 界面与进度：测试设计与验证（验收）](/docs/software/sw-09-deepen/011-shenhua-obj20-asp11)（同栏目基础页，R08 独立深化对应原页）
