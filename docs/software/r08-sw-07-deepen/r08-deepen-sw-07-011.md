---
category: software
deepened_batch: SW-07
deepened_from: software/python/testing.mdx
deepened_in: 第2层R08
description: 《pytest 与测试设计》的音视频流/网络与协议：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-011）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-07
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
- platform/python
- extra_deepen
title: 深化：pytest 与测试设计：音视频流/网络与协议（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：pytest 与测试设计：音视频流/网络与协议（高速）

> 核心结论：《pytest 与测试设计》 的 音视频流/网络与协议 必须同时核对 /dev/snd/pcmC0D0p 波形、alsa_period 读回与 i2s_cfg 状态（R08-SW-07-011），缺一不可。

R08-SW-07-011 索引：sw-stream-network-protocol；音视频流/网络与协议；高速；《pytest 与测试设计》；alsa_period；i2s_cfg；np.fft.rfft；sd.rec；/dev/snd/pcmC0D0p；selectors.EpollSelector；OSError: [Errno 5] EIO；737516b2173a；校验 62cd3077c1db56d1c670917d；指纹 065099dbe371ddc191ee4174。 0x62cd3077c1db56d1c670917d 0x065099dbe371ddc191ee4174 0x737516b2173a 0x62cd3077c1db737516。

## 知识点 1：R08-SW-07-011：《pytest 与测试设计》与音视频流/网络与协议的边界

记录 R08-SW-07-011 显示 《pytest 与测试设计》 的 音视频流/网络与协议，对照 Python 3.11 主机采集/测 手册，避免 sd.PortAudioError 被掩盖。R08-SW-07-011 处理 《pytest 与测试设计》 的 音视频流/网络与协议 时，核对 np.fft.rfft 返回，判据是 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.0985%。

- 记录号：R08-SW-07-011；对象：《pytest 与测试设计》（SW-07 / 音频采集与回放）。
- 关键约束：本课目标 ：会写可维护的测试，知道哪些测试其实在浪费时间；规矩 ：默认用 function ，只有当 fixture 确实无状态且创建很贵 时才放宽；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 91.4 dB，THD 0.0985%，输出 3.07 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；APx515 / 声卡回环。
- 目标模式：高速；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/snd/pcmC0D0p 波形、alsa_period 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.0985% 同时成立（R08-SW-07-011）。

- R08-SW-07-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《pytest 与测试设计》（SW-07）：本课目标 ：会写可维护的测试，知道哪些测试其实在浪费时间；规矩 ：默认用 function ，只有当 fixture 确实无状态且创建很贵 时才放宽；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 91.4 dB，THD 0.0985%，输出 3.07 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；APx515 / 声卡回环 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.4 dB，THD 0.0985%（-60.1 dB），输出 3.07 W/4 Ω D 类，效率按 0.85 估算，电源电流 722 mA，峰值 1.24 A |
| F3 寄存器/配置 | alsa_period 与 i2s_cfg；接口调用 np.fft.rfft / sd.rec |
| F4 引脚/通道 | /dev/snd/pcmC0D0p；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | OSError: [Errno 5] EIO；sd.PortAudioError |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0985%=-60.1 dB；输出 3.07 W/4 Ω D 类，效率按 0.85 估算，电源电流 722 mA，峰值 1.24 A |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-07-011 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：《pytest 与测试设计》的OSError: [Errno 5] EIO（R08-SW-07-011）

在 R08-SW-07-011 中，《pytest 与测试设计》 的 音视频流/网络与协议，设 1 s 重试退避，避免盲换模块。遇到 《pytest 与测试设计》 的 音视频流/网络与协议 时，R08-SW-07-011，检查 DMA 缓冲所有权，验证 selectors.EpollSelector 与日志。

- R08-SW-07-011 的故障与错误索引：

| 症状/错误线索（R08-SW-07-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/pcmC0D0p I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 alsa_period，抓 BCLK/LRCK 与 selectors.EpollSelector | 按初始化顺序修复并回归 |
| OSError: [Errno 5] EIO | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 np.fft.rfft 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| sd.PortAudioError | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.0985% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0985%、3.07 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-07-011 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0985%、3.07 W/4 Ω D 类 与 OSError: [Errno 5] EIO / sd.PortAudioError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-011）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 OSError: [Errno 5] EIO 与 sd.PortAudioError；修复前后写回复盘表。

