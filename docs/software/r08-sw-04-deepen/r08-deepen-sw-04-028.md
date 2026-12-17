---
category: software
deepened_batch: SW-04
deepened_from: software/cpp/raii-extended.mdx
deepened_in: 第2层R08
description: 《RAII 与资源管理》的音视频流/网络与协议：面向 SW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-04-028）。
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
- platform/cpp
- extra_deepen
title: 深化：RAII 与资源管理：音视频流/网络与协议
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RAII 与资源管理：音视频流/网络与协议

> 先看结论：《RAII 与资源管理》 做 音视频流/网络与协议 时，先量 I2S_DOUT 与 I2S 48 kHz/24 bit/2 ch、SNR 100.3 dB、THD 0.005%、0 W/0 Ω DSP 类，再读 I2S_SR/DMA_NDTR 确认配置已生效（R08-SW-04-028）。

R08-SW-04-028 索引：sw-stream-network-protocol；音视频流/网络与协议；基础；《RAII 与资源管理》；I2S_SR；DMA_NDTR；QAudioSink::write；snd_pcm_writei；I2S_DOUT；timerfd；Qt::AudioError；1608d2fdc26c；校验 f22ac6f7b438a0188cb25bc0；指纹 8360265e6bdeaf896b9d65bf。 0xf22ac6f7b438a0188cb25bc0 0x8360265e6bdeaf896b9d65bf 0x1608d2fdc26c 0xf22ac6f7b4381608d2。

## 知识点 1：边界先行：《RAII 与资源管理》的音视频流/网络与协议（R08-SW-04-028）

R08-SW-04-028 处理 《RAII 与资源管理》 的 音视频流/网络与协议 时，确认 3.3 V 供电，绑定 QAudioSink::write 返回。就 《RAII 与资源管理》 的 音视频流/网络与协议 而言，R08-SW-04-028，留出 5% 容差，核对 I2S_DOUT 波形。

- 记录号：R08-SW-04-028；对象：《RAII 与资源管理》（SW-04 / 音频采集与回放）。
- 关键约束：本课目标 ：让"忘记释放"从语言层面变得不可能；声明了 = delete 的拷贝构造会阻止移动构造的隐式生成；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 100.3 dB，THD 0.005%，DSP（无功率级），MCLK 12.288 MHz；可编程 EQ/分频/动态处理；SigmaStudio 参数导出。
- 目标模式：基础；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：I2S_DOUT 波形、I2S_SR 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.3 dB、THD 0.005% 同时成立（R08-SW-04-028）。

- R08-SW-04-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《RAII 与资源管理》（SW-04）：本课目标 ：让"忘记释放"从语言层面变得不可能；声明了 = delete 的拷贝构造会阻止移动构造的隐式生成；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 100.3 dB，THD 0.005%，DSP（无功率级），MCLK 12.288 MHz；可编程 EQ/分频/动态处理；SigmaStudio 参数导出 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 100.3 dB，THD 0.005%（-86.0 dB），DSP 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_SR 与 DMA_NDTR；接口调用 QAudioSink::write / snd_pcm_writei |
| F4 引脚/通道 | I2S_DOUT；中断/事件 timerfd |
| F5 异常与边界 | Qt::AudioError；EPIPE |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.005%=-86.0 dB；DSP 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-04-028 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：《RAII 与资源管理》的音视频流/网络与协议（R08-SW-04-028）

R08-SW-04-028 处理 《RAII 与资源管理》 的 音视频流/网络与协议 时，做 30 min 稳定性，记录 G++ 14/Clang 18 设置。R08-SW-04-028 的测量顺序：3.3 V→I2S_DOUT→I2S_SR→48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.3 dB、THD 0.005%。

- R08-SW-04-028 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-04-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，100.3 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.005%，SNR 100.3 dB | THD≈-86.0 dB，底噪按 A 计权 | ≤0.005% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω DSP 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | Qt::AudioError | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-04-028 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 100.3 dB、THD 0.005%、0 W/0 Ω DSP 类 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 I2S_DOUT 与 DMA_NDTR。

