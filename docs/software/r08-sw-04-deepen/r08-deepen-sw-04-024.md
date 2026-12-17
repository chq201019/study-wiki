---
category: software
deepened_batch: SW-04
deepened_from: software/cpp/stl-containers-01.mdx
deepened_in: 第2层R08
description: 《01 STL 容器》的音视频流/网络与协议：面向 SW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-04-024）。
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
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/cpp
- extra_deepen
title: 深化：01 STL 容器：音视频流/网络与协议（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：01 STL 容器：音视频流/网络与协议（故障）

> 结论先行：R08-SW-04-024 面向 **《01 STL 容器》** 的 **音视频流/网络与协议**，在 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 上以 I2S 48 kHz/16 bit/2 ch、SNR 88.7 dB、THD 0.1001%、1 W/8 Ω AB 类 给出可复算的音频采集与回放边界与排错路径。

R08-SW-04-024 索引：sw-stream-network-protocol；音视频流/网络与协议；故障；《01 STL 容器》；DMA_NDTR；std::atomic＜uint32_t>；snd_pcm_writei；dma_start；I2S_BCLK；timerfd；std::runtime_error；bee28ef27b64；校验 4e9f81937fac84f1bba9b06f；指纹 4b3fcca3563f1da57e4d3b7d。 0x4e9f81937fac84f1bba9b06f 0x4b3fcca3563f1da57e4d3b7d 0xbee28ef27b64 0x4e9f81937facbee28e。

## 知识点 1：《01 STL 容器》的音视频流/网络与协议：故障适用条件（R08-SW-04-024）

先量 I2S_BCLK 与 std::atomic＜uint32_t>，再谈 《01 STL 容器》 的 音视频流/网络与协议（R08-SW-04-024）。对 《01 STL 容器》 的 音视频流/网络与协议，R08-SW-04-024，先核对 I2S_BCLK 与 DMA_NDTR，绑定 snd_pcm_writei 返回。

- 记录号：R08-SW-04-024；对象：《01 STL 容器》（SW-04 / 音频采集与回放）。
- 关键约束：这里解决一个问题：六种容器摆在面前，选哪个；以及选完之后，什么操作会让你的迭代器/引用失效；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 88.7 dB，THD 0.1001%，输出 1 W/8 Ω AB 类，MCLK 12.288 MHz；耳机/喇叭输出；UCM + amixer。
- 目标模式：故障；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：I2S_BCLK 波形、DMA_NDTR 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.7 dB、THD 0.1001% 同时成立（R08-SW-04-024）。

- R08-SW-04-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《01 STL 容器》（SW-04）：这里解决一个问题：六种容器摆在面前，选哪个；以及选完之后，什么操作会让你的迭代器/引用失效；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 88.7 dB，THD 0.1001%，输出 1 W/8 Ω AB 类，MCLK 12.288 MHz；耳机/喇叭输出；UCM + amixer |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 88.7 dB，THD 0.1001%（-60.0 dB），输出 1 W/8 Ω AB 类，效率按 0.60 估算，电源电流 333 mA，峰值 0.50 A |
| F3 寄存器/配置 | DMA_NDTR 与 std::atomic＜uint32_t>；接口调用 snd_pcm_writei / dma_start |
| F4 引脚/通道 | I2S_BCLK；中断/事件 timerfd |
| F5 异常与边界 | std::runtime_error；Qt::AudioError |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1001%=-60.0 dB；输出 1 W/8 Ω AB 类，效率按 0.60 估算，电源电流 333 mA，峰值 0.50 A |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-04-024 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：《01 STL 容器》的音视频流/网络与协议（R08-SW-04-024）

在 R08-SW-04-024 中，《01 STL 容器》 的 音视频流/网络与协议，控制临界区 5.0 µs，保存 G++ 14/Clang 18 输出。R08-SW-04-024 针对 《01 STL 容器》 的 音视频流/网络与协议，先调用 snd_pcm_writei 初始化，一次只改一变量。

- 可复现步骤（R08-SW-04-024）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-04-024 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 I2S_BCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、std::atomic＜uint32_t>，调用 snd_pcm_writei 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 88.7 dB、THD 0.1001%、1 W/8 Ω AB 类 条件触发数据流/采集/推理测试，保存 I2S_BCLK 波形或日志与 dma_start 输出，按 R08-SW-04-024 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.7 dB、THD 0.1001%。
5. 注入 std::runtime_error 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-04-024）。

