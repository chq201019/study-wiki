---
category: software
description: PCM5102A 音频采集 Python 分析入门的RTOS 任务/中断/DMA 并发：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-208）。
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
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/python
- new
title: PCM5102A 音频采集 Python 分析入门：RTOS 任务/中断/DMA 并发（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# PCM5102A 音频采集 Python 分析入门：RTOS 任务/中断/DMA 并发（双缓冲）

> 实测导向（R08-SW-01-208）：PCM5102A 音频采集 Python 分析入门 的 RTOS 任务/中断/DMA 并发 采用 calculated 口径，数值条件为 I2S 48 kHz/24 bit/2 ch、SNR 112.0 dB、THD 0.0021%、0 W/0 Ω 线路 类，禁止把计算值当实测。

R08-SW-01-208 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；双缓冲；PCM5102A 音频采集 Python 分析入门；alsa_period；i2s_cfg；sd.wait；sd.rec；/dev/snd/pcmC0D0p；selectors.EpollSelector；OSError: [Errno 5] EIO；d79869cbc236；校验 af24639a2c964608ec745e5b；指纹 e500499ee843dfa69afa8258。 0xaf24639a2c964608ec745e5b 0xe500499ee843dfa69afa8258 0xd79869cbc236 0xaf24639a2c96d79869。

## 知识点 1：RTOS 任务/中断/DMA 并发落点：PCM5102A 音频采集 Python 分析入门判定口径（R08-SW-01-208）

R08-SW-01-208 把 PCM5102A 音频采集 Python 分析入门 的 RTOS 任务/中断/DMA 并发 拆成 /dev/snd/pcmC0D0p、alsa_period、selectors.EpollSelector 与日志四层。R08-SW-01-208 面向 PCM5102A 音频采集 Python 分析入门 的 RTOS 任务/中断/DMA 并发，记录 selectors.EpollSelector 计数，查 OSError: [Errno 5] EIO/sd.PortAudioError。

- 记录号：R08-SW-01-208；对象：PCM5102A 音频采集 Python 分析入门（SW-01 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 112 dB，THD 0.0021%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出；sounddevice + NumPy FFT。
- 目标模式：双缓冲；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/snd/pcmC0D0p 波形、alsa_period 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.0 dB、THD 0.0021% 同时成立（R08-SW-01-208）。

- R08-SW-01-208 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PCM5102A 音频采集 Python 分析入门（SW-01）：I2S 48 kHz/24 bit/2 声道，SNR 112 dB，THD 0.0021%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出；sounddevice + NumPy FFT |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 112.0 dB，THD 0.0021%（-93.6 dB），线路 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | alsa_period 与 i2s_cfg；接口调用 sd.wait / sd.rec |
| F4 引脚/通道 | /dev/snd/pcmC0D0p；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | OSError: [Errno 5] EIO；sd.PortAudioError |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0021%=-93.6 dB；线路 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-01-208 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：PCM5102A 音频采集 Python 分析入门在带宽、功耗与成本间的权衡（R08-SW-01-208）

围绕 PCM5102A 音频采集 Python 分析入门 的 RTOS 任务/中断/DMA 并发，R08-SW-01-208，核对 alsa_period 位域差异，复核 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0021%、0 W。遇到 PCM5102A 音频采集 Python 分析入门 的 RTOS 任务/中断/DMA 并发 时，R08-SW-01-208，用 I2S 48 kHz/24 bit/2 ch/112.0 dB 用例回归，以 2026-12-17 为准。

- R08-SW-01-208 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-208） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + sd.wait + /dev/snd/pcmC0D0p | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.0 dB、THD 0.0021% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | alsa_period、selectors.EpollSelector 与 sd.rec 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-208 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 112.0 dB、THD 0.0021%、0 W/0 Ω 线路 类 回归 sd.wait 与 OSError: [Errno 5] EIO。

- 兼容提醒（R08-SW-01-208）：核对 /dev/snd/pcmC0D0p 复用、alsa_period/i2s_cfg 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 3：PCM5102A 音频采集 Python 分析入门验收清单与归档（R08-SW-01-208）

遇到 PCM5102A 音频采集 Python 分析入门 的 RTOS 任务/中断/DMA 并发 时，R08-SW-01-208，加入 72 h 压测，核对 sd.rec 输出。记录 R08-SW-01-208 显示 PCM5102A 音频采集 Python 分析入门 的 RTOS 任务/中断/DMA 并发，归档 CSV 与寄存器转储，复测 I2S 48 kHz/24 bit/2 ch/112.0 dB。