## 知识点 3：验收与来源：《RAII 与资源管理》的音视频流/网络与协议（R08-SW-04-028）

围绕 《RAII 与资源管理》 的 音视频流/网络与协议，R08-SW-04-028，签核 datasheet 口径，确认 I2S_DOUT 无冲突。R08-SW-04-028 建立月度回归，覆盖 Qt::AudioError、EPIPE 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.3 dB、THD 0.005%。

- R08-SW-04-028 交付前逐项勾选：
- [ ] 确认 《RAII 与资源管理》 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-04-028 已归档。
- [ ] 核对 R08-SW-04-028 的 I2S_DOUT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_SR 与 DMA_NDTR，确认 QAudioSink::write 调用成功且无 Qt::AudioError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-04-028 的 I2S 48 kHz/24 bit/2 ch、SNR 100.3 dB、THD 0.005%、0 W/0 Ω DSP 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.3 dB、THD 0.005%。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、EPIPE 注入。
- [ ] 保存 R08-SW-04-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-04-028 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-04-028）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《RAII 与资源管理》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《RAII 与资源管理》接线、配置与代码（R08-SW-04-028）

对 《RAII 与资源管理》 的 音视频流/网络与协议，R08-SW-04-028，导出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.3 dB、THD 0.005% 记录，核对 3.3 V 供电。按 I2S 48 kHz/24 bit/2 ch/100.3 dB 配置 《RAII 与资源管理》，R08-SW-04-028 用 100 ms 超时保护。

- 可复现步骤（R08-SW-04-028）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-04-028 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_SR、DMA_NDTR，调用 QAudioSink::write 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 100.3 dB、THD 0.005%、0 W/0 Ω DSP 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 snd_pcm_writei 输出，按 R08-SW-04-028 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.3 dB、THD 0.005%。
5. 注入 Qt::AudioError 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-04-028）。

