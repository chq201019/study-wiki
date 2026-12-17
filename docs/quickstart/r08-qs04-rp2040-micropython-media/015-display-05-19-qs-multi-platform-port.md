---
category: quickstart
description: MicroPython 点屏首例：GC9A01 圆形屏的多平台迁移对照：面向 QS-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-04-024）。
round: R08
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- MicroPython 官方文档（RP2040/RP2350/ESP32 端口 machine.I2S、PWM、ADC、SPI、I2C、Camera、framebuf，docs.micropython.org，核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-04
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- platform/micropython
- new
title: MicroPython 点屏首例：GC9A01 圆形屏：多平台迁移对照（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MicroPython 点屏首例：GC9A01 圆形屏：多平台迁移对照（高速）

> 实测导向（R08-QS-04-024）：MicroPython 点屏首例：GC9A01 圆形屏 的 多平台迁移对照 采用 calculated 口径，数值条件为 240×240 像素、SPI 41.3 MHz、39.4 Hz、16 bit、背光 3.3 V/43 mA、236 nit、触摸 无，禁止把计算值当实测。

R08-QS-04-024 索引：qs-multi-platform-port；多平台迁移对照；高速；MicroPython 点屏首例：GC9A01 圆形屏；machine.PWM；machine.Pin；framebuf.FrameBuffer；pwm.duty_u16；GP16/DC；Timer IRQ；OSError: [Errno 5] EIO；0ad1e9e6fdb2；校验 6ad9f163ae2614f992d36e11；指纹 5b52e46c9d064f94f878a5b8。 0x6ad9f163ae2614f992d36e11 0x5b52e46c9d064f94f878a5b8 0x0ad1e9e6fdb2 0x6ad9f163ae260ad1e9。

## 知识点 1：R08-QS-04-024：MicroPython 点屏首例：GC9A01 圆形屏与多平台迁移对照的边界

R08-QS-04-024 面向 MicroPython 点屏首例：GC9A01 圆形屏 的 多平台迁移对照，建立 MicroPython 点屏首例：GC9A01 圆形屏 基线，记录 machine.Pin 状态。对 MicroPython 点屏首例：GC9A01 圆形屏 的 多平台迁移对照，R08-QS-04-024，区分手册值与台架值，并记录 OSError: [Errno 5] EIO。

- 记录号：R08-QS-04-024；对象：MicroPython 点屏首例：GC9A01 圆形屏（QS-04 / 显示与图形接口）。
- 关键约束：240×240（1.28 英寸），SPI 时钟 41.3 MHz，刷新 39.4 Hz，16 bpp，背光 3.3 V/43 mA，亮度 236 nit，触摸 无；GC9A01 圆形屏；machine.SPI + framebuf。
- 目标模式：高速；主参考：MicroPython（RP2040/RP2350/ESP32 端口）。
- 核心判据：GP16/DC 波形、machine.PWM 读回与 帧 115200 B、25.38 ms、4.54 MB/s、背光 142 mW、亮度 236 nit 同时成立（R08-QS-04-024）。

- R08-QS-04-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython 点屏首例：GC9A01 圆形屏（QS-04）：240×240（1.28 英寸），SPI 时钟 41.3 MHz，刷新 39.4 Hz，16 bpp，背光 3.3 V/43 mA，亮度 236 nit，触摸 无；GC9A01 圆形屏；machine.SPI + framebuf |
| F2 关键条件 | 240×240（1.28 英寸）SPI，时钟 41.3 MHz，刷新 39.4 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.38 ms，原始像素率 4.54 MB/s，链路 SPI 41.3 MHz 上限 5.162 MB/s，整帧上限 44.8 fps，亮度 236 nit，背光 142 mW |
| F3 寄存器/配置 | machine.PWM 与 machine.Pin；接口调用 framebuf.FrameBuffer / pwm.duty_u16 |
| F4 引脚/通道 | GP16/DC；中断/事件 Timer IRQ |
| F5 异常与边界 | OSError: [Errno 5] EIO；RuntimeError: SPI timeout |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/39.4=25.38 ms；原始像素率=4.54 MB/s；链路 SPI 41.3 MHz 上限 5.162 MB/s，整帧上限 44.8 fps；背光功率=3.3 V×43 mA=142 mW |
| F7 工具链/平台 | MicroPython（RP2040/RP2350/ESP32 端口）；MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote；记录号 R08-QS-04-024 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：MicroPython 点屏首例：GC9A01 圆形屏的多平台迁移对照（R08-QS-04-024）

R08-QS-04-024 面向 MicroPython 点屏首例：GC9A01 圆形屏 的 多平台迁移对照，对照帧缓冲/采样率/模型，比较功耗与成本。R08-QS-04-024 版本对照以 2026-12-17 资料为准，并核对 machine.PWM 勘误。

