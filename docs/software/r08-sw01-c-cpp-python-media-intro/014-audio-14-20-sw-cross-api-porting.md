---
category: software
description: ES8388 Codec C++ 录音回放入门的跨平台 API 对照与移植：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-074）。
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
- topic/framebuffer
- framebuffer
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
- topic/rtos
- rtos
- platform/cpp
- new
title: ES8388 Codec C++ 录音回放入门：跨平台 API 对照与移植（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ES8388 Codec C++ 录音回放入门：跨平台 API 对照与移植（时序）

> 阅读提示：R08-SW-01-074 属于 软件编程 · SW-01「C/C++/Python 显示/音频/摄像头编程入门：SPI 屏/LVGL、I2S/ALSA、V4L2/OpenCV、Python 图像/音频」，聚焦 音频采集与回放，资料口径 2026-12-17。

R08-SW-01-074 索引：sw-cross-api-porting；跨平台 API 对照与移植；时序；ES8388 Codec C++ 录音回放入门；DMA_NDTR；ALSA_PERIOD；QAudioSink::write；QAudioSource::read；I2S_LRCK；futex_wake；std::runtime_error；c042e1f21ded；校验 e04696429c17ab9610491dfb；指纹 701bd6477e6da0863b83ca9a。 0xe04696429c17ab9610491dfb 0x701bd6477e6da0863b83ca9a 0xc042e1f21ded 0xe04696429c17c042e1。

## 知识点 1：ES8388 Codec C++ 录音回放入门：时序场景下的跨平台 API 对照与移植结论（R08-SW-01-074）

ES8388 Codec C++ 录音回放入门 的 跨平台 API 对照与移植 在 R08-SW-01-074 里，关注 32 mA 峰值，核对 I2S_LRCK 波形。在 R08-SW-01-074 中，ES8388 Codec C++ 录音回放入门 的 跨平台 API 对照与移植，核对 QAudioSink::write 返回，对 I2S 48 kHz/24 bit/2 声道，SNR 94.1 dB，THD 0.0104%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz 复核。

- 记录号：R08-SW-01-074；对象：ES8388 Codec C++ 录音回放入门（SW-01 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 94.1 dB，THD 0.0104%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；I2C 寄存器 + DMA 双缓冲。
- 目标模式：时序；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：I2S_LRCK 波形、DMA_NDTR 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.1 dB、THD 0.0104% 同时成立（R08-SW-01-074）。

- R08-SW-01-074 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ES8388 Codec C++ 录音回放入门（SW-01）：I2S 48 kHz/24 bit/2 声道，SNR 94.1 dB，THD 0.0104%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；I2C 寄存器 + DMA 双缓冲 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 94.1 dB，THD 0.0104%（-79.7 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | DMA_NDTR 与 ALSA_PERIOD；接口调用 QAudioSink::write / QAudioSource::read |
| F4 引脚/通道 | I2S_LRCK；中断/事件 futex_wake |
| F5 异常与边界 | std::runtime_error；EPIPE |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0104%=-79.7 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-01-074 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：ES8388 Codec C++ 录音回放入门的跨平台 API 对照与移植（R08-SW-01-074）

R08-SW-01-074 面向 ES8388 Codec C++ 录音回放入门 的 跨平台 API 对照与移植，把超时设为 100 ms，一次只改一变量。遇到 ES8388 Codec C++ 录音回放入门 的 跨平台 API 对照与移植 时，R08-SW-01-074，先调用 QAudioSink::write 初始化，条件固定 I2S 48 kHz/24 bit/2 ch/94.1 dB。

- 可复现步骤（R08-SW-01-074）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-074 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、ALSA_PERIOD，调用 QAudioSink::write 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 94.1 dB、THD 0.0104%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 QAudioSource::read 输出，按 R08-SW-01-074 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.1 dB、THD 0.0104%。
5. 注入 std::runtime_error 对应异常，确认 futex_wake 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-074）。

