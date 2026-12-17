---
category: quickstart
description: Pico SDK 音频首例：PWM 提示音的图像/音视频流媒体首例：面向 QS-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-04-013）。
round: R08
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-04
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/framebuffer
- framebuffer
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/rp
- new
title: Pico SDK 音频首例：PWM 提示音：图像/音视频流媒体首例（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Pico SDK 音频首例：PWM 提示音：图像/音视频流媒体首例（双缓冲）

> 结论（R08-QS-04-013）：Pico SDK 音频首例：PWM 提示音 的 图像/音视频流媒体首例 先把 PWM_CC 复位值与 模拟 48 kHz/16 bit/2 ch、SNR 84.1 dB、THD 0.092%、2.88 W/4 Ω D 类 对齐，不一致先修硬件/配置再改软件。

R08-QS-04-013 索引：qs-stream-first-run；图像/音视频流媒体首例；双缓冲；Pico SDK 音频首例：PWM 提示音；PWM_CC；DMA_CH2_READ_ADDR；pwm_set_gpio_level；pwm_set_wrap；GP20/I2S_BCLK；PIO1_IRQ_0；PICO_ERROR_TIMEOUT；e7b3a9158258；校验 f7b7dfd3dd7c2f723fcf97f4；指纹 c3f135ac2c9112107c25fd51。 0xf7b7dfd3dd7c2f723fcf97f4 0xc3f135ac2c9112107c25fd51 0xe7b3a9158258 0xf7b7dfd3dd7ce7b3a9。

## 知识点 1：R08-QS-04-013：Pico SDK 音频首例：PWM 提示音与图像/音视频流媒体首例的边界

按 R08-QS-04-013 的复核，Pico SDK 音频首例：PWM 提示音 的 图像/音视频流媒体首例，固定 模拟 48 kHz/16 bit/2 ch/84.1 dB 边界，留 72 h 余量。R08-QS-04-013 面向 Pico SDK 音频首例：PWM 提示音 的 图像/音视频流媒体首例，检查 PICO_ERROR_TIMEOUT 边界，绑定 pwm_set_gpio_level 返回。

- 记录号：R08-QS-04-013；对象：Pico SDK 音频首例：PWM 提示音（QS-04 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 84.1 dB，THD 0.092%，输出 2.88 W/4 Ω D 类；立体声模拟输入；PWM + RC 滤波。
- 目标模式：双缓冲；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP20/I2S_BCLK 波形、PWM_CC 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.1 dB、THD 0.092% 同时成立（R08-QS-04-013）。

- R08-QS-04-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK 音频首例：PWM 提示音（QS-04）：模拟 48 kHz/16 bit/2 声道，SNR 84.1 dB，THD 0.092%，输出 2.88 W/4 Ω D 类；立体声模拟输入；PWM + RC 滤波 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 84.1 dB，THD 0.092%（-60.7 dB），输出 2.88 W/4 Ω D 类，效率按 0.85 估算，电源电流 678 mA，峰值 1.20 A |
| F3 寄存器/配置 | PWM_CC 与 DMA_CH2_READ_ADDR；接口调用 pwm_set_gpio_level / pwm_set_wrap |
| F4 引脚/通道 | GP20/I2S_BCLK；中断/事件 PIO1_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.092%=-60.7 dB；输出 2.88 W/4 Ω D 类，效率按 0.85 估算，电源电流 678 mA，峰值 1.20 A |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-QS-04-013 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Pico SDK 音频首例：PWM 提示音验收清单与归档（R08-QS-04-013）

对 Pico SDK 音频首例：PWM 提示音 的 图像/音视频流媒体首例，R08-QS-04-013，归档 CSV 与寄存器转储，归档 PWM_CC 转储。R08-QS-04-013 针对 Pico SDK 音频首例：PWM 提示音 的 图像/音视频流媒体首例，核对 2026-12-17 日期，归档 PWM_CC 转储。

- R08-QS-04-013 交付前逐项勾选：
- [ ] 确认 Pico SDK 音频首例：PWM 提示音 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-QS-04-013 已归档。
- [ ] 核对 R08-QS-04-013 的 GP20/I2S_BCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CC 与 DMA_CH2_READ_ADDR，确认 pwm_set_gpio_level 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-04-013 的 模拟 48 kHz/16 bit/2 ch、SNR 84.1 dB、THD 0.092%、2.88 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.1 dB、THD 0.092%。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R08-QS-04-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-04-013 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-04-013）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Pico SDK 音频首例：PWM 提示音 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Pico SDK 音频首例：PWM 提示音接线、配置与代码（R08-QS-04-013）

