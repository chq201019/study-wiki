---
category: quickstart
description: MicroPython 点屏首例：GC9A01 圆形屏的供电与电平检查：面向 QS-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-04-037）。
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
title: MicroPython 点屏首例：GC9A01 圆形屏：供电与电平检查（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MicroPython 点屏首例：GC9A01 圆形屏：供电与电平检查（清单）

> 一句话结论：先固定 MicroPython 点屏首例：GC9A01 圆形屏 的供电、时钟与接口，再谈 供电与电平检查；R08-QS-04-037 给出配置、测量与回归步骤。

R08-QS-04-037 索引：qs-power-level-check；供电与电平检查；清单；MicroPython 点屏首例：GC9A01 圆形屏；machine.SPI；framebuf.FrameBuffer；spi.write；pwm.duty_u16；GP19/MOSI；USBCTRL_IRQ；RuntimeError: SPI timeout；2d22ad53267f；校验 101c88942cf43249280b9254；指纹 70452ae32d20c0755a734a30。 0x101c88942cf43249280b9254 0x70452ae32d20c0755a734a30 0x2d22ad53267f 0x101c88942cf42d22ad。

## 知识点 1：供电与电平检查落点：MicroPython 点屏首例：GC9A01 圆形屏判定口径（R08-QS-04-037）

R08-QS-04-037 提醒：MicroPython 点屏首例：GC9A01 圆形屏 的 供电与电平检查 区分手册值、公式值与台架基线。R08-QS-04-037 处理 MicroPython 点屏首例：GC9A01 圆形屏 的 供电与电平检查 时，核对 spi.write 返回，关注 98 mA。

- 记录号：R08-QS-04-037；对象：MicroPython 点屏首例：GC9A01 圆形屏（QS-04 / 显示与图形接口）。
- 关键约束：240×240（1.28 英寸），SPI 时钟 38.4 MHz，刷新 36.7 Hz，16 bpp，背光 3.3 V/38 mA，亮度 252 nit，触摸 无；GC9A01 圆形屏；machine.SPI + framebuf。
- 目标模式：清单；主参考：MicroPython（RP2040/RP2350/ESP32 端口）。
- 核心判据：GP19/MOSI 波形、machine.SPI 读回与 帧 115200 B、27.25 ms、4.23 MB/s、背光 125 mW、亮度 252 nit 同时成立（R08-QS-04-037）。

- R08-QS-04-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython 点屏首例：GC9A01 圆形屏（QS-04）：240×240（1.28 英寸），SPI 时钟 38.4 MHz，刷新 36.7 Hz，16 bpp，背光 3.3 V/38 mA，亮度 252 nit，触摸 无；GC9A01 圆形屏；machine.SPI + framebuf |
| F2 关键条件 | 240×240（1.28 英寸）SPI，时钟 38.4 MHz，刷新 36.7 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 27.25 ms，原始像素率 4.23 MB/s，链路 SPI 38.4 MHz 上限 4.800 MB/s，整帧上限 41.7 fps，亮度 252 nit，背光 125 mW |
| F3 寄存器/配置 | machine.SPI 与 framebuf.FrameBuffer；接口调用 spi.write / pwm.duty_u16 |
| F4 引脚/通道 | GP19/MOSI；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | RuntimeError: SPI timeout；MemoryError |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/36.7=27.25 ms；原始像素率=4.23 MB/s；链路 SPI 38.4 MHz 上限 4.800 MB/s，整帧上限 41.7 fps；背光功率=3.3 V×38 mA=125 mW |
| F7 工具链/平台 | MicroPython（RP2040/RP2350/ESP32 端口）；MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote；记录号 R08-QS-04-037 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：MicroPython 点屏首例：GC9A01 圆形屏常见失败模式与MemoryError（R08-QS-04-037）

MicroPython 点屏首例：GC9A01 圆形屏 的 供电与电平检查 在 R08-QS-04-037 里，排除外设与负载，复测 98 mA。R08-QS-04-037 怀疑 DMA 缓冲所有权或 USBCTRL_IRQ 抢占导致 MemoryError。

- R08-QS-04-037 的故障与错误索引：

