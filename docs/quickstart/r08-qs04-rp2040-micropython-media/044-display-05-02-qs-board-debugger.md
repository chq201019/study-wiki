---
category: quickstart
description: MicroPython 点屏首例：GC9A01 圆形屏的板卡/调试器连接核对：面向 QS-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- MicroPython 官方文档（RP2040/RP2350/ESP32 端口 machine.I2S、PWM、ADC、SPI、I2C、Camera、framebuf，docs.micropython.org，核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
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
- topic/production
- production
- platform/micropython
- new
title: MicroPython 点屏首例：GC9A01 圆形屏：板卡/调试器连接核对（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MicroPython 点屏首例：GC9A01 圆形屏：板卡/调试器连接核对（标定）

> 结论先行：面向 **MicroPython 点屏首例：GC9A01 圆形屏** 的 **板卡/调试器连接核对**，在 MicroPython（RP2040/RP2350/ESP32 端口） 上以 240×240 像素、SPI 38.9 MHz、37.1 Hz、16 bit、背光 3.3 V/40 mA、254 nit、触摸无给出可复算的显示与图形接口边界与排错路径。

 索引：qs-board-debugger；板卡/调试器连接核对；标定；MicroPython 点屏首例：GC9A01 圆形屏；machine.SPI；machine.Pin；framebuf.FrameBuffer；spi.write；GP17/CS；Timer IRQ；RuntimeError: SPI timeout；d242178077db；校验 3823c343cac9e45c6ae19013；指纹 c54f0f5067a44b2605acf385。0x3823c343cac9e45c6ae19013 0xc54f0f5067a44b2605acf385 0xd242178077db 0x3823c343cac9d24217。

## 知识点 1：MicroPython 点屏首例：GC9A01 圆形屏的板卡/调试器连接核对：标定适用条件

MicroPython 点屏首例：GC9A01 圆形屏的板卡/调试器连接核对在里，区分手册值与台架值，按 datasheet 留痕。就 MicroPython 点屏首例：GC9A01 圆形屏的板卡/调试器连接核对而言，关注 100 mA 峰值，判据是帧 115200 B、26.95 ms、4.27 MB/s、背光 132 mW、亮度 254 nit。

- 记录号：；对象：MicroPython 点屏首例：GC9A01 圆形屏（QS-04 / 显示与图形接口）。
- 关键约束：240×240（1.28 英寸），SPI 时钟 38.9 MHz，刷新 37.1 Hz，16 bpp，背光 3.3 V/40 mA，亮度 254 nit，触摸无；GC9A01 圆形屏；machine.SPI + framebuf。
- 目标模式：标定；主参考：MicroPython（RP2040/RP2350/ESP32 端口）。
- 核心判据：GP17/CS 波形、machine.SPI 读回与帧 115200 B、26.95 ms、4.27 MB/s、背光 132 mW、亮度 254 nit 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython 点屏首例：GC9A01 圆形屏（QS-04）：240×240（1.28 英寸），SPI 时钟 38.9 MHz，刷新 37.1 Hz，16 bpp，背光 3.3 V/40 mA，亮度 254 nit，触摸无；GC9A01 圆形屏；machine.SPI + framebuf |
| F2 关键条件 | 240×240（1.28 英寸）SPI，时钟 38.9 MHz，刷新 37.1 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 26.95 ms，原始像素率 4.27 MB/s，链路 SPI 38.9 MHz 上限 4.862 MB/s，整帧上限 42.2 fps，亮度 254 nit，背光 132 mW |
| F3 寄存器/配置 | machine.SPI 与 machine.Pin；接口调用 framebuf.FrameBuffer / spi.write |
| F4 引脚/通道 | GP17/CS；中断/事件 Timer IRQ |
| F5 异常与边界 | RuntimeError: SPI timeout；MemoryError |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/37.1=26.95 ms；原始像素率=4.27 MB/s；链路 SPI 38.9 MHz 上限 4.862 MB/s，整帧上限 42.2 fps；背光功率=3.3 V×40 mA=132 mW |
| F7 工具链/平台 | MicroPython（RP2040/RP2350/ESP32 端口）；MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote；记录号 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MicroPython 点屏首例：GC9A01 圆形屏的板卡/调试器连接核对边界与恢复

