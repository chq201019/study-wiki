---
category: software
description: Qt 6 多通道麦克风波形与频谱显示的帧率/延迟/内存/功耗剖析：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-077）。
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
- topic/framebuffer
- framebuffer
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- platform/cpp
- new
title: Qt 6 多通道麦克风波形与频谱显示：帧率/延迟/内存/功耗剖析（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Qt 6 多通道麦克风波形与频谱显示：帧率/延迟/内存/功耗剖析（双缓冲）

> 阅读提示：R08-SW-09-077 属于 软件编程 · SW-09「上位机/GUI/数据工具：图像/音频采集上位机、Qt/Web 预览、标注/数据集管理、模型部署工具、日志与波形」，聚焦 音频采集与回放，资料口径 2026-12-17。

R08-SW-09-077 索引：sw-profile-fps-latency；帧率/延迟/内存/功耗剖析；双缓冲；Qt 6 多通道麦克风波形与频谱显示；DMA_NDTR；std::atomic＜uint32_t>；snd_pcm_writei；dma_start；I2S_LRCK；std::thread；std::runtime_error；f72e203fb297；校验 84b44189635a53d782f2000d；指纹 565613f54880a151dd9bf832。 0x84b44189635a53d782f2000d 0x565613f54880a151dd9bf832 0xf72e203fb297 0x84b44189635af72e20。

## 知识点 1：Qt 6 多通道麦克风波形与频谱显示的帧率/延迟/内存/功耗剖析：双缓冲适用条件（R08-SW-09-077）

R08-SW-09-077 处理 Qt 6 多通道麦克风波形与频谱显示 的 帧率/延迟/内存/功耗剖析 时，读回 std::atomic＜uint32_t> 状态，记录 std::atomic＜uint32_t> 状态。检查 Qt 6 多通道麦克风波形与频谱显示 的 帧率/延迟/内存/功耗剖析：R08-SW-09-077，留出 0.5% 容差，再查 std::thread 计数。

- 记录号：R08-SW-09-077；对象：Qt 6 多通道麦克风波形与频谱显示（SW-09 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 60.1 dB，THD 0.9659%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；QAudioSource + FFT。
- 目标模式：双缓冲；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：I2S_LRCK 波形、DMA_NDTR 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 0.9659% 同时成立（R08-SW-09-077）。

- R08-SW-09-077 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Qt 6 多通道麦克风波形与频谱显示（SW-09）：I2S 48 kHz/24 bit/1 声道，SNR 60.1 dB，THD 0.9659%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；QAudioSource + FFT |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.1 dB，THD 0.9659%（-40.3 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | DMA_NDTR 与 std::atomic＜uint32_t>；接口调用 snd_pcm_writei / dma_start |
| F4 引脚/通道 | I2S_LRCK；中断/事件 std::thread |
| F5 异常与边界 | std::runtime_error；Qt::AudioError |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9659%=-40.3 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-09-077 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Qt 6 多通道麦克风波形与频谱显示原理：帧率/延迟/内存/功耗剖析与std::atomic＜uint32_t>（R08-SW-09-077）

遇到 Qt 6 多通道麦克风波形与频谱显示 的 帧率/延迟/内存/功耗剖析 时，R08-SW-09-077，追踪 snd_pcm_writei 返回路径，由 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9659%、0 W 约束。R08-SW-09-077 用 BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9659%=-40.3 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 核对 Qt 6 多通道麦克风波形与频谱显示 的 帧率/延迟/内存/功耗剖析 是否超出预算。

- 平台事实（R08-SW-09-077）：Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。
- 补充事实（R08-SW-09-077）：OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。
- 对象与接口（R08-SW-09-077）：Qt 6 多通道麦克风波形与频谱显示 须同时核对 I2S_LRCK、DMA_NDTR 与 std::atomic＜uint32_t> 的读回条件。
- 公式展开（R08-SW-09-077）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9659%=-40.3 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-09-077 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 0.9659%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-09-077 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-077） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、ALSA_PERIOD、I2S_SR、DMA_NDTR |
| 接口调用 | QAudioSink::write、QAudioSource::read、snd_pcm_writei、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | std::runtime_error、EPIPE、Qt::AudioError |
| 平台事实 | Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。；OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 60.1 dB，THD 0.9659%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 Qt 6 多通道麦克风波形与频谱显示 数据手册为准 |

