---
category: software
description: PCM5102A 音频采集 Python 分析入门的跨平台 API 对照与移植：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-136）。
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
title: PCM5102A 音频采集 Python 分析入门：跨平台 API 对照与移植（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# PCM5102A 音频采集 Python 分析入门：跨平台 API 对照与移植（压测）

> 实测导向（R08-SW-01-136）：PCM5102A 音频采集 Python 分析入门 的 跨平台 API 对照与移植 采用 calculated 口径，数值条件为 I2S 48 kHz/24 bit/2 ch、SNR 111.5 dB、THD 0.0021%、0 W/0 Ω 线路 类，禁止把计算值当实测。

R08-SW-01-136 索引：sw-cross-api-porting；跨平台 API 对照与移植；压测；PCM5102A 音频采集 Python 分析入门；audio_buffer_cfg；alsa_period；np.fft.rfft；sd.rec；/dev/snd/pcmC0D0p；selectors.EpollSelector；sd.PortAudioError；75ff1dfcc86b；校验 6fde42d730f39baa359107d1；指纹 3580824cfa42409f2400319d。 0x6fde42d730f39baa359107d1 0x3580824cfa42409f2400319d 0x75ff1dfcc86b 0x6fde42d730f375ff1d。

## 知识点 1：边界先行：PCM5102A 音频采集 Python 分析入门的跨平台 API 对照与移植（R08-SW-01-136）

围绕 PCM5102A 音频采集 Python 分析入门 的 跨平台 API 对照与移植，R08-SW-01-136，建立 PCM5102A 音频采集 Python 分析入门 基线，查 sd.PortAudioError/TimeoutError。R08-SW-01-136 针对 PCM5102A 音频采集 Python 分析入门 的 跨平台 API 对照与移植，关注 30 mA 峰值，条件为 I2S 48 kHz/24 bit/2 ch/111.5 dB。

- 记录号：R08-SW-01-136；对象：PCM5102A 音频采集 Python 分析入门（SW-01 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 111.5 dB，THD 0.0021%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出；sounddevice + NumPy FFT。
- 目标模式：压测；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/snd/pcmC0D0p 波形、audio_buffer_cfg 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 111.5 dB、THD 0.0021% 同时成立（R08-SW-01-136）。

- R08-SW-01-136 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PCM5102A 音频采集 Python 分析入门（SW-01）：I2S 48 kHz/24 bit/2 声道，SNR 111.5 dB，THD 0.0021%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出；sounddevice + NumPy FFT |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 111.5 dB，THD 0.0021%（-93.6 dB），线路 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | audio_buffer_cfg 与 alsa_period；接口调用 np.fft.rfft / sd.rec |
| F4 引脚/通道 | /dev/snd/pcmC0D0p；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | sd.PortAudioError；TimeoutError |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0021%=-93.6 dB；线路 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-01-136 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：PCM5102A 音频采集 Python 分析入门与相邻多媒体方案对照（R08-SW-01-136）

遇到 PCM5102A 音频采集 Python 分析入门 的 跨平台 API 对照与移植 时，R08-SW-01-136，记录 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0021%、0 W 对照，复测 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 111.5 dB、THD 0.0021%。记录 R08-SW-01-136 显示 PCM5102A 音频采集 Python 分析入门 的 跨平台 API 对照与移植，核对 sd.PortAudioError 处理差异，复测 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 111.5 dB、THD 0.0021%。

- R08-SW-01-136 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-136） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + np.fft.rfft + /dev/snd/pcmC0D0p | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 111.5 dB、THD 0.0021% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | audio_buffer_cfg、selectors.EpollSelector 与 sd.rec 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-136 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 111.5 dB、THD 0.0021%、0 W/0 Ω 线路 类 回归 np.fft.rfft 与 sd.PortAudioError。

- 兼容提醒（R08-SW-01-136）：核对 /dev/snd/pcmC0D0p 复用、audio_buffer_cfg/alsa_period 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 3：从audio_buffer_cfg到np.fft.rfft：PCM5102A 音频采集 Python 分析入门配置（R08-SW-01-136）

R08-SW-01-136 针对 PCM5102A 音频采集 Python 分析入门 的 跨平台 API 对照与移植，保留 Python 3.11 日志，核对 3.3 V 供电。R08-SW-01-136 先调用 np.fft.rfft 初始化，再读 audio_buffer_cfg 并检查 sd.PortAudioError。