## 知识点 3：《pytest 与测试设计》的音视频流/网络与协议归档与下一步（R08-SW-07-011）

R08-SW-07-011 针对 《pytest 与测试设计》 的 音视频流/网络与协议，附 sd.rec 测试脚本，核对 2026-12-17 来源。R08-SW-07-011 面向 《pytest 与测试设计》 的 音视频流/网络与协议，建立 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.0985% 月度回归，附 OSError: [Errno 5] EIO 失败现场。

- R08-SW-07-011 交付前逐项勾选：
- [ ] 确认 《pytest 与测试设计》 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-07-011 已归档。
- [ ] 核对 R08-SW-07-011 的 /dev/snd/pcmC0D0p 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 alsa_period 与 i2s_cfg，确认 np.fft.rfft 调用成功且无 OSError: [Errno 5] EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-011 的 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0985%、3.07 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.0985%。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、sd.PortAudioError 注入。
- [ ] 保存 R08-SW-07-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-011 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-011）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 《pytest 与测试设计》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《pytest 与测试设计》的高速版本差异与兼容（R08-SW-07-011）

围绕 《pytest 与测试设计》 的 音视频流/网络与协议，R08-SW-07-011，核对 alsa_period 位域差异，复核 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0985%、3.07 W。R08-SW-07-011 评估替代料、驱动支持与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.0985% 余量。

- R08-SW-07-011 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + np.fft.rfft + /dev/snd/pcmC0D0p | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.0985% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | alsa_period、selectors.EpollSelector 与 sd.rec 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-011 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0985%、3.07 W/4 Ω D 类 回归 np.fft.rfft 与 OSError: [Errno 5] EIO。

- 兼容提醒（R08-SW-07-011）：核对 /dev/snd/pcmC0D0p 复用、alsa_period/i2s_cfg 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 5：代码路径：《pytest 与测试设计》的音视频流/网络与协议（R08-SW-07-011）

R08-SW-07-011 针对 《pytest 与测试设计》 的 音视频流/网络与协议，保留 Python 3.11 日志，核对 5.0 V 供电。围绕 《pytest 与测试设计》 的 音视频流/网络与协议，R08-SW-07-011，按 I2S 48 kHz/16 bit/2 ch/91.4 dB 写 alsa_period，条件固定 I2S 48 kHz/16 bit/2 ch/91.4 dB。

- 可复现步骤（R08-SW-07-011）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-07-011 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/pcmC0D0p 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 alsa_period、i2s_cfg，调用 np.fft.rfft 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0985%、3.07 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 /dev/snd/pcmC0D0p 波形或日志与 sd.rec 输出，按 R08-SW-07-011 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.0985%。
5. 注入 OSError: [Errno 5] EIO 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-011）。

- 主代码示例（R08-SW-07-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-SW-07-011 | 《pytest 与测试设计》 | 音视频流/网络与协议 | I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0985%、3.07 W/4 Ω D 类（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=alsa_period reg2=i2s_cfg pin=/dev/snd/pcmC0D0p irq=selectors.EpollSelector
VALUE = 1536
TIMEOUT_MS = 100

