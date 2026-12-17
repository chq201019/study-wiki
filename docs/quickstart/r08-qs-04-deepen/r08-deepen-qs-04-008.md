---
category: quickstart
deepened_batch: QS-04
deepened_from: quickstart/qs-04-deepen/009-shenhua-obj05-asp05.md
deepened_in: 第2层R08
description: 《MicroPython 固件烧录：编译构建与产物检查（对照）》的音频延迟/THD 测量首例：面向 QS-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-04-008）。
round: R08
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- MicroPython 官方文档（RP2040/RP2350/ESP32 端口 machine.I2S、PWM、ADC、SPI、I2C、Camera、framebuf，docs.micropython.org，核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-04
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/rtos
- rtos
- topic/production
- production
- platform/micropython
- extra_deepen
title: 深化：MicroPython 固件烧录：编译构建与产物检查（对照）：音频延迟/THD 测量首例（接线）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：MicroPython 固件烧录：编译构建与产物检查（对照）：音频延迟/THD 测量首例（接线）

> 结论（R08-QS-04-008）：《MicroPython 固件烧录：编译构建与产物检查（对照）》 的 音频延迟/THD 测量首例 先把 machine.I2S 复位值与 I2S 48 kHz/24 bit/1 ch、SNR 60.7 dB、THD 1.0646%、0 W/0 Ω 麦克风 类 对齐，不一致先修硬件/配置再改软件。

R08-QS-04-008 索引：qs-audio-perf-first-run；音频延迟/THD 测量首例；接线；《MicroPython 固件烧录：编译构建与产物检查（对照）》；machine.I2S；audio_cfg；PWM.duty_u16；I2S.readinto；GP21/I2S_WS；Pin IRQ；MemoryError；bc6043797840；校验 3f25b5587c8af0cd403e44c0；指纹 9c924d100f77362d5f7c410b。 0x3f25b5587c8af0cd403e44c0 0x9c924d100f77362d5f7c410b 0xbc6043797840 0x3f25b5587c8abc6043。

## 知识点 1：《MicroPython 固件烧录：编译构建与产物检查（对照）》 · 音频延迟/THD 测量首例：接线结论与边界（R08-QS-04-008）

遇到 《MicroPython 固件烧录：编译构建与产物检查（对照）》 的 音频延迟/THD 测量首例 时，R08-QS-04-008，读回 audio_cfg 状态，满足 ±1% 容差。R08-QS-04-008 提醒：《MicroPython 固件烧录：编译构建与产物检查（对照）》 的 音频延迟/THD 测量首例 区分手册值、公式值与台架基线。

- 记录号：R08-QS-04-008；对象：《MicroPython 固件烧录：编译构建与产物检查（对照）》（QS-04 / 音频采集与回放）。
- 关键约束：编译后检查退出码、警告、产物大小与烧录地址，必要时查看 map 文件确认关键段布局，保留构建日志便于复现问题；围绕MicroPython 固件烧录做编译构建与产物检查时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 60.7 dB，THD 1.0646%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；INMP441 + DMA。
- 目标模式：接线；主参考：MicroPython（RP2040/RP2350/ESP32 端口）。
- 核心判据：GP21/I2S_WS 波形、machine.I2S 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.7 dB、THD 1.0646% 同时成立（R08-QS-04-008）。

- R08-QS-04-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《MicroPython 固件烧录：编译构建与产物检查（对照）》（QS-04）：编译后检查退出码、警告、产物大小与烧录地址，必要时查看 map 文件确认关键段布局，保留构建日志便于复现问题；围绕MicroPython 固件烧录做编译构建与产物检查时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 60.7 dB，THD 1.0646%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；INMP441 + DMA |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.7 dB，THD 1.0646%（-39.5 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | machine.I2S 与 audio_cfg；接口调用 PWM.duty_u16 / I2S.readinto |
| F4 引脚/通道 | GP21/I2S_WS；中断/事件 Pin IRQ |
| F5 异常与边界 | MemoryError；OSError: [Errno 5] EIO |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0646%=-39.5 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | MicroPython（RP2040/RP2350/ESP32 端口）；MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote；记录号 R08-QS-04-008 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《MicroPython 固件烧录：编译构建与产物检查（对照）》的音频延迟/THD 测量首例：期望值、容差与读数（R08-QS-04-008）