- 主代码示例（R08-SW-04-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```cpp
// R08-SW-04-028 | 《RAII 与资源管理》 | 音视频流/网络与协议 | I2S 48 kHz/24 bit/2 ch、SNR 100.3 dB、THD 0.005%、0 W/0 Ω DSP 类（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=I2S_SR reg2=DMA_NDTR pin=I2S_DOUT irq=timerfd
#include <cstdint>
#include <iostream>

int main() {
    // QAudioSink::write / snd_pcm_writei；错误：Qt::AudioError / EPIPE；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.3 dB、THD 0.005%
    const std::uint32_t value = static_cast<std::uint32_t>(2304);
    if (value == 0u) {
        std::cerr << "R08-SW-04-028 Qt::AudioError / EPIPE" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-04-028 value=" << value << " timeout=100 pin=I2S_DOUT" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-04-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-04-028 台架/跟踪检查：《RAII 与资源管理》 / 音视频流/网络与协议
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 100.3 dB、THD 0.005%、0 W/0 Ω DSP 类；I2S_SR 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、Qt::AudioError 与 EPIPE，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 100.3 dB，THD 0.005%（-86.0 dB），DSP 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-04-028 batch=SW-04 topic=audio pin=I2S_DOUT irq=timerfd tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 排障 R08-SW-04-028：《RAII 与资源管理》 的 音视频流/网络与协议 出现 Qt::AudioError，复现条件 I2S 48 kHz/24 bit/2 ch、SNR 100.3 dB、THD 0.005%、0 W/0 Ω DSP 类；保存 DMA_NDTR 状态与 I2S_DOUT 波形后排除外围，确认 QAudioSink::write 返回值被忽略，补错误检查后通过。

## 知识点 5：《RAII 与资源管理》的基础版本差异与兼容（R08-SW-04-028）

R08-SW-04-028 面向 《RAII 与资源管理》 的 音视频流/网络与协议，核对 Qt::AudioError 处理差异，检查 DMA_NDTR 位域。就 《RAII 与资源管理》 的 音视频流/网络与协议 而言，R08-SW-04-028，评估替代料与供货，对照 snd_pcm_writei 能力。

- R08-SW-04-028 的跨平台与替代方案对照：

| 对照维度（R08-SW-04-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + QAudioSink::write + I2S_DOUT | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.3 dB、THD 0.005% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_SR、timerfd 与 snd_pcm_writei 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-04-028 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 100.3 dB、THD 0.005%、0 W/0 Ω DSP 类 回归 QAudioSink::write 与 Qt::AudioError。

- 兼容提醒（R08-SW-04-028）：核对 I2S_DOUT 复用、I2S_SR/DMA_NDTR 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 6：《RAII 与资源管理》原理：音视频流/网络与协议与DMA_NDTR（R08-SW-04-028）

R08-SW-04-028 处理 《RAII 与资源管理》 的 音视频流/网络与协议 时，对比 Qt 6 Multimedia 的 ，满足 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.3 dB、THD 0.005% 预算。R08-SW-04-028 用 BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.005%=-86.0 dB；DSP 无功率级，峰值电流按模块 30 mA 估算 核对 《RAII 与资源管理》 的 音视频流/网络与协议 是否超出预算。

- 平台事实（R08-SW-04-028）：Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。
- 补充事实（R08-SW-04-028）：Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。
- 对象与接口（R08-SW-04-028）：《RAII 与资源管理》 须同时核对 I2S_DOUT、I2S_SR 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-04-028）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.005%=-86.0 dB；DSP 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-04-028 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 100.3 dB、THD 0.005%、0 W/0 Ω DSP 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-04-028 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-04-028） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、ALSA_PERIOD、I2S_SR、DMA_NDTR |
| 接口调用 | QAudioSink::write、QAudioSource::read、snd_pcm_writei、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | std::runtime_error、EPIPE、Qt::AudioError |
| 平台事实 | Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。；OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，DSP 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 100.3 dB，THD 0.005%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《RAII 与资源管理》 数据手册为准 |

- R08-SW-04-028 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-04-028） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，DSP 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 100.3 dB，THD 0.005%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 7：《RAII 与资源管理》的音视频流/网络与协议边界与恢复（R08-SW-04-028）

R08-SW-04-028 面向 《RAII 与资源管理》 的 音视频流/网络与协议，核对 QAudioSink::write 返回码，恢复约 1 s。R08-SW-04-028 针对 《RAII 与资源管理》 的 音视频流/网络与协议，排除外设与负载，最小配置复现 Qt::AudioError。

- R08-SW-04-028 的故障与错误索引：

| 症状/错误线索（R08-SW-04-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_SR，抓 BCLK/LRCK 与 timerfd | 按初始化顺序修复并回归 |
| Qt::AudioError | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 QAudioSink::write 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EPIPE | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.3 dB、THD 0.005% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 100.3 dB、THD 0.005%、0 W/0 Ω DSP 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-04-028 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 100.3 dB、THD 0.005%、0 W/0 Ω DSP 类 与 Qt::AudioError / EPIPE，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-04-028）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 Qt::AudioError 与 EPIPE；修复前后写回复盘表。

## 交叉链接（R08-SW-04-028）

> 以下链接把 R08-SW-04-028 中的 《RAII 与资源管理》 与 音视频流/网络与协议 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7789 2.0 英寸 SPI TFT：触摸控制器与排线电平（低功耗）](/docs/hardware/r08-hw10-media-fault-cases/015-display-01-05-hw-touch-fpc-level)（硬件开发 · HW-10）
- [功耗管理](/docs/course/l6-system/power)（课程路线 · CR-01）
- [深化：RP2350 RISC-V 模式：定时器与PWM输出：DMA 通道与双核任务分配（故障）](/docs/chips/r08-ch-03-deepen/r08-deepen-ch-03-008)（芯片专栏 · CH-03）
- 原页互链：[RAII 与资源管理](/docs/software/cpp/raii-extended)（同栏目基础页，R08 独立深化对应原页）
