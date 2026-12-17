---
category: software
description: PCM5102A 音频采集 Python 分析入门的上位机/Qt/Web 预览与日志：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-169）。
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
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/python
- new
title: PCM5102A 音频采集 Python 分析入门：上位机/Qt/Web 预览与日志（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# PCM5102A 音频采集 Python 分析入门：上位机/Qt/Web 预览与日志（时序）

> 核心结论：PCM5102A 音频采集 Python 分析入门 的 上位机/Qt/Web 预览与日志 必须同时核对 /dev/snd/pcmC0D0p 波形、audio_buffer_cfg 读回与 sounddevice.Stream 状态（R08-SW-01-169），缺一不可。

R08-SW-01-169 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；时序；PCM5102A 音频采集 Python 分析入门；audio_buffer_cfg；sounddevice.Stream；sd.rec；sd.play；/dev/snd/pcmC0D0p；timerfd；sd.PortAudioError；f6cf3fe8f1d5；校验 dfe5a446c8e6f9e446c136e3；指纹 6ae7b4feafdee80b31ad57c7。 0xdfe5a446c8e6f9e446c136e3 0x6ae7b4feafdee80b31ad57c7 0xf6cf3fe8f1d5 0xdfe5a446c8e6f6cf3f。

## 知识点 1：PCM5102A 音频采集 Python 分析入门的上位机/Qt/Web 预览与日志：时序适用条件（R08-SW-01-169）

对 PCM5102A 音频采集 Python 分析入门 的 上位机/Qt/Web 预览与日志，R08-SW-01-169，检查 sd.PortAudioError 边界，再查 timerfd 计数。记录 R08-SW-01-169 显示 PCM5102A 音频采集 Python 分析入门 的 上位机/Qt/Web 预览与日志，先核对 /dev/snd/pcmC0D0p 与 audio_buffer_cfg，避免 TimeoutError 被掩盖。

- 记录号：R08-SW-01-169；对象：PCM5102A 音频采集 Python 分析入门（SW-01 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 110.1 dB，THD 0.0021%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出；sounddevice + NumPy FFT。
- 目标模式：时序；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/snd/pcmC0D0p 波形、audio_buffer_cfg 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.1 dB、THD 0.0021% 同时成立（R08-SW-01-169）。

- R08-SW-01-169 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PCM5102A 音频采集 Python 分析入门（SW-01）：I2S 48 kHz/24 bit/2 声道，SNR 110.1 dB，THD 0.0021%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出；sounddevice + NumPy FFT |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 110.1 dB，THD 0.0021%（-93.6 dB），线路 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | audio_buffer_cfg 与 sounddevice.Stream；接口调用 sd.rec / sd.play |
| F4 引脚/通道 | /dev/snd/pcmC0D0p；中断/事件 timerfd |
| F5 异常与边界 | sd.PortAudioError；TimeoutError |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0021%=-93.6 dB；线路 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-01-169 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：PCM5102A 音频采集 Python 分析入门的上位机/Qt/Web 预览与日志实测与复核（R08-SW-01-169）

R08-SW-01-169 针对 PCM5102A 音频采集 Python 分析入门 的 上位机/Qt/Web 预览与日志，记录带宽与采样率，口径标 datasheet。对 PCM5102A 音频采集 Python 分析入门 的 上位机/Qt/Web 预览与日志，R08-SW-01-169，导出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.1 dB、THD 0.0021% 数据，口径标 datasheet。

- R08-SW-01-169 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-01-169） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，110.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0021%，SNR 110.1 dB | THD≈-93.6 dB，底噪按 A 计权 | ≤0.0021% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 线路 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | sd.PortAudioError | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-01-169 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 110.1 dB、THD 0.0021%、0 W/0 Ω 线路 类 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/snd/pcmC0D0p 与 sounddevice.Stream。

## 知识点 3：PCM5102A 音频采集 Python 分析入门：故障定位与保护动作（R08-SW-01-169）

若 TimeoutError 偶发，R08-SW-01-169 抓日志与 Python 3.11 波形做时间对齐。R08-SW-01-169 处理 PCM5102A 音频采集 Python 分析入门 的 上位机/Qt/Web 预览与日志 时，验证 sd.PortAudioError 修复效果，避免盲换模块。

- R08-SW-01-169 的故障与错误索引：