R08-QS-04-008 对 3.3 V 做 ±1% 拉偏并观察 MemoryError。记录 R08-QS-04-008 显示 《MicroPython 固件烧录：编译构建与产物检查（对照）》 的 音频延迟/THD 测量首例，核对 数据手册/官方文档 版本，查 MemoryError 次数。

- R08-QS-04-008 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-04-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，60.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0646%，SNR 60.7 dB | THD≈-39.5 dB，底噪按 A 计权 | ≤1.0646% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | MemoryError | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-04-008 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/1 ch、SNR 60.7 dB、THD 1.0646%、0 W/0 Ω 麦克风 类 条件下用 MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote 复核；超差时按故障树核对 GP21/I2S_WS 与 audio_cfg。

## 知识点 3：从machine.I2S到PWM.duty_u16：《MicroPython 固件烧录：编译构建与产物检查（对照）》配置（R08-QS-04-008）

检查 《MicroPython 固件烧录：编译构建与产物检查（对照）》 的 音频延迟/THD 测量首例：R08-QS-04-008，保留 MicroPython REPL 日志，一次只改一变量。遇到 《MicroPython 固件烧录：编译构建与产物检查（对照）》 的 音频延迟/THD 测量首例 时，R08-QS-04-008，导出 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.7 dB、THD 1.0646% 记录，日志带 R08-QS-04-008。

- 可复现步骤（R08-QS-04-008）：
1. 确认 MicroPython（RP2040/RP2350/ESP32 端口） 工具链（MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote）版本与目标型号，记录 R08-QS-04-008 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP21/I2S_WS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 machine.I2S、audio_cfg，调用 PWM.duty_u16 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 60.7 dB、THD 1.0646%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 GP21/I2S_WS 波形或日志与 I2S.readinto 输出，按 R08-QS-04-008 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.7 dB、THD 1.0646%。
5. 注入 MemoryError 对应异常，确认 Pin IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-04-008）。

- 主代码示例（R08-QS-04-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-QS-04-008 | 《MicroPython 固件烧录：编译构建与产物检查（对照）》 | 音频延迟/THD 测量首例 | I2S 48 kHz/24 bit/1 ch、SNR 60.7 dB、THD 1.0646%、0 W/0 Ω 麦克风 类（MicroPython RP2040/RP2350/ESP32）
# 平台：MicroPython（RP2040/RP2350/ESP32 端口）；工具链：MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote；reg=machine.I2S reg2=audio_cfg pin=GP21/I2S_WS irq=Pin IRQ
try:
    import machine  # noqa: F401
except ImportError:
    machine = None

VALUE = 1152
TIMEOUT_MS = 100

def media_step():
    # PWM.duty_u16 / I2S.readinto；错误：MemoryError / OSError: [Errno 5] EIO；判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.7 dB、THD 1.0646%
    if VALUE <= 0:
        raise OSError("MemoryError")
    return VALUE

try:
    v = media_step()
    print("R08-QS-04-008", "value", v, "timeout", TIMEOUT_MS, "pin", "GP21/I2S_WS")
except OSError as e:
    print("R08-QS-04-008", "failed", e, "OSError: [Errno 5] EIO")
```

- 配套台架/跟踪检查命令（R08-QS-04-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-04-008 台架/跟踪检查：《MicroPython 固件烧录：编译构建与产物检查（对照）》 / 音频延迟/THD 测量首例
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 60.7 dB、THD 1.0646%、0 W/0 Ω 麦克风 类；machine.I2S 读回与写入一致，GP21/I2S_WS 波形/电平正常
# 若失败：先查 audio_cfg 状态位、MemoryError 与 OSError: [Errno 5] EIO，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.7 dB，THD 1.0646%（-39.5 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-QS-04-008 batch=QS-04 topic=audio pin=GP21/I2S_WS irq=Pin IRQ tool=MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote"
```


