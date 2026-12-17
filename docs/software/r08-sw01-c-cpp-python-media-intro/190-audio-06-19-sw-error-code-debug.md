---
category: software
description: PCM5102A 音频采集 Python 分析入门的错误码/日志与故障定位：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-250）。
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
title: PCM5102A 音频采集 Python 分析入门：错误码/日志与故障定位（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# PCM5102A 音频采集 Python 分析入门：错误码/日志与故障定位（清单）

> 阅读提示：R08-SW-01-250 属于 软件编程 · SW-01「C/C++/Python 显示/音频/摄像头编程入门：SPI 屏/LVGL、I2S/ALSA、V4L2/OpenCV、Python 图像/音频」，聚焦 音频采集与回放，资料口径 2026-12-17。

R08-SW-01-250 索引：sw-error-code-debug；错误码/日志与故障定位；清单；PCM5102A 音频采集 Python 分析入门；i2s_cfg；sounddevice.Stream；sd.wait；sd.rec；/dev/snd/pcmC0D0p；selectors.EpollSelector；OSError: [Errno 5] EIO；b77b8630f7ab；校验 5169455d11bce75f9fdb8f25；指纹 263e0f17b26c83024e18b78e。 0x5169455d11bce75f9fdb8f25 0x263e0f17b26c83024e18b78e 0xb77b8630f7ab 0x5169455d11bcb77b86。

## 知识点 1：R08-SW-01-250：PCM5102A 音频采集 Python 分析入门与错误码/日志与故障定位的边界

对 PCM5102A 音频采集 Python 分析入门 的 错误码/日志与故障定位，R08-SW-01-250，先核对 /dev/snd/pcmC0D0p 与 i2s_cfg，绑定 sd.wait 返回。R08-SW-01-250 提醒：PCM5102A 音频采集 Python 分析入门 的 错误码/日志与故障定位 区分手册值、公式值与台架基线。

- 记录号：R08-SW-01-250；对象：PCM5102A 音频采集 Python 分析入门（SW-01 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 110.4 dB，THD 0.0021%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出；sounddevice + NumPy FFT。
- 目标模式：清单；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/snd/pcmC0D0p 波形、i2s_cfg 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.4 dB、THD 0.0021% 同时成立（R08-SW-01-250）。

- R08-SW-01-250 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PCM5102A 音频采集 Python 分析入门（SW-01）：I2S 48 kHz/24 bit/2 声道，SNR 110.4 dB，THD 0.0021%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出；sounddevice + NumPy FFT |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 110.4 dB，THD 0.0021%（-93.6 dB），线路 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | i2s_cfg 与 sounddevice.Stream；接口调用 sd.wait / sd.rec |
| F4 引脚/通道 | /dev/snd/pcmC0D0p；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | OSError: [Errno 5] EIO；sd.PortAudioError |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0021%=-93.6 dB；线路 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-01-250 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从i2s_cfg到sd.wait：PCM5102A 音频采集 Python 分析入门配置（R08-SW-01-250）

在 R08-SW-01-250 中，PCM5102A 音频采集 Python 分析入门 的 错误码/日志与故障定位，保存 /dev/snd/pcmC0D0p 波形，超时 100 ms。R08-SW-01-250 先确认 3.3 V 与共地，再接 /dev/snd/pcmC0D0p 并写 sounddevice.Stream。

- 可复现步骤（R08-SW-01-250）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-01-250 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/pcmC0D0p 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 i2s_cfg、sounddevice.Stream，调用 sd.wait 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 110.4 dB、THD 0.0021%、0 W/0 Ω 线路 类 条件触发数据流/采集/推理测试，保存 /dev/snd/pcmC0D0p 波形或日志与 sd.rec 输出，按 R08-SW-01-250 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.4 dB、THD 0.0021%。
5. 注入 OSError: [Errno 5] EIO 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-250）。

- 主代码示例（R08-SW-01-250，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-01-250 | PCM5102A 音频采集 Python 分析入门 | 错误码/日志与故障定位 | I2S 48 kHz/24 bit/2 ch、SNR 110.4 dB、THD 0.0021%、0 W/0 Ω 线路 类（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=i2s_cfg reg2=sounddevice.Stream pin=/dev/snd/pcmC0D0p irq=selectors.EpollSelector
VALUE = 2304
TIMEOUT_MS = 100