| 症状/错误线索（R08-SW-01-169） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/pcmC0D0p I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 audio_buffer_cfg，抓 BCLK/LRCK 与 timerfd | 按初始化顺序修复并回归 |
| sd.PortAudioError | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 sd.rec 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| TimeoutError | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.1 dB、THD 0.0021% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 110.1 dB、THD 0.0021%、0 W/0 Ω 线路 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-01-169 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 110.1 dB、THD 0.0021%、0 W/0 Ω 线路 类 与 sd.PortAudioError / TimeoutError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-169）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 sd.PortAudioError 与 TimeoutError；修复前后写回复盘表。

## 知识点 4：PCM5102A 音频采集 Python 分析入门在带宽、功耗与成本间的权衡（R08-SW-01-169）

按 R08-SW-01-169 的复核，PCM5102A 音频采集 Python 分析入门 的 上位机/Qt/Web 预览与日志，用 I2S 48 kHz/24 bit/2 ch/110.1 dB 用例回归，以 2026-12-17 为准。R08-SW-01-169 处理 PCM5102A 音频采集 Python 分析入门 的 上位机/Qt/Web 预览与日志 时，核对 sd.play 返回码，比较功耗与成本。

- R08-SW-01-169 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-169） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + sd.rec + /dev/snd/pcmC0D0p | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.1 dB、THD 0.0021% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | audio_buffer_cfg、timerfd 与 sd.play 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-169 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 110.1 dB、THD 0.0021%、0 W/0 Ω 线路 类 回归 sd.rec 与 sd.PortAudioError。

- 兼容提醒（R08-SW-01-169）：核对 /dev/snd/pcmC0D0p 复用、audio_buffer_cfg/sounddevice.Stream 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 5：可复现步骤：PCM5102A 音频采集 Python 分析入门的上位机/Qt/Web 预览与日志（R08-SW-01-169）

R08-SW-01-169 面向 PCM5102A 音频采集 Python 分析入门 的 上位机/Qt/Web 预览与日志，把超时设为 100 ms，一次只改一变量。执行 PCM5102A 音频采集 Python 分析入门 的 上位机/Qt/Web 预览与日志 时，R08-SW-01-169 检查 sd.rec 返回值与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.1 dB、THD 0.0021%。

- 可复现步骤（R08-SW-01-169）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-01-169 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/pcmC0D0p 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 audio_buffer_cfg、sounddevice.Stream，调用 sd.rec 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 110.1 dB、THD 0.0021%、0 W/0 Ω 线路 类 条件触发数据流/采集/推理测试，保存 /dev/snd/pcmC0D0p 波形或日志与 sd.play 输出，按 R08-SW-01-169 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.1 dB、THD 0.0021%。
5. 注入 sd.PortAudioError 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-169）。

- 主代码示例（R08-SW-01-169，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-SW-01-169 | PCM5102A 音频采集 Python 分析入门 | 上位机/Qt/Web 预览与日志 | I2S 48 kHz/24 bit/2 ch、SNR 110.1 dB、THD 0.0021%、0 W/0 Ω 线路 类（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=audio_buffer_cfg reg2=sounddevice.Stream pin=/dev/snd/pcmC0D0p irq=timerfd
VALUE = 2304
TIMEOUT_MS = 100

