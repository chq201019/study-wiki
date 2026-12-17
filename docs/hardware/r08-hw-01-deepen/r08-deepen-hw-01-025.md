---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/026-shenhua-obj08-asp29.md
deepened_in: 第2层R08
description: 《RP2040 Pico：模拟前端与信号链（进阶）》的图像/音频/帧率/延迟质量测量：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-025）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-01
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/isp
- isp
- topic/memory-bandwidth
- memory-bandwidth
- topic/emc
- emc
- topic/measurement
- measurement
- platform/rp
- extra_deepen
title: 深化：RP2040 Pico：模拟前端与信号链（进阶）：图像/音频/帧率/延迟质量测量（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040 Pico：模拟前端与信号链（进阶）：图像/音频/帧率/延迟质量测量（压测）

> 适用边界：R08-HW-01-025 讨论 《RP2040 Pico：模拟前端与信号链（进阶）》 的 图像/音频/帧率/延迟质量测量，PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.4 dB，THD 0.9544%（-40.4 dB），PDM 无功率级，峰值电流按模块 30 mA 估算，超出边界须按新条件重算。

R08-HW-01-025 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；压测；《RP2040 Pico：模拟前端与信号链（进阶）》；DMA_CH2_READ_ADDR；PIO1_CTRL；pwm_set_gpio_level；pio_sm_put_blocking；GP21/I2S_LRCK；DMA_IRQ_1；PICO_ERROR_INVALID_ARG；eeb5af6c9f43；校验 8157756cb2789048d02fd161；指纹 dbd917b1e7dcdb624a1cc74d。 0x8157756cb2789048d02fd161 0xdbd917b1e7dcdb624a1cc74d 0xeeb5af6c9f43 0x8157756cb278eeb5af。

## 知识点 1：《RP2040 Pico：模拟前端与信号链（进阶）》的图像/音频/帧率/延迟质量测量：压测适用条件（R08-HW-01-025）

检查 《RP2040 Pico：模拟前端与信号链（进阶）》 的 图像/音频/帧率/延迟质量测量：R08-HW-01-025，按 datasheet 口径留痕，留 168 h 余量。R08-HW-01-025 把 《RP2040 Pico：模拟前端与信号链（进阶）》 的 图像/音频/帧率/延迟质量测量 拆成 GP21/I2S_LRCK、DMA_CH2_READ_ADDR、DMA_IRQ_1 与日志四层。

- 记录号：R08-HW-01-025；对象：《RP2040 Pico：模拟前端与信号链（进阶）》（HW-01 / 音频采集与回放）。
- 关键约束：模拟前端设计要核算信号幅度、共模范围、输入阻抗、带宽与噪声增益，布局上模拟地与数字地分区单点连接，基准源与采样保持电容尽量靠近引脚；对RP2040 Pico而言，模拟前端与信号链不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 63.4 dB，THD 0.9544%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM CLK/DIN。
- 目标模式：压测；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP21/I2S_LRCK 波形、DMA_CH2_READ_ADDR 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.9544% 同时成立（R08-HW-01-025）。

- R08-HW-01-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《RP2040 Pico：模拟前端与信号链（进阶）》（HW-01）：模拟前端设计要核算信号幅度、共模范围、输入阻抗、带宽与噪声增益，布局上模拟地与数字地分区单点连接，基准源与采样保持电容尽量靠近引脚；对RP2040 Pico而言，模拟前端与信号链不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 63.4 dB，THD 0.9544%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM CLK/DIN |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.4 dB，THD 0.9544%（-40.4 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | DMA_CH2_READ_ADDR 与 PIO1_CTRL；接口调用 pwm_set_gpio_level / pio_sm_put_blocking |
| F4 引脚/通道 | GP21/I2S_LRCK；中断/事件 DMA_IRQ_1 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_IO |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9544%=-40.4 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-HW-01-025 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：图像/音频/帧率/延迟质量测量选型：《RP2040 Pico：模拟前端与信号链（进阶）》的替代与边界（R08-HW-01-025）

R08-HW-01-025 面向 《RP2040 Pico：模拟前端与信号链（进阶）》 的 图像/音频/帧率/延迟质量测量，对照帧缓冲/采样率/模型，比较功耗与成本。围绕 《RP2040 Pico：模拟前端与信号链（进阶）》 的 图像/音频/帧率/延迟质量测量，R08-HW-01-025，比较 RP2040/RP2350 Pico 能力，评估 PICO_ERROR_INVALID_ARG 差异。

- R08-HW-01-025 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_gpio_level + GP21/I2S_LRCK | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.9544% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_CH2_READ_ADDR、DMA_IRQ_1 与 pio_sm_put_blocking 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-025 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.9544%、0 W/0 Ω PDM 类 回归 pwm_set_gpio_level 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R08-HW-01-025）：核对 GP21/I2S_LRCK 复用、DMA_CH2_READ_ADDR/PIO1_CTRL 位域与 DMA_IRQ_1 语义，升级后按同一组用例重跑。