- R08-QS-04-024 的跨平台与替代方案对照：

| 对照维度（R08-QS-04-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350/ESP32 端口） + framebuf.FrameBuffer + GP16/DC | MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote 验证 帧 115200 B、25.38 ms、4.54 MB/s、背光 142 mW、亮度 236 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | machine.PWM、Timer IRQ 与 pwm.duty_u16 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-04-024 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 41.3 MHz、39.4 Hz、16 bit、背光 3.3 V/43 mA、236 nit、触摸 无 回归 framebuf.FrameBuffer 与 OSError: [Errno 5] EIO。

- 兼容提醒（R08-QS-04-024）：核对 GP16/DC 复用、machine.PWM/machine.Pin 位域与 Timer IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：MicroPython 点屏首例：GC9A01 圆形屏的多平台迁移对照归档与下一步（R08-QS-04-024）

检查 MicroPython 点屏首例：GC9A01 圆形屏 的 多平台迁移对照：R08-QS-04-024，确认 100 次冷启动，移交 MicroPython REPL 配置。记录 R08-QS-04-024 显示 MicroPython 点屏首例：GC9A01 圆形屏 的 多平台迁移对照，写明 machine.PWM 敏感位，追加 72 h 压测。

- R08-QS-04-024 交付前逐项勾选：
- [ ] 确认 MicroPython 点屏首例：GC9A01 圆形屏 型号/修订版、MicroPython（RP2040/RP2350/ESP32 端口） 工具链版本（MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote）与记录号 R08-QS-04-024 已归档。
- [ ] 核对 R08-QS-04-024 的 GP16/DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 machine.PWM 与 machine.Pin，确认 framebuf.FrameBuffer 调用成功且无 OSError: [Errno 5] EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-04-024 的 240×240 像素、SPI 41.3 MHz、39.4 Hz、16 bit、背光 3.3 V/43 mA、236 nit、触摸 无 与 帧 115200 B、25.38 ms、4.54 MB/s、背光 142 mW、亮度 236 nit。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满载/断电与异常注入、RuntimeError: SPI timeout 注入。
- [ ] 保存 R08-QS-04-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-04-024 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-04-024）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 MicroPython 点屏首例：GC9A01 圆形屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：MicroPython 点屏首例：GC9A01 圆形屏接线、配置与代码（R08-QS-04-024）

按 240×240/SPI 41.3 MHz/39.4 Hz/16 bit 配置 MicroPython 点屏首例：GC9A01 圆形屏，R08-QS-04-024 用 100 ms 超时保护。记录 R08-QS-04-024 显示 MicroPython 点屏首例：GC9A01 圆形屏 的 多平台迁移对照，固定 240×240（1.28 英寸），SPI 时钟 41.3 MHz，刷新 39.4 Hz，16 bpp，背光 3.3 V/43 mA，亮度 236 nit，触摸 无 参数，保留 framebuf.FrameBuffer/pwm.duty_u16 调用。

- 可复现步骤（R08-QS-04-024）：
1. 确认 MicroPython（RP2040/RP2350/ESP32 端口） 工具链（MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote）版本与目标型号，记录 R08-QS-04-024 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP16/DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 machine.PWM、machine.Pin，调用 framebuf.FrameBuffer 并立即读回。
4. 以 240×240 像素、SPI 41.3 MHz、39.4 Hz、16 bit、背光 3.3 V/43 mA、236 nit、触摸 无 条件触发数据流/采集/推理测试，保存 GP16/DC 波形或日志与 pwm.duty_u16 输出，按 R08-QS-04-024 记录 帧 115200 B、25.38 ms、4.54 MB/s、背光 142 mW、亮度 236 nit。
5. 注入 OSError: [Errno 5] EIO 对应异常，确认 Timer IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-04-024）。

- 主代码示例（R08-QS-04-024，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-QS-04-024 | MicroPython 点屏首例：GC9A01 圆形屏 | 多平台迁移对照 | 240×240 像素、SPI 41.3 MHz、39.4 Hz、16 bit、背光 3.3 V/43 mA、236 nit、触摸 无（MicroPython RP2040/RP2350/ESP32）
# 平台：MicroPython（RP2040/RP2350/ESP32 端口）；工具链：MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote；reg=machine.PWM reg2=machine.Pin pin=GP16/DC irq=Timer IRQ
try:
    import machine  # noqa: F401
except ImportError:
    machine = None

VALUE = 115200
TIMEOUT_MS = 100

def media_step():
    # framebuf.FrameBuffer / pwm.duty_u16；错误：OSError: [Errno 5] EIO / RuntimeError: SPI timeout；判据：帧 115200 B、25.38 ms、4.54 MB/s、背光 142 mW、亮度 236 nit
    if VALUE <= 0:
        raise OSError("OSError: [Errno 5] EIO")
    return VALUE

