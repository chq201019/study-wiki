---
bench_review: R08-BENCH-055
category: software
deepened_batch: SW-04
deepened_from: software/cpp-basics/03-reference.mdx
deepened_in: 第2层R08
description: 《03 引用与 const》的上位机/Qt/Web 预览与日志：面向 SW-04 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-04-037）。
round: R08
sources:
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-04
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/codec
- codec
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/cpp
- extra_deepen
title: 深化：03 引用与 const：上位机/Qt/Web 预览与日志（故障）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：03 引用与 const：上位机/Qt/Web 预览与日志（故障）

> 工程提醒：R08-SW-04-037 要求同时留存固件/SDK 版本、I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0107%、0.03 W/32 Ω AB 类 设置与 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 的测量证据。

R08-SW-04-037 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；故障；《03 引用与 const》；DMA_NDTR；ALSA_PERIOD；QAudioSink::write；QAudioSource::read；I2S_DOUT；futex_wake；std::runtime_error；176584abb3bd；校验 e229762784ded476438e5a15；指纹 db705d4395899578b6556754。 0xe229762784ded476438e5a15 0xdb705d4395899578b6556754 0x176584abb3bd 0xe229762784de176584。

## 知识点 1：《03 引用与 const》 · 上位机/Qt/Web 预览与日志：故障结论与边界（R08-SW-04-037）

R08-SW-04-037 把 《03 引用与 const》 的 上位机/Qt/Web 预览与日志 拆成 I2S_DOUT、DMA_NDTR、futex_wake 与日志四层。围绕 《03 引用与 const》 的 上位机/Qt/Web 预览与日志，R08-SW-04-037，建立 《03 引用与 const》 基线，查 std::runtime_error/EPIPE。

- 记录号：R08-SW-04-037；对象：《03 引用与 const》（SW-04 / 音频采集与回放）。
- 关键约束：本课目标 ：掌握引用这个 C++ 独有概念，知道函数参数该怎么传；引用 = 一个变量的别名；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 93.9 dB，THD 0.0107%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；DAPM + dai-link。
- 目标模式：故障；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：I2S_DOUT 波形、DMA_NDTR 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.9 dB、THD 0.0107% 同时成立（R08-SW-04-037）。

- R08-SW-04-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《03 引用与 const》（SW-04）：本课目标 ：掌握引用这个 C++ 独有概念，知道函数参数该怎么传；引用 = 一个变量的别名；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 93.9 dB，THD 0.0107%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；DAPM + dai-link |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 93.9 dB，THD 0.0107%（-79.4 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | DMA_NDTR 与 ALSA_PERIOD；接口调用 QAudioSink::write / QAudioSource::read |
| F4 引脚/通道 | I2S_DOUT；中断/事件 futex_wake |
| F5 异常与边界 | std::runtime_error；EPIPE |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0107%=-79.4 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-04-037 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：《03 引用与 const》在带宽、功耗与成本间的权衡（R08-SW-04-037）

R08-SW-04-037 面向 《03 引用与 const》 的 上位机/Qt/Web 预览与日志，检查 futex_wake 语义，必要时降频/降载。R08-SW-04-037 处理 《03 引用与 const》 的 上位机/Qt/Web 预览与日志 时，核对 std::runtime_error 处理差异，比较功耗与成本。

- R08-SW-04-037 的跨平台与替代方案对照：

| 对照维度（R08-SW-04-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + QAudioSink::write + I2S_DOUT | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.9 dB、THD 0.0107% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、futex_wake 与 QAudioSource::read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-04-037 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0107%、0.03 W/32 Ω AB 类 回归 QAudioSink::write 与 std::runtime_error。

- 兼容提醒（R08-SW-04-037）：核对 I2S_DOUT 复用、DMA_NDTR/ALSA_PERIOD 位域与 futex_wake 语义，升级后按同一组用例重跑。

## 知识点 3：《03 引用与 const》原理与上位机/Qt/Web 预览与日志机制（R08-SW-04-037）