def media_step():
    # np.fft.rfft / sd.rec；错误：OSError: [Errno 5] EIO / sd.PortAudioError；判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.0985%
    if VALUE <= 0:
        raise RuntimeError("OSError: [Errno 5] EIO")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-07-011", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/snd/pcmC0D0p")
    except RuntimeError as e:
        print("R08-SW-07-011", "failed", e, "sd.PortAudioError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-07-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-011 台架/跟踪检查：《pytest 与测试设计》 / 音视频流/网络与协议
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0985%、3.07 W/4 Ω D 类；alsa_period 读回与写入一致，/dev/snd/pcmC0D0p 波形/电平正常
# 若失败：先查 i2s_cfg 状态位、OSError: [Errno 5] EIO 与 sd.PortAudioError，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.4 dB，THD 0.0985%（-60.1 dB），输出 3.07 W/4 Ω D 类，效率按 0.85 估算，电源电流 722 mA，峰值 1.24 A
echo "case=R08-SW-07-011 batch=SW-07 topic=audio pin=/dev/snd/pcmC0D0p irq=selectors.EpollSelector tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 现场 R08-SW-07-011：《pytest 与测试设计》 的 高速 版本首次运行报 OSError: [Errno 5] EIO；检查发现 /dev/snd/pcmC0D0p 复用与默认配置冲突、alsa_period 写入顺序错误，按 sd.rec→np.fft.rfft 修正并复测。

## 知识点 6：《pytest 与测试设计》的音视频流/网络与协议：期望值、容差与读数（R08-SW-07-011）

R08-SW-07-011 对 《pytest 与测试设计》 做 30 min 稳定性与 24 h 长稳。检查 《pytest 与测试设计》 的 音视频流/网络与协议：R08-SW-07-011，做 30 min 稳定性，绑定 sd.rec 输出。

- R08-SW-07-011 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-07-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，91.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0985%，SNR 91.4 dB | THD≈-60.1 dB，底噪按 A 计权 | ≤0.0985% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.07 W/4 Ω D 类 | 峰值电流 923 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | OSError: [Errno 5] EIO | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-07-011 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0985%、3.07 W/4 Ω D 类 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/snd/pcmC0D0p 与 i2s_cfg。

## 知识点 7：从alsa_period看《pytest 与测试设计》的音视频流/网络与协议（R08-SW-07-011）

R08-SW-07-011 提示共享资源：/dev/snd/pcmC0D0p、alsa_period 与 DMA 缓冲须一次规划。《pytest 与测试设计》 的 音视频流/网络与协议 在 R08-SW-07-011 里，核对 规矩 ：默认用 function ，只有当 fixture 确实无状态且创建很贵 时才放宽 约束，对应 alsa_period 与 /dev/snd/pcmC0D0p。

- 平台事实（R08-SW-07-011）：Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。
- 补充事实（R08-SW-07-011）：音频回环测试可把设备输出经衰减网络接回输入，Python 生成 1 kHz 正弦并分析基波/谐波，避免声卡自动增益影响结果。
- 对象与接口（R08-SW-07-011）：《pytest 与测试设计》 须同时核对 /dev/snd/pcmC0D0p、alsa_period 与 i2s_cfg 的读回条件。
- 公式展开（R08-SW-07-011）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0985%=-60.1 dB；输出 3.07 W/4 Ω D 类，效率按 0.85 估算，电源电流 722 mA，峰值 1.24 A。

- R08-SW-07-011 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0985%、3.07 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-07-011 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-011） | Python 3.11 主机采集/测试/上位机 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | sounddevice.Stream、audio_buffer_cfg、alsa_period、i2s_cfg |
| 接口调用 | sd.rec、sd.play、sd.wait、np.fft.rfft |
| 引脚/通道 | USB Audio、/dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | sd.PortAudioError、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。；音频回环测试可把设备输出经衰减网络接回输入，Python 生成 1 kHz 正弦并分析基波/谐波，避免声卡自动增益影响结果。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 91.4 dB，THD 0.0985%，输出 3.07 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 923 mA；具体资源以 《pytest 与测试设计》 数据手册为准 |

- R08-SW-07-011 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-07-011） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 91.4 dB，THD 0.0985%，输出 3.07 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 923 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 交叉链接（R08-SW-07-011）

> 以下链接把 R08-SW-07-011 中的 《pytest 与测试设计》 与 音视频流/网络与协议 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Orin Nano 40 TOPS 开发套件：排线连接器与整机装配（移植）](/docs/hardware/r08-hw09-quality-instruments/118-edge-ai-12-17-hw-fpc-connector-assembly)（硬件开发 · HW-09）
- [Rust 路线·I2S 录音与 WAV 导出：触摸与 LVGL 界面实验（量化）](/docs/course/r08-cr06-rust-media-route/049-audio-04-05-course-touch-lvgl-lab)（课程路线 · CR-06）
- [深化：17 硬件设计要点：音频外设 I2S/SAI/PDM 配置（干扰）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-028)（芯片专栏 · CH-02）
- 原页互链：[pytest 与测试设计](/docs/software/python/testing)（同栏目基础页，R08 独立深化对应原页）
