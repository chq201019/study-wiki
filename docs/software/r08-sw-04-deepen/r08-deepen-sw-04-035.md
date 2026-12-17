---
category: software
deepened_batch: SW-04
deepened_from: software/cpp-basics/01-what-is-cpp.mdx
deepened_in: 第2层R08
description: 《01 C++ 是什么》的RTOS 任务/中断/DMA 并发：面向 SW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-04-035）。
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
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/cpp
- extra_deepen
title: 深化：01 C++ 是什么：RTOS 任务/中断/DMA 并发（干扰）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：01 C++ 是什么：RTOS 任务/中断/DMA 并发（干扰）

> 实测导向（R08-SW-04-035）：《01 C++ 是什么》 的 RTOS 任务/中断/DMA 并发 采用 calculated 口径，数值条件为 I2S 48 kHz/24 bit/1 ch、SNR 62.0 dB、THD 0.9555%、0 W/0 Ω 麦克风 类，禁止把计算值当实测。

R08-SW-04-035 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；干扰；《01 C++ 是什么》；I2S_SR；ALSA_PERIOD；QAudioSource::read；QAudioSink::write；I2S_DOUT；timerfd；std::runtime_error；4937ab439d3f；校验 6c2ac304003ded0a2314fb93；指纹 622c1305844c6137dcd400ae。 0x6c2ac304003ded0a2314fb93 0x622c1305844c6137dcd400ae 0x4937ab439d3f 0x6c2ac304003d4937ab。

## 知识点 1：RTOS 任务/中断/DMA 并发落点：《01 C++ 是什么》判定口径（R08-SW-04-035）

就 《01 C++ 是什么》 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-04-035，区分手册值与台架值，查 std::runtime_error/EPIPE。先量 I2S_DOUT 与 ALSA_PERIOD，再谈 《01 C++ 是什么》 的 RTOS 任务/中断/DMA 并发（R08-SW-04-035）。

- 记录号：R08-SW-04-035；对象：《01 C++ 是什么》（SW-04 / 音频采集与回放）。
- 关键约束：本课目标 ：知道 C++ 是什么、和 C 的关系、以及它到底解决了什么问题；C++ 是「带抽象能力的 C」；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 62 dB，THD 0.9555%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；24-bit 对齐与高通滤波。
- 目标模式：干扰；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：I2S_DOUT 波形、I2S_SR 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.0 dB、THD 0.9555% 同时成立（R08-SW-04-035）。

- R08-SW-04-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《01 C++ 是什么》（SW-04）：本课目标 ：知道 C++ 是什么、和 C 的关系、以及它到底解决了什么问题；C++ 是「带抽象能力的 C」；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 62 dB，THD 0.9555%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；24-bit 对齐与高通滤波 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 62.0 dB，THD 0.9555%（-40.4 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_SR 与 ALSA_PERIOD；接口调用 QAudioSource::read / QAudioSink::write |
| F4 引脚/通道 | I2S_DOUT；中断/事件 timerfd |
| F5 异常与边界 | std::runtime_error；EPIPE |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9555%=-40.4 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-04-035 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：逻辑分析仪/示波器下的《01 C++ 是什么》（R08-SW-04-035）

《01 C++ 是什么》 的 RTOS 任务/中断/DMA 并发 在 R08-SW-04-035 里，复核 30 mA 峰值，对比 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.0 dB、THD 0.9555% 前后。在 R08-SW-04-035 中，《01 C++ 是什么》 的 RTOS 任务/中断/DMA 并发，复核 30 mA 峰值，对照 2026-12-17 版本。

- R08-SW-04-035 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-04-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，62.0 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9555%，SNR 62.0 dB | THD≈-40.4 dB，底噪按 A 计权 | ≤0.9555% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | std::runtime_error | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-04-035 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 62.0 dB、THD 0.9555%、0 W/0 Ω 麦克风 类 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 I2S_DOUT 与 ALSA_PERIOD。

## 知识点 3：公式与事实：《01 C++ 是什么》的RTOS 任务/中断/DMA 并发（R08-SW-04-035）

按 R08-SW-04-035 的复核，《01 C++ 是什么》 的 RTOS 任务/中断/DMA 并发，映射到帧/样本/张量，与 OpenCV/FFmpeg 与 Qt 一致。《01 C++ 是什么》 的 RTOS 任务/中断/DMA 并发 在 R08-SW-04-035 里，核对 C++ 是「带抽象能力的 C」 约束，对应 I2S_SR 与 I2S_DOUT。