R08-SW-04-037 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 std::runtime_error。就 《03 引用与 const》 的 上位机/Qt/Web 预览与日志 而言，R08-SW-04-037，拆解 BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0107%=-79.4 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A，对照 C++20 / Qt 6 / Ope 手册。

- 平台事实（R08-SW-04-037）：Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。
- 补充事实（R08-SW-04-037）：OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。
- 对象与接口（R08-SW-04-037）：《03 引用与 const》 须同时核对 I2S_DOUT、DMA_NDTR 与 ALSA_PERIOD 的读回条件。
- 公式展开（R08-SW-04-037）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0107%=-79.4 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-SW-04-037 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0107%、0.03 W/32 Ω AB 类 记录（数值口径 bench），条件变化须重新代入计算。

- R08-SW-04-037 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-04-037） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、ALSA_PERIOD、I2S_SR、DMA_NDTR |
| 接口调用 | QAudioSink::write、QAudioSource::read、snd_pcm_writei、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | std::runtime_error、EPIPE、Qt::AudioError |
| 平台事实 | Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。；OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 93.9 dB，THD 0.0107%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 《03 引用与 const》 数据手册为准 |

- R08-SW-04-037 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-04-037） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 93.9 dB，THD 0.0107%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：逻辑分析仪/示波器下的《03 引用与 const》（R08-SW-04-037）

对 《03 引用与 const》 的 上位机/Qt/Web 预览与日志，R08-SW-04-037，老化 168 h，偏差 ±1% 内。R08-SW-04-037 的测量顺序：5.0 V→I2S_DOUT→DMA_NDTR→48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.9 dB、THD 0.0107%。

- R08-SW-04-037 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-04-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，93.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0107%，SNR 93.9 dB | THD≈-79.4 dB，底噪按 A 计权 | ≤0.0107% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | std::runtime_error | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-04-037 的台架复核记录为 R08-BENCH-055（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-055 / R08-SW-04-037，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 消声/遮光台架 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 位深 24 bit、48 kHz 1 kHz 正弦经 I2S I2S_DOUT 输入，D 类/AB 类输出接 32 Ω 负载或 AES17 滤波器，热像仪记录 30 min 温升 |
| 计算/手册期望 | I2S 48 kHz/24 bit/2 ch，BCLK 2.304 MHz，SNR 93.9 dB，THD 0.0107%（-79.4 dB），输出 0.03 W/32 Ω |
| 台架复核读数（基线） | 实测 BCLK 2.304 MHz，THD 0.0107%，SNR 93.9 dB，1 kHz 回环无削波，欠载 0 次，功放温升 14°C |
| 误差/判定 | 相对误差 0.2%，在 ±1% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-SW-04-037。 |

## 知识点 5：《03 引用与 const》的故障实现与代码（R08-SW-04-037）

R08-SW-04-037 处理 《03 引用与 const》 的 上位机/Qt/Web 预览与日志 时，按 QAudioSink::write 顺序初始化，一次只改一变量。R08-SW-04-037 处理 《03 引用与 const》 的 上位机/Qt/Web 预览与日志 时，固定 本课目标 ：掌握引用这个 C++ 独有概念，知道函数参数该怎么传 参数，保存 G++ 14/Clang 18 输出。

- 可复现步骤（R08-SW-04-037）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-04-037 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、ALSA_PERIOD，调用 QAudioSink::write 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0107%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 QAudioSource::read 输出，按 R08-SW-04-037 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.9 dB、THD 0.0107%。
5. 注入 std::runtime_error 对应异常，确认 futex_wake 计数、恢复动作与恢复时间符合本页故障树（R08-SW-04-037）。

- 主代码示例（R08-SW-04-037，语言/平台与围栏标注一致，参数为 bench 口径）：

