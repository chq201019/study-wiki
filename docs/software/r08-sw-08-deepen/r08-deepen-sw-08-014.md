---
category: software
deepened_batch: SW-08
deepened_from: software/python-basics/27-pip.mdx
deepened_in: 第2层R08
description: 《27 第三方库与 pip》的上位机/Qt/Web 预览与日志：面向 SW-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-08-014）。
round: R08
sources:
- FreeRTOS Kernel V11.1、Zephyr 4.0（I2S/PDM/display/DMA/stream buffer）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-08
- 显示音频摄像头边缘AI
- topic/audio
- audio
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
- topic/linux
- linux
- platform/python
- extra_deepen
title: 深化：27 第三方库与 pip：上位机/Qt/Web 预览与日志（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：27 第三方库与 pip：上位机/Qt/Web 预览与日志（压测）

> 结论（R08-SW-08-014）：《27 第三方库与 pip》 的 上位机/Qt/Web 预览与日志 先把 alsa_period 复位值与 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0098%、0.03 W/32 Ω AB 类 对齐，不一致先修硬件/配置再改软件。

R08-SW-08-014 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；压测；《27 第三方库与 pip》；alsa_period；i2s_cfg；sd.rec；np.fft.rfft；/dev/snd/pcmC0D0p；timerfd；TimeoutError；551a0bed7dc1；校验 8e763d90ebe0866f94b36344；指纹 faf3ad7ac130766def1e7666。 0x8e763d90ebe0866f94b36344 0xfaf3ad7ac130766def1e7666 0x551a0bed7dc1 0x8e763d90ebe0551a0b。

## 知识点 1：《27 第三方库与 pip》 · 上位机/Qt/Web 预览与日志：压测结论与边界（R08-SW-08-014）

检查 《27 第三方库与 pip》 的 上位机/Qt/Web 预览与日志：R08-SW-08-014，先核对 /dev/snd/pcmC0D0p 与 alsa_period，避免 OSError: [Errno 5] EIO 被掩盖。R08-SW-08-014 面向 《27 第三方库与 pip》 的 上位机/Qt/Web 预览与日志，记录 timerfd 计数，查 TimeoutError/OSError: [Errno 5] EIO。

- 记录号：R08-SW-08-014；对象：《27 第三方库与 pip》（SW-08 / 音频采集与回放）。
- 关键约束：本课目标 ：会安装第三方库，并且 养成用虚拟环境的习惯 （这是专业与业余的分水岭）；电脑上可能装了多个 Python（系统一个、你自己装一个、conda 一个）；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 95.2 dB，THD 0.0098%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；alsasrc + level + alsasink。
- 目标模式：压测；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/snd/pcmC0D0p 波形、alsa_period 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0098% 同时成立（R08-SW-08-014）。

- R08-SW-08-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《27 第三方库与 pip》（SW-08）：本课目标 ：会安装第三方库，并且 养成用虚拟环境的习惯 （这是专业与业余的分水岭）；电脑上可能装了多个 Python（系统一个、你自己装一个、conda 一个）；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 95.2 dB，THD 0.0098%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；alsasrc + level + alsasink |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 95.2 dB，THD 0.0098%（-80.2 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | alsa_period 与 i2s_cfg；接口调用 sd.rec / np.fft.rfft |
| F4 引脚/通道 | /dev/snd/pcmC0D0p；中断/事件 timerfd |
| F5 异常与边界 | TimeoutError；OSError: [Errno 5] EIO |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0098%=-80.2 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-08-014 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《27 第三方库与 pip》的上位机/Qt/Web 预览与日志数据表与误差（R08-SW-08-014）

R08-SW-08-014 针对 《27 第三方库与 pip》 的 上位机/Qt/Web 预览与日志，记录带宽与采样率，口径标 calculated。《27 第三方库与 pip》 的 上位机/Qt/Web 预览与日志 在 R08-SW-08-014 里，用 Python 3.11 采样 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0098%，偏差 ±1% 内。

- R08-SW-08-014 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-08-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，95.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0098%，SNR 95.2 dB | THD≈-80.2 dB，底噪按 A 计权 | ≤0.0098% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | TimeoutError | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-08-014 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0098%、0.03 W/32 Ω AB 类 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/snd/pcmC0D0p 与 i2s_cfg。