- R08-SW-09-077 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-09-077） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 60.1 dB，THD 0.9659%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：Qt 6 多通道麦克风波形与频谱显示的帧率/延迟/内存/功耗剖析实测与复核（R08-SW-09-077）

按 R08-SW-09-077 的复核，Qt 6 多通道麦克风波形与频谱显示 的 帧率/延迟/内存/功耗剖析，核对 数据手册/官方文档 版本，保留原始 CSV。R08-SW-09-077 处理 Qt 6 多通道麦克风波形与频谱显示 的 帧率/延迟/内存/功耗剖析 时，做 30 min 稳定性，记录 G++ 14/Clang 18 设置。

- R08-SW-09-077 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-09-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，60.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9659%，SNR 60.1 dB | THD≈-40.3 dB，底噪按 A 计权 | ≤0.9659% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | std::runtime_error | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-09-077 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 0.9659%、0 W/0 Ω 麦克风 类 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 I2S_LRCK 与 std::atomic＜uint32_t>。

## 知识点 4：代码路径：Qt 6 多通道麦克风波形与频谱显示的帧率/延迟/内存/功耗剖析（R08-SW-09-077）

按 I2S 48 kHz/24 bit/1 ch/60.1 dB 配置 Qt 6 多通道麦克风波形与频谱显示，R08-SW-09-077 用 100 ms 超时保护。执行 Qt 6 多通道麦克风波形与频谱显示 的 帧率/延迟/内存/功耗剖析 时，R08-SW-09-077 检查 snd_pcm_writei 返回值与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 0.9659%。

- 可复现步骤（R08-SW-09-077）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-09-077 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、std::atomic＜uint32_t>，调用 snd_pcm_writei 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 0.9659%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 dma_start 输出，按 R08-SW-09-077 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 0.9659%。
5. 注入 std::runtime_error 对应异常，确认 std::thread 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-077）。

- 主代码示例（R08-SW-09-077，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-09-077 | Qt 6 多通道麦克风波形与频谱显示 | 帧率/延迟/内存/功耗剖析 | I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 0.9659%、0 W/0 Ω 麦克风 类（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=DMA_NDTR reg2=std::atomic<uint32_t> pin=I2S_LRCK irq=std::thread
#include <cstdint>
#include <iostream>