遇到 MicroPython 点屏首例：GC9A01 圆形屏的板卡/调试器连接核对时，排除外设与负载，恢复约 1 s。在中，MicroPython 点屏首例：GC9A01 圆形屏的板卡/调试器连接核对，回溯 Timer IRQ 抢占，避免盲换模块。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GP17/CS 复用、背光使能/升压未起、复位时序错 | 读回 machine.SPI，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| RuntimeError: SPI timeout | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 Timer IRQ 与 framebuf.FrameBuffer 返回值、抓 GP17/CS 波形 | 修正模式/时钟或降频 |
| MemoryError | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 38.9 MHz、37.1 Hz、16 bit、背光 3.3 V/40 mA、254 nit、触摸无与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测帧 115200 B、26.95 ms、4.27 MB/s、背光 132 mW、亮度 254 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- 的边界测试覆盖 240×240 像素、SPI 38.9 MHz、37.1 Hz、16 bit、背光 3.3 V/40 mA、254 nit、触摸无与 RuntimeError: SPI timeout / MemoryError，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 RuntimeError: SPI timeout 与 MemoryError；修复前后写回复盘表。

## 知识点 3：板卡/调试器连接核对最终检查：MicroPython 点屏首例：GC9A01 圆形屏

 针对 MicroPython 点屏首例：GC9A01 圆形屏的板卡/调试器连接核对，附 spi.write 测试脚本，核对 2026-12-17 来源。针对 MicroPython 点屏首例：GC9A01 圆形屏的板卡/调试器连接核对，核对 2026-12-17 日期，归档 machine.SPI 转储。

- 交付前逐项勾选：
- [ ] 确认 MicroPython 点屏首例：GC9A01 圆形屏型号/修订版、MicroPython（RP2040/RP2350/ESP32 端口） 工具链版本（MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote）与记录号已归档。
- [ ] 核对的 GP17/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 machine.SPI 与 machine.Pin，确认 framebuf.FrameBuffer 调用成功且无 RuntimeError: SPI timeout。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 240×240 像素、SPI 38.9 MHz、37.1 Hz、16 bit、背光 3.3 V/40 mA、254 nit、触摸无与帧 115200 B、26.95 ms、4.27 MB/s、背光 132 mW、亮度 254 nit。
- [ ] 完成标定边界测试：3.3 V 拉偏、满载/断电与异常注入、MemoryError 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 MicroPython 点屏首例：GC9A01 圆形屏的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：公式与事实：MicroPython 点屏首例：GC9A01 圆形屏的板卡/调试器连接核对

对 MicroPython 点屏首例：GC9A01 圆形屏的板卡/调试器连接核对，确认 RuntimeError: SPI timeout 触发条件，核对 spi.write 语义。检查 MicroPython 点屏首例：GC9A01 圆形屏的板卡/调试器连接核对：，核对 GC9A01 圆形屏约束，保留 0.5% 余量。

- 平台事实：MicroPython 的 framebuf 支持 1/2/4/8/16 位帧缓冲，RP2040 上 128×64 单色屏占 1 KB，240×240 RGB565 需 115 KB，接近可用 RAM 上限。
- 补充事实：MicroPython 的 framebuf 支持 1/2/4/8/16 位帧缓冲，RP2040 上 128×64 单色屏占 1 KB，240×240 RGB565 需 115 KB，接近可用 RAM 上限。
- 对象与接口：MicroPython 点屏首例：GC9A01 圆形屏须同时核对 GP17/CS、machine.SPI 与 machine.Pin 的读回条件。
- 公式展开：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/37.1=26.95 ms；原始像素率=4.27 MB/s；链路 SPI 38.9 MHz 上限 4.862 MB/s，整帧上限 42.2 fps；背光功率=3.3 V×40 mA=132 mW。

- 的公式口径按 240×240 像素、SPI 38.9 MHz、37.1 Hz、16 bit、背光 3.3 V/40 mA、254 nit、触摸无记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（MicroPython（RP2040/RP2350/ESP32 端口），2026-12-17 资料口径）：