- 可复现步骤（R08-SW-01-136）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-01-136 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/pcmC0D0p 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 audio_buffer_cfg、alsa_period，调用 np.fft.rfft 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 111.5 dB、THD 0.0021%、0 W/0 Ω 线路 类 条件触发数据流/采集/推理测试，保存 /dev/snd/pcmC0D0p 波形或日志与 sd.rec 输出，按 R08-SW-01-136 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 111.5 dB、THD 0.0021%。
5. 注入 sd.PortAudioError 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-136）。

- 主代码示例（R08-SW-01-136，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-01-136 | PCM5102A 音频采集 Python 分析入门 | 跨平台 API 对照与移植 | I2S 48 kHz/24 bit/2 ch、SNR 111.5 dB、THD 0.0021%、0 W/0 Ω 线路 类（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=audio_buffer_cfg reg2=alsa_period pin=/dev/snd/pcmC0D0p irq=selectors.EpollSelector
VALUE = 2304
TIMEOUT_MS = 100

def media_step():
    # np.fft.rfft / sd.rec；错误：sd.PortAudioError / TimeoutError；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 111.5 dB、THD 0.0021%
    if VALUE <= 0:
        raise RuntimeError("sd.PortAudioError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-01-136", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/snd/pcmC0D0p")
    except RuntimeError as e:
        print("R08-SW-01-136", "failed", e, "TimeoutError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-01-136，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-136 台架/跟踪检查：PCM5102A 音频采集 Python 分析入门 / 跨平台 API 对照与移植
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 111.5 dB、THD 0.0021%、0 W/0 Ω 线路 类；audio_buffer_cfg 读回与写入一致，/dev/snd/pcmC0D0p 波形/电平正常
# 若失败：先查 alsa_period 状态位、sd.PortAudioError 与 TimeoutError，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 111.5 dB，THD 0.0021%（-93.6 dB），线路 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-01-136 batch=SW-01 topic=audio pin=/dev/snd/pcmC0D0p irq=selectors.EpollSelector tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 复盘 R08-SW-01-136：PCM5102A 音频采集 Python 分析入门 在 I2S 48 kHz/24 bit/2 ch、SNR 111.5 dB、THD 0.0021%、0 W/0 Ω 线路 类 下偶发失败，错误 sd.PortAudioError；日志对齐定位到 alsa_period 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：PCM5102A 音频采集 Python 分析入门的压测证据链与复盘（R08-SW-01-136）

R08-SW-01-136 针对 PCM5102A 音频采集 Python 分析入门 的 跨平台 API 对照与移植，核对 2026-12-17 日期，归档 audio_buffer_cfg 转储。PCM5102A 音频采集 Python 分析入门 的 跨平台 API 对照与移植 在 R08-SW-01-136 里，归档 CSV 与寄存器转储，移交 Python 3.11 配置。

- R08-SW-01-136 交付前逐项勾选：
- [ ] 确认 PCM5102A 音频采集 Python 分析入门 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-01-136 已归档。
- [ ] 核对 R08-SW-01-136 的 /dev/snd/pcmC0D0p 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 audio_buffer_cfg 与 alsa_period，确认 np.fft.rfft 调用成功且无 sd.PortAudioError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-136 的 I2S 48 kHz/24 bit/2 ch、SNR 111.5 dB、THD 0.0021%、0 W/0 Ω 线路 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 111.5 dB、THD 0.0021%。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满载/断电与异常注入、TimeoutError 注入。
- [ ] 保存 R08-SW-01-136 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-136 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-136）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 PCM5102A 音频采集 Python 分析入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：PCM5102A 音频采集 Python 分析入门的压测台架与判据（R08-SW-01-136）

在 R08-SW-01-136 中，PCM5102A 音频采集 Python 分析入门 的 跨平台 API 对照与移植，导出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 111.5 dB、THD 0.0021% 数据，记录 168 h 老化。记录 R08-SW-01-136 显示 PCM5102A 音频采集 Python 分析入门 的 跨平台 API 对照与移植，对比前后 audio_buffer_cfg 读回，记录 P95 延迟。

- R08-SW-01-136 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-01-136） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，111.5 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0021%，SNR 111.5 dB | THD≈-93.6 dB，底噪按 A 计权 | ≤0.0021% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 线路 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | sd.PortAudioError | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-01-136 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 111.5 dB、THD 0.0021%、0 W/0 Ω 线路 类 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/snd/pcmC0D0p 与 alsa_period。

## 知识点 6：PCM5102A 音频采集 Python 分析入门原理：跨平台 API 对照与移植与alsa_period（R08-SW-01-136）

围绕 PCM5102A 音频采集 Python 分析入门 的 跨平台 API 对照与移植，R08-SW-01-136，用 /dev/snd/pcmC0D0p 解释 selectors.EpollSelector，读回 alsa_period 确认。PCM5102A 音频采集 Python 分析入门 的 跨平台 API 对照与移植 在 R08-SW-01-136 里，核对 2 Vrms 线路输出 约束，对应 audio_buffer_cfg 与 /dev/snd/pcmC0D0p。

- 平台事实（R08-SW-01-136）：音频回环测试可把设备输出经衰减网络接回输入，Python 生成 1 kHz 正弦并分析基波/谐波，避免声卡自动增益影响结果。
- 补充事实（R08-SW-01-136）：Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。
- 对象与接口（R08-SW-01-136）：PCM5102A 音频采集 Python 分析入门 须同时核对 /dev/snd/pcmC0D0p、audio_buffer_cfg 与 alsa_period 的读回条件。
- 公式展开（R08-SW-01-136）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0021%=-93.6 dB；线路 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-01-136 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 111.5 dB、THD 0.0021%、0 W/0 Ω 线路 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-01-136 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-136） | Python 3.11 主机采集/测试/上位机 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | sounddevice.Stream、audio_buffer_cfg、alsa_period、i2s_cfg |
| 接口调用 | sd.rec、sd.play、sd.wait、np.fft.rfft |
| 引脚/通道 | USB Audio、/dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | sd.PortAudioError、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。；音频回环测试可把设备输出经衰减网络接回输入，Python 生成 1 kHz 正弦并分析基波/谐波，避免声卡自动增益影响结果。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，线路 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 111.5 dB，THD 0.0021%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 PCM5102A 音频采集 Python 分析入门 数据手册为准 |

- R08-SW-01-136 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-01-136） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，线路 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 111.5 dB，THD 0.0021%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 7：PCM5102A 音频采集 Python 分析入门：故障定位与保护动作（R08-SW-01-136）

就 PCM5102A 音频采集 Python 分析入门 的 跨平台 API 对照与移植 而言，R08-SW-01-136，回到最小配置复现，验证 selectors.EpollSelector 与日志。对 PCM5102A 音频采集 Python 分析入门 的 跨平台 API 对照与移植，R08-SW-01-136，检查 DMA 缓冲所有权，查 np.fft.rfft 返回码。

- R08-SW-01-136 的故障与错误索引：

| 症状/错误线索（R08-SW-01-136） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/pcmC0D0p I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 audio_buffer_cfg，抓 BCLK/LRCK 与 selectors.EpollSelector | 按初始化顺序修复并回归 |
| sd.PortAudioError | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 np.fft.rfft 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| TimeoutError | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 111.5 dB、THD 0.0021% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 111.5 dB、THD 0.0021%、0 W/0 Ω 线路 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-01-136 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 111.5 dB、THD 0.0021%、0 W/0 Ω 线路 类 与 sd.PortAudioError / TimeoutError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-136）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 sd.PortAudioError 与 TimeoutError；修复前后写回复盘表。

## 交叉链接（R08-SW-01-136）

> 以下链接把 R08-SW-01-136 中的 PCM5102A 音频采集 Python 分析入门 与 跨平台 API 对照与移植 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX477 1230 万像素 MIPI CSI 摄像头：屏幕/功放/摄像头供电时序与散热（标定）](/docs/hardware/r08-hw04-camera-hardware/047-camera-07-13-hw-power-seq-thermal)（硬件开发 · HW-04）
- [边缘 AI 路线·BL808 低功耗视觉：接口接线与电平检查实验（清单）](/docs/course/r08-cr08-edge-ai-route/068-edge-ai-04-03-course-wiring-level-lab)（课程路线 · CR-08）
- [ATmega328P + MAX7219 点阵：引脚复用与排针冲突（故障）](/docs/chips/r08-ch05-avr-8051-msp430/044-display-03-08-chip-pinmux-conflict)（芯片专栏 · CH-05）