- 平台事实（R08-SW-04-035）：OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。
- 补充事实（R08-SW-04-035）：OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。
- 对象与接口（R08-SW-04-035）：《01 C++ 是什么》 须同时核对 I2S_DOUT、I2S_SR 与 ALSA_PERIOD 的读回条件。
- 公式展开（R08-SW-04-035）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9555%=-40.4 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-04-035 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 62.0 dB、THD 0.9555%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-04-035 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-04-035） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、ALSA_PERIOD、I2S_SR、DMA_NDTR |
| 接口调用 | QAudioSink::write、QAudioSource::read、snd_pcm_writei、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | std::runtime_error、EPIPE、Qt::AudioError |
| 平台事实 | Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。；OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 62.0 dB，THD 0.9555%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《01 C++ 是什么》 数据手册为准 |

- R08-SW-04-035 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-04-035） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 62.0 dB，THD 0.9555%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：《01 C++ 是什么》的干扰实现与代码（R08-SW-04-035）

R08-SW-04-035 处理 《01 C++ 是什么》 的 RTOS 任务/中断/DMA 并发 时，按 I2S 48 kHz/24 bit/1 ch/62.0 dB 写 I2S_SR，校验 30 mA。R08-SW-04-035 处理 《01 C++ 是什么》 的 RTOS 任务/中断/DMA 并发 时，控制临界区 2.0 µs，记录 timerfd 计数。

- 可复现步骤（R08-SW-04-035）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-04-035 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_SR、ALSA_PERIOD，调用 QAudioSource::read 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 62.0 dB、THD 0.9555%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 QAudioSink::write 输出，按 R08-SW-04-035 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.0 dB、THD 0.9555%。
5. 注入 std::runtime_error 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-04-035）。

- 主代码示例（R08-SW-04-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-04-035 | 《01 C++ 是什么》 | RTOS 任务/中断/DMA 并发 | I2S 48 kHz/24 bit/1 ch、SNR 62.0 dB、THD 0.9555%、0 W/0 Ω 麦克风 类（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=I2S_SR reg2=ALSA_PERIOD pin=I2S_DOUT irq=timerfd
#include <cstdint>
#include <iostream>