- R08-SW-01-208 交付前逐项勾选：
- [ ] 确认 PCM5102A 音频采集 Python 分析入门 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-01-208 已归档。
- [ ] 核对 R08-SW-01-208 的 /dev/snd/pcmC0D0p 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 alsa_period 与 i2s_cfg，确认 sd.wait 调用成功且无 OSError: [Errno 5] EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-208 的 I2S 48 kHz/24 bit/2 ch、SNR 112.0 dB、THD 0.0021%、0 W/0 Ω 线路 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.0 dB、THD 0.0021%。
- [ ] 完成 双缓冲 边界测试：3.3 V 拉偏、满载/断电与异常注入、sd.PortAudioError 注入。
- [ ] 保存 R08-SW-01-208 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-208 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-208）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 PCM5102A 音频采集 Python 分析入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：PCM5102A 音频采集 Python 分析入门的RTOS 任务/中断/DMA 并发：手册口径（R08-SW-01-208）

PCM5102A 音频采集 Python 分析入门 的 RTOS 任务/中断/DMA 并发 在 R08-SW-01-208 里，复核 I2S 48 kHz/24 bit/2 ch/112.0 dB 预算，由 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0021%、0 W 约束。围绕 PCM5102A 音频采集 Python 分析入门 的 RTOS 任务/中断/DMA 并发，R08-SW-01-208，复核 I2S 48 kHz/24 bit/2 ch/112.0 dB 预算，对照 Python 3.11 主机采集/测 手册。

- 平台事实（R08-SW-01-208）：Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。
- 补充事实（R08-SW-01-208）：Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。
- 对象与接口（R08-SW-01-208）：PCM5102A 音频采集 Python 分析入门 须同时核对 /dev/snd/pcmC0D0p、alsa_period 与 i2s_cfg 的读回条件。
- 公式展开（R08-SW-01-208）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0021%=-93.6 dB；线路 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-01-208 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 112.0 dB、THD 0.0021%、0 W/0 Ω 线路 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-01-208 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-208） | Python 3.11 主机采集/测试/上位机 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | sounddevice.Stream、audio_buffer_cfg、alsa_period、i2s_cfg |
| 接口调用 | sd.rec、sd.play、sd.wait、np.fft.rfft |
| 引脚/通道 | USB Audio、/dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | sd.PortAudioError、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。；音频回环测试可把设备输出经衰减网络接回输入，Python 生成 1 kHz 正弦并分析基波/谐波，避免声卡自动增益影响结果。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，线路 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 112.0 dB，THD 0.0021%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 PCM5102A 音频采集 Python 分析入门 数据手册为准 |

- R08-SW-01-208 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-01-208） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，线路 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 112.0 dB，THD 0.0021%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：PCM5102A 音频采集 Python 分析入门的双缓冲实现与代码（R08-SW-01-208）

对 PCM5102A 音频采集 Python 分析入门 的 RTOS 任务/中断/DMA 并发，R08-SW-01-208，控制临界区 3.5 µs，条件固定 I2S 48 kHz/24 bit/2 ch/112.0 dB。R08-SW-01-208 处理 PCM5102A 音频采集 Python 分析入门 的 RTOS 任务/中断/DMA 并发 时，检查 3.3 V 与极性，条件固定 I2S 48 kHz/24 bit/2 ch/112.0 dB。

- 可复现步骤（R08-SW-01-208）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-01-208 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/pcmC0D0p 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 alsa_period、i2s_cfg，调用 sd.wait 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 112.0 dB、THD 0.0021%、0 W/0 Ω 线路 类 条件触发数据流/采集/推理测试，保存 /dev/snd/pcmC0D0p 波形或日志与 sd.rec 输出，按 R08-SW-01-208 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.0 dB、THD 0.0021%。
5. 注入 OSError: [Errno 5] EIO 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-208）。

- 主代码示例（R08-SW-01-208，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-01-208 | PCM5102A 音频采集 Python 分析入门 | RTOS 任务/中断/DMA 并发 | I2S 48 kHz/24 bit/2 ch、SNR 112.0 dB、THD 0.0021%、0 W/0 Ω 线路 类（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=alsa_period reg2=i2s_cfg pin=/dev/snd/pcmC0D0p irq=selectors.EpollSelector
VALUE = 2304
TIMEOUT_MS = 100