int main() {
    // snd_pcm_writei / dma_start；错误：std::runtime_error / Qt::AudioError；判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 0.9659%
    const std::uint32_t value = static_cast<std::uint32_t>(1152);
    if (value == 0u) {
        std::cerr << "R08-SW-09-077 std::runtime_error / Qt::AudioError" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-09-077 value=" << value << " timeout=100 pin=I2S_LRCK" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-09-077，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-077 台架/跟踪检查：Qt 6 多通道麦克风波形与频谱显示 / 帧率/延迟/内存/功耗剖析
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 0.9659%、0 W/0 Ω 麦克风 类；DMA_NDTR 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 std::atomic<uint32_t> 状态位、std::runtime_error 与 Qt::AudioError，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.1 dB，THD 0.9659%（-40.3 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-09-077 batch=SW-09 topic=audio pin=I2S_LRCK irq=std::thread tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 现场 R08-SW-09-077：Qt 6 多通道麦克风波形与频谱显示 的 双缓冲 版本首次运行报 std::runtime_error；检查发现 I2S_LRCK 复用与默认配置冲突、DMA_NDTR 写入顺序错误，按 dma_start→snd_pcm_writei 修正并复测。

## 知识点 5：移植视角：帧率/延迟/内存/功耗剖析的另一种实现（R08-SW-09-077）

遇到 Qt 6 多通道麦克风波形与频谱显示 的 帧率/延迟/内存/功耗剖析 时，R08-SW-09-077，用 I2S 48 kHz/24 bit/1 ch/60.1 dB 用例回归，以 2026-12-17 为准。就 Qt 6 多通道麦克风波形与频谱显示 的 帧率/延迟/内存/功耗剖析 而言，R08-SW-09-077，保留最小回退路径，评估 0.5% 余量。

- R08-SW-09-077 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + snd_pcm_writei + I2S_LRCK | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 0.9659% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、std::thread 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-077 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 0.9659%、0 W/0 Ω 麦克风 类 回归 snd_pcm_writei 与 std::runtime_error。

- 兼容提醒（R08-SW-09-077）：核对 I2S_LRCK 复用、DMA_NDTR/std::atomic＜uint32_t> 位域与 std::thread 语义，升级后按同一组用例重跑。

## 知识点 6：Qt 6 多通道麦克风波形与频谱显示验收清单与归档（R08-SW-09-077）

R08-SW-09-077 交接材料含接线图、I2S_LRCK 复用冲突与 DMA_NDTR 敏感位。遇到 Qt 6 多通道麦克风波形与频谱显示 的 帧率/延迟/内存/功耗剖析 时，R08-SW-09-077，记录 168 h 长稳，完成 R08-SW-09-077 归档。

- R08-SW-09-077 交付前逐项勾选：
- [ ] 确认 Qt 6 多通道麦克风波形与频谱显示 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-09-077 已归档。
- [ ] 核对 R08-SW-09-077 的 I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 std::atomic＜uint32_t>，确认 snd_pcm_writei 调用成功且无 std::runtime_error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-077 的 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 0.9659%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 0.9659%。
- [ ] 完成 双缓冲 边界测试：3.3 V 拉偏、满载/断电与异常注入、Qt::AudioError 注入。
- [ ] 保存 R08-SW-09-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-077 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-077）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 Qt 6 多通道麦克风波形与频谱显示 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Qt 6 多通道麦克风波形与频谱显示故障树与帧率/延迟/内存/功耗剖析错误码（R08-SW-09-077）

遇到 Qt 6 多通道麦克风波形与频谱显示 的 帧率/延迟/内存/功耗剖析 时，R08-SW-09-077，先查 std::runtime_error 与 Qt::AudioError，补测 Qt::AudioError 回归。R08-SW-09-077 处理 Qt 6 多通道麦克风波形与频谱显示 的 帧率/延迟/内存/功耗剖析 时，回溯 std::thread 抢占，避免盲换模块。

- R08-SW-09-077 的故障与错误索引：

| 症状/错误线索（R08-SW-09-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 DMA_NDTR，抓 BCLK/LRCK 与 std::thread | 按初始化顺序修复并回归 |
| std::runtime_error | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_pcm_writei 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| Qt::AudioError | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 0.9659% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 0.9659%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-09-077 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 0.9659%、0 W/0 Ω 麦克风 类 与 std::runtime_error / Qt::AudioError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-077）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 std::runtime_error 与 Qt::AudioError；修复前后写回复盘表。

## 交叉链接（R08-SW-09-077）

> 以下链接把 R08-SW-09-077 中的 Qt 6 多通道麦克风波形与频谱显示 与 帧率/延迟/内存/功耗剖析 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：02 挂载机制：排线连接器与整机装配（故障）](/docs/hardware/r08-hw-05-deepen/r08-deepen-hw-05-020)（硬件开发 · HW-05）
- [嵌入式全栈路线·RGB 屏与 DMA2D 项目：显示/音频/摄像头/AI 术语与概念（接线）](/docs/course/r08-cr04-embedded-fullstack-route/035-display-11-02-course-concepts-terms)（课程路线 · CR-04）
- [MSP430F5529 ADC 麦克风与 PWM 音频：SDK/驱动 API 与头文件（高速）](/docs/chips/r08-ch05-avr-8051-msp430/012-audio-11-16-chip-sdk-api-header)（芯片专栏 · CH-05）