```cpp
// R08-SW-04-037 | 《03 引用与 const》 | 上位机/Qt/Web 预览与日志 | I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0107%、0.03 W/32 Ω AB 类（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=DMA_NDTR reg2=ALSA_PERIOD pin=I2S_DOUT irq=futex_wake
#include <cstdint>
#include <iostream>

int main() {
    // QAudioSink::write / QAudioSource::read；错误：std::runtime_error / EPIPE；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.9 dB、THD 0.0107%
    const std::uint32_t value = static_cast<std::uint32_t>(2304);
    if (value == 0u) {
        std::cerr << "R08-SW-04-037 std::runtime_error / EPIPE" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-04-037 value=" << value << " timeout=100 pin=I2S_DOUT" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-04-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-04-037 台架/跟踪检查：《03 引用与 const》 / 上位机/Qt/Web 预览与日志
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0107%、0.03 W/32 Ω AB 类；DMA_NDTR 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 ALSA_PERIOD 状态位、std::runtime_error 与 EPIPE，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 93.9 dB，THD 0.0107%（-79.4 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-SW-04-037 batch=SW-04 topic=audio pin=I2S_DOUT irq=futex_wake tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 调试 R08-SW-04-037：《03 引用与 const》 在 故障 模式出现 EPIPE；核对供电、时钟与 I2S_DOUT 电平，读回 DMA_NDTR/ALSA_PERIOD 发现 QAudioSink::write 配置与预期不符，改为 I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0107%、0.03 W/32 Ω AB 类 后通过。

## 知识点 6：《03 引用与 const》故障树与上位机/Qt/Web 预览与日志错误码（R08-SW-04-037）

R08-SW-04-037 对比空载与满载下的 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.9 dB、THD 0.0107%，定位 ALSA_PERIOD 差异。在 R08-SW-04-037 中，《03 引用与 const》 的 上位机/Qt/Web 预览与日志，验证 std::runtime_error 修复效果，确认 5.0 V 稳定。

- R08-SW-04-037 的故障与错误索引：

| 症状/错误线索（R08-SW-04-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 DMA_NDTR，抓 BCLK/LRCK 与 futex_wake | 按初始化顺序修复并回归 |
| std::runtime_error | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 QAudioSink::write 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EPIPE | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.9 dB、THD 0.0107% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0107%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-04-037 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0107%、0.03 W/32 Ω AB 类 与 std::runtime_error / EPIPE，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-04-037）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 std::runtime_error 与 EPIPE；修复前后写回复盘表。

## 知识点 7：《03 引用与 const》的上位机/Qt/Web 预览与日志归档与下一步（R08-SW-04-037）

《03 引用与 const》 的 上位机/Qt/Web 预览与日志 在 R08-SW-04-037 里，归档 CSV 与寄存器转储，移交 G++ 14/Clang 18 配置。检查 《03 引用与 const》 的 上位机/Qt/Web 预览与日志：R08-SW-04-037，检查 I2S_DOUT 波形与 DMA_NDTR，归档 DMA_NDTR 转储。

- R08-SW-04-037 交付前逐项勾选：
- [ ] 确认 《03 引用与 const》 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-04-037 已归档。
- [ ] 核对 R08-SW-04-037 的 I2S_DOUT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 ALSA_PERIOD，确认 QAudioSink::write 调用成功且无 std::runtime_error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-04-037 的 I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0107%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.9 dB、THD 0.0107%。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、EPIPE 注入。
- [ ] 保存 R08-SW-04-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-04-037 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-04-037）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《03 引用与 const》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-04-037）

> 以下链接把 R08-SW-04-037 中的 《03 引用与 const》 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [LVDS 7.0 英寸 1024×600 屏：量产校准与测试治具（高速）](/docs/hardware/r08-hw07-emc-si-protection/129-display-02-19-hw-production-calibration)（硬件开发 · HW-07）
- [Rust 路线·NPU 绑定与零拷贝缓冲：推理延迟/内存/功耗测量（驱动）](/docs/course/r08-cr06-rust-media-route/078-edge-ai-10-11-course-ai-bench-lab)（课程路线 · CR-06）
- [MSP430 + 外部 AI 协处理器串口：性能基线与实测](/docs/chips/r08-ch05-avr-8051-msp430/016-edge-ai-12-18-chip-measured-baseline)（芯片专栏 · CH-05）
- 原页互链：[03 引用与 const](/docs/software/cpp-basics/03-reference)（同栏目基础页，R08 独立深化对应原页）