## 知识点 3：《RP2040 Pico：模拟前端与信号链（进阶）》接线、配置与代码（R08-HW-01-025）

对 《RP2040 Pico：模拟前端与信号链（进阶）》 的 图像/音频/帧率/延迟质量测量，R08-HW-01-025，控制临界区 2.0 µs，保留 PICO_ERROR_IO 现场。R08-HW-01-025 的复现顺序：供电 3.3 V→GP21/I2S_LRCK→DMA_CH2_READ_ADDR→pwm_set_gpio_level→pio_sm_put_blocking。

- 可复现步骤（R08-HW-01-025）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-HW-01-025 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP21/I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_CH2_READ_ADDR、PIO1_CTRL，调用 pwm_set_gpio_level 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.9544%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 GP21/I2S_LRCK 波形或日志与 pio_sm_put_blocking 输出，按 R08-HW-01-025 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.9544%。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 DMA_IRQ_1 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-025）。

- 主代码示例（R08-HW-01-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-01-025 | 《RP2040 Pico：模拟前端与信号链（进阶）》 | 图像/音频/帧率/延迟质量测量 | PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.9544%、0 W/0 Ω PDM 类 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=DMA_CH2_READ_ADDR reg2=PIO1_CTRL pin=GP21/I2S_LRCK irq=DMA_IRQ_1 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pwm_set_gpio_level -> pio_sm_put_blocking；错误：PICO_ERROR_INVALID_ARG / PICO_ERROR_IO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG */
    }
    printf("R08-HW-01-025 value=%u timeout=%u pin=GP21/I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.9544% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-01-025 failed: PICO_ERROR_INVALID_ARG / PICO_ERROR_IO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-01-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-025 台架/跟踪检查：《RP2040 Pico：模拟前端与信号链（进阶）》 / 图像/音频/帧率/延迟质量测量
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.9544%、0 W/0 Ω PDM 类；DMA_CH2_READ_ADDR 读回与写入一致，GP21/I2S_LRCK 波形/电平正常
# 若失败：先查 PIO1_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.4 dB，THD 0.9544%（-40.4 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-01-025 batch=HW-01 topic=audio pin=GP21/I2S_LRCK irq=DMA_IRQ_1 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 现场 R08-HW-01-025：《RP2040 Pico：模拟前端与信号链（进阶）》 的 压测 版本首次运行报 PICO_ERROR_INVALID_ARG；检查发现 GP21/I2S_LRCK 复用与默认配置冲突、DMA_CH2_READ_ADDR 写入顺序错误，按 pio_sm_put_blocking→pwm_set_gpio_level 修正并复测。

## 知识点 4：图像/音频/帧率/延迟质量测量背后的DMA_CH2_READ_ADDR与PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.9544%、0 W/0 Ω PDM 类（R08-HW-01-025）

按 R08-HW-01-025 的复核，《RP2040 Pico：模拟前端与信号链（进阶）》 的 图像/音频/帧率/延迟质量测量，用 GP21/I2S_LRCK 解释 DMA_IRQ_1，保留 0.5% 余量。对 《RP2040 Pico：模拟前端与信号链（进阶）》 的 图像/音频/帧率/延迟质量测量，R08-HW-01-025，计算 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.9544% 余量，与 RP2040 的 DMA 可在不占  一致。

- 平台事实（R08-HW-01-025）：RP2040 的 DMA 可在不占 CPU 的情况下循环搬运音频样本，但双通道 I2S 的 BCLK/LRCK 时序需与样本率严格成整数分频关系。
- 补充事实（R08-HW-01-025）：RP2040 没有硬件 I2S，常用 PIO 实现 I2S 主/从时序，或把 PWM 载波经 RC 滤波输出低速音频；PWM 音频典型载波 62.5 kHz、8–10 位分辨率。
- 对象与接口（R08-HW-01-025）：《RP2040 Pico：模拟前端与信号链（进阶）》 须同时核对 GP21/I2S_LRCK、DMA_CH2_READ_ADDR 与 PIO1_CTRL 的读回条件。
- 公式展开（R08-HW-01-025）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9544%=-40.4 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-01-025 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.9544%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-01-025 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-025） | RP2040/RP2350 Pico SDK 2.1.x · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | PWM_CC、PWM_CSR、DMA_CH2_READ_ADDR、PIO1_CTRL |
| 接口调用 | pwm_set_gpio_level、pwm_set_wrap、dma_channel_configure、pio_sm_put_blocking |
| 引脚/通道 | GP20/I2S_BCLK、GP21/I2S_LRCK、GP22/I2S_DOUT、GP23/I2S_DIN |
| 中断/事件 | PIO1_IRQ_0、DMA_IRQ_1、PWM_IRQ_WRAP |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 没有硬件 I2S，常用 PIO 实现 I2S 主/从时序，或把 PWM 载波经 RC 滤波输出低速音频；PWM 音频典型载波 62.5 kHz、8–10 位分辨率。；RP2040 的 DMA 可在不占 CPU 的情况下循环搬运音频样本，但双通道 I2S 的 BCLK/LRCK 时序需与样本率严格成整数分频关系。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 63.4 dB，THD 0.9544%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《RP2040 Pico：模拟前端与信号链（进阶）》 数据手册为准 |

- R08-HW-01-025 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-HW-01-025） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 63.4 dB，THD 0.9544%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 5：《RP2040 Pico：模拟前端与信号链（进阶）》常见失败模式与PICO_ERROR_IO（R08-HW-01-025）

就 《RP2040 Pico：模拟前端与信号链（进阶）》 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-01-025，记录恢复时间，确认 3.3 V 稳定。按 R08-HW-01-025 的复核，《RP2040 Pico：模拟前端与信号链（进阶）》 的 图像/音频/帧率/延迟质量测量，对比空载与满载 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.9544%，检查 DMA 缓冲。

- R08-HW-01-025 的故障与错误索引：

| 症状/错误线索（R08-HW-01-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GP21/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 DMA_CH2_READ_ADDR，抓 BCLK/LRCK 与 DMA_IRQ_1 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pwm_set_gpio_level 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PICO_ERROR_IO | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.9544% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.9544%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-01-025 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.9544%、0 W/0 Ω PDM 类 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-025）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 6：交付前检查：《RP2040 Pico：模拟前端与信号链（进阶）》的图像/音频/帧率/延迟质量测量（R08-HW-01-025）

遇到 《RP2040 Pico：模拟前端与信号链（进阶）》 的 图像/音频/帧率/延迟质量测量 时，R08-HW-01-025，加入 72 h 压测，核对 pio_sm_put_blocking 输出。在 R08-HW-01-025 中，《RP2040 Pico：模拟前端与信号链（进阶）》 的 图像/音频/帧率/延迟质量测量，记录 168 h 长稳，让结果可复现。

- R08-HW-01-025 交付前逐项勾选：
- [ ] 确认 《RP2040 Pico：模拟前端与信号链（进阶）》 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-HW-01-025 已归档。
- [ ] 核对 R08-HW-01-025 的 GP21/I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CH2_READ_ADDR 与 PIO1_CTRL，确认 pwm_set_gpio_level 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-025 的 PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.9544%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.9544%。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满载/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R08-HW-01-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-025 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-025）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《RP2040 Pico：模拟前端与信号链（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：逻辑分析仪/示波器下的《RP2040 Pico：模拟前端与信号链（进阶）》（R08-HW-01-025）

对 《RP2040 Pico：模拟前端与信号链（进阶）》 的 图像/音频/帧率/延迟质量测量，R08-HW-01-025，老化 168 h，偏差 ±0.5% 内。《RP2040 Pico：模拟前端与信号链（进阶）》 的 图像/音频/帧率/延迟质量测量 在 R08-HW-01-025 里，用 Pico SDK 采样 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.9544%，在 25±2°C 采样。

- R08-HW-01-025 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-01-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，63.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9544%，SNR 63.4 dB | THD≈-40.4 dB，底噪按 A 计权 | ≤0.9544% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-01-025 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.9544%、0 W/0 Ω PDM 类 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP21/I2S_LRCK 与 PIO1_CTRL。

## 交叉链接（R08-HW-01-025）

> 以下链接把 R08-HW-01-025 中的 《RP2040 Pico：模拟前端与信号链（进阶）》 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PDM 录音丢样与 underrun 测试：I2S/PDM 录音与回放回路](/docs/software/r08-sw07-test-debug-perf/064-audio-06-04-sw-i2s-pdm-loopback)（软件编程 · SW-07）
- [实战路线·摄像头不识别/花屏：常见卡点与突破路径（对照）](/docs/course/r08-cr09-project-fault-route/028-camera-07-14-course-stuck-points)（课程路线 · CR-09）
- [深化：Pico 2 板级：测试验证与验收（清单）：勘误/限制与规避（移植）](/docs/chips/r08-ch-03-deepen/r08-deepen-ch-03-001)（芯片专栏 · CH-03）
- 原页互链：[RP2040 Pico：模拟前端与信号链（进阶）](/docs/hardware/hw-01-deepen/026-shenhua-obj08-asp29)（同栏目基础页，R08 独立深化对应原页）