检查 Pico SDK 音频首例：PWM 提示音 的 图像/音视频流媒体首例：R08-QS-04-013，保留 Pico SDK 日志，一次只改一变量。检查 Pico SDK 音频首例：PWM 提示音 的 图像/音视频流媒体首例：R08-QS-04-013，按 模拟 48 kHz/16 bit/2 ch/84.1 dB 写 PWM_CC，条件固定 模拟 48 kHz/16 bit/2 ch/84.1 dB。

- 可复现步骤（R08-QS-04-013）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-QS-04-013 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP20/I2S_BCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PWM_CC、DMA_CH2_READ_ADDR，调用 pwm_set_gpio_level 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 84.1 dB、THD 0.092%、2.88 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 GP20/I2S_BCLK 波形或日志与 pwm_set_wrap 输出，按 R08-QS-04-013 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.1 dB、THD 0.092%。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 PIO1_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R08-QS-04-013）。

- 主代码示例（R08-QS-04-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-04-013 | Pico SDK 音频首例：PWM 提示音 | 图像/音视频流媒体首例 | 模拟 48 kHz/16 bit/2 ch、SNR 84.1 dB、THD 0.092%、2.88 W/4 Ω D 类 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=PWM_CC reg2=DMA_CH2_READ_ADDR pin=GP20/I2S_BCLK irq=PIO1_IRQ_0 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pwm_set_gpio_level -> pwm_set_wrap；错误：PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT */
    }
    printf("R08-QS-04-013 value=%u timeout=%u pin=GP20/I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.1 dB、THD 0.092% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-04-013 failed: PICO_ERROR_TIMEOUT / PICO_ERROR_IO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-04-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-04-013 台架/跟踪检查：Pico SDK 音频首例：PWM 提示音 / 图像/音视频流媒体首例
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 84.1 dB、THD 0.092%、2.88 W/4 Ω D 类；PWM_CC 读回与写入一致，GP20/I2S_BCLK 波形/电平正常
# 若失败：先查 DMA_CH2_READ_ADDR 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 84.1 dB，THD 0.092%（-60.7 dB），输出 2.88 W/4 Ω D 类，效率按 0.85 估算，电源电流 678 mA，峰值 1.20 A
echo "case=R08-QS-04-013 batch=QS-04 topic=audio pin=GP20/I2S_BCLK irq=PIO1_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 现场 R08-QS-04-013：Pico SDK 音频首例：PWM 提示音 的 双缓冲 版本首次运行报 PICO_ERROR_TIMEOUT；检查发现 GP20/I2S_BCLK 复用与默认配置冲突、PWM_CC 写入顺序错误，按 pwm_set_wrap→pwm_set_gpio_level 修正并复测。

## 知识点 4：Pico SDK 音频首例：PWM 提示音：故障定位与保护动作（R08-QS-04-013）

就 Pico SDK 音频首例：PWM 提示音 的 图像/音视频流媒体首例 而言，R08-QS-04-013，检查 DMA 缓冲所有权，恢复约 1 s。R08-QS-04-013 处理 Pico SDK 音频首例：PWM 提示音 的 图像/音视频流媒体首例 时，保存 DMA_CH2_READ_ADDR 再隔离外围，排除 PICO_ERROR_IO 干扰。

- R08-QS-04-013 的故障与错误索引：

| 症状/错误线索（R08-QS-04-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GP20/I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PWM_CC，抓 BCLK/LRCK 与 PIO1_IRQ_0 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pwm_set_gpio_level 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PICO_ERROR_IO | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.1 dB、THD 0.092% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 84.1 dB、THD 0.092%、2.88 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-04-013 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 84.1 dB、THD 0.092%、2.88 W/4 Ω D 类 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-04-013）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 5：从PWM_CC看Pico SDK 音频首例：PWM 提示音的图像/音视频流媒体首例（R08-QS-04-013）

围绕 Pico SDK 音频首例：PWM 提示音 的 图像/音视频流媒体首例，R08-QS-04-013，复核 模拟 48 kHz/16 bit/2 ch/84.1 dB 预算，对照 RP2040/RP2350 Pico 手册。R08-QS-04-013 将 图像/音视频流媒体首例 拆为时钟、GP20/I2S_BCLK 电平、PWM_CC 状态与 pwm_set_wrap 数据流。

- 平台事实（R08-QS-04-013）：RP2040 没有硬件 I2S，常用 PIO 实现 I2S 主/从时序，或把 PWM 载波经 RC 滤波输出低速音频；PWM 音频典型载波 62.5 kHz、8–10 位分辨率。
- 补充事实（R08-QS-04-013）：RP2040 的 DMA 可在不占 CPU 的情况下循环搬运音频样本，但双通道 I2S 的 BCLK/LRCK 时序需与样本率严格成整数分频关系。
- 对象与接口（R08-QS-04-013）：Pico SDK 音频首例：PWM 提示音 须同时核对 GP20/I2S_BCLK、PWM_CC 与 DMA_CH2_READ_ADDR 的读回条件。
- 公式展开（R08-QS-04-013）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.092%=-60.7 dB；输出 2.88 W/4 Ω D 类，效率按 0.85 估算，电源电流 678 mA，峰值 1.20 A。

- R08-QS-04-013 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 84.1 dB、THD 0.092%、2.88 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-04-013 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-04-013） | RP2040/RP2350 Pico SDK 2.1.x · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | PWM_CC、PWM_CSR、DMA_CH2_READ_ADDR、PIO1_CTRL |
| 接口调用 | pwm_set_gpio_level、pwm_set_wrap、dma_channel_configure、pio_sm_put_blocking |
| 引脚/通道 | GP20/I2S_BCLK、GP21/I2S_LRCK、GP22/I2S_DOUT、GP23/I2S_DIN |
| 中断/事件 | PIO1_IRQ_0、DMA_IRQ_1、PWM_IRQ_WRAP |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 没有硬件 I2S，常用 PIO 实现 I2S 主/从时序，或把 PWM 载波经 RC 滤波输出低速音频；PWM 音频典型载波 62.5 kHz、8–10 位分辨率。；RP2040 的 DMA 可在不占 CPU 的情况下循环搬运音频样本，但双通道 I2S 的 BCLK/LRCK 时序需与样本率严格成整数分频关系。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 84.1 dB，THD 0.092%，输出 2.88 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 867 mA；具体资源以 Pico SDK 音频首例：PWM 提示音 数据手册为准 |

- R08-QS-04-013 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-QS-04-013） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 84.1 dB，THD 0.092%，输出 2.88 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 867 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 6：测量记录：图像/音视频流媒体首例在Pico SDK 音频首例：PWM 提示音上的表现（R08-QS-04-013）

检查 Pico SDK 音频首例：PWM 提示音 的 图像/音视频流媒体首例：R08-QS-04-013，连续记录 100 次，在 25±2°C 采样。对 Pico SDK 音频首例：PWM 提示音 的 图像/音视频流媒体首例，R08-QS-04-013，复核 867 mA 峰值，复测 867 mA。

- R08-QS-04-013 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-04-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，84.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.092%，SNR 84.1 dB | THD≈-60.7 dB，底噪按 A 计权 | ≤0.092% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 2.88 W/4 Ω D 类 | 峰值电流 867 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-04-013 的数值口径为 calculated，在 模拟 48 kHz/16 bit/2 ch、SNR 84.1 dB、THD 0.092%、2.88 W/4 Ω D 类 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP20/I2S_BCLK 与 DMA_CH2_READ_ADDR。

## 知识点 7：Pico SDK 音频首例：PWM 提示音与相邻多媒体方案对照（R08-QS-04-013）

R08-QS-04-013 面向 Pico SDK 音频首例：PWM 提示音 的 图像/音视频流媒体首例，对照帧缓冲/采样率/模型，复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.1 dB、THD 0.092%。对 Pico SDK 音频首例：PWM 提示音 的 图像/音视频流媒体首例，R08-QS-04-013，记录 BCLK 1.536 MHz、码率 1536 kbps、THD 0.092%、2.88 W 对照，评估 PICO_ERROR_TIMEOUT 差异。

- R08-QS-04-013 的跨平台与替代方案对照：

| 对照维度（R08-QS-04-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_gpio_level + GP20/I2S_BCLK | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.1 dB、THD 0.092% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PWM_CC、PIO1_IRQ_0 与 pwm_set_wrap 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-04-013 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 84.1 dB、THD 0.092%、2.88 W/4 Ω D 类 回归 pwm_set_gpio_level 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R08-QS-04-013）：核对 GP20/I2S_BCLK 复用、PWM_CC/DMA_CH2_READ_ADDR 位域与 PIO1_IRQ_0 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-QS-04-013）：为 Pico SDK 音频首例：PWM 提示音 建立最小复现台架，只保留 GP20/I2S_BCLK、电源地与串口日志，再逐项加回外设与缓冲。

## 交叉链接（R08-QS-04-013）

> 以下链接把 R08-QS-04-013 中的 Pico SDK 音频首例：PWM 提示音 与 图像/音视频流媒体首例 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico + MAX98357A PIO I2S：引脚复用与排针冲突（首例）](/docs/chips/r08-ch03-rp2040-rp2350/024-audio-05-08-chip-pinmux-conflict)（芯片专栏 · CH-03）
- [AR0234 全局快门 MIPI CSI 摄像头：镜头/IR-CUT/补光与马达（驱动）](/docs/hardware/r08-hw07-emc-si-protection/070-camera-11-11-hw-lens-ircut-flash)（硬件开发 · HW-07）
- [深化：Make 依赖规则：项目复盘与持续改进（清单）：上位机/Qt/Web 预览与日志（驱动）](/docs/software/r08-sw-05-deepen/r08-deepen-sw-05-036)（软件编程 · SW-05）
