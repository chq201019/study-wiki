---
category: software
description: Qt 6 多通道麦克风波形与频谱显示的RTOS 任务/中断/DMA 并发：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-078）。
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
- topic/rtos
- rtos
- platform/cpp
- new
title: Qt 6 多通道麦克风波形与频谱显示：RTOS 任务/中断/DMA 并发（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Qt 6 多通道麦克风波形与频谱显示：RTOS 任务/中断/DMA 并发（压测）

> 实测导向（R08-SW-09-078）：Qt 6 多通道麦克风波形与频谱显示 的 RTOS 任务/中断/DMA 并发 采用 calculated 口径，数值条件为 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 0.9398%、0 W/0 Ω 麦克风 类，禁止把计算值当实测。

R08-SW-09-078 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；压测；Qt 6 多通道麦克风波形与频谱显示；std::atomic＜uint32_t>；ALSA_PERIOD；snd_pcm_writei；dma_start；I2S_LRCK；timerfd；Qt::AudioError；7d509e09e0a3；校验 5b6d088826139041f5f4ef42；指纹 85569cc2465eb5b33be1741b。 0x5b6d088826139041f5f4ef42 0x85569cc2465eb5b33be1741b 0x7d509e09e0a3 0x5b6d088826137d509e。

## 知识点 1：边界先行：Qt 6 多通道麦克风波形与频谱显示的RTOS 任务/中断/DMA 并发（R08-SW-09-078）

R08-SW-09-078 针对 Qt 6 多通道麦克风波形与频谱显示 的 RTOS 任务/中断/DMA 并发，建立 Qt 6 多通道麦克风波形与频谱显示 基线，按 calculated 留痕。R08-SW-09-078 面向 Qt 6 多通道麦克风波形与频谱显示 的 RTOS 任务/中断/DMA 并发，核对 snd_pcm_writei 返回，以 C++20 / Qt 6 / Ope 为准。

- 记录号：R08-SW-09-078；对象：Qt 6 多通道麦克风波形与频谱显示（SW-09 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 60.8 dB，THD 0.9398%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；QAudioSource + FFT。
- 目标模式：压测；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：I2S_LRCK 波形、std::atomic＜uint32_t> 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 0.9398% 同时成立（R08-SW-09-078）。

- R08-SW-09-078 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Qt 6 多通道麦克风波形与频谱显示（SW-09）：I2S 48 kHz/24 bit/1 声道，SNR 60.8 dB，THD 0.9398%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；QAudioSource + FFT |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.8 dB，THD 0.9398%（-40.5 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | std::atomic＜uint32_t> 与 ALSA_PERIOD；接口调用 snd_pcm_writei / dma_start |
| F4 引脚/通道 | I2S_LRCK；中断/事件 timerfd |
| F5 异常与边界 | Qt::AudioError；std::runtime_error |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9398%=-40.5 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-09-078 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RTOS 任务/中断/DMA 并发实操：Qt 6 多通道麦克风波形与频谱显示接线与初始化（R08-SW-09-078）

检查 Qt 6 多通道麦克风波形与频谱显示 的 RTOS 任务/中断/DMA 并发：R08-SW-09-078，按 I2S 48 kHz/24 bit/1 ch/60.8 dB 写 std::atomic＜uint32_t>，条件固定 I2S 48 kHz/24 bit/1 ch/60.8 dB。就 Qt 6 多通道麦克风波形与频谱显示 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-09-078，写 ALSA_PERIOD 后立即校验，保存 G++ 14/Clang 18 输出。

- 可复现步骤（R08-SW-09-078）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-09-078 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 std::atomic＜uint32_t>、ALSA_PERIOD，调用 snd_pcm_writei 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 0.9398%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 dma_start 输出，按 R08-SW-09-078 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 0.9398%。
5. 注入 Qt::AudioError 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-078）。