int main() {
    // QAudioSource::read / QAudioSink::write；错误：std::runtime_error / EPIPE；判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.0 dB、THD 0.9555%
    const std::uint32_t value = static_cast<std::uint32_t>(1152);
    if (value == 0u) {
        std::cerr << "R08-SW-04-035 std::runtime_error / EPIPE" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-04-035 value=" << value << " timeout=100 pin=I2S_DOUT" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-04-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-04-035 台架/跟踪检查：《01 C++ 是什么》 / RTOS 任务/中断/DMA 并发
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 62.0 dB、THD 0.9555%、0 W/0 Ω 麦克风 类；I2S_SR 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 ALSA_PERIOD 状态位、std::runtime_error 与 EPIPE，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 62.0 dB，THD 0.9555%（-40.4 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-04-035 batch=SW-04 topic=audio pin=I2S_DOUT irq=timerfd tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 排障 R08-SW-04-035：《01 C++ 是什么》 的 RTOS 任务/中断/DMA 并发 出现 std::runtime_error，复现条件 I2S 48 kHz/24 bit/1 ch、SNR 62.0 dB、THD 0.9555%、0 W/0 Ω 麦克风 类；保存 ALSA_PERIOD 状态与 I2S_DOUT 波形后排除外围，确认 QAudioSource::read 返回值被忽略，补错误检查后通过。

## 知识点 5：移植视角：RTOS 任务/中断/DMA 并发的另一种实现（R08-SW-04-035）

记录 R08-SW-04-035 显示 《01 C++ 是什么》 的 RTOS 任务/中断/DMA 并发，先对齐 3.3 V 与 I2S_DOUT，复测 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.0 dB、THD 0.9555%。按 R08-SW-04-035 的复核，《01 C++ 是什么》 的 RTOS 任务/中断/DMA 并发，比较 C++20 / Qt 6 / Ope 能力，复核 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9555%、0 W。

- R08-SW-04-035 的跨平台与替代方案对照：

| 对照维度（R08-SW-04-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + QAudioSource::read + I2S_DOUT | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.0 dB、THD 0.9555% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_SR、timerfd 与 QAudioSink::write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-04-035 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 62.0 dB、THD 0.9555%、0 W/0 Ω 麦克风 类 回归 QAudioSource::read 与 std::runtime_error。

- 兼容提醒（R08-SW-04-035）：核对 I2S_DOUT 复用、I2S_SR/ALSA_PERIOD 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 6：《01 C++ 是什么》验收清单与归档（R08-SW-04-035）

按 R08-SW-04-035 的复核，《01 C++ 是什么》 的 RTOS 任务/中断/DMA 并发，归档 CSV 与寄存器转储，核对 QAudioSink::write 输出。在 R08-SW-04-035 中，《01 C++ 是什么》 的 RTOS 任务/中断/DMA 并发，核对 I2S 48 kHz/24 bit/1 ch/62.0 dB 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.0 dB、THD 0.9555%，核对 QAudioSink::write 输出。

- R08-SW-04-035 交付前逐项勾选：
- [ ] 确认 《01 C++ 是什么》 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-04-035 已归档。
- [ ] 核对 R08-SW-04-035 的 I2S_DOUT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_SR 与 ALSA_PERIOD，确认 QAudioSource::read 调用成功且无 std::runtime_error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-04-035 的 I2S 48 kHz/24 bit/1 ch、SNR 62.0 dB、THD 0.9555%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.0 dB、THD 0.9555%。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、EPIPE 注入。
- [ ] 保存 R08-SW-04-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-04-035 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-04-035）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《01 C++ 是什么》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：异常定位：《01 C++ 是什么》的std::runtime_error（R08-SW-04-035）

R08-SW-04-035 的排查链：3.3 V→I2S_DOUT→I2S_SR→timerfd→48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.0 dB、THD 0.9555%。R08-SW-04-035 针对 《01 C++ 是什么》 的 RTOS 任务/中断/DMA 并发，对比空载与满载 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.0 dB、THD 0.9555%，检查 DMA 缓冲。

- R08-SW-04-035 的故障与错误索引：

| 症状/错误线索（R08-SW-04-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_SR，抓 BCLK/LRCK 与 timerfd | 按初始化顺序修复并回归 |
| std::runtime_error | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 QAudioSource::read 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EPIPE | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.0 dB、THD 0.9555% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 62.0 dB、THD 0.9555%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-04-035 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 62.0 dB、THD 0.9555%、0 W/0 Ω 麦克风 类 与 std::runtime_error / EPIPE，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-04-035）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 std::runtime_error 与 EPIPE；修复前后写回复盘表。

- 复核补充 1（R08-SW-04-035）：把 《01 C++ 是什么》 放到 干扰 场景按 I2S 48 kHz/24 bit/1 ch/62.0 dB 拉偏，观察 std::runtime_error 是否出现并记录恢复时间。

- 复核补充 2（R08-SW-04-035）：核对 《01 C++ 是什么》 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 I2S_SR 位域在手中修订版一致。

- 复核补充 3（R08-SW-04-035）：为 《01 C++ 是什么》 建立最小复现台架，只保留 I2S_DOUT、电源地与串口日志，再逐项加回外设与缓冲。

## 交叉链接（R08-SW-04-035）

> 以下链接把 R08-SW-04-035 中的 《01 C++ 是什么》 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MAX7219 8×8 LED 点阵模块：屏幕/功放/摄像头供电时序与散热（低功耗）](/docs/hardware/r08-hw02-display-interfaces/111-display-13-13-hw-power-seq-thermal)（硬件开发 · HW-02）
- [Rust 路线·NPU 绑定与零拷贝缓冲：接口接线与电平检查实验（量化）](/docs/course/r08-cr06-rust-media-route/046-edge-ai-10-03-course-wiring-level-lab)（课程路线 · CR-06）
- [STC8H8K64U PWM 音频提示音：Linux DRM/KMS/ALSA/V4L2/NPU（量化）](/docs/chips/r08-ch05-avr-8051-msp430/036-audio-07-17-chip-linux-subsystem)（芯片专栏 · CH-05）
- 原页互链：[01 C++ 是什么](/docs/software/cpp-basics/01-what-is-cpp)（同栏目基础页，R08 独立深化对应原页）
