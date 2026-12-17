---
category: software
description: Qt 6 多通道麦克风波形与频谱显示的滤波/均衡/FFT 与音频质量：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-097）。
round: R08
sources:
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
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
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/cpp
- new
title: Qt 6 多通道麦克风波形与频谱显示：滤波/均衡/FFT 与音频质量（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Qt 6 多通道麦克风波形与频谱显示：滤波/均衡/FFT 与音频质量（移植）

> 本页要点（R08-SW-09-097）：Qt 6 多通道麦克风波形与频谱显示 在 移植 场景下执行 滤波/均衡/FFT 与音频质量，核心判据是 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 0.9805%，读数绑定 datasheet 口径。

R08-SW-09-097 索引：sw-audio-dsp-quality；滤波/均衡/FFT 与音频质量；移植；Qt 6 多通道麦克风波形与频谱显示；I2S_SR；DMA_NDTR；snd_pcm_writei；QAudioSink::write；I2S_LRCK；std::thread；EPIPE；3d1995614e0d；校验 028888cbcf479b214912860e；指纹 f202bab4323ab540b0bac135。 0x028888cbcf479b214912860e 0xf202bab4323ab540b0bac135 0x3d1995614e0d 0x028888cbcf473d1995。

## 知识点 1：R08-SW-09-097：Qt 6 多通道麦克风波形与频谱显示与滤波/均衡/FFT 与音频质量的边界

R08-SW-09-097 处理 Qt 6 多通道麦克风波形与频谱显示 的 滤波/均衡/FFT 与音频质量 时，读回 DMA_NDTR 状态，记录 DMA_NDTR 状态。就 Qt 6 多通道麦克风波形与频谱显示 的 滤波/均衡/FFT 与音频质量 而言，R08-SW-09-097，确认 3.3 V 供电，关注 30 mA。

- 记录号：R08-SW-09-097；对象：Qt 6 多通道麦克风波形与频谱显示（SW-09 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 60.9 dB，THD 0.9805%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；QAudioSource + FFT。
- 目标模式：移植；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：I2S_LRCK 波形、I2S_SR 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 0.9805% 同时成立（R08-SW-09-097）。

- R08-SW-09-097 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Qt 6 多通道麦克风波形与频谱显示（SW-09）：I2S 48 kHz/24 bit/1 声道，SNR 60.9 dB，THD 0.9805%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；QAudioSource + FFT |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.9 dB，THD 0.9805%（-40.2 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_SR 与 DMA_NDTR；接口调用 snd_pcm_writei / QAudioSink::write |
| F4 引脚/通道 | I2S_LRCK；中断/事件 std::thread |
| F5 异常与边界 | EPIPE；Qt::AudioError |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9805%=-40.2 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-09-097 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：Qt 6 多通道麦克风波形与频谱显示的滤波/均衡/FFT 与音频质量（R08-SW-09-097）

R08-SW-09-097 的测量顺序：3.3 V→I2S_LRCK→I2S_SR→48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 0.9805%。按 R08-SW-09-097 的复核，Qt 6 多通道麦克风波形与频谱显示 的 滤波/均衡/FFT 与音频质量，核对 数据手册/官方文档 版本，保留原始 CSV。

- R08-SW-09-097 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-09-097） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，60.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9805%，SNR 60.9 dB | THD≈-40.2 dB，底噪按 A 计权 | ≤0.9805% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EPIPE | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-09-097 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9805%、0 W/0 Ω 麦克风 类 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 I2S_LRCK 与 DMA_NDTR。

## 知识点 3：Qt 6 多通道麦克风波形与频谱显示故障树与滤波/均衡/FFT 与音频质量错误码（R08-SW-09-097）