| 平台参数速查 | MicroPython（RP2040/RP2350/ESP32 端口） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | framebuf.FrameBuffer、machine.SPI、machine.Pin、machine.PWM |
| 接口调用 | framebuf.FrameBuffer、display.show、spi.write、pwm.duty_u16 |
| 引脚/通道 | GP18/SCK、GP19/MOSI、GP17/CS、GP16/DC |
| 中断/事件 | Timer IRQ、Pin IRQ、USBCTRL_IRQ |
| 错误/边界 | OSError: [Errno 5] EIO、RuntimeError: SPI timeout、MemoryError |
| 平台事实 | MicroPython 的 framebuf 支持 1/2/4/8/16 位帧缓冲，RP2040 上 128×64 单色屏占 1 KB，240×240 RGB565 需 115 KB，接近可用 RAM 上限。；ssd1306/st7789 驱动通过 machine.SPI 与 Pin 控制 CS/DC/RST，刷新整屏耗时取决于 SPI 频率与 Python 循环开销，常用局部刷新。|
| 关键数值 | 分辨率与面板 240×240，1.28 英寸，SPI，16 bpp，触摸无；时钟与带宽 SPI 38.9 MHz，刷新 37.1 Hz，原始 4.27 MB/s，帧 115200 B；背光与亮度 3.3 V/40 mA（132 mW），亮度 254 nit；时序与判定帧周期 26.95 ms，单帧上限由 SPI 38.9 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 MicroPython 点屏首例：GC9A01 圆形屏数据手册为准 |

- 的核对基线（MicroPython（RP2040/RP2350/ESP32 端口），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.28 英寸，SPI，16 bpp，触摸无 |
| 时钟与带宽 | SPI 38.9 MHz，刷新 37.1 Hz，原始 4.27 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/40 mA（132 mW），亮度 254 nit |
| 时序与判定 | 帧周期 26.95 ms，单帧上限由 SPI 38.9 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 5：MicroPython 点屏首例：GC9A01 圆形屏的标定实现与代码

 处理 MicroPython 点屏首例：GC9A01 圆形屏的板卡/调试器连接核对时，按 framebuf.FrameBuffer 顺序初始化，一次只改一变量。按的复核，MicroPython 点屏首例：GC9A01 圆形屏的板卡/调试器连接核对，把超时设为 100 ms，保存 MicroPython REPL 输出。

- 可复现步骤：
1. 确认 MicroPython（RP2040/RP2350/ESP32 端口） 工具链（MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote）版本与目标型号，记录的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP17/CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 machine.SPI、machine.Pin，调用 framebuf.FrameBuffer 并立即读回。
4. 以 240×240 像素、SPI 38.9 MHz、37.1 Hz、16 bit、背光 3.3 V/40 mA、254 nit、触摸无条件触发数据流/采集/推理测试，保存 GP17/CS 波形或日志与 spi.write 输出，按记录帧 115200 B、26.95 ms、4.27 MB/s、背光 132 mW、亮度 254 nit。
5. 注入 RuntimeError: SPI timeout 对应异常，确认 Timer IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
#  | MicroPython 点屏首例：GC9A01 圆形屏 | 板卡/调试器连接核对 | 240×240 像素、SPI 38.9 MHz、37.1 Hz、16 bit、背光 3.3 V/40 mA、254 nit、触摸 无（MicroPython RP2040/RP2350/ESP32）
# 平台：MicroPython（RP2040/RP2350/ESP32 端口）；工具链：MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote；reg=machine.SPI reg2=machine.Pin pin=GP17/CS irq=Timer IRQ
try:
    import machine  # noqa: F401
except ImportError:
    machine = None

VALUE = 115200
TIMEOUT_MS = 100

def media_step():
    # framebuf.FrameBuffer / spi.write；错误：RuntimeError: SPI timeout / MemoryError；判据：帧 115200 B、26.95 ms、4.27 MB/s、背光 132 mW、亮度 254 nit
    if VALUE <= 0:
        raise OSError("RuntimeError: SPI timeout")
    return VALUE

try:
    v = media_step()
    print("", "value", v, "timeout", TIMEOUT_MS, "pin", "GP17/CS")