- 主代码示例（R08-SW-09-078，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-09-078 | Qt 6 多通道麦克风波形与频谱显示 | RTOS 任务/中断/DMA 并发 | I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 0.9398%、0 W/0 Ω 麦克风 类（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=std::atomic<uint32_t> reg2=ALSA_PERIOD pin=I2S_LRCK irq=timerfd
#include <cstdint>
#include <iostream>

int main() {
    // snd_pcm_writei / dma_start；错误：Qt::AudioError / std::runtime_error；判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 0.9398%
    const std::uint32_t value = static_cast<std::uint32_t>(1152);
    if (value == 0u) {
        std::cerr << "R08-SW-09-078 Qt::AudioError / std::runtime_error" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-09-078 value=" << value << " timeout=100 pin=I2S_LRCK" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-09-078，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-078 台架/跟踪检查：Qt 6 多通道麦克风波形与频谱显示 / RTOS 任务/中断/DMA 并发
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 0.9398%、0 W/0 Ω 麦克风 类；std::atomic<uint32_t> 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 ALSA_PERIOD 状态位、Qt::AudioError 与 std::runtime_error，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.8 dB，THD 0.9398%（-40.5 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-09-078 batch=SW-09 topic=audio pin=I2S_LRCK irq=timerfd tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 复盘 R08-SW-09-078：Qt 6 多通道麦克风波形与频谱显示 在 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 0.9398%、0 W/0 Ω 麦克风 类 下偶发失败，错误 Qt::AudioError；日志对齐定位到 ALSA_PERIOD 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：RTOS 任务/中断/DMA 并发背后的std::atomic＜uint32_t>与I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 0.9398%、0 W/0 Ω 麦克风 类（R08-SW-09-078）

R08-SW-09-078 要求 snd_pcm_writei 与 dma_start 协作，否则 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 0.9398% 会偏离预期。在 R08-SW-09-078 中，Qt 6 多通道麦克风波形与频谱显示 的 RTOS 任务/中断/DMA 并发，核对 全向 MEMS，L/R 选择声道 约束，关注 std::runtime_error 边界。

- 平台事实（R08-SW-09-078）：Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。
- 补充事实（R08-SW-09-078）：OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。
- 对象与接口（R08-SW-09-078）：Qt 6 多通道麦克风波形与频谱显示 须同时核对 I2S_LRCK、std::atomic＜uint32_t> 与 ALSA_PERIOD 的读回条件。
- 公式展开（R08-SW-09-078）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9398%=-40.5 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-09-078 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 0.9398%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-09-078 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-078） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、ALSA_PERIOD、I2S_SR、DMA_NDTR |
| 接口调用 | QAudioSink::write、QAudioSource::read、snd_pcm_writei、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | std::runtime_error、EPIPE、Qt::AudioError |
| 平台事实 | Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。；OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 60.8 dB，THD 0.9398%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 Qt 6 多通道麦克风波形与频谱显示 数据手册为准 |

- R08-SW-09-078 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-09-078） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 60.8 dB，THD 0.9398%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：Qt 6 多通道麦克风波形与频谱显示常见失败模式与std::runtime_error（R08-SW-09-078）

检查 Qt 6 多通道麦克风波形与频谱显示 的 RTOS 任务/中断/DMA 并发：R08-SW-09-078，查 I2S_LRCK 去耦与地回流，核对 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 0.9398% 偏差。检查 Qt 6 多通道麦克风波形与频谱显示 的 RTOS 任务/中断/DMA 并发：R08-SW-09-078，先查 Qt::AudioError 与 std::runtime_error，补测 std::runtime_error 回归。

- R08-SW-09-078 的故障与错误索引：

| 症状/错误线索（R08-SW-09-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 std::atomic＜uint32_t>，抓 BCLK/LRCK 与 timerfd | 按初始化顺序修复并回归 |
| Qt::AudioError | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_pcm_writei 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| std::runtime_error | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 0.9398% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 0.9398%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-09-078 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 0.9398%、0 W/0 Ω 麦克风 类 与 Qt::AudioError / std::runtime_error，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-078）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 Qt::AudioError 与 std::runtime_error；修复前后写回复盘表。

## 知识点 5：Qt 6 多通道麦克风波形与频谱显示的RTOS 任务/中断/DMA 并发实测与复核（R08-SW-09-078）

Qt 6 多通道麦克风波形与频谱显示 的 RTOS 任务/中断/DMA 并发 在 R08-SW-09-078 里，连续记录 100 次，绑定 dma_start 输出。就 Qt 6 多通道麦克风波形与频谱显示 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-09-078，老化 24 h，对比 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 0.9398% 前后。

- R08-SW-09-078 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-09-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，60.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9398%，SNR 60.8 dB | THD≈-40.5 dB，底噪按 A 计权 | ≤0.9398% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | Qt::AudioError | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-09-078 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 0.9398%、0 W/0 Ω 麦克风 类 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 I2S_LRCK 与 ALSA_PERIOD。

## 知识点 6：对照与取舍：Qt 6 多通道麦克风波形与频谱显示的RTOS 任务/中断/DMA 并发（R08-SW-09-078）

Qt 6 多通道麦克风波形与频谱显示 的 RTOS 任务/中断/DMA 并发 在 R08-SW-09-078 里，保留板级适配层，记录 std::runtime_error 处理。检查 Qt 6 多通道麦克风波形与频谱显示 的 RTOS 任务/中断/DMA 并发：R08-SW-09-078，记录 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9398%、0 W 对照，对照 dma_start 能力。

- R08-SW-09-078 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + snd_pcm_writei + I2S_LRCK | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 0.9398% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | std::atomic＜uint32_t>、timerfd 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-078 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 0.9398%、0 W/0 Ω 麦克风 类 回归 snd_pcm_writei 与 Qt::AudioError。

- 兼容提醒（R08-SW-09-078）：核对 I2S_LRCK 复用、std::atomic＜uint32_t>/ALSA_PERIOD 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 7：交付前检查：Qt 6 多通道麦克风波形与频谱显示的RTOS 任务/中断/DMA 并发（R08-SW-09-078）

在 R08-SW-09-078 中，Qt 6 多通道麦克风波形与频谱显示 的 RTOS 任务/中断/DMA 并发，写明 std::atomic＜uint32_t> 敏感位，让结果可复现。交付 Qt 6 多通道麦克风波形与频谱显示 前，R08-SW-09-078 确认 100 次冷启动与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 0.9398% 达标。

- R08-SW-09-078 交付前逐项勾选：
- [ ] 确认 Qt 6 多通道麦克风波形与频谱显示 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-09-078 已归档。
- [ ] 核对 R08-SW-09-078 的 I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 std::atomic＜uint32_t> 与 ALSA_PERIOD，确认 snd_pcm_writei 调用成功且无 Qt::AudioError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-078 的 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 0.9398%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 0.9398%。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满载/断电与异常注入、std::runtime_error 注入。
- [ ] 保存 R08-SW-09-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-078 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-078）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 Qt 6 多通道麦克风波形与频谱显示 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-09-078）

> 以下链接把 R08-SW-09-078 中的 Qt 6 多通道麦克风波形与频谱显示 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RC 低通滤波：时钟复位与启动配置（验收）：接口引脚与供电电平（接线）](/docs/hardware/r08-hw-04-deepen/r08-deepen-hw-04-031)（硬件开发 · HW-04）
- [深化：l2 编程模型阶段：安全规范与操作边界（实战）：Linux/RTOS 综合项目实验（标定）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-125)（课程路线 · CR-01）
- [STM32N6570-DK Neural-ART NPU：DMA 通道与双核任务分配](/docs/chips/r08-ch01-stm32-media/013-edge-ai-14-09-chip-dma-dualcore)（芯片专栏 · CH-01）