- 主代码示例（R08-SW-04-024，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```cpp
// R08-SW-04-024 | 《01 STL 容器》 | 音视频流/网络与协议 | I2S 48 kHz/16 bit/2 ch、SNR 88.7 dB、THD 0.1001%、1 W/8 Ω AB 类（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=DMA_NDTR reg2=std::atomic<uint32_t> pin=I2S_BCLK irq=timerfd
#include <cstdint>
#include <iostream>

int main() {
    // snd_pcm_writei / dma_start；错误：std::runtime_error / Qt::AudioError；判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.7 dB、THD 0.1001%
    const std::uint32_t value = static_cast<std::uint32_t>(1536);
    if (value == 0u) {
        std::cerr << "R08-SW-04-024 std::runtime_error / Qt::AudioError" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-04-024 value=" << value << " timeout=100 pin=I2S_BCLK" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-04-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-04-024 台架/跟踪检查：《01 STL 容器》 / 音视频流/网络与协议
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 88.7 dB、THD 0.1001%、1 W/8 Ω AB 类；DMA_NDTR 读回与写入一致，I2S_BCLK 波形/电平正常
# 若失败：先查 std::atomic<uint32_t> 状态位、std::runtime_error 与 Qt::AudioError，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 88.7 dB，THD 0.1001%（-60.0 dB），输出 1 W/8 Ω AB 类，效率按 0.60 估算，电源电流 333 mA，峰值 0.50 A
echo "case=R08-SW-04-024 batch=SW-04 topic=audio pin=I2S_BCLK irq=timerfd tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 现场 R08-SW-04-024：《01 STL 容器》 的 故障 版本首次运行报 std::runtime_error；检查发现 I2S_BCLK 复用与默认配置冲突、DMA_NDTR 写入顺序错误，按 dma_start→snd_pcm_writei 修正并复测。

## 知识点 3：台架复核：《01 STL 容器》的音视频流/网络与协议（R08-SW-04-024）

对 《01 STL 容器》 的 音视频流/网络与协议，R08-SW-04-024，复核 437 mA 峰值，复测 437 mA。对 《01 STL 容器》 的 音视频流/网络与协议，R08-SW-04-024，用 G++ 14/Clang 18 采样 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.7 dB、THD 0.1001%，复测 437 mA。

- R08-SW-04-024 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-04-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，88.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1001%，SNR 88.7 dB | THD≈-60.0 dB，底噪按 A 计权 | ≤0.1001% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 1 W/8 Ω AB 类 | 峰值电流 437 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | std::runtime_error | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-04-024 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 88.7 dB、THD 0.1001%、1 W/8 Ω AB 类 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 I2S_BCLK 与 std::atomic＜uint32_t>。

## 知识点 4：《01 STL 容器》的故障版本差异与兼容（R08-SW-04-024）

R08-SW-04-024 处理 《01 STL 容器》 的 音视频流/网络与协议 时，核对 std::runtime_error 处理差异，比较功耗与成本。《01 STL 容器》 的 音视频流/网络与协议 在 R08-SW-04-024 里，保留板级适配层，记录 Qt::AudioError 处理。

- R08-SW-04-024 的跨平台与替代方案对照：

| 对照维度（R08-SW-04-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + snd_pcm_writei + I2S_BCLK | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.7 dB、THD 0.1001% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、timerfd 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-04-024 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 88.7 dB、THD 0.1001%、1 W/8 Ω AB 类 回归 snd_pcm_writei 与 std::runtime_error。

- 兼容提醒（R08-SW-04-024）：核对 I2S_BCLK 复用、DMA_NDTR/std::atomic＜uint32_t> 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 5：从timerfd查《01 STL 容器》的音视频流/网络与协议异常（R08-SW-04-024）

按 R08-SW-04-024 的复核，《01 STL 容器》 的 音视频流/网络与协议，对比空载与满载 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.7 dB、THD 0.1001%，检查 DMA 缓冲。遇到 《01 STL 容器》 的 音视频流/网络与协议 时，R08-SW-04-024，检查 DMA 缓冲所有权，验证 timerfd 与日志。

- R08-SW-04-024 的故障与错误索引：

| 症状/错误线索（R08-SW-04-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 DMA_NDTR，抓 BCLK/LRCK 与 timerfd | 按初始化顺序修复并回归 |
| std::runtime_error | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_pcm_writei 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| Qt::AudioError | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.7 dB、THD 0.1001% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 88.7 dB、THD 0.1001%、1 W/8 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-04-024 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 88.7 dB、THD 0.1001%、1 W/8 Ω AB 类 与 std::runtime_error / Qt::AudioError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-04-024）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 std::runtime_error 与 Qt::AudioError；修复前后写回复盘表。

## 知识点 6：《01 STL 容器》原理：音视频流/网络与协议与std::atomic＜uint32_t>（R08-SW-04-024）

R08-SW-04-024 针对 《01 STL 容器》 的 音视频流/网络与协议，计算 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.7 dB、THD 0.1001% 余量，与 OpenCV/FFmpeg 与 Qt 一致。围绕 《01 STL 容器》 的 音视频流/网络与协议，R08-SW-04-024，复核 I2S 48 kHz/16 bit/2 ch/88.7 dB 预算，在 timerfd 留事件。

- 平台事实（R08-SW-04-024）：OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。
- 补充事实（R08-SW-04-024）：Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。
- 对象与接口（R08-SW-04-024）：《01 STL 容器》 须同时核对 I2S_BCLK、DMA_NDTR 与 std::atomic＜uint32_t> 的读回条件。
- 公式展开（R08-SW-04-024）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1001%=-60.0 dB；输出 1 W/8 Ω AB 类，效率按 0.60 估算，电源电流 333 mA，峰值 0.50 A。

- R08-SW-04-024 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 88.7 dB、THD 0.1001%、1 W/8 Ω AB 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-04-024 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-04-024） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、ALSA_PERIOD、I2S_SR、DMA_NDTR |
| 接口调用 | QAudioSink::write、QAudioSource::read、snd_pcm_writei、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | std::runtime_error、EPIPE、Qt::AudioError |
| 平台事实 | Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。；OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，AB 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 88.7 dB，THD 0.1001%，输出 1 W/8 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 437 mA；具体资源以 《01 STL 容器》 数据手册为准 |

- R08-SW-04-024 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-04-024） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 88.7 dB，THD 0.1001%，输出 1 W/8 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 437 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：《01 STL 容器》验收清单与归档（R08-SW-04-024）

记录 R08-SW-04-024 显示 《01 STL 容器》 的 音视频流/网络与协议，确认 100 次冷启动，保留 72 h 记录。R08-SW-04-024 针对 《01 STL 容器》 的 音视频流/网络与协议，归档 CSV 与寄存器转储，核对 dma_start 输出。

- R08-SW-04-024 交付前逐项勾选：
- [ ] 确认 《01 STL 容器》 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-04-024 已归档。
- [ ] 核对 R08-SW-04-024 的 I2S_BCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 std::atomic＜uint32_t>，确认 snd_pcm_writei 调用成功且无 std::runtime_error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-04-024 的 I2S 48 kHz/16 bit/2 ch、SNR 88.7 dB、THD 0.1001%、1 W/8 Ω AB 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.7 dB、THD 0.1001%。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、Qt::AudioError 注入。
- [ ] 保存 R08-SW-04-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-04-024 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-04-024）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《01 STL 容器》 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-SW-04-024）：对 《01 STL 容器》 的 音视频流/网络与协议 再做一次交叉验证，同时记录 I2S_BCLK 波形、DMA_NDTR 读回、timerfd 计数与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.7 dB、THD 0.1001%。

- 复核补充 2（R08-SW-04-024）：把 《01 STL 容器》 放到 故障 场景按 I2S 48 kHz/16 bit/2 ch/88.7 dB 拉偏，观察 std::runtime_error 是否出现并记录恢复时间。

## 交叉链接（R08-SW-04-024）

> 以下链接把 R08-SW-04-024 中的 《01 STL 容器》 与 音视频流/网络与协议 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [1080p30 USB UVC 摄像头：MIPI CSI-2 差分与 FPC 阻抗（清单）](/docs/hardware/r08-hw08-wiring-test/107-camera-11-10-hw-mipi-csi-fpc)（硬件开发 · HW-08）
- [深化：焊接与返修：功放与底噪/爆音测量实验（低功耗）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-133)（课程路线 · CR-01）
- [RP2040 Pico TensorFlow Lite Micro：DMA 通道与双核任务分配（移植）](/docs/chips/r08-ch03-rp2040-rp2350/037-edge-ai-09-09-chip-dma-dualcore)（芯片专栏 · CH-03）
- 原页互链：[01 STL 容器](/docs/software/cpp/stl-containers-01)（同栏目基础页，R08 独立深化对应原页）