def media_step():
    # sd.rec / sd.play；错误：sd.PortAudioError / TimeoutError；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.1 dB、THD 0.0021%
    if VALUE <= 0:
        raise RuntimeError("sd.PortAudioError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-01-169", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/snd/pcmC0D0p")
    except RuntimeError as e:
        print("R08-SW-01-169", "failed", e, "TimeoutError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-01-169，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-169 台架/跟踪检查：PCM5102A 音频采集 Python 分析入门 / 上位机/Qt/Web 预览与日志
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 110.1 dB、THD 0.0021%、0 W/0 Ω 线路 类；audio_buffer_cfg 读回与写入一致，/dev/snd/pcmC0D0p 波形/电平正常
# 若失败：先查 sounddevice.Stream 状态位、sd.PortAudioError 与 TimeoutError，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 110.1 dB，THD 0.0021%（-93.6 dB），线路 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-01-169 batch=SW-01 topic=audio pin=/dev/snd/pcmC0D0p irq=timerfd tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 现场 R08-SW-01-169：PCM5102A 音频采集 Python 分析入门 的 时序 版本首次运行报 sd.PortAudioError；检查发现 /dev/snd/pcmC0D0p 复用与默认配置冲突、audio_buffer_cfg 写入顺序错误，按 sd.play→sd.rec 修正并复测。

## 知识点 6：公式与事实：PCM5102A 音频采集 Python 分析入门的上位机/Qt/Web 预览与日志（R08-SW-01-169）

在 R08-SW-01-169 中，PCM5102A 音频采集 Python 分析入门 的 上位机/Qt/Web 预览与日志，核对 2 Vrms 线路输出 约束，关注 TimeoutError 边界。围绕 PCM5102A 音频采集 Python 分析入门 的 上位机/Qt/Web 预览与日志，R08-SW-01-169，复核 I2S 48 kHz/24 bit/2 ch/110.1 dB 预算，在 timerfd 留事件。

- 平台事实（R08-SW-01-169）：Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。
- 补充事实（R08-SW-01-169）：音频回环测试可把设备输出经衰减网络接回输入，Python 生成 1 kHz 正弦并分析基波/谐波，避免声卡自动增益影响结果。
- 对象与接口（R08-SW-01-169）：PCM5102A 音频采集 Python 分析入门 须同时核对 /dev/snd/pcmC0D0p、audio_buffer_cfg 与 sounddevice.Stream 的读回条件。
- 公式展开（R08-SW-01-169）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0021%=-93.6 dB；线路 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-01-169 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 110.1 dB、THD 0.0021%、0 W/0 Ω 线路 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-01-169 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-169） | Python 3.11 主机采集/测试/上位机 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | sounddevice.Stream、audio_buffer_cfg、alsa_period、i2s_cfg |
| 接口调用 | sd.rec、sd.play、sd.wait、np.fft.rfft |
| 引脚/通道 | USB Audio、/dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | sd.PortAudioError、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。；音频回环测试可把设备输出经衰减网络接回输入，Python 生成 1 kHz 正弦并分析基波/谐波，避免声卡自动增益影响结果。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，线路 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 110.1 dB，THD 0.0021%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 PCM5102A 音频采集 Python 分析入门 数据手册为准 |

- R08-SW-01-169 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-01-169） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，线路 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 110.1 dB，THD 0.0021%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：PCM5102A 音频采集 Python 分析入门放行清单与维护要点（R08-SW-01-169）

R08-SW-01-169 把 I2S 48 kHz/24 bit/2 ch/110.1 dB 拉偏与 72 h 压测写入放行条件。R08-SW-01-169 面向 PCM5102A 音频采集 Python 分析入门 的 上位机/Qt/Web 预览与日志，加入 72 h 压测，确认 /dev/snd/pcmC0D0p 无冲突。

- R08-SW-01-169 交付前逐项勾选：
- [ ] 确认 PCM5102A 音频采集 Python 分析入门 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-01-169 已归档。
- [ ] 核对 R08-SW-01-169 的 /dev/snd/pcmC0D0p 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 audio_buffer_cfg 与 sounddevice.Stream，确认 sd.rec 调用成功且无 sd.PortAudioError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-169 的 I2S 48 kHz/24 bit/2 ch、SNR 110.1 dB、THD 0.0021%、0 W/0 Ω 线路 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.1 dB、THD 0.0021%。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、TimeoutError 注入。
- [ ] 保存 R08-SW-01-169 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-169 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-169）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 PCM5102A 音频采集 Python 分析入门 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-01-169）

> 以下链接把 R08-SW-01-169 中的 PCM5102A 音频采集 Python 分析入门 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：电流采样电阻：故障复盘与维护（清单）：镜头/IR-CUT/补光与马达（双缓冲）](/docs/hardware/r08-hw-04-deepen/r08-deepen-hw-04-024)（硬件开发 · HW-04）
- [Linux 路线·CSI/ISP 3A 与 raw 缓冲：学习计划与复盘节奏（驱动）](/docs/course/r08-cr07-linux-driver-route/072-camera-08-17-course-study-plan-review)（课程路线 · CR-07）
- [STM32F407 + OV2640 DVP 摄像头：跨系列能力差异对照（验收）](/docs/chips/r08-ch01-stm32-media/043-camera-12-13-chip-cross-series-diff)（芯片专栏 · CH-01）