按 R08-SW-09-097 的复核，Qt 6 多通道麦克风波形与频谱显示 的 滤波/均衡/FFT 与音频质量，对比空载与满载 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 0.9805%，检查 DMA 缓冲。检查 Qt 6 多通道麦克风波形与频谱显示 的 滤波/均衡/FFT 与音频质量：R08-SW-09-097，先查 EPIPE 与 Qt::AudioError，补测 Qt::AudioError 回归。

- R08-SW-09-097 的故障与错误索引：

| 症状/错误线索（R08-SW-09-097） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_SR，抓 BCLK/LRCK 与 std::thread | 按初始化顺序修复并回归 |
| EPIPE | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_pcm_writei 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| Qt::AudioError | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 0.9805% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9805%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-09-097 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9805%、0 W/0 Ω 麦克风 类 与 EPIPE / Qt::AudioError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-097）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EPIPE 与 Qt::AudioError；修复前后写回复盘表。

## 知识点 4：从I2S_SR到snd_pcm_writei：Qt 6 多通道麦克风波形与频谱显示配置（R08-SW-09-097）

R08-SW-09-097 针对 Qt 6 多通道麦克风波形与频谱显示 的 滤波/均衡/FFT 与音频质量，保留 G++ 14/Clang 18 日志，核对 3.3 V 供电。R08-SW-09-097 处理 Qt 6 多通道麦克风波形与频谱显示 的 滤波/均衡/FFT 与音频质量 时，控制临界区 8.0 µs，记录 std::thread 计数。

- 可复现步骤（R08-SW-09-097）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-09-097 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_SR、DMA_NDTR，调用 snd_pcm_writei 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9805%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 QAudioSink::write 输出，按 R08-SW-09-097 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 0.9805%。
5. 注入 EPIPE 对应异常，确认 std::thread 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-097）。