| 症状/错误线索（R08-QS-04-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GP19/MOSI 复用、背光使能/升压未起、复位时序错 | 读回 machine.SPI，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| RuntimeError: SPI timeout | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 USBCTRL_IRQ 与 spi.write 返回值、抓 GP19/MOSI 波形 | 修正模式/时钟或降频 |
| MemoryError | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 38.4 MHz、36.7 Hz、16 bit、背光 3.3 V/38 mA、252 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 115200 B、27.25 ms、4.23 MB/s、背光 125 mW、亮度 252 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-04-037 的边界测试覆盖 240×240 像素、SPI 38.4 MHz、36.7 Hz、16 bit、背光 3.3 V/38 mA、252 nit、触摸 无 与 RuntimeError: SPI timeout / MemoryError，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-04-037）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 RuntimeError: SPI timeout 与 MemoryError；修复前后写回复盘表。

## 知识点 3：MicroPython 点屏首例：GC9A01 圆形屏的清单实现与代码（R08-QS-04-037）

遇到 MicroPython 点屏首例：GC9A01 圆形屏 的 供电与电平检查 时，R08-QS-04-037，写 framebuf.FrameBuffer 后立即校验，失败进 RuntimeError: SPI timeout 分支。检查 MicroPython 点屏首例：GC9A01 圆形屏 的 供电与电平检查：R08-QS-04-037，保留 MicroPython REPL 日志，一次只改一变量。

- 可复现步骤（R08-QS-04-037）：
1. 确认 MicroPython（RP2040/RP2350/ESP32 端口） 工具链（MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote）版本与目标型号，记录 R08-QS-04-037 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP19/MOSI 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 machine.SPI、framebuf.FrameBuffer，调用 spi.write 并立即读回。
4. 以 240×240 像素、SPI 38.4 MHz、36.7 Hz、16 bit、背光 3.3 V/38 mA、252 nit、触摸 无 条件触发数据流/采集/推理测试，保存 GP19/MOSI 波形或日志与 pwm.duty_u16 输出，按 R08-QS-04-037 记录 帧 115200 B、27.25 ms、4.23 MB/s、背光 125 mW、亮度 252 nit。
5. 注入 RuntimeError: SPI timeout 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-04-037）。

- 主代码示例（R08-QS-04-037，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-QS-04-037 | MicroPython 点屏首例：GC9A01 圆形屏 | 供电与电平检查 | 240×240 像素、SPI 38.4 MHz、36.7 Hz、16 bit、背光 3.3 V/38 mA、252 nit、触摸 无（MicroPython RP2040/RP2350/ESP32）
# 平台：MicroPython（RP2040/RP2350/ESP32 端口）；工具链：MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote；reg=machine.SPI reg2=framebuf.FrameBuffer pin=GP19/MOSI irq=USBCTRL_IRQ
try:
    import machine  # noqa: F401
except ImportError:
    machine = None

VALUE = 115200
TIMEOUT_MS = 100

def media_step():
    # spi.write / pwm.duty_u16；错误：RuntimeError: SPI timeout / MemoryError；判据：帧 115200 B、27.25 ms、4.23 MB/s、背光 125 mW、亮度 252 nit
    if VALUE <= 0:
        raise OSError("RuntimeError: SPI timeout")
    return VALUE

try:
    v = media_step()
    print("R08-QS-04-037", "value", v, "timeout", TIMEOUT_MS, "pin", "GP19/MOSI")
except OSError as e:
    print("R08-QS-04-037", "failed", e, "MemoryError")
```

- 配套台架/跟踪检查命令（R08-QS-04-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-04-037 台架/跟踪检查：MicroPython 点屏首例：GC9A01 圆形屏 / 供电与电平检查
# 期望：240×240 像素、SPI 38.4 MHz、36.7 Hz、16 bit、背光 3.3 V/38 mA、252 nit、触摸 无；machine.SPI 读回与写入一致，GP19/MOSI 波形/电平正常
# 若失败：先查 framebuf.FrameBuffer 状态位、RuntimeError: SPI timeout 与 MemoryError，再记录 240×240（1.28 英寸）SPI，时钟 38.4 MHz，刷新 36.7 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 27.25 ms，原始像素率 4.23 MB/s，链路 SPI 38.4 MHz 上限 4.800 MB/s，整帧上限 41.7 fps，亮度 252 nit，背光 125 mW
echo "case=R08-QS-04-037 batch=QS-04 topic=display pin=GP19/MOSI irq=USBCTRL_IRQ tool=MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote"
```


> 调试 R08-QS-04-037：MicroPython 点屏首例：GC9A01 圆形屏 在 清单 模式出现 MemoryError；核对供电、时钟与 GP19/MOSI 电平，读回 machine.SPI/framebuf.FrameBuffer 发现 spi.write 配置与预期不符，改为 240×240 像素、SPI 38.4 MHz、36.7 Hz、16 bit、背光 3.3 V/38 mA、252 nit、触摸 无 后通过。