def media_step():
    # sd.wait / sd.rec；错误：OSError: [Errno 5] EIO / sd.PortAudioError；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.4 dB、THD 0.0021%
    if VALUE <= 0:
        raise RuntimeError("OSError: [Errno 5] EIO")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-01-250", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/snd/pcmC0D0p")
    except RuntimeError as e:
        print("R08-SW-01-250", "failed", e, "sd.PortAudioError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-01-250，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-250 台架/跟踪检查：PCM5102A 音频采集 Python 分析入门 / 错误码/日志与故障定位
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 110.4 dB、THD 0.0021%、0 W/0 Ω 线路 类；i2s_cfg 读回与写入一致，/dev/snd/pcmC0D0p 波形/电平正常
# 若失败：先查 sounddevice.Stream 状态位、OSError: [Errno 5] EIO 与 sd.PortAudioError，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 110.4 dB，THD 0.0021%（-93.6 dB），线路 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-01-250 batch=SW-01 topic=audio pin=/dev/snd/pcmC0D0p irq=selectors.EpollSelector tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 调试 R08-SW-01-250：PCM5102A 音频采集 Python 分析入门 在 清单 模式出现 sd.PortAudioError；核对供电、时钟与 /dev/snd/pcmC0D0p 电平，读回 i2s_cfg/sounddevice.Stream 发现 sd.wait 配置与预期不符，改为 I2S 48 kHz/24 bit/2 ch、SNR 110.4 dB、THD 0.0021%、0 W/0 Ω 线路 类 后通过。

## 知识点 3：交付前检查：PCM5102A 音频采集 Python 分析入门的错误码/日志与故障定位（R08-SW-01-250）

检查 PCM5102A 音频采集 Python 分析入门 的 错误码/日志与故障定位：R08-SW-01-250，确认 100 次冷启动，移交 Python 3.11 配置。R08-SW-01-250 针对 PCM5102A 音频采集 Python 分析入门 的 错误码/日志与故障定位，归档 CSV 与寄存器转储，复测 I2S 48 kHz/24 bit/2 ch/110.4 dB。

- R08-SW-01-250 交付前逐项勾选：
- [ ] 确认 PCM5102A 音频采集 Python 分析入门 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-01-250 已归档。
- [ ] 核对 R08-SW-01-250 的 /dev/snd/pcmC0D0p 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 i2s_cfg 与 sounddevice.Stream，确认 sd.wait 调用成功且无 OSError: [Errno 5] EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-250 的 I2S 48 kHz/24 bit/2 ch、SNR 110.4 dB、THD 0.0021%、0 W/0 Ω 线路 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.4 dB、THD 0.0021%。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、sd.PortAudioError 注入。
- [ ] 保存 R08-SW-01-250 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-250 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-250）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 PCM5102A 音频采集 Python 分析入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：异常定位：PCM5102A 音频采集 Python 分析入门的OSError: [Errno 5] EIO（R08-SW-01-250）

R08-SW-01-250 针对 PCM5102A 音频采集 Python 分析入门 的 错误码/日志与故障定位，对比空载与满载 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.4 dB、THD 0.0021%，检查 DMA 缓冲。围绕 PCM5102A 音频采集 Python 分析入门 的 错误码/日志与故障定位，R08-SW-01-250，核对 sd.wait 返回码，恢复约 1 s。

- R08-SW-01-250 的故障与错误索引：

| 症状/错误线索（R08-SW-01-250） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/pcmC0D0p I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 i2s_cfg，抓 BCLK/LRCK 与 selectors.EpollSelector | 按初始化顺序修复并回归 |
| OSError: [Errno 5] EIO | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 sd.wait 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| sd.PortAudioError | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.4 dB、THD 0.0021% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 110.4 dB、THD 0.0021%、0 W/0 Ω 线路 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-01-250 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 110.4 dB、THD 0.0021%、0 W/0 Ω 线路 类 与 OSError: [Errno 5] EIO / sd.PortAudioError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-250）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 OSError: [Errno 5] EIO 与 sd.PortAudioError；修复前后写回复盘表。

## 知识点 5：PCM5102A 音频采集 Python 分析入门跨平台对照与选型（R08-SW-01-250）

检查 PCM5102A 音频采集 Python 分析入门 的 错误码/日志与故障定位：R08-SW-01-250，记录 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0021%、0 W 对照，对照 sd.rec 能力。按 R08-SW-01-250 的复核，PCM5102A 音频采集 Python 分析入门 的 错误码/日志与故障定位，按 I2S 48 kHz/24 bit/2 声道，SNR 110.4 dB，THD 0.0021%，线路（无功率级），MCLK 12.288 MHz 判断选型，隔离 /dev/snd/pcmC0D0p 差异。

- R08-SW-01-250 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-250） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + sd.wait + /dev/snd/pcmC0D0p | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.4 dB、THD 0.0021% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | i2s_cfg、selectors.EpollSelector 与 sd.rec 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-250 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 110.4 dB、THD 0.0021%、0 W/0 Ω 线路 类 回归 sd.wait 与 OSError: [Errno 5] EIO。

- 兼容提醒（R08-SW-01-250）：核对 /dev/snd/pcmC0D0p 复用、i2s_cfg/sounddevice.Stream 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 6：逻辑分析仪/示波器下的PCM5102A 音频采集 Python 分析入门（R08-SW-01-250）

R08-SW-01-250 针对 PCM5102A 音频采集 Python 分析入门 的 错误码/日志与故障定位，对 3.3 V 做 ±5% 拉偏，口径标 calculated。R08-SW-01-250 连续采样 100 次，统计 P95 与 30 mA 峰值。

- R08-SW-01-250 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-01-250） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，110.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0021%，SNR 110.4 dB | THD≈-93.6 dB，底噪按 A 计权 | ≤0.0021% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 线路 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | OSError: [Errno 5] EIO | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-01-250 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 110.4 dB、THD 0.0021%、0 W/0 Ω 线路 类 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/snd/pcmC0D0p 与 sounddevice.Stream。

## 知识点 7：从i2s_cfg看PCM5102A 音频采集 Python 分析入门的错误码/日志与故障定位（R08-SW-01-250）

在 R08-SW-01-250 中，PCM5102A 音频采集 Python 分析入门 的 错误码/日志与故障定位，核对 2 Vrms 线路输出 约束，关注 sd.PortAudioError 边界。围绕 PCM5102A 音频采集 Python 分析入门 的 错误码/日志与故障定位，R08-SW-01-250，复核 I2S 48 kHz/24 bit/2 ch/110.4 dB 预算，在 selectors.EpollSelector 留事件。

- 平台事实（R08-SW-01-250）：音频回环测试可把设备输出经衰减网络接回输入，Python 生成 1 kHz 正弦并分析基波/谐波，避免声卡自动增益影响结果。
- 补充事实（R08-SW-01-250）：音频回环测试可把设备输出经衰减网络接回输入，Python 生成 1 kHz 正弦并分析基波/谐波，避免声卡自动增益影响结果。
- 对象与接口（R08-SW-01-250）：PCM5102A 音频采集 Python 分析入门 须同时核对 /dev/snd/pcmC0D0p、i2s_cfg 与 sounddevice.Stream 的读回条件。
- 公式展开（R08-SW-01-250）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0021%=-93.6 dB；线路 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-01-250 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 110.4 dB、THD 0.0021%、0 W/0 Ω 线路 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-01-250 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-250） | Python 3.11 主机采集/测试/上位机 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | sounddevice.Stream、audio_buffer_cfg、alsa_period、i2s_cfg |
| 接口调用 | sd.rec、sd.play、sd.wait、np.fft.rfft |
| 引脚/通道 | USB Audio、/dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | sd.PortAudioError、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。；音频回环测试可把设备输出经衰减网络接回输入，Python 生成 1 kHz 正弦并分析基波/谐波，避免声卡自动增益影响结果。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，线路 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 110.4 dB，THD 0.0021%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 PCM5102A 音频采集 Python 分析入门 数据手册为准 |

- R08-SW-01-250 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-01-250） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，线路 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 110.4 dB，THD 0.0021%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 交叉链接（R08-SW-01-250）

> 以下链接把 R08-SW-01-250 中的 PCM5102A 音频采集 Python 分析入门 与 错误码/日志与故障定位 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：I2S 音频接口：核心原理与工作机制（复盘）](/docs/hardware/hw-06-deepen/024-shenhua-obj09-asp02)（硬件开发 · HW-06）
- [嵌入式全栈路线·点屏与 SPI 时序：常见卡点与突破路径（对照）](/docs/course/r08-cr04-embedded-fullstack-route/040-display-01-14-course-stuck-points)（课程路线 · CR-04）
- [深化：STM32F7 系列：DMA与数据搬运](/docs/chips/ch-01-deepen/044-shenhua-obj06-asp09)（芯片专栏 · CH-01）