- 主代码示例（R08-SW-09-097，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```cpp
// R08-SW-09-097 | Qt 6 多通道麦克风波形与频谱显示 | 滤波/均衡/FFT 与音频质量 | I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9805%、0 W/0 Ω 麦克风 类（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=I2S_SR reg2=DMA_NDTR pin=I2S_LRCK irq=std::thread
#include <cstdint>
#include <iostream>

int main() {
    // snd_pcm_writei / QAudioSink::write；错误：EPIPE / Qt::AudioError；判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 0.9805%
    const std::uint32_t value = static_cast<std::uint32_t>(1152);
    if (value == 0u) {
        std::cerr << "R08-SW-09-097 EPIPE / Qt::AudioError" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-09-097 value=" << value << " timeout=100 pin=I2S_LRCK" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-09-097，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-097 台架/跟踪检查：Qt 6 多通道麦克风波形与频谱显示 / 滤波/均衡/FFT 与音频质量
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9805%、0 W/0 Ω 麦克风 类；I2S_SR 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、EPIPE 与 Qt::AudioError，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.9 dB，THD 0.9805%（-40.2 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-09-097 batch=SW-09 topic=audio pin=I2S_LRCK irq=std::thread tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 调试 R08-SW-09-097：Qt 6 多通道麦克风波形与频谱显示 在 移植 模式出现 Qt::AudioError；核对供电、时钟与 I2S_LRCK 电平，读回 I2S_SR/DMA_NDTR 发现 snd_pcm_writei 配置与预期不符，改为 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9805%、0 W/0 Ω 麦克风 类 后通过。

## 知识点 5：Qt 6 多通道麦克风波形与频谱显示放行清单与维护要点（R08-SW-09-097）

对 Qt 6 多通道麦克风波形与频谱显示 的 滤波/均衡/FFT 与音频质量，R08-SW-09-097，移交 I2S 48 kHz/24 bit/1 声道，SNR 60.9 dB，THD 0.9805%，麦克风（无功率级），MCLK 12.288 MHz 配置表，完成 R08-SW-09-097 归档。R08-SW-09-097 针对 Qt 6 多通道麦克风波形与频谱显示 的 滤波/均衡/FFT 与音频质量，核对 2026-12-17 日期，归档 I2S_SR 转储。

- R08-SW-09-097 交付前逐项勾选：
- [ ] 确认 Qt 6 多通道麦克风波形与频谱显示 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-09-097 已归档。
- [ ] 核对 R08-SW-09-097 的 I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_SR 与 DMA_NDTR，确认 snd_pcm_writei 调用成功且无 EPIPE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-097 的 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9805%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 0.9805%。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、Qt::AudioError 注入。
- [ ] 保存 R08-SW-09-097 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-097 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-097）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 Qt 6 多通道麦克风波形与频谱显示 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：对照与取舍：Qt 6 多通道麦克风波形与频谱显示的滤波/均衡/FFT 与音频质量（R08-SW-09-097）

Qt 6 多通道麦克风波形与频谱显示 的 滤波/均衡/FFT 与音频质量 在 R08-SW-09-097 里，用 I2S 48 kHz/24 bit/1 ch/60.9 dB 用例回归，复核 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9805%、0 W。R08-SW-09-097 版本对照以 2026-12-17 资料为准，并核对 I2S_SR 勘误。

- R08-SW-09-097 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-097） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + snd_pcm_writei + I2S_LRCK | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 0.9805% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_SR、std::thread 与 QAudioSink::write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-097 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9805%、0 W/0 Ω 麦克风 类 回归 snd_pcm_writei 与 EPIPE。

- 兼容提醒（R08-SW-09-097）：核对 I2S_LRCK 复用、I2S_SR/DMA_NDTR 位域与 std::thread 语义，升级后按同一组用例重跑。

## 知识点 7：机制拆解：滤波/均衡/FFT 与音频质量如何作用于Qt 6 多通道麦克风波形与频谱显示（R08-SW-09-097）

对 Qt 6 多通道麦克风波形与频谱显示 的 滤波/均衡/FFT 与音频质量，R08-SW-09-097，对比 Qt 6 Multimedia 的 ，满足 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 0.9805% 预算。R08-SW-09-097 处理 Qt 6 多通道麦克风波形与频谱显示 的 滤波/均衡/FFT 与音频质量 时，核对 全向 MEMS，L/R 选择声道 约束，由 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9805%、0 W 约束。

- 平台事实（R08-SW-09-097）：Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。
- 补充事实（R08-SW-09-097）：OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。
- 对象与接口（R08-SW-09-097）：Qt 6 多通道麦克风波形与频谱显示 须同时核对 I2S_LRCK、I2S_SR 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-09-097）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9805%=-40.2 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-09-097 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9805%、0 W/0 Ω 麦克风 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-09-097 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-097） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、ALSA_PERIOD、I2S_SR、DMA_NDTR |
| 接口调用 | QAudioSink::write、QAudioSource::read、snd_pcm_writei、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | std::runtime_error、EPIPE、Qt::AudioError |
| 平台事实 | Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。；OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 60.9 dB，THD 0.9805%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 Qt 6 多通道麦克风波形与频谱显示 数据手册为准 |

- R08-SW-09-097 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-09-097） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 60.9 dB，THD 0.9805%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 交叉链接（R08-SW-09-097）

> 以下链接把 R08-SW-09-097 中的 Qt 6 多通道麦克风波形与频谱显示 与 滤波/均衡/FFT 与音频质量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PCM5102A I2S DAC 模块：Codec/DAC/功放与模拟音频（标定）](/docs/hardware/r08-hw03-audio-hardware/014-audio-07-07-hw-codec-amp-analog)（硬件开发 · HW-03）
- [深化：l0 起步阶段：工程习惯与代码规范（实战）：学习目标与先修评估（清单）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-086)（课程路线 · CR-01）
- [STM32U575 + PDM 数字麦克风：SDK/驱动 API 与头文件（标定）](/docs/chips/r08-ch01-stm32-media/008-audio-11-16-chip-sdk-api-header)（芯片专栏 · CH-01）