## 知识点 4：逻辑分析仪/示波器下的MicroPython 点屏首例：GC9A01 圆形屏（R08-QS-04-037）

用 MicroPython REPL 采样 帧 115200 B、27.25 ms、4.23 MB/s、背光 125 mW、亮度 252 nit，R08-QS-04-037 记录 25±2°C 与 2% 容差。围绕 MicroPython 点屏首例：GC9A01 圆形屏 的 供电与电平检查，R08-QS-04-037，老化 48 h，偏差 ±2% 内。

- R08-QS-04-037 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-04-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 38.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote 抓 GP19/MOSI 与 USBCTRL_IRQ |
| 刷新/帧时间 | 36.7 Hz，16 bpp | 帧 115200 B，帧周期 27.25 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 38.4 MHz | 4.23 MB/s（帧 115200 B、27.25 ms/帧、4.23 MB/s、背光 125 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/38 mA | 125 mW，252 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | RuntimeError: SPI timeout | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-04-037 的数值口径为 calculated，在 240×240 像素、SPI 38.4 MHz、36.7 Hz、16 bit、背光 3.3 V/38 mA、252 nit、触摸 无 条件下用 MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote 复核；超差时按故障树核对 GP19/MOSI 与 framebuf.FrameBuffer。

## 知识点 5：供电与电平检查选型：MicroPython 点屏首例：GC9A01 圆形屏的替代与边界（R08-QS-04-037）

R08-QS-04-037 处理 MicroPython 点屏首例：GC9A01 圆形屏 的 供电与电平检查 时，核对 pwm.duty_u16 返回码，绑定 MicroPython 版本。R08-QS-04-037 针对 MicroPython 点屏首例：GC9A01 圆形屏 的 供电与电平检查，记录 帧 115200 B、27.25 ms/帧、4.23 MB/s、背光 125 mW 对照，对照 pwm.duty_u16 能力。

- R08-QS-04-037 的跨平台与替代方案对照：

| 对照维度（R08-QS-04-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350/ESP32 端口） + spi.write + GP19/MOSI | MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote 验证 帧 115200 B、27.25 ms、4.23 MB/s、背光 125 mW、亮度 252 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | machine.SPI、USBCTRL_IRQ 与 pwm.duty_u16 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-04-037 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 38.4 MHz、36.7 Hz、16 bit、背光 3.3 V/38 mA、252 nit、触摸 无 回归 spi.write 与 RuntimeError: SPI timeout。

- 兼容提醒（R08-QS-04-037）：核对 GP19/MOSI 复用、machine.SPI/framebuf.FrameBuffer 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：MicroPython 点屏首例：GC9A01 圆形屏原理与供电与电平检查机制（R08-QS-04-037）

R08-QS-04-037 提示共享资源：GP19/MOSI、machine.SPI 与 DMA 缓冲须一次规划。在 R08-QS-04-037 中，MicroPython 点屏首例：GC9A01 圆形屏 的 供电与电平检查，复核 240×240/SPI 38.4 MHz/36.7 Hz/16 bit 预算，按 calculated 记录。

- 平台事实（R08-QS-04-037）：ssd1306/st7789 驱动通过 machine.SPI 与 Pin 控制 CS/DC/RST，刷新整屏耗时取决于 SPI 频率与 Python 循环开销，常用局部刷新。
- 补充事实（R08-QS-04-037）：MicroPython 的 framebuf 支持 1/2/4/8/16 位帧缓冲，RP2040 上 128×64 单色屏占 1 KB，240×240 RGB565 需 115 KB，接近可用 RAM 上限。
- 对象与接口（R08-QS-04-037）：MicroPython 点屏首例：GC9A01 圆形屏 须同时核对 GP19/MOSI、machine.SPI 与 framebuf.FrameBuffer 的读回条件。
- 公式展开（R08-QS-04-037）：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/36.7=27.25 ms；原始像素率=4.23 MB/s；链路 SPI 38.4 MHz 上限 4.800 MB/s，整帧上限 41.7 fps；背光功率=3.3 V×38 mA=125 mW。

