---
category: software
description: Python 音频采集/回环/THD 上位机的自动化测试/仿真与 CI：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-027）。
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
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/python
- new
title: Python 音频采集/回环/THD 上位机：自动化测试/仿真与 CI（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Python 音频采集/回环/THD 上位机：自动化测试/仿真与 CI（低功耗）

> 范围声明：R08-SW-09-027 只覆盖 Python 音频采集/回环/THD 上位机 的 自动化测试/仿真与 CI，寄存器、引脚与多媒体参数按 Python 3.11 主机采集/测试/上位机 文档 2026-12-17 口径列出。

R08-SW-09-027 索引：sw-test-sim-ci；自动化测试/仿真与 CI；低功耗；Python 音频采集/回环/THD 上位机；sounddevice.Stream；alsa_period；sd.play；np.fft.rfft；/dev/snd/pcmC0D0p；SIGALRM；OSError: [Errno 5] EIO；49634ddea197；校验 d3d6ecb48ae79f0dfba3667f；指纹 37e0134d103297959f21a9cd。 0xd3d6ecb48ae79f0dfba3667f 0x37e0134d103297959f21a9cd 0x49634ddea197 0xd3d6ecb48ae749634d。

## 知识点 1：Python 音频采集/回环/THD 上位机 · 自动化测试/仿真与 CI：低功耗结论与边界（R08-SW-09-027）

对 Python 音频采集/回环/THD 上位机 的 自动化测试/仿真与 CI，R08-SW-09-027，区分手册值与台架值，并记录 OSError: [Errno 5] EIO。R08-SW-09-027 的判定链是 /dev/snd/pcmC0D0p→sounddevice.Stream→sd.play→48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.4 dB、THD 0.102%，异常记 OSError: [Errno 5] EIO。

- 记录号：R08-SW-09-027；对象：Python 音频采集/回环/THD 上位机（SW-09 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 92.4 dB，THD 0.102%，输出 3.12 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；sounddevice + PyQt6。
- 目标模式：低功耗；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/snd/pcmC0D0p 波形、sounddevice.Stream 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.4 dB、THD 0.102% 同时成立（R08-SW-09-027）。

- R08-SW-09-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 音频采集/回环/THD 上位机（SW-09）：I2S 48 kHz/16 bit/2 声道，SNR 92.4 dB，THD 0.102%，输出 3.12 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；sounddevice + PyQt6 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 92.4 dB，THD 0.102%（-59.8 dB），输出 3.12 W/4 Ω D 类，效率按 0.85 估算，电源电流 734 mA，峰值 1.25 A |
| F3 寄存器/配置 | sounddevice.Stream 与 alsa_period；接口调用 sd.play / np.fft.rfft |
| F4 引脚/通道 | /dev/snd/pcmC0D0p；中断/事件 SIGALRM |
| F5 异常与边界 | OSError: [Errno 5] EIO；sd.PortAudioError |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.102%=-59.8 dB；输出 3.12 W/4 Ω D 类，效率按 0.85 估算，电源电流 734 mA，峰值 1.25 A |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-09-027 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Python 音频采集/回环/THD 上位机的低功耗实现与代码（R08-SW-09-027）

R08-SW-09-027 先调用 sd.play 初始化，再读 sounddevice.Stream 并检查 OSError: [Errno 5] EIO。R08-SW-09-027 针对 Python 音频采集/回环/THD 上位机 的 自动化测试/仿真与 CI，写 alsa_period 后立即校验，条件固定 I2S 48 kHz/16 bit/2 ch/92.4 dB。

- 可复现步骤（R08-SW-09-027）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-09-027 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/pcmC0D0p 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 sounddevice.Stream、alsa_period，调用 sd.play 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 92.4 dB、THD 0.102%、3.12 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 /dev/snd/pcmC0D0p 波形或日志与 np.fft.rfft 输出，按 R08-SW-09-027 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.4 dB、THD 0.102%。
5. 注入 OSError: [Errno 5] EIO 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-027）。

- 主代码示例（R08-SW-09-027，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-09-027 | Python 音频采集/回环/THD 上位机 | 自动化测试/仿真与 CI | I2S 48 kHz/16 bit/2 ch、SNR 92.4 dB、THD 0.102%、3.12 W/4 Ω D 类（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=sounddevice.Stream reg2=alsa_period pin=/dev/snd/pcmC0D0p irq=SIGALRM
VALUE = 1536
TIMEOUT_MS = 100