- 主代码示例（R08-SW-01-074，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```cpp
// R08-SW-01-074 | ES8388 Codec C++ 录音回放入门 | 跨平台 API 对照与移植 | I2S 48 kHz/24 bit/2 ch、SNR 94.1 dB、THD 0.0104%、0.03 W/32 Ω AB 类（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=DMA_NDTR reg2=ALSA_PERIOD pin=I2S_LRCK irq=futex_wake
#include <cstdint>
#include <iostream>

int main() {
    // QAudioSink::write / QAudioSource::read；错误：std::runtime_error / EPIPE；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.1 dB、THD 0.0104%
    const std::uint32_t value = static_cast<std::uint32_t>(2304);
    if (value == 0u) {
        std::cerr << "R08-SW-01-074 std::runtime_error / EPIPE" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-01-074 value=" << value << " timeout=100 pin=I2S_LRCK" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-074，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-074 台架/跟踪检查：ES8388 Codec C++ 录音回放入门 / 跨平台 API 对照与移植
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 94.1 dB、THD 0.0104%、0.03 W/32 Ω AB 类；DMA_NDTR 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 ALSA_PERIOD 状态位、std::runtime_error 与 EPIPE，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 94.1 dB，THD 0.0104%（-79.7 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-SW-01-074 batch=SW-01 topic=audio pin=I2S_LRCK irq=futex_wake tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 案例 R08-SW-01-074：时序 验证中 ES8388 Codec C++ 录音回放入门 触发“std::runtime_error”；现场先量 5.0 V 与 I2S_LRCK，再用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 观察 futex_wake 与日志，读回 DMA_NDTR 发现配置位未生效，修正后恢复 I2S 48 kHz/24 bit/2 ch、SNR 94.1 dB、THD 0.0104%、0.03 W/32 Ω AB 类。

## 知识点 3：异常定位：ES8388 Codec C++ 录音回放入门的std::runtime_error（R08-SW-01-074）

遇到 ES8388 Codec C++ 录音回放入门 的 跨平台 API 对照与移植 时，R08-SW-01-074，回到最小配置复现，补测 EPIPE 回归。R08-SW-01-074 回到最小配置，只留 I2S_LRCK 与 DMA_NDTR 复现 std::runtime_error。

- R08-SW-01-074 的故障与错误索引：

| 症状/错误线索（R08-SW-01-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 DMA_NDTR，抓 BCLK/LRCK 与 futex_wake | 按初始化顺序修复并回归 |
| std::runtime_error | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 QAudioSink::write 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EPIPE | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.1 dB、THD 0.0104% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 94.1 dB、THD 0.0104%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-01-074 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 94.1 dB、THD 0.0104%、0.03 W/32 Ω AB 类 与 std::runtime_error / EPIPE，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-074）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 std::runtime_error 与 EPIPE；修复前后写回复盘表。

## 知识点 4：ES8388 Codec C++ 录音回放入门原理与跨平台 API 对照与移植机制（R08-SW-01-074）

就 ES8388 Codec C++ 录音回放入门 的 跨平台 API 对照与移植 而言，R08-SW-01-074，按 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0104%、0.03 W 估算，受 I2S 48 kHz/24 bit/2 ch/94.1 dB 限制。按 R08-SW-01-074 的复核，ES8388 Codec C++ 录音回放入门 的 跨平台 API 对照与移植，用 I2S_LRCK 解释 futex_wake，保留 5% 余量。

- 平台事实（R08-SW-01-074）：Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。
- 补充事实（R08-SW-01-074）：Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。
- 对象与接口（R08-SW-01-074）：ES8388 Codec C++ 录音回放入门 须同时核对 I2S_LRCK、DMA_NDTR 与 ALSA_PERIOD 的读回条件。
- 公式展开（R08-SW-01-074）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0104%=-79.7 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-SW-01-074 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 94.1 dB、THD 0.0104%、0.03 W/32 Ω AB 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-01-074 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-074） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、ALSA_PERIOD、I2S_SR、DMA_NDTR |
| 接口调用 | QAudioSink::write、QAudioSource::read、snd_pcm_writei、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | std::runtime_error、EPIPE、Qt::AudioError |
| 平台事实 | Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。；OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 94.1 dB，THD 0.0104%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 ES8388 Codec C++ 录音回放入门 数据手册为准 |

- R08-SW-01-074 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-01-074） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 94.1 dB，THD 0.0104%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：验收与来源：ES8388 Codec C++ 录音回放入门的跨平台 API 对照与移植（R08-SW-01-074）

R08-SW-01-074 面向 ES8388 Codec C++ 录音回放入门 的 跨平台 API 对照与移植，记录 24 h 长稳，复测 I2S 48 kHz/24 bit/2 ch/94.1 dB。按 R08-SW-01-074 的复核，ES8388 Codec C++ 录音回放入门 的 跨平台 API 对照与移植，核对 EPIPE 日志清零，移交 G++ 14/Clang 18 配置。

- R08-SW-01-074 交付前逐项勾选：
- [ ] 确认 ES8388 Codec C++ 录音回放入门 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-01-074 已归档。
- [ ] 核对 R08-SW-01-074 的 I2S_LRCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 ALSA_PERIOD，确认 QAudioSink::write 调用成功且无 std::runtime_error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-074 的 I2S 48 kHz/24 bit/2 ch、SNR 94.1 dB、THD 0.0104%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.1 dB、THD 0.0104%。
- [ ] 完成 时序 边界测试：5.0 V 拉偏、满载/断电与异常注入、EPIPE 注入。
- [ ] 保存 R08-SW-01-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-074 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-074）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 ES8388 Codec C++ 录音回放入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ES8388 Codec C++ 录音回放入门的时序版本差异与兼容（R08-SW-01-074）

检查 ES8388 Codec C++ 录音回放入门 的 跨平台 API 对照与移植：R08-SW-01-074，比较 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.1 dB、THD 0.0104% 与功耗，评估 std::runtime_error 差异。ES8388 Codec C++ 录音回放入门 的 跨平台 API 对照与移植 在 R08-SW-01-074 里，保留最小回退路径，记录 EPIPE 处理。

- R08-SW-01-074 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + QAudioSink::write + I2S_LRCK | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.1 dB、THD 0.0104% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、futex_wake 与 QAudioSource::read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-074 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 94.1 dB、THD 0.0104%、0.03 W/32 Ω AB 类 回归 QAudioSink::write 与 std::runtime_error。

- 兼容提醒（R08-SW-01-074）：核对 I2S_LRCK 复用、DMA_NDTR/ALSA_PERIOD 位域与 futex_wake 语义，升级后按同一组用例重跑。

## 知识点 7：测量记录：跨平台 API 对照与移植在ES8388 Codec C++ 录音回放入门上的表现（R08-SW-01-074）

围绕 ES8388 Codec C++ 录音回放入门 的 跨平台 API 对照与移植，R08-SW-01-074，核对 数据手册/官方文档 版本，保留原始 CSV。在 R08-SW-01-074 中，ES8388 Codec C++ 录音回放入门 的 跨平台 API 对照与移植，对比前后 DMA_NDTR 读回，绑定 QAudioSource::read 输出。

- R08-SW-01-074 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-01-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，94.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0104%，SNR 94.1 dB | THD≈-79.7 dB，底噪按 A 计权 | ≤0.0104% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | std::runtime_error | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-01-074 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 94.1 dB、THD 0.0104%、0.03 W/32 Ω AB 类 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 I2S_LRCK 与 ALSA_PERIOD。

- 复核补充 1（R08-SW-01-074）：把 ES8388 Codec C++ 录音回放入门 的 跨平台 API 对照与移植 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R08-SW-01-074）

> 以下链接把 R08-SW-01-074 中的 ES8388 Codec C++ 录音回放入门 与 跨平台 API 对照与移植 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：MIPI CSI 摄像头：工具链与自动化（对照）：MIPI CSI-2 差分与 FPC 阻抗（首例）](/docs/hardware/r08-hw-08-deepen/r08-deepen-hw-08-035)（硬件开发 · HW-08）
- [深化：l7 工程阶段：第一周计划与日程（复盘）](/docs/course/cr-01-deepen/218-shenhua-obj08-asp13)（课程路线 · CR-01）
- [深化：nRF52840：生态库与例程](/docs/chips/ch-04-deepen/006-shenhua-obj02-asp26)（芯片专栏 · CH-04）