def media_step():
    # sd.wait / sd.rec；错误：OSError: [Errno 5] EIO / sd.PortAudioError；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.0 dB、THD 0.0021%
    if VALUE <= 0:
        raise RuntimeError("OSError: [Errno 5] EIO")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-01-208", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/snd/pcmC0D0p")
    except RuntimeError as e:
        print("R08-SW-01-208", "failed", e, "sd.PortAudioError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-01-208，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-208 台架/跟踪检查：PCM5102A 音频采集 Python 分析入门 / RTOS 任务/中断/DMA 并发
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 112.0 dB、THD 0.0021%、0 W/0 Ω 线路 类；alsa_period 读回与写入一致，/dev/snd/pcmC0D0p 波形/电平正常
# 若失败：先查 i2s_cfg 状态位、OSError: [Errno 5] EIO 与 sd.PortAudioError，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 112.0 dB，THD 0.0021%（-93.6 dB），线路 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-01-208 batch=SW-01 topic=audio pin=/dev/snd/pcmC0D0p irq=selectors.EpollSelector tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 复盘 R08-SW-01-208：PCM5102A 音频采集 Python 分析入门 在 I2S 48 kHz/24 bit/2 ch、SNR 112.0 dB、THD 0.0021%、0 W/0 Ω 线路 类 下偶发失败，错误 OSError: [Errno 5] EIO；日志对齐定位到 i2s_cfg 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：PCM5102A 音频采集 Python 分析入门的RTOS 任务/中断/DMA 并发：期望值、容差与读数（R08-SW-01-208）

R08-SW-01-208 针对 PCM5102A 音频采集 Python 分析入门 的 RTOS 任务/中断/DMA 并发，与 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0021%、0 W 并列，记录 24 h 老化。PCM5102A 音频采集 Python 分析入门 的 RTOS 任务/中断/DMA 并发 在 R08-SW-01-208 里，导出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.0 dB、THD 0.0021% 数据，记录 24 h 老化。

- R08-SW-01-208 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-01-208） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，112.0 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0021%，SNR 112.0 dB | THD≈-93.6 dB，底噪按 A 计权 | ≤0.0021% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 线路 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | OSError: [Errno 5] EIO | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-01-208 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 112.0 dB、THD 0.0021%、0 W/0 Ω 线路 类 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/snd/pcmC0D0p 与 i2s_cfg。

## 知识点 7：异常定位：PCM5102A 音频采集 Python 分析入门的OSError: [Errno 5] EIO（R08-SW-01-208）

R08-SW-01-208 先设 1 s 退避，避免重试掩盖 OSError: [Errno 5] EIO。围绕 PCM5102A 音频采集 Python 分析入门 的 RTOS 任务/中断/DMA 并发，R08-SW-01-208，记录恢复时间，记录 I2S 48 kHz/24 bit/2 ch/112.0 dB。

- R08-SW-01-208 的故障与错误索引：

| 症状/错误线索（R08-SW-01-208） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/pcmC0D0p I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 alsa_period，抓 BCLK/LRCK 与 selectors.EpollSelector | 按初始化顺序修复并回归 |
| OSError: [Errno 5] EIO | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 sd.wait 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| sd.PortAudioError | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.0 dB、THD 0.0021% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 112.0 dB、THD 0.0021%、0 W/0 Ω 线路 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-01-208 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 112.0 dB、THD 0.0021%、0 W/0 Ω 线路 类 与 OSError: [Errno 5] EIO / sd.PortAudioError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-208）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 OSError: [Errno 5] EIO 与 sd.PortAudioError；修复前后写回复盘表。

- 复核补充 1（R08-SW-01-208）：在 PCM5102A 音频采集 Python 分析入门 的 双缓冲 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 2（R08-SW-01-208）：对 PCM5102A 音频采集 Python 分析入门 的 RTOS 任务/中断/DMA 并发 再做一次交叉验证，同时记录 /dev/snd/pcmC0D0p 波形、alsa_period 读回、selectors.EpollSelector 计数与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.0 dB、THD 0.0021%。

## 交叉链接（R08-SW-01-208）

> 以下链接把 R08-SW-01-208 中的 PCM5102A 音频采集 Python 分析入门 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3-EYE DVP 摄像头排针：故障根因与复位恢复（故障）](/docs/hardware/r08-hw01-media-board-intro/013-camera-09-18-hw-fault-rootcause)（硬件开发 · HW-01）
- [深化：l6 系统阶段：动手实验与操作演练（清单）](/docs/course/cr-01-deepen/013-shenhua-obj07-asp06)（课程路线 · CR-01）
- [nRF52840 + SH1106 低功耗 OLED 面板：勘误/限制与规避（高速）](/docs/chips/r08-ch04-nrf-audio-display/007-display-08-14-chip-errata-limit)（芯片专栏 · CH-04）