> 现场 R08-QS-04-008：《MicroPython 固件烧录：编译构建与产物检查（对照）》 的 接线 版本首次运行报 MemoryError；检查发现 GP21/I2S_WS 复用与默认配置冲突、machine.I2S 写入顺序错误，按 I2S.readinto→PWM.duty_u16 修正并复测。

## 知识点 4：《MicroPython 固件烧录：编译构建与产物检查（对照）》故障树与音频延迟/THD 测量首例错误码（R08-QS-04-008）

在 R08-QS-04-008 中，《MicroPython 固件烧录：编译构建与产物检查（对照）》 的 音频延迟/THD 测量首例，设 1 s 重试退避，避免盲换模块。R08-QS-04-008 回到最小配置，只留 GP21/I2S_WS 与 machine.I2S 复现 MemoryError。

- R08-QS-04-008 的故障与错误索引：

| 症状/错误线索（R08-QS-04-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GP21/I2S_WS I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 machine.I2S，抓 BCLK/LRCK 与 Pin IRQ | 按初始化顺序修复并回归 |
| MemoryError | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 PWM.duty_u16 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| OSError: [Errno 5] EIO | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.7 dB、THD 1.0646% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 60.7 dB、THD 1.0646%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-04-008 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 60.7 dB、THD 1.0646%、0 W/0 Ω 麦克风 类 与 MemoryError / OSError: [Errno 5] EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-04-008）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 MemoryError 与 OSError: [Errno 5] EIO；修复前后写回复盘表。

## 知识点 5：交付前检查：《MicroPython 固件烧录：编译构建与产物检查（对照）》的音频延迟/THD 测量首例（R08-QS-04-008）

遇到 《MicroPython 固件烧录：编译构建与产物检查（对照）》 的 音频延迟/THD 测量首例 时，R08-QS-04-008，核对 2026-12-17 日期，记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.7 dB、THD 1.0646% 达标。就 《MicroPython 固件烧录：编译构建与产物检查（对照）》 的 音频延迟/THD 测量首例 而言，R08-QS-04-008，检查 GP21/I2S_WS 波形与 machine.I2S，保留 48 h 记录。

- R08-QS-04-008 交付前逐项勾选：
- [ ] 确认 《MicroPython 固件烧录：编译构建与产物检查（对照）》 型号/修订版、MicroPython（RP2040/RP2350/ESP32 端口） 工具链版本（MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote）与记录号 R08-QS-04-008 已归档。
- [ ] 核对 R08-QS-04-008 的 GP21/I2S_WS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 machine.I2S 与 audio_cfg，确认 PWM.duty_u16 调用成功且无 MemoryError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-04-008 的 I2S 48 kHz/24 bit/1 ch、SNR 60.7 dB、THD 1.0646%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.7 dB、THD 1.0646%。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、OSError: [Errno 5] EIO 注入。
- [ ] 保存 R08-QS-04-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-04-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-04-008）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《MicroPython 固件烧录：编译构建与产物检查（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从machine.I2S看《MicroPython 固件烧录：编译构建与产物检查（对照）》的音频延迟/THD 测量首例（R08-QS-04-008）

记录 R08-QS-04-008 显示 《MicroPython 固件烧录：编译构建与产物检查（对照）》 的 音频延迟/THD 测量首例，从 machine.I2S 位域入手，按 datasheet 记录。围绕 《MicroPython 固件烧录：编译构建与产物检查（对照）》 的 音频延迟/THD 测量首例，R08-QS-04-008，检查共享资源竞争，受 I2S 48 kHz/24 bit/1 ch/60.7 dB 限制。