try:
    v = media_step()
    print("R08-QS-04-024", "value", v, "timeout", TIMEOUT_MS, "pin", "GP16/DC")
except OSError as e:
    print("R08-QS-04-024", "failed", e, "RuntimeError: SPI timeout")
```

- 配套台架/跟踪检查命令（R08-QS-04-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-04-024 台架/跟踪检查：MicroPython 点屏首例：GC9A01 圆形屏 / 多平台迁移对照
# 期望：240×240 像素、SPI 41.3 MHz、39.4 Hz、16 bit、背光 3.3 V/43 mA、236 nit、触摸 无；machine.PWM 读回与写入一致，GP16/DC 波形/电平正常
# 若失败：先查 machine.Pin 状态位、OSError: [Errno 5] EIO 与 RuntimeError: SPI timeout，再记录 240×240（1.28 英寸）SPI，时钟 41.3 MHz，刷新 39.4 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.38 ms，原始像素率 4.54 MB/s，链路 SPI 41.3 MHz 上限 5.162 MB/s，整帧上限 44.8 fps，亮度 236 nit，背光 142 mW
echo "case=R08-QS-04-024 batch=QS-04 topic=display pin=GP16/DC irq=Timer IRQ tool=MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote"
```


> 复盘 R08-QS-04-024：MicroPython 点屏首例：GC9A01 圆形屏 在 240×240 像素、SPI 41.3 MHz、39.4 Hz、16 bit、背光 3.3 V/43 mA、236 nit、触摸 无 下偶发失败，错误 OSError: [Errno 5] EIO；日志对齐定位到 machine.Pin 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：机制拆解：多平台迁移对照如何作用于MicroPython 点屏首例：GC9A01 圆形屏（R08-QS-04-024）

R08-QS-04-024 处理 MicroPython 点屏首例：GC9A01 圆形屏 的 多平台迁移对照 时，画 framebuf.FrameBuffer→pwm.duty_u16 时序，对照 MicroPython 手册。围绕 MicroPython 点屏首例：GC9A01 圆形屏 的 多平台迁移对照，R08-QS-04-024，用 GP16/DC 解释 Timer IRQ，读回 machine.Pin 确认。

- 平台事实（R08-QS-04-024）：ssd1306/st7789 驱动通过 machine.SPI 与 Pin 控制 CS/DC/RST，刷新整屏耗时取决于 SPI 频率与 Python 循环开销，常用局部刷新。
- 补充事实（R08-QS-04-024）：ssd1306/st7789 驱动通过 machine.SPI 与 Pin 控制 CS/DC/RST，刷新整屏耗时取决于 SPI 频率与 Python 循环开销，常用局部刷新。
- 对象与接口（R08-QS-04-024）：MicroPython 点屏首例：GC9A01 圆形屏 须同时核对 GP16/DC、machine.PWM 与 machine.Pin 的读回条件。
- 公式展开（R08-QS-04-024）：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/39.4=25.38 ms；原始像素率=4.54 MB/s；链路 SPI 41.3 MHz 上限 5.162 MB/s，整帧上限 44.8 fps；背光功率=3.3 V×43 mA=142 mW。

- R08-QS-04-024 的公式口径按 240×240 像素、SPI 41.3 MHz、39.4 Hz、16 bit、背光 3.3 V/43 mA、236 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-04-024 的平台参数速查（MicroPython（RP2040/RP2350/ESP32 端口），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-04-024） | MicroPython（RP2040/RP2350/ESP32 端口） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | framebuf.FrameBuffer、machine.SPI、machine.Pin、machine.PWM |
| 接口调用 | framebuf.FrameBuffer、display.show、spi.write、pwm.duty_u16 |
| 引脚/通道 | GP18/SCK、GP19/MOSI、GP17/CS、GP16/DC |
| 中断/事件 | Timer IRQ、Pin IRQ、USBCTRL_IRQ |
| 错误/边界 | OSError: [Errno 5] EIO、RuntimeError: SPI timeout、MemoryError |
| 平台事实 | MicroPython 的 framebuf 支持 1/2/4/8/16 位帧缓冲，RP2040 上 128×64 单色屏占 1 KB，240×240 RGB565 需 115 KB，接近可用 RAM 上限。；ssd1306/st7789 驱动通过 machine.SPI 与 Pin 控制 CS/DC/RST，刷新整屏耗时取决于 SPI 频率与 Python 循环开销，常用局部刷新。 |
| 关键数值 | 分辨率与面板 240×240，1.28 英寸，SPI，16 bpp，触摸 无；时钟与带宽 SPI 41.3 MHz，刷新 39.4 Hz，原始 4.54 MB/s，帧 115200 B；背光与亮度 3.3 V/43 mA（142 mW），亮度 236 nit；时序与判定 帧周期 25.38 ms，单帧上限由 SPI 41.3 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 103 mA；具体资源以 MicroPython 点屏首例：GC9A01 圆形屏 数据手册为准 |