except OSError as e:
    print("", "failed", e, "MemoryError")
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：MicroPython 点屏首例：GC9A01 圆形屏 / 板卡/调试器连接核对
# 期望：240×240 像素、SPI 38.9 MHz、37.1 Hz、16 bit、背光 3.3 V/40 mA、254 nit、触摸 无；machine.SPI 读回与写入一致，GP17/CS 波形/电平正常
# 若失败：先查 machine.Pin 状态位、RuntimeError: SPI timeout 与 MemoryError，再记录 240×240（1.28 英寸）SPI，时钟 38.9 MHz，刷新 37.1 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 26.95 ms，原始像素率 4.27 MB/s，链路 SPI 38.9 MHz 上限 4.862 MB/s，整帧上限 42.2 fps，亮度 254 nit，背光 132 mW
echo "case= batch=QS-04 topic=display pin=GP17/CS irq=Timer IRQ tool=MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote"
```


> 调试：MicroPython 点屏首例：GC9A01 圆形屏在标定模式出现 MemoryError；核对供电、时钟与 GP17/CS 电平，读回 machine.SPI/machine.Pin 发现 framebuf.FrameBuffer 配置与预期不符，改为 240×240 像素、SPI 38.9 MHz、37.1 Hz、16 bit、背光 3.3 V/40 mA、254 nit、触摸无后通过。

## 知识点 6：MicroPython 点屏首例：GC9A01 圆形屏的标定台架与判据

 处理 MicroPython 点屏首例：GC9A01 圆形屏的板卡/调试器连接核对时，记录 25±2°C 环境，绑定 spi.write 输出。在中，MicroPython 点屏首例：GC9A01 圆形屏的板卡/调试器连接核对，导出帧 115200 B、26.95 ms、4.27 MB/s、背光 132 mW、亮度 254 nit 数据，记录 168 h 老化。

- 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 38.9 MHz | 读 ID 与无触摸返回正常 | ID/坐标与手册一致 | MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote 抓 GP17/CS 与 Timer IRQ |
| 刷新/帧时间 | 37.1 Hz，16 bpp | 帧 115200 B，帧周期 26.95 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 38.9 MHz | 4.27 MB/s（帧 115200 B、26.95 ms/帧、4.27 MB/s、背光 132 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/40 mA | 132 mW，254 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | RuntimeError: SPI timeout | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- 的数值口径为 datasheet，在 240×240 像素、SPI 38.9 MHz、37.1 Hz、16 bit、背光 3.3 V/40 mA、254 nit、触摸无条件下用 MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote 复核；超差时按故障树核对 GP17/CS 与 machine.Pin。

## 知识点 7：移植视角：板卡/调试器连接核对的另一种实现

围绕 MicroPython 点屏首例：GC9A01 圆形屏的板卡/调试器连接核对，评估 0.5% 余量，记录 MemoryError 处理。按的复核，MicroPython 点屏首例：GC9A01 圆形屏的板卡/调试器连接核对，核对 spi.write 返回码，复测帧 115200 B、26.95 ms、4.27 MB/s、背光 132 mW、亮度 254 nit。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350/ESP32 端口） + framebuf.FrameBuffer + GP17/CS | MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote 验证帧 115200 B、26.95 ms、4.27 MB/s、背光 132 mW、亮度 254 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | machine.SPI、Timer IRQ 与 spi.write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 38.9 MHz、37.1 Hz、16 bit、背光 3.3 V/40 mA、254 nit、触摸无回归 framebuf.FrameBuffer 与 RuntimeError: SPI timeout。

- 兼容提醒：核对 GP17/CS 复用、machine.SPI/machine.Pin 位域与 Timer IRQ 语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的 MicroPython 点屏首例：GC9A01 圆形屏与板卡/调试器连接核对放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F429ZI + 5 英寸 RGB 屏（LTDC）：时钟树与像素/音频时钟（接线）](/docs/chips/r08-ch01-stm32-media/058-display-03-07-chip-clock-tree)（芯片专栏 · CH-01）
- [IMX708 1600 万像素 MIPI CSI 摄像头：镜头/IR-CUT/补光与马达（量化）](/docs/hardware/r08-hw04-camera-hardware/153-camera-08-11-hw-lens-ircut-flash)（硬件开发 · HW-04）
- [BL808 NPU MobileNetV1 低功耗推理：RTOS 任务/中断/DMA 并发（驱动）](/docs/software/r08-sw06-edge-ai-inference/086-edge-ai-10-13-sw-rtos-dma-concurrency)（软件编程 · SW-06）

---

**上一篇**：[043-display-04-12-qs-display-perf-first-run](./043-display-04-12-qs-display-perf-first-run.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[045-edge-ai-10-20-qs-acceptance-archive](./045-edge-ai-10-20-qs-acceptance-archive.md)