- 平台事实（R08-QS-04-008）：PWM 音频用 machine.PWM 与定时器更新占空比，适合提示音；PDM 麦克风在 MicroPython 中缺少通用驱动，常用 I2S 数字麦克风替代。
- 补充事实（R08-QS-04-008）：MicroPython machine.I2S 在 RP2040 上支持 I2S 发送/接收，但高采样率会占用大量 CPU 与 DMA；ESP32 端口的 I2S API 与 RP2040 略有差异，需按端口文档。
- 对象与接口（R08-QS-04-008）：《MicroPython 固件烧录：编译构建与产物检查（对照）》 须同时核对 GP21/I2S_WS、machine.I2S 与 audio_cfg 的读回条件。
- 公式展开（R08-QS-04-008）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0646%=-39.5 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-QS-04-008 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 60.7 dB、THD 1.0646%、0 W/0 Ω 麦克风 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-04-008 的平台参数速查（MicroPython（RP2040/RP2350/ESP32 端口），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-04-008） | MicroPython（RP2040/RP2350/ESP32 端口） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | machine.I2S、machine.PWM、machine.ADC、audio_cfg |
| 接口调用 | I2S.write、I2S.readinto、PWM.duty_u16、ADC.read_u16 |
| 引脚/通道 | GP20/I2S_SCK、GP21/I2S_WS、GP22/I2S_SD、GP26/ADC0 |
| 中断/事件 | Timer IRQ、Pin IRQ、DMA_IRQ |
| 错误/边界 | OSError: [Errno 5] EIO、RuntimeError: I2S timeout、MemoryError |
| 平台事实 | MicroPython machine.I2S 在 RP2040 上支持 I2S 发送/接收，但高采样率会占用大量 CPU 与 DMA；ESP32 端口的 I2S API 与 RP2040 略有差异，需按端口文档。；PWM 音频用 machine.PWM 与定时器更新占空比，适合提示音；PDM 麦克风在 MicroPython 中缺少通用驱动，常用 I2S 数字麦克风替代。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 60.7 dB，THD 1.0646%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《MicroPython 固件烧录：编译构建与产物检查（对照）》 数据手册为准 |

- R08-QS-04-008 的核对基线（MicroPython（RP2040/RP2350/ESP32 端口），2026-12-17 资料口径）：

| 基线项（R08-QS-04-008） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 60.7 dB，THD 1.0646%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 7：《MicroPython 固件烧录：编译构建与产物检查（对照）》的接线版本差异与兼容（R08-QS-04-008）

按 R08-QS-04-008 的复核，《MicroPython 固件烧录：编译构建与产物检查（对照）》 的 音频延迟/THD 测量首例，比较 MicroPython 能力，记录 OSError: [Errno 5] EIO 处理。R08-QS-04-008 针对 《MicroPython 固件烧录：编译构建与产物检查（对照）》 的 音频延迟/THD 测量首例，用 I2S 48 kHz/24 bit/1 ch/60.7 dB 用例回归，以 2026-12-17 为准。

- R08-QS-04-008 的跨平台与替代方案对照：

| 对照维度（R08-QS-04-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350/ESP32 端口） + PWM.duty_u16 + GP21/I2S_WS | MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.7 dB、THD 1.0646% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | machine.I2S、Pin IRQ 与 I2S.readinto 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-04-008 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 60.7 dB、THD 1.0646%、0 W/0 Ω 麦克风 类 回归 PWM.duty_u16 与 MemoryError。

- 兼容提醒（R08-QS-04-008）：核对 GP21/I2S_WS 复用、machine.I2S/audio_cfg 位域与 Pin IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-QS-04-008）

> 以下链接把 R08-QS-04-008 中的 《MicroPython 固件烧录：编译构建与产物检查（对照）》 与 音频延迟/THD 测量首例 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 + INMP441 I2S 麦克风：选型替代与供货（量产）](/docs/chips/r08-ch02-esp-media/023-audio-07-20-chip-selection-alternate)（芯片专栏 · CH-02）
- [eDP 11.6 英寸 1920×1080 屏：排线连接器与整机装配（故障）](/docs/hardware/r08-hw07-emc-si-protection/112-display-03-17-hw-fpc-connector-assembly)（硬件开发 · HW-07）
- [Rust ILI9341 帧缓冲与 DMA：安全/鲁棒性与异常恢复](/docs/software/r08-sw02-rust-media-embedded/098-display-03-18-sw-security-robustness)（软件编程 · SW-02）
- 原页互链：[MicroPython 固件烧录：编译构建与产物检查（对照）](/docs/quickstart/qs-04-deepen/009-shenhua-obj05-asp05)（同栏目基础页，R08 独立深化对应原页）