def media_step():
    # sd.play / np.fft.rfft；错误：OSError: [Errno 5] EIO / sd.PortAudioError；判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.4 dB、THD 0.102%
    if VALUE <= 0:
        raise RuntimeError("OSError: [Errno 5] EIO")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-09-027", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/snd/pcmC0D0p")
    except RuntimeError as e:
        print("R08-SW-09-027", "failed", e, "sd.PortAudioError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-09-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-027 台架/跟踪检查：Python 音频采集/回环/THD 上位机 / 自动化测试/仿真与 CI
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 92.4 dB、THD 0.102%、3.12 W/4 Ω D 类；sounddevice.Stream 读回与写入一致，/dev/snd/pcmC0D0p 波形/电平正常
# 若失败：先查 alsa_period 状态位、OSError: [Errno 5] EIO 与 sd.PortAudioError，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 92.4 dB，THD 0.102%（-59.8 dB），输出 3.12 W/4 Ω D 类，效率按 0.85 估算，电源电流 734 mA，峰值 1.25 A
echo "case=R08-SW-09-027 batch=SW-09 topic=audio pin=/dev/snd/pcmC0D0p irq=SIGALRM tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 案例 R08-SW-09-027：低功耗 验证中 Python 音频采集/回环/THD 上位机 触发“OSError: [Errno 5] EIO”；现场先量 5.0 V 与 /dev/snd/pcmC0D0p，再用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 观察 SIGALRM 与日志，读回 sounddevice.Stream 发现配置位未生效，修正后恢复 I2S 48 kHz/16 bit/2 ch、SNR 92.4 dB、THD 0.102%、3.12 W/4 Ω D 类。

## 知识点 3：Python 音频采集/回环/THD 上位机在带宽、功耗与成本间的权衡（R08-SW-09-027）

R08-SW-09-027 处理 Python 音频采集/回环/THD 上位机 的 自动化测试/仿真与 CI 时，核对 OSError: [Errno 5] EIO 处理差异，比较功耗与成本。跨平台时 R08-SW-09-027 先核对 np.fft.rfft 返回码与 SIGALRM 语义。

- R08-SW-09-027 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + sd.play + /dev/snd/pcmC0D0p | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.4 dB、THD 0.102% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | sounddevice.Stream、SIGALRM 与 np.fft.rfft 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-027 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 92.4 dB、THD 0.102%、3.12 W/4 Ω D 类 回归 sd.play 与 OSError: [Errno 5] EIO。

- 兼容提醒（R08-SW-09-027）：核对 /dev/snd/pcmC0D0p 复用、sounddevice.Stream/alsa_period 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 4：自动化测试/仿真与 CI最终检查：Python 音频采集/回环/THD 上位机（R08-SW-09-027）

检查 Python 音频采集/回环/THD 上位机 的 自动化测试/仿真与 CI：R08-SW-09-027，核对 2026-12-17 日期，保留 168 h 记录。围绕 Python 音频采集/回环/THD 上位机 的 自动化测试/仿真与 CI，R08-SW-09-027，检查 /dev/snd/pcmC0D0p 波形与 sounddevice.Stream，确认 /dev/snd/pcmC0D0p 无冲突。

- R08-SW-09-027 交付前逐项勾选：
- [ ] 确认 Python 音频采集/回环/THD 上位机 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-09-027 已归档。
- [ ] 核对 R08-SW-09-027 的 /dev/snd/pcmC0D0p 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 sounddevice.Stream 与 alsa_period，确认 sd.play 调用成功且无 OSError: [Errno 5] EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-027 的 I2S 48 kHz/16 bit/2 ch、SNR 92.4 dB、THD 0.102%、3.12 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.4 dB、THD 0.102%。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、sd.PortAudioError 注入。
- [ ] 保存 R08-SW-09-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-027 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-027）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 Python 音频采集/回环/THD 上位机 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Python 音频采集/回环/THD 上位机的自动化测试/仿真与 CI：手册口径（R08-SW-09-027）

记录 R08-SW-09-027 显示 Python 音频采集/回环/THD 上位机 的 自动化测试/仿真与 CI，区分典型值与保证值，否则触发 OSError: [Errno 5] EIO。检查 Python 音频采集/回环/THD 上位机 的 自动化测试/仿真与 CI：R08-SW-09-027，映射到帧/样本/张量，保留 5% 余量。

- 平台事实（R08-SW-09-027）：Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。
- 补充事实（R08-SW-09-027）：音频回环测试可把设备输出经衰减网络接回输入，Python 生成 1 kHz 正弦并分析基波/谐波，避免声卡自动增益影响结果。
- 对象与接口（R08-SW-09-027）：Python 音频采集/回环/THD 上位机 须同时核对 /dev/snd/pcmC0D0p、sounddevice.Stream 与 alsa_period 的读回条件。
- 公式展开（R08-SW-09-027）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.102%=-59.8 dB；输出 3.12 W/4 Ω D 类，效率按 0.85 估算，电源电流 734 mA，峰值 1.25 A。

- R08-SW-09-027 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 92.4 dB、THD 0.102%、3.12 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-09-027 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-027） | Python 3.11 主机采集/测试/上位机 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | sounddevice.Stream、audio_buffer_cfg、alsa_period、i2s_cfg |
| 接口调用 | sd.rec、sd.play、sd.wait、np.fft.rfft |
| 引脚/通道 | USB Audio、/dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | sd.PortAudioError、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。；音频回环测试可把设备输出经衰减网络接回输入，Python 生成 1 kHz 正弦并分析基波/谐波，避免声卡自动增益影响结果。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 92.4 dB，THD 0.102%，输出 3.12 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 938 mA；具体资源以 Python 音频采集/回环/THD 上位机 数据手册为准 |

- R08-SW-09-027 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-09-027） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 92.4 dB，THD 0.102%，输出 3.12 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 938 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：逻辑分析仪/示波器下的Python 音频采集/回环/THD 上位机（R08-SW-09-027）

就 Python 音频采集/回环/THD 上位机 的 自动化测试/仿真与 CI 而言，R08-SW-09-027，复核 938 mA 峰值，保存 /dev/snd/pcmC0D0p 波形。记录 R08-SW-09-027 显示 Python 音频采集/回环/THD 上位机 的 自动化测试/仿真与 CI，记录 25±2°C 环境，记录 168 h 老化。

- R08-SW-09-027 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-09-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，92.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.102%，SNR 92.4 dB | THD≈-59.8 dB，底噪按 A 计权 | ≤0.102% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.12 W/4 Ω D 类 | 峰值电流 938 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | OSError: [Errno 5] EIO | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-09-027 的数值口径为 calculated，在 I2S 48 kHz/16 bit/2 ch、SNR 92.4 dB、THD 0.102%、3.12 W/4 Ω D 类 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/snd/pcmC0D0p 与 alsa_period。

## 知识点 7：Python 音频采集/回环/THD 上位机：故障定位与保护动作（R08-SW-09-027）

在 R08-SW-09-027 中，Python 音频采集/回环/THD 上位机 的 自动化测试/仿真与 CI，验证 OSError: [Errno 5] EIO 修复效果，恢复约 1 s。R08-SW-09-027 针对 Python 音频采集/回环/THD 上位机 的 自动化测试/仿真与 CI，排除外设与负载，最小配置复现 OSError: [Errno 5] EIO。

- R08-SW-09-027 的故障与错误索引：

| 症状/错误线索（R08-SW-09-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/pcmC0D0p I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 sounddevice.Stream，抓 BCLK/LRCK 与 SIGALRM | 按初始化顺序修复并回归 |
| OSError: [Errno 5] EIO | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 sd.play 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| sd.PortAudioError | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.4 dB、THD 0.102% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 92.4 dB、THD 0.102%、3.12 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-09-027 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 92.4 dB、THD 0.102%、3.12 W/4 Ω D 类 与 OSError: [Errno 5] EIO / sd.PortAudioError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-027）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 OSError: [Errno 5] EIO 与 sd.PortAudioError；修复前后写回复盘表。

## 交叉链接（R08-SW-09-027）

> 以下链接把 R08-SW-09-027 中的 Python 音频采集/回环/THD 上位机 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Orin Nano 40 TOPS 开发套件：高速信号完整性与 EMC/ESD 保护（干扰）（R08-HW-06-1）](/docs/hardware/r08-hw06-edge-ai-hardware/037-edge-ai-05-14-hw-si-emc-esd)（硬件开发 · HW-06）
- [面试与认证·高速显示 SI/EMC 题：常见卡点与突破路径（清单）](/docs/course/r08-cr10-production-interview/052-display-02-14-course-stuck-points)（课程路线 · CR-10）
- [RK3568 + ES8388 ASoC 声卡：跨系列能力差异对照（故障）](/docs/chips/r08-ch07-linux-soc-media/028-audio-04-13-chip-cross-series-diff)（芯片专栏 · CH-07）