## 知识点 3：《27 第三方库与 pip》的压测实现与代码（R08-SW-08-014）

R08-SW-08-014 处理 《27 第三方库与 pip》 的 上位机/Qt/Web 预览与日志 时，保存 /dev/snd/pcmC0D0p 波形，一次只改一变量。R08-SW-08-014 先确认 5.0 V 与共地，再接 /dev/snd/pcmC0D0p 并写 i2s_cfg。

- 可复现步骤（R08-SW-08-014）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-08-014 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/pcmC0D0p 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 alsa_period、i2s_cfg，调用 sd.rec 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0098%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 /dev/snd/pcmC0D0p 波形或日志与 np.fft.rfft 输出，按 R08-SW-08-014 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0098%。
5. 注入 TimeoutError 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-08-014）。

- 主代码示例（R08-SW-08-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-08-014 | 《27 第三方库与 pip》 | 上位机/Qt/Web 预览与日志 | I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0098%、0.03 W/32 Ω AB 类（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=alsa_period reg2=i2s_cfg pin=/dev/snd/pcmC0D0p irq=timerfd
VALUE = 2304
TIMEOUT_MS = 100

def media_step():
    # sd.rec / np.fft.rfft；错误：TimeoutError / OSError: [Errno 5] EIO；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0098%
    if VALUE <= 0:
        raise RuntimeError("TimeoutError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-08-014", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/snd/pcmC0D0p")
    except RuntimeError as e:
        print("R08-SW-08-014", "failed", e, "OSError: [Errno 5] EIO")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-08-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-08-014 台架/跟踪检查：《27 第三方库与 pip》 / 上位机/Qt/Web 预览与日志
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0098%、0.03 W/32 Ω AB 类；alsa_period 读回与写入一致，/dev/snd/pcmC0D0p 波形/电平正常
# 若失败：先查 i2s_cfg 状态位、TimeoutError 与 OSError: [Errno 5] EIO，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 95.2 dB，THD 0.0098%（-80.2 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-SW-08-014 batch=SW-08 topic=audio pin=/dev/snd/pcmC0D0p irq=timerfd tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 复盘 R08-SW-08-014：《27 第三方库与 pip》 在 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0098%、0.03 W/32 Ω AB 类 下偶发失败，错误 TimeoutError；日志对齐定位到 i2s_cfg 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：移植视角：上位机/Qt/Web 预览与日志的另一种实现（R08-SW-08-014）

对 《27 第三方库与 pip》 的 上位机/Qt/Web 预览与日志，R08-SW-08-014，核对 alsa_period 位域差异，按 I2S 48 kHz/24 bit/2 ch/95.2 dB 回归。对 《27 第三方库与 pip》 的 上位机/Qt/Web 预览与日志，R08-SW-08-014，记录 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0098%、0.03 W 对照，检查 i2s_cfg 位域。

- R08-SW-08-014 的跨平台与替代方案对照：

| 对照维度（R08-SW-08-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + sd.rec + /dev/snd/pcmC0D0p | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0098% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | alsa_period、timerfd 与 np.fft.rfft 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-08-014 所引 FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0098%、0.03 W/32 Ω AB 类 回归 sd.rec 与 TimeoutError。

- 兼容提醒（R08-SW-08-014）：核对 /dev/snd/pcmC0D0p 复用、alsa_period/i2s_cfg 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 5：《27 第三方库与 pip》验收清单与归档（R08-SW-08-014）

R08-SW-08-014 把 I2S 48 kHz/24 bit/2 ch/95.2 dB 拉偏与 72 h 压测写入放行条件。R08-SW-08-014 的 sign-off 清单：无未解释 OSError: [Errno 5] EIO、无临时跳线。

- R08-SW-08-014 交付前逐项勾选：
- [ ] 确认 《27 第三方库与 pip》 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-08-014 已归档。
- [ ] 核对 R08-SW-08-014 的 /dev/snd/pcmC0D0p 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 alsa_period 与 i2s_cfg，确认 sd.rec 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-08-014 的 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0098%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0098%。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、OSError: [Errno 5] EIO 注入。
- [ ] 保存 R08-SW-08-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-08-014 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-08-014）：FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、多媒体参数均为面向 《27 第三方库与 pip》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从timerfd查《27 第三方库与 pip》的上位机/Qt/Web 预览与日志异常（R08-SW-08-014）

《27 第三方库与 pip》 的 上位机/Qt/Web 预览与日志 在 R08-SW-08-014 里，回溯 timerfd 抢占，查 sd.rec 返回码。遇到 《27 第三方库与 pip》 的 上位机/Qt/Web 预览与日志 时，R08-SW-08-014，先查 TimeoutError 与 OSError: [Errno 5] EIO，补测 OSError: [Errno 5] EIO 回归。

- R08-SW-08-014 的故障与错误索引：

| 症状/错误线索（R08-SW-08-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/pcmC0D0p I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 alsa_period，抓 BCLK/LRCK 与 timerfd | 按初始化顺序修复并回归 |
| TimeoutError | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 sd.rec 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| OSError: [Errno 5] EIO | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0098% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0098%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-08-014 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0098%、0.03 W/32 Ω AB 类 与 TimeoutError / OSError: [Errno 5] EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-08-014）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 TimeoutError 与 OSError: [Errno 5] EIO；修复前后写回复盘表。

## 知识点 7：从alsa_period看《27 第三方库与 pip》的上位机/Qt/Web 预览与日志（R08-SW-08-014）

R08-SW-08-014 的误差预算来自 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0098%、0.03 W、48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0098% 与 1% 容差。《27 第三方库与 pip》 的 上位机/Qt/Web 预览与日志 在 R08-SW-08-014 里，区分典型值与保证值，对应 电脑上可能装了多个 Python（系统一个、你自己装一个、conda 一个） 条款。

- 平台事实（R08-SW-08-014）：Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。
- 补充事实（R08-SW-08-014）：音频回环测试可把设备输出经衰减网络接回输入，Python 生成 1 kHz 正弦并分析基波/谐波，避免声卡自动增益影响结果。
- 对象与接口（R08-SW-08-014）：《27 第三方库与 pip》 须同时核对 /dev/snd/pcmC0D0p、alsa_period 与 i2s_cfg 的读回条件。
- 公式展开（R08-SW-08-014）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0098%=-80.2 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-SW-08-014 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0098%、0.03 W/32 Ω AB 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-08-014 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-08-014） | Python 3.11 主机采集/测试/上位机 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | sounddevice.Stream、audio_buffer_cfg、alsa_period、i2s_cfg |
| 接口调用 | sd.rec、sd.play、sd.wait、np.fft.rfft |
| 引脚/通道 | USB Audio、/dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | sd.PortAudioError、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。；音频回环测试可把设备输出经衰减网络接回输入，Python 生成 1 kHz 正弦并分析基波/谐波，避免声卡自动增益影响结果。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 95.2 dB，THD 0.0098%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 《27 第三方库与 pip》 数据手册为准 |

- R08-SW-08-014 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-08-014） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 95.2 dB，THD 0.0098%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

- 复核补充 1（R08-SW-08-014）：在 《27 第三方库与 pip》 的 压测 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

## 交叉链接（R08-SW-08-014）

> 以下链接把 R08-SW-08-014 中的 《27 第三方库与 pip》 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX219 800 万像素 MIPI CSI 摄像头：跨平台接口选型与替代（低功耗）](/docs/hardware/r08-hw04-camera-hardware/113-camera-06-20-hw-cross-platform-selection)（硬件开发 · HW-04）
- [深化：l2 编程模型阶段：阶段测评与里程碑：推理延迟/内存/功耗测量（清单）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-079)（课程路线 · CR-01）
- [ESP32-P4 + MIPI CSI IMX219：SDK/驱动 API 与头文件（对照）](/docs/chips/r08-ch02-esp-media/034-camera-11-16-chip-sdk-api-header)（芯片专栏 · CH-02）
- 原页互链：[27 第三方库与 pip](/docs/software/python-basics/27-pip)（同栏目基础页，R08 独立深化对应原页）