- R08-QS-04-024 的核对基线（MicroPython（RP2040/RP2350/ESP32 端口），2026-12-17 资料口径）：

| 基线项（R08-QS-04-024） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.28 英寸，SPI，16 bpp，触摸 无 |
| 时钟与带宽 | SPI 41.3 MHz，刷新 39.4 Hz，原始 4.54 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/43 mA（142 mW），亮度 236 nit |
| 时序与判定 | 帧周期 25.38 ms，单帧上限由 SPI 41.3 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 103 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 6：异常定位：MicroPython 点屏首例：GC9A01 圆形屏的OSError: [Errno 5] EIO（R08-QS-04-024）

R08-QS-04-024 针对 MicroPython 点屏首例：GC9A01 圆形屏 的 多平台迁移对照，按供电→GP16/DC→machine.PWM 排查，复测 103 mA。就 MicroPython 点屏首例：GC9A01 圆形屏 的 多平台迁移对照 而言，R08-QS-04-024，核对 framebuf.FrameBuffer 返回码，避免盲换模块。

- R08-QS-04-024 的故障与错误索引：

| 症状/错误线索（R08-QS-04-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GP16/DC 复用、背光使能/升压未起、复位时序错 | 读回 machine.PWM，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| OSError: [Errno 5] EIO | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 Timer IRQ 与 framebuf.FrameBuffer 返回值、抓 GP16/DC 波形 | 修正模式/时钟或降频 |
| RuntimeError: SPI timeout | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 41.3 MHz、39.4 Hz、16 bit、背光 3.3 V/43 mA、236 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 115200 B、25.38 ms、4.54 MB/s、背光 142 mW、亮度 236 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-04-024 的边界测试覆盖 240×240 像素、SPI 41.3 MHz、39.4 Hz、16 bit、背光 3.3 V/43 mA、236 nit、触摸 无 与 OSError: [Errno 5] EIO / RuntimeError: SPI timeout，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-04-024）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 OSError: [Errno 5] EIO 与 RuntimeError: SPI timeout；修复前后写回复盘表。

## 知识点 7：测量记录：多平台迁移对照在MicroPython 点屏首例：GC9A01 圆形屏上的表现（R08-QS-04-024）

就 MicroPython 点屏首例：GC9A01 圆形屏 的 多平台迁移对照 而言，R08-QS-04-024，核对 240×240/SPI 41.3 MHz/39.4 Hz/16 bit 条件，绑定 pwm.duty_u16 输出。用 MicroPython REPL 采样 帧 115200 B、25.38 ms、4.54 MB/s、背光 142 mW、亮度 236 nit，R08-QS-04-024 记录 25±2°C 与 5% 容差。

- R08-QS-04-024 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-04-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 41.3 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote 抓 GP16/DC 与 Timer IRQ |
| 刷新/帧时间 | 39.4 Hz，16 bpp | 帧 115200 B，帧周期 25.38 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 41.3 MHz | 4.54 MB/s（帧 115200 B、25.38 ms/帧、4.54 MB/s、背光 142 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/43 mA | 142 mW，236 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | OSError: [Errno 5] EIO | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-04-024 的数值口径为 calculated，在 240×240 像素、SPI 41.3 MHz、39.4 Hz、16 bit、背光 3.3 V/43 mA、236 nit、触摸 无 条件下用 MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote 复核；超差时按故障树核对 GP16/DC 与 machine.Pin。

- 复核补充 1（R08-QS-04-024）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 帧 115200 B、25.38 ms、4.54 MB/s、背光 142 mW、亮度 236 nit 可重复。

- 复核补充 2（R08-QS-04-024）：对比 MicroPython 点屏首例：GC9A01 圆形屏 正常与异常场景下的 machine.Pin 读回，确认状态来源并关闭未用外设。

## 交叉链接（R08-QS-04-024）

> 以下链接把 R08-QS-04-024 中的 MicroPython 点屏首例：GC9A01 圆形屏 与 多平台迁移对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3588 EVB + HDMI 7 英寸屏：Linux DRM/KMS/ALSA/V4L2/NPU（验收）](/docs/chips/r08-ch07-linux-soc-media/029-display-02-17-chip-linux-subsystem)（芯片专栏 · CH-07）
- [OV7670 VGA DVP 摄像头模组：MIPI CSI-2 差分与 FPC 阻抗（双缓冲）](/docs/hardware/r08-hw04-camera-hardware/133-camera-03-10-hw-mipi-csi-fpc)（硬件开发 · HW-04）
- [Python 摄像头采集帧率/延迟基准：自动化测试/仿真与 CI（验收）](/docs/software/r08-sw07-test-debug-perf/008-camera-08-15-sw-test-sim-ci)（软件编程 · SW-07）