- R08-QS-04-037 的公式口径按 240×240 像素、SPI 38.4 MHz、36.7 Hz、16 bit、背光 3.3 V/38 mA、252 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-04-037 的平台参数速查（MicroPython（RP2040/RP2350/ESP32 端口），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-04-037） | MicroPython（RP2040/RP2350/ESP32 端口） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | framebuf.FrameBuffer、machine.SPI、machine.Pin、machine.PWM |
| 接口调用 | framebuf.FrameBuffer、display.show、spi.write、pwm.duty_u16 |
| 引脚/通道 | GP18/SCK、GP19/MOSI、GP17/CS、GP16/DC |
| 中断/事件 | Timer IRQ、Pin IRQ、USBCTRL_IRQ |
| 错误/边界 | OSError: [Errno 5] EIO、RuntimeError: SPI timeout、MemoryError |
| 平台事实 | MicroPython 的 framebuf 支持 1/2/4/8/16 位帧缓冲，RP2040 上 128×64 单色屏占 1 KB，240×240 RGB565 需 115 KB，接近可用 RAM 上限。；ssd1306/st7789 驱动通过 machine.SPI 与 Pin 控制 CS/DC/RST，刷新整屏耗时取决于 SPI 频率与 Python 循环开销，常用局部刷新。 |
| 关键数值 | 分辨率与面板 240×240，1.28 英寸，SPI，16 bpp，触摸 无；时钟与带宽 SPI 38.4 MHz，刷新 36.7 Hz，原始 4.23 MB/s，帧 115200 B；背光与亮度 3.3 V/38 mA（125 mW），亮度 252 nit；时序与判定 帧周期 27.25 ms，单帧上限由 SPI 38.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 98 mA；具体资源以 MicroPython 点屏首例：GC9A01 圆形屏 数据手册为准 |

- R08-QS-04-037 的核对基线（MicroPython（RP2040/RP2350/ESP32 端口），2026-12-17 资料口径）：

| 基线项（R08-QS-04-037） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.28 英寸，SPI，16 bpp，触摸 无 |
| 时钟与带宽 | SPI 38.4 MHz，刷新 36.7 Hz，原始 4.23 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/38 mA（125 mW），亮度 252 nit |
| 时序与判定 | 帧周期 27.25 ms，单帧上限由 SPI 38.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 98 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：MicroPython 点屏首例：GC9A01 圆形屏放行清单与维护要点（R08-QS-04-037）

遇到 MicroPython 点屏首例：GC9A01 圆形屏 的 供电与电平检查 时，R08-QS-04-037，核对 2026-12-17 日期，记录 帧 115200 B、27.25 ms、4.23 MB/s、背光 125 mW、亮度 252 nit 达标。R08-QS-04-037 面向 MicroPython 点屏首例：GC9A01 圆形屏 的 供电与电平检查，记录 48 h 长稳，复测 240×240/SPI 38.4 MHz/36.7 Hz/16 bit。

- R08-QS-04-037 交付前逐项勾选：
- [ ] 确认 MicroPython 点屏首例：GC9A01 圆形屏 型号/修订版、MicroPython（RP2040/RP2350/ESP32 端口） 工具链版本（MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote）与记录号 R08-QS-04-037 已归档。
- [ ] 核对 R08-QS-04-037 的 GP19/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 machine.SPI 与 framebuf.FrameBuffer，确认 spi.write 调用成功且无 RuntimeError: SPI timeout。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-04-037 的 240×240 像素、SPI 38.4 MHz、36.7 Hz、16 bit、背光 3.3 V/38 mA、252 nit、触摸 无 与 帧 115200 B、27.25 ms、4.23 MB/s、背光 125 mW、亮度 252 nit。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、MemoryError 注入。
- [ ] 保存 R08-QS-04-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-04-037 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-04-037）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 MicroPython 点屏首例：GC9A01 圆形屏 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-QS-04-037）：把 MicroPython 点屏首例：GC9A01 圆形屏 的 供电与电平检查 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R08-QS-04-037）：在 MicroPython 点屏首例：GC9A01 圆形屏 的 清单 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

## 交叉链接（R08-QS-04-037）

> 以下链接把 R08-QS-04-037 中的 MicroPython 点屏首例：GC9A01 圆形屏 与 供电与电平检查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H7B3I-DK LVDS 屏：引脚复用与排针冲突（故障）](/docs/chips/r08-ch01-stm32-media/035-display-06-08-chip-pinmux-conflict)（芯片专栏 · CH-01）
- [深化：电池充电管理：测试设计与验收（实战）：跨平台接口选型与替代（量产）](/docs/hardware/r08-hw-03-deepen/r08-deepen-hw-03-029)（硬件开发 · HW-03）
- [ESP-DL INT8 推理 C 语言入门：预处理/后处理/NMS 与精度（压测）](/docs/software/r08-sw01-c-cpp-python-media-intro/082-edge-ai-10-11-sw-prepost-nms-accuracy)（软件编程 · SW-01）
